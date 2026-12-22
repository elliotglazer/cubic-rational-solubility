"""Search simultaneous sign-preserving degree-three donors at three."""
from pathlib import Path
exec(Path("positive_search.py").read_text().split("if __name__")[0].replace("ans=data()","return E,L\n ans=data()"))
def sig(x):
 d=ds(x)
 return red([(v%3)*(-1)**j for j,v in enumerate(d)],[(v//3)*(-1)**j for j,v in enumerate(d)])
basis=[pi]+[1+u*pi**j for j in gr for u in ([1,I] if j!=9 else [1])]
sigma=[cl(sig(v)) for v in basis]
for i,v in enumerate(basis):assert cl(v)==tuple(int(j==i) for j in range(14))
def proj(v): return va(v,times(v,sigma))
def count(C):
 assert sig(C)==C
 E,L=go(C,6)
 e=rank([proj(x) for x in E])
 l=rank([proj(x[:14])+proj(x[14:]) for x in L])
 return len(E),len(L),e,l
if __name__=='__main__':
 for j in [2,4,6,8]:
  for u in range(1,9):
   C=1+u*pi**j
   print(j,u,count(C),flush=True)
 print(0,0,count(1))
