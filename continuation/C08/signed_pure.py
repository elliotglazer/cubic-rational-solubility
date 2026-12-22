"""An independent discriminant certificate over F13 for both pure signed pencils.
Every list is constant first. t=s^2 and x=sZ/(1-s^2)."""
p=13
def trim(a):
    while a and not a[-1]:a.pop()
    return a
o=[1]
def const(a):return trim([a%p])
def add(a,b):
    if len(a)<len(b):a,b=b,a
    return trim([(x+y)%p for x,y in zip(a,b)]+a[len(b):])
def scale(a,n):
    if not n%p:return []
    return trim([(x*n)%p for x in a])
def sub(a,b):return add(a,scale(b,-1))
def mul(a,b):
    if not a or not b:return []
    if len(a)>len(b):a,b=b,a
    if len(a)*len(b)>1000:
        # Kronecker with enough spare digits for integer products.
        assert len(a)*144<2**24
        u=int.from_bytes(b''.join(x.to_bytes(3,'little') for x in a),'little')
        v=int.from_bytes(b''.join(x.to_bytes(3,'little') for x in b),'little')
        z=(u*v).to_bytes(3*(len(a)+len(b)-1),'little')
        return [int.from_bytes(z[j:j+3],'little')%p for j in range(0,len(z),3)]
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):c[i+j]+=x*y
    return [u%p for u in c]
def prod(*xs):
    a=o
    for b in xs:a=mul(a,b)
    return a
def div(a,b):
    assert b
    a=a[:]
    out=[0]*max(0,len(a)-len(b)+1)
    v=pow(b[-1],-1,p)
    while len(a)>=len(b):
        d=len(a)-len(b)
        out[d]=k=a[-1]*v%p
        for j,x in enumerate(b):a[j+d]=(a[j+d]-k*x)%p
        trim(a)
    return out,a
def quo(a,b):
    q,r=div(a,b)
    assert not r
    return q
def monic(a):return scale(a,pow(a[-1],-1,p)) if a else []
def gcd(a,b):
    while b:a,b=b,div(a,b)[1]
    return monic(a)
def prim(A):
    g=[]
    for a in A:g=gcd(g,a)
    return [quo(a,g) for a in A],g
def dep(a):return trim([i*x%p for i,x in enumerate(a)][1:])
def radical(a):
    if len(a)<2:return o
    g=gcd(a,dep(a))
    if len(g)==len(a):
        assert all(not x for i,x in enumerate(a) if i%p)
        return radical(a[::p])
    h=radical(g)
    u=quo(a,g)
    return monic(mul(h,quo(u,gcd(h,u))))
def degree(a):return len(a)-1
def det9(P):
    """Sylvester determinant in x. Encode z by degree-48 places in t."""
    Q=[scale(r,j) for j,r in enumerate(P)][1:]
    rows=[([[]]*i)+P[::-1]+([[]]*(3-i)) for i in range(4)]
    rows+=[([[]]*i)+Q[::-1]+([[]]*(4-i)) for i in range(5)]
    partial={0:o}
    for row in rows:
        new={}
        for mask,c in partial.items():
            for j,v in enumerate(row):
                if not v or (mask>>j)&1:continue
                n=mask^(1<<j)
                a=mul(c,v)
                if bin(mask>>j).count('1')%2:a=scale(a,-1)
                new[n]=add(new.get(n,[]),a)
        partial=new
    v=partial[511]
    return [trim(v[i:i+48]) for i in range(0,len(v),48)]
def disc(kind):
    t=[0,1];b=[1,3];u=[1,p-1]
    k=[3,9,24%p];b2=mul(b,b)
    L=scale(prod(u,u,u,b2),-4)
    # H=h_0+k*x^3, (H^2-b^2 G)/(x^3-1)^2=C+L*x^3
    h0=sub(scale(b2,2),k)
    C=sub(mul(h0,h0),prod(b2,t,t,t))
    assert C==sub(mul(k,k),prod(b2,add(scale(prod(t,[2,1],[2,1]),9),scale(prod(u,u,u),8))))
    J=[1,1,1];I=[1,p-2,1]
    D,E=(mul(J,J),I) if kind==14 else (mul(I,J),J)
    if kind==29:D,E=mul([p-1,1],mul(J,J)),[p-1,1]
    P=[]
    for i in range(6):
        a=scale(C if i<3 else L,E[i%3]) if i%3<len(E) else []
        h=scale(h0,2) if i==0 else scale(k,2) if i==3 else []
        d=const(D[i]) if i<len(D) else []
        P.append(add(a,add([0]*48+h if h else [],[0]*96+d if d else [])))
    A=det9(P)
    assert all(len(a)<=46 for a in A)
    if kind==29:
        assert not any(A[:2])
        return A[2:]
    return [quo(a,L) for a in A]
def dz(A):return trim([scale(a,i) for i,a in enumerate(A)][1:])
def prem(A,B):
    while len(A)>=len(B):
        t=A[-1]
        C=[[]]*(len(A)-len(B))+B
        A=trim([sub(mul(u,B[-1]),mul(v,t)) for u,v in zip(A,C)])
    return A
def exceptions(A):
    """Construct a product of excluded leading and content factors.
    Off those factors gcd(P,P_z) divides the final nonzero remainder."""
    A,g=prim(A)
    B=dz(A)
    L=[g,A[-1]]
    print('z degree',degree(A),'content t degree',degree(g),'leading',A[-1])
    end = 4 if degree(A)==14 else 3
    while B and degree(B)>end:
        print('prem input',degree(B),max(map(degree,B)),flush=True)
        L.append(B[-1])
        R=prem(A,B)
        if not R:break
        R,h=prim(R)
        L.append(h)
        A,B=B,R
    assert B and degree(B)<=end
    L.append(B[-1])
    a=o
    for f in L:
        h=radical(f)
        a=mul(a,quo(h,gcd(h,a)))
    return monic(a)
def test(A,F):
    def reduceP(A):return trim([div(a,F)[1] for a in A])
    a=reduceP(A);b=dz(a)
    d=None
    while True:
        f=gcd(F,a[-1])
        if len(f)>1:
            assert len(f)<len(F)
            return test(A,f)+test(A,quo(F,f))
        if d is None:d=degree(a)
        if not b:break
        # To take a pseudoremainder we need a unit leading coefficient.
        f=gcd(F,b[-1])
        if len(f)>1:
            assert len(f)<len(F)
            return test(A,f)+test(A,quo(F,f))
        while len(a)>=len(b):
            c=[[]]*(len(a)-len(b))+b
            a=reduceP([sub(mul(u,b[-1]),mul(v,a[-1])) for u,v in zip(a,c)])
        a,b=b,a
    g=degree(a)
    return [(d,g,F)]
if __name__=='__main__':
    for i in (14,39):
        print('group',i)
        A=disc(i)
        ex=exceptions(A)
        print('exception degrees',degree(ex),flush=True)
        G=prod([0,1],[1,12],[1,3])
        ex=quo(ex,gcd(ex,G))
        data=test(A,ex)
        assert sum(degree(F) for d,g,F in data)==degree(ex)
        for d,g,F in data:
            n=d-2*g+d%2
            assert n>=(6 if i==14 else 10)
            if g:print('degree',d,'gcd',g,'bound',n,'points',degree(F),'polynomial',F)
        print('done')
