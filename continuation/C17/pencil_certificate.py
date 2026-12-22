"""Certificate for the generic three-section pencil at j=0."""
p = 31


def inv(a): return pow(int(a),-1,p)
def add(*args):
    a=[sum(t[i] for t in args if len(t)>i)%p for i in range(max(map(len,args)))]
    while len(a)>0 and a[-1]==0: a.pop()
    return a
def scale(a,s):return add([(v*s)%p for v in a])
def sub(a,b):return add(a,scale(b,-1))
def mul(*args):
    out=[1]
    for t in args:
        if not t:return []
        s=[0]*(len(t)+len(out)-1)
        for i,v in enumerate(t):
            for j,w in enumerate(out):s[i+j]+=v*w
        out=add(s)
    return out
def div(a,b):
    a=add(a)
    c=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        i=len(a)-len(b)
        v=a[-1]*inv(b[-1])%p
        c[i]=v
        a=sub(a,[0]*i+scale(b,v))
    return add(c),a
def deriv(a):return add([i*v%p for i,v in enumerate(a)][1:])
def mod(a,b):return div(a,b)[1]
def invert(a,b):
    r=mod(a,b);s=b
    u=[1];v=[]
    while r:
        q,t=div(s,r)
        v,u=u,sub(v,mul(q,u))
        s,r=r,t
    if len(s)!=1:raise ValueError()
    return mod(scale(v,inv(s[0])),b)
def det(A):
    A=[list(row) for row in A]
    l=len(A); d=1
    for i in range(l):
        for j in range(i,l):
            if A[j][i]:break
        if not A[j][i]:return 0
        if j!=i:
            d=-d
            A[i],A[j]=A[j],A[i]
        d=d*A[i][i]%p
        for j in range(i+1,l):
            k=inv(A[i][i])*A[j][i]%p
            A[j]=[(x-k*y)%p for x,y in zip(A[j],A[i])]
    return d

def test(data):
    (q1,r1),(q2,r2),(a,n)=data
    assert all((4*q**3-27*r**2-4)%p==0 for q,r in data)
    if not (q1*q2*a)%p or q1==q2:raise ValueError()
    # The discriminant of the residual quadratic at each triple crossing.
    invert([(q1+q2)**2-4*q1*q2,-2*(q1+q2)*a,a*a],[1,0,0,1])
    D=[0,1,-1];P=[0,a];Q=[q1,-q1-q2,q2];R=[r1,n-r1-r2,0,r2]
    U=sub(scale(mul(D,deriv(P)),3),scale(mul(deriv(D),P),2))
    V=sub(scale(mul(D,deriv(Q)),3),scale(mul(deriv(D),Q),2))
    W=sub(scale(mul(deriv(D),R),3),scale(mul(D,deriv(R)),3))
    X=scale(P,inv(3));Z=scale(Q,inv(3))
    T=sub(add(mul(W,W),mul(U,U,X)),mul(V,V,Z))
    K=sub(mul(T,T),scale(mul(W,W,U,U,X),4))
    if len(K)!=17:raise ValueError()
    invert(mul(D,P,Q,U,V,W,deriv(K)),K)
    x=mod(mul(scale(T,-1),invert(scale(mul(W,U),2),K)),K)
    z=mod(mul(scale(add(W,mul(U,x)),-1),invert(V,K)),K)
    assert not mod(sub(mul(x,x),X),K) and not mod(sub(mul(z,z),Z),K)
    l=mod(mul(sub(scale(add(mul(P,x),mul(Q,z)),2),scale(R,3)),invert(scale(D,3),K)),K)
    rows=[[1]]
    for j in range(15):rows.append(mod(mul(rows[-1],l),K))
    d=det([a+[0]*(16-len(a)) for a in rows])
    if not d:raise ValueError()
    return K,l,d


if __name__ == "__main__":
    data = ((6, 23), (29, 3), (30, 8))
    K, l, d = test(data)
    assert K == [19,3,23,10,25,25,20,20,29,24,21,29,28,28,3,3,19]
    assert l == [9,26,18,0,12,7,12,10,3,26,8,7,5,28,11,4]
    assert d == 25
    print("Prime",p,"coefficient pairs",data)
    print("K",K)
    print("Lambda",l)
    print("Determinant",d)
    print("Boundary and separability conditions passed")
