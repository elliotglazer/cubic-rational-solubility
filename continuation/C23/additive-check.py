from itertools import product

for p in [7, 13, 19, 31, 37, 43]:
    z = next(i for i in range(2,p) if pow(i,3,p)==1)
    Z = lambda i: pow(z, i%3, p)
    lam = (z-Z(2))%p
    rows=0
    for t0,t1 in product(range(1,p),repeat=2):
        t=(t0,t1,pow(t0*t1,-1,p))
        if any(pow(x,3,p)==1 for x in t):continue
        def prod(xs):
            a=1
            for x in xs:a=a*x%p
            return a
        form=lambda t,j,d:lam*prod(Z(d*i-j)*t[i]-1 for i in range(3))%p
        U=[form(t,j,1) for j in range(3)]
        V=[form(t,j,-1) for j in range(3)]
        assert sum(U)%p==sum(V)%p==0
        assert prod(U)==prod(V)==lam**3*prod(x**3-1 for x in t)%p
        x,x1,y,y1=[sum(Z(i*d)*v[i] for i in range(3))*pow(3,-1,p)%p for v in (U,V) for d in (-1,1)]
        assert all((x-Z(i)*y-t[i]*(y1-Z(i)*x1))%p==0 for i in range(3))
        for a,b in product(range(3), repeat=2):
            t2=[Z(a+b)*t[(i+b-a)%3]%p for i in range(3)]
            assert form(t2,0,1)==U[a] and form(t2,0,-1)==V[b]
        rows+=1
    print('p',p,'paired triples',rows)
