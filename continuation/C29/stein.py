"""Finite wedge test for signed Kummer primitive formulas."""
from itertools import combinations
def e(x): return {x:1}
def add(*args):
    d={}
    for a in args:
        for k,v in a.items(): d[k]=(d.get(k,0)+v)%3
    return {k:v for k,v in d.items() if v}
def mul(c,v): return {x:y*c%3 for x,y in v.items() if c*y%3}
def sub(x,y): return add(x,mul(-1,y))
def wedge(x,y):
    terms=[{tuple(sorted((a,b))):r*s*(1 if a<b else -1)} for a,r in x.items() for b,s in y.items() if a!=b]
    return add(*terms)
a,p,q,l=map(e,'apql')
C,S,D,E=[[e(ch+str(i)) for i in range(3)] for ch in 'CSDE']
def mom(h,j):return add(*(mul(i**j,v) for i,v in enumerate(h)))
rho=sub(mom(S,0),mom(C,0))
alpha=sub(mom(D,0),mom(S,0))
beta=sub(sub(mom(D,1),mom(E,1)),mom(S,1))
b=add(mom(D,1),mom(E,1),mom(C,1))
psi=add(mom(D,2),mom(E,2),mom(C,2),mom(S,2))
rel=add(mom(D,0),mom(E,0),mom(S,0))
def wedgecheck():
    bd=add(beta,a)
    terms=[]
    for i in range(3):
        for H,u0 in [(D,p),(E,{})]:
            z=add(mul(i-1,a),l,u0)
            terms.append(wedge(sub(H[i],z),sub(H[(i+1)%3],z)))
        for j in range(3):
            k=(i-j)%3
            z=add(S[j],mul(k,a))
            terms.append(mul(i,wedge(sub(C[i],z),sub(D[k],z))))
            k=(i+j)%3
            z=add(S[j],mul(i,a))
            terms.append(mul(i,wedge(sub(add(C[i],p),z),sub(E[k],z))))
    delta=sub(add(*terms),wedge(alpha,bd))

    z=add(mom(C,1),mul(-1,mom(E,1)),mom(S,1),mul(-1,a))
    assert delta==wedge(z,rel)
    print("Formal exterior identity verified modulo one specified relation.")

def reductioncheck():
    for p0,ct in [(5,6),(7,12)]:
        assert 1+sum((y*y-x**3+27)%p0==0 for x in range(p0) for y in range(p0))==ct
    print("Exceptional denominator elliptic curve reductions verified.")

def cyclotomiccheck():
    # Check the identities for N +/- M at integers by enough evaluations
    # in Z[ζ] to determine the bivariate polynomials of bidegree (2,3).
    def plus(*args):return tuple(sum(v) for v in zip(*args))
    def times(*args):
        a,b=1,0
        for u,v in args:a,b=a*u-b*v,a*v+b*u-b*v
        return a,b
    def scale(t,v):return t*v[0],t*v[1]
    z=(0,1)
    w=(-1,-1)
    for u in range(-2,3):
        for s in range(-3,4):
            N=times(z,(u,-s),(u*s+1,1),(s-1,-1))
            M=times((u+s,s),(u*s,-1),(s,1))
            assert plus(N,scale(-1,M))==scale(s*(s-1)*(u*u-u+1),(-1,1))
            assert plus(N,M)==scale(-(s+1)*(s*(u*u-u+1)+2*u*(s*s-s+1)),w)
    print("Numerator identities verified by bivariate interpolation.")

if __name__=="__main__":
    wedgecheck()
    reductioncheck()
    cyclotomiccheck()
