"""Observe the SymPy 1.14.0 Buchberger implementation inside a single solver process."""
import hashlib
import inspect
from contextlib import contextmanager
from time import perf_counter
from unittest.mock import patch

import sympy
from sympy.polys import groebnertools


SOURCE_SHA256 = "8425355f65d1d5c6175794074e80e12e41eb609eebc87d80ff651a9ab352a7a8"


def _size(poly):
    return {"terms": len(poly), "degree": max(map(sum, poly), default=None)}


@contextmanager
def observe_buchberger(emit):
    """Deliver events to emit(name, **fields) during calls with method='buchberger'.

    Pair, input and final reduction numbers start at one. Basis indices identify
    entries in SymPy's zero-based polynomial array. Degree is total degree, or
    None for zero. Pending excludes the pair currently being reduced.
    """
    source = inspect.getsource(groebnertools._buchberger)
    if sympy.__version__ != "1.14.0" or hashlib.sha256(source.encode()).hexdigest() != SOURCE_SHA256:
        raise RuntimeError("Buchberger telemetry requires the reviewed SymPy 1.14.0 source")

    # Insert statements at specific original lines. Reductions, pair selection,
    # set iteration, normalizations and return statements all run as shipped.
    before = {
        "    if not f:": [
            '    _emit("phase", phase="initial_reduction")',
            "    _pass_no = 0",
        ],
        "        return []": ['        _emit("finish", processed=0, zero_total=0, basis_size=0)'],
        "            r = p.rem(f[:i])": [
            '            _emit("initial_start", pass_no=_pass_no, index=i+1, inputs=len(f), **_size(p))',
            "            _start = _clock()",
        ],
        "    while F:": ['    _emit("phase", phase="queue_setup")'],
        "    while CP:": [
            "    _pair_no = 0",
            '    _emit("phase", phase="critical_pairs", processed=0, pending=len(CP), active=len(G))',
        ],
        "        ig1, ig2 = select(CP)": [
            "        _pair_no += 1",
            "        _pair_start = _clock()",
        ],
        "        ht = normal(h, G1)": [
            '        _emit("reduction_start", pair_no=_pair_no, pending=len(CP), active=len(G), **_size(h))',
            "        _start = _clock()",
        ],
        "    for ig in G:": [
            '    _emit("phase", phase="final_reduction", processed=_pair_no, active=len(G))',
            "    _final_no = 0",
        ],
        "        ht = normal(f[ig], G - {ig})": [
            "        _final_no += 1",
            '        _emit("final_start", index=_final_no, basis_index=ig, inputs=len(G), **_size(f[ig]))',
            "        _start = _clock()",
        ],
        "    return Gr": ['    _emit("finish", processed=_pair_no, zero_total=reductions_to_zero, basis_size=len(Gr))'],
    }
    after = {
        "        f1 = []": ["        _pass_no += 1"],
        "            r = p.rem(f[:i])": [
            '            _emit("initial_end", pass_no=_pass_no, index=i+1, inputs=len(f), seconds=_clock()-_start, **_size(r))',
        ],
        "        CP.remove((ig1, ig2))": [
            '        _emit("pair_start", pair_no=_pair_no, left=ig1, right=ig2, pending=len(CP), active=len(G),',
            '              lcm_degree=sum(monomial_lcm(f[ig1].LM, f[ig2].LM)))',
        ],
        "        ht = normal(h, G1)": [
            "        _reduction_seconds = _clock() - _start",
            "        _result_size = _size(f[ht[1]] if ht else ring.zero)",
            '        _emit("reduction_end", pair_no=_pair_no, seconds=_reduction_seconds, **_result_size)',
        ],
        "            reductions_to_zero += 1": [
            # Dedent out of the if/else so both outcomes report the updated queue.
            '        _emit("pair_done", pair_no=_pair_no, processed=_pair_no, pending=len(CP), active=len(G),',
            '              zero_total=reductions_to_zero, seconds=_clock()-_pair_start, **_result_size)',
        ],
        "        ht = normal(f[ig], G - {ig})": [
            '        _emit("final_end", index=_final_no, basis_index=ig, inputs=len(G), seconds=_clock()-_start,',
            '              **_size(f[ht[1]] if ht else ring.zero))',
        ],
    }
    lines = source.splitlines()
    for anchor in before.keys() | after.keys():
        if lines.count(anchor) != 1:
            raise RuntimeError(f"Expected one Buchberger source anchor: {anchor!r}")
    observed = []
    for line in lines:
        observed.extend(before.get(line, ()))
        observed.append(line)
        observed.extend(after.get(line, ()))
    namespace = dict(vars(groebnertools), _emit=emit, _size=_size, _clock=perf_counter)
    exec(compile("\n".join(observed), "<observed SymPy 1.14.0 Buchberger>", "exec"), namespace)
    with patch.object(groebnertools, "_buchberger", namespace["_buchberger"]):
        yield
