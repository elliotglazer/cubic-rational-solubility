from itertools import product
from collections import Counter
def vec(a,b):
    return tuple(sum(a[i]==b[(j-i)%3] for i in range(3)) for j in range(3))
T=list(product(range(3),repeat=3))
col={(a,b):vec(a,b) for a,b in product(T,repeat=2)}
good={(a,b):len(set(v))==1 for (a,b),v in col.items()}
matches={(a,b):sum(v) for (a,b),v in col.items()}
R=Counter()
for c4 in T:
    if c4[0]: continue
    peers=[b for b in T if good[c4,b]]
    for c3 in peers:
        counts=Counter(matches[c3,b] for b in peers)
        for i,n in counts.items():
            for j,m in counts.items():
                R[i,j,matches[c3,c4]]+=n*m
def normcounts(C, w):
    out=Counter()
    for (i,j,k),n in C.items():out[i*w[0]+j*w[1]+k*w[2]]+=n
    return out

scores=normcounts(R,(3,-3,1))
print("tested colorings passing all three pair-sum conditions",sum(R.values()))
for r in [0,3]:
    print("score",r,"count",scores[r])
assert scores[0]==2836 and scores[3]==7062
m=4*3**11-scores[0]-scores[3]
assert m%3 and m==698690
print("endpoint pole count",m,"working-field degree",2*m)
