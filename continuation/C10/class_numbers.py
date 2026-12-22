from math import isqrt
def discr(a,b):
 m=3*b*(b**3-4*a**3);d=-1
 for p in range(2,isqrt(m)+1):
  h=0
  while m%p==0:m//=p;h+=1
  if h%2:d*=p
  if p*p>m:break
 d*=m
 if d%4!=1:d*=4
 return d
def sqrtmod(n,p):
 if p==2 or n%p==0:return n%p
 if pow(n,(p-1)//2,p)!=1:return None
 if p%4==3:return pow(n,(p+1)//4,p)
 m,q=0,p-1
 while q%2==0:m+=1;q//=2
 z=2
 while pow(z,(p-1)//2,p)!=p-1:z+=1
 c=pow(z,q,p);t=pow(n,q,p);r=pow(n,(q+1)//2,p)
 while t!=1:
  i,x=0,t
  while x!=1:i+=1;x=x*x%p
  b=pow(c,1<<(m-i-1),p)
  m=i;c=b*b%p;t=t*c%p;r=r*b%p
 return r
def classnumber(D):
 A=isqrt(-D//3)
 V=[(b*b-D)//4 for b in range(D%2,A+1,2)]
 div=[[1] for _ in V]
 sieve=bytearray(A+1)
 for p in range(2,A+1):
  if sieve[p]:continue
  for j in range(p*p,A+1,p):sieve[j]=1
  if p==2:inds={0,1}
  else:
   r=sqrtmod(D,p)
   if r==None:continue
   inds={(r-D%2)*((p+1)//2)%p,(-r-D%2)*((p+1)//2)%p}
  for start in inds:
   for i in range(start,len(V),p):
    u=p
    L=div[i]
    h=len(L)
    while V[i]%p==0:
     V[i]//=p
     for a in L[:h]:
      if a*u<=A:L.append(a*u)
     u*=p
 ret=0
 for i,L in enumerate(div):
  b=2*i+D%2;n=(b*b-D)//4
  for a in L:
   if b<=a and a*a<=n:
    ret+=1 if (b==0 or b==a or a*a==n) else 2
 return ret
if __name__=='__main__':
 for a,b in [(-57,64),(-24,73),(-72,163),(-192,73),(-513,325),(-1,324)]:
  D=discr(a,b)
  h=classnumber(D)
  n=0
  while h%3==0:n+=1;h//=3
  print(a,b,D,h*3**n,n)

def three_torsion(D):
 from math import gcd
 assert D%4==1
 A=isqrt(-D//3)
 pairs=[]
 for a in range(2,A+1):
  n=4*a**3
  for v in range(1,isqrt(n//-D)+1):
   u2=n+D*v*v
   u=isqrt(u2)
   if u*u!=u2 or not u or (u-v)%2:continue
   w=(u-v)//2
   g=gcd(v,a)
   if D%g or w%g or gcd(g,a//g)!=1:continue
   a0=a//g
   t0=(-w//g)*pow(v//g,-1,a0)%a0
   t=t0+a0*((1-2*t0)*pow(2*a0,-1,g)%g)
   b=(2*t-1)%(2*a)
   if b>a:b-=2*a
   if (b*b-D)%(4*a):continue
   c=(b*b-D)//(4*a)
   if c<a or b<0 and c==a: continue
   assert (u+b*v)%(2*a)==0
   pairs.append((a,b,c,u,v))
 return pairs

def check(a,b,pp):
 D=discr(a,b)
 ideals=three_torsion(D)
 print((a,b),D,len(ideals))
 for n,m,c,u,v in ideals:
  print((n,m,c),(u,v),[(p,pow((u+sqrtmod(D,p)*v)*pow(2,-1,p),(p-1)//3,p)) for p in pp])
if __name__=='__main__':
 for a,b,pp in [(-57,64,[817723]),(-24,73,[547,787]),(-72,163,[5450491]),(-192,73,[21622681]),(-513,325,[6864769]),(-1,324,[11337409])]:
  check(a,b,pp)
