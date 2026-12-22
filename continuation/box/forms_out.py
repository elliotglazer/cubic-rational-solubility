"""Emit exact integral cubics or, with --maps, the changes of variables."""
from reduceforms import *
def det(A):
    return sum((-1)**sum(x>y for i,x in enumerate(t) for y in t[i+1:])*prod(row[j] for row,j in zip(A,t)) for t in itertools.permutations(range(4)))
for a,b in params:
    B,F=run(a,b,False)
    assert det(B) and tr(model(a,b),B)==F
    if '--maps' in sys.argv:
        print(a,b,det(B),B)
    else:
        print(a,b,*[F.get(k,0) for k in sorted(mons[3],reverse=True)])
