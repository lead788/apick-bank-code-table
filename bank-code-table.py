#!/usr/bin/env python3
"""금융기관 코드표 내보내기 — 금융기관 코드·이름 표를 내려받아 CSV 로 저장합니다. 정산 시스템 코드 매핑에 씁니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
