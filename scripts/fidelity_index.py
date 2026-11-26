"""Index the whole Lean library at the pinned commit: every declaration that carries a Stacks
tag, every `add_to_stacks` registration, and where every definition lives.

Usage: python fidelity_index.py <lean-repo> <out-dir>

Needs the file contents in the local object store (a full fetch, no checkout). Writes
  tags.jsonl   one row per (declaration, tag): path, tier, kind, full name, tag, part comment
  added.jsonl  one row per `add_to_stacks` line (a tag registered on a Mathlib declaration)
  imports.jsonl  [path, [paths of the project files it imports]]
  defs.tsv     last name component, full name, kind, path  for def/abbrev/structure/class/inductive
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_lib as fl  # noqa: E402

DEF_KINDS = ("def", "abbrev", "structure", "class", "inductive")
IMPORT_RE = re.compile(r"^(?:public\s+)?import\s+(Stacks(?:Core|Frontier)\.[\w.']+)", re.M)
ADD_RE = re.compile(r'^\s*add_to_stacks\s+([0-9A-Z]{4})\s+(\S+)(?:\s+"([^"]*)")?', re.M)
SCOPE_OPEN = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:public|private|noncomputable)\s+)*"
                        r"(namespace|section)\b[ \t]*(\S*)", re.M)
SCOPE_ANY = re.compile(r"^(?:(?:@\[[^\]]*\]\s*)?(?:(?:public|private|noncomputable)\s+)*"
                       r"(namespace|section)\b[ \t]*(\S*)|(end)\b)", re.M)


def namespaces_at(src: str, upto: int, cache: dict) -> list[str]:
    """Open namespaces at an offset. `cache` holds the scope events of the file."""
    if "ev" not in cache:
        ev = []
        for m in SCOPE_ANY.finditer(src):
            if m.group(3):
                ev.append((m.start(), "end", None))
            else:
                ev.append((m.start(), m.group(1), m.group(2)))
        cache["ev"] = ev
    stack: list = []
    for pos, kind, name in cache["ev"]:
        if pos >= upto:
            break
        if kind == "end":
            if stack:
                stack.pop()
        else:
            stack.append(name if kind == "namespace" else None)
    return [n for n in stack if n]


def cat_batch(repo: str, paths: list[str]):
    """Yield (path, text) for each path at the pinned commit, through one git process."""
    proc = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE)
    for path in paths:
        proc.stdin.write(("%s:%s\n" % (fl.LEAN_COMMIT, path)).encode("utf-8"))
        proc.stdin.flush()
        head = proc.stdout.readline().decode("utf-8").split()
        if len(head) < 3 or head[1] != "blob":
            yield path, None
            continue
        data = proc.stdout.read(int(head[2]))
        proc.stdout.read(1)
        yield path, data.decode("utf-8", "replace")
    proc.stdin.close()
    proc.wait()


def work(args):
    repo, paths = args
    tags, added, defs, imports = [], [], [], []
    for path, raw in cat_batch(repo, paths):
        if raw is None:
            continue
        imports.append((path, [m.replace(".", "/") + ".lean" for m in IMPORT_RE.findall(raw)]))
        has_tag = "stacks" in raw
        src = fl.strip_comments(raw)
        cache: dict = {}
        tier = path.split("/")[0]
        for d in fl.parse_decls(src):
            st = fl.stacks_tags(d["attrs"]) if has_tag else []
            if not st and d["kind"] not in DEF_KINDS:
                continue
            ns = namespaces_at(src, d["start"], cache)
            name = d["name"]
            full = name[7:] if name.startswith("_root_.") else ".".join(ns + [name]) if name else ""
            if d["kind"] in DEF_KINDS and name:
                defs.append((full.split(".")[-1], full, d["kind"], path))
            for tag, part in st:
                m = re.search(r'stacks\s+%s\s+"([^"]*)"' % tag, d["attrs"])
                tags.append({"path": path, "tier": tier, "kind": d["kind"], "name": full,
                             "tag": tag, "part": m.group(1) if m else None,
                             "sig_lines": (d["sig"].count("\n") + 1) if d["sig"] else None})
        if has_tag:
            for m in ADD_RE.finditer(src):
                added.append({"path": path, "tier": tier, "tag": m.group(1),
                              "name": m.group(2), "part": m.group(3)})
    return tags, added, defs, imports


def main() -> None:
    repo, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    names = [n for n in fl.git_tree(repo, fl.LEAN_COMMIT)
             if n.endswith(".lean") and n.startswith(("StacksCore/", "StacksFrontier/"))]
    n_proc = min(24, os.cpu_count() or 4)
    chunk = 400
    jobs = [(repo, names[i:i + chunk]) for i in range(0, len(names), chunk)]
    nt = na = nd = 0
    with Pool(n_proc) as pool, \
            open(os.path.join(out, "tags.jsonl"), "w", encoding="utf-8", newline="\n") as ft, \
            open(os.path.join(out, "added.jsonl"), "w", encoding="utf-8", newline="\n") as fa, \
            open(os.path.join(out, "imports.jsonl"), "w", encoding="utf-8", newline="\n") as fi, \
            open(os.path.join(out, "defs.tsv"), "w", encoding="utf-8", newline="\n") as fd:
        for done, (tags, added, defs, imports) in enumerate(
                pool.imap_unordered(work, jobs), 1):
            for path, mods in imports:
                fi.write(json.dumps([path, mods]) + "\n")
            for r in tags:
                ft.write(json.dumps(r, ensure_ascii=False) + "\n")
            for r in added:
                fa.write(json.dumps(r, ensure_ascii=False) + "\n")
            for r in defs:
                fd.write("\t".join(r) + "\n")
            nt += len(tags); na += len(added); nd += len(defs)
            if done % 20 == 0:
                print("chunks", done, "/", len(jobs), file=sys.stderr, flush=True)
    print("files", len(names), "tagged declarations", nt, "add_to_stacks", na, "definitions", nd)


if __name__ == "__main__":
    main()
