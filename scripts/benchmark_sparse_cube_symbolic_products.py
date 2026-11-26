"""Benchmark the four full products with unspecialized formal trivariate coefficients.

Input is the integer operand JSON from export_sparse_cube_cramer_operands.py.
Each case constructs lists of coefficients in ascending b, e and j order and
checks the nested Cauchy product, including every trailing coefficient. This
tests the supplied comparison quotient, without computing a division.

The independent standalone proofs import Init, use ordinary kernel reduction
via decide, and report synchronous theorem time and whole-process wall time.
By default run all four sequentially. Use --coordinate for a single case.
"""

import argparse
import json
from pathlib import Path
import subprocess
import time

LEAN = """import Init
set_option maxRecDepth 12000
set_option maxHeartbeats 0
set_option Elab.async false

abbrev Row := List Int
abbrev Plane := List Row
abbrev Coeffs := List Plane

def polyAdd {α : Type} (add : α → α → α) : List α → List α → List α
  | [], ys => ys
  | xs, [] => xs
  | x :: xs, y :: ys => add x y :: polyAdd add xs ys

def polyMul {α : Type} (zero : α) (isZero : α → Bool) (add mul : α → α → α)
    : List α → List α → List α
  | [], _ => []
  | _, [] => []
  | x :: xs, ys =>
    let rest := zero :: polyMul zero isZero add mul xs ys
    if isZero x then rest else polyAdd add (ys.map (mul x)) rest

def polyEq {α : Type} (zero : α) (eq : α → α → Bool) : List α → List α → Bool
  | [], ys => ys.all (eq zero)
  | xs, [] => xs.all (fun v => eq v zero)
  | x :: xs, y :: ys => eq x y && polyEq zero eq xs ys

def rowAdd : Row → Row → Row := polyAdd Int.add
def rowMul : Row → Row → Row := polyMul 0 (· == 0) Int.add Int.mul
def planeAdd : Plane → Plane → Plane := polyAdd rowAdd
def planeMul : Plane → Plane → Plane := polyMul [] List.isEmpty rowAdd rowMul
def tensorMul : Coeffs → Coeffs → Coeffs := polyMul [] List.isEmpty planeAdd planeMul
def tensorEq : Coeffs → Coeffs → Bool := polyEq [] (polyEq [] (polyEq 0 (· == ·)))
"""


def tensor_definitions(name, terms):
    planes = {}
    for b, e, j, coeff in terms:
        if any(type(k) is not int or k < 0 for k in (b, e, j)):
            raise ValueError("Expected a trivariate nonnegative exponent")
        row = planes.setdefault(b, {}).setdefault(e, {})
        if j in row:
            raise ValueError("Repeated monomial")
        if not isinstance(coeff, str):
            raise ValueError("Expected a decimal integer coefficient string")
        value = int(coeff)
        if str(value) != coeff:
            raise ValueError("Expected a canonical decimal integer coefficient")
        row[j] = value

    plane_text = []
    for b in range(max(planes, default=-1) + 1):
        plane = planes.get(b, {})
        row_text = []
        for e in range(max(plane, default=-1) + 1):
            row = plane.get(e, {})
            digits = [hex(row.get(j, 0)) for j in range(max(row, default=-1) + 1)]
            row_text.append("[" + ",".join(digits) + "]")
        plane_text.append("[\n" + ",\n".join(row_text) + "\n]")
    # Small closed constants keep code generation for dense output data below
    # Lean's recursion bound independently of the polynomial calculation.
    names = [f"{name}Plane{i}" for i in range(len(plane_text))]
    declarations = [f"private def {label} : Plane := {literal}\n"
                    for label, literal in zip(names, plane_text)]
    declarations.append(f"private def {name} : Coeffs := [" + ",".join(names) + "]\n")
    return "\n".join(declarations)


def benchmark_source(data, i):
    source = LEAN
    for name, terms in (("divisor", data["divisor"]), ("quotient", data["quotients"][i-1]),
                        ("dividend", data["dividends"][i-1])):
        source += "\n" + tensor_definitions(name, terms)
    return (source + "\n#time theorem tensorProductExact : "
            "tensorEq (tensorMul quotient divisor) dividend = true := by decide\n"
            "#print axioms tensorProductExact\n")


def run(data, i, output, lean, limit):
    source = output / f"Tensor{i}.lean"
    source.write_text(benchmark_source(data, i), encoding="utf8", newline="\n")
    log = source.with_suffix(".log")
    print(f"Running coordinate {i} ({source.stat().st_size:,} source bytes)", flush=True)
    start = time.monotonic()
    try:
        with log.open("w", encoding="utf8") as stream:
            proc = subprocess.run([lean, "-j", "1", "-o", f"Tensor{i}.olean", source.name],
                                  cwd=output, stdout=stream, stderr=subprocess.STDOUT,
                                  timeout=limit)
    except subprocess.TimeoutExpired as exc:
        raise SystemExit(f"Coordinate {i} exceeded {limit}s; compiler log at {log}") from exc
    elapsed = time.monotonic() - start
    report = log.read_text(encoding="utf8", errors="replace")
    if proc.returncode or "tensorProductExact" not in report or "sorryAx" in report:
        raise SystemExit(f"Coordinate {i} failed after {elapsed:.3f}s; compiler log at {log}")
    print(report.strip())
    print(f"Coordinate {i} whole process: {elapsed:.3f}s", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operands", type=Path)
    parser.add_argument("output", type=Path, help="directory for sources, oleans and compiler logs")
    parser.add_argument("--coordinate", type=int, choices=range(1, 5), action="append")
    parser.add_argument("--lean", type=Path, help="use this compiler instead of the repo's pinned one")
    parser.add_argument("--timeout", type=int, default=300, help="per-coordinate seconds")
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    if args.lean:
        lean = args.lean.resolve(strict=True)
    else:
        repo_lean = Path(__file__).resolve().parents[1] / "lean"
        result = subprocess.run(["elan", "which", "lean"], cwd=repo_lean, check=True,
                                text=True, capture_output=True)
        lean = Path(result.stdout.strip())
    args.output.mkdir(parents=True, exist_ok=True)
    data = json.loads(args.operands.read_bytes())
    for i in (args.coordinate or range(1, 5)):
        run(data, i, args.output, lean, args.timeout)


if __name__ == "__main__":
    main()
