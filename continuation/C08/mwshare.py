from mwt import *
from cubic3 import F
f=F((1,0,0));s=f.X();z=(0,f.un[f.one])
ar={f.un[x]:x for x in reversed(f.u) if x[0]==1}
def rep(u):return ''.join({0:'.',1:'+',-1:'-'}[v] for v in ar[u][1:])
h=pow(2,-1,3**6)*-1
def cand(d):
 c=[]
 for a in product(range(-1,2),repeat=7):
  A=red([u+v for u,v in zip(f0(a),red([0,0,0,-h],14))],14)
  if nz(A)%3 or mul(divpow(A,nz(A)),bar(d)) not in cubes:continue
  c.append(a)
 return sorted(c)
def pred(a):return tuple((x+1)%3-1 for x in a)
def checks():
 global h
 for u in product((-1,0,1), repeat=7):assert e0(f0(u))==u
 for b,r in product([1,2],range(3)):
  d=candidates(b,r)
  assert max(nz(mul(d,e)[1:])+1 for e in cubes if e[0]==1)==7
  sigma=1 if b==1 else -1
  for scale in [1,16]:
   h=-scale*pow(2,-1,3**6)
   options=cand(d)
   units={a[:5] for a in options if a[0]}
   small={a for a in options if not a[0]}
   if scale==1:
    assert units=={pred([-sigma,0,0,r-sigma,r])}
    fav=pred([0,0,0,sigma,0,0,sigma+r])
    assert {a for a in small if a[3]==sigma}=={fav}
    assert len(small)==2
    c=16
   else:
    assert units=={pred([-sigma,0,0,r,r+sigma])}
    fav=pred([0,0,0,0,0,sigma,r])
    assert small=={fav}
    c=4
   assert len(options)==len(small)+9
   a=next(iter(units))
   assert f.un[f.add(a,tuple(-x for x in fav))]==f.un[f.mod([c])]
   print('D',sigma,r,'h',('-1/2' if scale==1 else '-8'),'U',a,'S',fav,'M',c)
 assert {i for w,i in s[z]}=={f.un[t] for t in f.u if t[1]==0}
 assert len(s[(0,f.un[f.mod([4])])])==3
 assert s[(0,f.un[f.mod([4])])]==s[(0,f.un[f.mod([16])])]
 print('Passed all 12 local profiles.')
if __name__=='__main__':checks()
