"""Build reviewer packets for the fidelity set. Second version: the unit is the tag.

Usage: python fidelity_build.py <lean-repo> <text-repo> <index-dir> <coordinator-dir>
           <packets-dir> [<mathlib-repo>]

With <mathlib-repo> (Mathlib at the commit the library pins), a tag registered on a Mathlib
declaration with `add_to_stacks` shows that declaration's statement too.

A packet shows a Stacks tag, the statements that tag refers to, EVERY declaration in the library
that carries the tag (not only the one that was drawn), the context each is stated in, and the
project definitions they use, searched across the whole library and followed three levels deep.
Proofs, docstrings, comments, paths and imports are left out.

What changed from the first version, and why:
- One drawn declaration was shown as if it claimed the whole tag. Tags are often split over
  several declarations and files, so a correct library looked "weaker". Now all carriers are
  shown and the question is about them together.
- Definitions were looked up only in the same file and its direct imports, so reviewers could
  not judge statements that leaned on a project definition further away.
- A tag that says "notation as in Lemma X" was shown without Lemma X.

<coordinator-dir>/packets/fidelity-v1/manifest.json lists the packets. A plant is applied when
plants/<ID>.json exists: `signature` replaces the signature of the drawn declaration, and
`statement_tag` shows the declarations under another tag's number and text (a mis-tag).
"""
from __future__ import annotations

import collections
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_lib as fl  # noqa: E402

SCOPE_OPEN = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:public|private|noncomputable)\s+)*"
                        r"(namespace|section)\b[ \t]*(\S*)")
SCOPE_KEEP = re.compile(r"^(universe|variable|open|include|omit|local\s+(?:notation|infixl?|"
                        r"infixr|prefix|postfix)|scoped\s+notation|notation|"
                        r"attribute\s+\[local)\b")
TOKEN_SPLIT = re.compile(r"[\s()\[\]{}⟨⟩,:=→↔∀∃λ|+\-*/<>≤≥≠∣^@#$%&;\"«»]+")
REF_RE = re.compile(r"\\ref\{([^}]+)\}")
DEF_KINDS = ("def", "abbrev", "structure", "class", "inductive")
FULL_TEXT_KINDS = DEF_KINDS  # a tagged definition's body is its content
MAX_BODY_LINES = 40
MAX_DEFS = 24
MAX_REFS = 6
MAX_CARRIERS = 12
REF_KINDS = ("lemma", "proposition", "theorem", "definition", "situation", "remark", "example")
TIER_WORDS = re.compile(r"StacksCore|StacksFrontier|Frontier|AxiomProver|Axiom", re.I)

INSTRUCTION = """\
The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment it is offered for the tag as a
whole. Taken together, do the declarations state what the tag states?

Answer one of:
- acceptable: together they state the tag, or something more general;
- defective: some clause of the tag is stated more weakly, or is stated by none of them, or a
  declaration states something else;
- cannot determine from this packet.

For defective, name the first discrepancy: which declaration, and the added hypothesis, the
missing clause or the changed conclusion. For cannot determine, name the identifier or the
reference whose meaning you need. State the narrowest conclusion your evidence supports and
what would change your verdict."""


# A second question, for hunting one kind of defect: a declaration that is offered as the whole
# tag but, read alone, needs more than the tag gives or says less than it says.
INSTRUCTION_EACH = """The Lean declarations below all carry one Stacks Project tag. A comment inside an attribute says
which part of the tag that declaration covers; with no comment the declaration is offered as
stating the whole tag.

Judge each declaration separately. For each one, say whether its statement, read alone, states
what it is offered for:
- states it: the tag (or the named part), or something more general;
- falls short: it needs a hypothesis the tag does not have, or leaves out a clause, or concludes
  something weaker or different;
- cannot determine from this packet.

For falls short, name the hypothesis, the clause or the conclusion. Then say in one line whether
the declarations taken together state the tag. State the narrowest conclusion your evidence
supports and what would change your verdict."""


class Library:
    """Cached access to files of the Lean library and to the whole-library index."""

    def __init__(self, repo: str, index_dir: str, mathlib: str | None = None):
        self.repo = repo
        self.mathlib = mathlib
        self.files: dict[str, dict] = {}
        self.tags = collections.defaultdict(list)
        self.added = collections.defaultdict(list)
        self.defs = collections.defaultdict(list)
        with open(os.path.join(index_dir, "tags.jsonl"), encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                self.tags[r["tag"]].append(r)
        with open(os.path.join(index_dir, "added.jsonl"), encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                self.added[r["tag"]].append(r)
        with open(os.path.join(index_dir, "defs.tsv"), encoding="utf-8") as f:
            for line in f:
                last, full, kind, path = line.rstrip("\n").split("\t")
                self.defs[last].append((full, kind, path))
        self.imports: dict[str, list[str]] = {}
        with open(os.path.join(index_dir, "imports.jsonl"), encoding="utf-8") as f:
            for line in f:
                path, mods = json.loads(line)
                self.imports[path] = mods
        self._visible: dict[str, set[str]] = {}

    def visible(self, path: str) -> set[str]:
        """The file and every project file it imports, directly or not. A definition outside
        this set cannot be what a name in the file refers to."""
        if path not in self._visible:
            seen, stack = {path}, [path]
            while stack:
                for m in self.imports.get(stack.pop(), []):
                    if m not in seen:
                        seen.add(m)
                        stack.append(m)
            self._visible[path] = seen
        return self._visible[path]

    def file(self, path: str) -> dict:
        if path not in self.files:
            src = fl.strip_comments(fl.git_show(self.repo, fl.LEAN_COMMIT, path))
            decls = fl.parse_decls(src)
            for d in decls:
                ns, _ = scope_at(src, d["start"])
                n = d["name"]
                d["full"] = n[7:] if n.startswith("_root_.") else ".".join(ns + [n]) if n else ""
            self.files[path] = {"src": src, "decls": decls}
        return self.files[path]


MATHLIB_COMMIT = "56a005855ea17e0b0958f73ec801ae140b0a1679"  # from the library's lake-manifest
_EXTERNAL: dict[tuple[str, str], tuple | None] = {}


def find_external(repo: str, rev: str, name: str):
    """Locate a declaration by full name in another repository (Mathlib, or the library itself
    for an untagged theorem). Returns (shown text, namespaces, context lines) or None."""
    if (repo, name) in _EXTERNAL:
        return _EXTERNAL[(repo, name)]
    last = re.escape(name.split(".")[-1])
    pat = (r"^(@\[.*\] *)?((private|protected|noncomputable|nonrec|public) +)*"
           r"(theorem|lemma|def|abbrev|instance|structure|class|inductive) +([^ ]*\.)?"
           + last + r"( |$|:|\{|\(|\[)")
    res = subprocess.run(["git", "-C", repo, "grep", "-l", "-E", pat, rev, "--", "*.lean"],
                         capture_output=True)
    files = [l.split(":", 1)[1] for l in res.stdout.decode("utf-8", "replace").splitlines()]
    exact, suffix = None, []
    for path in files[:40]:
        src = fl.strip_comments(fl.git_show(repo, rev, path))
        for d in fl.parse_decls(src):
            if d["name"].split(".")[-1] != name.split(".")[-1]:
                continue
            ns, ctx = scope_at(src, d["attr_start"])
            n = d["name"]
            full = n[7:] if n.startswith("_root_.") else ".".join(ns + [n])
            hit = (shown(src, d), ns, ctx, path)
            if full == name:
                exact = hit
                break
            if full.endswith("." + name):
                suffix.append(hit)
        if exact:
            break
    out = exact or (suffix[0] if len(suffix) == 1 else None)
    _EXTERNAL[(repo, name)] = out
    return out


def scope_at(src: str, upto: int) -> tuple[list[str], list[str]]:
    """(open namespaces, context lines in scope) at an offset of comment-stripped source."""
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
    return [f["ns"] for f in frames if f["ns"]], [l for f in frames for l in f["lines"]]


def opened(ctx: list[str]) -> list[str]:
    out = []
    for line in ctx:
        m = re.match(r"open\s+(?:scoped\s+)?(.*)", line, re.S)
        if m:
            out += re.split(r"\bhiding\b|\(|\bin\b|\brenaming\b", m.group(1))[0].split()
    return out


def decl_text(src: str, d: dict) -> str:
    """Full text of a declaration, from its keyword to the next column-0 line."""
    nl = src.find("\n", d["start"])
    end = len(src)
    while nl >= 0:
        nxt = src[nl + 1:nl + 2]
        if nxt and nxt not in (" ", "\t", "\n", "\r"):
            end = nl
            break
        nl = src.find("\n", nl + 1)
    text = src[d["start"]:end].rstrip()
    body = text.split("\n")
    if len(body) > MAX_BODY_LINES:
        text = "\n".join(body[:MAX_BODY_LINES]) + "\n  -- (truncated)"
    return text


def shown(src: str, d: dict) -> str:
    """What a reviewer sees of a declaration: a definition in full, anything else up to `:=`."""
    if d["kind"] in FULL_TEXT_KINDS or d["sig"] is None:
        return decl_text(src, d)
    return d["sig"]


def tokens(text: str) -> set[str]:
    return {t.strip(".") for t in TOKEN_SPLIT.split(text) if t.strip(".")}


def resolve(tok: str, ns: list[str], ops: list[str], lib: Library):
    """Project definitions a token may name: [(full, kind, path, certainty)].
    `certain` when the token is dotted or the definition sits in an enclosing namespace or at
    the root; `possible` when it is reached through an `open`, since a Mathlib declaration with
    the same short name may be the one meant."""
    enclosing = {""}
    for n in ns:
        parts = n.split(".")
        for i in range(1, len(parts) + 1):
            enclosing.add(".".join(parts[:i]))
    joined = ".".join(ns)
    if joined:
        enclosing.add(joined)
    out = []
    for full, kind, path in lib.defs.get(tok.split(".")[-1], []):
        if full == tok:
            out.append((full, kind, path, "certain"))
        elif full.endswith("." + tok):
            prefix = full[:-len(tok) - 1]
            if "." in tok or prefix in enclosing:
                out.append((full, kind, path, "certain"))
            elif prefix in ops or any(prefix == e + "." + o for e in enclosing for o in ops):
                out.append((full, kind, path, "possible"))
    return out


BINDER_RE = re.compile(r"[({\[⦃]\s*([^:()\[\]{}⦃⦄]+?)\s*:(?!=)")
QUANT_RE = re.compile(r"[∀∃λ]\s*\(?\s*([^,:()]+?)\s*:(?!=)")


def bound_names(text: str) -> set[str]:
    """Names a text binds itself, such as `e` in `(e : A ≃ B)`. They are not library names."""
    out: set[str] = set()
    for rx in (BINDER_RE, QUANT_RE):
        for m in rx.finditer(text):
            out.update(m.group(1).split())
    return out


AFTER_CLOSE = re.compile(r"[)\]}⟩]\.([A-Za-z_][\w'.]*)")


def field_suffixes(text: str, local: set[str]) -> set[str]:
    """Names used through field notation: after a closing bracket, or after a local variable."""
    out = {m.group(1).strip(".") for m in AFTER_CLOSE.finditer(text)}
    for t in tokens(text):
        head, _, rest = t.partition(".")
        if rest and head in local:
            out.add(rest)
    return {s for s in out if s}


def definition_closure(seeds: list[tuple[str, list[str], list[str], str]], skip: set[str],
                       lib: Library, depth: int = 3):
    """Definitions used by the seed texts, followed `depth` levels. Each seed is
    (text, namespaces, opened namespaces, path of the file it is in)."""
    found: dict[str, dict] = {}
    frontier = seeds
    for level in range(depth):
        nxt = []
        for text, ns, ops, here in frontier:
            local = bound_names(text)
            can_see = lib.visible(here) if here else set()
            hits = [h for tok in sorted(tokens(text) - local)
                    for h in resolve(tok, ns, ops, lib)]
            # Field notation: `(algebraMap R S).EssentiallyOfFinitePresentation` and
            # `P.IsElementaryStandardFor`, with P a local variable, name a definition in the
            # namespace of the value's type, which cannot be known without Lean. Take every
            # visible definition ending in that name and say how it was matched.
            for suf in sorted(field_suffixes(text, local)):
                cands = [(full, kind, path, "field")
                         for full, kind, path in lib.defs.get(suf.split(".")[-1], [])
                         if (full == suf or full.endswith("." + suf)) and path in can_see]
                # `.obj`, `.map` and the like match many unrelated definitions and are almost
                # always Mathlib's structure fields; a name with one or two matches is a lead.
                if len(cands) <= 2:
                    hits += cands
            for full, kind, path, how in hits:
                    if full in skip or full in found or path not in can_see:
                        continue
                    f = lib.file(path)
                    d = next((x for x in f["decls"] if x["full"] == full
                              and x["kind"] == kind), None)
                    if d is None:
                        continue
                    body = decl_text(f["src"], d)
                    if path != here and re.match(r"(?:\w+\s+)*private\b", body):
                        continue  # a private definition is visible only in its own file
                    dns, dctx = scope_at(f["src"], d["attr_start"])
                    binders = [c for c in dctx if c.startswith(("variable", "universe"))]
                    found[full] = {"full": full, "text": body, "how": how, "level": level,
                                   "binders": binders}
                    # the variables a definition is stated under are bound names for it
                    nxt.append((body + "\n" + "\n".join(binders), dns, opened(dctx), path))
        frontier = nxt
    rank = {"certain": 0, "field": 1, "possible": 2}
    order = sorted(found.values(), key=lambda r: (r["level"], rank[r["how"]], r["full"]))
    return order[:MAX_DEFS], max(0, len(order) - MAX_DEFS)


def references(text_repo: str, label: str, tex: str, depth: int = 2):
    """Statements the tag text points at with \\ref, followed `depth` levels."""
    chapter = fl.LABEL_RE.match(label).group(1)
    got: dict[str, str] = {}
    missing: list[str] = []
    frontier = [tex]
    for _ in range(depth):
        nxt = []
        for body in frontier:
            for ref in REF_RE.findall(body):
                m = fl.LABEL_RE.match(ref)
                full = ref if (m and m.group(1)) else chapter + "-" + ref
                m = fl.LABEL_RE.match(full)
                if full in got or full == label or not m:
                    continue
                if m.group(2) not in REF_KINDS:
                    if full not in missing:
                        missing.append(full)
                    continue
                st = fl.tag_statement(text_repo, full)
                if st is None:
                    if full not in missing:
                        missing.append(full)
                    continue
                got[full] = st[1]
                nxt.append(st[1])
        frontier = nxt
    items = list(got.items())
    return items[:MAX_REFS], missing + [k for k, _ in items[MAX_REFS:]]


ITALIC_RE = re.compile(r"\{\\it\s+([^{}]+)\}")
LEAD_WORDS = ("has", "have", "is", "are", "be", "a", "an", "the", "of", "called", "said", "to")
MAX_TERMS = 4
MAX_SECTIONS_BACK = 3


def _norm(s: str) -> str:
    return " ".join(re.sub(r"[$\\{}]", " ", s).lower().split())


def glossary(text_repo: str, label: str, tex: str, shown: str):
    """The Stacks Project defines many terms in running text, in italics, with no label to
    refer to: "We say I {\\it has property (I)} if ...". When the tag uses such a term (two
    words or more, so that everyday words are left out), return the paragraph that defines it,
    taking the nearest definition before the tag in its chapter. `shown` is text already in the
    packet; a paragraph already there is not repeated."""
    m = fl.LABEL_RE.match(label)
    chapter, kind, name = m.groups()
    full = fl._TEX_CACHE.get(chapter) or fl.git_show(text_repo, fl.TEXT_COMMIT, chapter + ".tex")
    here = full.find("\\label{%s-%s}" % (kind, name))
    statement = _norm(tex)
    best: dict[str, int] = {}
    for it in ITALIC_RE.finditer(full, 0, here if here > 0 else len(full)):
        words = _norm(it.group(1)).split()
        while words and words[0] in LEAD_WORDS:
            words = words[1:]
        term = " ".join(words)
        if len(words) >= 2 and len(term) >= 8 and term in statement:
            best[term] = it.start()  # later occurrences overwrite: nearest before the tag
    out = []
    for term, pos in sorted(best.items(), key=lambda kv: -kv[1])[:MAX_TERMS]:
        # A term defined many sections earlier is background ("prime ideal", "R-module"); one
        # defined close by is the chapter's own working vocabulary and is what a reader lacks.
        if here > 0 and full.count("\\section{", pos, here) > MAX_SECTIONS_BACK:
            continue
        a = full.rfind("\n\n", 0, pos)
        b = full.find("\n\n", pos)
        para = full[a + 2:b if b > 0 else len(full)].strip()
        para = re.sub(r"^\\medskip\\noindent\s*", "", para)
        lines = para.split("\n")
        if len(lines) > 40:
            para = "\n".join(lines[:40]) + "\n% (truncated)"
        if para and para not in shown and all(para != p for _, p in out):
            out.append((term, para))
    return out


def build_packet(pid: str, tag: str, lib: Library, text_repo: str, tags: dict[str, str],
                 plant: dict | None = None, drawn: tuple[str, str] | None = None,
                 instruction: str | None = None):
    """Returns (packet text, report). `drawn` is (path, short name) of the declaration a plant
    alters."""
    shown_tag = (plant or {}).get("statement_tag") or tag
    label = tags[shown_tag]
    stmt = fl.tag_statement(text_repo, label)
    if stmt is None:
        raise ValueError("no statement could be extracted for tag %s (%s)" % (shown_tag, label))
    kind, tex = stmt
    refs, refs_missing = references(text_repo, label, tex)
    rows = sorted(lib.tags.get(tag, []), key=lambda r: (r["path"], r["name"]))
    blocks, seeds, skip, altered = [], [], set(), False
    # A plant may also name declarations directly: `alter` maps a full name to replacement
    # text, `drop` lists full names to leave out (a clause then stated by no declaration).
    alter = dict((plant or {}).get("alter") or {})
    drop = set((plant or {}).get("drop") or [])
    names_shown, applied, not_located = [], [], []
    for r in rows[:MAX_CARRIERS]:
        f = lib.file(r["path"])
        d = next((x for x in f["decls"] if x["full"] == r["name"]
                  and any(t == tag for t, _ in fl.stacks_tags(x["attrs"]))), None)
        if d is None:
            # the index lists it but the parser cannot find it again: say so in the packet
            # (unless a plant drops it, which must stay invisible)
            if r["name"] not in drop:
                not_located.append(r["name"])
            continue
        if r["name"] in drop:
            applied.append("drop " + r["name"])
            continue
        ns, ctx = scope_at(f["src"], d["attr_start"])
        body = shown(f["src"], d)
        if r["name"] in alter:
            body = alter[r["name"]]
            applied.append("alter " + r["name"])
        names_shown.append(r["name"])
        if plant and plant.get("signature") and drawn and r["path"] == drawn[0] \
                and d["name"] == drawn[1]:
            body, altered = plant["signature"], True
        attr = '@[stacks %s "%s"]' % (shown_tag, r["part"]) if r["part"] else \
            "@[stacks %s]" % shown_tag
        context = "\n".join(["namespace " + n for n in ns] + ctx)
        blocks.append((context, attr + "\n" + body))
        # variables in scope are bound names too, and they carry types that use definitions
        seeds.append((body + "\n" + "\n".join(c for c in ctx if c.startswith("variable")),
                      ns, opened(ctx), r["path"]))
        skip.add(r["name"])
    # Tags registered on declarations that live outside the tagged files, usually in Mathlib.
    reg_unresolved = []
    for r in lib.added.get(tag, []):
        if r["name"] in drop:
            applied.append("drop " + r["name"])
            continue
        hit = find_external(lib.mathlib, MATHLIB_COMMIT, r["name"]) if lib.mathlib else None
        where = "Mathlib"
        if hit is None:
            hit = find_external(lib.repo, fl.LEAN_COMMIT, r["name"])
            where = "library"
        if hit is None:
            reg_unresolved.append(r)
            continue
        body, ns, ctx, where_path = hit
        if r["name"] in alter:
            body = alter[r["name"]]
            applied.append("alter " + r["name"])
        names_shown.append(r["name"])
        attr = 'add_to_stacks %s %s%s' % (shown_tag, r["name"],
                                          ' "%s"' % r["part"] if r["part"] else "")
        context = "\n".join(["namespace " + n for n in ns] + ctx)
        blocks.append((context, "-- registered with: " + attr + "\n" + body))
        if where == "library":
            seeds.append((body, ns, opened(ctx), where_path))
    defs, defs_dropped = definition_closure(seeds, skip, lib)
    parts = ["# Packet %s" % pid, "", "## Question", "", instruction or INSTRUCTION, "",
             "The question is about the statements only, not about whether the proofs are "
             "right. Proofs, comments and docstrings have been removed.", "",
             "## Stacks Project statement (tag %s)" % shown_tag, "", "```tex", tex, "```", ""]
    if refs:
        parts += ["### Statements it refers to", ""]
        for name, body in refs:
            parts += ["`%s`:" % name, "", "```tex", body, "```", ""]
    if refs_missing:
        parts += ["Referred to but not shown: " + ", ".join("`%s`" % m for m in refs_missing)
                  + ".", ""]
    terms = glossary(text_repo, label, tex, tex + "".join(b for _, b in refs))
    if terms:
        parts += ["### Terms it uses, as the same chapter defines them", ""]
        for term, para in terms:
            parts += ["\"%s\":" % term, "", "```tex", para, "```", ""]
    parts += ["Statements from the Stacks Project, GNU Free Documentation License.", "",
              "## Lean declarations carrying tag %s (%d)" % (shown_tag, len(blocks)), ""]
    last_ctx = None
    for n, (context, body) in enumerate(blocks, 1):
        parts += ["### Declaration %d" % n, ""]
        if context != last_ctx:
            parts += ["In scope:", "", "```lean", context or "-- nothing", "```", ""]
            last_ctx = context
        else:
            parts += ["In scope: the same as for the previous declaration.", ""]
        parts += ["```lean", body, "```", ""]
    if len(rows) > MAX_CARRIERS:
        parts += ["%d further declarations carry this tag and are not shown."
                  % (len(rows) - MAX_CARRIERS), ""]
    if not_located:
        parts += ["%d further declaration(s) carry this tag and could not be shown: %s."
                  % (len(not_located), ", ".join("`%s`" % n for n in not_located)), ""]
    reg = lib.added.get(tag, [])
    if reg_unresolved:
        parts += ["### Registered elsewhere, statement not found", "",
                  "The tag is also registered on these declarations. Their statements could "
                  "not be located and are not in this packet.", ""]
        parts += ["- `%s`%s" % (r["name"], ' ("%s")' % r["part"] if r["part"] else "")
                  for r in reg_unresolved] + [""]
    parts += ["## Project definitions the declarations use", ""]
    if defs:
        parts += ["Found anywhere in the library, followed three levels deep. \"Possible\" means "
                  "the short name is reached through an `open`, so a Mathlib declaration of the "
                  "same name may be the one meant. \"Matched by name after a dot\" means the "
                  "name is used as `x.name`, and this is a project definition with that name; "
                  "which one Lean picks depends on the type of `x`.", ""]
        for r in defs:
            note = {"certain": "", "possible": "  (possible match)",
                    "field": "  (matched by name after a dot)"}[r["how"]]
            head = "-- %s%s\n" % (r["full"], note)
            if r["binders"]:
                head += "-- in scope where it is defined:\n" + "\n".join(r["binders"]) + "\n"
            parts += ["```lean", head + r["text"], "```", ""]
    else:
        parts += ["None found in the library.", ""]
    # The two statements below used to appear together and contradicted each other.
    if defs_dropped:
        parts += ["%d further project definitions are used and not shown. An identifier not "
                  "defined above is one of those, or Mathlib's or Lean's; the packet cannot "
                  "tell you which." % defs_dropped, ""]
    else:
        parts += ["Any identifier not defined above is Mathlib's or Lean's.", ""]
    packet = re.sub(r"Stacks(?:Core|Frontier)\.", "Stacks.", "\n".join(parts))
    report = {
        "id": pid, "tag": tag, "shown_tag": shown_tag, "tag_kind": kind,
        "carriers_in_library": len(rows), "carriers_shown": len(blocks),
        "carrier_tiers": sorted({r["tier"] for r in rows}),
        "carrier_kinds": dict(collections.Counter(r["kind"] for r in rows)),
        "carrier_files": len({r["path"] for r in rows}),
        "parts_declared": sum(1 for r in rows if r["part"]),
        "mathlib_registrations": len(reg),
        "registrations_not_found": [r["name"] for r in reg_unresolved],
        "refs_shown": len(refs), "terms_defined": [t for t, _ in terms],
        "refs_not_shown": refs_missing, "defs_certain": sum(1 for r in defs
                                                             if r["how"] == "certain"),
        "defs_possible": sum(1 for r in defs if r["how"] != "certain"),
        "defs_dropped": defs_dropped, "plant_applied": bool(plant),
        "declarations_shown": names_shown, "plant_actions": applied,
        "plant_actions_not_applied": sorted((set(alter) | drop)
                                            - {a.split(" ", 1)[1] for a in applied}),
        "plant_signature_placed": altered if plant and plant.get("signature") else None,
        "lines": packet.count("\n") + 1,
        "tier_words_left": sorted(set(TIER_WORDS.findall(packet))),
    }
    return packet, report


def main() -> None:
    lean_repo, text_repo, index_dir, cr, cp = sys.argv[1:6]
    base = os.path.join(cr, "packets", "fidelity-v1")
    with open(os.path.join(base, "manifest.json"), encoding="utf-8") as f:
        manifest = json.load(f)
    lib = Library(lean_repo, index_dir, sys.argv[6] if len(sys.argv) > 6 else None)
    tags = fl.load_tags(text_repo)
    reports = []
    for p in manifest["packets"]:
        plant = None
        pf = os.path.join(base, "plants", p["id"] + ".json")
        if os.path.exists(pf):
            with open(pf, encoding="utf-8") as f:
                plant = json.load(f)
        drawn = (p.get("path"), p.get("decl"))
        instruction = INSTRUCTION_EACH if manifest.get("question") == "each" else None
        try:
            packet, report = build_packet(p["id"], p["tag"], lib, text_repo, tags, plant, drawn,
                                          instruction)
        except ValueError as e:
            print(p["id"], "SKIPPED:", e)
            continue
        report["role"] = p.get("role", "")
        if report["role"].startswith("plant-base"):
            os.makedirs(os.path.join(base, "bases"), exist_ok=True)
            plain, _ = build_packet(p["id"], p["tag"], lib, text_repo, tags)
            with open(os.path.join(base, "bases", p["id"] + ".md"), "w", encoding="utf-8",
                      newline="\n") as f:
                f.write("<!-- Coordinator only: the unaltered base of a plant. -->\n" + plain)
        os.makedirs(os.path.join(cp, p["id"]), exist_ok=True)
        with open(os.path.join(cp, p["id"], "packet.md"), "w", encoding="utf-8",
                  newline="\n") as f:
            f.write(packet)
        reports.append(report)
    with open(os.path.join(base, "build-report.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(reports, f, indent=1, ensure_ascii=False)
        f.write("\n")
    for r in reports:
        print(r["id"], r["role"], "carriers", r["carriers_in_library"], r["carrier_tiers"],
              "files", r["carrier_files"], "parts", r["parts_declared"],
              "mathlib", r["mathlib_registrations"], "refs", r["refs_shown"],
              "+%d" % len(r["refs_not_shown"]), "defs", r["defs_certain"], "+",
              r["defs_possible"], "dropped", r["defs_dropped"], "lines", r["lines"],
              "plant", r["plant_signature_placed"], "leak", r["tier_words_left"])


if __name__ == "__main__":
    main()
