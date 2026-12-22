"""Check the two small-parameter rows and F_9 congruences in moving.tex §9."""
from fractions import Fraction as Fr

def unit(x, n=0, modulus=9):
    x=Fr(x)/Fr(3)**n
    return x.numerator*pow(x.denominator,-1,modulus)%modulus

count=0
for c in range(243):
    if c%3==0: continue
    h=3*c
    H=h**3
    D=9-8*H
    M=1-8*H
    R=H*D
    A=(8*H**2-7*H+1)*D
    B=9-7*H
    t=Fr(D*(3-8*H)**2,81)
    P=1-t
    C=(A-t*B)/P
    P0=63-120*H+64*H**2
    K=t*(A-B)**2/P**2
    gamma=(1+t)*P/(t*(B-A))
    root=1
    for ii in range(1,22):
        root,=[rr for rr in (root+3**ii*u for u in range(3)) if (rr**2-M*D//9)%3**(ii+1)==0]
    d=Fr(9*(1-H)*(3-8*H)*(3*root),P0)
    s=Fr(5-8*H+3*root,4)
    a=(C+d)/(2*d)
    b=1-a
    r0=2*s-1
    tau=K/d**2
    g=tau-1
    theta=b/a
    kappa=(theta-1)*(1-3*tau)+2*gamma*d*d*tau*tau/(C+d)
    actual=tuple(unit(q,n) for q,n in [(a,1),(b,0),(g,2),(gamma*d,0),(d,2),(r0,1)])
    expected=(8,4,7,7,1,4) if c%3==1 else (7,7,7,7,7,7)
    assert actual==expected,(c,actual)
    if c%3==1:
        Y=6
        L=a*Y**3+b*g**2
        N=a*Y**3-b*g
        S=Y*L+g*N
        Z=a*(Y**6-3*Y**5-3*g*Y**4+kappa*Y**3-3*theta*g**2*Y**2+3*theta*g**2*Y+theta*g**3)
        assert tuple(unit(q,n) for q,n in [(L,4),(N,2),(Z,3),(S,4)])==(8,8,7,5)
        assert unit(a*a*L/(b*b*g*g*N))==1
        assert unit(-g*L*N*Z*r0/S**3)==7
    else:
        assert unit(a*kappa*3**3,3)==8
        for x,j in [(1,6),(3,5),(3*g,4),(3*theta*g**2,2),(3*theta*g**2,1),(theta*g**3,0)]:
            assert unit(a*x*3**j,3)==0
    count+=1
print("Validated",count,"unit residue classes c modulo 243.")
# F9=F3[i]. Lift through (Z/9Z)[i] with i^2=-1.
def prod(a,b):
    x,y=a; u,v=b
    return ((x*u-y*v)%9,(x*v+y*u)%9)
def plus(a,b):
    return tuple((x+y)%9 for x,y in zip(a,b))
def cube(a):
    return prod(a,prod(a,a))
count=0
for x in range(9):
    for y in range(9):
        z=x,y
        if not ((x*x-y*y+x+2)%3==0 and (2*x*y+y)%3==0): continue
        L=plus(prod((7,0),cube(z)),(1,0))
        S=plus(prod((3,0),prod(z,L)),(8,0))
        assert tuple(u%3 for u in S)!=(0,0)
        W=prod((5,0),L)
        assert W==prod((8,0),cube(plus(z,(1,0))))
        m_r0_num=prod((-7*5*7*8,0),prod(L,cube(z)))
        assert m_r0_num==prod(W,prod((4,0),cube(z)))
        count+=1
print("Validated all",count,"lifts mod 9 of the two F9 roots.")
