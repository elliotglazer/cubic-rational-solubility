from bracket_span import *
samples=[s for p in (13,19,31,37,43,61,67) for s in sample(p,42)]
skew=list(samples[0][0])
obs={ij:[t[ij] for t,_ in samples]+bi(*(L[i] for i in ij)) for ij in skew}
obs.update({(j,i):x for (i,j),x in list(obs.items())})
target=[v[0] for t,v in samples]+[1,0,0,0,0,-1]
A={}
def comb(v,w,sign=1):
    return bytes((x+sign*y)%3 for x,y in zip(v,w))
for i,j in combinations(range(27),2):
    for k,l in combinations([n for n in range(27) if (n,i) in obs and (n,j) in obs],2):
        if i>k:continue
        v0=comb(obs[i,k],obs[i,l],-1)
        w0=comb(obs[j,k],obs[j,l],-1)
        for v,t in [(comb(v0,w0,-1),(i,j,k,l)),(comb(w0,v0,-1),(j,i,k,l))]:
            desc=''.join(''.join(map(str,L[x]))+' ' for x in t)
            score=sum(int(x>=9) for x in t)+2*sum((m>=9 and n>=9) for m in t[:2] for n in t[2:])
            if v not in A or A[v][0]>score:A[v]=score,desc
print('rectangles',len(A))
def solve(target):
    trg=bytes(x%3 for x in target)
    if trg in A:print('single',A[trg]);return
    ans=[]
    for v,(k,t) in A.items():
        rem=comb(trg,v,-1)
        if rem in A:ans.append((k+A[rem][0],t,A[rem][1]))
    print('pairs',len(ans))
    print(*sorted(ans)[:10],sep='\n')
    if not ans:
        for v in sorted(A,key=lambda v:A[v][0]):
            rem=comb(trg,v,-1)
            for w in sorted(A,key=lambda v:A[v][0]):
                x=comb(rem,w,-1)
                if x in A:ans.append((sum(A[i][0] for i in (v,w,x)),A[v][1],A[w][1],A[x][1]))
            if ans:print('triples',len(ans));print(*sorted(ans)[:8],sep='\n');return
solve(target)
