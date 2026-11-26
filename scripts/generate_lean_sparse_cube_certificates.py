"""Generate positional integer coefficient data and the chart expressions used by Lean."""
import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_sparse_cube_independent_identity import cube_equations

OUT = ROOT / "lean/SparseCubes"
DATA = OUT / "Data"
VARS = ("b", "c", "d", "e", "j")
WITNESSES = (
    ROOT / "adjudications/s3-cofactor/w0-rational-H.json.gz",
    ROOT / "adjudications/rational-certificate/w1.json.gz",
)


def split(poly):
    if not poly:
        return []
    result = [{} for _ in range(max(m[0] for m in poly)+1)]
    for (k,*m), coeff in poly.items():
        result[k][tuple(m)] = int(coeff)
    return result


def horner(p, variables):
    if not p:
        return "0"
    if not variables:
        return str(p[()])
    expr = "0"
    for f in reversed(split(p)):
        head = horner(f,variables[1:])
        prod = "0" if expr == "0" else variables[0] if expr == "1" else f"({variables[0]}*{expr})" if not expr.startswith('-') else f"({variables[0]}*({expr}))"
        expr = prod if head == "0" else head if prod == "0" else f"({head} + {prod})"
    return expr


def lean_tower(p,n):
    if n == 0:
        return str(p.get((),0))
    return "["+", ".join(lean_tower(f,n-1) for f in split(p))+"]"


def emit(file, lines):
    file.write_text("\n".join(lines)+"\n", encoding="utf8", newline="\n")


def curved_rows(cofactors, equations, target):
    """Partition the integer arithmetic by its first two exponents.

    These shapes are only performance hints. The Lean proof checks every list
    length before the individual coefficient results can imply the full identity.
    """
    support = {m[:2] for m in target}
    for c, f in zip(cofactors, equations):
        left = {m[:2] for m in c}
        right = {m[:2] for m in f}
        support.update((i+k,j+l) for i,j in left for k,l in right)
    counts = [1+max(j for i,j in support if i == row)
              for row in range(1+max(i for i,j in support))]
    total = "w1NegH"
    for slot in range(6):
        total = f"(add 5 {total} (mul 5 w1C{slot} w1P{slot}))"
    pre = ["set_option maxRecDepth 100000", "set_option maxHeartbeats 0"]
    emit(DATA / "CurvedSum.lean", [
        "import SparseCubes.CertificateSlices", "import SparseCubes.Data.Chart1", "",
        "namespace SparseCubes.Certificate", "", *pre, "",
        "def w1Sum : Tower 5 := " + total, "",
        "def w1Row (i : Nat) : Tower 4 := slice 4 w1Sum i", "",
        "def w1Cell (i j : Nat) : Tower 3 := slice 3 (w1Row i) j", "",
        "end SparseCubes.Certificate"])
    for i, count in enumerate(counts):
        lines = ["import SparseCubes.Data.CurvedSum", "", "namespace SparseCubes.Certificate",
                 "", *pre]
        for j in range(count):
            lines += ["", f"private theorem cell{j} : isZero 3 (w1Cell {i} {j}) = true := by rfl"]
        lines += ["", f"theorem w1Row{i}_checked : isZero 4 (w1Row {i}) = true := by",
                  f"  apply of_slices (N := {count})", "  · decide", "  · intro j hj",
                  "    interval_cases j", *(f"    · exact cell{j}" for j in range(count)),
                  "", "end SparseCubes.Certificate"]
        emit(DATA / f"CurvedRow{i}.lean", lines)


def main():
    DATA.mkdir(exist_ok=True)
    formulas = ["import Mathlib.Data.Real.Basic", "", "namespace SparseCubes.Certificate", ""]
    for w, filename in enumerate(WITNESSES):
        fs,h = cube_equations(w, "H")
        if w == 0:
            formulas += ["def chartH (b c d e j : ℝ) : ℝ :=", "  "+horner(h,VARS), ""]
        for i,f in enumerate(fs):
            formulas += [f"def w{w}G{i} (b c d e j : ℝ) : ℝ :=", "  "+horner(f,VARS), ""]
        witness = json.loads(gzip.decompress(filename.read_bytes()))
        if w == 1:
            den = int(witness["denominator"])
            rows = witness["rows"]
        else:
            den = int(witness["target_multiplier"])
            rows = ((i,*m,a) for i,terms in enumerate(witness["multipliers"]) for a,*m in terms)
        cs = [{} for _ in range(6)]
        for i,*m,a in rows:
            cs[i][tuple(m)] = int(a)
        if w == 1:
            curved_rows(cs,fs,h)
        header = ["import SparseCubes.CertificateKernel","","set_option maxRecDepth 100000", "set_option maxHeartbeats 0", "", "namespace SparseCubes.Certificate", ""]
        group = []
        hneg = {m:-int(a)*den for m,a in h.items()}
        for key,p in [(f"w{w}NegH",hneg), *[(f"w{w}P{i}",f) for i,f in enumerate(fs)], *[(f"w{w}C{i}",f) for i,f in enumerate(cs)]]:
            group += [f"def {key} : Tower 5 :=", "  "+lean_tower(p,5), ""]
        group += [f"def w{w}Den : Int := {den}", ""]
        emit(DATA/f"Chart{w}.lean",header+group+["end SparseCubes.Certificate"])
    emit(OUT/"CertificatePolynomials.lean",formulas+["end SparseCubes.Certificate"])


if __name__ == "__main__":
    main()
