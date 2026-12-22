"""Exact residue and specialization checks for actual-mark.md."""
from fractions import Fraction as F
import math

a=F(9,10)
H=a*a+27
D=2*a*H
p=(a*a-9)**3/D**2
coef=[F(1)]
for b,c in [(3,a),(-3*(a-1),a+3),(-3*(a+1),3-a),(-1,1),(-1,1),(1,1),(1,1)]:
    coef=[b*i+c*j for i,j in zip(coef+[F(0)],[F(0)]+coef)]

def red(r,P):
    return r.numerator*pow(r.denominator,-1,P)%P

def val(r,P):
    if not r:return math.inf
    n,d=abs(r.numerator),r.denominator
    v=0
    while not n%P:v+=1;n//=P
    while not d%P:v-=1;d//=P
    return v

def prime(n):
    return n>1 and all(n%i for i in range(2,1+math.isqrt(n)))

def ev(c,x,P):
    t=0
    for v in reversed(c): t=(t*x+red(v,P))%P
    return t

def derivative(c):
    return [i*v for i,v in enumerate(c)][1:]

hh=[F(-27),-9*a,F(27),a]
bad=(2,3,7,13,103)
den=1
for P in bad:
    v7=val(coef[-1],P)
    for n in range(1,100):
        w=F(2*val(p,P)-3*n-v7,7)
        if w.denominator==7 and w<0 and all(val(c,P)+i*w>v7+7*w for i,c in enumerate(coef[:-1])):
            print("Prime",P,"denominator exponent",n,"root valuation",w)
            den*=P**n
            break
    else:raise ValueError("missing slope")

done=False
roots=checks=0
for P in range(7,2000,3):
    if not prime(P) or P in bad:continue
    A=red(a,P)
    L=next(v for v in range(P) if (v*v+3)%P==0)
    zt=(L-1)*pow(2,-1,P)%P
    h=red(H,P);d=red(D,P)
    for x in range(P):
        if ev(hh,x,P): continue
        roots+=1
        assert (x*x*(x*x-1)*(x*x-9)*(x*x+3))%P!=0
        U=(2*x*x-2)%P
        W=((3-A)*x-3*(A+1))*(x+1)*pow(((A+3)*x-3*(A-1))*(x-1),-1,P)%P
        w=(x-1)*pow(x+1,-1,P)%P
        assert W==pow((x+3)*pow(x-3,-1,P),3,P)
        assert pow(d*pow(U,-1,P),(P-1)//3,P)==1
        theta=(A+3*L)*pow(A-3*L,-1,P)%P
        u=-(x+L)*pow(x-L,-1,P)%P
        assert pow(u,3,P)==theta
        q=[(A-3*L)*(pow(zt,j,P)*u*u+pow(zt,-j,P)*u)%P for j in range(3)]
        assert all((v**3-3*h*v-d)%P==0 for v in q)
        assert (q[1]+q[2]*w)%P==0
        if pow(d,(P-1)//3,P)==1:
            checks+=1
            assert pow(U,(P-1)//3,P)==1
            assert all(pow(-q[(j+1)%3]*pow(q[(j+2)%3]*w,-1,P),(P-1)//3,P)==1 for j in range(3))
            if not done and ev(derivative(coef),x,P)*ev(derivative(hh),x,P)!=0:
                for b in range(1,800):
                    if math.gcd(b,den*P)!=1: continue
                    f=F(b,den)
                    r=red(p*p*f**3,P*P)
                    off=(r-ev(coef,x,P*P))%(P*P)
                    if off%P:continue
                    x1=(x+off*pow(ev(derivative(coef),x,P),-1,P))%(P*P)
                    if ev(hh,x1,P*P)==0:continue
                    print("Degree-seven example f",f,"fresh prime",P,"root mod p^2",x1)
                    assert ev(coef,x1,P*P)==r and ev(hh,x1,P*P)%P==0
                    done=True
                    break
assert done
print("Checked",roots,"split residue roots and",checks,"with D a cube")
for P,sign in [(7,1),(13,-1)]:
    hits=0
    for n in range(1,5):
        for m in range(-265,266):
            x=F(m,n)
            if x*x==1:continue
            A0=a*x+3;A1=(a+3)*x-3*(a-1);A2=(3-a)*x-3*(a+1)
            if not A0*A1*A2:continue
            R=A0*A1*A2/((x*x-1)*p*p)
            if val(R,P)%3:continue
            w=(x-1)/(x+1);W=A2/(A1*w);U=2*(x*x-1)
            assert (val(W,P)-sign*val(U,P))%3==0
            assert val(U,P)%3 or val(w,P)%3==0
            hits+=1
    print("Prime",P,"verified the toric weights on",hits,"rational samples")


# Dyadic identities before reduction and the two singular residues at 103.
for j in range(-38,39):
    x=F(j,7)
    if x*x==1:continue
    w=(x-1)/(x+1)
    om=F(7,13)
    A0=a*x+3;A1=(a+3)*x-3*(a-1);A2=(3-a)*x-3*(a+1)
    Hx=a*x*(x*x-9)+27*(x*x-1)
    assert Hx*(1-w)**3==-4*a*(2-33*w+27*w*w+2*w**3)
    assert A0*A1*A2/(x*x-1)==(a+3)**3*(1-om*w)*(om+(1-om)*w)*(w-1+om)/(w*(1-w))
    assert A0*A1*A2+216*(x*x-1)==(9-a*a)*Hx
P=103
A=red(a,P)
for L in range(103):
    if (L*L+3)%P:continue
    zt=(L-1)*pow(2,-1,P)%P
    x=next(v for v in range(P) if ev(hh,v,P)==0)
    assert x*x%P==100 and ev(derivative(hh),x,P)==0 and ev(derivative(derivative(hh)),x,P)==0
    ratio=zt if (x+L)%P==0 else pow(zt,-1,P)
    w=(x-1)*pow(x+1,-1,P)%P
    assert (ratio+w)%P==0
    W=((3-A)*x-3*(A+1))*(x+1)*pow(((A+3)*x-3*(A-1))*(x-1),-1,P)%P
    assert W==pow((x+3)*pow(x-3,-1,P),3,P)
print("Verified exact dyadic identities and the triple-root reductions at both signs of 103")
