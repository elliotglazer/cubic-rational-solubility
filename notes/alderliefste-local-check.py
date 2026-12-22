"""Check the 18 nonparallel cases of alderliefste-ordered-a.md, section 6.

Uses the finite cube-coordinate and Kummer routines in the saved snapshot.
No imports outside the Python standard library. Run with assertions enabled.
"""
from hashlib import sha256
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

source = Path(__file__).resolve().parents[1] / "checks" / "scalar-plane.py"
data = source.read_bytes().replace(b"\r\n", b"\n")
if sha256(data).hexdigest() != "090f4197b02ba36d1318a9c5f657fddb2a70c27fca80d71e687065db8334bb4f":
    raise ValueError("Expected the scalar-plane.py routines from the 22 December snapshot")
# Use just the routine definitions, without the unrelated slow check_edge sweeps.
defs, sep, _ = data.partition(b"\nmake_K_zero=make(1)[Z]")
assert sep
env = {}
exec(compile(defs, str(source), "exec"), env)
make, span, add, neg, act, zero = (env[k] for k in ("make", "span", "add", "neg", "act", "Z"))
unram = span([(0, 0, 0, 0, 0, 1)])
assert len(unram) == 3


def test(degree):
    spaces = {key: span(v) for key, v in make(degree).items()}
    units = {u for u in spaces if u[0] == 0}
    total = 0
    for j in range(3):
        h = (0, 1, 0, 1, 0, j)
        admissible = {c for c in spaces if h in spaces[c] and h in spaces[neg(c)]
                      and (degree == 1 or any(act(c, t) == c for t in (1,-1)))}
        representatives = ([(0, 1, 0, 1, 0, a) for a in range(3)]
                           if degree == 1 else [(0, 0, 1, 2, 0, 0)])
        assert admissible == {zero, *representatives, *map(neg, representatives)}
        for c in admissible:
            assert spaces[c] == spaces[neg(c)]
            if c in span([h]):
                continue
            plus, minus = spaces[add(c, h)], spaces[add(c, h, -1)]
            assert len(plus) == len(minus) == 3**(degree+1)
            assert plus & minus == unram
            assert {add(x, y) for x in plus for y in minus} == units
            if degree == 2:
                assert spaces[c] == span([h, c, (0, 0, 0, 0, 0, 1)])
            total += 1
    assert total == (12 if degree == 1 else 6)
    print("residue degree", degree, "nonparallel cases verified =", total)


if __name__ == "__main__":
    test(1)
    test(2)
