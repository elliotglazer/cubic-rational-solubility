"""Finite degree-three symbol identities over F3. This does not test Selmer lifts."""
from itertools import combinations
from collections import defaultdict

class V(dict):
    def __add__(a,b):
        c=defaultdict(int,a)
        for i,x in b.items():
            c[i]=(c[i]+x)%3
        return V((i,x) for i,x in c.items() if x)
    def __neg__(a):return V((i,(-x)%3) for i,x in a.items())
    def __sub__(a,b):return a+(-b)
    def __mul__(a,k):return V((i,(x*k)%3) for i,x in a.items() if x*k%3)
    __rmul__=__mul__
    def __xor__(a,b):
        return sum((V({tuple(sorted((i,j))):1})*(x*y*(1 if i<j else -1))
                    for i,x in a.items() for j,y in b.items() if i!=j),V())
    def __matmul__(a,B):
        return V(((i,j,k),x*y%3) for i,x in a.items() for (j,k),y in B.items())

X,Y,D,S,w,g=[V({i:1}) for i in range(6)]
def anti(q):
    return V((t,x) for t,x in q.items() if sum(i>=4 for i in t)==1)
def spin(v,h):return v@(v^h)
def jac(v,r,h):return h@(v^r)+v@(r^h)+r@(h^v)

F=g-w
def tri(i,j):
    L=[X,Y,D,S]
    b=[V(),V(),w,-w]
    a=L[i]-F+b[j]
    c=L[j]-F+b[i]
    return anti(a@(a^c))
A=X+Y
c=A-D
m=S-D
M=c+m
H=c+g
H1=m+w-g
H0=anti(H@(H^H1))
H2=anti(H1@(H^H1))
z=m-w
z1=g-D
Z=anti(z1@(z^z1))
B0=tri(0,2)-tri(0,3)+tri(1,2)-tri(1,3)-Z
T=spin(c,g)
base=spin(A,w)-spin(D,w)+jac(A,D,w)
assert T==B0-H0+base
new=spin(M,g)
off=S@(c^w)+w@(c^S)
assert T+new==B0+H0-H2-spin(A,w)+spin(D,w)+off
assert T-new==B0+H2-jac(A,D,w)-off
# Project each wedge to the signed residue at X,Y,D,S.
def res(q):
    z=V()
    g_at=[1,1,-1,0]
    for (i,j,k),x in q.items():
        if j<4<=k:
            z+=V({(i,j):1})*(x*(1 if k==4 else g_at[j]))
    return z
assert not res(B0) and not res(H0) and not res(H2)
for a in range(3):
    print("c²γ +",a,"M²γ")
    z=res(T+a*new)
    for i in range(4):print(*[z.get((i,j),0) for j in range(4)])
