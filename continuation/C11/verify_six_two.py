from six_lift import *
from b0_more import candidates
import subprocess
p=23
assert all(3*x*x%p!=p-1 for x in range(p))
assert list(candidates(p))==[(),(9,0,0,-1)]
print('b=0 mod 23, repeated-root candidates leave L=0,-H')
subprocess.check_call(['clang++','-O3','-std=c++17','six_x.cpp','-o','six_x'])
log=subprocess.check_output(['./six_x','23'],text=True)
print(log.strip())
assert log.splitlines()==['1 : 18 0 0 15 d=4 w=0','22 : 5 0 0 8 d=4 w=0','p 23 tested 6436343 kept 25 exceptions 2']
for q in range(1,p):
    a=(1-12*q*q)*pow(12*q,-1,p)%p
    v=-pow(6*q,-1,p)%p;R=(1+3*v*v)%p
    P=[(6*R-9)%p,0,0,1]
    F=mul([0,1],add(mul([0,0,0,1],mul(P,P,p),p),[-4*R**3%p],p),p)
    assert len(odd(F,p))==11
    assert ds(scale(tH(p),q,p),a,p)==[]
print('22 double-root limits all have ten odd directions')
for a,L in [(1,[18,0,0,15]),(22,[5,0,0,8])]:
    N=norm_x(L,a,p);D=ds(L,a,p);Y=rootfp(N,p);T=Tr(L,a,p)
    assert len(N)==25 and len(odd(D,p))==5
    A=gcd(Y,der(Y,p),p)
    U=div(Y,A,p)[0];W=div(U,gcd(U,A,p),p)[0]
    assert W==[13,0,0,1,0,0,22] and len(gcd(W,der(W,p),p))==1
    assert gcd(W,prodP(p,D,L,tH(p),[0,1]),p)==[1] and not div(T,W,p)[1]
    print('exception',a,'D',D,'normalized norm root',Y,'simple factor',W)
print('trigonal m=2 residue exclusions complete')
