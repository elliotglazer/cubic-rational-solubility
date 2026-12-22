"""The two finite reductions used in moving-diagonal.md.

No database or elliptic-curve package is required. The origin is (1,-1,1).
The group law is X+Y = third(third(X,Y),O) for the cubic through the origin.
"""
def reduction(t):
    def F(P):
        return sum(c*x**3 for c,x in zip((3,2,-1),P)) % t
    def B(P,Q):
        return sum(c*x**2*y for c,x,y in zip((3,2,-1),P,Q)) % t
    def norm(P):
        assert not F(P)
        c=pow(next(x for x in P[::-1] if x%t),-1,t)
        return tuple(x*c%t for x in P)
    def third(P,Q):
        if P==Q:
            x,y,z=P
            V=(z*z,0,3*x*x) if x*y*z%t else tuple(int(not i) for i in P)
            assert B(P,V)==0
            a,b=F(V),3*B(V,P)
            return norm(tuple(a*x-b*y for x,y in zip(P,V)))
        a,b=B(Q,P),B(P,Q)
        return norm(tuple(a*x-b*y for x,y in zip(P,Q)))
    def add(P,Q):
        return third(third(P,Q),O)
    O=norm((1,-1,1))
    T=third(O,O)
    E=[(p,r,1) for p in range(t) for r in range(t) if not F((p,r,1))]
    E.extend((p,1,0) for p in range(t) if not F((p,1,0)))
    assert T==norm((-1,4,5))
    assert T!=O and add(add(T,T),T)==O
    row=[O,T,add(T,T)]
    print("field order",t,"group order",len(E),"multiples",row)
    if t==7:
        assert len(E)==9 and all(add(add(X,X),X)==O for X in E)
    else:
        assert t==37 and len(E)==27
        values=[(q*q+3*p*q+9*p*p)%t for p,r,q in row]
        print("conic residues",values)
        assert values==[13,20,31] and all(pow(v,18,37)==36 for v in values)

for t in (5,7):
    for d in (3,6):
        n=1+sum((y*y-x**3+432*d*d)%t==0 for x in range(t) for y in range(t))
        assert n=={(5,3):6,(5,6):6,(7,3):3,(7,6):9}[t,d]
        print("d",d,"field order",t,"Weierstrass order",n)

for t in (7,37):
    reduction(t)
