"""Build review packets for the claimed errata: a brief, then for each tag the Stacks statement
as printed, the opening of its section, and excerpts of the library's documentation.

Usage: python fidelity_errata_batches.py <brief.md> <lean-repo> <text-repo> <errata.jsonl>
           <out-dir> <batch-size> <tag> ... | @file

Writes <out-dir>/E01/packet.md, E02/..., and <out-dir>/manifest.json (which tags are in which
packet, and how many excerpts each tag got). The packets are in the shape fidelity_batch.py
runs.

Excerpt choice, after the 0DS6 lesson (a paste that left out the file holding the example):
up to four per tag, at most one per docstring; docstrings of declarations first, then files
whose name says counterexample, erratum or "not"; identical excerpts are dropped.
"""
from __future__ import annotations

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_lib as fl  # noqa: E402

STRONG = re.compile(r"errat|gap in|counterexample|false|fails|incorrect|not true|cannot be "
                    r"dropped|wrong|corrected|as printed|printed", re.I)
NAMED = re.compile(r"Errat|Counterexample|Not[A-Z]|Refut")
DOC = re.compile(r"/-[-!](?:(?!-/).)*-/", re.S)
ENV = re.compile(r"\\begin\{(?:lemma|proposition|theorem|definition|remark|example|situation|"
                 r"equation)\}")
BEFORE, AFTER, PER_TAG = 1500, 1700, 4


def block(title: str, text: str) -> str:
    return "\n<<<<< BEGIN %s >>>>>\n%s\n<<<<< END %s >>>>>\n" % (title, text.strip("\n"), title)


def section_opening(text_repo: str, label: str) -> str:
    m = fl.LABEL_RE.match(label)
    if not m:
        return ""
    chapter, kind, name = m.groups()
    tex = fl._TEX_CACHE.get(chapter) or fl.git_show(text_repo, fl.TEXT_COMMIT, chapter + ".tex")
    at = tex.find("\\label{%s-%s}" % (kind, name))
    sec = tex.rfind("\\section{", 0, at)
    if at < 0 or sec < 0:
        return ""
    env = ENV.search(tex[sec:])
    end = sec + (env.start() if env else 1500)
    return tex[sec:min(end, sec + 2000)]


def excerpts(lean_repo: str, tag: str, rows: list[dict], cache: dict) -> list[tuple[str, str]]:
    mine = [r for r in rows if tag in r["tags"] and STRONG.search(r["phrase"])]
    mine.sort(key=lambda r: (r["where"] != "declaration", not NAMED.search(r["path"]),
                             r["path"]))
    out, seen_doc, seen_text = [], set(), set()
    for r in mine:
        if len(out) >= PER_TAG:
            break
        if r["path"] not in cache:
            cache[r["path"]] = fl.git_show(lean_repo, fl.LEAN_COMMIT, r["path"])
        best = None
        for m in DOC.finditer(cache[r["path"]]):
            if (r["path"], m.start()) in seen_doc:
                continue
            doc = " ".join(m.group(0).split())
            at = doc.lower().find(r["phrase"])
            if at < 0:
                continue
            if best is None or tag in doc:
                best = (m.start(), doc[max(0, at - BEFORE):at + AFTER])
                if tag in doc:
                    break
        if best is None or best[1][:240] in seen_text:
            continue
        seen_doc.add((r["path"], best[0]))
        seen_text.add(best[1][:240])
        out.append((r["path"].split("/")[-1] + ", " + r["where"] + " docstring", best[1]))
    return out


def main() -> None:
    brief, lean_repo, text_repo, errata, out_dir, size = sys.argv[1:7]
    size = int(size)
    tags: list[str] = []
    for a in sys.argv[7:]:
        tags += open(a[1:], encoding="utf-8").read().split() if a.startswith("@") else [a]
    labels = fl.load_tags(text_repo)
    rows = [json.loads(l) for l in open(errata, encoding="utf-8")]
    head = open(brief, encoding="utf-8").read().rstrip("\n")
    cache: dict = {}
    manifest = {"brief": os.path.basename(brief), "lean_commit": fl.LEAN_COMMIT,
                "text_commit": fl.TEXT_COMMIT, "packets": []}
    skipped = []
    sections = []
    for tag in tags:
        label = labels.get(tag)
        stmt = fl.tag_statement(text_repo, label) if label else None
        ex = excerpts(lean_repo, tag, rows, cache)
        if stmt is None or not ex:
            skipped.append((tag, "no statement" if stmt is None else "no excerpt"))
            continue
        part = ["\n## Tag %s (%s)\n" % (tag, label),
                block("Stacks text as printed, tag " + tag, stmt[1]),
                block("opening of the section that contains tag " + tag,
                      section_opening(text_repo, label) or "(none found)")]
        for title, text in ex:
            part.append(block("library documentation on tag %s, from %s (excerpt)"
                              % (tag, title), text))
        sections.append((tag, len(ex), "".join(part)))
    for n in range(0, len(sections), size):
        chunk = sections[n:n + size]
        pid = "E%02d" % (n // size + 1)
        order = "\n\nTags in this packet, in order: " + ", ".join(t for t, _, _ in chunk) + "\n"
        text = head + order + "".join(s for _, _, s in chunk) + "\n"
        os.makedirs(os.path.join(out_dir, pid), exist_ok=True)
        with open(os.path.join(out_dir, pid, "packet.md"), "w", encoding="utf-8",
                  newline="\n") as f:
            f.write(text)
        manifest["packets"].append({"id": pid, "chars": len(text),
                                    "tags": [{"tag": t, "excerpts": k} for t, k, _ in chunk]})
        print(pid, "tags", len(chunk), "chars", len(text))
    manifest["skipped"] = [{"tag": t, "why": w} for t, w in skipped]
    with open(os.path.join(out_dir, "manifest.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=1)
        f.write("\n")
    print("packets:", len(manifest["packets"]), "| tags included:", len(sections),
          "| skipped:", skipped)


if __name__ == "__main__":
    main()
