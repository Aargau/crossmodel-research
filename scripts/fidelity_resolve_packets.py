"""Build a resolution packet for each claimed erratum that two readers left open.

Usage: python fidelity_resolve_packets.py <lean-repo> <text-repo> <errata-pass-dir>
           <config.json> <out-dir> [--two-verdicts]

--two-verdicts (second errata pass): the closing line carries a separate verdict on the
library's correction, as CONVENTIONS.md section 4 asks.

A first-round packet gave each reader the printed statement, the section opening and cut
excerpts of the library's documentation. Where the readers disagreed or one could not decide,
the cause was usually text that was not pasted. A resolution packet adds it:

- the printed proof of the tag;
- the statement of every result the printed statement or proof refers to (capped);
- the statement of every tag the config names for this tag (what a reader said was missing);
- fuller library documentation: for each file the first packet quoted, and each file the
  config names, the module docstring and every docstring that mentions the tag;
- both first-round answers, word for word and unnamed (Reader A, Reader B);
- the point at issue, written by the supervisor in the config, and fixed questions.

config.json: {"<TAG>": {"issue": "...", "extra_tags": ["...."], "extra_labels": ["..."],
                        "lean_files": ["Name.lean"],
                        "extra_regions": [{"chapter": "more-algebra",
                                           "from_label": "section-sign-rules",
                                           "max_chars": 6000}]}}
Writes <out-dir>/<TAG>-resolve-prompt.md and prints what went into each.
"""
from __future__ import annotations

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_lib as fl  # noqa: E402

REF_RE = re.compile(r"\\ref\{([a-z0-9-]+)\}")
SKIP_KINDS = ("section", "subsection", "equation", "item", "table", "figure")
MAX_REFS, MAX_REF_CHARS, MAX_REFS_TOTAL = 14, 2600, 16000
MAX_DOC_BLOCK, MAX_DOCS_TOTAL = 7000, 18000

COMMON = """A Lean library formalizes the Stacks Project. Each Stacks result has a four-character tag. In
many places the library's documentation says the Stacks text is wrong as printed: a false
statement, a missing hypothesis, a gap in a proof, a typo. In each such case the library proves
something different from the printed statement and blames the source.

Each claim is one of two things. If it is right, it is an erratum for the Stacks Project. If
it is wrong, the library has changed a theorem without cause.
"""

VERDICTS = """VERDICT is one of:

- `stands`: the library's claim that the source is wrong holds up;
- `fails`: the claim does not hold up; say what defeats it;
- `undecided`: it still cannot be decided from what is pasted; say exactly what is missing;
- `not-a-claim`: the documentation does not actually say the source is wrong about this tag.

KIND is one of: `false-statement`, `missing-hypothesis`, `edge-case`, `parameter-range`,
`proof-gap` (the statement is true but the printed proof has a hole), `typo`, `reading` (the
dispute is about how to read the sentence), `other`.
"""


CORRECTIONS = """
CORRECTION is a separate verdict on what the library proves instead, whatever the first
verdict was: `natural` (the right repair, or simply what the source means), `weaker` (true but
gives up more than the fault requires), `wrong` (itself false, or does not repair the fault),
`unclear` (the documentation does not say enough), `none` (no corrected statement is involved).
"""
TAG_LINE = re.compile(r"^[\s|`*>-]*(0[0-9A-Z]{3})[`*\s]*\|")
REASON_LINE = re.compile(r"^[\s>#*-]*\**(0[0-9A-Z]{3})\**[.:)\s]")


def reader_answer(path: str, tag: str) -> str:
    """The header line and the paragraph of reasons a reader gave for one tag."""
    head, reasons, current = None, [], None
    for ln in open(path, encoding="utf-8").read().split("\n"):
        m = TAG_LINE.match(ln)
        if m:
            current = None
            if m.group(1) == tag and head is None:
                head = ln.rstrip()
            continue
        r = REASON_LINE.match(ln)
        if r:
            current = r.group(1)
        if current == tag and ln.strip():
            reasons.append(ln.rstrip())
    assert head, (tag, path, "no header line")
    return head + "\n\n" + "\n".join(reasons) + "\n"


def env_and_proof(text_repo: str, label: str) -> tuple[str, str, str | None] | None:
    """(kind, statement TeX, proof TeX or None) for a full label."""
    got = fl.tag_statement(text_repo, label)
    if not got:
        return None
    kind, statement = got
    chapter = fl.LABEL_RE.match(label).group(1)
    tex = fl._TEX_CACHE[chapter]
    after = tex.find(statement) + len(statement)
    rest = tex[after:after + 400].lstrip()
    proof = None
    if rest.startswith("\\begin{proof}"):
        b = tex.find("\\begin{proof}", after)
        e = tex.find("\\end{proof}", b)
        if e > 0:
            proof = tex[b:e + len("\\end{proof}")]
    return kind, statement, proof


def full_label(ref: str, chapter: str) -> str | None:
    """A \\ref target as a full label; None for kinds not worth pasting."""
    first = ref.split("-", 1)[0]
    kinds = ("lemma", "proposition", "theorem", "definition", "remark", "remarks", "example",
             "exercise", "situation") + SKIP_KINDS
    full = chapter + "-" + ref if first in kinds else ref
    m = fl.LABEL_RE.match(full)
    if not m or m.group(2) in SKIP_KINDS:
        return None
    return full


def lean_docs(lean_repo: str, tree: list[str], names: list[str], tag: str) -> list[tuple[str, str]]:
    """(heading, text) blocks: module docstring and docstrings mentioning the tag."""
    out, total = [], 0
    for name in names:
        paths = [p for p in tree if p.endswith("/" + name) or p == name]
        for path in paths[:1]:
            src = fl.git_show(lean_repo, fl.LEAN_COMMIT, path)
            blocks = []
            m = re.search(r"/-!.*?-/", src, re.S)
            if m:
                blocks.append(("module docstring", m.group(0)))
            for d in re.finditer(r"/--.*?-/", src, re.S):
                if tag in d.group(0):
                    blocks.append(("declaration docstring", d.group(0)))
            for what, text in blocks:
                if len(text) > MAX_DOC_BLOCK:
                    text = text[:MAX_DOC_BLOCK] + "\n[... cut here; the docstring continues ...]"
                if total + len(text) > MAX_DOCS_TOTAL:
                    continue
                total += len(text)
                out.append(("%s, %s" % (name, what), text))
    return out


def main() -> None:
    lean_repo, text_repo, pass_dir, config_path, out_dir = sys.argv[1:6]
    two = "--two-verdicts" in sys.argv[6:]
    config =json.load(open(config_path, encoding="utf-8"))
    tags = fl.load_tags(text_repo)
    label_to_tag = {v: k for k, v in tags.items()}
    tree = [p for p in fl.git_tree(lean_repo, fl.LEAN_COMMIT) if p.endswith(".lean")]
    rows = {}
    for ln in open(os.path.join(pass_dir, "verdicts.jsonl"), encoding="utf-8"):
        row = json.loads(ln)
        rows[row["tag"]] = row
    os.makedirs(out_dir, exist_ok=True)
    for tag, cfg in config.items():
        row = rows[tag]
        pk = row["packet"]
        packet = open(os.path.join(pass_dir, "packets", pk, "packet.md"), encoding="utf-8").read()
        # a flattened docstring can itself contain "## Tag "; a section starts a line
        start = packet.index("\n## Tag %s " % tag) + 1
        nxt = packet.find("\n## Tag ", start + 5)
        section = packet[start:nxt if nxt > 0 else len(packet)].rstrip() + "\n"
        quoted_files = sorted(set(re.findall(r"from (\S+\.lean),", section)))

        label = tags[tag]
        chapter = fl.LABEL_RE.match(label).group(1)
        kind, statement, proof = env_and_proof(text_repo, label)

        refs, seen = [], {label}
        for ref in REF_RE.findall(statement + (proof or "")):
            full = full_label(ref, chapter)
            if full and full not in seen:
                seen.add(full)
                refs.append(full)
        wanted = [tags[t] for t in cfg.get("extra_tags", []) if t in tags]
        wanted += cfg.get("extra_labels", [])
        ordered = [w for w in wanted if w != label]
        ordered += [r for r in refs if r not in ordered]
        pasted, missing, total = [], [], 0
        for full in ordered:
            got = fl.tag_statement(text_repo, full)
            if not got:
                missing.append(full)
                continue
            text = got[1]
            named = full in wanted
            cap = 8000 if named else MAX_REF_CHARS  # what a reader asked for is not cut short
            if len(text) > cap:
                text = text[:cap] + "\n[... cut here; the statement continues ...]"
            if not named and (len(pasted) >= MAX_REFS or total + len(text) > MAX_REFS_TOTAL):
                missing.append(full + " (over the cap)")
                continue
            total += len(text)
            pasted.append((label_to_tag.get(full, "no tag"), full, text))

        # Passages that are not one environment (a section's opening, a list of conventions):
        # the text from a label to the next \section, capped.
        regions = []
        for reg in cfg.get("extra_regions", []):
            tex = fl.git_show(text_repo, fl.TEXT_COMMIT, reg["chapter"] + ".tex")
            at = tex.find("\\label{%s}" % reg["from_label"])
            if at < 0:
                missing.append("%s:%s (region not found)" % (reg["chapter"], reg["from_label"]))
                continue
            b = tex.rfind("\n\\section{", 0, at) + 1 if reg["from_label"].startswith("section") \
                else tex.rfind("\n", 0, at) + 1
            e = tex.find("\n\\section{", at)
            text = tex[b:e if e > 0 else len(tex)]
            cap = reg.get("max_chars", 6000)
            if len(text) > cap:
                text = text[:cap] + "\n[... cut here; the section continues ...]"
            regions.append(("%s.tex from %s" % (reg["chapter"], reg["from_label"]), text))

        docs = lean_docs(lean_repo, tree, quoted_files + cfg.get("lean_files", []), tag)

        def answer(arm: str) -> str:
            return reader_answer(
                os.path.join(pass_dir, "reviews", "%s-%s.answer.md" % (pk, arm)), tag)

        parts = ["# Two readers left a claimed error in the Stacks Project open: decide it\n\n",
                 COMMON, """
Two readers were each given the printed statement of tag %(tag)s, the opening of its section
and cut excerpts of the library's documentation, and were told to attack the library's claim.
They did not agree, or one of them could not decide. Each had about seventy words for
reasons. Below, in order:

1. what the two readers had;
2. the printed proof of the tag (if the source prints one);
3. the statements of results that the printed text refers to, or that a reader said were
   missing;
4. fuller documentation from the library's files;
5. Reader A's answer and Reader B's answer, word for word.

**The point at issue.** %(issue)s

Decide it, doing the mathematics yourself. Neither reader is assumed right, and both may be
wrong. Answer in this order.

**Q1. The claim.** State in one or two sentences what the library says is wrong with the
printed text of %(tag)s, and what the library proves instead. Say whether the documentation
makes this claim about %(tag)s itself or about a neighbouring tag.

**Q2. The readers.** For each mathematical assertion in Reader A's answer and in Reader B's,
say `correct`, `wrong` or `cannot check`, with the reason. Use the material in items 2 to 4,
which they did not have.

**Q3. The decision.** Settle the point at issue. If a counterexample is involved, check that
it meets every printed hypothesis, including standing assumptions and conventions of the
source, and that it defeats the printed conclusion; give the computation. If a proof step is
involved, name the sentence and say what goes wrong there, or why nothing does.

**Q4. The correction.** Is what the library proves the natural correction, or a weaker
theorem than the source intended?

**Verdict.** End with one line, exactly in this form:

    %(tag)s | %(fields)s | one sentence

""" % {"tag": tag, "issue": cfg["issue"],
       "fields": "VERDICT | KIND | CORRECTION" if two else "VERDICT | KIND"},
                 VERDICTS, CORRECTIONS if two else "", """
Keep the whole answer under about 900 words. Say what you could not check. Do not fill a gap
from memory without saying so. Do not forecast and do not propose procedure.

# 1. What the two readers had

""", section, "\n# 2. The printed proof of %s\n\n" % tag]
        if proof:
            parts += ["<<<<< BEGIN Stacks text as printed >>>>>\n", proof,
                      "\n<<<<< END Stacks text as printed >>>>>\n"]
        else:
            parts.append("The source prints no proof environment directly after this %s.\n" % kind)
        parts.append("\n# 3. Statements the printed text refers to, or that a reader asked for\n")
        for t, full, text in pasted:
            parts += ["\n<<<<< BEGIN Stacks text as printed, tag %s (%s) >>>>>\n" % (t, full),
                      text, "\n<<<<< END Stacks text as printed, tag %s >>>>>\n" % t]
        for head, text in regions:
            parts += ["\n<<<<< BEGIN Stacks text as printed, %s >>>>>\n" % head, text,
                      "\n<<<<< END Stacks text as printed, %s >>>>>\n" % head]
        if not pasted and not regions:
            parts.append("\nNone located.\n")
        parts.append("\n# 4. Fuller documentation from the library\n")
        for head, text in docs:
            parts += ["\n<<<<< BEGIN %s >>>>>\n" % head, text, "\n<<<<< END %s >>>>>\n" % head]
        if not docs:
            parts.append("\nNone beyond item 1.\n")
        parts += ["\n# 5. The two answers\n\n<<<<< BEGIN Reader A >>>>>\n", answer("claude"),
                  "<<<<< END Reader A >>>>>\n\n<<<<< BEGIN Reader B >>>>>\n", answer("astra"),
                  "<<<<< END Reader B >>>>>\n"]
        body = "".join(parts)
        path = os.path.join(out_dir, "%s-resolve-prompt.md" % tag)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(body)
        print("=" * 6, tag, label, "| chars", len(body), "| proof", len(proof or ""),
              "| section", len(section))
        print("  stacks pasted:", ", ".join("%s %s (%d)" % (t, full, len(text))
                                           for t, full, text in pasted) or "none")
        print("  stacks regions:", ", ".join("%s (%d)" % (h, len(x)) for h, x in regions) or "none")
        print("  stacks not pasted:", ", ".join(missing) or "none")
        print("  library docs:", ", ".join("%s (%d)" % (h, len(x)) for h, x in docs) or "none")


if __name__ == "__main__":
    main()
