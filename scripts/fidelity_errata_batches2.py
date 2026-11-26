"""Build review packets for the second errata pass: a fixed plan of batches, attribute comments
pasted as documentation, and supplied excerpts for some tags.

Usage: python fidelity_errata_batches2.py <brief.md> <lean-repo> <text-repo> <errata.jsonl>
           <errata-attrs.jsonl> <plan.json> <out-dir>

plan.json: {"prefix": "F",
            "batches": [["TAG", ...], ...],          tags of each packet, in packet order
            "supplied": {"TAG": [{"title": "File.lean, declaration docstring", "text": "..."}]},
            "borrow": {"TAG": "OTHER"}}              use OTHER's docstring rows for TAG

What it adds to fidelity_errata_batches.py:

- The batches and the order inside each come from the plan, so a caller can place items where
  it wants them. The packet says nothing about why an item is there.
- For every tag, the comments the library attaches to its tag attribute
  (`@[stacks TAG "..."]`) are pasted in full when they match a claim pattern (the rows of
  errata-attrs.jsonl), at most two per tag. Tag 053U showed a claim can live there alone.
- A tag with no docstring excerpt (found by the attribute scan only) also gets the docstring
  of the declaration that carries the attribute, cut like any other excerpt.
- "supplied" replaces the library excerpts of a tag by the given blocks, under the same block
  titles as real excerpts. "borrow" is for a claim about a tag that no declaration carries,
  made in a docstring filed under another tag (053I, in the file of 0BBJ).

Writes <out-dir>/<id>/packet.md and <out-dir>/manifest.json. The manifest records, per tag,
how many blocks of each kind were pasted; it does not record why a tag is in a packet.
"""
from __future__ import annotations

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_errata as fe  # noqa: E402
import fidelity_errata_attrs as fa  # noqa: E402
import fidelity_errata_batches as fb  # noqa: E402
import fidelity_lib as fl  # noqa: E402

ATTR_MAX, ATTR_CHARS, DOC_CHARS, SECTION_CHARS = 2, 2400, 3200, 7000
DOC_BEFORE = re.compile(r"/--(?:(?!-/).)*-/\s*$", re.S)


def attr_blocks(lean_repo: str, tag: str, attr_rows: list[dict], cache: dict,
                want_doc: bool) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """(attribute-comment blocks, docstring blocks of the declarations carrying them)."""
    comments, docs, seen = [], [], set()
    for path in sorted({r["path"] for r in attr_rows if r["tag"] == tag}):
        if path not in cache:
            cache[path] = fl.git_show(lean_repo, fl.LEAN_COMMIT, path)
        src = cache[path]
        for m in fa.ATTR.finditer(src):
            if m.group(1) != tag:
                continue
            comment = " ".join(re.sub(r"\\\s*\n\s*", "", m.group(2)).split())
            if not (fe.CLAIM.search(comment) or fa.EXTRA.search(comment)):
                continue
            if comment[:200] in seen or len(comments) >= ATTR_MAX:
                continue
            seen.add(comment[:200])
            name = path.split("/")[-1]
            if len(comment) > ATTR_CHARS:
                comment = comment[:ATTR_CHARS] + " [... cut here ...]"
            comments.append((name + ", comment on the tag attribute", comment))
            if want_doc:
                d = DOC_BEFORE.search(src[:m.start()])
                if d:
                    doc = " ".join(d.group(0).split())
                    if len(doc) > DOC_CHARS:
                        doc = doc[:DOC_CHARS]
                    docs.append((name + ", declaration docstring", doc))
    return comments, docs


def statement_any(text_repo: str, label: str | None) -> tuple[str, str, bool] | None:
    """(note for the block title, TeX, whether the tag is itself a section). Falls back, for
    a tag that is a whole section or one item of a list, to the section's text or to the list
    around the item; fidelity_lib.tag_statement finds neither."""
    if not label:
        return None
    got = fl.tag_statement(text_repo, label)
    if got:
        return "", got[1], False
    m = fl.LABEL_RE.match(label)
    if not m or m.group(2) not in ("section", "item"):
        return None
    chapter, kind, name = m.groups()
    tex = fl._TEX_CACHE.get(chapter) or fl.git_show(text_repo, fl.TEXT_COMMIT, chapter + ".tex")
    at = tex.find("\\label{%s-%s}" % (kind, name))
    if at < 0:
        return None
    if kind == "section":
        b = tex.rfind("\\section{", 0, at)
        e = tex.find("\n\\section{", at)
        text = tex[b:e if e > 0 else len(tex)].rstrip()
        note = " (the tag is a whole section"
        if len(text) > SECTION_CHARS:
            text = text[:SECTION_CHARS] + "\n[... cut here; the section continues ...]"
            note += "; its first %d characters" % SECTION_CHARS
        return note + ")", text, True
    b = tex.rfind("\\begin{enumerate}", 0, at)
    e = tex.find("\\end{enumerate}", at)
    if b < 0 or e < 0:
        return None
    lead = tex.rfind("\n\n", 0, b)
    text = tex[max(lead, b - 1200):e + len("\\end{enumerate}")]
    if len(text) > SECTION_CHARS:
        item = at - max(lead, b - 1200)
        lo = max(0, item - SECTION_CHARS // 2)
        text = "[... cut ...]\n" + text[lo:lo + SECTION_CHARS] + "\n[... cut ...]"
    return " (the tag is the one item labelled item-%s of this list)" % name, text, False


def main() -> None:
    brief, lean_repo, text_repo, errata, attrs_path, plan_path, out_dir = sys.argv[1:8]
    plan = json.load(open(plan_path, encoding="utf-8"))
    supplied = plan.get("supplied", {})
    borrow = plan.get("borrow", {})
    labels = fl.load_tags(text_repo)
    rows = [json.loads(l) for l in open(errata, encoding="utf-8")]
    attr_rows = [json.loads(l) for l in open(attrs_path, encoding="utf-8")]
    head = open(brief, encoding="utf-8").read().rstrip("\n")
    cache: dict = {}
    manifest = {"brief": os.path.basename(brief), "lean_commit": fl.LEAN_COMMIT,
                "text_commit": fl.TEXT_COMMIT, "packets": []}
    problems = []
    for n, tags in enumerate(plan["batches"], 1):
        pid = "%s%02d" % (plan.get("prefix", "F"), n)
        parts, entries = [], []
        for tag in tags:
            label = labels.get(tag)
            stmt = statement_any(text_repo, label)
            if stmt is None:
                problems.append((pid, tag, "no statement"))
                continue
            blocks: list[tuple[str, str]] = []
            counts = {"docstring": 0, "attribute": 0, "supplied": 0}
            if tag in supplied:
                for b in supplied[tag]:
                    blocks.append((b["title"], " ".join(b["text"].split())))
                counts["supplied"] = len(blocks)
            else:
                src_tag = borrow.get(tag, tag)
                ex = fb.excerpts(lean_repo, src_tag, rows, cache)
                comments, docs = attr_blocks(lean_repo, tag, attr_rows, cache, want_doc=not ex)
                for title, text in comments:
                    blocks.append((title, text))
                for title, text in ex:
                    blocks.append((title, text))
                for title, text in docs:
                    blocks.append((title, text))
                counts["attribute"], counts["docstring"] = len(comments), len(ex) + len(docs)
            if not blocks:
                problems.append((pid, tag, "no documentation block"))
                continue
            opening = "(the tag is the section itself; see above)" if stmt[2] else (
                fb.section_opening(text_repo, label) or "(none found)")
            part = ["\n## Tag %s (%s)\n" % (tag, label),
                    fb.block("Stacks text as printed, tag " + tag + stmt[0], stmt[1]),
                    fb.block("opening of the section that contains tag " + tag, opening)]
            for title, text in blocks:
                part.append(fb.block("library documentation on tag %s, from %s (excerpt)"
                                     % (tag, title), text))
            parts.append("".join(part))
            entries.append({"tag": tag, **counts})
        order = "\n\nTags in this packet, in order: " + ", ".join(e["tag"] for e in entries) + "\n"
        text = head + order + "".join(parts) + "\n"
        os.makedirs(os.path.join(out_dir, pid), exist_ok=True)
        with open(os.path.join(out_dir, pid, "packet.md"), "w", encoding="utf-8",
                  newline="\n") as f:
            f.write(text)
        manifest["packets"].append({"id": pid, "chars": len(text), "tags": entries})
        print(pid, "tags", len(entries), "chars", len(text))
    manifest["problems"] = [{"packet": p, "tag": t, "why": w} for p, t, w in problems]
    with open(os.path.join(out_dir, "manifest.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=1)
        f.write("\n")
    print("packets:", len(manifest["packets"]), "| tags:",
          sum(len(p["tags"]) for p in manifest["packets"]), "| problems:", problems)


if __name__ == "__main__":
    main()
