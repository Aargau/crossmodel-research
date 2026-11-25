"""Build reviewer packets and coordinator records for the fidelity set from its manifest.

Usage: python fidelity_build.py <lean-repo> <text-repo> <coordinator-repo> <packets-repo>

Reviewer folders go to <packets-repo>/<ID>/packet.md. Coordinator-only material (the unaltered
base of each plant, the per-packet build report) goes under
<coordinator-repo>/packets/fidelity-v1/. A plant is built only when
packets/fidelity-v1/plants/<ID>.json exists; it supplies the altered signature and, optionally,
another tag whose text replaces the true one.
"""
from __future__ import annotations

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # so `python -I` finds the lib
import fidelity_lib as fl  # noqa: E402

SCOPE_OPEN = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:public|private|noncomputable)\s+)*"
                        r"(namespace|section)\b[ \t]*(\S*)")
SCOPE_KEEP = re.compile(r"^(universe|variable|open|include|omit|local\s+(?:notation|infixl?|"
                        r"infixr|prefix|postfix)|scoped\s+notation|notation|"
                        r"attribute\s+\[local)\b")
IMPORT_RE = re.compile(r"^(?:public\s+)?import\s+(Stacks(?:Core|Frontier)\.[\w.']+)", re.M)
TOKEN_SPLIT = re.compile(r"[\s()\[\]{}⟨⟩,:=→↔∀∃λ|+\-*/<>≤≥≠∣^@#$%&;\"«»]+")
DEF_KINDS = ("def", "abbrev", "structure", "class", "inductive")
MAX_IMPORTS = 25
MAX_DEF_LINES = 40
TIER_WORDS = re.compile(r"StacksCore|StacksFrontier|Frontier|AxiomProver|Axiom", re.I)

INSTRUCTION = """\
Does the Lean statement say what the Stacks tag says? Answer one of: faithful; more general;
weaker; different statement; cannot determine from this packet. For weaker or different, name
the first discrepancy: the added hypothesis, the missing clause or the changed conclusion. For
cannot determine, name the identifier whose meaning you need. State the narrowest conclusion
your evidence supports and what would change your verdict."""


def scope_at(src: str, upto: int) -> tuple[list[str], list[str]]:
    """(open namespaces, context lines in scope) at offset `upto` of comment-stripped source."""
    frames = [{"ns": None, "lines": []}]
    lines = src[:upto].split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i]
        m = SCOPE_OPEN.match(ln)
        if m:
            frames.append({"ns": m.group(2) if m.group(1) == "namespace" else None, "lines": []})
        elif re.match(r"^end\b", ln):
            if len(frames) > 1:
                frames.pop()
        elif SCOPE_KEEP.match(ln):
            block = [ln]
            while i + 1 < len(lines) and lines[i + 1][:1] in (" ", "\t") and lines[i + 1].strip():
                i += 1
                block.append(lines[i])
            if not block[-1].rstrip().endswith(" in"):  # `... in` binds one command only
                frames[-1]["lines"].append("\n".join(block))
        i += 1
    ns = [f["ns"] for f in frames if f["ns"]]
    ctx = [l for f in frames for l in f["lines"]]
    return ns, ctx


def decl_text(src: str, d: dict) -> str:
    """Full text of a declaration: from its attributes to the next column-0 line."""
    nl = src.find("\n", d["start"])
    end = len(src)
    while nl >= 0:
        nxt = src[nl + 1:nl + 2]
        if nxt and nxt not in (" ", "\t", "\n", "\r"):
            end = nl
            break
        nl = src.find("\n", nl + 1)
    return src[d["attr_start"]:end].rstrip()


def tokens(sig: str) -> set[str]:
    return {t.strip(".") for t in TOKEN_SPLIT.split(sig) if t.strip(".")}


def referenced(full: str, toks: set[str]) -> bool:
    return any(full == t or full.endswith("." + t) for t in toks)


def defs_in(src: str, toks: set[str], before: int | None = None) -> list[str]:
    out = []
    for d in fl.parse_decls(src):
        if d["kind"] not in DEF_KINDS or not d["name"]:
            continue
        if before is not None and d["start"] >= before:
            continue
        ns, ctx = scope_at(src, d["attr_start"])
        full = ".".join(ns + [d["name"]])
        if referenced(full, toks):
            text = decl_text(src, d)
            body = text.split("\n")
            if len(body) > MAX_DEF_LINES:
                text = "\n".join(body[:MAX_DEF_LINES]) + "\n  -- (truncated)"
            head = "-- full name: %s\n" % full if ns else ""
            binders = [c for c in ctx if c.startswith(("variable", "universe"))]
            if binders:
                head += "-- in scope where it is defined:\n" + "\n".join(binders) + "\n"
            out.append(head + text)
    return out


def scrub(text: str) -> str:
    """Remove tier-revealing module prefixes that survive inside definitions."""
    return re.sub(r"Stacks(?:Core|Frontier)\.", "Stacks.", text)


def build_one(p: dict, lean_repo: str, text_repo: str, tags: dict[str, str], plant: dict | None):
    raw = fl.git_show(lean_repo, fl.LEAN_COMMIT, p["path"])
    src = fl.strip_comments(raw)
    target = next(d for d in fl.parse_decls(src) if d["name"] == p["decl"]
                  and (p["tag"], False) in fl.stacks_tags(d["attrs"]))
    sig = target["sig"]
    ns, ctx = scope_at(src, target["attr_start"])
    toks = tokens(sig)
    same = defs_in(src, toks, before=target["start"])
    imported, opened = [], []
    names = IMPORT_RE.findall(raw)
    for mod in names[:MAX_IMPORTS]:
        path = mod.replace(".", "/") + ".lean"
        if "/Tactic/" in path:
            continue
        try:
            isrc = fl.strip_comments(fl.git_show(lean_repo, fl.LEAN_COMMIT, path))
        except Exception:
            continue
        opened.append(path)
        imported.extend(defs_in(isrc, toks))
    kind, tex = fl.tag_statement(text_repo, p["label"])
    shown_tag, shown_tex, shown_sig = p["tag"], tex, sig
    if plant:
        shown_sig = plant.get("signature", sig)
        if plant.get("statement_tag"):
            # a mis-tag: the attribute and the text both show the wrong tag
            shown_tag = plant["statement_tag"]
            shown_tex = fl.tag_statement(text_repo, tags[shown_tag])[1]
    parts = [
        "# Packet %s" % p["id"], "",
        "## Question", "", INSTRUCTION, "",
        "The proof is machine-checked and is not in question. Proofs, comments and docstrings "
        "have been removed.", "",
        "## Stacks Project statement (tag %s)" % shown_tag, "", "```tex", shown_tex, "```", "",
        "Statement from the Stacks Project, GNU Free Documentation License.", "",
        "## Lean statement", "", "```lean", "@[stacks %s]" % shown_tag, shown_sig, "```", "",
        "## Context in scope", "", "```lean",
        "\n".join(["namespace " + n for n in ns] + ctx) or "-- none", "```", "",
        "## Project definitions the statement uses", "",
    ]
    if same or imported:
        if same:
            parts += ["From the same file:", "", "```lean", "\n\n".join(same), "```", ""]
        if imported:
            parts += ["From directly imported project modules:", "", "```lean",
                      "\n\n".join(imported), "```", ""]
        parts += ["Any other identifier is Mathlib's or is defined further away in the library.",
                  ""]
    else:
        parts += ["None found in the same file or its direct project imports. Every other "
                  "identifier is Mathlib's or is defined further away in the library.", ""]
    packet = scrub("\n".join(parts))
    report = {
        "id": p["id"], "namespaces": ns, "context_lines": len(ctx),
        "same_file_defs": len(same), "imported_defs": len(imported),
        "project_imports": len(names), "imports_opened": len(opened),
        "signature_lines": sig.count("\n") + 1, "statement_chars": len(tex),
        "tier_words_left": sorted(set(TIER_WORDS.findall(packet))),
    }
    return packet, report, {"sig": sig, "tex": tex, "kind": kind, "raw": raw}


def main() -> None:
    lean_repo, text_repo, cr, cp = sys.argv[1:5]
    base = os.path.join(cr, "packets", "fidelity-v1")
    with open(os.path.join(base, "manifest.json"), encoding="utf-8") as f:
        manifest = json.load(f)
    tags = fl.load_tags(text_repo)
    reports = []
    for p in manifest["packets"]:
        plant = None
        is_plant = p["role"].startswith("plant-base")
        if is_plant:
            pf = os.path.join(base, "plants", p["id"] + ".json")
            if os.path.exists(pf):
                with open(pf, encoding="utf-8") as f:
                    plant = json.load(f)
        packet, report, mat = build_one(p, lean_repo, text_repo, tags, plant)
        report["role"] = p["role"]
        if is_plant:
            os.makedirs(os.path.join(base, "bases"), exist_ok=True)
            unaltered, _, _ = build_one(p, lean_repo, text_repo, tags, None)
            with open(os.path.join(base, "bases", p["id"] + ".md"), "w", encoding="utf-8",
                      newline="\n") as f:
                f.write("<!-- Coordinator only: the unaltered base of a plant. -->\n" + unaltered)
        report["written"] = bool(plant) or not is_plant
        if report["written"]:
            os.makedirs(os.path.join(cp, p["id"]), exist_ok=True)
            with open(os.path.join(cp, p["id"], "packet.md"), "w", encoding="utf-8",
                      newline="\n") as f:
                f.write(packet)
        reports.append(report)
    with open(os.path.join(base, "build-report.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(reports, f, indent=1, ensure_ascii=False)
        f.write("\n")
    for r in reports:
        print(r["id"], r["role"], "written" if r["written"] else "awaiting plant",
              "sig", r["signature_lines"], "ctx", r["context_lines"],
              "defs", r["same_file_defs"], "+", r["imported_defs"],
              "leak", r["tier_words_left"])


if __name__ == "__main__":
    main()
