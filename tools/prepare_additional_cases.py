"""Prepare the six additional case videos and real 960px covers from the archive."""
import json

from optimize_videos import ROOT, ffmpeg_path, optimize, run, sources


COVER_SECONDS = {
    "sports-car-dlc": 38.9,
    "suv-fishhook": 33.3,
    "articulated-bus-turn": 39,
    "scene-editing": 31.6,
    "opendrive-scene": 17.1,
    "body-impact": 17.1,
}


def main():
    ffmpeg = ffmpeg_path()
    entries = []
    for source, target, encode in sources():
        if target.stem not in COVER_SECONDS:
            continue
        entries.append(optimize(ffmpeg, (source, target, encode)))
        run([ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
             "-ss", str(COVER_SECONDS[target.stem]), "-i", str(source),
             "-frames:v", "1", "-vf", "scale=960:-2", "-q:v", "3",
             str(target.with_suffix(".jpg"))])
    manifest = ROOT / "tools/video-manifest.json"
    report = json.loads(manifest.read_text(encoding="utf-8"))
    replaced = {entry["path"] for entry in entries}
    report["files"] = [entry for entry in report["files"] if entry["path"] not in replaced] + entries
    for key in ("source_bytes", "bytes"):
        report[key] = sum(entry[key] for entry in report["files"])
    manifest.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
