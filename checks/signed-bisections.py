"""Finite test of notes/fano-signed-bisections.md section 4.

Run with standard-library Python, no command-line arguments or input files.
Use the field of p^2 elements. The integer a + p*b denotes a + b*sqrt(d).
A and M are the field addition and multiplication tables. I, N, S, R are
inverse, negative, square, and the list of all square roots. None represents
the point at infinity in the monic Weierstrass model.
"""

from itertools import combinations_with_replacement as combrepl
from itertools import product
def pool():
    return [(m,j,k) for m in range(9) for j in range(20) for k in range(-57 if j else 0,58) if 12*j*j+9*(k+j)**2<=4000]
def sieve(p,candidates):
    q=p*p
    K=range(q)
    d=next(r for r in range(2,p) if pow(r,(p-1)//2,p)!=1)
    A=[[((a+b)%p+p*((a//p+b//p)%p)) for a in K] for b in K]
    M=[[((a*b+d*(a//p)*(b//p))%p+p*((a*(b//p)+b*(a//p))%p)) for a in K] for b in K]
    S=[M[a][a] for a in K]
    I=[0]+[M[a].index(1) for a in range(1,q)]
    N=[A[a].index(0) for a in K]
    R=[[] for a in K]
    for a in K:R[S[a]].append(a)
    # F provides ordinary field expressions, with constants in the prime subfield.
    class F:
        def __init__(self,v):self.v=v
        def __add__(self,t):return F(A[self.v][w(t)])
        def __mul__(self,t):return F(M[self.v][w(t)])
        def __neg__(self):return F(N[self.v])
        def __sub__(self,t):return self+(-t)
        def __truediv__(self,t):assert w(t);return F(M[self.v][I[w(t)]])
        def __pow__(self,n):return F(1) if not n else self*(self**(n-1))
        __radd__=__add__
        __rmul__=__mul__
    def w(a):return a%p if type(a) is int else a.v
    # Return the elliptic group law, multiplication, point check, and cubics
    # evaluated at every abscissa for y^2 = x^3 + a x^2 + b x + c.
    def H(a,b,c):
        a,b,c=w(a),w(b),w(c)
        def plus(P,Q):
            if P is None:return Q
            if Q is None:return P
            x,y=P;z,l=Q
            if z==x:
                if A[y][l]==0:return None
                m=M[A[A[M[3][S[x]]][M[M[2][a]][x]]][b]][I[A[y][y]]]
            else:m=M[A[l][N[y]]][I[A[z][N[x]]]]
            r=A[S[m]][N[A[A[x][z]][a]]]
            return r,A[M[A[x][N[r]]][m]][N[y]]
        def neg(P):return (P[0],N[P[1]]) if P else None
        V=[A[M[A[M[A[x][a]][x]][b]][x]][c] for x in K]
        def check(x,y):
            x,y=w(x),w(y)
            assert S[y]==V[x]
            return x,y
        def ms(P,n):
            if n<0:return neg(ms(P,-n))
            if not n:return None
            B=ms(P,n//2)
            C=plus(B,B)
            return plus(C,P) if n%2 else C
        return plus,ms,check,V
    z=F(next(i for i in range(2,p) if pow(i,3,p)==1))
    # Bit i refers to the i-th monic polynomial of degree at most four.
    forms=[(1,)+i for r in range(5) for i in product(range(p),repeat=r)]
    f0=(1<<len(forms))-1
    prev={u:f0 for u in candidates}
    ns=[]
    for t0 in range(p,((p+1)//2)*p):
        t=F(t0);h=t**3
        if w(h) in [1,4,9]:continue
        c=(h-1)**2*(h-4)
        e,em,ec,ev=H(-108*t**2,-432*t*(h-9),-432*(h-9)**2)
        if 0 in ev:continue
        l,lm,lc,lv=H(-12*t*(h**2-3*h-1),12*t**2*(3*h-1)*c,4*t**3*c**2)
        def sg(z):
            r=z*t
            return ec(-12*r*(r-2)/t,12*(z-z**2)*((r-2)**3+1))
        # J is A_1 - A_2 since replacing z by z^2 negates the ordinate.
        J=e(sg(z),sg(z**2))
        P=lc(t*c/(t-1)**2,t**3*c*((t-2)**3+1)/(t-1)**3)
        Q=lc(t*c,t**3*c*(h-9))
        # All projected point pairs on the smooth genus-two curve.
        pts=[]
        for v in K:
            n=-3*F(v)**2;x=w(-12*(n-1)/t)
            for y in R[ev[x]]:
                pts.append(((x,y),lc(t*c/n,t**3*c*F(v)*F(y)/(12*n*n)) if v else None))
        for r in R[t0]:pts.append((None,lc(F(0),2*F(r)**3*c)))
        pos=set();db=set()
        for f,g in combrepl(pts,2):
            X=e(f[0],g[0]);Y=l(f[1],g[1])
            if f==g:db.add((X,Y))
            else:pos.add((X,Y))
        assert len((pos&db)-{(None,None)})==0
        # mask1 allows a square or zero, mask2 a nonsquare or zero.
        mask1=bytearray((len(forms)+7)//8);mask2=bytearray(mask1)
        for i,poly in enumerate(forms):
            a=1
            for u in poly[1:]:a=A[M[a][t0]][u]
            if R[a]:mask1[i//8]|=1<<(i%8)
            if not a or not R[a]:mask2[i//8]|=1<<(i%8)
        mask1=int.from_bytes(mask1,'little');mask2=int.from_bytes(mask2,'little')
        mA={m:em(J,m) for m,j,k in prev}
        mB={(j,k):l(lm(P,j),lm(Q,k)) for m,j,k in prev}
        tmp={}
        for (m,j,k),mask in prev.items():
            v=(mA[m],mB[j,k])
            if v!=(None,None) and v not in db:mask&=mask1 if v in pos else mask2
            if mask: tmp[(m,j,k)]=mask
        prev=tmp;ns.append(t0)
        if len(prev)<=4:break
    print('Prime', p, 'tests', len(ns), 'survivors', list(prev))
    return list(prev)
if __name__ == '__main__':
    candidates=pool()
    assert len(candidates)==5436
    print('Initial triples', len(candidates))
    assert sieve(19,candidates)==[(0,0,0),(0,0,2),(0,2,0),(1,1,-3)]

