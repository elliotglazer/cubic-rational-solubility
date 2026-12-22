"""Local probability and finite Fourier checks for fulllevel.md §§2–3."""
import cmath
from itertools import product

def cross(b,c,p):
    return ((b[1]*c[2]-b[2]*c[1])%p,
            (b[2]*c[0]-b[0]*c[2])%p,
            (b[0]*c[1]-b[1]*c[0])%p)

for p in (3,5,7):
    allv=list(product(range(p),repeat=3))
    good=allv[1:]
    for i in (0,1):
        # i=1 means b'=u b + p t, u a unit, t varying freely.
        # Count with t in place of b' and normalize over primitive lifts.
        n=m=bad=0
        for b in good:
            for c in (good if i==0 else allv):
                n+=1
                x=cross(b,c,p)
                w=tuple(t*r%p for t,r in zip(b,x))
                assert sum(w)%p==0
                if w[0]==w[1]:   # line (1,1,-2)
                    m+=1
                    if 0 in b or (i==0 and 0 in c):
                        bad+=1
        assert m*p<=3*n
        assert bad*p*p<=12*n
        print('split',p,'content',i,'Q*prob',round(m*p/n,4),
              'Q^2*prob_bad',round(bad*p*p/n,4))

for p in (3,5,7):
    vectors=list(product(range(p),repeat=3))
    def weight(b,i):
        if b==(0,0,0):
            return 0
        return complex((b[0]*3+b[2]+i)%p-1, (b[1]+3*i)%p-2)
    roots=[cmath.exp(2j*cmath.pi*j/p) for j in range(p)]
    def freq(g,z):
        return sum(w*roots[sum(a*t for a,t in zip(z,b))%p]
                   for b,w in g.items())
    g=[{b:weight(b,i) for b in vectors} for i in (0,1)]
    hat=[{z:freq(h,z) for z in vectors} for h in g]
    for h,hh in zip(g,hat):
        assert abs(sum(abs(v)**2 for v in hh.values())-
                   p**3*sum(abs(v)**2 for v in h.values()))<1e-6
    physical=sum(g[0][b]*g[1][c].conjugate()
                 for b in vectors for c in vectors if cross(b,c,p)==(0,0,0))
    frequency=sum(hat[0][tuple(t*r%p for t in z)]*hat[1][z].conjugate()
                  for r in range(1,p) for z in vectors)/p**3
    assert abs(physical-frequency)<1e-7
    bound=sum(abs(v)**2 for h in hat for v in h.values())/p**2
    assert abs(physical)<=bound
    print('Fourier',p,'absolute',round(abs(physical),3),'upper',round(bound,3))
