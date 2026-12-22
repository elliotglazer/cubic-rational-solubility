from six_dyadic import *
def vals(l,be,j,q,w,r,v):
 a,b,c,d=l
 n0=abs(a)+2*abs(b);n1=abs(c)+abs(d);P=n0+2*n1
 for y in (0,1):
  for t in range((P+6-9*y)//2+1):
   lo=max(t+3*y-n0-n1-r-j,-n0-j,-n0-j+(t-n1-v+2)//3)
   hi=be+n1-6*y-t
   for e in range(lo,hi+1):yield (y,t,e)
def maxima(ps):
 V=sorted(set((p[5],-p[6],-p[7],p[1]+p[3],p[3]) for p in ps),reverse=True)
 A=[]
 for v in V:
  if not any(all(x<=y for x,y in zip(v,w)) for w in A):A.append(v)
 return [(j,-q,-w,r,v) for j,q,w,r,v in A]
def prepare2():
 f=open('six_max2.in','w');idx=0
 for i,((l,b,pp,mm),ps) in enumerate(envelope().items()):
  for j,q,w,r,v in maxima(ps):
   print(idx,*l,b,pp,mm,j,q,w,r,v,file=f)
   idx+=1
 f.close()
 print('maximal groups',idx)
if __name__=='__main__':prepare2()
