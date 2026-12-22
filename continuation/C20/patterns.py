"""Small-prime checks for prescribed tame local patterns."""
from math import isqrt

def add(R,S,p):
    if R is None: return S
    if S is None: return R
    x,y=R
    u,v=S
    if u==x:
        if v!=y or y==0: return None
        k=3*x*x*pow(2*y,-1,p)%p
    else:
        k=(v-y)*pow(u-x,-1,p)%p
    t=(k*k-x-u)%p
    return t,(k*(x-t)-y)%p

def count(c,p):
    total=p+1
    for x in range(p):
        y2=(x**3+c)%p
        if y2: total+=1 if pow(y2,(p-1)//2,p)==1 else -1
    return total

def test(D,p):
    assert all(p%i for i in range(2,isqrt(p)+1))
    P=((16*D if D==229 else 8*D)%p,4*D**2%p)
    assert (P[0]**3-432*D**3-P[1]**2)%p==0
    R=P
    m=1
    while R is not None:
        R=add(R,P,p)
        m+=1
    M=count(-432*D**3,p)
    trace=p+1-count(pow(4,-1,p),p)
    assert M%m==0
    print(f'D={D} p={p} order={m} size={M} scalar_trace={trace}')
    return P,m,M,trace

for D,p,order in [(5,61,21),(229,43,6)]:
    assert test(D,p)[1]==order
for D,p,r,n,soluble in [(5,919,286,4,True),(5,19,9,1,False),
                        (229,61,31,7,True),(229,37,9,1,False)]:
    P,m,M,trace=test(D,p)
    assert (r*r-D)%p==0
    assert p%3==1 and m%3==0 and m%9!=0
    assert M%(7 if D==5 else 2)
    R=None
    for _ in range(n): R=add(R,P,p)
    assert n%3==1 and (3*n)%m==0 and R is not None
    assert R[0] and (r*R[1]-36*D**2)%p==0
    v=isqrt((4*p-trace**2)//3)
    assert 4*p-trace**2==3*v**2
    assert (v%9==0)==soluble
    print(f'    target n={n} nP={R} r={r} |(pi-pibar)/lambda|={v} soluble={soluble}')
