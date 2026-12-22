"""Finite tests for relative elliptic trace calculations."""
from itertools import product
from random import Random
from collections import defaultdict,Counter
class K(tuple):
    def __new__(cls,a=0,b=0,c=0):
        if isinstance(a,K):return a
        return tuple.__new__(cls,(a%p,b%p,c%p))
    def __neg__(x):return K(-x[0],-x[1],-x[2])
    def __add__(x,y):
        y=K(y)
        return K(x[0]+y[0],x[1]+y[1],x[2]+y[2])
    __radd__=__add__
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return y+(-x)
    def __mul__(x,y):
        if isinstance(y,int):return K(x[0]*y,x[1]*y,x[2]*y)
        a,b,c=x;d,e,f=y
        return K(a*d+g*(b*f+c*e),a*e+b*d+g*c*f,a*f+b*e+c*d)
    __rmul__=__mul__
    def __pow__(x,e):
        if e<0:
            assert any(x)
            e%=p**3-1
        y=K(1)
        while e:
            if e%2:y=y*x
            e//=2;x=x*x
        return y
    def __truediv__(x,y):
        if not any(K(y)):raise ZeroDivisionError
        return x*K(y)**-1
    def __rtruediv__(x,y):return K(y)/x
    def rat(x):
        assert not x[1] and not x[2],x
        return x[0]
    def chi(x):
        return [1,z,z*z%p].index(pow(x.rat(),(p-1)//3,p))
def prod(v):return v[0]*v[1]*v[2]
def cross(A,B):
    return [A[i-2]*B[i-1]-A[i-1]*B[i-2] for i in range(3)]
def add(P,Q,a):
    x,y=P;w,v=Q
    m=(v-y)/(w-x)
    b=y-m*x
    X=m*m-x-w
    Y=-m*X-b
    assert Y**2==X**3+a*a
    return (X,Y),(-X/(b+a))
def trace(A):
    C=cross(A[0],A[1])
    assert all(sum(r*s for r,s in zip(A[i],C))==K() for i in range(3))
    M=prod(A[0]);a=-4*prod(C)*M
    ts=[-C[0]*r[0]/(C[2]*r[2]) for r in A]
    P=[(a/(C[2]*r[2]),a*(2*t-1)) for t,r in zip(ts,A)]
    assert all(y*y==x**3+a*a for x,y in P)
    Q,k=add(P[0],P[1],a)
    S,l=add(Q,P[2],a)
    L=-2*a*C[0]/C[2]*k*l
    J=S[0]/L
    assert L**3==S[1]+a and J**3==S[1]-a
    R=(z*z*L-z*J)/(z*L-z*z*J)
    return R.chi()
def four(U):return [sum(z**(i*j)*U[j] for j in range(3))**3/prod(U) for i in range(3)]
def orbit(a,b,c,r):
    if not r:
        return [K(a),K(b),K(c)]
    return [K(a,b*z**(r*i),c*z**(2*r*i)) for i in range(3)]
def run(prime,n=20):
    global p,z,g
    p=prime
    g=next(i for i in range(2,p) if pow(i,(p-1)//3,p)!=1)
    z=pow(g,(p-1)//3,p)
    random=Random(123)
    by=defaultdict(lambda:defaultdict(list))
    for r in range(3):
        for i in range(2*p):
            u=[random.randrange(p) for _ in range(3)]
            U=orbit(*u,r)
            if not any(prod(U)) or not any(sum(U)):continue
            h=(sum(x**3 for x in U)/prod(U)).rat()
            if h==3:continue
            by[r][h].append(U)
    out=[]
    for r,s in product(range(3),repeat=2):
        pairs=[(U,V) for h,Us in by[r].items() for U in Us for V in by[s][h]]
        random.shuffle(pairs)
        count=0
        for U,V in pairs[:6*n]:
            if count>=n: break
            A=[[U[(i+j)%3]*V[(i-j)%3] for j in range(3)] for i in range(3)]
            try:
                c,d=trace(A),trace(list(zip(*A)))
                X,Y=four(U),four(V)
                e=((Y[0]-X[2])/(Y[0]-X[1])).chi()
                f=((X[0]-Y[1])/(X[0]-Y[2])).chi()
            except (ZeroDivisionError,ValueError):continue
            out.append((c,d,e,f,r,s))
            count+=1
    return out

def certificate():
    global p,z,g
    p,z,g=31,25,3
    assert pow(g,10,p)==z
    rows=[
        ((24,20,5),(15,6,26),12,0,0,1,0,2,2),
        ((16,29,4),(1,8,2),19,1,0,0,2,0,2),
        ((24,13,8),(27,23,23),20,0,1,1,0,2,0),
    ]
    for u,v,h,r,s,c,d,e,f in rows:
        U,V=orbit(*u,r),orbit(*v,s)
        assert pow(h,3,p)!=27 and all(sum(x**3 for x in W)==prod(W)*h for W in (U,V))
        for W,t in [(U,r),(V,s)]:
            assert all(x**p==W[(i+t)%3] for i,x in enumerate(W))
        A=[[U[(i+j)%3]*V[(i-j)%3] for j in range(3)] for i in range(3)]
        X,Y=four(U),four(V)
        assert c==trace(A) and d==trace(list(zip(*A)))
        assert e==((Y[0]-X[2])/(Y[0]-X[1])).chi()
        assert f==((X[0]-Y[1])/(X[0]-Y[2])).chi()
        print("specialization",h,r,s,c,d,e,f)
if __name__=="__main__":
    certificate()
    data=run(31,18)+run(43,18)
    for c,d,e,f,r,s in data:
        assert (c+d+e+r)%3==0 and (c-d+f-s)%3==0
    print(len(data),"examples",dict(Counter(x[4:] for x in data)))
