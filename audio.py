"""Audio capture + Deepgram streaming for Phase 1.

Two classes:
  - AudioCapture — wraps sounddevice. PCM frames at 16kHz mono int16 → queue.
  - DeepgramStream — pulls frames from an AudioCapture and streams them to
    Deepgram's WebSocket. Emits on_partial/on_final/on_error callbacks.

CLIs:
  python -m audio --probe       # verify input device works (5s RMS bar)
  python -m audio --transcribe  # end-to-end Deepgram smoke test (30s)

The 16kHz mono / int16 format matches Deepgram defaults and produces ~32 KB/s
on the wire — cheap enough to ignore.
"""
from __future__ import annotations

import argparse
import os
import queue
import sys
import threading
import time
from typing import Callable, Optional

import numpy as np
import sounddevice as sd


SAMPLE_RATE = 16_000
CHANNELS = 1
DTYPE = "int16"
BLOCK_SIZE = 1600  # 100ms @ 16kHz — balances latency vs callback overhead

def default_input_device() -> str:
    """Resolve the default input device name lazily, in priority order:
      1. INTERVIEW_AUDIO_DEVICE env override
      2. macOS's currently-selected system input (System Settings → Sound → Input)
      3. First available input device
      4. Last resort: 'BlackHole 2ch' (errors clearly if not installed)

    Resolved at AudioCapture construction time, not at module load — so changing
    your system input mid-session will pick up on the next /listen."""
    override = os.environ.get("INTERVIEW_AUDIO_DEVICE", "").strip()
    if override:
        return override
    try:
        default_idx = sd.default.device[0]  # (input, output) tuple
        if default_idx is not None and default_idx >= 0:
            info = sd.query_devices(default_idx)
            if info.get("max_input_channels", 0) > 0 and info.get("name"):
                return info["name"]
    except Exception:
        pass
    try:
        for dev in sd.query_devices():
            if dev.get("max_input_channels", 0) > 0:
                return dev["name"]
    except Exception:
        pass
    return "BlackHole 2ch"


# Kept as a module-level alias so existing imports don't break, but prefer
# default_input_device() — it queries fresh.
DEFAULT_DEVICE_NAME = "BlackHole 2ch"  # deprecated; use default_input_device()


class AudioCapture:
    """Captures audio from a named input device and pushes PCM frames to a queue.

    Thread-safe: the sounddevice callback fires on a sounddevice-managed thread;
    consumers read from `self.frames` on whatever thread they like.

    pause()/resume() let mock-mode silence the queue between questions without
    closing the stream — re-opening costs ~100ms and risks a callback gap."""

    def __init__(
        self,
        device_name: Optional[str] = None,
        sample_rate: int = SAMPLE_RATE,
        block_size: int = BLOCK_SIZE,
    ) -> None:
        # Resolve lazily so the system-default lookup happens at start time, not
        # module load. Caller can pass device_name explicitly to override.
        self.device_name = device_name or default_input_device()
        self.sample_rate = sample_rate
        self.block_size = block_size
        self.frames: queue.Queue = queue.Queue()
        self._stream: Optional[sd.InputStream] = None
        self._paused = threading.Event()
        self._device_index: Optional[int] = None
        self._lock = threading.Lock()

    @staticmethod
    def list_input_devices() -> list:
        """Returns input devices with name, index, channels, default_samplerate."""
        out = []
        for i, dev in enumerate(sd.query_devices()):
            if dev.get("max_input_channels", 0) > 0:
                out.append({
                    "index": i,
                    "name": dev["name"],
                    "channels": dev["max_input_channels"],
                    "default_samplerate": dev["default_samplerate"],
                })
        return out

    def find_device_index(self) -> int:
        """Resolve self.device_name to a portaudio device index. Raises if not found."""
        target = self.device_name.lower()
        for dev in self.list_input_devices():
            if target in dev["name"].lower():
                return dev["index"]
        names = [d["name"] for d in self.list_input_devices()]
        raise RuntimeError(
            f"audio device matching '{self.device_name}' not found. "
            f"Available inputs: {names}. "
            f"Set INTERVIEW_AUDIO_DEVICE to override."
        )

    def start(self) -> None:
        with self._lock:
            if self._stream is not None:
                return
            self._device_index = self.find_device_index()
            self._stream = sd.InputStream(
                samplerate=self.sample_rate,
                channels=CHANNELS,
                dtype=DTYPE,
                device=self._device_index,
                blocksize=self.block_size,
                callback=self._on_audio,
            )
            self._stream.start()
            self._paused.clear()

    def stop(self) -> None:
        with self._lock:
            if self._stream is None:
                return
            try:
                self._stream.stop()
                self._stream.close()
            except Exception:
                pass  # best-effort cleanup; don't surface PortAudio errors on shutdown
            finally:
                self._stream = None
                self._paused.clear()
            while not self.frames.empty():
                try:
                    self.frames.get_nowait()
                except queue.Empty:
                    break

    def pause(self) -> None:
        """Drop incoming frames without closing the stream. For mock mid-grading."""
        self._paused.set()

    def resume(self) -> None:
        self._paused.clear()

    @property
    def is_running(self) -> bool:
        return self._stream is not None

    @property
    def is_paused(self) -> bool:
        return self._paused.is_set()

    def _on_audio(self, indata, frames, time_info, status) -> None:
        if status:
            # XRuns, dropouts, etc. — log via stderr; don't crash the stream.
            print(f"audio status: {status}", file=sys.stderr)
        if self._paused.is_set():
            return
        # indata is (frames, channels) int16; copy bytes to detach from sounddevice's buffer.
        self.frames.put(bytes(indata))


# ─── Deepgram streaming ──────────────────────────────────────────────────

class DeepgramStream:
    """Pulls PCM frames from an AudioCapture queue, streams them to Deepgram
    via WebSocket, and emits partial + final transcript events through callbacks.

    Threading model:
      - One 'connection' thread owns the WS context manager and runs the recv loop
      - One 'uploader' thread pulls frames from capture.frames and calls send_media
      - Callbacks fire on the connection thread; UI consumers must marshal back
        to the main thread (e.g. Textual's call_from_thread)

    Tunables:
      model — Deepgram model. Default 'nova-3' for English; 'nova-3-general' is fine.
      endpointing_ms — silence (in ms) that triggers end-of-utterance. 300ms is fast;
                       use higher for mock answers (longer thoughts).
      utterance_end_ms — final UtteranceEnd marker delay; higher = waits more for
                         additional speech before declaring 'final'.
    """

    def __init__(
        self,
        capture: "AudioCapture",
        on_partial: Optional[Callable[[str], None]] = None,
        on_final: Optional[Callable[[str, float], None]] = None,
        on_error: Optional[Callable[[str], None]] = None,
        api_key: Optional[str] = None,
        model: str = "nova-3",
        endpointing_ms: int = 300,
        utterance_end_ms: int = 1000,
    ) -> None:
        # Lazy import — keeps `python -m audio --probe` working even if
        # deepgram-sdk isn't installed yet.
        from deepgram import DeepgramClient

        self._capture = capture
        self._on_partial = on_partial or (lambda t: None)
        self._on_final = on_final or (lambda t, c: None)
        self._on_error = on_error or (lambda e: None)

        key = (api_key or os.environ.get("DEEPGRAM_API_KEY", "")).strip()
        if not key:
            raise RuntimeError(
                "DEEPGRAM_API_KEY is not set. Add it to .env "
                "(get one at console.deepgram.com)."
            )
        self._client = DeepgramClient(api_key=key)
        self._model = model
        self._endpointing = endpointing_ms
        self._utterance_end_ms = int(utterance_end_ms)
        self._sample_rate = capture.sample_rate

        self._stop_evt = threading.Event()
        self._connection_thread: Optional[threading.Thread] = None
        self._uploader_thread: Optional[threading.Thread] = None
        self._socket = None  # set after WS opens, cleared on close
        # Accumulator for is_final segments within a single utterance.
        # Deepgram fires is_final=True for each confirmed segment as you speak,
        # so a multi-sentence answer produces multiple finals. We buffer them
        # and only fire on_final when UtteranceEnd arrives — that's the actual
        # end-of-speech event, gated by utterance_end_ms silence.
        self._utterance_buffer: list = []
        self._utterance_confidences: list = []

    @property
    def is_running(self) -> bool:
        return self._connection_thread is not None and self._connection_thread.is_alive()

    def start(self) -> None:
        if self.is_running:
            return
        self._stop_evt.clear()
        self._connection_thread = threading.Thread(
            target=self._connection_loop, daemon=True, name="dg-connect"
        )
        self._connection_thread.start()

    def stop(self, timeout: float = 3.0) -> None:
        self._stop_evt.set()
        # Sending close_stream prompts Deepgram to flush remaining transcripts.
        sock = self._socket
        if sock is not None:
            try:
                sock.send_close_stream()
            except Exception:
                pass
        if self._uploader_thread is not None:
            self._uploader_thread.join(timeout=timeout)
            self._uploader_thread = None
        if self._connection_thread is not None:
            self._connection_thread.join(timeout=timeout)
            self._connection_thread = None
        self._socket = None

    def _connection_loop(self) -> None:
        try:
            with self._client.listen.v1.connect(
                model=self._model,
                encoding="linear16",
                sample_rate=self._sample_rate,
                channels=CHANNELS,
                # SDK forwards bools verbatim — Deepgram WS requires lowercase strings.
                interim_results="true",
                smart_format="true",
                endpointing=self._endpointing,
                utterance_end_ms=self._utterance_end_ms,
            ) as socket:
                self._socket = socket
                self._uploader_thread = threading.Thread(
                    target=self._upload_loop, daemon=True, name="dg-upload"
                )
                self._uploader_thread.start()
                self._recv_loop(socket)
        except Exception as e:
            if not self._stop_evt.is_set():
                self._on_error(f"deepgram connection error: {e}")
        finally:
            self._socket = None

    def _upload_loop(self) -> None:
        while not self._stop_evt.is_set():
            try:
                frame = self._capture.frames.get(timeout=0.5)
            except queue.Empty:
                continue
            sock = self._socket
            if sock is None:
                break
            try:
                sock.send_media(frame)
            except Exception as e:
                if not self._stop_evt.is_set():
                    self._on_error(f"deepgram send error: {e}")
                break

    def _recv_loop(self, socket) -> None:
        from deepgram.listen.v1.types.listen_v1results import ListenV1Results
        from deepgram.listen.v1.types.listen_v1utterance_end import ListenV1UtteranceEnd

        while not self._stop_evt.is_set():
            try:
                msg = socket.recv()
            except Exception as e:
                if not self._stop_evt.is_set():
                    self._on_error(f"deepgram recv error: {e}")
                break
            if msg is None:
                break

            # End-of-speech event: flush accumulated finals as ONE utterance.
            if isinstance(msg, ListenV1UtteranceEnd):
                self._flush_utterance()
                continue

            if not isinstance(msg, ListenV1Results):
                # metadata, speech_started, etc. — ignore
                continue

            try:
                alts = msg.channel.alternatives
                if not alts:
                    continue
                alt = alts[0]
                text = (alt.transcript or "").strip()
                if not text:
                    continue
                if msg.is_final:
                    # Accumulate into the current utterance buffer; do NOT fire
                    # on_final yet — wait for UtteranceEnd to know speech actually ended.
                    confidence = float(getattr(alt, "confidence", 1.0) or 1.0)
                    self._utterance_buffer.append(text)
                    self._utterance_confidences.append(confidence)
                else:
                    # Show interim — concatenate buffered finals + the live partial
                    # so the user sees the full thought-in-progress, not just the latest segment.
                    full_partial = " ".join(self._utterance_buffer + [text]).strip()
                    self._on_partial(full_partial)
            except Exception as e:
                self._on_error(f"transcript parse failed: {e}")

        # On stream end, flush anything still buffered (partial answer at /stop time).
        self._flush_utterance()

    def _flush_utterance(self) -> None:
        if not self._utterance_buffer:
            return
        text = " ".join(self._utterance_buffer).strip()
        # Average confidence across segments — minimum is also reasonable; mean is fine.
        confs = self._utterance_confidences or [1.0]
        avg_conf = sum(confs) / len(confs)
        self._utterance_buffer = []
        self._utterance_confidences = []
        if text:
            try:
                self._on_final(text, avg_conf)
            except Exception as e:
                self._on_error(f"on_final handler raised: {e}")


# ─── /probe CLI ──────────────────────────────────────────────────────────

def _probe(seconds: float = 5.0) -> int:
    devices = AudioCapture.list_input_devices()
    resolved = default_input_device()
    print("\nAvailable input devices:")
    for d in devices:
        marker = " ← will use" if resolved.lower() in d["name"].lower() else ""
        print(
            f"  [{d['index']}] {d['name']}  "
            f"({d['channels']}ch · {d['default_samplerate']:.0f}Hz){marker}"
        )
    print(f"\nResolved default: '{resolved}' (override via INTERVIEW_AUDIO_DEVICE)")

    try:
        cap = AudioCapture()
        cap.start()
    except Exception as e:
        print(f"\nERR: couldn't start capture: {e}", file=sys.stderr)
        return 1

    print(f"\nCapturing {seconds:.0f}s. Speak / play audio through BlackHole. (Ctrl+C to stop)\n")
    deadline = time.time() + seconds
    max_rms = 0.0
    samples_seen = 0
    try:
        while time.time() < deadline:
            try:
                frame = cap.frames.get(timeout=0.5)
            except queue.Empty:
                bar = "─" * 40
                print(f"\r  {bar} 0.000   (no audio)", end="", flush=True)
                continue
            arr = np.frombuffer(frame, dtype=np.int16).astype(np.float32) / 32768.0
            rms = float(np.sqrt(np.mean(arr * arr))) if arr.size else 0.0
            max_rms = max(max_rms, rms)
            samples_seen += arr.size
            n = min(40, int(rms * 200))
            bar = "█" * n + "─" * (40 - n)
            print(f"\r  {bar} {rms:.3f}", end="", flush=True)
    except KeyboardInterrupt:
        print()
    finally:
        cap.stop()
    print()
    if samples_seen == 0:
        print("\nERR: no frames captured. Is BlackHole installed and routed as system output?", file=sys.stderr)
        return 2
    if max_rms < 0.001:
        print("\nWARN: peak RMS was near-zero. Stream is open but silent.")
        print("  Check: system output → BlackHole? Multi-Output Device configured for monitoring?")
        return 3
    print(f"\nOK: peak RMS {max_rms:.3f} — capture is working.")
    return 0


def _transcribe(seconds: float = 30.0) -> int:
    """End-to-end smoke test: capture → Deepgram → print partials/finals."""
    api_key = os.environ.get("DEEPGRAM_API_KEY", "").strip()
    if not api_key:
        print("ERR: DEEPGRAM_API_KEY not set. Add it to .env", file=sys.stderr)
        return 1

    cap = AudioCapture()
    try:
        cap.start()
    except Exception as e:
        print(f"ERR: capture start failed: {e}", file=sys.stderr)
        return 2

    finals_collected: list = []
    last_partial_len = [0]

    def on_partial(text: str) -> None:
        # overwrite the same line for partials
        clear = " " * max(0, last_partial_len[0] - len(text))
        line = f"  …{text}"
        last_partial_len[0] = len(line)
        print(f"\r{line}{clear}", end="", flush=True)

    def on_final(text: str, confidence: float) -> None:
        # finalize on a new line, reset partial buffer
        clear = " " * last_partial_len[0]
        last_partial_len[0] = 0
        print(f"\r{clear}\r  ✓ [{confidence:.2f}] {text}")
        finals_collected.append(text)

    def on_error(err: str) -> None:
        print(f"\n  ⚠ {err}", file=sys.stderr)

    try:
        stream = DeepgramStream(
            cap, on_partial=on_partial, on_final=on_final, on_error=on_error
        )
    except Exception as e:
        print(f"ERR: Deepgram init failed: {e}", file=sys.stderr)
        cap.stop()
        return 3

    print(f"\nTranscribing {seconds:.0f}s. Speak / play audio. (Ctrl+C to stop)\n")
    try:
        stream.start()
        deadline = time.time() + seconds
        while time.time() < deadline:
            time.sleep(0.2)
    except KeyboardInterrupt:
        print()
    finally:
        try:
            stream.stop()
        finally:
            cap.stop()

    print(f"\nGot {len(finals_collected)} final transcript(s).")
    if not finals_collected:
        print("(no finals — was audio routed correctly? did Deepgram see speech?)")
        return 4
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Audio + STT probe for interview-assist Phase 1.")
    parser.add_argument("--probe", action="store_true", help="List devices and show 5s RMS levels")
    parser.add_argument("--transcribe", action="store_true", help="End-to-end Deepgram smoke test")
    parser.add_argument("--seconds", type=float, default=None, help="Override duration in seconds")
    args = parser.parse_args()
    if args.probe:
        return _probe(args.seconds if args.seconds is not None else 5.0)
    if args.transcribe:
        return _transcribe(args.seconds if args.seconds is not None else 30.0)
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
