"""Write one plain list of the claimed Stacks Project errata that have been checked.

Usage: python fidelity_errata_list.py <text-repo> <errata-pass-dir> <out.md>
           [<errata-pass-2/adjudication.jsonl>]

Sources: the two-model pass (verdicts.jsonl, the rows where both readers said the claim
stands) and the entries below, which were adjudicated outside that pass (FINDINGS.md sections
F and G, the four REVIEW files, resolve-pass/RESULTS.md). The entries below are hand-written;
change them here, not in the output.

The optional fourth argument is the supervisor's adjudication of the second pass
(fidelity_errata_adjudicate2.py). Its rows with verdict `stands` are added at level H, its
rows with verdict `fails` join section 5, and the closing paragraph is written from its
counts. To change a second-pass line, change adjudication-overrides.json and rebuild.
"""
from __future__ import annotations

import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fidelity_lib as fl  # noqa: E402

STATEMENT = ("false-statement", "missing-hypothesis", "edge-case", "parameter-range")

# (tags, check level, group, sentence). Groups: S statement, P proof gap.
HAND = [
    (["0DHL", "0DHM", "0DHN", "0DHP"], "A", "S",
     "Cohomological descent for a proper hypercovering is printed for all complexes. It fails "
     "for coefficients that are not torsion (Q on a normal surface whose resolution has a nodal "
     "exceptional curve). Four statements, one error."),
    (["0B9A"], "A", "S",
     "Representability of Hilb^d: false at d = 1 unless X -> S is separated (the line with a "
     "doubled origin). True as printed for d >= 2."),
    (["0EFI"], "A", "S",
     "False for negative d (a semilocal line with s = 1, d = -1). The printed proof also has "
     "one arrow pointing the wrong way."),
    (["0DZ2"], "A", "S",
     "(2) => (1) fails when I^3 = 0 and I^2 != 0, even for a cyclic module. True for I^2 = 0. "
     "Two unrelated counterexamples."),
    (["0EZK"], "B", "S",
     "Submersive is not enough; the map must be universally submersive. Counterexample in "
     "characteristic 2."),
    (["09RK"], "B", "S",
     "The conclusion that j is a regular immersion is false (Spec k ⊔ Spec k[ε])."),
    (["0935"], "B", "S",
     "Part (1): sections over a quasi-compact object do not commute with arbitrary coproducts "
     "of sheaves of sets."),
    (["05UY"], "B", "S", "p_* does not commute with coequalizers."),
    (["0E8S"], "B", "S",
     "On a scheme with exactly one closed point both conditions can hold while V generates "
     "nothing (X = Spec k[t]/(t^2), V = k·t)."),
    (["0C5H", "0BIC"], "C", "S",
     "False without quasi-compactness: infinitely many planes need infinitely many blowups. "
     "Neither statement says Noetherian or quasi-compact."),
    (["0CXX"], "B", "S",
     "Fails for the zero abelian variety. The section's construction excludes it; the lemma's "
     "wording does not."),
    (["0DS6"], "C", "S", "\"Exactly one of\" fails when both dimensions are infinite."),
    (["0AEU"], "B", "S",
     "Needs Z -> X of finite presentation. Counterexample over k[x1, x2, ...]/(xi^2)."),
    (["0GEJ"], "D", "S", "An index is wrong: a + r is printed as a + 1."),
    (["053U"], "B", "S",
     "The density claim fails when x != x' lie in the same fibre (the affine line over a "
     "field, its generic point and a closed point)."),
    (["053V"], "B", "S",
     "Remark on 053U. Its last clause (the points can avoid any closed set not containing x) "
     "fails in the same case."),
    (["0DS4"], "B", "S",
     "\"Equality on a dense open\" fails without quasi-compactness of f (a line with infinitely "
     "many thickened origins)."),
    (["0GVN"], "B", "S",
     "For an index set too large for the site, the colimit does not meet the set-theoretic "
     "condition in the source's own definition of a formal algebraic space. A size proviso, "
     "not a geometric error."),
    (["0G8C"], "C", "S",
     "Gysin projection formula: a sign (-1)^{qc} is missing. Three model readings trace it to "
     "the same sentence of the printed proof and to the source's own rule for shifting a tensor "
     "factor. The chase was not redone by hand, and the library's Gysin map was not compared "
     "with the source's."),
    (["0E30"], "B", "P",
     "The statement is true. The printed proof applies 0E2N where its Tor-amplitude hypothesis "
     "fails (B = k[u,v]/(u,v)^2, M the dualizing module)."),
]
FAILED = [
    ("0DMY", "The library reads \"geometrically reduced and connected\" as \"geometrically "
             "reduced, and connected\" and records an erratum. Read as \"geometrically reduced "
             "and geometrically connected\" the printed clause is correct."),
    ("08K6", "The library adds a size bound and calls its absence a Stacks erratum. The bound "
             "comes from the library's own fixed-size site."),
]
LEVELS = {
    "A": "full written review, step by step, refereed by an outside model",
    "B": "example worked or source passage read by Claude as supervisor, and an outside model agrees",
    "C": "two model readings agree; nothing worked by hand",
    "D": "one outside model only",
    "H": "second pass: two blind readers agree (Claude Opus 5.5 and GPT), with unmarked "
         "controls in the same packet, and a helper session checked the example piece by piece",
}
# How each letter reads in the status words of packets/fidelity-v1/CONVENTIONS.md, section 1.
# Moved here from that file on 25 November 2026.
READING = {
    "A": "`on paper` by the supervisor, `refereed` by an outside model. True of all four: each "
         "has a written step-by-step check.",
    "B": "`on paper` by the supervisor, and an outside model reached the same proposition. "
         "`agreed` only where that model argued it separately.",
    "C": "Two model readings of the same packet. `agreed` only where each gave positive "
         "reasoning; both could share an error in the packet.",
    "D": "One outside model. `on paper` only where it supplied an argument.",
    "H": "`on paper` by one blind reader, `agreed` by the other from the same packet, "
         "`refereed` by a helper session that saw both answers. Pieces are `computed` where "
         "errata-pass-2/adjudication.jsonl says so, and those scripts were `rerun` by the "
         "supervisor. Six needed a resolution round first; for those the readers had seen "
         "earlier answers, so `refereed`, not `agreed`. The supervisor read the helper's "
         "record and worked the mathematics for a few lines only.",
}


def main() -> None:
    text_repo, pass_dir, out_path = sys.argv[1:4]
    pass2 = []
    if len(sys.argv) > 4:
        pass2 = [json.loads(ln) for ln in open(sys.argv[4], encoding="utf-8")]
    tags = fl.load_tags(text_repo)

    def where(tag: str) -> str:
        m = fl.LABEL_RE.match(tags.get(tag, ""))
        return "%s, %s" % (m.group(2), m.group(1)) if m else "label not found"

    groups: dict[str, list[tuple[str, str]]] = {"S": [], "X": [], "P": [], "T": []}
    for tg, level, group, text in HAND:
        head = ", ".join(tg)
        groups[group].append((tg[0], "%s [%s] (%s) %s" % (head, level, where(tg[0]), text)))
    n_pass = 0
    for ln in open(os.path.join(pass_dir, "verdicts.jsonl"), encoding="utf-8"):
        r = json.loads(ln)
        if not (r["claude"] == "stands" and r["astra"] == "stands"):
            continue
        n_pass += 1
        ck, ak = r["claude_kind"], r["astra_kind"]
        if ck in STATEMENT and ak in STATEMENT:
            group, note = "S", ""
        elif ck == ak == "proof-gap":
            group, note = "P", ""
        elif ck == ak == "typo":
            group, note = "T", ""
        else:
            group, note = "X", " (readers classed it as %s and %s)" % (ck, ak)
        groups[group].append((r["tag"], "%s [C] (%s) %s%s" % (
            r["tag"], where(r["tag"]), r["claude_says"].strip(), note)))

    failed = list(FAILED)
    n2 = collections.Counter()
    for r in pass2:
        if r["item"] != "live":
            continue
        n2[r["verdict_error"]] += 1
        if r["verdict_error"] == "stands":
            groups[r["list_group"]].append((r["tag"], "%s [H] (%s) %s%s" % (
                r["tag"], where(r["tag"]), r["sentence"],
                " (less certain)" if r["less_certain"] else "")))
        elif r["verdict_error"] == "fails":
            failed.append((r["tag"], r["sentence"]))

    titles = [
        ("S", "1. The printed statement is false, or needs one more hypothesis"),
        ("X", "2. The two readers agree the text is wrong and class the fault differently"),
        ("P", "3. The statement is true; the printed proof has a gap"),
        ("T", "4. Misprints"),
    ]
    n_first = sum(len(tg) if tg[0] in ("0C5H",) else 1 for tg, *_ in HAND) + n_pass
    n_claims = n_first + n2["stands"]
    out = ["# Claimed errors in the Stacks Project that held up when checked", "",
           "25 November 2026. Stacks Project text at commit a5811b23 (16 April 2026). Lean",
           "library AxiomMath/Stacks at commit f56a316d.", "",
           "Who found these. Every item was found by the authors of the AxiomMath/Stacks Lean",
           "library and is recorded in that library's documentation. We did not find them. We",
           "took each claim and tried to knock it down, using three AI models (Claude, GPT and",
           "Gemini) kept apart from one another.", "",
           "How far to trust the list. Nothing here was compiled in Lean by us, and no",
           "mathematician has read it. The letter in brackets says how each item was checked:",
           ""]
    out += ["- [%s] %s" % (k, v) for k, v in LEVELS.items()]
    out += ["", "The letters map onto the status words of ../CONVENTIONS.md (section 1) only under",
            "conditions:", ""]
    out += ["- [%s] %s" % (k, v) for k, v in READING.items()]
    out += ["", "Each line: tag(s), check level, (kind of result, chapter file), what is wrong.",
            "A tag XXXX is at https://stacks.math.columbia.edu/tag/XXXX",
            "On [C] lines the sentence is quoted from one model's answer; \"I\" there is that",
            "model. On [H] lines the sentence is the helper's or the supervisor's, and",
            "\"(less certain)\" marks a line the helper rated below high confidence.", "",
            "Counts: %d claims stand, in %d lines below (%d from the first round of work, %d"
            % (n_claims, sum(len(v) for v in groups.values()), n_first, n2["stands"]),
            "from the second pass). %d did not hold up (section 5)." % len(failed), ""]
    for key, title in titles:
        rows = sorted(groups[key])
        out += ["## %s (%d lines)" % (title, len(rows)), ""]
        out += ["- " + text for _, text in rows]
        out.append("")
    out += ["## 5. Claims by the library that did not hold up (%d)" % len(failed), "",
            "In these the Stacks Project is right and the library's note is wrong. None is a",
            "wrong theorem in the library.", ""]
    out += ["- %s (%s) %s" % (t, where(t), s) for t, s in sorted(failed)]
    out += ["", "## Not on this list", ""]
    if pass2:
        out += ["The word searches flagged 105 further results. The second pass read them all",
                "(errata-pass-2/RESULTS.md). Besides the lines above, %d of them turned out"
                % n2["not-a-claim"],
                "not to be claims against the tag: the library's remark concerns a neighbouring",
                "tag, or records a step the source itself says it omits. None is left unread",
                "or open. The searches match words; a claim worded differently would not have",
                "been found, so the list is not known to be complete.", ""]
    else:
        out += ["About 106 further results are flagged by a word search as possible claimed",
                "corrections and have not been read.", ""]
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("claims standing:", n_claims, "| lines:", {k: len(v) for k, v in groups.items()},
          "| from the pass:", n_pass)


if __name__ == "__main__":
    main()
