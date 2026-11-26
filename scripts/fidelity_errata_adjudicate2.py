"""Assemble the supervisor's adjudication of the second errata pass, one row per claim.

Usage: python fidelity_errata_adjudicate2.py <text-repo> <errata-pass-2-dir> <out.jsonl> <out.md>

Reads, under <errata-pass-2-dir>:
  verdicts.jsonl                 the two blind readers (fidelity_errata_tabulate2.py)
  resolve/reviews/, resolve/reviews-round2/   resolution answers, <TAG>-astra and
                                 <TAG>-opus-claude; the closing verdict line of each is read
  helper-notes/F??.json          what a helper session checked for each live tag
  checks-rerun.json              the supervisor's rerun of the helpers' scripts (run_all.py)
  adjudication-overrides.json    the supervisor's own decisions, written by hand

The script does no mathematics and decides nothing. It applies one default rule and lets the
overrides replace it:

  Default. If both blind readers and the helper give the same verdict on the alleged error,
  that is the verdict, the shape and the verdict on the correction are the helper's, and the
  settling object and its pieces are the helper's, each piece carrying how it was reached.
  Any other tag must have an override, or the script stops.

Statuses use the words of CONVENTIONS.md. The parties: "Opus reader" is the isolated Claude
arm, claude-opus-5-5 as the runner reported it; "Astra" is gpt-6.2-astra as requested (the
runner reports no model for that arm); "helper" is a Claude Opus subagent of the supervisor's
session, which saw both readers' answers and could read the pinned sources; "supervisor" is
the session that wrote the overrides. The Opus reader, the helper and the supervisor are one
model family, so their agreement is robustness, not independence.
"""
from __future__ import annotations

import collections
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_lib as fl  # noqa: E402

SCRIPT = re.compile(r"check_[0-9A-Za-z_]+\.py")
GROUP = {"false": "S", "step": "P", "misprint": "T"}


def closing_line(path: str, tag: str) -> dict | None:
    if not os.path.exists(path):
        return None
    lines = [l for l in open(path, encoding="utf-8").read().split("\n")
             if re.match(r"^[\s`*>|-]*%s[`*\s]*\|" % tag, l)]
    if not lines:
        return {"verdict": "no verdict line"}
    f = [x.strip(" `*") for x in lines[-1].split("|")]
    return {"verdict": f[1], "kind": f[2] if len(f) > 2 else "",
            "correction": f[3] if len(f) > 4 else ""}


def first_sentences(text: str, cap: int = 330) -> str:
    text = " ".join((text or "").split())
    if len(text) <= cap:
        return text
    cut = text.rfind(". ", 0, cap)
    return text[:cut + 1] if cut > 80 else text[:cap].rstrip() + " ..."


def main() -> None:
    text_repo, pdir, out_jsonl, out_md = sys.argv[1:5]
    tags = fl.load_tags(text_repo)
    rows = [json.loads(l) for l in open(os.path.join(pdir, "verdicts.jsonl"), encoding="utf-8")]
    over = json.load(open(os.path.join(pdir, "adjudication-overrides.json"), encoding="utf-8"))
    helper = {}
    for f in sorted(glob.glob(os.path.join(pdir, "helper-notes", "F*.json"))):
        for r in json.load(open(f, encoding="utf-8")):
            helper[r["tag"]] = r
    rerun = {r["script"]: r for r in json.load(
        open(os.path.join(pdir, "checks-rerun.json"), encoding="utf-8"))}
    out = []
    for r in rows:
        tag = r["tag"]
        ov = over.get(tag, {})
        if r["role"] != "live" and not ov.get("control"):
            continue
        h = helper.get(tag)
        res = []
        for rnd, d in ((1, "resolve/reviews"), (2, "resolve/reviews-round2")):
            for arm, suffix in (("Astra", "astra"), ("Opus", "opus-claude")):
                c = closing_line(os.path.join(pdir, d, "%s-%s.answer.md" % (tag, suffix)), tag)
                if c:
                    res.append({"round": rnd, "arm": arm, **c})
        agree = h is not None and r["claude"] == r["astra"] == h["verdict_error"]
        if "verdict_error" in ov:
            verdict, how = ov["verdict_error"], "supervisor's decision (override)"
        elif agree:
            verdict, how = r["claude"], "default: both blind readers and the helper agree"
        else:
            sys.exit("%s: readers and helper differ and there is no override" % tag)
        shape = ov.get("shape") or (h["shape"] if h else "")
        correction = ov.get("verdict_correction") or (h["verdict_correction"] if h else "")
        pieces = []
        for p in (h or {}).get("pieces", []):
            status = "(%s; by the helper" % p.get("how", "").strip()
            names = SCRIPT.findall(p.get("how", ""))
            if names:
                ok = all(n in rerun and rerun[n]["exit"] == 0 and rerun[n]["fail"] == 0
                         for n in names)
                status += "; rerun: supervisor" if ok else "; RERUN FAILED OR MISSING"
            pieces.append({"piece": p.get("piece", ""), "result": p.get("result", ""),
                           "status": status + ")"})
        # status of the verdict itself, in the words of CONVENTIONS.md
        st = []
        both = r["claude"] == r["astra"]
        if r["role"] != "live":
            st.append("(on paper: supervisor; refereed: Astra, in the earlier full review)")
            st.append("(this pass: Opus reader and Astra, blind, both `stands`)")
        elif both and r["claude"] in ("stands", "fails"):
            st.append("(on paper: Opus reader; agreed: Astra, separately, from the same packet)")
        elif both and r["claude"] == "not-a-claim":
            st.append("(read: the packet's excerpts, by the Opus reader and by Astra, separately)")
        else:
            st.append("(first round: Opus reader `%s`, Astra `%s`)" % (r["claude"], r["astra"]))
        for rnd in (1, 2):
            got = [x for x in res if x["round"] == rnd]
            if got:
                st.append("(resolution round %d, with the missing text and the earlier answers "
                          "shown: %s; refereed, not agreed)" % (rnd, ", ".join(
                              "%s `%s`" % (x["arm"], x["verdict"]) for x in got)))
        if h:
            st.append("(refereed: helper, `%s`, confidence %s)" % (
                h["verdict_error"], h.get("confidence", "not stated")))
        st += ov.get("own_checks", [])
        if not ov.get("own_checks"):
            st.append("(supervisor: read the helper's record and the readers' reasons; "
                      "did not work the mathematics)")
        label = tags.get(tag, "")
        m = fl.LABEL_RE.match(label)
        sentence = ov.get("sentence") if "sentence" in ov else first_sentences(
            (h or {}).get("claim", ""))
        out.append({
            "tag": tag, "label": label, "where": "%s, %s" % (m.group(2), m.group(1)) if m else "",
            "packet": r["packet"], "item": "control with a known answer" if r["role"] != "live"
            else "live",
            "first_round": {"opus": [r["claude"], r["claude_kind"], r["claude_correction"]],
                            "astra": [r["astra"], r["astra_kind"], r["astra_correction"]]},
            "resolution": res,
            "helper": {"verdict_error": h["verdict_error"],
                       "verdict_correction": h["verdict_correction"], "shape": h["shape"],
                       "confidence": h.get("confidence")} if h else None,
            "shape": shape, "settling_object": (h or {}).get("settling_object", ""),
            "pieces": pieces, "reading": (h or {}).get("reading", ""),
            "conventions": (h or {}).get("conventions", ""),
            "verdict_error": verdict, "verdict_correction": correction, "decided_by": how,
            "status": st, "note": ov.get("note", ""),
            "helper_notes": (h or {}).get("notes", ""),
            "list_group": GROUP.get(shape, "S") if verdict == "stands" else "",
            "less_certain": bool(h and h.get("confidence") in ("medium", "low")),
            "sentence": sentence,
        })
    with open(out_jsonl, "w", encoding="utf-8", newline="\n") as f:
        for row in out:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    md = ["| Tag | Shape | Alleged error | Correction | First round (Opus / Astra) | Resolution "
          "| Helper | Pieces computed / on paper / read / not checked | Decided by |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for row in out:
        kinds = collections.Counter()
        for p in row["pieces"]:
            s = p["status"]
            kinds["computed" if "computed" in s else "on paper" if "on paper" in s
                  else "read" if "read" in s else "not checked"] += 1
        resn = "; ".join("r%d %s %s" % (x["round"], x["arm"], x["verdict"])
                         for x in row["resolution"]) or "-"
        md.append("| %s | %s | %s | %s | %s / %s | %s | %s | %d / %d / %d / %d | %s |" % (
            row["tag"], row["shape"], row["verdict_error"], row["verdict_correction"],
            row["first_round"]["opus"][0], row["first_round"]["astra"][0], resn,
            ("%s (%s)" % (row["helper"]["verdict_error"], row["helper"]["confidence"]))
            if row["helper"] else "-", kinds["computed"], kinds["on paper"], kinds["read"],
            kinds["not checked"], "override" if row["decided_by"].startswith("supervisor")
            else "default"))
    with open(out_md, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(md) + "\n")
    live = [x for x in out if x["item"] == "live"]
    print("rows:", len(out), "| live:", len(live))
    print("live verdicts:", dict(collections.Counter(x["verdict_error"] for x in live)))
    print("standing, by shape:", dict(collections.Counter(
        x["shape"] for x in live if x["verdict_error"] == "stands")))
    print("standing, correction:", dict(collections.Counter(
        x["verdict_correction"] for x in live if x["verdict_error"] == "stands")))
    print("standing, less certain:", sorted(
        x["tag"] for x in live if x["verdict_error"] == "stands" and x["less_certain"]))
    print("decided by override:", sorted(x["tag"] for x in live
                                         if x["decided_by"].startswith("supervisor")))
    n_pieces = collections.Counter()
    for x in live:
        for p in x["pieces"]:
            s = p["status"]
            n_pieces["computed" if "computed" in s else "on paper" if "on paper" in s
                     else "read" if "read" in s else "other"] += 1
    print("pieces:", dict(n_pieces), "| with a failed or missing rerun:",
          sum(1 for x in out for p in x["pieces"] if "RERUN FAILED" in p["status"]))


if __name__ == "__main__":
    main()
