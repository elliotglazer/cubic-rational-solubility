"""Exact identities and local tests for d15contact.md and d15wild.md."""
from d15poly import t,H,R,Q,w,L as Lambda,C,V as L,D
from fractions import Fraction as F
from collections import Counter
import d15asym as wild
b0=(t-1)*(t+2)*(w+1)**2*(2*w+1)
Z=H*Q-2*H+1;Delta=C*C-4*R
assert not (Z-(H-1)**2-H*(3*w+1)).n
assert not (Delta+b0**2*(w-1)*(3*w+1)/Q**2/Z**2).n
assert not (L+b0**2*(w-1)/H**2/Q/D/Z).n
assert not (R*L-Delta+b0**2*(w-1)*(H-1)**2/H/Q**2/Z**2).n
print('Contact coefficients and Hesse discriminants exact over Q(t).')
def red(x,p):
    x=F(x);return x.numerator*pow(x.denominator,-1,p)%p
def val(x,p):
    if not x:return 1000
    def vp(n):
        v=0
        while n%p==0:v+=1;n//=p
        return v
    return vp(x.numerator)-vp(x.denominator)
def simple(f,p):
    a,b,c,d=(F(f(F(i))) for i in range(4))
    d=(d-3*c+3*b-a)/6;c=(c-2*b+a)/2-3*d;b=b-a-c-d
    a,b,c,d=[red(x,p) for x in (a,b,c,d)]
    return any((a+i*(b+i*(c+i*d)))%p==0 and (b+i*(2*c+i*3*d))%p for i in range(p))
def test(t,p):
    if t in (0,-1,1,-2):return
    t=F(t)
    w=t*(t+1);H=t**3;Q=(t+1)**3;D=3*w+2;J=D/Q;R=H*J;A=J+2-1/H;B=J+H
    L0=(w-1)*(2*w+1)**2/(H*(Q+1)**2)
    W=(A*A-4*R-L0*(B*B-4*R))/R
    C=(A-L0*B)/(1-L0);L=W/(1-L0)
    delta=C*C-4*R;Z=H*Q-2*H+1
    def e(x):return val(x,p)
    def g(y,x,q):return y**3-3*R*x*x*y+R*C*x**3+3*q*(y*y-C*x*y+R*x*x)+L*q**3
    def mixed(x=F(1),q=F(1)):
        u,v,y=0,e(R*C*x**3),e(L*q**3)
        assert len({u%3,v%3,y%3})==3,(u,v,y)
        assert 3*e(3*R*x*x)>=2*v
        assert 3*e(3*q)>=y
        assert 3*e(3*q*C*x)>=y+v
        assert 3*e(3*q*R*x*x)>=y+2*v
    d=e(D)
    if p==2:
        if e(t)<0:
            assert simple(lambda u:g(u,1/t,0),2)
            return '2-pole'
        if e(t)>0:
            k=e(t+2)
            if k<=2:
                assert d==k and e(C)==k
                mixed(1/t,t*t)
            elif k==3:
                assert d>=4 and e(C)==3
                if d%3:mixed()
                else:assert simple(lambda u:g(u,0,2**(d//3)),2)
            else:
                assert d==3 and e(C)>=4
                assert simple(lambda u:g(8*u,1,0)/512,2)
            return '2-even-'+str(min(k,4))+'-'+str(d%3)
        n=e(t-1)
        if n<=2:
            assert d==n
            mixed((t+1)**2,t+1)
        elif n==3:
            assert d>=4 and e(C)==0
            if d%3:mixed()
            else:assert simple(lambda u:g(u,0,2**(d//3-1)),2)
        else:
            assert d==3
            assert simple(lambda u:g(u,0,1),2)
        return '2-odd-'+str(min(n,4))+'-'+str(d%3)
    if p==3:
        if e(t)>0:
            assert red(R/t**3,9)==2 and red(C,9)==7 and red(t**6*L,9)==2
            return '3-zero'
        if e(t+1)>0:
            a=t+1
            assert red(a**3*R,9)==7
            assert red(3*a**3*C,9)==red(3*a**3*L,9)==red(2+a,9)
            return '3-minus'
        if e(t)==0:
            assert e(C-B)>=2*e(t+2)+6
            r=1
            for j in range(1,6):
                r=next(i for i in range(r,3**(j+1),3**j) if not red(i*i-R,3**(j+1)))
            assert simple(lambda u:g(-2*r+9*u,1,0)/81,3)
            return '3-plus'
        if e(t)==-1:
            mixed(1/t)
            s=1/(3*t)
            assert red(3*R,3)==1 and red(A,3)==2 and red(L0*B,3)==1
            assert red(9*W+s,3)==0 and red(L0*t**3,9)==4
            for i in range(3):
                assert wild.test(s,i)==(0,2)
            return '3-simple pole'
        assert any(simple(lambda u:g(3*u,1/t,9*a)/27,3) for a in (range(3) if e(t)==-2 else [0]))
        return '3-deep pole'
    if min(e(t),e(t+1))!=0 or max(e(t),e(t+1))!=0:return
    if d>0:
        if p==5:
            assert simple(lambda u:g(5*u,1,0)/25,5)
            return '5-double'
        s=e(Z)
        assert e(C)==-s and e(L)==-s-d
        if s:
            assert p==199
            return '199-double'
        if d%3:
            mixed()
            return 'D-fail'
        assert e(C*C-R*L)==0
        return 'D-scaled'
    if e(C)<0:
        assert e(L)>=e(C)
        assert simple(lambda u:g(u,1,1)/C,p)
        return 'C-pole'
    assert e(L)>=0
    if e(delta)>0:
        assert simple(lambda u:g(u,1,0),p)
        return 'double'
    if e(L)>0:
        assert simple(lambda u:g(u,0,1),p)
        return "L-zero"
    assert e(L)==e(R*L-delta)==0
    return 'smooth'
for u in (0,1,2):
  for x in (0,1,2):
    for y in (0,1,2):
        if not (u or x or y):continue
        assert (u**3-4*x**3+2*y**3)%9
        assert all((3*u**3+(2+a)*(-2*x**3+y**3)-6*u*x*y)%9 for a in (0,3,6))
for n in range(1,30):
    for s in range(1,30):
        x,q=(n-s)%3,(-n-s)%3
        if x+q>s:x=q=-1
        else:x+=s-x-q
        assert (x-n+s)%3==(q+n+s)%3==0 and x+q-s==3*min(0,x,q) and min(x,q,0)<max(x,q,0)
counts=Counter()
def run(t,p):
    try:k=test(t,p)
    except Exception:
        print(t,p);raise
    if k:counts[k]+=1
for p in (2,3,5):
    for j in range(1,8):
        for i in range(1,48):
            if i%p==0:continue
            for t in (F(i,p**j),F(i*p**j),F(i*p**j+1),F(i*p**j-1),F(i*p**j-2),F(i*p**j+2)):
                run(t,p)
for p in range(5,201):
    if any(p%i==0 for i in range(2,p)):continue
    for i in range(p):
        run(F(i+p),p)
        if p>5 and (3*i*i+3*i+2)%p==0:
            r=i
            for j in range(1,7):
                r=next(b for b in range(r,p**(j+1),p**j) if (3*b*b+3*b+2)%p**(j+1)==0)
                run(F(r+p**j),p)
for j in range(1,6):
    r=1 if j==1 else r
    r=next(b for b in range(r,7**(j+1),7**j) if (b**3*(b+1)**3-2*b**3+1)%7**(j+1)==0)
    run(F(r+7**j),7)
for k in sorted(counts):print(k,counts[k])
print("Total",sum(counts.values()))
