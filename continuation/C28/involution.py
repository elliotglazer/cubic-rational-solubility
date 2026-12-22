"""Check projective permutations of the six grid points complementary to the product-one orbit.
If a nonsingular transformation exists in char zero its equations mod p have a nonzero solution.
"""
def pairs(xs):
    if not xs:
        yield [];return
    x=xs[0]
    for i in range(1,len(xs)):
        for v in pairs(xs[1:i]+xs[i+1:]):
            yield [(x,xs[i])]+v
def rank(A,p):
    b=[u[:] for u in A];n=len(b);k=0
    for col in range(len(b[0])):
        m=next((i for i in range(k,n) if b[i][col]%p),None)
        if m is None:continue
        b[m],b[k]=b[k],b[m]
        q=pow(b[k][col],-1,p)
        b[k]=[c*q%p for c in b[k]]
        for i in range(n):
            if i!=k:
                b[i]=[(v-b[i][col]*w)%p for v,w in zip(b[i],b[k])]
        k+=1
    return k
for p in (7,13,31):
    z=next(q for q in range(2,p) if q**3%p==1)
    P=[(1,pow(z,i,p),pow(z,(j-i)%3,p)) for i in range(3) for j in (1,2)]
    tally={}
    for L in pairs(list(range(6))):
        A=[]
        for i,j in L:
            for r,s in ((i,j),(j,i)):
                X=list(P[r]);Y=P[s]
                A.append([-t*Y[1] for t in X]+X+[0]*3)
                A.append([-t*Y[2] for t in X]+[0]*3+X)
        d=rank(A,p);tally[d]=tally.get(d,0)+1
        if d<9:print('possible',p,L,d)
    print(p,z,tally)
