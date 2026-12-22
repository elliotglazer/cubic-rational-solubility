import mixed as M
from mixed import I,RREF,null,plus,times,mul,unit,mono,val,deriv,add
def init(P):
 global p
 p=M.p=P
init(1000003)
def tr(f,B):
 H={}
 for a,c in f.items():
  z={(0,0,0,0):c}
  for i,e in enumerate(a):
   for j in range(e):
    z=mul(z,{unit(k):v for k,v in enumerate(B[i]) if v})
  H=plus(H,z)
 return H
def cubic(u,D,shift=1):
 t=(3+D)*I(3-D)%p;d=6*u*I(3-D)%p
 m,r=M.par(t,d)[:2]
 v=pow(u,3,p); n=D*I(3*u)%p;B=(1+n+n*n)%p; Z=(1-3*v)%p; z=(1-D)*I(2)%p; K=2-z
 q=(1-n)*I(B*t*t*z)%p
 w=I((1+n)*t*z)%p
 h=(1-n)*z%p
 Y=I(3*(1-n*n)*Z)%p
 O=27*v*(1-v)*I(K**3)%p
 R=9*n*n*D*(1+5*v)*I(2*(1+n*n+n**4))*Y%p
 V=R*(1+shift*n**3)*I(K**3)%p
 A=[[q,q*D%p,0,0],[w,-w*D%p,0,0],[0,0,Y,0],[0,0,V,O]]
 return times(h*I(9*q**3),tr(M.eq(m,r),A))
def samples(N,version=cubic):
 out=[]
 for u in range(2,p):
  s=(12*u**3-3)%p;D=pow(s,(p+1)//4,p)
  if D*D%p!=s:continue
  try:A=version(u,D);B=version(u,-D)
  except ZeroDivisionError: continue
  except ValueError: continue
  assert A==B, (u,A,B)
  out.append((u,A))
  if len(out)>=N: return out

def trim(a):
 while a and not a[-1]: a.pop()
 return a
def reconstruct(X,Y,deg=32):
 # linearized, increasing footprint
 P=[[pow(x,i,p) for i in range(deg+1)] for x in X]
 # incremental column elimination
 basis={}
 for i in range(deg+1):
  for j in range(2):
   z=[0]*(2*deg+2)
   z[2*i+j]=1
   v=[P[k][i]*(Y[k] if j else 1)%p for k in range(len(X))]
   while True:
    l=next((k for k,x in enumerate(v) if x),None)
    if l is None:
     return trim(z[0::2]),trim([-q%p for q in z[1::2]])
    if l not in basis:
     m=I(v[l]);basis[l]=[x*m%p for x in v],[x*m%p for x in z]
     break
    u,t=basis[l];m=v[l]
    v=[(x-m*y)%p for x,y in zip(v,u)];z=[(x-m*y)%p for x,y in zip(z,t)]
 raise ValueError('degree')
def fmt(a,b):
 k=I(next(x for x in b if x))
 return ' '.join(','.join(map(str,[(v*k+p//2)%p-p//2 for v in h])) for h in (a,b))
def display(H,deg=32):
 X=[u for u,A in H]
 for m in mono(3)[::-1]:
  Y=[f.get(m,0) for u,f in H]
  if not any(Y):continue
  print(''.join(map(str,m)),fmt(*reconstruct(X,Y,deg)))
if __name__=='__main__':
 H=samples(60);display(H)
def shiftc(u,D):
 v=pow(u,3,p)
 b=(2-5*v)*I(12*u*u*(1-v))%p
 return tr(cubic(u,D),[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,b,1]])
def model(u,D):
 v=pow(u,3,p)
 return times(I(u*u),tr(shiftc(u,D),[[u,0,0,0],[0,u,0,0],[0,0,1-3*v,0],[0,0,0,u]]))
def model2(u,D):
 v=pow(u,3,p)
 return times(I(1-3*v),tr(model(u,D),[[I(2),D*D*I(2)%p,0,0],[I(2),I(2),0,0],[0,0,1,0],[0,0,0,1]]))
def polynomials(version=model2):
 H=samples(50,version)
 X=[u for u,A in H]
 polys={}
 for m in mono(3)[::-1]:
  Y=[f.get(m,0) for u,f in H]
  if not any(Y):continue
  a,b=reconstruct(X,Y)
  assert len(b)==1
  polys[m]=[x*I(b[0])%p for x in a]
 return polys
def at(P,u):
 return plus({m:sum(x*pow(u,i,p) for i,x in enumerate(f))%p for m,f in P.items()})
def kers(F):
 M=mono(2)
 return null([[deriv(F,i).get(m,0) for i in range(4)] for m in M])
def model3(u,D):
 Z=(1-3*u**3)%p
 return times(I(Z),tr(model2(u,D),[[Z,-1,0,0],[0,1,0,0],[0,0,Z,-4],[0,0,0,1]]))
def res(P):
 for m,f in P.items():
  a=[sum(f[i+3*j]*I(3**j)%p for j in range((len(f)+2-i)//3))%p for i in range(3)]
  if any(a):print(m,[((z*216+p//2)%p-p//2) for z in a])
def model4(u,D):
 Z=(1-3*u**3)%p
 return times(I(Z*Z),tr(model2(u,D),[[Z,-1,0,0],[0,1,0,0],[0,0,Z,0],[0,0,0,Z]]))
def compact(u,D):
 return tr(model2(u,D),[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,5*I(4),1]])
def compact2(u,D):
 return tr(compact(u,D),[[1,0,0,0],[0,1,0,I(4)],[0,0,1,-2*pow(u,3,p)],[0,0,0,1]])
def even(u,D):
 return tr(compact(u,D),[[1,-I(2),0,0],[0,I(2),0,0],[0,0,1,0],[0,0,0,1]])
def wild(u,D):
 return tr(even(u,D),[[1,2,4,0],[0,1,2,0],[0,0,1,0],[0,0,0,1]])
