from compact import coeff
from fractions import Fraction as Q
from math import comb
def vp(n,p=3):
 if not n:return 100
 if n.denominator!=1:return vp(n.numerator,p)-vp(n.denominator,p)
 n=n.numerator;s=0
 while n%p==0:n//=p;s+=1
 return s
def reduce(n,p=3):
 n=Q(n)
 return (n.numerator*pow(n.denominator,-1,p))%p
def scaled(v):
 F=coeff(Q(1,v));G={}
 for m,c in F.items():
  i,j,k,l=map(int,m);w=c*v**(1+i+3*j+3*l)
  for b in range(j+1):
   for r in range(k+1):
    z=str(i)+str(b)+str(r)+str(j+k+l-b-r)
    G[z]=G.get(z,Q(0))+w*comb(j,b)*comb(k,r)*Q(1,3)**b*Q(1,4)**(j-b)*(-2)**(k-r)
 return {m:c for m,c in G.items() if c}
def show(F,p=3):
 for m,w in F.items():
  e=vp(w,p)
  print(m,e,reduce(w/Q(p)**e,p))
if __name__=='__main__':
 for v in [-9,-81]:
  print(v)
  show(scaled(v))
