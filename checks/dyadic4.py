"""Cubic local parity test over 2. No imports outside Python standard library."""
import itertools,collections
def signed(i,x):
    return x[i-1] if i>0 else -x[-i-1]
def compose(x,y):return tuple(signed(i,x) for i in y)
def Syl():
    for p in itertools.permutations(range(1,5)):
        if abs(p[0]-p[1])!=1 or min(p[0],p[1])==2: continue
        for s in itertools.product([1,-1],repeat=4): yield tuple(i*j for i,j in zip(p,s))
G=list(Syl())
assert len(G)==128 and G[0]==(1,2,3,4)
idx={x:i for i,x in enumerate(G)}
mul=[[idx[compose(x,y)] for y in G] for x in G]
inv=[row.index(0) for row in mul]
conj=[[mul[mul[i][j]][inv[i]] for j in range(128)] for i in range(128)]
def sign(x):return (sum(i<0 for i in x)+sum(abs(i)>abs(j) for r,i in enumerate(x) for j in x[r+1:]))%2
delta=list(map(sign,G))
def close(old,gen):
    A=set(old); Q=list(A)
    while Q:
        i=Q.pop()
        for x in gen:
            t=mul[i][x]
            if t not in A: A.add(t);Q.append(t)
    return frozenset(A)
one=frozenset([0])
def subs():
    R={one:()};Q=[one]
    while Q:
        M=Q.pop(); done=set(M)
        for j in range(1,len(G)):
            if j in done:continue
            done.update(mul[i][j] for i in M)
            A=close(M,R[M]+(j,))
            if A not in R: R[A]=R[M]+(j,);Q.append(A)
    return R
def dim(H):
    return sum(sum(1 if x==i else -1 if x==-i else 0 for i,x in enumerate(G[h],1)) for h in H)//len(H)
def normal(f,H):return all(conj[f][i] in H for i in R[H])
R=subs(); print('subgroups',len(R))
P={H:close(one,set(mul[i][i] for i in H)) for H in R}
odd=[J for J in R if dim(J)%2 and any(close(one,[x])==J for x in J)]
assert set(odd)=={close(one,[x]) for x in range(128) if delta[x]}
print('odd',len(odd))
S=collections.Counter();fail=[]
for I in R:
    if not any(delta[i] for i in R[I]):continue
    D=P[I];done=set()
    O=[J for J in odd if J<=I]
    for f in range(128):
        if f in done or not normal(f,I):continue
        fs=[mul[f][i] for i in I];done.update(fs)
        if any(any(normal(g,J) for g in fs) for J in O):S['ok']+=1;continue
        bad=[i for i in I if delta[i] and mul[conj[f][i]][inv[i]] in D]
        if bad:
            S['bad']+=1;fail.append((I,f,bad))
        else:S['transfer']+=1
print(S)
assert len(R)==576 and S=={'ok':1620,'transfer':241}
for I,f,bad in fail[:10]: print(len(I),len(P[I]),[G[i] for i in R[I]],G[f],G[bad[0]])
