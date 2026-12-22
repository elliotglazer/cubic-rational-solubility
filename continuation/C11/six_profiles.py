from six_one import *
from itertools import groupby
from subprocess import check_output
def vector_data(l,p):
 k,e,h,v,i,j,q,w,A,B,t=p
 r=rtuple(l);pp,mm,rp,rm=coeffs(p,r)
 m=6-sum(map(abs,r));H=sum(map(abs,r[3:6]))-e-v
 gp=2*A+B;gm=2*B+A
 E=(q,w,w)
 dot,_=dot6(l)
 d=[i,j,j]
 assert i+m+H+pp+mm==j
 for n in range(9):
  for z in (1,-1):
   a,b=(gp,gm) if z==1 else (gm,gp)
   x=2*(3*i+18-(2*b if n<3 else 3*e+3*v+a))-3*E[n%3]-z*dot[n]
   assert x>=0 and x%6==0
   d.append(x//6)
 return (i,m,H,pp,mm,e,q,w,*d)
def data():
 T=sorted(enum());u=0
 for l,G in groupby(T,key=lambda x:x[0]):
  yield (-1,*rtuple(l)),None
  for row in G:
   yield (u,*vector_data(l,row[1])),row
   u+=1
def prepare():
 fp=open('six_profiles.dat','w')
 T=[]
 for inp,row in data():
  print(*inp,file=fp)
  if not row:continue
  T.append(row)
 fp.close()
 print('profiles',len(T),'max coeff sum',max(sum(map(abs,rtuple(l))) for l,p,g in T))
 print('max deg',max(max(vector_data(l,p)[8:]) for l,p,g in T))
 print('min 3 sum',Counter(sum(sorted(vector_data(l,p)[8:])[:3]) for l,p,g in T))
if __name__=='__main__':prepare()
