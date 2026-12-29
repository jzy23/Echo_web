"""Build web MP4s from archived sources; requires FFmpeg or imageio-ffmpeg.

Run locally after prepare_cases.py, before the Vue production build.
Original recordings under 素材/ are never modified.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "frontend/public/media"
ARCHIVE = ROOT / "素材/视频文件"


def ffmpeg_path():
    executable = os.environ.get("FFMPEG_BINARY") or shutil.which("ffmpeg")
    if executable:
        return executable
    import imageio_ffmpeg  # Optional local tooling, not a server dependency.
    return imageio_ffmpeg.get_ffmpeg_exe()


def sources():
    for name, original in {
        "vehicle-comparison": "车型对比分析", "tracked-vehicle": "履带车动力学仿真",
        "extraterrestrial-vehicle": "地外车动力学仿真", "embodied-robot": "具身机器人动力学仿真",
    }.items():
        yield ARCHIVE / f"{original}.mp4", MEDIA / f"{name}.mp4", False
    for name, original in {
        "scene-editing": "场景编辑", "opendrive-scene": "加载opendrive高度图道路及场景",
        "articulated-bus-turn": "铰链公交车90°转弯", "sports-car-dlc": "跑车双移线",
        "suv-fishhook": "suv鱼钩转向", "body-impact": "弹塑性与自接触",
    }.items():
        yield ARCHIVE / f"新建文件夹/{original}.mp4", MEDIA / f"cases/{name}.mp4", True
    for name, original in {
        "wheel-travel": "前桥平行轮跳", "suspension-tuning": "前桥悬架联合调校",
        "shell-statics": "带筋壳体静力分析",
    }.items():
        yield ARCHIVE / f"agent/{original}.mp4", MEDIA / f"agent/{name}.mp4", True
    for directory in sorted((ARCHIVE / "EchoMBDS-View-42").glob("[0-9][0-9]")):
        for name in ("session.mp4", "motion.mp4"):
            yield directory / name, MEDIA / "mbds" / directory.name / name, True


def run(arguments):
    result = subprocess.run(arguments, capture_output=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError(result.stderr[-4000:])
    return result


def duration(ffmpeg, path):
    result = subprocess.run([ffmpeg, "-hide_banner", "-i", str(path)], capture_output=True,
                            encoding="utf-8", errors="replace")
    match = re.search(r"Duration: (\d+):(\d+):([\d.]+)", result.stderr)
    if not match:
        raise RuntimeError(f"Cannot read duration: {path}")
    h, m, s = map(float, match.groups())
    return h * 3600 + m * 60 + s


def faststart(path):
    boxes = []
    with path.open("rb") as handle:
        while header := handle.read(8):
            size, kind = struct.unpack(">I4s", header)
            header_size = 8
            if size == 1:
                size = struct.unpack(">Q", handle.read(8))[0]
                header_size = 16
            boxes.append(kind)
            if size == 0:
                break
            handle.seek(size - header_size, 1)
    return b"moov" in boxes and b"mdat" in boxes and boxes.index(b"moov") < boxes.index(b"mdat")


def optimize(ffmpeg, item):
    source, target, encode = item
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(".tmp.mp4")
    seconds = duration(ffmpeg, source)
    common = [ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", str(source),
              "-map", "0:v:0", "-map", "0:a?", "-map_metadata", "-1"]
    try:
        if encode:
            # Retain native dimensions and timestamps so engineering text stays legible
            # and sparse screen recordings do not gain duplicate frames.
            run(common + ["-c:v", "libx264", "-preset", "medium", "-crf", "26",
                          "-maxrate", "900k", "-bufsize", "900k", "-pix_fmt", "yuv420p",
                          "-fps_mode", "vfr", "-force_key_frames", "expr:gte(t,n_forced*2)",
                          "-threads", "2", "-c:a", "copy", "-movflags", "+faststart", str(temporary)])
        if not encode or temporary.stat().st_size >= source.stat().st_size:
            # Already tiny media gets a lossless faststart remux instead.
            encode = False
            run(common + ["-c", "copy", "-movflags", "+faststart", str(temporary)])
        output_duration = duration(ffmpeg, temporary)
        if abs(output_duration - seconds) > 0.15 or not faststart(temporary):
            raise RuntimeError(f"Duration/faststart check failed: {source}")
        try:
            temporary.replace(target)
        except PermissionError:
            # Windows preview servers may hold a read handle without delete sharing.
            shutil.copyfile(temporary, target)
        entry = dict(path=target.relative_to(MEDIA).as_posix(),
                     source=source.relative_to(ROOT).as_posix(),
                     source_bytes=source.stat().st_size, bytes=target.stat().st_size,
                     duration=output_duration, average_kbps=round(target.stat().st_size * 8 / output_duration / 1000, 1),
                     method="h264-crf26-vbv900k" if encode else "copy-faststart",
                     source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                     sha256=hashlib.sha256(target.read_bytes()).hexdigest(), faststart=True)
        print(f"{entry['path']}: {entry['source_bytes']} -> {entry['bytes']} bytes", flush=True)
        return entry
    finally:
        temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    ffmpeg = ffmpeg_path()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        entries = list(pool.map(lambda item: optimize(ffmpeg, item), sources()))
    report = dict(profile="h264-crf26-vbv900k-native-resolution-faststart", files=entries,
                  source_bytes=sum(item["source_bytes"] for item in entries),
                  bytes=sum(item["bytes"] for item in entries))
    (ROOT / "tools/video-manifest.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Total: {report['source_bytes']} -> {report['bytes']} bytes", flush=True)


if __name__ == "__main__":
    main()
