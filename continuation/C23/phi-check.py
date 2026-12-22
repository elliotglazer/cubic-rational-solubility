"""Universal alternating third eg derivative identity on two parameters."""
def e(x):return {x:1}
def add(*args):
    d={}
    for a in args:
        for k,v in a.items(): d[k]=(d.get(k,0)+v)%3
    return {k:v for k,v in d.items() if v}
def mul(c,v):return {x:y*c%3 for x,y in v.items() if c*y%3}
def sub(x,y):return add(x,mul(-1,y))
def wedge(x,y):
    terms=[{tuple(sorted((a,b))):r*s*(1 if a<b else -1)} for a,r in x.items() for b,s in y.items() if a!=b]
    return add(*terms)
a,p,q,l=map(e,'apql')
C,S,D,E=[[e(ch+str(i)) for i in range(3)] for ch in 'CSDE']
def mom(h,j):return add(*(mul(i**j,v) for i,v in enumerate(h)))
d,r,c,s=[mom(H,0) for H in (D,E,C,S)]
d1,r1,c1,s1=[mom(H,1) for H in (D,E,C,S)]
N=add(d,r,c)
M=sub(r,d)
b=add(d1,r1,c1)
beta=sub(add(r1,s1),add(d1,a))
W=mul(-1,add(wedge(N,b),wedge(M,beta)))
terms=[]
for i in range(3):
    for H,u0,k0 in [(D,p,1),(E,{},1),(C,{},-1)]:
        z=add(mul(i-1,a),l,u0)
        terms.append(mul(k0,wedge(sub(H[i],z),sub(H[(i+1)%3],z))))
    for j in range(3):
        k=(i-j)%3
        z=add(S[j],mul(k,a))
        terms.append(mul(j,wedge(sub(C[i],z),sub(D[k],z))))
        k=(i+j)%3
        z=add(S[j],mul(i,a))
        terms.append(mul(-j,wedge(sub(add(C[i],p),z),sub(E[k],z))))
print("Remainder:",sub(W,add(*terms)))
