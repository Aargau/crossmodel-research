"""List the flagged tags that no pass has read, for the second errata pass.

Usage: python fidelity_errata_unread.py <v2-substantive.txt> <v2-typo.txt> <v1-substantive.txt>
           <v1-typo.txt> <errata-pass/verdicts.jsonl> <errata-attrs.jsonl> <out.json>

Unread = (tags of the two v2 lists) minus (tags of the two v1 lists) minus (tags with a row in
verdicts.jsonl), plus the tags whose rows in errata-attrs.jsonl have "known": false, minus
053U (read in the resolution round). Every file is parsed; nothing is found by text search
(a text search matched quotations inside other rows once; see ENGINEERING.md).

The four .txt lists were written by tools/errata_stats.py from the docstring scan and sit
outside the repository; this script's output records what they held.
"""
import json
import sys


def words(path):
    return set(open(path, encoding="utf-8").read().split())


def main():
    v2s, v2t, v1s, v1t = (words(p) for p in sys.argv[1:5])
    verd = {json.loads(l)["tag"] for l in open(sys.argv[5], encoding="utf-8") if l.strip()}
    rows = [json.loads(l) for l in open(sys.argv[6], encoding="utf-8") if l.strip()]
    attr_new = {r["tag"] for r in rows if r["known"] is False}
    doc = (v2s | v2t) - v1s - v1t - verd
    att = attr_new - {"053U"}
    out = {"counts": {"v2_substantive": len(v2s), "v2_typo": len(v2t),
                      "v1_substantive": len(v1s), "v1_typo": len(v1t),
                      "verdict_rows": len(verd), "attr_rows": len(rows),
                      "attr_tags_known_false": len(attr_new),
                      "docstring_scan_unread": len(doc), "attribute_only_unread": len(att),
                      "overlap": len(doc & att), "unread": len(doc | att)},
           "docstring_scan": sorted(doc), "attribute_only": sorted(att),
           "unread": sorted(doc | att)}
    with open(sys.argv[7], "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    for k, v in out["counts"].items():
        print("%-26s %d" % (k, v))


if __name__ == "__main__":
    main()
