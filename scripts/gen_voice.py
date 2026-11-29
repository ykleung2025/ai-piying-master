#!/usr/bin/env python3
"""Generate the Cantonese MP3 clips the game speaks.

Voice: zh-HK-HiuMaanNeural
Rate: -8% (a little slower than this voice's default, so the lines sound
warmer and less rushed for K1–K3 children).

The line-to-filename map below is the source of truth. index.html plays
audio/<key>.mp3 for the same lines.

Install and run from the repository root:

  python3 -m venv .venv
  .venv/bin/pip install -r requirements.txt
  .venv/bin/python scripts/gen_voice.py
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

VOICE = "zh-HK-HiuMaanNeural"
RATE = "-8%"

# Spoken lines after 站立 was removed as a playable level.
LINES = {
    "raise": "舉高把劍呀！",
    "swing": "揮揮把劍呀！",
    "squat": "蹲低少少呀！",
    "oneleg": "提起一隻腳呀！",
    "kick": "踢高一隻腳呀！",
    "count_3": "三",
    "count_2": "二",
    "count_1": "一",
    "count_go": "開始",
    "pass": "好叻呀，過關喇！",
    "complete": "全部做完喇，好叻呀！",
    "cheer_3": "表現出色！繼續挑戰更高分！",
    "cheer_2": "做得好！再穩一穩就更棒！",
    "cheer_1": "有進步！睇清楚示範再試一次！",
}


async def render_all(out_dir: Path) -> None:
    import edge_tts

    out_dir.mkdir(parents=True, exist_ok=True)
    for key, text in LINES.items():
        dest = out_dir / f"{key}.mp3"
        communicate = edge_tts.Communicate(text, VOICE, rate=RATE)
        await communicate.save(str(dest))
        print(f"{dest.relative_to(out_dir.parent)}  {text}")


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    out_dir = root / "audio"
    try:
        asyncio.run(render_all(out_dir))
    except ModuleNotFoundError:
        print("edge-tts is not installed.", file=sys.stderr)
        print("From the repository root, run:", file=sys.stderr)
        print("  python3 -m venv .venv", file=sys.stderr)
        print("  .venv/bin/pip install -r requirements.txt", file=sys.stderr)
        print("  .venv/bin/python scripts/gen_voice.py", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
