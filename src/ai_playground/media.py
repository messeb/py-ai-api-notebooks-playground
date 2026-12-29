"""File helpers for images and audio."""

import base64
import mimetypes
import wave
from pathlib import Path

from ai_playground.env import REPO_ROOT

DATA_DIR = REPO_ROOT / "data"
OUTPUT_DIR = REPO_ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def b64(path: Path) -> str:
    """Return the file content as a base64 string."""
    return base64.b64encode(path.read_bytes()).decode("ascii")


def data_url(path: Path) -> str:
    """Return the file as a ``data:`` URL, the inline format most vision APIs accept."""
    mime_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime_type};base64,{b64(path)}"


def write_wav(path: Path, pcm: bytes, rate: int = 24_000) -> Path:
    """Wrap raw 16-bit mono PCM, the usual voice API output, in a playable WAV file."""
    with wave.open(str(path), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(rate)
        wav.writeframes(pcm)
    return path


def read_pcm(path: Path, rate: int = 24_000) -> bytes:
    """Return raw PCM from a 16-bit mono WAV file, checking the format voice APIs expect."""
    with wave.open(str(path), "rb") as wav:
        actual = (wav.getnchannels(), wav.getsampwidth(), wav.getframerate())
        if actual != (1, 2, rate):
            raise ValueError(f"expected 16-bit mono WAV at {rate} Hz, got {actual}")
        return wav.readframes(wav.getnframes())
