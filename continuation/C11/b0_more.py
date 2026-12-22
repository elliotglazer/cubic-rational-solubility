from six_two import *
from math import comb
def candidates(p):
    # At least one cubic must have repeated root for genus <=1.
    H=tH(p);seen=set()
    for r in range(p+1):
     W=[1] if r==p else [r*r%p,-2*r%p,1]
     for x in range(p):
      for y in range(p):
       a=mul(W,[x,y],p)
       for L in (a,add(a,scale(H,-1,p),p)):
        key=tuple(L)
        if key in seen:continue
        seen.add(key)
        if b0test(L,p):yield tuple(v if v<=p//2 else v-p for v in L)
if __name__=='__main__':
    for p in [11,13,17,19,23,29,31,37]:
        ok=list(candidates(p))
        print(p,len(ok),ok[:20],flush=True)
