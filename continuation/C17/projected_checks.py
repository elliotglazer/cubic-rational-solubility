"""Exact Weyl-character and parity enumeration. Needs weyl_parity.py."""
from weyl_parity import (I,S,W,G,V,sgn,chars,cid,comp,conj,inv,word,power,
                          single,double,triple,H27,H36,H40,generate,prod,
                          mult,invdim,ordg)
p=S[4];q=S[6];r=word('121321432632143263')
tau=word('345234123');c=word('676')
t=word('436234312');b=word('146')
assert ordg(r)==2 and conj(r,p)==q and comp(p,q)==comp(q,p)
assert ordg(tau)==2 and list(tau[:6])==[3,4,5,0,1,2]
assert ordg(t)==8 and conj(b,t)==power(t,3)
systems=[]
def tests(g,b,groups):
    for d,U in groups:
        Y=generate(U)
        assert Y<=W and len(Y)==d and ordg(b)==2
        assert all(comp(g,h)==comp(h,g) and conj(b,h) in Y for h in Y)
        assert conj(b,g)==inv(g)
        assert len(generate([g,b]+U))==6*d
        systems.append((g,Y))
tests(single,S[1],[(1,[]),(2,[p]),(2,[r]),(4,[p,q]),
                   (4,[comp(p,q),r]),(4,[comp(p,r)]),(8,[p,r])])
tests(double,word('14'),[(1,[]),(2,[tau]),(2,[c]),(2,[comp(tau,c)]),(4,[tau,c])])
tests(triple,b,[(1,[]),(8,[power(t,2),comp(t,b)])])
u=word('21436321435463');v=word('2324632')
assert ordg(u)==9 and ordg(v)==2 and conj(v,u)==inv(u)
tests(u,v,[(3,[power(u,3)])])
assert len(systems)==15
assert len(generate([t,b,triple]))==48
assert conj(t,triple)==inv(triple)
def fixedtrace(A,g,Y):
    num=sum(A[cid[comp(g,h)]] for h in Y)
    assert num%len(Y)==0
    return num//len(Y)
def semi(A):
    a=power(t,4);z=triple
    num=A[0]-A[cid[a]]-A[cid[z]]+A[cid[comp(a,z)]]
    assert num%12==0
    return num//12
N=len(chars)
cols=[tuple([fixedtrace(A,g,Y)%2 for g,Y in systems]+[semi(A)%2]) for A in chars]
assert len(set(chars))==N==25
j=chars.index(V);jj=chars.index(mult(sgn,V))
B27={u for u in W if u[0]==0}
assert len(B27)*27==len(W)
print('W irrep, dimension, degree-27 line invariants, 16 parities')
for i,(A,v) in enumerate(zip(chars,cols)):
    print(i,A[0],invdim(A,B27),''.join(map(str,v)))
def bits(v):return sum(e<<h for h,e in enumerate(v))
def parity(x):return bin(x).count('1')%2
def kernel(rows):
    pivots={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i not in pivots:
                pivots[i]=x
                break
            x^=pivots[i]
    out=[0]
    for i in range(N):
        if i in pivots:
            out=[x|(parity(x&pivots[i])<<i) for x in out]
        else:
            out.extend([x|(1<<i) for x in out])
    assert all(not parity(x&b) for x in out for b in rows)
    return out
rows=[bits(row) for row in zip(*cols)]
K=kernel(rows)
assert len(K)==4096
weights=[A[0]-invdim(A,G) for A in chars]
inds=[bits([invdim(A,H)>invdim(A,J) for A in chars]) for H,J in [(B27,W),(H27,G)]]
base=bits([invdim(A,G)>0 for A in chars])
assert base==3
def report(name,allowed,target):
    answer=min((sum(d for i,d in enumerate(weights) if (a>>i)&1),
                [i for i in range(N) if (a>>i)&1]) for a in K if allowed(a))
    print(name,answer)
    assert answer[0]==target
print('Independent equations and parity vectors:',13,len(K))
report('V odd',lambda a:a&(1<<j),94)
report('V odd, V times sign odd',lambda a:a&(1<<j) and a&(1<<jj),100)
report('V odd, both signs together odd',lambda a:a&(1<<j) and not a&(1<<jj),94)
report('Only V on degree 27',lambda a:(a&inds[0])==(1<<j),94)
report('Only V on degree 54',lambda a:(a&inds[1])==(1<<j),94)
report('V odd and base even',lambda a:a&(1<<j) and not parity(a&3),100)
report('Only V on 27, V times sign odd',lambda a:(a&inds[0])==(1<<j) and a&(1<<jj),102)
report('Only V on 27, base even',lambda a:(a&inds[0])==(1<<j) and not parity(a&base),102)
report('Only V on 54, base even',lambda a:(a&inds[1])==(1<<j) and not parity(a&base),141)
report('Only V on 54, both base multiplicities even',lambda a:(a&inds[1])==(1<<j) and not a&base,171)
print('All projected parity checks passed.')
