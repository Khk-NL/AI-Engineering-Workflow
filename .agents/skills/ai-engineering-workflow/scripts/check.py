"""校验需求契约和验收记录的对应关系，仅读取 JSON。"""
import argparse
import hashlib
from datetime import datetime
import json
import sys
from pathlib import Path


def require_text(row, *keys):
    for key in keys:
        value = row.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"expected text: {key}")


def index(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty list")
    result = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("expected an object")
        require_text(row, "id")
        key = row["id"].strip()
        if key in result:
            raise ValueError(f"duplicate id: {key}")
        result[key] = row
    return result


def revision(contract, results, base):
    files = contract.get("files")
    if not isinstance(files, list) or not files:
        raise ValueError("manual cases require files")
    auto = {c["id"].strip() for c in contract["cases"] if c.get("mode") == "auto"}
    automatic = [r for r in results if r["id"].strip() in auto]
    hashes = {}
    for name in files:
        if not isinstance(name, str) or not name.strip() or Path(name).is_absolute():
            raise ValueError("expected relative file name")
        path = (base / name).resolve()
        if not path.is_relative_to(base.resolve()) or not path.is_file():
            raise ValueError(f"invalid review file: {name}")
        hashes[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    data = json.dumps([contract, automatic, hashes], sort_keys=True)
    return hashlib.sha256(data.encode()).hexdigest()


def check(contract, results, base):
    if not isinstance(contract, dict):
        raise ValueError("expected a contract object")
    require_text(contract, "goal", "scope", "owner")
    cases = index(contract.get("cases"))
    if "stories" in contract or any("story" in case for case in cases.values()):
        stories = index(contract.get("stories"))
        for story in stories.values():
            require_text(story, "role", "goal", "benefit")
        covered = set()
        for key, case in cases.items():
            require_text(case, "story")
            ref = case["story"].strip()
            if ref not in stories:
                raise ValueError(f"{key}: unknown story {ref}")
            covered.add(ref)
        missing = stories.keys() - covered
        if missing:
            raise ValueError(f"stories without acceptance cases: {sorted(missing)}")
    records = index(results)
    diff = cases.keys() ^ records.keys()
    if diff:
        raise ValueError(f"unmatched ids: {sorted(diff)}")
    pending = []
    version = None
    for key, case in cases.items():
        require_text(case, "given", "when", "then")
        if case.get("mode") not in ("auto", "manual"):
            raise ValueError(f"{key}: expected auto or manual")
        row = records[key]
        status = row.get("status")
        if status not in ("pass", "fail", "pending"):
            raise ValueError(f"{key}: invalid status")
        if status != "pending":
            require_text(row, "evidence", "reviewer")
        if case["mode"] == "manual":
            version = version or revision(contract, results, base)
            if status != "pending":
                require_text(row, "revision", "reviewedAt")
                if row.get("role") != "human" or row["reviewer"].strip().lower() in (
                        "ai", "ai 自测", "codex", "bot"):
                    raise ValueError(f"{key}: human review required")
                if datetime.fromisoformat(row["reviewedAt"].replace("Z", "+00:00")).tzinfo is None:
                    raise ValueError(f"{key}: timezone required")
                if row["revision"] != version:
                    pending.append(f"{key}: stale review")
                    continue
        if status != "pass":
            pending.append(f"{key}: {status}")
    return pending, version


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contract", type=Path)
    parser.add_argument("results", type=Path)
    parser.add_argument("--prepare", type=Path, help="create a new offline review page")
    args = parser.parse_args()
    try:
        contract = json.loads(args.contract.read_text(encoding="utf-8-sig"))
        results = json.loads(args.results.read_text(encoding="utf-8-sig"))
        pending, version = check(contract, results, args.contract.parent)
        if args.prepare:
            if not version:
                raise ValueError("add a manual case first")
            template = Path(__file__).resolve().parents[1] / "assets/review"
            data = json.dumps(dict(contract=contract, results=results, revision=version))
            page = (template / "index.html").read_text(encoding="utf8")
            for source in ("vendor/pico.min.css", "style.css", "app.js"):
                page = page.replace("/*" + source + "*/", (template / source).read_text(encoding="utf8"))
            page = page.replace("/*DATA*/", data.replace("<", "\\u003c"))
            args.prepare.parent.mkdir(parents=True, exist_ok=True)
            with args.prepare.open("x", encoding="utf8") as out:
                out.write(page)
            print("Prepared", args.prepare, version)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2
    print("\n".join(pending) if pending else "All cases recorded as pass.")
    return int(bool(pending))


if __name__ == "__main__":
    sys.exit(main())
