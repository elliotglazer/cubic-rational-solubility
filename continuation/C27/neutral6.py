"""Local scalar and mixed tests for an unramified quadratic CM extension.
The arithmetic routines are adapted at runtime from C08/donor4.py."""
from pathlib import Path
from itertools import product
from functools import lru_cache
from random import Random

def build(twist):
    src=Path("../C08/donor4.py").read_text()
    src=src[:src.index('# For Z^3')] + src[src.index('def lead('):src.index('def points(')]
    src=src.replace('m=4','m=6').replace('MOD=3**15','MOD=3**19')
    src=src.replace('i=F(0,0,0,0,1)','i=F(*([0]*m+[1]))')
    src=src.replace('w=[0]*(2*m)','w=[[0]*(2*m) for _ in range(2)]')
    src=src.replace('w[k%m+(l%2)*m] += b*c*(3 if k>=m else 1)*(-1 if l>=2 else 1)','w[l%2][k]+=b*c*(-1 if l>=2 else 1)')
    src=src.replace('return F(*w)','''for row in w:
   for j in range(2*m-1,m-1,-1):
    row[j-m]+=3*row[j];row[j-m+4]+=3*twist*row[j]
  return F(*w[0][:m],*w[1][:m])''')
    src=src.replace('x=F(*x[1:m],x[0]//3,*x[m+1:],x[m]//3)','''b=list(x[1:m])+[x[0]//3]+list(x[m+1:])+[x[m]//3]
   b[3]-=twist*x[0];b[m+3]-=twist*x[m]
   x=F(*b)''')
    ns={'twist':twist}
    exec(src,ns)
    F,a,i,lead,insert,mono,lift,ratio=[ns[k] for k in ('F','a','i','lead','insert','monogenic','lift','ratio')]
    def root(x):
        r=next((lift(t) for t in range(1,9) if (lift(t)**2-x).res()==0),None)
        if not r:return None
        for j in range(7):r=r-(r*r-x)*(2*r).inv()
        assert (r*r-x).val()>75
        return r
    b=root(1+twist*a**4)
    pi=i*a**3*b.inv()
    ze=(pi-1)*F(2).inv()
    assert (ze**2+ze+1).val()>=100
    def points(C):
        # H(H+1)=-C V^3 ; when W=a^r use H=J/W^3 and V=Z/W^2.
        rng=Random(667)
        for k in (0,1,2,3):
            W=a**k
            for l in (1,3,4,5,6,7,8,2,0):
                Z=lift(l)
                if l==0 and k>0:continue
                if l==0:Z=a
                yield from point(C,W,Z)
        for _ in range(120):
            W=a**rng.choice([0,0,0,0,1,1,2])
            Z=sum(a**j*lift(rng.randrange(9)) for j in range(4))
            if Z.val()>3 or (W.val()>0 and Z.val()>0):continue
            yield from point(C,W,Z)
    def point(C,W,Z):
        disc=W**6-4*C*Z**3
        v=disc.val()
        if v>10 or v%2:return
        A=root(disc.div(v))
        if A is None:return
        J=(-W**3+A*a**(v//2))*F(2).inv()
        if not J.res():J=-W**3-J
        assert (J*(W**3+J)+C*Z**3).val()>65
        yield J,W,Z
    def basis(C):
        d={};out=[]
        for J,W,Z in points(C):
            key,_=insert(d,J)
            if key==-1:continue
            out.append((J,W,Z))
            if len(d)==7:break
        return out,d
    def mixed(C,pairs):
        t=(C-1).val()
        kappa=(C-1).div(t)
        if t%3==1:
            h=(t-1)//3
            D,rho=mono(F,a,(a*kappa,-F(3).div(2*h),-F(3).div(h)))
            alpha=1+rho*a**h
        else:
            h=(t+1)//3
            D,rho=mono(F,a,(a*kappa.inv(),F(3).div(t-2*h)*kappa.inv() if t>=2*h else F(3)*a**(2*h-t)*kappa.inv(),F(3).div(t-h)*kappa.inv()))
            alpha=1+D(a**h).div()
        assert (alpha**3-C).val()>120
        def fR(P,sg):
            J,W,Z=P;den=J+W**3
            x=D(W**3+ze**2*den)-pi*alpha**sg*W*Z
            return ratio(x,D(den),rho)
        tb={};td={};new=[]
        for sg,arr in zip((1,-1),pairs):
            for J,W,Z in arr:
                insert(td,D(J),rho)
        for sg,arr in zip((1,-1),pairs):
            for P in arr:
                J=P[0];x=J;y=fR(P,sg)**(1 if sg==1 else 2)
                while True:
                    n,(r,s)=lead(x)
                    if not r+s:
                        key,_=insert(td,y,rho)
                        if key!=-1:new.append(key)
                        break
                    key=(n,int(not r))
                    if key not in tb:
                        tb[key]=(x,y,r or s)
                        break
                    x0,y0,m=tb[key];v=(-m*(r or s))%3
                    x=x*x0**v;y=y*y0**v
        return new
    def signs(V):
        # Sign projection by x*bar x, ordinary projection by x/bar x.
        d={};e={}
        for P in V:
            J=P[0]
            insert(d,J*J.cc())
            insert(e,J*J.cc()**2)
        return sorted(d),sorted(e)
    return locals()

def trial(twist,t):
    ns=build(twist)
    F,a=ns['F'],ns['a']
    C=1+a**t
    basis,signs=ns['basis'],ns['signs']
    P,p=basis(C);N,n=basis(C.inv())
    print('twist',twist,'depth',t,'W lengths',len(p),len(n),'signs',signs(P),signs(N),'combined',signs(P+N),flush=True)
    if len(p)==len(n)==7 and len(signs(P+N)[0])==3:
        print('new',ns['mixed'](C,[P,N]),flush=True)
if __name__=="__main__":
    for tw in (0,-1):
        for t in (1,2,4,5):trial(tw,t)
