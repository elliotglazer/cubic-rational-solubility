from twelve_exact import *
from twelve_minors import bezout

def trace(n,f):
    y=[f(i) for i in range(n+1)]
    u=[one]
    g=[];fac=1
    for j in range(n+1):
        v=div(y[0],(fac,0))
        g=plus(g,trim([mul(a,v) for a in u]))
        fac*=j+1
        u=prod(u,[(-j,0),one])
        y=[sub(x,w) for w,x in zip(y,y[1:])]
    return g
def syl(a,b):
    d,e=len(a)-1,len(b)-1
    return det([[zero]*i+a+[zero]*(e-i-1) for i in range(e)]+[[zero]*i+b+[zero]*(d-i-1) for i in range(d)])
def ar(s,AB):
    E=(1-s*s)**3; C=3*(s*s+2)*s
    F=[(x,0) for x in (E*E,0,0,-2*E*C,0,0,C*C,0,0,4*s**3)]
    return syl([ev(a,s) for a in AB[:-1]],F)
def remove(f,g):
    h=list(f)
    q=[zero]*(len(f)-len(g)+1)
    for i in range(len(f)-len(g),-1,-1):
        v=div(h[i+len(g)-1],g[-1])
        q[i]=v
        for j in range(len(g)): h[i+j]=sub(h[i+j],mul(v,g[j]))
    assert trim(h)==[]
    return q
if __name__=='__main__':
    rec=load()
    for idx in (39,40):
        R,ab,q=rec[idx]
        f=trace(111,lambda s:ar(s,ab))
        t,m=strip_f(f)
        print(idx,'all',len(f)-1,'stripped',m,len(t)-1)
        # remove the W=0 contacts on the known sections
        for i in (1,-1):
            t=remove(t,[(1,0),(i*3,0),(3,0)])
        print('after W0',len(t)-1,'gcdmod',gcdmod(t),t)
        print('resultant',strip(norm(det(bezout(t)))))
