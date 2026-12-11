#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# ///
"""Copy our own prompt kits from Keypop, where they are edited, into packs/.

Pip often cannot fetch web pages, so he carries the prompts. Run this after a kit
changes in Keypop, then run scripts/build.py.

Usage: uv run scripts/sync_prompts.py
"""

import json
import urllib.request
from pathlib import Path

# card id in packs/ -> kit file name in Keypop
KITS = {
    "workplace-labs-top5": "workplace-labs-top5",
    "workplace-labs-thinking": "workplace-labs-thinking",
    "workplace-labs-hr": "workplace-labs-hr",
    "karpathy-agentic-coding": "karpathy-agentic-coding",
    "caveman-prompting": "caveman-prompting",
    "compound-engineering-prompts": "compound-engineering",
    "gstack-inspired": "gstack-inspired",
}
SOURCE = "https://raw.githubusercontent.com/Workplace-Labs/keypop/main/kits/{kit}.snippets.json"


def main() -> None:
    packs = Path(__file__).resolve().parent.parent / "packs"
    packs.mkdir(exist_ok=True)
    for card, kit in KITS.items():
        with urllib.request.urlopen(SOURCE.format(kit=kit), timeout=30) as response:
            prompts = json.load(response)
        (packs / f"{card}.json").write_text(json.dumps(prompts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{card}: {len(prompts)} prompts")


if __name__ == "__main__":
    main()
