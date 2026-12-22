from mw6 import F,t,j,zeta,beta,pi,digit,valcode
from itertools import product
from collections import Counter
def try_r(e,l,verbose=False):
 a=F(-e)+l*pi**3+(e+l)*pi**4
 b=(a-8*j)*(a+8*j).inv()
 assert (b-1).val()==3
 assert valcode(b*(zeta**e*beta**l))[0]>9
 options=[]
 dims=Counter()
 for coeff in product((0,1,-1),repeat=1):
  for c in product((0,1,-1),repeat=4):
   r=sum((n*t**k for k,n in enumerate(coeff+c)),F(0))
   if not r.res() and r.val()>=9:continue
   if (r-1).val()>6:continue
   R=(r**3-1)*(b-1).div(3).inv()
   k=(t**3-R).val()
   if k%3:continue
   C=(t**3-R).div(k).inv()
   m=R*(C*b).inv()
   dims[(k,valcode(C)[0],valcode(m)[0])]+=1
   if valcode(C)[0]==5 and valcode(m)[0]==5:
    options.append((coeff+c,k,digit(C,10),digit(m,10)))
 if verbose:print(e,l,'dims',dims)
 print(e,l,len(options),options[:2])
for e,l in product((1,-1),range(3)):try_r(e,l,e==1 and not l)
