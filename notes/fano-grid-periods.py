"""F_3 cellular checks for fano-grid-periods.md. Python 3, standard library."""
from itertools import product
from collections import deque

# Vertices (parity, a, b, c). Arcs x_i x_{i+1} have periods E[i].
# Adjoin the last coordinate before reduction to retain a character
# independent of the three characters of the cover.
e = [(1,0,0,0), (0,0,1,1), (0,1,0,0), (0,0,1,0),
     (-1,-1,0,0), (0,0,1,-1)]
A0 = (0,0,0)
def plus(x,y):
    return tuple((a+b)%3 for a,b in zip(x,y))
def minus(x,y):
    return tuple((a-b)%3 for a,b in zip(x,y))
def scale(k,x):
    return tuple(k*a%3 for a in x)
S = [(0,0,0,0)]
for z in e:
    S.append(minus(S[-1],z))
assert S.pop()==(0,0,0,0)
s = [a[:3] for a in S]
group = list(product(range(3),repeat=3))
edges = list(product(group,range(6)))
edge = {a:i for i,a in enumerate(edges)}
m = len(edges)
# A maximal tree in the 54-vertex graph
adj = {}
for j,(g,i) in enumerate(edges):
    x,y = (0,g),(1,plus(g,s[i]))
    adj.setdefault(x,[]).append((y,j,1))
    adj.setdefault(y,[]).append((x,j,-1))
paths = {(0,A0):[0]*m}
queue = deque(paths)
tree = set()
while queue:
    x = queue.popleft()
    for y,j,sgn in adj[x]:
        if y in paths:
            continue
        queue.append(y)
        tree.add(j)
        h = paths[x][:]
        h[j] = sgn
        paths[y] = h
assert len(tree)==53
free = [j for j in range(m) if j not in tree]
def reduce_tree(v):
    return [v[j]%9 for j in free]
def trace(g,word,parity=0):
    h=[0]*m
    for i in word:
        if parity:
            g=minus(g,s[i])
            h[edge[g,i]]-=1
        else:
            h[edge[g,i]]+=1
            g=plus(g,s[i])
        parity=1-parity
    return g,h
def gauss(M,cols):
    R=[[a%3 for a in row] for row in M]
    k=0
    piv=[]
    for j in range(cols):
        i=next((i for i in range(k,len(R)) if R[i][j]),None)
        if i is None:
            continue
        R[k],R[i]=R[i],R[k]
        if R[k][j]==2:
            R[k]=[(-x)%3 for x in R[k]]
        for i in range(len(R)):
            if i!=k and R[i][j]:
                a=R[i][j]
                R[i]=[(x-a*y)%3 for x,y in zip(R[i],R[k])]
        k+=1
        piv.append(j)
    return R,piv
relation=[]
for i,g in product(range(2),group):
    h,v=trace(g,range(6),i)
    assert h==g
    relation.append(v)

punct=list(map(reduce_tree,relation))
assert len(gauss(punct,len(free))[1])==53
n=len(free)
assert n==109
base=[]
for k in free:
    g,i=edges[k]
    u=[x-y for x,y in zip(paths[0,g],paths[1,plus(g,s[i])])]
    u[k]+=1
    base.append(u)
alpha=[sum(S[j%6][3]*x for j,x in enumerate(h))%3 for h in base]
def comb(v,M):
    w=[0]*len(M[0])
    for a,row in zip(v,M):
        if a%9:
            w=[(x+a*y)%9 for x,y in zip(w,row)]
    return w
def action(words=None,origin=A0):
    if words is None:
        words=[[i] for i in range(6)]
    a=[trace(A0,W)[0] for W in words]
    e1=[minus(a[i],a[(i+1)%6]) for i in range(6)]
    assert e1[1]==e1[3]==e1[5] and plus(plus(e1[0],e1[2]),e1[4])==A0
    M=[]
    for (i,j,k),d in edges:
        start=plus(plus(plus(origin,scale(i,e1[0])),scale(j,e1[2])),scale(k,e1[1]))
        M.append(trace(start,words[d])[1])
    return M

def twist(j,reverse=False):
    L=[]
    for i in range(6):
        a,b=(i,(i+1)%6) if i%2==j else ((i+5)%6,i)
        if reverse:
            a,b=b,a
        L.append([b] if i==a else [b,a,b])
    if j:
        if reverse:
            L[5]=[4,3,2,1,0,1,2,3,4]
        else:
            L[0]=[1,2,3,4,5,4,3,2,1]
    return action(L)
def multiply(*Ms):
    M=Ms[0]
    for N in Ms[1:]:
        M=[comb(row,N) for row in M]
    return M
def power(M,j):
    return multiply(I,*([M]*j))
I=action()
def reduced(M):
    return [reduce_tree(comb(z,M)) for z in base]
def diff(M):
    return [[(x-int(i==j))%9 for i,x in enumerate(row)] for j,row in enumerate(reduced(M))]
A,B,a,b=[twist(i,rev) for rev in [False,True] for i in [1,0]]
assert multiply(A,a)==multiply(B,b)==I
sigma=action(origin=(0,1,0))
tau=action(origin=(2,1,0))
gamma=action(origin=(0,0,1))
assert power(sigma,3)==power(tau,3)==power(gamma,3)==I
def arc(i):
    return [i,(i+1)%6]
def loop(W):
    g,row=trace(A0,W)
    assert g==A0
    return reduce_tree(row)
def comm(U,V):
    return U+V+U[::-1]+V[::-1]
C=punct+diff(tau)+diff(gamma)+[loop(arc(i)*3) for i in range(6)]
for W in (arc(0)+arc(4)[::-1],arc(5)):
    C.append(loop(comm(W,arc(2))))
R,P=gauss([z+[0] for z in C]+[z+[t] for z,t in zip(diff(sigma),alpha)],n)
assert len(P)==n-1 and not any(z[-1] for z in R[len(P):])
d=[0]*n
for i,j in enumerate(P):
    d[j]=R[i][-1]
assert any(alpha) and all(sum(x*y for x,y in zip(row,alpha))%3==0 for row in C+diff(sigma))
print("Dimension",n,"constraint rank",len(P))

def image_index(M,z):
    return punct.index(comb(punct[z],reduced(M)))
orientation=27+group.index((0,0,0))
evens={group.index((0,j,0)) for j in range(3)}
a3=power(A,3)
odd={image_index(a3,z) for z in evens}
assert odd=={orientation+group.index((0,j,2)) for j in range(3)}
marked=evens|odd
R=[]
for i in range(3):
    for j in range(4):
        M=multiply(power(A,i),power(B,3),power(a,i)) if j==3 else \
            multiply(power(A,i),power(B,j),A,power(b,j),
                     power(a,(i+1)%3),power(tau,j%3))
        N=reduced(M)
        assert {punct.index(comb(punct[z],N)) for z in marked}==marked
        R+=diff(M)

# Check the three tests with vanishing net shift.
loopS=["AAA","AABabaBAba","BABabbBAba"]
letters={"A":A,"a":a,"B":B,"b":b}
tests=[]
for word in loopS:
    M=multiply(*(letters[x] for x in word))
    N=reduced(M)
    assert {punct.index(comb(punct[z],N)) for z in marked}==marked
    g,Q=trace(A0,arc(2))
    assert g==(0,1,0)
    tests.append(reduce_tree([x-y for x,y in zip(comb(Q,M),Q)]))
def periods(word,i=0,j=0):
    x=y=t=0
    for s in word:
        a=1 if s.isupper() else -1
        if s.upper()=="A":
            if (y-j)%3==0: t+=a
            x+=a
        else:
            if (x-i)%3==0: t+=a
            y+=a
    assert y%3==x%3==0
    return (t+x//3)%3
for i,j in product(range(3),repeat=2):
    assert [periods(w,i,j) for w in loopS]==[1,1,2]

# Modular row elimination. At the second pass the remaining entries
# are all divisible by three. Only rows under a pivot need clearing.
def rank9(M,cols):
    R=[[x%9 for x in row] for row in M]
    used=set()
    k=0
    sizes=[]
    for t in [1,3]:
        for j in range(cols):
            if j in used:
                continue
            i=next((i for i in range(k,len(R)) if R[i][j]%(3*t)),None)
            if i is None:
                continue
            used.add(j)
            R[k],R[i]=R[i],R[k]
            v=pow(R[k][j]//t,-1,9)
            R[k]=[x*v%9 for x in R[k]]
            for i in range(k+1,len(R)):
                if R[i][j]:
                    a=R[i][j]//t
                    R[i]=[(x-a*y)%9 for x,y in zip(R[i],R[k])]
            k+=1
        sizes.append(k)
    return sizes
# Every period is of order three on the right. The combined
# coefficient matrix has no elementary divisor divisible by 9.
M=R+diff(sigma)+punct+tests
assert rank9(M,n)==[100,109]
# Permit arbitrary multiples of d and alpha on the right and
# arbitrary multiples of the puncture vector. The three period
# entries are 3,3,6. The augmented system must be inconsistent.
K=[row+[0,0,0,0] for row in R]
K+=[row+[3*t,3*u,0,0] for row,t,u in zip(diff(sigma),d,alpha)]
K+=[row+[0,0,3*int(i in marked),0] for i,row in enumerate(punct)]
K+=[row+[0,0,0,3*x] for row,x in zip(tests,[1,1,2])]
c=rank9(K,n+3)
e=rank9(K,n+4)
print("Linear",rank9(M,n),"free RHS",c,"augmented",e)
assert c[0]==e[0] and c[1]+1==e[1]

# Confirm the finite field traces for the non-special cyclic direction.
# Quadratic fields represented by a+p b with W^2=g.
def traces(p,g,n):
    q=p**n
    def plus(x,y): return (x%p+y%p)%p+p*((x//p+y//p)%p)
    def times(x,y):
        a,b=x%p,x//p
        c,d=y%p,y//p
        return (a*c+g*b*d)%p+p*((a*d+b*c)%p)
    def power(x,m):
        if m<0: return power(x,m%(q-1))
        if not m: return 1
        z=power(x,m//2)
        return times(times(z,z),x if m%2 else 1)
    def prod(*xs):
        r=1
        for x in xs: r=times(r,x)
        return r
    def add(*xs):
        s=0
        for x in xs: s=plus(s,x)
        return s
    sq=[-1]*q
    cu=[0]*q
    for i in range(1,q):
        sq[power(i,2)]=1
        cu[power(i,3)]=1
    sq[0]=0
    def trace(c,a,b):
        return -sum(sq[add(power(x,3),prod(c,x,x),prod(a,x),b)] for x in range(q))
    t=-trace((-3)%p,0,0)
    H=[3*t,0,0]
    assert sq[g]==(-1 if n==1 else 1) and not cu[g]
    for v in range(q):
        v2,v3,v4=[power(v,j) for j in (2,3,4)]
        W=add(v,p-1)
        h=add(v3,p-1)
        L=add(v2,v,1)
        if L:
            c=prod(add(times((-3)%p,v2),v,5),power(L,-1))
            a=prod((-16)%p,W,add(times(2,v),1),power(3,-1),power(L,-2))
            b=prod(64%p,power(W,3),power(27%p,-1),power(L,-3))
            value=trace(c,a,b)
            t-=value
            for i in range(3):
                H[i]-=value*(3*cu[times(h,power(g,i))] if h else 1)
        else:
            d=prod((-2)%p,power(3,-1),W,W,add(times(3,v4),times((-6)%p,v3),
                                              times(5,v2),times((-6)%p,v),3))
            for i in range(3):
                H[i]-=trace(0,0,times(d,power(g,2*i)))
    return t,H
for p,g in ((7,3),(13,2)):
    for n in (1,2):
        print("trace",p,n,traces(p,g,n))
