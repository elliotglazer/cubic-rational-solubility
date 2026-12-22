"""Check the Fermat identity, explicit descended readings and the remaining witness."""
from itertools import product
from fractions import Fraction as F
import picard_check as p
from trace_search import trace


def check1(s,h,tup):
    x,y,u,v=tup
    A,D,C=p.second(tup)
    n=p.div(s**3-1-h**3,3*s)
    zetas=p.root2(s*s-4*n)
    for d in zetas:
        z,w=p.div(s+d,2),p.div(s-d,2)
        a=pow(p.div(w,z),3,p.prime)
        if (a*x-u)%p.prime:
            continue
        H= p.phi(p.div(h,w))+p.phi(p.div(1,z))-p.phi(p.div(h,z))-p.phi(p.div(1,w))
        E= p.phi(p.div(h,n))+p.phi(p.div(h,z))+p.phi(p.div(h,w))
        assert (D-E)%3==(C-A-H)%3==0,(s,h,p.prime,tup,A,D,C,H,E)
        return
    raise AssertionError


def check2(a,b,tup):
    A,D,C=p.second(tup)
    r=p.roots[p.div(1-b**3,1-a**3)]
    d=p.div(b,a)
    h=-p.phi(d)+2*p.cc(p.zeta)+p.phi(p.div(d,r))-p.phi(r)+p.phi(a)-p.phi(b)
    assert (A+p.phi(a)+p.phi(b)+p.cc(p.zeta))%3==(C-D-h)%3==0


def check():
    stats=[0]*3
    for field in (19,31,37,43,61,67,73,79,97,103,109,127):
        p.field(field)
        for i,j in product(range(1,field),repeat=2):
            if (i**3+j**3-1)%field==0:
                assert (p.phi(i)+p.phi(j)+p.cc(p.zeta))%3==0
                stats[0]+=1
            for idx,fun in enumerate((p.family1,p.family2)):
                for tup in fun(i,j):
                    if 0 in tup or not p.all_cubes(tup):
                        continue
                    (check1,check2)[idx](i,j,tup)
                    stats[idx+1]+=1
    print('Fermat cases, first and second family checks',stats)


def witness():
    s,h=F(-8),F(9)
    n,delta,t,z=trace(s,h)
    assert (n,delta,t,z)==(F(207,4),-143,F(11950,343),F(25,7))
    a=n*(n-h*h)-h*(h*s+h*h)
    b=n*(-h*s-h*h)-h*(n-h*h)+h*(-h*s-h*h)
    assert a/b==F(45,8)
    print('Trace, cube-root trace and M ratio:',t,z,a/b)
    for field in (109,193,367):
        p.field(field)
        T=next(iter(p.family1(-8,9)))
        psi=p.cc(p.div(45+8*p.zeta**2,45+8*p.zeta))
        b,g,*_=p.model(T)
        if field==109:
            check1(-8,9,T)
            A,D,C=p.second(T)
            assert D==psi and D and A==C and b==g==0
        if field==193:assert g and not b
        if field==367:assert b and not g
        print(field,T,'b,gamma,psi',b,g,psi)


if __name__=='__main__':
    check()
    witness()
