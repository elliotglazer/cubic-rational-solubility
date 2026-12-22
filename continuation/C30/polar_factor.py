from polar_map import *
def divpol(p,b):
    order=lambda k:(k[0][0],k[0][1])
    i,f=max(b.d.items(),key=order)
    out=Laurent(0)
    while p.d:
        j,g=max(p.d.items(),key=order)
        k=tuple(y-x for x,y in zip(i,j))
        if min(k)<0:return out,p
        t=Laurent({k:g/f});out+=t;p-=t*b
    return out,p
N=3-4*l*l+D*D;T=1-D*D
numA=4*w*w-(1+l*l)*(1+D)**2
numB=4*w*w-(1+l*l)*(1-D)**2
denA=l*(1+D)**2
denB=l*(1-D)**2
R1=numA*N-2*(1+D)**2*T
P=(1-D)**2-4*l*l
Q=(1+D)**2-4*l*l
assert not (l*l*N*N-T*T+w*P*Q).d
C0,r0=divpol(R1,P)
assert not r0.d
C0,r0=divpol(C0,w)
assert not r0.d
Cnum=-l*N*C0; Cden=Q*(1+D)**2
test=denB*(Cnum**2+Cden**2)-numB*Cnum*Cden
if __name__=='__main__':
 print(fmt(C0))
 print('degree',max(x[0] for x in test.d),max(x[1] for x in test.d))
 for p in [D,1+D,1-D,l,1+l,1-l,P,Q,N,T,3+D+2*l,3-D-2*l,3-D+2*l,3+D-2*l,C0]:
    while True:
       q,r=divpol(test,p)
       if r.d:break
       print('factor',fmt(p))
       test=q
 print(fmt(test))
