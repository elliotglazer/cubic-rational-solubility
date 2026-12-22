from five import dot6,Counter,product,defaultdict,isqrt,rtuple
D=6
def profiles():
 for e in range(3):
  for v in range((6-3*e)//2+1):
   h=6-3*e-2*v
   if e==1 and h<1:continue
   for j in range(8):
    for i in range(16-2*j):
     beta=i-j+6-e-v
     if beta not in (3,4,5):continue
     if not 1<=j+e+v<=8:continue
     k=i+2*j+6-e;K=2*(i+2*j)+6-e
     for w in range(4):
      for q in range(7-2*w):
       g=(q,w,w)
       for a in range(beta-2):
        b=beta-3-a
        for th in [1,2]:
         A=a+th;B=b+3-th;gp=2*A+B;gm=A+2*B
         C=6*(3*e*e+4*e*v+2*v*v)+4*(A*gp+B*gm)+24+3*(q*q+2*w*w)
         bound=6*(12*i+36+K)-C+12
         if bound<0:continue
         pos=tuple(2*(3*i+18-(2*gm if n<3 else 3*e+3*v+gp))-3*g[n%3] for n in range(9))
         neg=tuple(2*(3*i+18-(2*gp if n<3 else 3*e+3*v+gm))-3*g[n%3] for n in range(9))
         yield (k,e,h,v,i,j,q,w,A,B,th),pos,neg,bound
def shifted(l,n=2):
 r=rtuple(l)
 for x in range(-n,n+1):
  for y in range(-n,n+1):
   if (x-y)%3:continue
   yield tuple(z+u for z,u in zip(r,[x+y]*3+[-x]*3+[-y]*3))
def rank(l):
 return min(sum(map(abs,r)) for r in shifted(l,4))
def coeffs(p,r):
 k,e,h,v,i,j,q,w,A,B,t=p
 m=6-sum(map(abs,r))
 H=sum(map(abs,r[3:6]))-v-e
 rp=sum(max(-c,0) for c in r[:3])+sum(max(c,0) for c in r[6:9])
 rm=sum(max(c,0) for c in r[:3])+sum(max(-c,0) for c in r[6:9])
 s=rp-A;u=rm-B
 if (s-u+3*t)%9:return
 pp=(2*s+u)//3; mm=(2*u+s)//3
 assert (mm-pp-t)%3==0
 return pp,mm,rp,rm
def enum():
 data=list(profiles())
 limit=max(p[-1] for p in data)
 bounds=tuple(isqrt(limit*num//den) for num,den in ((4,27),(4,27),(1,12),(1,18)))
 print('profiles',len(data),'limit',limit,'bounds',bounds)
 dic=defaultdict(list)
 for l in product(*(range(-b,b+1) for b in bounds)):
  if l<=tuple(-n for n in l):continue
  dot,H=dot6(l)
  if H>limit or rank(l)<=2:continue
  dic[tuple(z%6 for z in dot)].append((l,dot,H))
 for p,pos,neg,bound in data:
  k,e,h,v,i,j,q,w,A,B,t=p
  for l,dot,H in dic[tuple(z%6 for z in pos)]:
   if H>bound or any(d>x or -d>y for d,x,y in zip(dot,pos,neg)):continue
   if not coeffs(p,rtuple(l)):continue
   assert (bound-H)%12==0
   yield l,p,(bound-H)//12
def test(r,p):
 A,B,t=p[8:11];a=A-t;b=B-3+t;out=6-A-B
 d=sum(map(abs,r));J=(d-3)//2
 cp=coeffs(p,r)
 assert cp
 pp,mm,rp,rm=cp
 k=mm-pp
 if k>0:
  c=(3-t+k)//3
  return J>=3*(c-1)+rp+max(0,b-out)
 else:
  c=(t-k)//3
  return J>=3*(c-1)+rm+max(0,a-out)
def testall(l,p):
 for r in shifted(l,3):
  if not test(r,p):return False
  sh=r[0:3]+r[6:9]+r[3:6]
  if not test(sh,p):return False
 return True
def summary(T):
 print('profiles',len(T),'vectors',len(set(l for l,p,g in T)),'minshape',Counter(rank(l) for l,p,g in T),'beta',Counter(sum(p[8:10]) for l,p,g in T),'k',Counter(p[0] for l,p,g in T))
if __name__=='__main__':
 from functools import lru_cache
 rank=lru_cache(None)(rank)
 T=list(enum());summary(T)
 T=[(l,p,g) for l,p,g in T if test(rtuple(l),p)];summary(T)
 #T=[(l,p,g) for l,p,g in T if testall(l,p)];summary(T)
