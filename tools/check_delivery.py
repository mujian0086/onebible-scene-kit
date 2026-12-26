"""Read-only technical delivery check. Requires Python 3.9+, ffmpeg and ffprobe."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import re
import subprocess


def check(value, message):
    if not value:
        raise ValueError(message)


def run(args):
    result = subprocess.run(args, capture_output=True, text=True, errors="replace")
    if result.returncode:
        raise RuntimeError(result.stderr[-1400:])
    return result


def milliseconds(stamp):
    match = re.fullmatch(r"(\d{2}):([0-5]\d):([0-5]\d),(\d{3})", stamp)
    check(match, "Bad SRT timestamp " + stamp)
    h, m, s, ms = map(int, match.groups())
    return ((60*h+m)*60+s)*1000+ms


def captions(text, duration):
    blocks = re.split(r"\n[ \t]*\n+", text.strip())
    end = 0
    for i, block in enumerate(blocks, 1):
        lines = block.splitlines()
        check(len(lines) >= 3 and lines[0] == str(i) and any(x.strip() for x in lines[2:]), f"Bad cue {i}")
        a, b = map(milliseconds, lines[1].split(" --> "))
        check(end <= a < b <= duration*1000+1, f"Overlap or time range at cue {i}")
        end = b
    return len(blocks)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("movie", type=Path)
    p.add_argument("--srt", type=Path)
    p.add_argument("--size", required=True)
    p.add_argument("--fps", type=Fraction, required=True)
    p.add_argument("--frames", type=int, required=True)
    args = p.parse_args()
    file = str(args.movie.resolve(strict=True))
    result = run(["ffprobe","-v","error","-count_frames","-show_streams","-of","json",file])
    check(not result.stderr.strip(), result.stderr)
    streams = json.loads(result.stdout)["streams"]
    video, = [s for s in streams if s["codec_type"] == "video"]
    audio, = [s for s in streams if s["codec_type"] == "audio"]
    check(f"{video['width']}x{video['height']}" == args.size, "Size mismatch")
    check(Fraction(video["avg_frame_rate"]) == args.fps, "Average FPS mismatch")
    check(int(video["nb_read_frames"]) == args.frames, "Decoded frame count mismatch")
    target = float(args.frames/args.fps)
    for s in (video, audio):
        check(abs(float(s["duration"])-target) <= 1/args.fps, "A/V duration mismatch")
    check(abs(float(video["start_time"])-float(audio["start_time"])) <= 1/args.fps, "A/V start offset")
    log = run(["ffmpeg","-nostdin","-hide_banner","-nostats","-xerror","-i",file,
               "-map","0:v:0","-map","0:a:0","-af","volumedetect","-f","null","-"]).stderr
    peak = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?) dB", log)
    check(peak and float(peak[1]) > -90, "Missing or effectively silent audio")
    if args.srt:
        print("SRT cues", captions(args.srt.read_text(encoding="utf-8-sig"),target))
    print("PASS",args.size,args.fps,args.frames,target,video["codec_name"],audio["codec_name"],
          audio["sample_rate"],audio["channels"],"sample peak dBFS",peak[1])


if __name__ == "__main__":
    main()
