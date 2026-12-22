"""Tests for d15local.md, using exact fractions before reduction."""
from fractions import Fraction as F
from collections import Counter
from d15poly import t,w,H,Q,D,J,R,A,B,L,C,V,quo
assert not (A-B+(H-1)**2/H).n
assert not (A*A-4*R-(H-1)**2*(3*w+1)*(1-w)*(2*w+1)**2/H**2/Q**2).n
assert not (B*B-4*R-(t-1)**2*(t+2)**2*(w+1)**4/Q**2).n
assert not (1-L-Q*(H*Q-2*H+1)/H/(Q+1)**2).n
assert not (Q+1-(t+2)*(w+1)).n
for a in (3*H-t-2,H**2-H+F(8,27),Q-H+1,A-2+1/H,B-H,L+5/(27*H**3),
          H**2*(A-L*B)-H+F(11,27),H**2*(A*A-L*B*B)-5*(H-1)/27):
    assert not quo(a.n,D.n)[1] and quo(a.d,D.n)[1]
for x in (t**(-3)*R-2,C+2,t**6*V-2):
    assert x.d[0] and not x.n[0]
for x in ((t+1)**3*R+2,(t+1)**3*C-F(2,3),(t+1)**3*V-F(2,3)):
    assert sum(x.d[::2])!=sum(x.d[1::2])
    assert sum(x.n[::2])==sum(x.n[1::2])
assert len((R/t**2-3).d)>len((R/t**2-3).n)
assert len((C+2).d)>len((C+2).n)
print("Discriminants and divisor, zero, minus-one and infinity expansions verified over Q(t).")

def red(x,p):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,p)%p
def val(x,p):
    if not x:return 1000
    def vp(n):
        a=0
        while n%p==0:n//=p;a+=1
        return a
    return vp(x.numerator)-vp(x.denominator)
def univ(f,p):
    a,b,c,d=(F(f(F(i))) for i in range(4))
    d=(d-3*c+3*b-a)/6
    c=(c-2*b+a)/2-3*d
    b=b-a-c-d
    a,b,c,d=[red(z,p) for z in (a,b,c,d)]
    return any((a+i*(b+i*(c+i*d)))%p==0 and (b+i*(2*c+i*3*d))%p for i in range(p))
def ternary(p,parts):
    # coefficient times U^i V^j X^k
    data=[(red(c,p),i,j,k) for c,i,j,k in parts]
    for x in [1,0]:
        for u in range(p):
            for v in range(p):
                if not (x or u or v):continue
                values=[c*u**i*v**j*x**k for c,i,j,k in data]
                if sum(values)%p:continue
                if any(sum(c*(u**(i-(r==0)))*(v**(j-(r==1)))*(x**(k-(r==2)))*(i,j,k)[r]
                           for c,i,j,k in data if (i,j,k)[r])%p for r in range(3)):
                    return True
    return False
def test(t,p):
    t=F(t)
    if t in [-2,-1,0,1]:return
    w=t*(t+1);H=t**3;Q=(t+1)**3;D=3*w+2;J=D/Q;R=H*J;A=J+2-1/H;B=J+H
    L=(w-1)*(2*w+1)**2/(H*(Q+1)**2)
    W=(A*A-4*R-L*(B*B-4*R))/R
    def eq(u,v,x,q=0):
        def g(c,y):return y**3-3*R*x*x*y+R*c*x**3+3*q*(y*y-c*x*y+R*x*x)
        return g(A,u)-L*g(B,v)+W*q**3
    def e(x):return val(x,p)
    def cube(x):
        if e(x)%3:return False
        z=x/F(p)**e(x)
        if p==3:return red(z,9) in (1,8)
        return p%3==2 or pow(red(z,p),(p-1)//3,p)==1
    n=e(t);m=e(t+1);k=e(t+2);d=e(D)
    assert not (p>3 and e(3*t.numerator**2+3*t.numerator*t.denominator+2*t.denominator**2)!=max(0,d))
    if p==2:
        if n==0:
            assert cube(L)
            return "2-unit"
        if n<0:
            assert univ(lambda u:eq(u,0,1/t),2)
            return "2-pole"
        if k<=2:
            assert (d,e(B),e(A),e(L))==(k,k,-3*n,-3*n-2*k)
            assert univ(lambda u:eq(u,0,1),2)
            return "2-k="+str(k)
        if k==3:
            assert cube(L)
            return "2-k=3"
        assert d==3 and e(B)>=4 and e(R)==6
        assert univ(lambda v:eq(0,8*v,1)/(-512*L),2)
        return "2-k>=4"
    if p==3:
        if n>0:
            assert univ(lambda u:eq(1+3*u,0,1)/9,3)
            return "3-zero"
        if m>0:
            assert cube(L)
            return "3-minus"
        if n==0:
            assert k>=1 and e(w+1)==1 and e(L)==-2*k-2
            r=1
            for j in range(1,2*k+8):
                r=next(h for h in range(r,3**(j+1),3**j) if red(h*h-R,3**(j+1))==0)
            assert e(B-2*r)>=2*k+6
            assert univ(lambda v:eq(0,-2*r+9*v,1)/(-81*L),3)
            return "3-plus"
        assert red(L*t**3,9)==4 and e(A-L*B)==0
        if n==-1:
            assert e(W)==-2 and any(univ(lambda u:eq(1+3*u,t,0,3*a)/9,3)
                 for a in range(3) if red(1-L*t**3+27*W*a**3,9)==0)
            return "3-simple pole"
        assert any(univ(lambda u:eq(3*u,3*t*v,1/t)/27,3) for v in range(3))
        return "3-deep pole"
    if d>0:
        if p==5:
            assert d==e(R)==e(L)==1 and e(A)>0
            assert univ(lambda u:eq(5*u,0,1)/25,5)
            return "5-double"
        assert e(R)==d and e(A-L*B)==0 and e(W)==-d and e(L)==0
        assert cube(L)==cube(F(5)) and min(e(A),e(B))>=0
        if cube(L):return "D-cube"
        if d%3:return "D-obstructed"
        x=F(p)**(-d//3)
        assert ternary(p,[(1,3,0,0),(-L,0,3,0),(R*(A-L*B)*x**3,0,0,3),(-3*R*x*x,1,0,2),(3*L*R*x*x,0,1,2)])
        return "D-scaled"
    if n>0 or m>0:
        x,y=(1/t,t**2) if n>0 else ((t+1)**2,t+1)
        c=(A-L*B)/(1-L)
        assert ternary(p,[(1,3,0,0),(-3*R*x*x,1,0,2),(R*c*x**3,0,0,3),
             (3*y,2,1,0),(-3*c*x*y,1,1,1),(3*R*x*x*y,0,1,2),(W*y**3/(1-L),0,3,0)])
        return "p-zero" if n>0 else "p-minus"
    if n<0:
        assert univ(lambda u:eq(u,u,1/t)/(1-L),p)
        return "p-pole"
    if e(L):
        assert univ(lambda u:eq(u,u,1)/(L if e(L)<0 else 1),p)
        return "p-L-zero" if e(L)>0 else "p-L-pole"
    if cube(L):return "p-L-cube"
    assert ternary(p,[(1,3,0,0),(-L,0,3,0),(R*(A-L*B),0,0,3),(-3*R,1,0,2),(3*L*R,0,1,2)])
    return "p-L-noncube"

counts=Counter()
def check(t,p):
    try:key=test(t,p)
    except Exception:
        print("Failed",t,p)
        raise
    if key:counts[key]+=1
for p in (2,3,5):
    for k in range(1,9):
        for i in range(1,48):
            if i%p==0:continue
            for t in [F(i,p**k),F(i*p**k),F(i*p**k-1),F(i*p**k-2),F(i*p**k+1),F(i*p**k+2)]:
                check(t,p)
for p in range(5,150):
    if any(p%i==0 for i in range(2,p)):continue
    for i in range(p):
        check(F(i+p),p)
        if p>5 and (3*i*i+3*i+2)%p==0:
            root=i
            for k in range(1,7):
                root=next(j for j in range(root,p**(k+1),p**k) if (3*j*j+3*j+2)%p**(k+1)==0)
                check(F(root+p**k),p)
    check(F(1,p),p);check(F(p*p-1),p)
for k in sorted(counts):print(k,counts[k])
print("Total",sum(counts.values()))
