"""Isolated pair with positive d at the original H=Q3(zeta,i)."""
def add(x,y): return ((x[0]+y[0])%9,(x[1]+y[1])%9)
def sub(x,y): return add(x,(-y[0],-y[1]))
def mul(x,y): return ((x[0]*y[0]-x[1]*y[1])%9,(x[0]*y[1]+x[1]*y[0])%9)
one=(1,0)
def pw(x,n):
 if n==0:return one
 if n<0:return pw(x,24+n%24)
 y=pw(x,n//2)
 y=mul(y,y)
 return mul(x,y) if n%2 else y
def red(x):return x[0]%3,x[1]%3
r9=[(u,v) for u in range(9) for v in range(9)]
res=[t for t in r9 if t==red(t)]
a=(5,8)
assert mul(a,sub(a,one))==one
def G(t):return mul(mul(t,sub(t,one)),pw(sub(t,a),2))
def cl(z):
 if red(z)==(0,0):raise ValueError()
 y=sub(pw(z,8),one)
 assert red(y)==(0,0)
 return y[0]//3,y[1]//3
def row(t):
 return cl(mul(pw(sub(t,a),2),pw(mul(t,sub(t,one)),-1))),cl(mul(t,pw(sub(t,one),-1)))
if __name__=='__main__':
 print('a',a,'q',cl(mul(a,pw(sub(a,one),-1))))
 for u in res:
  if red(G(u))==(0,0):continue
  lift=[t for t in r9 if red(t)==u and not any(cl(G(t)))]
  print(u, 'G',cl(G(u)), 'lift',[(t,row(t)) for t in lift])
