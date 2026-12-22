from polar_factor import *
H=D;c=l
R=H*(9-8*H);A=(8*H**2-7*H+1)*(9-8*H);B=9-7*H;t=(9-8*H)*(3-8*H)**2*F(1,81)
W=-8*(1-H)**2*(3-8*H)**2
e=F(8,3)*(c+3)
V=c+(1-c)*H;U=V+e*H*(H-1)
E0=U**3-3*R*U+R*A-t*(V**3-3*R*V+R*B)
E1=U**2-A*U-t*(V**2-B*V)+R*(1-t)
P0,R0=divpol(-E0,H*W)
P1,R1=divpol(-E1,H*W)
if __name__=='__main__':
 for p in [P0,R0,P1,R1]:print(fmt(p))
P=P0.d
A0=sum((v*l**j for (i,j,*_),v in P.items() if i==0),Laurent(0));B0=sum((v*l**j for (i,j,*_),v in P.items() if i==1),Laurent(0))
Z=81**3*(P1**3-A0*B0)
