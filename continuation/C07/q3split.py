from localK import *
U=(2,0,0,0); z=(0,)*4; B=(0,0,1,0)
def opts(w,u):
 for c in allvec:
  if c==z or W[c]!=W[neg(c)]:continue
  for M in allvec:
   if c not in W[sub(M,u)]:continue
   for g in W[c]&W[add(M,U)]:
    if add(c,g) not in W[add(M,w)] or sub(c,g) not in W[sub(M,w)]:continue
    if Wpair(w,c)!=Wpair(U,g):continue
    if g in (z,c,neg(c)) and not any(sub(w,lin(i,U)) in W[c] and sub(g,lin(i,c))==z for i in F):continue
    yield c,M,g
if __name__=='__main__':
 for w in [zero+t for t in [(0,1),(1,1),(2,1)]]:
  for u in [(1,0,0,0),(2,0,0,0),(2,1,0,0),(2,2,0,0)]:
   vals=list(opts(w,u));print(w,u,len(vals));print(*[x for x in vals if x[0]<neg(x[0])][:8])
