"""Local six-label checks, including the auxiliary pure elliptic axes."""
from functools import lru_cache
from pathlib import Path
src=(Path(__file__).resolve().parents[2]/"checks/scalar-plane.py").read_text()
exec(src.split("def makeP(")[0])
ka=lru_cache(None)(ka)
D={c:span(b) for c,b in make(2).items()}
I=(0,0,1,0)
neg1=kn(Q,-1)
z0=(0,0,0,0)
def test_axes(t,jmax=3):
    # t=[a,c,1,d]. Pair G=(0,infty), G'=(1,d).
    # Normalize all readings against infinity. The final scalar
    # class C is [T] of the near-infinity reference.
    axes = {-1:None, 0:None, 1:None, 2:None}
    def samples():
        for z in cl:
            if all(unit(km(z,tj)) for tj in t):
                yield z
            x=z
            for k in range(jmax):
                x=by(x)
                yield x
                for tj in t:
                    yield kp(tj,x)
    for T in samples():
        rows=[ka(km(T,y)) for y in t]+[ka(T)]
        if None in rows:continue
        c=neg(add(S4(*rows[:4]),rows[4]))
        G=add(rows[4],c,-1)
        H=add(rows[2],rows[3],-1)
        for l,a in list(axes.items()):
            r=add(G,H,l) if l!=2 else H
            if a is None and r not in D[c]:
                axes[l]=(T,c,r)
        if all(axes.values()):break
    return axes
def square():
    print(test_axes([I,kn(I,-1),Q,neg1]))
if __name__=='__main__':square()
