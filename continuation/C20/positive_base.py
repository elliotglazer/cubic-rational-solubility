"""Low-degree split donor possibilities on the positive isolated pair."""
from pathlib import Path
from collections import Counter
from isolated_rank import ker,times,rank
src=Path('../../checks/scalar-plane.py').read_text()
exec(src.split('make_K_zero=make(1)')[0])
x=(5,0,8,0);y=kp(x,kn(Q,27))
_,q=rq(x,y)
assert ka(kt(x,km(x,Q)))==Z
D=make(2)
P=makeP(x,y,2,D)
stats=Counter()
for c,E in D.items():
 if q not in span(E):continue
 L=rk([r[:6]+r[12:] for r in P[c]])
 e=ker([v[6:] for v in L]);f=ker([v[:6] for v in L])
 pe=[times(v,L)[:6] for v in e]
 pf=[times(v,L)[6:] for v in f]
 g=ker([v[6:] for v in L]+E)
 G=[times(v,L+[(Z+u) for u in E])[:6] for v in g]
 ans=(len(L),len(e),len(f),rank(E+pe)-3,rank(E+pf)-3,rank(E+G)-3,rank(E+pe+pf)-rank(E+pf),q in span(pe),q in span(pf))
 if not stats[ans]:print(c,ans,'E',E,'e',pe,'f',pf)
 stats[ans]+=1
print(q,stats)
