"""Exact character computations in the Weyl group of type E6."""
from itertools import combinations, product

def add(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(k,x):return tuple(k*a for a in x)
def sub(x,*ys):
    for y in ys:x=add(x,scale(-1,y))
    return x
def pair(u,v):return u[0]*v[0]-sum(i*j for i,j in zip(u[1:],v[1:]))
h,*e=[tuple(int(i==j) for i in range(7)) for j in range(7)]
lines=e+[sub(h,x,y) for x,y in combinations(e,2)]+[sub(scale(2,h),*r) for r in combinations(e,5)]
def refl(root):return bytes(lines.index(add(x,scale(pair(root,x),root))) for x in lines)
I=bytes(range(27))
roots=[sub(e[j],e[j+1]) for j in range(5)]+[sub(h,*e[:3]),sub(h,*e[3:])]
S=[I]+list(map(refl,roots))
def comp(x,y):
    return y.translate(x+PAD)
PAD=bytes(229)
def inv(x):
    out=bytearray(27)
    for j,i in enumerate(x):out[i]=j
    return bytes(out)
def word(seq):
    v=I
    for j in seq:v=comp(v,S[int(j)])
    return v
def power(x,k):
    a=I
    for j in range(k):a=comp(a,x)
    return a
def ordg(x):
    y=x;j=1
    while y!=I:y=comp(y,x);j+=1
    return j
def generate(gens):
    el={I};todo=[I]
    for x in todo:
        for s in gens:
            y=comp(x,s)
            if y not in el:el.add(y);todo.append(y)
    return el
def conj(x,y):return comp(x,comp(y,inv(x)))
def trace(x):
    imgs=[lines[i] for i in x[:6]]
    hh=add(lines[x[6]],add(imgs[0],imgs[1]))
    return hh[0]+sum(v[i+1] for i,v in enumerate(imgs))-1
def numfix(x):return sum(i==j for i,j in enumerate(x))
def classes():
    cid={};reps=[];sizes=[]
    for x in sorted(W):
        if x in cid:continue
        c=len(reps)
        reps.append(x);todo=[x];cid[x]=c
        for v in todo:
            for s in S[1:7]:
                y=comp(s,comp(v,s))
                if y not in cid:
                    cid[y]=c;todo.append(y)
        sizes.append(len(todo))
    return cid,reps,sizes
W=generate(S[1:7])
assert len(W)==51840
cid,reps,sizes=classes()
assert len(reps)==25
n=len(reps)
V=tuple(map(trace,reps))
lineschar=tuple(map(numfix,reps))
unit=(1,)*n
def mult(A,B):return tuple(a*b for a,b in zip(A,B))
def prod(A,B):
    num=sum(m*v*w for m,v,w in zip(sizes,A,B))
    assert num%len(W)==0
    return num//len(W)
def exterior(A,k):
    pol=[unit]
    for j in range(1,k+1):
        term=tuple(sum((-1)**(i+1)*A[cid[power(x,i)]]*pol[j-i][z] for i in range(1,j+1)) for z,x in enumerate(reps))
        assert all(v%j==0 for v in term)
        pol.append(tuple(v//j for v in term))
    return pol[-1]
sgn=exterior(V,6)
def irred():
    chars=[]
    def append(B):
        for A in chars:B=sub(B,scale(prod(A,B),A))
        if prod(B,B)==1:
            chars.append(B if B[0]>0 else scale(-1,B))
            return True
        return False
    for A in [unit,sgn,V,lineschar,exterior(V,2),exterior(V,3)]:
        append(A)
    while len(chars)<n:
        old=len(chars)
        for A,B in product(list(chars),repeat=2):append(mult(A,B))
        for A in list(chars):append(exterior(A,2))
        if len(chars)==old:break
    return chars
chars=irred()

# Every new element is a norm-one virtual character up to its sign,
# orthogonal to the previous list. Compare # conjugacy classes.
assert len(chars)==n and sum(A[0]**2 for A in chars)==len(W)
assert all(prod(A,B)==int(i==j) for i,A in enumerate(chars) for j,B in enumerate(chars))
assert all(A[0]>0 for A in chars)
print('Group order and number of irreducible characters:',len(W),len(chars))
G={x for x in W if sgn[cid[x]]==1}
assert len(G)==25920
for j,x in enumerate(reps):
    if sgn[j]==-1:continue
    # If the class splits in the even subgroup then inversion
    # interchanges the two parts.
    if not any(comp(x,y)==comp(y,x) for y in W-G):
        assert not any(comp(y,x)==comp(inv(x),y) for y in G)
        print('Split class reversed by inversion, size in W and order:',sizes[j],ordg(x))

single=word('12')
double=word('1245')
triple=word('124567')
assert list(map(ordg,[single,double,triple]))==[3,3,3]
assert list(map(trace,[single,double,triple]))==[3,0,-3]
def centralizer(group,element):
    return {x for x in group if comp(x,element)==comp(element,x)}
H27={x for x in G if x[0]==0}
H36=centralizer(G,S[1])
H40={x for x in G if conj(x,triple) in [triple,inv(triple)]}
assert [len(G)//len(H) for H in [H27,H36,H40]]==[27,36,40]
assert H40==centralizer(G,triple)
def invdim(A,H):
    value=sum(A[cid[x]] for x in H)
    assert value%len(H)==0
    return value//len(H)
def record(A):
    gain=[invdim(A,H)-invdim(A,G) for H in [H27,H36,H40]]
    test=A[cid[single]]-A[cid[double]]
    assert sum(gain)%2==test%2
    return gain,test
seen=set()
rows=[]
for j,A in enumerate(chars):
    gain,test=record(A)
    if A in seen:continue
    twist=mult(sgn,A)
    assert twist in chars
    seen|={A,twist}
    rows.append((A[0],int(twist==A),*gain,test))
print('dim, sign-fixed, gain27, gain36, gain40, char(single)-char(double)')
for row in sorted(rows):print(*row)
assert record(V)==([1,0,0],3)

# Normalizer of each S3 is S3 times its centralizer (S3 complete).
# In W the centralizer contains a Klein four, in G an involution.
for group in [G,W]:
    for z in [single,double]:
        b=word('14')
        H=generate([z,b])
        assert len(H)==6 and H<=group
        Z=centralizer(group,z)&centralizer(group,b)
        assert len(Z)==(6 if group==G else 12)
        involutions={x for x in Z if ordg(x)==2}
        assert involutions
        if group==W:
            assert any(x!=y and comp(x,y)==comp(y,x) for x in involutions for y in involutions)
        print('Order, rotation trace, centralizer and normalizer:',len(group),trace(z),len(Z),6*len(Z))
print('All Weyl parity checks passed.')
