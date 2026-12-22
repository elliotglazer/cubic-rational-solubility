import sys
sys.dont_write_bytecode=True
sys.path.append('../C06')
from paired import K
from cyclic_table import *
class Wild(K):
    def __init__(self,b):
        self.b=b
        super().__init__(3)
        pi=self.red([0,0,-1,0,b,0,-1,0,b])
        j=self.mul(pi,self.red([0,1]))
        self.zeta=sub(self.codes[self.plus(j,self.red([-1]))],self.codes[self.red([2])])
        self.pi=pi
    def red(self,x):
        z=list(x)+[0]*max(0,self.n-len(x))
        for i in range(self.n):
            a=(z[i]+1)%3-1
            q=(z[i]-a)//3
            if i+6<self.n:z[i+6]-=q
            if i+8<self.n:z[i+8]+=2*self.b*q
            z[i]=a
        return tuple(z[:self.n])
    def res(self,x):
        e=self.red([-1,0,self.b,0,-1,0,self.b,0,-1])
        a=(2,)+self.codes[e][1:]
        a=a if x[0]==1 else add(a,a) if x[0]==2 else self.z
        for i,n in zip((1,2,4),x[1:]):
            v=self.codes[self.plus(self.one,self.pow(self.pi,i))]
            a=add(a,v) if n==1 else sub(a,v) if n==2 else a
        return a
def test(F,m,X,A,I,N,R):
    t=k.res(m)
    assert {k.res(x) for x in X}==k.X(t)
    V=k.W(add(t,k.zeta))
    T={x for x in X if k.res(x) in V}
    if T-N:print('GAIN',m,R,'non-norm',T-N,flush=True)
for b in (1,-1):
    k=Wild(b)
    run(b=b,paired=test)
