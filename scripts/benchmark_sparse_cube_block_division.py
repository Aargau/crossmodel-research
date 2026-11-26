"""Generate and time full three-variable Cramer divisions in the pinned Lean kernel."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import time

import psutil


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "adjudications/rational-certificate/packing/CramerBlockDivision.lean"


def lean_polynomial(terms):
    """Only positional encoding happens here. All coefficient arithmetic is in Lean."""
    table = {}
    for b, e, j, coefficient in terms:
        if min(b, e, j) < 0 or (b, e, j) in table:
            raise ValueError("Invalid or duplicate exponent")
        table[b, e, j] = int(coefficient)
    layers = []
    for b in reversed(range(1 + max(k[0] for k in table))):
        rows = []
        layer = {(i, j): c for (k, i, j), c in table.items() if k == b}
        for e in range(1 + max((k[0] for k in layer), default=-1)):
            row = [hex(layer.get((e, j), 0))
                   for j in range(1 + max((k[1] for k in layer if k[0] == e), default=-1))]
            rows.append("[" + ",".join(row) + "]")
        layers.append("[\n" + ",\n".join(rows) + "]")
    return "[\n" + ",\n".join(layers) + "]"


def source(operands, coordinates, perturb):
    parts = [TEMPLATE.read_text("utf8"), "open CramerBlockDivision",
             "set_option Elab.async false", "set_option maxRecDepth 100000",
             "set_option maxHeartbeats 0", "noncomputable section"]
    parts.append("def divisor : Polynomial := " + lean_polynomial(operands["divisor"]))
    for i in coordinates:
        n = list(operands["dividends"][i-1])
        if perturb:
            terms = {(b, e, j): int(c) for b, e, j, c in n}
            terms[0, 0, 0] = terms.get((0, 0, 0), 0) + 1
            n = [(*key, value) for key, value in terms.items()]
        parts.append(f"def n{i} : Polynomial := " + lean_polynomial(n))
        if perturb:
            parts.append(f"#time theorem rejects{i} : recover divisor n{i} = none := by decide")
            parts.append(f"#print axioms rejects{i}")
        else:
            # The oracle is on the RHS of the comparison and cannot guide the division.
            parts.append(f"def q{i} : Polynomial := " + lean_polynomial(operands["quotients"][i-1]))
            parts.append(f"#time theorem division{i} : recover divisor n{i} = some q{i} := by decide")
            parts.append(f"#print axioms division{i}")
            parts.append(f"#time theorem bounds{i} : faithful divisor n{i} q{i} = true := by decide")
            parts.append(f"#print axioms bounds{i}")
    return "\n\n".join(parts) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operands", type=Path)
    parser.add_argument("output", type=Path, help="directory for source, timing log and telemetry")
    parser.add_argument("--coordinates", nargs="+", type=int, choices=range(1, 5), default=[1, 2, 3, 4])
    parser.add_argument("--cpus", nargs=2, type=int, required=True)
    parser.add_argument("--lean", type=Path, help="use a pinned Lean executable directly")
    parser.add_argument("--perturb", action="store_true", help="require rejection of a unit residual in each numerator")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    data = args.operands.read_bytes()
    generated = args.output.resolve() / "FullDivision.lean"
    generated.write_text(source(json.loads(data), args.coordinates, args.perturb), encoding="utf8", newline="\n")
    lean_dir = ROOT / "lean"
    lean = str(args.lean.resolve()) if args.lean else subprocess.check_output(
        ["elan", "which", "lean"], cwd=lean_dir, text=True).strip()
    version = subprocess.check_output([lean, "--version"], text=True).strip()
    if len(set(args.cpus)) != 2:
        parser.error("two distinct logical CPUs are required")
    # Direct children inherit the process affinity on Windows and Linux.
    psutil.Process().cpu_affinity(args.cpus)
    command = [lean, "-j3", "-o", str(generated.with_suffix(".olean")), generated.name]
    started = time.monotonic()
    peak = 0
    timed_out = False
    log = args.output / "lean.log"
    with log.open("wb") as stream:
        proc = subprocess.Popen(command, cwd=generated.parent, stdout=stream, stderr=subprocess.STDOUT)
        measured = psutil.Process(proc.pid)
        affinity = measured.cpu_affinity()
        while proc.poll() is None:
            try:
                mem = measured.memory_info()
                peak = max(peak, mem.rss, getattr(mem, "peak_wset", 0))
            except psutil.NoSuchProcess:
                break
            if time.monotonic() - started >= 1200:
                timed_out = True
                proc.kill()
                break
            time.sleep(0.1)
        code = proc.wait()
    elapsed = time.monotonic() - started
    output = log.read_text("utf8", errors="replace")
    expected = ([f"rejects{i}" for i in args.coordinates] if args.perturb else
                [f"{name}{i}" for i in args.coordinates for name in ("division", "bounds")])
    proofs = re.findall(r"^time: (\d+)ms\n'(\w+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])$",
                        output, re.MULTILINE)
    standard_axioms = {"propext", "Classical.choice", "Quot.sound"}
    proofs_ok = ([name for _, name, _ in proofs] == expected and
                 all(set(filter(None, axioms.split(", "))) <= standard_axioms for _, _, axioms in proofs))
    record = {"lean": version, "platform": os.name, "affinity": affinity, "lean_threads": 3,
              "coordinates": args.coordinates, "perturbed": args.perturb,
              "operands_sha256": hashlib.sha256(data).hexdigest(),
              "source_bytes": generated.stat().st_size, "source_sha256": hashlib.sha256(generated.read_bytes()).hexdigest(),
              "wall_seconds": round(elapsed, 3), "peak_working_set_bytes": peak,
              "theorem_ms": {name: int(ms) for ms, name, _ in proofs}, "proofs_ok": proofs_ok,
              "exit_code": code, "timed_out": timed_out}
    (args.output / "timing.json").write_text(json.dumps(record, indent=2) + "\n", "utf8")
    print(output, end="")
    print(json.dumps(record))
    if code or timed_out or not proofs_ok or sorted(affinity) != sorted(args.cpus):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
