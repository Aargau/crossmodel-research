"""Export and verify the unspecialized w=1 Cramer divisions over Z[b,e,j].

Singular obtains the determinant, four modified determinants and four quotients
from the rank-four recovery used by check_sparse_cube_three_cofactor_recovery.
Rows in the resulting JSON are [b exponent, e exponent, j exponent, integer
coefficient as a string]. Quotients and dividends follow the basis 1,d,c,cd.

Each 'scales' entry is a positive integer encoded as a decimal string: the
exported divisor is scales.divisor times the rational determinant, the i-th
quotient is scales.quotients[i] times its rational quotient, and the i-th
dividend is scales.dividends[i] times its rational modified determinant.
"""

import argparse
import json
from fractions import Fraction
from math import lcm
from pathlib import Path
import subprocess

from check_sparse_cube_three_cofactor_recovery import OK, read_suffix, singular_source


# Singular's term extractor gives all five exponents; retain and check c,d
# explicitly before projecting the coefficient ring from bcdej to bej.
EMIT = """
proc emitOperand(int slot, poly f) {
  int n=size(f);
  print("operand "+string(slot)+" "+string(n));
  int k;
  poly term;
  for (k=1;k<=n;k++) {
    term=f[k];
    print("term "+string(slot)+" "+string(leadexp(term))+" "+string(leadcoef(term)));
  }
}
"""


def export_program(certificate):
    program = singular_source(*read_suffix(certificate))
    # Instrument the unmodified recovery at the point where Singular has
    # checked exact division. Guard the seam if the checker changes.
    proc, point = "proc recover() {", "    C6=C6+ci*B[i];"
    if program.count(proc) != 1 or program.count(point) != 1:
        raise ValueError("Expected the rank-four recovery procedure and coordinate accumulation")
    program = program.replace(proc, EMIT + proc)
    return program.replace(point, """    if (i==1) { emitOperand(0,delta); }
    emitOperand(i,numer);
    emitOperand(i+4,ci);
""" + point)


def read_operands(output):
    rows = [{} for _ in range(9)]
    counts = {}
    for line in output.splitlines():
        if line.startswith("operand "):
            _, slot, count = line.split()
            i = int(slot)
            if not 0 <= i < len(rows) or i in counts:
                raise ValueError("Unexpected operand header")
            counts[i] = int(count)
        elif line.startswith("term "):
            _, slot, exponents, coeff = line.split()
            i = int(slot)
            b,c,d,e,j = map(int, exponents.split(","))
            mon = (b,e,j)
            if (i not in counts or c != 0 or d != 0 or min(mon) < 0
                    or mon in rows[i] or Fraction(coeff) == 0):
                raise ValueError(f"Invalid Cramer term: {slot} {exponents} {coeff}")
            rows[i][mon] = Fraction(coeff)
    if counts != {i: len(f) for i, f in enumerate(rows)}:
        raise ValueError("Missing or truncated Singular operand")
    return rows


def multiply(f, g):
    # Independent sparse multiplication over Python's arbitrary-precision ints.
    result = {}
    for (b,e,j), x in f.items():
        for (h,k,l), y in g.items():
            m = (b+h,e+k,j+l)
            result[m] = result.get(m, 0) + x*y
    return {m: a for m, a in result.items() if a}


def integral(f, scalar):
    result = {}
    for m, a in f.items():
        k, remainder = divmod(scalar, a.denominator)
        if remainder:
            raise ArithmeticError("An operand is not integral at its chosen scale")
        result[m] = a.numerator*k
    return result


def encode(f):
    return [[*m, str(a)] for m, a in sorted(f.items())]


def make_export(rows):
    divisor, *others = rows
    if not divisor:
        raise ValueError("Zero divisor")
    s = lcm(*(a.denominator for a in divisor.values()))
    di = integral(divisor, s)
    result = {"divisor": encode(di), "dividends": [], "quotients": [],
              "scales": {"divisor": str(s), "quotients": [], "dividends": []}}
    for i, (n, q) in enumerate(zip(others[:4], others[4:]), 1):
        # S*T is the dividend scale. Choose T to clear denominators of Q
        # and of S*N together. No numerator comes from multiplying the oracle.
        t = lcm(*(a.denominator for a in q.values()),
                *((s*a).denominator for a in n.values()))
        qi, ni = integral(q, t), integral(n, s*t)
        if multiply(di, qi) != ni:
            raise ValueError(f"Integer product disagrees with modified determinant {i}")
        result["quotients"].append(encode(qi))
        result["dividends"].append(encode(ni))
        result["scales"]["quotients"].append(str(t))
        result["scales"]["dividends"].append(str(s*t))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--singular-command", nargs=argparse.REMAINDER, default=["Singular"])
    args = parser.parse_args()
    if not args.singular_command:
        parser.error("--singular-command requires an executable")
    process = subprocess.run([*args.singular_command, "-q"], input=export_program(args.certificate),
                             text=True, encoding="utf8", errors="replace", capture_output=True)
    diagnostics = [s for s in process.stdout.splitlines() if s.lstrip().startswith("?")]
    if process.returncode or OK not in process.stdout.splitlines() or diagnostics:
        raise SystemExit("\n".join(diagnostics) or process.stderr.strip() or "Singular verification failed")
    result = make_export(read_operands(process.stdout))
    text = json.dumps(result, separators=(",", ":")) + "\n"
    args.output.write_text(text, encoding="ascii", newline="\n")
    print("Verified all four unspecialized integer products.")
    print("Divisor terms", len(result["divisor"]))
    print("Dividend terms", [len(f) for f in result["dividends"]])
    print("Quotient terms", [len(f) for f in result["quotients"]])
    print("Scales", result["scales"])


if __name__ == "__main__":
    main()
