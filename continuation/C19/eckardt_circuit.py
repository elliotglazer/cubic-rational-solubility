"""Check the common seven-label circuit on orbit representatives of all closed configurations."""
from eckardt_sets import I,actions,enumerate_sets,missing,label,rref,defect

CIRCUIT = (4,14,16,19,22,23,26)


def orbit_classes(sets):
    sets = set(sets)
    while sets:
        s = min(sets,key=lambda u:(len(u),tuple(sorted(u))))
        orbit, todo = {s}, [s]
        while todo:
            u = todo.pop()
            for a in actions:
                v = frozenset(a[i] for i in u)
                if v not in orbit:
                    orbit.add(v)
                    todo.append(v)
        assert orbit <= sets
        sets -= orbit
        yield s,orbit


def main():
    sets,_ = enumerate_sets()
    assert len(sets) == 2232
    assert all(len(rref([label[j] for j in CIRCUIT if j != i])) == 6 for i in CIRCUIT)
    for s,orb in orbit_classes(sets):
        e = missing(s)
        d = defect(e,I)
        assert d == defect(e,CIRCUIT)
        print(len(s),len(orb),d)
        assert d == {9:1,18:3}.get(len(s),0)


if __name__ == "__main__":
    main()
