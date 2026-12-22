exec(open('phi_identity.py').read().split('A_inv=')[0])
def fmt(p):
    return ' '.join((('+' if b>=0 else '')+str(b)+''.join(str(k)+'^'+str(m)+' ' for k,m in zip('DlRzu',a) if m)) for a,b in sorted(p.d.items(),key=lambda a:a[0][::-1]))
D=A;l=B;R=q;z=u
il=Laurent({(0,-1,0,0,0):1})
A=F(1,2)*(1+D);B=F(1,2)*(1-D)
w=1-l*l
h=1+w*z
N=D*il*(1+l*l*z)
K=D*(1+z-w*z*z)
E=-D*(R+2*l+2*il)
aA=F(1,2)*(R+E)
bB=F(1,2)*(R-E)
M=1+z
QA=8*A*A*M+aA*(N+l*M)-2*A*(K+h*M)
QB=-8*B*B*M+bB*(N-l*M)-2*B*(K-h*M)
XA=-2*A*(N+l*M)-4*aA*A*M+aA*(K+h*M)
XB=-2*B*(N-l*M)+4*bB*B*M+bB*(K-h*M)
if __name__=='__main__':
    for name,v in zip(('QA','QB','XA','XB'),(QA,QB,XA,XB)):
        print(name)
        for n in range(3):print(n,fmt(Laurent({a:b for a,b in v.d.items() if a[3]==n})))
def cv(p):return sum((b*D**a[0]*(l**a[1] if a[1]>=0 else il**(-a[1]))*(l*w*R-2*l)**a[2]*z**a[3] for a,b in p.d.items()),Laurent(0))
def dw(p):
   p=cv(p)
   o=Laurent(0)
   while p.d:
        a,v=min(p.d.items(),key=lambda k:k[0][1])
        term=v*D**a[0]*(l**a[1] if a[1]>=0 else il**(-a[1]))*R**a[2]*z**a[3]
        o+=term;p-=term*w
        if a[1]>10:raise ValueError()
   return o
if __name__=='__main__':
    for name,v in zip(('QA','QB','XA','XB'),(QA,QB,XA,XB)):
        print(name)
        for n in range(3):print(n,fmt(dw(Laurent({a:b for a,b in v.d.items() if a[3]==n}))))
def coef(p,n):
    return Laurent({(a[0],a[1],a[2],0,0):b for a,b in p.d.items() if a[3]==n})
a_num=(1-D)*l*w*R-2*l-2*D*il
b_num=(1+D)*l*w*R-2*l+2*D*il
d=s
def combo(a,b):
    return redD(((1-D)*d-b_num)*(1+D)*a+((1+D)*d-a_num)*(1-D)*b)
def redD(p):
    assert all(a[0]>=1 for a in p.d)
    p=Laurent({(a[0]-1,a[1],a[2],0,a[4]):b for a,b in p.d.items()})
    return p
if __name__=='__main__':
    for n in (0,1,2):
        print('Q'+str(n),fmt(combo(coef(dw(QA),n),coef(dw(QB),n))))
        print('X'+str(n),fmt(combo(coef(dw(XA),n),coef(dw(XB),n))))
