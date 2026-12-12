"""Creative files as image blocks: images downscaled, videos sampled into frames with ffmpeg."""

import base64
import subprocess
from pathlib import Path

from agent.data import DATASET

CACHE = Path(__file__).resolve().parents[1] / ".cache" / "frames"
MAX_WIDTH = 768


def media_paths(media_path: str) -> list[Path]:
    """The catalog stores one path, or several (a carousel) separated by newlines."""
    return [DATASET / p.strip() for p in (media_path or "").splitlines() if p.strip()]


def video_duration_s(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0",
         str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


def _jpeg(src: Path, dest: Path, seek_s: float | None = None) -> Path:
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        cmd = ["ffmpeg", "-v", "error", "-y"]
        if seek_s is not None:
            cmd += ["-ss", f"{seek_s:.3f}"]
        cmd += ["-i", str(src), "-frames:v", "1", "-vf", f"scale='min({MAX_WIDTH},iw)':-2", "-q:v", "4", str(dest)]
        subprocess.run(cmd, capture_output=True, check=True)
    return dest


def image_block(path: Path) -> dict:
    data = base64.standard_b64encode(path.read_bytes()).decode("utf-8")
    return {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": data}}


def still(path: Path) -> dict:
    return image_block(_jpeg(path, CACHE / f"{path.stem}.jpg"))


def frame(path: Path, at_s: float) -> dict:
    """A frame near at_s; seeks too close to the end yield no frame, so step back up to 1s."""
    for seek in (at_s, max(0.0, at_s - 0.5), max(0.0, at_s - 1.0)):
        dest = CACHE / f"{path.stem}_{int(seek * 1000)}.jpg"
        try:
            _jpeg(path, dest, seek_s=seek)
        except subprocess.CalledProcessError:
            continue
        if dest.exists() and dest.stat().st_size:
            return image_block(dest)
    raise RuntimeError(f"could not extract a frame near {at_s}s from {path.name}")
