"""Exact checks of the component triples, tangent sections and six lines in plane.md and late.md."""
from itertools import permutations, product
from math import isqrt

def triple(i,l):
    return {(0,l%3),(1,(l-i)%3),(2,(l+i)%3)}

def affine(j,extra,A):
    row,n=A
    return (row+1)%3, (n+j+[0,-1,1][row]+extra)%3

def reflected(A):
    row,n=A
    return [1,0,2][row],n

component_count=0
for j,e,i,l in product(range(3), repeat=4):
    assert {affine(j,e,a) for a in triple(i,l)}==triple(i+1,l+i+1+j+e)
    assert {reflected(a) for a in triple(i,l)}==triple(-i,l-i)
    component_count+=1
print(component_count,"rotation, reflection and translation tests")

def prime(q):
    return q>=2 and all(q%d for d in range(2,isqrt(q)+1))

def test(q,t,r,s,p):
    B=t[0]*t[1]*t[2]%q
    H=lambda x:(p*(x**3-B)+x)%q
    dh=lambda x:(3*p*x*x+1)%q
    a=H(s)
    assert a not in (0,1)
    b=(3*a+dh(s)*(r-s))%q
    if (b**3-27*a*a)%q==0:
        return None
    L=b*pow(a,-1,q)%q
    y=(1,1,a)
    d=(3+dh(r)*(s-r))%q
    def quad(Y,T):
        return (sum(y[i]*Y[(i+1)%3]*Y[(i+2)%3] for i in range(3))-d*T*T)%q
    for i in range(3):
        Y=[0]*3
        Y[(i+1)%3]=y[(i+1)%3]
        Y[(i+2)%3]=-y[(i+2)%3]
        assert quad(Y,0)
    lines=set()
    for pi in permutations(t):
        Y=tuple(y[i]*(r-pi[i])*pow(s-pi[i],-1,q)%q for i in range(3))
        assert sum(Y[i]*pow(y[i],-1,q) for i in range(3))%q==L
        assert Y[0]*Y[1]*Y[2]%q==1 and quad(Y,1)==0
        lines.add(Y)
    assert len(lines)==6
    actual=set()
    classes=set()
    cubes={pow(x,3,q) for x in range(1,q)}
    for u,v in product(range(1,q), repeat=2):
        w=(L-u-v)*a%q
        if u*v*w%q!=1:
            continue
        Y=(u,v,w)
        scale=-quad(Y,1)%q
        if not scale:
            actual.add(Y)
        elif u in cubes and v in cubes:
            classes.add(pow(scale,(q-1)//3,q))
    assert actual==lines
    return len(classes)

total=0
for q in [q for q in range(19,360,3) if prime(q)]:
    count=0
    for t0,t1 in product(range(4),range(q)):
        t=t0,t1,(-t0-t1)%q
        if t[0]!=count or len(set(t))!=3: continue
        e2=(t[0]*t[1]+t[0]*t[2]+t[1]*t[2])%q
        if not e2:continue
        p=pow(e2,-1,q)
        H=lambda x:(p*(x**3-t[0]*t[1]*t[2])+x)%q
        roots=[x for x in range(q) if H(x)==1]
        if len(roots)!=3:continue
        r=roots[0]
        for s in range(q):
            if H(s) in (0,1):continue
            n=test(q,t,r,s,p)
            if n is None: continue
            if q>=211: print(q,t,r,s,"unit scale classes",n)
            count+=1
            total+=1
            break
        if count==3:break
print(total,"smooth G-sections checked including all rational six-point intersections")
