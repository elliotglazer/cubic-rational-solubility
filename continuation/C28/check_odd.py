"""Small independent tests of the modular and lattice primitives in height_odd.py."""
from collections import Counter
from math import gcd
import height_odd as o
counts=Counter()
for q in (2,3,5,7,11,13,17,19,37,73,109,127):
    for e in (1,2,3):
        n=q**e
        if n>3000:continue
        roots={i for i in range(n) if i**3%n==1}
        if q!=3:assert roots==set(o.roots3(q,e))
        squares={}
        for i in range(n):
            if i%q:squares.setdefault(i*i%n,set()).add(i)
        for j in range(n):
            assert set(o.square_roots(j,q,e))==squares.get(j,set())
            counts['square-roots']+=1
for m,n in [(3,2),(4,3),(5,1),(10,1),(-7,3),(-11,6),(8,7)]:
    if (m+n)%3==0:continue
    F=m**6-m**3*n**3+n**6
    for k in (1,19,73,109,199,99991):
        if k%18!=1:continue
        assert o.kernel(F*k**3)==o.kernel(F)
        counts['cube-removals']+=1
o.H=45
for L in range(5,155):
    for R in range(1,L):
        if gcd(R,L)>1:continue
        exact={(P,Q) for Q in range(1,o.H+1) for P in range(-o.H,o.H+1)
               if (P-R*Q)%L==0 and gcd(P,Q)==1}
        assert set(o.lattice(R,L))==exact
        counts['lattices']+=1
for L in (7,13,19,37):
    for out in ([(3,2)],[(3,1),(2,1)],[(3,1),(5,1)],[(3,2),(31,1)]):
        M=L
        for q,e in out:M*=q**e
        for F in (1,19,37,73,109,181,199,19*37):
            exact={(P,Q) for Q in range(1,o.H+1) for P in range(-o.H,o.H+1)
                   if P and (P+Q)%L==0 and gcd(P,Q)==1 and o.cube_test(F,P,Q)
                   and all((P-Q if q==3 else P**3-Q**3)%(q**e)==0 for q,e in out)}
            thin=set(o.thin(L,out,F,M,Counter()))
            thick={(P,Q) for P,Q in o.thick(L,out,F,M,[L],Counter()) if (P+Q)%L==0
                   and all((P-Q if q==3 else P**3-Q**3)%(q**e)==0 for q,e in out)}
            assert thin==thick==exact,(L,out,F,thin,thick,exact)
            counts['combined']+=1
print(counts)
