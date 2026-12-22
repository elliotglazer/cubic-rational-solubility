"""Tame-quaternion local calculation at 3. Formal logarithm coefficient test."""
from math import factorial
from fractions import Fraction

def pow3(n):
    if not n:return 10**6
    out=0
    while not n%3:
        n//=3
        out+=1
    return out

def coeff(E,A,N=450):
    # lambda^E = 3, b_n=4^n c_n for inverse-square-root coefficients.
    C=[[1]+[0]*(E-1)]
    for n in range(1,N+1):
        row=[0]*E
        for j,vals in enumerate(A,1):
            if j>n:continue
            for val,x in vals:
                z=-(4**j)*(2*n-j)*val
                for l,y in enumerate(C[n-j]):
                    m,r=divmod(l+x,E)
                    row[r]+=z*y*3**m
        assert all(u%(2*n)==0 for u in row)
        C.append([u//(2*n) for u in row])
    return C

def logarithm(C,shift,scale,twisted=False):
    E=len(C[0])
    deg=E//8
    out=[Fraction() for _ in range(4)]
    for n,row in enumerate(C):
        for j,x in enumerate(row):
            if not x:continue
            k=j+shift*(2*n+1)-scale
            if k%deg:continue
            m,r=divmod(k//deg,8)
            assert r%2
            # discard terms vanishing in high precision
            if m + pow3(x) - pow3(2*n+1)>6:continue
            out[r//2]+=Fraction(deg*x*(-1 if n%2 and twisted else 1),4**n*(2*n+1))*Fraction(3)**m
    return out

def val3(q):
    return pow3(q.numerator)-pow3(q.denominator) if q else 10**6

def basis(mat,show=False):
    A=[x[:] for x in mat]
    d=0
    for j in range(4):
        A.sort(key=lambda row:val3(row[j]))
        r=A.pop(0)
        if show:print('pivot', [val3(x) for x in r])
        d+=val3(r[j])
        for v in A:
            c=v[j]/r[j]
            for i in range(j,4):v[i]-=r[i]*c
    return d

A_L=[((-1,14),),((1,4),(-1,12)),((1,2),)]
A_K=[(),((-1,12),),((1,2),)]
def test(AK,AL,uK,uL):
    for e,a,s in [(8,AK,uK),(24,AL,uL)]:
        C=coeff(e,a)
        for twist in [False,True]:
            M=[logarithm(C,j,s,twist) for j in range((s+1)%2,e//2+10,2)]
            print('K' if e==8 else 'L',s,twist, basis(M))
            print([' '.join(str(val3(v)) for v in r) for r in M])
if __name__=='__main__':test(A_K,A_L,5,21)
