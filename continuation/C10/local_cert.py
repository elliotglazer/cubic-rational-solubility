"""Coefficientwise checks for the local lifts in the descended model."""
from compact import coeff
from math import comb
from fractions import Fraction as Q
def shift(v):
 f=coeff(Q(1,v));g={}
 # v F(vX, v³(H/3+W/4), T-2W, v³W)
 for key,c in f.items():
  x,y,r,w=map(int,key)
  c*=v**(1+x+3*y+3*w)
  for h in range(y+1):
   for t in range(r+1):
    m=x,h,t,w+r+y-h-t
    g[m]=g.get(m,Q(0))+c*comb(y,h)*comb(r,t)*Q(1,3)**h*Q(1,4)**(y-h)*(-2)**(r-t)
 return g
def poly(data):
 # reconstruct rational coefficients at b=1,...,n
 basis=[Q(1)]
 h=[Q(0)]*len(data)
 k=1
 while data:
  for j,c in enumerate(basis): h[j]+=data[0]*c
  data=[y-x for x,y in zip(data,data[1:])]
  basis=[(y-k*x)/k for x,y in zip(basis+[0],[0]+basis)]
  k+=1
 return h
def residue(x):
 assert x.denominator%3
 return (x.numerator*pow(x.denominator,-1,3))%3
def check():
 # v=9b, T=0, W=w/9. Polynomial integral after dividing by 3.
 # v=3b, T=b, X=0, H=1, W=w/3. Subtract (b-b³)/3 from constant first.
 H={}
 for b in range(1,16):
  g=shift(9*b)
  for (x,h,t,w),c in g.items():
   if t:continue
   d=c/Q(3*9**w)
   want={(3,0,0,0):2,(2,1,0,0):1,(0,3,0,0):b,(0,2,0,1):-b,(0,1,0,2):b}
   H.setdefault((x,h,t,w),[]).append(d-want.get((x,h,t,w),0))
  g=shift(3*b)
  q=[Q(0)]*4
  for (x,h,t,w),c in g.items():
   if not x:q[w]+=c*b**t/Q(3**(1+w))
  q[0]-=Q(b-b**3,3);q[1]+=b
  for i,y in enumerate(q):H.setdefault(i,[]).append(y)
 for i,v in H.items():
  assert len(v)==15
  z=list(map(residue,poly(v)))
  if i!=0:assert not any(z),(i,z)
 print('Verified both denominator lifts at 3 by exact coefficient comparison.')
if __name__=='__main__':check()
