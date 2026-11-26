"""Recover C4, C5, C6 over Q[b,c,d,e,j] from D, C7, C8, C9 in the w=1 chart.

Pass an archived exact.json[.gz] or a W1Suffix.lean produced by --write-lean.
Singular reads a self-contained program on stdin.  An alternate launch command
(e.g. --singular-command wsl -e Singular) must be the last argument.
"""

import argparse
import gzip
import json
import re
import subprocess
from pathlib import Path

from check_sparse_cube_independent_identity import cube_equations, parse_integer


# Five base-16 exponents in bcdej order occupy the low 20 bits. The rest
# encodes twice the absolute numerator, plus one for a negative numerator.
OK = "Exact six-cofactor identity verified"
NAMESPACE = "PEqualNP.Outside.L_gct_234"
LEAN_HELPERS = """private def signed (n : Nat) : Int :=
  if n % 2 = 0 then ((n / 2 : Nat) : Int) else -((n / 2 : Nat) : Int)

private def unpack (n : Nat) : Nat × Nat × Nat × Nat × Nat × Int :=
  (n % 16, (n / 16) % 16, (n / 256) % 16, (n / 4096) % 16,
   (n / 65536) % 16, signed (n / 1048576))
"""


def read_suffix(path):
    """Ignore all supplied prefix cofactors. Keep exactly D and the three tail tables."""
    tables = [{}, {}, {}]
    if path.suffix == ".lean":
        # Read the generated data declarations, independent of Lean's decoder.
        lines = path.read_text(encoding="utf8").splitlines()
        denominator = None
        slot = None
        headers = []
        for line in lines:
            m = re.fullmatch(r"private def suffixDen : Nat := 0x([0-9a-f]+)", line)
            if m:
                denominator = int(m[1], 16)
            m = re.fullmatch(r"private def suffix([789]) : List Nat :=", line)
            if m:
                slot = int(m[1]) - 7
                headers.append(slot)
            elif line.startswith("  ["):
                m = re.fullmatch(r"  \[([^\]]*)\](?: \+\+)?", line)
                if m is None or slot is None:
                    raise ValueError("Invalid packed data row")
                for literal in filter(None, m[1].split(",")):
                    if re.fullmatch(r"0x[0-9a-f]+", literal) is None:
                        raise ValueError("Invalid hexadecimal Nat literal")
                    value = int(literal, 16)
                    exponent = tuple((value >> (4*k)) & 15 for k in range(5))
                    a = value >> 20
                    coeff = -(a // 2) if a & 1 else a // 2
                    if exponent in tables[slot]:
                        raise ValueError("Repeated cofactor monomial")
                    tables[slot][exponent] = coeff
        if headers != [0, 1, 2]:
            raise ValueError("Expected the three generated suffix declarations")
    else:
        open_file = gzip.open if path.suffix == ".gz" else open
        with open_file(path, "rt", encoding="utf8") as stream:
            data = json.load(stream)
        denominator = parse_integer(data["denominator"])
        for row in data["rows"]:
            slot = row[0]
            if type(slot) is not int or not 0 <= slot < 6:
                raise ValueError("Invalid generator slot")
            if slot < 3:
                continue
            powers, coeff = row[1:-1], row[-1]
            if len(powers) != 5 or any(type(k) is not int or k < 0 for k in powers):
                raise ValueError("Expected five nonnegative integer exponents")
            exponent = tuple(powers)
            if exponent in tables[slot-3]:
                raise ValueError("Repeated cofactor monomial")
            tables[slot-3][exponent] = parse_integer(coeff)
    if denominator is None or denominator <= 0:
        raise ValueError("Expected a positive denominator")
    if path.suffix == ".lean" and "\n".join(lines) + "\n" != lean_source(denominator, tables):
        raise ValueError("Lean input differs from the canonical decoder and data declarations")
    return denominator, tables


def pack(exponent, coeff):
    if any(k >= 16 for k in exponent):
        raise ValueError("Four-bit Lean coordinate exceeded")
    return ((2 * abs(coeff) + (coeff < 0)) << 20) + sum(k << (4*i) for i, k in enumerate(exponent))


def lean_source(denominator, tables):
    lines = ["import Mathlib", "", f"namespace {NAMESPACE}", "",
             f"private def suffixDen : Nat := 0x{denominator:x}", "", LEAN_HELPERS]
    for slot, table in enumerate(tables, 7):
        codes = [f"0x{pack(m, a):x}" for m, a in sorted(table.items())]
        chunks = ["[" + ",".join(codes[i:i+32]) + "]" for i in range(0, len(codes), 32)]
        lines += [f"private def suffix{slot} : List Nat :=", "  " + " ++\n  ".join(chunks or ["[]"]), ""]
    lines += [f"end {NAMESPACE}"]
    return "\n".join(lines) + "\n"


def poly_text(poly):
    terms = []
    for powers, coeff in poly.items():
        factors = [str(coeff), *(f"{v}^{n}" for v, n in zip("bcdej", powers) if n)]
        terms.append("*".join(factors))
    return "+".join(terms).replace("+-", "-") or "0"


# After taking the first two equations the quotient is free over Q[b,e,j]
# on 1,d,c,cd. These four coordinates determine multiplication by G6.
SINGULAR_RECOVERY = """
proc coords(poly f, ideal K) {
  poly g = reduce(f,K);
  matrix v[4][1];
  v[1,1] = subst(subst(g,c,0),d,0);
  v[2,1] = subst(diff(g,d),c,0);
  v[3,1] = subst(diff(g,c),d,0);
  v[4,1] = diff(diff(g,d),c);
  if (g != v[1,1]+d*v[2,1]+c*v[3,1]+c*d*v[4,1]) {
    ERROR("four-coordinate normal form failed");
  }
  return(v);
}
proc recover() {
  ideal K = std(ideal(G[1],G[2]));
  if (size(K)!=2 || lead(K[1])!=d^2 || lead(K[2])!=c^2) {
    ERROR("unexpected leading terms in first two equations");
  }
  ideal B = 1,d,c,c*d;
  matrix M[4][4];
  matrix v;
  int i,k;
  for (i=1;i<=4;i++) {
    v = coords(G[3]*B[i],K);
    for (k=1;k<=4;k++) { M[k,i]=v[k,1]; }
  }
  poly delta = det(M);
  if (delta==0) { ERROR("multiplication by G6 has zero determinant"); }
  print("Determinant terms: "+string(size(delta)));
  poly tail = C7*G[4]+C8*G[5]+C9*G[6];
  poly R = D*H-tail;
  v = coords(R,K);
  poly C6,numer,ci;
  matrix Mi;
  for (i=1;i<=4;i++) {
    Mi=M;
    for (k=1;k<=4;k++) { Mi[k,i]=v[k,1]; }
    numer=det(Mi);
    ci=numer/delta;
    if (ci*delta!=numer) { ERROR("inexact Cramer division"); }
    C6=C6+ci*B[i];
  }
  poly remainder=R-C6*G[3];
  if (reduce(remainder,K)!=0) { ERROR("prefix remainder did not reduce to zero"); }
  matrix U;
  matrix Q=lift(ideal(G[1],G[2]),ideal(remainder),U);
  if (U[1,1]!=1) { ERROR("unexpected multiplier for the prefix lift"); }
  if (Q[1,1]*G[1]+Q[2,1]*G[2]+C6*G[3]+tail!=D*H) { ERROR("final product differs"); }
  print("Recovered C4,C5,C6 terms: "+string(size(Q[1,1]))+","+string(size(Q[2,1]))+","+string(size(C6)));
  print("Exact six-cofactor identity verified");
}
recover();
quit;
"""


def singular_source(denominator, tables):
    equations, target = cube_equations(1, "H")
    lines = ["ring r=0,(b,c,d,e,j),(a(2,3,2,1,1),a(0,16,10,0,0),dp);", "option(redSB);",
             "ideal G="+",".join(map(poly_text, equations))+";", "poly H="+poly_text(target)+";",
             f"number D={denominator};"]
    lines += [f"poly C{slot}={poly_text(t)};" for slot, t in enumerate(tables, 7)]
    return "\n".join([*lines, SINGULAR_RECOVERY])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--write-lean", type=Path, help="generate the standalone hexadecimal Nat suffix module")
    parser.add_argument("--emit-singular", type=Path, help="also save the standalone exact QQ checker")
    parser.add_argument("--singular-command", nargs=argparse.REMAINDER, default=["Singular"],
                        help="Singular executable or wrapper, followed by optional arguments")
    args = parser.parse_args()
    denominator, tables = read_suffix(args.certificate)
    if args.write_lean:
        args.write_lean.write_text(lean_source(denominator, tables), encoding="utf8", newline="\n")
        if read_suffix(args.write_lean) != (denominator, tables):
            raise ValueError("Generated Lean data differ from the input suffix")
    program = singular_source(denominator, tables)
    if args.emit_singular:
        args.emit_singular.write_text(program, encoding="ascii", newline="\n")
    if not args.singular_command:
        parser.error("--singular-command requires an executable")
    process = subprocess.run([*args.singular_command, "-q"], input=program, text=True,
                             encoding="utf8", errors="replace", capture_output=True)
    print(process.stdout, end="")
    # Singular can return zero on a failed command. Require the sentinel printed
    # inside recover after the full identity check, and check for diagnostics.
    if (process.returncode or OK not in process.stdout.splitlines()
            or any(line.lstrip().startswith("?") for line in process.stdout.splitlines())):
        raise SystemExit(process.stderr.strip() or "Singular did not verify the identity")


if __name__ == "__main__":
    main()
