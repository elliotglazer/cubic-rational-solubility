"""Exact residue and finite linear checks for positive-pair.md."""
from fractions import Fraction as Q
from itertools import product
import positive as p
one=(1,0)
print('First conditions over H, trivial and 4')
for c,x,u,v in [
(4,(3,1),(0,1),None),
(1,(6,4),(0,2),(1,2)),
(1,(5,6),(1,0),(0,1)),
(4,(3,1),(2,0),(2,2)),
(4,(7,1),(2,0),(1,2)),
(4,(5,0),(2,0),(0,0)),
(4,(5,7),(2,0),(0,1))]:
 G=p.G(x) if v!=None else p.mul(x,p.sub(x,one))
 assert p.cl(p.mul((c,0),G))==(0,0)
 if v!=None:assert p.row(x)==(u,v)
 else:assert p.cl(x)==u
 print(c,x,u,v)
S={(a,0,b,0,c,(a+b-c)%3) for a,b,c in product(range(3),repeat=3)}
L={((t+a)%3,(s+b)%3,(t+b)%3,s,t,t) for t,s,a,b in product(range(3),repeat=4)}
assert len(L)==81 and len(S)==27 and len(L&S)==3
zero=[]
for a,b,c,d,e,f in product(range(3),repeat=6):
 tests=(a+e+f,c+e-f,b,d,a,c)
 if all(u%3==0 for u in tests):zero.append((a,b,c,d,e,f))
assert zero==[(0,0,0,0,0,0)]
print('Six-variable plane map kernel:',zero,'L_cap_C',sorted(L&S))
def add(P,Q):
 x,y=P;u,v=Q
 m=(3*x*x)/(2*y) if P==Q else (v-y)/(u-x)
 t=m*m-x-u
 return t,m*(x-t)-y
D=229
P=(Q(16*D),Q(4*D**2))
A,C=add(P,add(P,P))
assert C*C==A**3-432*D**3
w=12*D/A
z0=C/(3*D*A)
assert w**3+3*w*D*z0*z0==4
assert w==Q(591408,3036637) and z0==Q(-349357585,2022400242)
assert w.numerator%27==0 and w.numerator%81
print('w,z0',w,z0)
for l,r in [(17,5),(61,30)]:
 def red(t):return t.numerator*pow(t.denominator,-1,l)%l
 assert (r*r-D)%l==0
 z=red(z0*r);u=red(w)
 c=2*pow(z+u,-1,l)%l
 print(l,r,u,z,c)
 if l==17:
  assert z==u==1
  continue
 s=-(15+r)*pow(2,-1,l)%l
 Y=24
 d=pow(s*pow(c,-1,l),3,l)
 x=(1+s**3+Y)*pow(2,-1,l)%l
 y=(1-s**3+Y)*pow(2,-1,l)%l
 assert (Y**2-(1-s**3)**2-4*d)%l==0
 assert (x,y,d,c,s)==(55,31,27,44,8)
 assert pow(d*pow(3,-1,l),20,l)==1
 assert pow(x*pow(y,-1,l),20,l)!=1
 print('s,Y,x,y,d',s,Y,x,y,d)
print('All checks passed')
