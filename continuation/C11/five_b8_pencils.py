from five_b8_all import *
from five_b7 import K,ip,valK,di
from five_bpencil import transZ1
from fractions import Fraction
rho=K(0,1)
def kernelK(M,n):
    rows=[];P=[]
    for X in M:
        w=[z if type(z)==K else K(z) for z in X]
        for j,Y in zip(P,rows):
            if w[j]:w=[a-w[j]*b for a,b in zip(w,Y)]
        j=next((j for j,z in enumerate(w) if z),None)
        if j==None:continue
        w=[z/w[j] for z in w];P.append(j);rows.append(w)
    out=[]
    for j in range(n):
        if j in P:continue
        w=[K()]*n;w[j]=K(1)
        for i,r in reversed(list(zip(P,rows))):w[i]=-sum(a*b for a,b in zip(w,r))
        out.append(w)
    return out

def cdata(s,v):
    C,fp,fm=(valK(v[j:j+2],s) for j in (0,2,4))
    D=1-s*s;d=K(D)/s;W=2*d**3*(3*s*s+1)
    p=-rho*(s+1);q=-(rho**2)*(s-1)
    Wp=(s+1)**3*(3*s*s+3*s+1);Wq=(s-1)**3*(3*s*s-3*s+1)
    f0p=s*fp/(s+1)**2;f0m=s*fm/(s-1)**2
    def den(z):return (z**3-d**3)*(z-d)*(z-p)*(z-q)
    B0=(f0p-f0m)*den(0)/(2*D**3);A0=(f0p+f0m)*den(0)/2
    B1=C/s**2
    def B(z):return B1*z+B0
    a0=(B0*W-A0)/d**3
    def line(z,wy):return (-B(z)*(wy+W)/(z**3-d**3)-a0)/z
    a2=(line(p,Wp)-line(q,Wq))/(p-q);a1=line(p,Wp)-a2*p
    def A(z):return B(z)*W+(z**3-d**3)*(a0+a1*z+a2*z**2)
    delta=(9*s**3*d**6-9*s*(s*s+2)*(D**3-3*s*(s*s+2)*d**3)/2)
    # F'= -18 s(s²+2)z² L +36s³z^8
    deriv=3*d*d*(a0+a1*d+a2*d*d)-B(d)*(-9*s*(s*s+2)*d**2*(D**3-3*s*(s*s+2)*d**3)+18*s**3*d**8)/W
    def normZ(z):
        F=(D**3-3*s*(s*s+2)*z**3)**2+4*s**3*z**9
        return -K(s**2)/4*(A(z)**2-F*B(z)**2)/den(z)
    return deriv,normZ

def cbasis():
    s0=-(1+2*rho)/3
    rows=[[cdata(s,[int(i==j) for i in range(6)])[0] for j in range(6)] for s in range(2,13)]
    return kernelK(rows+[[1,s0,0,0,0,0]],6)

def adata(s,v):
    b,c=v
    r=-(2*rho+1)/3
    a=(b+c+(c-b)*r)/2
    fp=(s-1)*(a+b*s);fm=(s+1)*(-a+c*s)
    D=1-s*s;d=K(D)/s;W=2*d**3*(3*s*s+1)
    p=-rho*(s+1);q=-(rho**2)*(s-1)
    Wp=(s+1)**3*(3*s*s+3*s+1);Wq=(s-1)**3*(3*s*s-3*s+1)
    def den(z):return (z*z+d*z+d*d)*(z-p)*(z-q)
    B=(fp-fm)*den(0)/(2*D**3);A0=(fp+fm)*den(0)/2
    c0=(A0-B*W)/d**2
    def line(z,wy):return (-B*(wy+W)/(z*z+d*z+d*d)-c0)/z
    c2=(line(p,Wp)-line(q,Wq))/(p-q);c1=line(p,Wp)-c2*p
    def A(z):return B*W+(z*z+d*z+d*d)*(c0+c1*z+c2*z*z)
    def normZ(z):
        F=(D**3-3*s*(s*s+2)*z**3)**2+4*s**3*z**9
        return -K(4*s**2)*(A(z)**2-F*B**2)/den(z)
    return K(),normZ
def bdata(s,v):
    b,c=v
    fp=-rho*(b+c)/2;fm=-(b-c)/2
    C=fp*(s+1)/2-fm*(s-1)/2
    # f=C+(b+c*s) f1
    M=UB((0,1))
    h=b+c*s
    def normZ(z):
        return sum(z**i*(C*C*valK(a,s)-C*h*valK(b1,s)+h*h*valK(c1,s)) for i,(a,b1,c1) in enumerate(zip(*M)))
    return K(), normZ
def build(kind):
    f={'A':adata,'B':bdata,'C':cdata}[kind]
    I=cbasis() if kind=='C' else [[K(1),K(0)],[K(0),K(1)]]
    assert len(I)==2, I
    M=[]
    for v in I+[[a+b for a,b in zip(*I)]]:
        vals=[]
        for s in range(2,13):
            d,norm=f(s,v);assert not d
            q=ip([norm(z) for z in range(12)])
            assert len(q)<=6
            vals.append(q+[K()]*(6-len(q)))
        W=[ip(a,2) for a in zip(*vals)]
        M.append([v+[K()]*(11-len(v)) for v in W])
    M[1],M[2]=[[w-x-y for w,x,y in zip(*tr)] for tr in zip(M[2],M[0],M[1])],M[1]
    return I,M
def modQ(z,p):
    w=Fraction(z.a+z.b*prime_z(p))
    return w.numerator*pow(w.denominator,-1,p)%p
def intoF(M,p):
    return [[trim([modQ(c,p) for c in a]) for a in row] for row in M]
def testpen():
    print('C basis',cbasis())
    for k in 'ABC':
        I,M=build(k);p=97
        P=intoF(M,p);print(k,I,'deg',max(len(g)-1 for a in P for g in a))
        F=tform(P,p);g=[]
        for a in F:g=gcd(g,trim(list(a)),p)
        print('fixed',len(g)-1,extract(g,p))
        for t in [None]+list(range(p)):
            f=trim(list(F[-1])) if t==None else trim([val(a,t,p) for a in zip(*F)])
            z=len(odd(f,p))-1
            if z<=10:print(k,t,z,extract(f,p)[0])
if __name__=='__main__':testpen()
