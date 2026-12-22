import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent/'C06'))
import neutral
import paired
from inspect import getsource
src=getsource(neutral.profile).replace("t=-(x[0]//3)", "t=-(x[0]//3)*pow(coef[0],-1,MOD)")
exec(src,neutral.__dict__)
from itertools import product
def chk(h):
    n=neutral.profile(6,[1+3*h,3+9*h,6+9*h,7+3*h,5,2])
    F,a,pi,zeta,beta,row,valcode,span,MOD=[n['ns'][k] for k in ('F','a','pi','zeta','beta','row','valcode','span','MOD')]
    p=paired.K(1)
    def decode(x):
        k=x[3]*pow(pi[3],-1,MOD)%MOD
        c=(x[0]-k*pi[0])%MOD
        assert (x-c-k*pi).val()>=60
        return p.codes[p.red([c,k])]
    b=1+a
    def sig(x,i=1):
        z=zeta**i*b-1
        return sum(z**k*t for k,t in enumerate(x))
    w=decode(b**3)
    print('h=',h,'w=',w,flush=True)
    assert sig(pi)==pi
    for i,j in product(range(3),repeat=2):
        M=F(4)**i*beta**j
        m0=decode(M)
        P,d=n['basis'](M)
        if len(P)!=4:print('basis failed',i,j,len(P));continue
        N=paired.span([decode(J*sig(J)*sig(J,2)) for J,_,_ in P],p.z)
        Y=span([sig(J)*J.inv() for J,_,_ in P])
        T=span([J*sig(J)*sig(J,2) for J,_,_ in P])
        Fbase=[pi,F(4),beta]
        A=4+len(Y)-len(span(Fbase+[sig(J)*J.inv() for J,_,_ in P]))
        R=4+len(d)-len(span(Fbase+[J for J,_,_ in P]))
        common=p.W(m0)&p.W(paired.add(m0,w))&p.W(paired.sub(m0,w))
        print((i,j),'W',sorted(d),'Y',sorted(Y),'R,A=',R,A,'N,C=',paired.dim(N),paired.dim(common),'gain=',4-2*A,'pure extra=',paired.dim(common)-paired.dim(common&N),flush=True)
if __name__=='__main__':
    for h in (0,1,-1):chk(h)
