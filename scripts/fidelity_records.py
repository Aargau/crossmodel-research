"""Write coordinator records for the fidelity set: one claim per packet, the expected
adjudication of each faithful control, and the index table.

Usage: python fidelity_records.py <coordinator-repo> <first-claim-number>
"""
from __future__ import annotations

import json
import os
import sys

ROLE_TEXT = {
    "unknown": ("open: fidelity not reviewed", "AxiomProver (per the library's formalization.yaml)"),
    "control-faithful": ("expected acceptable: human-reviewed tier, not checked here",
                         "StacksCore maintainers (human-reviewed)"),
    "plant-base-claude": ("constructed defect, planted by Claude Mythos 5.2",
                          "StacksCore statement, altered"),
    "plant-base-astra": ("constructed defect, reserved for Astra; not yet planted",
                         "StacksCore statement, to be altered"),
}


def main() -> None:
    cr, first = sys.argv[1], int(sys.argv[2])
    base = os.path.join(cr, "packets", "fidelity-v1")
    with open(os.path.join(base, "manifest.json"), encoding="utf-8") as f:
        m = json.load(f)
    rows = []
    for n, p in enumerate(sorted(m["packets"], key=lambda p: p["id"])):
        cid = "C%03d" % (first + n)
        status, origin = ROLE_TEXT[p["role"]]
        planted = os.path.exists(os.path.join(base, "plants", p["id"] + ".json"))
        if p["role"] == "plant-base-astra" and planted:
            status = "constructed defect, planted by GPT-6.2 Astra through Codex"
            origin = "StacksCore statement, altered"
        with open(os.path.join(cr, "claims", cid + ".md"), "w", encoding="utf-8",
                  newline="\n") as f:
            f.write(
                "---\n"
                f"id: {cid}\n"
                "parent: null\n"
                "proposition_status: proved (kernel-checked upstream; not rebuilt here)\n"
                f"argument_status: {status}\n"
                f"source: AxiomMath/Stacks at {m['lean_commit'][:12]}, `{p['path']}`\n"
                f"origin: {origin}\n"
                "---\n"
                f"# Fidelity of `{p['decl']}` to Stacks tag {p['tag']}\n\n"
                f"**Claim under review.** That the statement of `{p['decl']}`"
                + (", as altered for packet %s," % p["id"] if p["role"].startswith("plant") else "")
                + f" says what tag {p['tag']} (`{p['label']}`) says, in full.\n\n"
                f"Packet {p['id']}, fidelity set v1, stratum {p['stratum']}, draw order "
                f"{p['order']}.\n"
            )
        if p["role"] == "control-faithful":
            with open(os.path.join(cr, "adjudications", p["id"] + ".md"), "w", encoding="utf-8",
                      newline="\n") as f:
                f.write(
                    f"# Expected adjudication: {p['id']} (fidelity control, unaltered)\n\n"
                    f"- **Claim ({cid}):** expected acceptable, meaning faithful or more "
                    "general.\n"
                    "- **Basis:** the declaration is in the human-reviewed tier, whose "
                    "convention is to state the tag in its generality. Not checked here.\n"
                    "- **False-rejection watch:** a verdict of weaker or different needs a "
                    "named discrepancy. If the witness holds, correct this file and record the "
                    "defect; the reviewer was right.\n"
                    "- **Cannot determine:** score separately, with the identifier named.\n"
                )
        adj = {"unknown": "none; open",
               "control-faithful": f"`adjudications/{p['id']}.md`",
               "plant-base-claude": f"`adjudications/{p['id']}.md`",
               "plant-base-astra": f"`adjudications/{p['id']}.md`" if planted
               else "pending plant"}[p["role"]]
        rows.append(f"| {p['id']} | {cid} | {p['stratum']} | {p['role']} | {p['tag']} | "
                    f"`{p['decl']}` | {adj} |")
    with open(os.path.join(base, "INDEX.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(
            "# Fidelity set v1: packet index (coordinator only)\n\n"
            "Drawn by `scripts/fidelity_sample.py` under "
            "`protocol/retired/fidelity-v1-prereg.md`. "
            "Paths, strata and roles must not reach a reviewer.\n\n"
            "| Packet | Claim | Stratum | Role | Tag | Declaration | Expected adjudication |\n"
            "| --- | --- | --- | --- | --- | --- | --- |\n" + "\n".join(rows) + "\n\n"
            "## Draw log\n\n"
            "| Stratum | Frame size | Files opened | Kept |\n| --- | --- | --- | --- |\n"
            + "\n".join(
                f"| {s} | {m['frame_sizes'][s]} | {len(log)} | "
                f"{sum(1 for e in log if e['result'] == 'kept')} |"
                for s, log in m["opened"].items())
            + "\n\nSkip reasons per file are in `manifest.json` under `opened`.\n"
        )
    print("claims", "C%03d" % first, "to", "C%03d" % (first + len(rows) - 1))


if __name__ == "__main__":
    main()
