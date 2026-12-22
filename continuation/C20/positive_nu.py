"""Probe signed descents on isolated positive pairs over Q3."""
from pathlib import Path
src=Path('../../checks/scalar-plane.py').read_text()
exec(src.split('make_K_zero=make(1)')[0])
x=(5,0,8,0);y=kp(x,kn(Q,27))
_,q=rq(x,y)
assert ka(kt(x,km(x,Q)))==Z
D=make(2)
P=makeP(x,y,2,D)
for c,E in D.items():
 if c[1] or c[2] or c[4] or c[5]:continue
 L=rk([r[:6]+r[12:] for r in P[c]])
 def proj(v,chi,kappa):
  a,b,c,d=rep[v]
  def conjugate(s,m):return ka((a,s*b,m*c,s*m*d))
  return add(add(conjugate(1,1),conjugate(-1,1),chi),add(conjugate(1,-1),conjugate(-1,-1),chi),kappa)
 LQ=rk([proj(t[:6],1,1)+proj(t[6:],1,-1) for t in L])
 E0=rk([proj(t,1,1) for t in E])
 print(c, 'q in E',q in span(E),'Q3 dP-dE=',len(LQ),'L dim',len(L), 'E0', E0,'LQ',LQ)
