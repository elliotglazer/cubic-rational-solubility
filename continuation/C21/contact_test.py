from moving_local import F
def make(s):
    H=(2*s-1)*(2-s)/(8*s);D=9-8*H;M=1-8*H;P=63-120*H+64*H**2;d=9*(1-H)*(3-8*H)*2*(s*s-1)/(s*P);C=-D*(9+33*H-56*H**2)/P;g=P/M
    a,b=(1+C/d)/2,(1-C/d)/2;alpha=d*a;beta=-b*d; K=d*d*(1+g); L= -g/(a*b)
    f1=(s*s+2*s+4)/s;f2=(4*s*s+2*s+1)/s;c=a*f1**3*s*(s-1)/(2*(8-s**3))
    RX=-alpha*f1/(K*f2*s);RY=alpha*(2*s-1)*L*2*c*(2+2*s)/(K*f1*f2**2*s)
    B=(2*s-1)**2/(8*H)
    return a,b,d,g,K,L,RX,RY,B
def derivs(s):
    a,b,d,g,K,L,X,Y,B=make(s); Xb,Yb=make(1/s)[6:8]
    # cubic at u=j, W=jx, Z=y, scale j^3.  A W^3+ (b*j^3−1/L²)Z^3+ j^3 D +3j² J WZ
    alpha=a*d
    D0=-b*(alpha/K)**3
    D1=-3*b*(alpha/K)**2*d/K
    D2=-3*b*(alpha/K)*(d/K)**2+3*b*alpha/K**2
    J0=-alpha/(K*L)
    J1=-d/(K*L)+1/(L*d)
    J2=0
    val=a*B*X**3-Y**3/(B*L**2)+D0+3*J0*X*Y
    der=3*a*B*X**2*Yb-3*Y**2*Xb/(B*L)+D1+3*J1*X*Y+3*J0*(Yb*Y+X*L*Xb)
    der2=3*a*B*X*Yb**2-3*Y*Xb**2/B+D2+3*J2*X*Y+3*J1*(Yb*Y+X*L*Xb)+3*J0*Yb*L*Xb
    return val,der,der2
if __name__=='__main__':
    for s in [F(3),F(5),F(4),F(7,3),F(1,4)]:
        print(s,derivs(s))
def residual(s,j):
    a,b,d,g,K,L,X,Y,B=make(s); Xb,Yb=make(1/s)[6:8]
    alpha=a*d;beta=-b*d
    H=(2*s-1)*(2-s)/(8*s);D=9-8*H;M=1-8*H;P=63-120*H+64*H**2
    gamma=(81+D*(3-8*H)**2)*M/(8*P*d*d)
    r=(L*beta*j-d)/K;rp=(alpha/j+d)/K
    A1=a-L*j**3;B1=b-1/(L*L*j**3)
    D1=-a*r**3-b*rp**3+(3*(a*r+b*rp)-gamma)/K
    J1=-j*r-rp/(L*j)+(1/(L*j)-j)/d
    x=Yb+X/j;y=Y+L*Xb*j
    return j*(A1*B*x**3+B1*y**3/B+D1+3*J1*x*y)
def res_co(s):
    c0=derivs(s)[2]
    p=residual(s,1);m=residual(s,-1)
    return c0,(p-m)/2,(p+m)/2-c0
