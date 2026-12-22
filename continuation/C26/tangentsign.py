from tangent import *
from resdisc import macaulay

def cl3(x):
 x=Q(x)
 w,t=sift.remove(x.numerator,3)
 z,y=sift.remove(x.denominator,3)
 if t>=90:raise ArithmeticError()
 return ((t-y)%3,{1:0,8:0,2:1,7:1,4:2,5:2}[(w*pow(z,-1,9))%9])
def check(a,b):
 u=Q(a,b);q=1/(1-3*u**3);P0=3**100
 F=model(a,b)
 T,x=local(F,3)
 H=tr(F,T)
 D,Qd=hessian(H)
 z=lift(H,D,list(x),3,P0)
 grad=[val(d,z) for d in D]
 i=next(i for i,c in enumerate(grad) if c%3)
 k=next(k for k,c in enumerate(z) if c%3 and k!=i)
 j,l=[r for r in range(4) if r!=i and r!=k]
 def velocity(j):return [grad[i]*int(t==j)-grad[j]*int(t==i) for t in range(4)]
 A=velocity(j);B=velocity(l)
 def quad(a,b):return sum(val(Qd[i][j],z)*a[i]*b[j] for i in range(4) for j in range(4))
 r=quad(A,A);s=quad(A,B);t=quad(B,B)
 if sift.remove(r,3)[1]>sift.remove(t,3)[1]:r,t=t,r;A,B=B,A
 delta=s*s-r*t
 X=[r*v-s*w for v,w in zip(B,A)]
 Y=A
 c=val(H,X)+delta*sum(val(d,Y)*xi for d,xi in zip(D,X))
 d=delta*val(H,Y)+sum(val(g,X)*yi for g,yi in zip(D,Y))
 norm=(c*c-d*d*delta)%P0
 disc=macaulay(H)
 center=cl3(Q(1,norm))
 print((a,b),'nu',cl3(1/(q*disc)),'center',center, 'N',cl3(norm),'disc',cl3(disc))
 assert center==cl3(1/(q*disc))
if __name__=='__main__':
 for a,b in [(-57,64),(-24,73),(-72,163),(-192,73),(-513,325),(-171,919),(-6561,5808592),(-19773,7401700)]:
  check(a,b)
