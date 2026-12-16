"""Lock a ranking without a key, then validate the board and sources before reveal."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def require(value, message):
    if not value:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    for name in ("lock", "reveal"):
        p = actions.add_parser(name)
        p.add_argument("--board", type=Path, required=True)
        p.add_argument("--record", type=Path, required=True)
        if name == "lock":
            p.add_argument("--reviewer", required=True)
            p.add_argument("--rank", nargs="+", type=int, required=True)
            p.add_argument("--notes", required=True)
        else:
            p.add_argument("--key", required=True, type=Path)
            p.add_argument("--maker", required=True)
            p.add_argument("--receipt", required=True)
            p.add_argument("--evidence", help="不同评审主体、仅见匿名板与先评后揭的可核实回执")
            p.add_argument("--exposed", action="store_true", help="制作方自评、身份或对照表提前可见")
    a = parser.parse_args()
    try:
        board = a.board.resolve(strict=True)
        if a.action == "lock":
            require(a.reviewer.strip() and a.notes.strip(), "需评审人和实评意见")
            require(len(a.rank) == len(set(a.rank)) and min(a.rank) > 0, "排名无效")
            event = dict(board_sha256=sha(board), reviewer=a.reviewer.strip(), rank=a.rank,
                         notes=a.notes, locked_at=datetime.now(timezone.utc).isoformat())
            a.record.parent.mkdir(parents=True, exist_ok=True)
            with a.record.open("x", encoding="utf-8") as out:
                json.dump(event, out, ensure_ascii=False, indent=2)
            print(sha(a.record))
            return
        require(sha(a.record) == a.receipt, "排名与先前的回执不同")
        event = load(a.record)
        require(board.parent not in a.key.resolve().parents, "对照表不能位于评审目录")
        key = load(a.key)
        require(key.get("blind") and not key.get("incomplete"), "非盲板或诊断板不得揭盲")
        require(sha(board) == event["board_sha256"] == key.get("board_sha256"), "板已换版，重新评审")
        tiles = key["tiles"]
        require(all("#"+str(i) in tiles for i in event["rank"]), "未知编号")
        require(len(event["rank"]) >= min(3, len(tiles)), "需要前三名或全部可用编号")
        for tile in tiles.values():
            require(sha(tile["path"]) == tile["sha256"], "原件已换版，重新评审")
        independent = (a.maker.strip() and a.maker.strip().casefold() != event["reviewer"].casefold()
                       and not a.exposed and (a.evidence or "").strip()
                       and any(t["kind"] == "reference" for t in tiles.values()))
        print(json.dumps({"status": "独立评审待核回执" if independent else "自检",
                          "receipt": a.receipt, "evidence": a.evidence,
                          "candidates": [n for n,t in tiles.items() if t["kind"] == "candidate"],
                          "ranking": event["rank"]}, ensure_ascii=False))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
