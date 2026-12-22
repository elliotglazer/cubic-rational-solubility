"""Check simple branch factors in the six exceptional signed orbits."""
from twelve_exact import *

def tangent(s,i):
    D=1-s*s
    if i==0:Xn,Xd,Wn,Wd=D**3,s*s,2*D**3*(3*s*s+1),s**3
    else:Xn,Xd,Wn,Wd=-s*(s+i)**3,1,(s+i)**3*(3*s*s+3*i*s+1),1
    a=3*(s*s+2)
    from fractions import Fraction as Fr
    X,W=Fr(Xn,Xd),Fr(Wn,Wd)
    Y=(W-D**3+a*X)/2
    assert Y*(Y+D**3-a*X)==X**3
    m=(3*X**2+a*Y)/W
    return (m*m-a*m-2*X)/s
def formula(s,i):
    from fractions import Fraction as Fr
    if not i:return Fr((1-s*s)**3*(1-3*s*s+9*s**4),4*s**3*(1+3*s*s)**2)
    return Fr(2*(s-i)**3*(1+3*i*s+6*s*s+9*i*s**3+9*s**4),(1-3*i*s+3*s*s)**2)
if __name__=='__main__':
    for i in (0,1,-1):
        assert all(tangent(s,-i)==formula(s,i) for s in range(2,35))
    print('All three doubled quotient formulas verified.')
    records=load()
    for i in (1,13,43,57,95,107):
        x=records[i][0]
        pm=1 if i in (13,57,107) else 0
        R=[-2+pm]*3+[-pm]*3+[0]*4
        assert sum(abs(a-b) for a,b in zip(x,R))<=1
        print(i,'signed expression deviation',tuple(a-b for a,b in zip(x,R)))
    # Check separability of the six branch points and disjointness from the other factors.
    from twelve_minors import bezout
    for P,Q,A in [([1,0,-3,0,9],[1,0,3],[0,-1,0,1]),([1,3,6,9,9],[1,-3,3],[-1,1])]:
        N=prod(prod([(x,0) for x in P],[(x,0) for x in Q]),[(x,0) for x in A])
        assert strip(norm(det(bezout(N))))==1
    print('Simple branches in all allowed characteristics.')
