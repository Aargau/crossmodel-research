"""Shared parsing for the fidelity packet set: Lean declarations and Stacks tag text.

Python 3, standard library only. Reads git objects through `git cat-file`; never checks out or
executes anything from the source repositories.
"""
from __future__ import annotations

import hashlib
import re
import subprocess

LEAN_COMMIT = "f56a316ddf7a930906d88b78d6f9a2668cffd0cf"
TEXT_COMMIT = "a5811b23a9bfc23256ca49035d7e121533dd6f29"
SEED = "crossmodel-fidelity-v1|" + LEAN_COMMIT

DECL_KINDS = ("theorem", "lemma", "def", "abbrev", "instance", "structure", "class", "inductive")
MODIFIERS = ("private", "protected", "noncomputable", "nonrec", "public", "unsafe", "partial")
DECL_RE = re.compile(
    r"(?:(?:%s)\s+)*(%s)\b[ \t]*([^\s:({\[]+)?" % ("|".join(MODIFIERS), "|".join(DECL_KINDS))
)
STACKS_ATTR_RE = re.compile(r'\bstacks\s+([0-9A-Z]{4})\b(\s+"[^"]*")?')
LABEL_RE = re.compile(
    r"^(.*?)-(lemma|proposition|theorem|definition|remark|remarks|example|exercise|situation|"
    r"equation|section|subsection|item|table|figure)-(.*)$"
)
LET_RE = re.compile(r"(?:letI?|haveI?)(?![\w'.])")
OPEN = "([{⟨"
CLOSE = ")]}⟩"


def key(text: str) -> str:
    return hashlib.sha256((SEED + "|" + text).encode("utf-8")).hexdigest()


def git_show(repo: str, rev: str, path: str) -> str:
    out = subprocess.run(
        ["git", "-C", repo, "cat-file", "-p", f"{rev}:{path}"], capture_output=True, check=True
    ).stdout
    return out.decode("utf-8")


def git_tree(repo: str, rev: str) -> list[str]:
    out = subprocess.run(
        ["git", "-C", repo, "-c", "core.quotepath=false", "ls-tree", "-r", "--name-only", rev],
        capture_output=True, check=True,
    ).stdout
    return out.decode("utf-8").splitlines()


def strip_comments(src: str) -> str:
    """Remove block comments (nested), docstrings and line comments. Keeps line structure."""
    out = []
    i, n, depth = 0, len(src), 0
    in_str = False
    while i < n:
        two = src[i:i + 2]
        if depth == 0 and not in_str and src[i] == '"':
            in_str = True
            out.append(src[i]); i += 1; continue
        if in_str:
            if src[i] == "\\" and i + 1 < n:
                out.append(src[i:i + 2]); i += 2; continue
            if src[i] == '"':
                in_str = False
            out.append(src[i]); i += 1; continue
        if two == "/-":
            depth += 1; i += 2; continue
        if two == "-/" and depth > 0:
            depth -= 1; i += 2; continue
        if depth > 0:
            if src[i] == "\n":
                out.append("\n")
            i += 1; continue
        if two == "--":
            while i < n and src[i] != "\n":
                i += 1
            continue
        out.append(src[i]); i += 1
    return "".join(out)


def signature_end(text: str, start: int) -> int | None:
    """Index just before the `:=` that starts the body, at or after `start`, else None.
    A statement may itself contain `let x := v` or `have h : T := v`; each such keyword at the
    top level claims the next top-level `:=`, so the statement is not cut off there."""
    depth, i, n = 0, start, len(text)
    in_str = False
    pending = 0
    while i < n:
        c = text[i]
        if in_str:
            if c == "\\":
                i += 2; continue
            if c == '"':
                in_str = False
            i += 1; continue
        if c == '"':
            in_str = True
        elif c in OPEN:
            depth += 1
        elif c in CLOSE:
            depth = max(0, depth - 1)
        elif depth == 0 and text.startswith(":=", i):
            if pending:
                pending -= 1
                i += 2
                continue
            return i
        elif depth == 0 and c in "lh" and not (text[i - 1].isalnum() or text[i - 1] in "_.'"):
            m = LET_RE.match(text, i)
            if m:
                pending += 1
                i = m.end()
                continue
        i += 1
    return None


def parse_decls(src: str) -> list[dict]:
    """Declarations that start in column 0, with their attribute text, kind, name and
    signature. Comments must be stripped first. `start` is the offset of the declaration's first
    modifier or keyword; `attr_start` is the offset of its first attribute (or `start`)."""
    decls = []
    n = len(src)
    line_start = 0
    while line_start < n:
        p = line_start
        attr_start = p
        ok = True
        while src.startswith("@[", p):
            depth, q = 0, p + 1
            while q < n:
                if src[q] == "[":
                    depth += 1
                elif src[q] == "]":
                    depth -= 1
                    if depth == 0:
                        break
                q += 1
            if q >= n:
                ok = False
                break
            p = q + 1
            while p < n and src[p] in " \t\r\n":
                p += 1
        m = DECL_RE.match(src, p) if ok else None
        if m:
            end = signature_end(src, p)
            decls.append({
                "kind": m.group(1), "name": m.group(2) or "",
                "attrs": src[attr_start:p].strip(), "start": p, "attr_start": attr_start,
                "sig": src[p:end].rstrip() if end is not None else None,
            })
        nl = src.find("\n", max(p, line_start))
        if nl < 0:
            break
        line_start = nl + 1
    return decls


def stacks_tags(attrs: str) -> list[tuple[str, bool]]:
    """(tag, has_part_comment) for each `stacks TAG` entry in an attribute text."""
    return [(m.group(1), bool(m.group(2))) for m in STACKS_ATTR_RE.finditer(attrs)]


def load_tags(text_repo: str) -> dict[str, str]:
    tags = {}
    for ln in git_show(text_repo, TEXT_COMMIT, "tags/tags").splitlines():
        if ln and not ln.startswith("#") and "," in ln:
            t, label = ln.split(",", 1)
            tags[t.strip()] = label.strip()
    return tags


_TEX_CACHE: dict[str, str] = {}


def tag_statement(text_repo: str, label: str) -> tuple[str, str] | None:
    """(kind, TeX of the statement environment) for a full label such as
    `brauer-lemma-finite-central-simple-algebra`, or None."""
    m = LABEL_RE.match(label)
    if not m:
        return None
    chapter, kind, name = m.groups()
    if chapter not in _TEX_CACHE:
        try:
            _TEX_CACHE[chapter] = git_show(text_repo, TEXT_COMMIT, chapter + ".tex")
        except subprocess.CalledProcessError:
            return None
    tex = _TEX_CACHE[chapter]
    at = tex.find("\\label{%s-%s}" % (kind, name))
    if at < 0:
        return None
    b = tex.rfind("\\begin{%s}" % kind, 0, at)
    e = tex.find("\\end{%s}" % kind, at)
    if b < 0 or e < 0 or tex.count("\n", b, at) > 3:
        return None
    return kind, tex[b:e + len("\\end{%s}" % kind)]
