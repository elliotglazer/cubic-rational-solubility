"""Finite local and subspace checks for equal.md, positive.md, ends.md."""
from fractions import Fraction
from itertools import product

def check_counts():
    count=0
    for J in (60,61,122,243,300):
        # Split wild P: degree 12, l=1, k1=k2=7, kF=14.
        # Columns N, sum k1, sum kF, b1,bF,m1,mF,real.
        rows=[
            (10,5,13,2,3,2,0,2),   # fixed s=0, f=3
            (4,3,7,2,3,2,2,0),      # fixed s=0, f=1
            (8,7,13,3,3,1,0,0),     # all negative
        ]
        for deg,k1,kf,b1,bf,m1,mf,real in rows:
            N=deg+12*J
            h=1+(N-real)//2+J
            assert N%3 and N%2==0
            assert k1+7*J-h==b1-m1
            assert kf+14*J-2*h==bf-mf
            assert 9*J+40<N
            count+=1
        # Both positive branches, any bounded tame slope count.
        for m in range(-10,11):
            N=4+12*J
            h=1+(N-2)//2+J
            assert 3+7*J==h+1
            j=2+7*J+m
            rho=3+7*J+m
            mf=1+j; bf=3+rho
            assert 7+14*J-2*h==bf-mf
            ideal_no_mu=j%2==0
            assert (mf%2==1)==ideal_no_mu
            assert (bf%2==0)==ideal_no_mu
            assert 1+6*J+10*J>mf+10
            count+=1
    print('Equal-index signed degree examples:',count)

def check_margins():
    q=lambda n:Fraction(3)**n
    for b in range(50):
        pr=Fraction(1)
        for i in range(1,b+1): pr*=1-q(-i)
        assert pr>=Fraction(5,9)
    for a in range(4):
        fail=(q(a)/2+2*q(-30))/((q(a+1)-1)/2)
        assert fail+2*q(-30)<Fraction(5,9)
    print('Complements to both elliptics and reduced surface bounds: pass')

def check_shapes():
    # Non-scalar transform test appearing in the odd support controls.
    allowed=[]
    for k in (1,2):
        for a,b,c,d in product(range(3),repeat=4):
            if b or c: continue
            if ((a*k+b)-k*(c*k+d))%3==0:
                allowed.append((k,a,b,c,d))
                assert a==d
    assert len(allowed)==6
    print('Four prescribed odd support tests, both slopes: pass')

def check_alternating():
    # R=2, fixed orthogonal theta axes, two independent rows,
    # arbitrary 3x3 alternating complement. Kernel has rank-one
    # projection to complement, and full matrix has rank four.
    n=0
    for a,b,c in product(range(3),repeat=3):
        for x,y,z in product(range(3),repeat=3):
            if not (x or y): continue
            matrix=[
              [0,0,0,0,1],
              [0,0,x,y,z],
              [0,-x,0,a,b],
              [0,-y,-a,0,c],
              [-1,-z,-b,-c,0],
            ]
            basis=[]
            for i in range(5):
                pivot=next((row for row in matrix if row[i]%3),None)
                if pivot is None: continue
                basis.append(pivot)
                matrix=[[(pivot[i]*m-r[i]*t)%3 for m,t in zip(r,pivot)] for r in matrix]
            assert len(basis)==4
            n+=1
    print('Rank-four completions with fixed first functional:',n)

def check_wedge():
    # For two maps between 3-dimensional spaces, assuming the first
    # is the identity, equality on exterior squares forces ±identity.
    solutions=[]
    for v in product(range(3),repeat=9):
        if all((v[3*i+k]*v[3*j+l]-v[3*i+l]*v[3*j+k])%3==
               int((i,j)==(k,l)) for i,j in [(0,1),(0,2),(1,2)]
               for k,l in [(0,1),(0,2),(1,2)]):
            solutions.append(v)
    assert solutions==[(1,0,0,0,1,0,0,0,1),(2,0,0,0,2,0,0,0,2)]
    print('Exterior-square equality, exhaustive 3x3 case:',len(solutions),'solutions')

if __name__=='__main__':
    check_counts()
    check_margins()
    check_shapes()
    check_alternating()
    check_wedge()
