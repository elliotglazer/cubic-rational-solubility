"""Finite algebra checks for C06 M, N and O. These cover only stated local examples."""
from itertools import product
from fractions import Fraction as Q
from local_scalar import Ring

def m_check():
    # Split D via sign plane (a,U) and ordinary dual coordinates.
    vs=list(product(range(3),repeat=2))
    w0sign={(2*i%3,i) for i in range(3)}  # U-a
    w0ord={(i,i) for i in range(3)}
    sset=set()
    oset=set()
    for y,t in product(vs,repeat=2):
        diff=tuple((x-z)%3 for x,z in zip(y,t))
        if t==(y[1],0) and diff in w0sign:
            sset.add(y)
        if not t[0] and (y[0]+t[1])%3==0 and diff in w0ord:
            oset.add(y)
    assert sset=={(0,i) for i in range(3)}
    assert oset=={(i,0) for i in range(3)}
    for g,h,r,u in product(range(3),repeat=4):
        M=g+h+r; T=M-u; c=h-r
        assert (T+c-u-(g-h+u))%3==0
        assert ((c-u)-u-(g-h)+T)%3==0
    print("M split diagonal and all 81 differential identities verified.")

def n_check():
    count=0
    for t in range(-31,32):
        if t%3==1:continue
        d=3*t-2
        A=-3*t;B=-(1-3*t+3*t*t)
        assert (d**3-1)%9==0 and (d**3-1)%27!=0
        assert A**3//27-B==(1-t)**3
        x0=3*(d+1);y0=-4
        for x,y in product(range(-3,4),repeat=2):
            X=x0+9*x;Y=y0+27*(y-x)
            assert Y**2-3*d*X*Y-Y-X**3+15*d*X+27*d**3+7==3**6*(y*y+A*x*y+B*y-x**3)
            xx=Q(-A*A,3)-3*x
            # Y/j = Y0/j + (A/2)*(-3X) - 3y
            yj=Q(-(A**3-27*B),18)-Q(3*A*x,2)-3*y
            original=-3*yj*yj-xx**3-Q(A*A,4)*xx*xx+Q(9*A*B,2)*xx+A**3*B+Q(27*B*B,4)
            assert original==-27*(y*y+A*x*y+(1-t)**3*y-x**3)
            count+=1
    print("N model changes and tangent equation verified on",count,"samples.")

def o_check():
    R=Ring(2); reps=R.classes()
    one=R.key(R.one);U=R.key(R.rep(9))
    L={one:set(reps)} # all t admitting the trivial class
    L.update({a:R.labels(t) for a,t in reps.items() if a!=one})
    assert all(sum(k in S for S in L.values())==9 for k in reps)
    plus=lambda x,y:R.key(R.mul(reps[x],reps[y]))
    minus=lambda x:plus(x,x)
    zeta=R.key((-5,5));beta=R.key((1,6))
    tests=0
    eligible=0
    survivors=0
    planes={t:{k for k,V in L.items() if t in V} for t in reps}
    shallow=set(reps)-{one,beta,minus(beta)}
    for w in [plus(z,b) for z in [zeta,minus(zeta)] for b in [one,beta,minus(beta)]]:
        for t in L[w]:
            assert t[0] in {0,1}
            if t[0]==0 and t!=one:
                assert t[1][1]%3 or t in {beta,minus(beta)}
        for u in [R.key(R.rep(9*i)) for i in (1,4,7)]:
            for c in shallow:
                for T in L[c]:
                    M=plus(T,u);M0=plus(M,U)
                    for g in planes[c]&planes[minus(c)]&planes[M0]:
                        eligible+=1
                        survivors+=int(plus(M,w) in L[plus(g,c)]
                            and plus(M,minus(w)) in L[plus(g,minus(c))])
            for c in reps:
                if c==one or c not in L[w] or minus(c) not in L[w]:continue
                for T in L[c]:
                    M=plus(T,u);M0=plus(M,U)
                    for g in (w,minus(w)):
                        tests+=1
                        assert not (M0 in L[w] and plus(M,w) in L[plus(g,c)]
                            and plus(M,minus(w)) in L[plus(g,minus(c))])
    print("O scalar exclusion at Q3(zeta) verified on",tests,"eligible tuples.")
    print("O general scalar exclusion at Q3(zeta) verified on",eligible,"eligible tuples,",survivors,"survivors.")
    assert survivors==0
if __name__=="__main__":
    m_check()
    n_check()
    o_check()
