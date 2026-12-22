"""Exact multiplicity computation in generic.md §4, classes modulo three."""
from collections import Counter
from itertools import combinations,product


def centered(a):
    return tuple((k+1)%3-1 for k in a)


def check(n,L,answer):
    counts=Counter()
    for I in combinations(range(1,n+1),4):
        x=tuple(sum(e) for e in zip(*(L.get(pair,(0,0,0))
                                      for pair in combinations(I,2))))
        counts[centered(x)]+=1
    assert counts==Counter(answer)
    print(n,"labels,",sum(counts.values()),"four-sets")
    for point,k in sorted(counts.items()):
        print(point,k)


# Ordinary labels x,y,0,1,infty, coordinates h,p,q.
# [x]=(h+p+q)/2, etc.
ordinary={(1,3):(-1,-1,-1),(1,4):(-1,-1,1),
          (2,3):(-1,1,-1),(2,4):(-1,1,1)}
dirs=[(1,u,v) for u,v in product((-1,0,1),repeat=2) if abs(u)+abs(v)==1]
check(5,ordinary,[(-1,0,0)]+dirs)

# Auxiliary positive labels t1,t2,1,t4,0,infty.
positive={(1,2):(-1,0,0),(1,3):(1,-1,-1),(1,4):(1,-1,1),
          (2,3):(1,1,-1),(2,4):(1,1,1),(3,4):(-1,0,0)}
diag=[(1,u,v) for u,v in product((-1,1),repeat=2)]
check(6,positive,[(-1,0,0)]*3+dirs*2+diag)

# Auxiliary negative labels a,c,1,d,0,infty, coordinates p,J,alpha.
negative={(1,2):(-1,-1,-1),(1,3):(1,0,0),(1,4):(-1,-1,0),
          (2,3):(-1,-1,0),(2,4):(1,1,0),(3,4):(-1,-1,1),
          (2,5):(0,1,0),(4,5):(0,1,0)}
check(6,negative,[(1,0,0)]*3+[(-1,0,0)]*2+[(-1,0,1),(-1,0,-1)]+
      [(-1,u,v) for u,v in product((-1,1),repeat=2)]*2)
