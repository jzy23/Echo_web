"""Prepare portable web media and metadata from the archived demonstration sources."""
import csv
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / '素材/视频文件/EchoMBDS-View-42'
DEST = ROOT / 'frontend/public/media/mbds'


def main():
    cases = []
    groups = {
        '车辆与悬架': {13, 15, 21, 23, 24, 27, 39},
        '机器人': {14, 25, 26, 31, 34},
        '基础运动': {1, 2, 3, 4, 5, 6, 7, 16, 35, 36, 37, 41},
    }
    with (SOURCE / 'summary.csv').open(encoding='utf-8-sig', newline='') as handle:
        for row in csv.DictReader(handle):
            number = row['编号']
            target = DEST / number
            target.mkdir(parents=True, exist_ok=True)
            for name in ('poster.jpg', 'session.mp4', 'motion.mp4'):
                shutil.copyfile(SOURCE / number / name, target / name)
            cases.append(dict(
                id=number, title=row['案例'], project=row['工程名'],
                category=next((key for key, ids in groups.items() if int(number) in ids), '机构与传动'),
                duration=int(row['仿真时长(s)']), steps=int(row['积分步']), warning=row['备注'],
            ))
    (ROOT / 'frontend/src/config/cases.json').write_text(
        json.dumps(cases, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    agent_dest = ROOT / 'frontend/public/media/agent'
    agent_dest.mkdir(parents=True, exist_ok=True)
    for source, name in [('前桥平行轮跳', 'wheel-travel'), ('前桥悬架联合调校', 'suspension-tuning'), ('带筋壳体静力分析', 'shell-statics')]:
        shutil.copyfile(ROOT / f'素材/视频文件/agent/{source}.mp4', agent_dest / f'{name}.mp4')
    print(f'Prepared {len(cases)} instances and 3 EchoAgent recordings.')
    print('Before building Vue, run tools/optimize_videos.py to generate bandwidth-optimized MP4s and refresh the video manifest.')


if __name__ == '__main__':
    main()
