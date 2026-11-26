"""Run the compact Taylor system on Linux with resource limits and a durable event log."""
import argparse
import hashlib
import json
import multiprocessing
import os
from pathlib import Path
import platform
import resource
import time


def write_record(stream, **record):
    stream.write(json.dumps(record, separators=(",", ":")) + "\n")
    stream.flush()


def solve(run_dir, limit, start):
    resource.setrlimit(resource.RLIMIT_AS, (limit, limit))
    import sympy as S
    from buchberger_telemetry import observe_buchberger, SOURCE_SHA256
    from sparse_cube_compact import compact_system

    with (run_dir/"events.jsonl").open("x", encoding="utf-8") as stream:
        def emit(event, **fields):
            write_record(stream, t=round(time.monotonic()-start, 4),
                         cpu=round(time.process_time(), 4), event=event, **fields)

        emit("setup", python=platform.python_version(), sympy=S.__version__,
             source_sha256=SOURCE_SHA256, as_limit=resource.getrlimit(resource.RLIMIT_AS)[0])
        x, y = S.symbols("x y")
        options = dict(modulus=32003, order="grevlex", method="buchberger")
        for case in ([x**2, x-1], [x*y-1, x**2-y], [x*y, y**2], []):
            expected = S.groebner(case, x, y, **options)
            with observe_buchberger(lambda event, **fields: None):
                assert S.groebner(case, x, y, **options) == expected
        symbols, generators = compact_system()
        fingerprint = hashlib.sha256("\n".join(str(g.as_expr()) for g in generators).encode()).hexdigest()
        emit("input", terms=[len(g.terms()) for g in generators],
             degrees=[g.total_degree() for g in generators], variables=list(map(str, symbols)),
             prime=32003, order="grevlex", method="buchberger", input_sha256=fingerprint)
        with observe_buchberger(emit):
            basis = S.groebner(generators, *symbols, **options)
        # Persist the returned basis independently of the progress events.
        (run_dir/"basis.txt").write_text("\n".join(str(f.as_expr()) for f in basis.polys)+"\n",
                                       encoding="utf-8")
        emit("result", size=len(basis), unit=list(basis)==[1], zero_dimensional=basis.is_zero_dimensional)


def resources(pid):
    proc = Path("/proc")/str(pid)
    try:
        status = dict(line.split(":", 1) for line in (proc/"status").read_text().splitlines())
        stat = (proc/"stat").read_text().rsplit(")", 1)[1].split()
        return dict(rss_kib=int(status.get("VmRSS", "0 kB").split()[0]),
                    peak_kib=int(status.get("VmHWM", "0 kB").split()[0]),
                    cpu_s=(int(stat[11])+int(stat[12]))/os.sysconf("SC_CLK_TCK"))
    except (FileNotFoundError, ProcessLookupError):
        return {}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new run directory")
    parser.add_argument("--seconds", type=int, default=1800)
    parser.add_argument("--bytes", type=int, default=32_000_000_000)
    args = parser.parse_args()
    if args.seconds <= 0 or args.bytes <= 0:
        parser.error("limits must be positive")
    args.directory.mkdir(exist_ok=False)
    start, wall = time.monotonic(), time.time()
    worker = multiprocessing.get_context("fork").Process(target=solve, args=(args.directory, args.bytes, start))
    worker.start()
    expired = False
    try:
        with (args.directory/"resources.jsonl").open("x", encoding="utf-8") as stream:
            while worker.is_alive():
                elapsed = time.monotonic()-start
                wall_elapsed = time.time()-wall
                write_record(stream, t=round(elapsed, 4), wall_s=round(wall_elapsed, 4), **resources(worker.pid))
                remaining = args.seconds-max(elapsed, wall_elapsed)
                if remaining <= 0:
                    expired = True
                    break
                worker.join(min(10, remaining))
    finally:
        if worker.is_alive():
            worker.terminate()
            worker.join(0.5)
        if worker.is_alive():
            worker.kill()
        worker.join()
    usage = resource.getrusage(resource.RUSAGE_CHILDREN)
    result = dict(timeout=expired, exit_code=worker.exitcode, seconds_limit=args.seconds,
                  bytes_limit=args.bytes, wall_s=round(time.time()-wall, 3),
                  monotonic_s=round(time.monotonic()-start, 3), cpu_s=round(usage.ru_utime+usage.ru_stime, 3),
                  peak_rss_kib=usage.ru_maxrss)
    (args.directory/"summary.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result), flush=True)
    return 124 if expired else int(worker.exitcode != 0)


if __name__ == "__main__":
    raise SystemExit(main())
