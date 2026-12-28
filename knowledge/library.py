"""项目内的本地知识卡。默认只查询示例和当前项目。"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = ROOT / ".local" / "knowledge"


def find(project, keyword):
    paths = [ROOT / "knowledge/example.json", *sorted(PRIVATE.glob("*.json"))]
    for path in paths:
        card = json.loads(path.read_text(encoding="utf-8-sig"))
        if card["project"] == project and keyword.casefold() in str(card).casefold():
            yield card


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("project")
    cli.add_argument("keyword", nargs="?", default="")
    cli.add_argument("--init", action="store_true")
    args = cli.parse_args()
    if args.init:
        PRIVATE.mkdir(parents=True, exist_ok=True)
        card = dict(project=args.project, decision="", source="", checked="", revisit="")
        with (PRIVATE / "draft.json").open("x", encoding="utf8") as out:
            json.dump(card, out, ensure_ascii=False, indent=2)
    else:
        for match in find(args.project, args.keyword):
            print(json.dumps(match, ensure_ascii=False))
