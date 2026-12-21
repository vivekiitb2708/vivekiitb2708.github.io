"""Flash / tone alignment for short CFR calibration clips."""
import argparse
import json
import subprocess
from fractions import Fraction
from pathlib import Path

import numpy as np

RATE = 48000


def run(*args):
    return subprocess.run(args, check=True, stdout=subprocess.PIPE).stdout


def fixture(path, delay_ms=0, fps=25, silent=False):
    """Create two seconds of lossless video and PCM with a marker at 1 s."""
    start = RATE + round(delay_ms * RATE / 1000)
    if not 0 <= start <= 2 * RATE - 2400:
        raise ValueError("Tone would fall outside clip")
    samples = np.zeros(2 * RATE, dtype="<i2")
    if not silent:
        samples[start:start+2400] = 24000 * np.sin(2*np.pi*1000*np.arange(2400)/RATE)
    video = f"color=black:s=320x180:r={fps}:d=2,drawbox=color=white:t=fill:enable='eq(n,{fps})'"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", video,
                    "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", "-",
                    "-c:v", "ffv1", "-c:a", "pcm_s16le", str(path)],
                   input=samples.tobytes(), check=True)


def inspect(path, limit=40):
    if not np.isfinite(limit) or limit < 0:
        raise ValueError("Use a finite nonnegative limit")
    src = str(Path(path).resolve())
    streams = json.loads(run("ffprobe", "-v", "error", "-show_streams",
                             "-of", "json", src))["streams"]
    video, audio = [next((s for s in streams if s["codec_type"] == t), None)
                    for t in ("video", "audio")]
    if not video or not audio:
        raise ValueError("Both audio and video are required")
    fps = Fraction(video["avg_frame_rate"])
    if fps <= 0 or fps != Fraction(video["r_frame_rate"]):
        raise ValueError("Expected constant frame rate")
    cmd = ["ffmpeg", "-v", "error", "-xerror", "-i", src, "-t", "10"]
    raw = run(*cmd, "-map", "0:v:0", "-vf", "scale=32:18,format=gray",
              "-fps_mode", "passthrough", "-f", "rawvideo", "-")
    luma = np.frombuffer(raw, np.uint8).reshape(-1, 576).mean(axis=1)
    samples = np.frombuffer(run(*cmd, "-map", "0:a:0", "-ac", "1", "-ar",
                                str(RATE), "-f", "f32le", "-"), "<f4")
    flashes = np.flatnonzero(luma > 200)
    # First 1 ms block with enough energy to reject isolated quiet samples.
    blocks = samples[:samples.size//48*48].reshape(-1, 48)
    tone = np.flatnonzero(np.mean(blocks**2, axis=1) > .04)
    if len(flashes) != 1 or not len(tone):
        raise ValueError("Expected one bright frame and an audible marker")
    flash_ms = float(video["start_time"])*1000 + int(flashes[0])*1000/float(fps)
    tone_ms = float(audio["start_time"])*1000 + int(tone[0])
    delta = round(tone_ms - flash_ms, 3)
    return dict(fps=float(fps), flash_ms=round(flash_ms, 3), tone_ms=round(tone_ms, 3),
                offset_ms=delta, limit_ms=limit, passed=abs(delta) <= limit)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--limit", type=float, default=40)
    args = parser.parse_args()
    try:
        result = inspect(args.file, args.limit)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["passed"] else 1)
