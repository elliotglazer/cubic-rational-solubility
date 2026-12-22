"""Local verification accompanying donor6.md. Ordinary spaces follow by duality."""
from cubic3 import F
z=F((1,0,0));S=z.X()
def cls(r,b=1):
    return (r%3, z.un[z.mod([b])])
def cls_un(r,t):
    return (r%3,z.un[z.mod(t)])
def mul(a,b):
    i,x=a;j,y=b
    return ( (i+j)%3,z.un[z.mul(reps[x],reps[y])] )
reps={z.un[u]:u for u in z.u}
one=cls(0)
X=S[one]
U=S[cls(1)]
assert len(X)==9 and len(U)==27 and len(X&U)==3
assert cls(1) in U-X
assert all(S[cls(1,4**j)]==U for j in range(3))
assert cls_un(0,[1,0,1]) in X-U
def span(gs):
    t={one}
    for x in gs:
        t={mul(y,a) for y in t for a in (one,x,mul(x,x))}
    return t
print('X(0) orders and independent classes')
for i in [1,2,3,4]:
    print('1+π^%d'%i, cls_un(0,[1]+[0]*(i-1)+[1]) in X, cls_un(0,[1]+[0]*(i-1)+[1]) in U)
print('X(0), X(π), meet, X(π*4^j) for j=0,1,2:',len(X),len(U),len(X&U), [S[cls(1,4**j)]==U for j in range(3)])
