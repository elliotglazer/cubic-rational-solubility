# Eisenstein integers a+b*z; cubic algebra x^3=3.
def e(a):return a if type(a)==tuple else (a,0)
def add(*args):return tuple(sum(e(a)[i] for a in args) for i in (0,1))
def mul(*args):
 r,s=1,0
 for a in args:
  t,u=e(a);r,s=r*t-s*u,r*u+s*t-s*u
 return r,s
def norm(a):
 r,s=e(a)
 return r*r-r*s+s*s
def cb(a,b,c):
 return (add(mul(a,a,a),mul(3,b,b,b),mul(9,c,c,c),mul(18,a,b,c)),add(mul(3,a,a,b),mul(9,b,b,c),mul(9,c,c,a)),add(mul(3,a,a,c),mul(3,b,b,a),mul(9,c,c,b)))
def vals(n):
 return [(a,b) for a in range(-n,n+1) for b in range(-n,n+1) if norm((a,b))<=n]
if __name__=='__main__':
 l=(1,2)
 v=(9,-8),(6,-6),(4,-4)
 goal=tuple(mul(i,l,l,l) for i in v)
 for a in vals(3):
  for b in vals(1):
   for c in vals(4):
    if cb(mul(a,l),mul(b,l),c)==goal:print(a,b,c)
