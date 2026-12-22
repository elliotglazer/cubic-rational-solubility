from nine_w import rep,witness,norm,strip
from nine import cases
from itertools import product
from collections import Counter
from math import gcd
def list_twelve():
    vec=sorted(set(c[-1] for c in cases(4)))
    free=[]
    tested=Counter()
    for l,z in product(vec,(-1,0,1)):
        R=rep(l,z);m=sum(map(abs,R))
        if m<6:continue
        g=0
        for s in range(2,18):
            g=strip(gcd(g,norm(witness(s,R))))
            if g==1:break
        tested[m,s]+=1
        if g!=1:free.append((l,z,R,g))
    assert [(l,z,g) for l,z,R,g in free]==[((2,2,0,0),z,0) for z in (-1,0,1)]
    print(tested)
    print('left',len(free))
    for r in free:print(r)
if __name__=='__main__':list_twelve()
