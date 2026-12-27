"""按原顺序输出启用的任务。"""
import argparse
import json
from pathlib import Path
import sys


def visible(items):
    """缺省 active 时保留任务，拒绝含糊的字符串和数值。"""
    if not isinstance(items, list):
        raise ValueError("expected an array of tasks")
    for i, item in enumerate(items):
        if not isinstance(item, dict) or not isinstance(item.get("active", True), bool):
            raise ValueError(f"task {i + 1}: expected object with optional boolean active")
    return [item for item in items if item.get("active", True)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        items = visible(json.loads(args.input.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    sys.stdout.buffer.write((json.dumps(items, ensure_ascii=False) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
