"""Lay out the batches of the second errata pass: live tags plus three controls per batch.

Usage: python fidelity_errata_plan2.py <live-tags.txt> <controls.json> <plants.json> <seed>
           <out-plan.json> [<prefix>]

controls.json: {"genuine": [...], "nonclaim": [...], "plant": [...],     one per batch each
                "borrow": {"053I": "0BBJ"}, "apart": [["0A3H", "0EZK"]]}
plants.json:   {"plants": {"TAG": [{"title": ..., "text": ...}]}}

The live tags are cut into as many consecutive runs as there are controls of each kind, so
neighbouring tags stay in one packet. Each batch then gets one control of each kind and is
shuffled, so the controls sit at positions that differ from batch to batch and no ordering
gives them away. The control lists are themselves shuffled before being dealt out; a pair
listed under "apart" never lands in one batch. Everything random comes from the seed.

The plan this writes names the role of every tag. It is the answer key's machine-readable
half: keep it with the key, and never paste it into a packet. fidelity_errata_batches2.py
reads only "batches", "supplied" and "borrow" from it.
"""
from __future__ import annotations

import json
import random
import sys


def main() -> None:
    live_path, controls_path, plants_path, seed, out_path = sys.argv[1:6]
    prefix = sys.argv[6] if len(sys.argv) > 6 else "F"
    live = sorted(set(open(live_path, encoding="utf-8").read().split()))
    controls = json.load(open(controls_path, encoding="utf-8"))
    plants = json.load(open(plants_path, encoding="utf-8"))["plants"]
    kinds = ("genuine", "nonclaim", "plant")
    n = len(controls["plant"])
    assert all(len(controls[k]) == n for k in kinds), "one control of each kind per batch"
    assert all(t in plants for t in controls["plant"]), "a plant has no text"
    used = [t for k in kinds for t in controls[k]]
    assert len(set(used)) == len(used) and not set(used) & set(live), "a control is repeated"
    apart = [set(p) for p in controls.get("apart", [])]
    attempt = 0
    while True:
        rng = random.Random("%s|deal|%d" % (seed, attempt))
        dealt = {k: rng.sample(controls[k], n) for k in kinds}
        rows = [{dealt[k][i] for k in kinds} for i in range(n)]
        if not any(p <= row for p in apart for row in rows):
            break
        attempt += 1
    base, extra = divmod(len(live), n)
    batches, roles, positions, at = [], {}, {}, 0
    for i in range(n):
        size = base + (1 if i < extra else 0)
        chunk = live[at:at + size]
        at += size
        role = {t: "live" for t in chunk}
        for k in kinds:
            role[dealt[k][i]] = k
        order = sorted(role)
        random.Random("%s|order|%d" % (seed, i)).shuffle(order)
        pid = "%s%02d" % (prefix, i + 1)
        batches.append(order)
        roles[pid] = role
        positions[pid] = {k: order.index(dealt[k][i]) + 1 for k in kinds}
    plan = {"prefix": prefix, "seed": seed, "deal_attempt": attempt, "batches": batches,
            "roles": roles, "control_positions": positions,
            "supplied": {t: plants[t] for t in controls["plant"]},
            "borrow": controls.get("borrow", {})}
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(plan, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("live tags:", len(live), "| batches:", n, "| sizes:", [len(b) for b in batches])
    for pid, pos in positions.items():
        print(pid, "of", len(roles[pid]), "control positions", pos)


if __name__ == "__main__":
    main()
