"""Draw the fidelity packet set v1. Implements protocol/retired/fidelity-v1-prereg.md.

Usage: python fidelity_sample.py <lean-repo> <text-repo> <manifest-out.json>

<lean-repo> is a clone of AxiomMath/Stacks holding commit LEAN_COMMIT (a blobless clone is
enough; files are fetched one at a time as they are opened). <text-repo> holds
stacks/stacks-project at TEXT_COMMIT.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # so `python -I` finds the lib
import fidelity_lib as fl  # noqa: E402

SMOKE_FILES = {
    "StacksCore/Examples/Stacks09I8.lean",
    "StacksCore/Algebra/Split/CentralSimple.lean",
    "StacksCore/NumberTheory/Cyclotomic/Gal.lean",
}
CORE_SKIP_DIRS = {"Tactic", "Examples", "Counterexamples"}
PUBLICLY_REVIEWED = {
    "StacksFrontier/CategoryTheory/Sites/CoverLifting.lean",
    "StacksFrontier/CategoryTheory/Sites/Cocontinuous/CocontinuousAdjunction.lean",
}
QUOTAS = {"frontier-matched": 8, "frontier-ag": 4, "core": 12}
MAX_OPENED = 600
MAX_SIG_LINES = 60
RESERVED_IDS = {"K7", "M4", "Q2"}
ID_LETTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ"
ID_DIGITS = "23456789"


def second(path: str) -> str:
    parts = path.split("/")
    return parts[1] if len(parts) > 2 else ""


def frames(names: list[str]) -> dict[str, list[str]]:
    lean = [n for n in names if n.endswith(".lean")]
    core = [n for n in lean if n.startswith("StacksCore/") and second(n) not in CORE_SKIP_DIRS
            and second(n) and n not in SMOKE_FILES]
    shared = {second(n) for n in core}
    fr = [n for n in lean if n.startswith("StacksFrontier/") and n not in PUBLICLY_REVIEWED]
    out = {
        "core": core,
        "frontier-matched": [n for n in fr if second(n) in shared],
        "frontier-ag": [n for n in fr if second(n) == "AlgebraicGeometry"],
    }
    return {k: sorted(v, key=fl.key) for k, v in out.items()}


def pick(path: str, src: str, tags: dict[str, str], text_repo: str):
    """Return (choice, reason). choice is None when the file yields nothing."""
    decls = fl.parse_decls(fl.strip_comments(src))
    tag_count: dict[str, int] = {}
    for d in decls:
        for t, _ in fl.stacks_tags(d["attrs"]):
            tag_count[t] = tag_count.get(t, 0) + 1
    if not tag_count:
        return None, "no stacks attribute"
    reasons, eligible = [], []
    for d in decls:
        st = fl.stacks_tags(d["attrs"])
        if not st:
            continue
        if d["kind"] not in ("theorem", "lemma"):
            reasons.append("tagged %s" % d["kind"]); continue
        if len(st) != 1 or st[0][1]:
            reasons.append("several tags or part comment"); continue
        tag = st[0][0]
        if tag_count[tag] != 1:
            reasons.append("tag shared in file"); continue
        if d["sig"] is None or d["sig"].count("\n") + 1 > MAX_SIG_LINES:
            reasons.append("signature not delimited"); continue
        label = tags.get(tag)
        if label is None:
            reasons.append("tag not in pinned text"); continue
        stmt = fl.tag_statement(text_repo, label)
        if stmt is None or stmt[0] not in ("lemma", "proposition", "theorem"):
            reasons.append("tag is not a lemma, proposition or theorem"); continue
        eligible.append((fl.key(path + "#" + d["name"]), d, tag, label))
    if not eligible:
        return None, "; ".join(sorted(set(reasons)))
    eligible.sort(key=lambda e: e[0])
    _, d, tag, label = eligible[0]
    return {"decl": d["name"], "kind": d["kind"], "tag": tag, "label": label,
            "eligible_in_file": len(eligible)}, "kept"


def packet_id(path: str, used: set[str]) -> str:
    n = 0
    while True:
        h = bytes.fromhex(fl.key("id|%d|%s" % (n, path)))
        pid = ID_LETTERS[h[0] % len(ID_LETTERS)] + ID_DIGITS[h[1] % len(ID_DIGITS)]
        if pid not in used and pid not in RESERVED_IDS:
            used.add(pid)
            return pid
        n += 1


def main() -> None:
    lean_repo, text_repo, out = sys.argv[1:4]
    names = fl.git_tree(lean_repo, fl.LEAN_COMMIT)
    tags = fl.load_tags(text_repo)
    fr = frames(names)
    used: set[str] = set()
    manifest = {
        "set": "fidelity-v1", "seed": fl.SEED, "lean_commit": fl.LEAN_COMMIT,
        "text_commit": fl.TEXT_COMMIT,
        "frame_sizes": {k: len(v) for k, v in fr.items()},
        "packets": [], "opened": {},
    }
    for stratum, quota in QUOTAS.items():
        log, kept = [], 0
        for path in fr[stratum]:
            if kept >= quota or len(log) >= MAX_OPENED:
                break
            src = fl.git_show(lean_repo, fl.LEAN_COMMIT, path)
            choice, reason = pick(path, src, tags, text_repo)
            log.append({"path": path, "result": reason})
            if choice is None:
                continue
            kept += 1
            if stratum == "core":
                if kept <= 6:
                    role = "control-faithful"
                else:
                    role = "plant-base-claude" if kept % 2 == 1 else "plant-base-astra"
            else:
                role = "unknown"
            manifest["packets"].append({
                "id": packet_id(path, used), "stratum": stratum, "order": kept, "role": role,
                "path": path, **choice,
            })
        manifest["opened"][stratum] = log
        print(stratum, "opened", len(log), "kept", kept, file=sys.stderr)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
