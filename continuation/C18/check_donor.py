"""Check the analytic depth-7 and depth-9 formulas against C15's local points."""

from pathlib import Path
from runpy import run_path

script = Path(__file__).resolve().parents[1] / "C15/unit9.py"
ring = run_path(str(script))
rank = ring["rank"]
space = ring["space"]
lift = ring["lift"]
unit = ring["unit"]
mul = ring["mul"]
plus = ring["plus"]
power = ring["power"]
scale = ring["scale"]
inv = ring["inv"]
cl = ring["cl"]
pi = ring["pi"]
res = ring["res"]
pi7, pi9 = power(pi, 7), power(pi, 9)
C0 = ring["make_C"](4)
U = cl(plus(unit, mul(pi9, lift((0, 0, 1)))))
assert any(U)
predictions = {}
for epsilon in (-1, 1):
    C = C0 if epsilon == 1 else inv(C0)
    expected = [U]
    for residue in res:
        w = lift(residue)
        value = plus(w, scale(power(w, 3), -epsilon))
        expected.append(cl(plus(unit, mul(pi7, value))))
    expected = rank(expected)
    predictions[epsilon] = expected
    assert len(expected) == (3 if epsilon == 1 else 4)
    for seed in (1, 19, 83):
        anti, full = space(C, seed=seed)
        assert len(full) == 10
        assert len(rank(expected + anti)) == len(anti) == len(expected)
    print("epsilon", epsilon, "predicted and actual anti dimension", len(expected))
assert len(rank(predictions[1] + predictions[-1])) == 4
print("Nested, with h = 0, z = 1 and excess -1.")

# Exercise every nonzero depth-four coefficient and allow a further even digit.
residue = ring["residue"]
pi4, pi6 = power(pi, 4), power(pi, 6)
hyperplanes = set()
for index, a in enumerate(res[1:]):
    C = plus(unit, plus(mul(pi4, lift(a)), mul(pi6, lift(res[-index - 1]))))
    anti, full = space(C, seed=41 + index)
    assert len(full) == 10
    expected = [U]
    digits = set()
    for value in res:
        w = lift(value)
        image = plus(w, scale(mul(lift(a), power(w, 3)), -1))
        digits.add(residue(image))
        expected.append(cl(plus(unit, mul(pi7, image))))
    expected = rank(expected)
    assert len(rank(expected + anti)) == len(anti) == len(expected)
    assert len(digits) == 3 ** (len(expected) - 1)
    if len(digits) == 9:
        hyperplanes.add(frozenset(digits))
assert len(hyperplanes) == 13
print("All 26 leading coefficients and all 13 predicted hyperplanes verified.")
