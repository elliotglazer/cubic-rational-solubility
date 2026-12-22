from polar_factor import *
t=2+2*(l+il)
eta=2*(l-il)
a0=t**3-4*t+4
b0=t**3-4*t*t-4*t+8
d0=(t*(t-2)*eta-b0)*l**3; d1=2*a0*l**3
def gcd_pol(p,q):
    while q.d:
        p,q=q,divpol(p,q)[1]
    i,f=max(p.d.items(),key=lambda k:k[0][1])
    return p*F(1,f)
def reduceq(p,q):
    c=gcd_pol(p,q)
    return divpol(p,c)[0],divpol(q,c)[0]
d0,d1=reduceq(d0,d1)
if __name__=='__main__':print('D',fmt(d0),fmt(d1))
Q0=(-4*d1+t*(d1+d0))
Y0=(d0+d1)**2-Q0*d1
NN=3*d1*d1-Y0+d0*d0
CC=7*d1*d1+4*d0*d1+d0*d0-Y0
if __name__=='__main__':
    for name,p in zip(('Q','Y','N','C','1−D','1+D'),(Q0,Y0,NN,CC,d1-d0,d1+d0)):
        print(name,fmt(p))
