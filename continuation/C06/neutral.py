"""Split, totally ramified local probes. Uses C27 arithmetic over F_3."""
from pathlib import Path
from random import Random
import sys
lib=Path(__file__).parent.parent/'C27'
sys.path.insert(0,str(lib))
def profile(e,coef):
    src=(lib/'seventh.py').read_text()
    src=src[:src.index('def conj')]
    src=src.replace('m=14','m='+str(e)).replace('MOD=3**18','MOD=3**21')
    src=src.replace('return F(*(w[i]-3*w[i+m] for i in range(m)))','''for k in range(2*m-1,m-1,-1):
            if w[k]:
                for i,t in enumerate(coef):w[k-m+i]-=3*t*w[k]
        return F(*w[:m])''')
    src=src.replace('x=F(*x[1:],-(x[0]//3))','''t=-(x[0]//3)
            x=F(*(x[i]+3*t*coef[i] for i in range(1,m)),t)''')
    src=src.replace('pi=a**d','''pi=a**d
b=sum(F(t)*a**i for i,t in enumerate(coef)).inv()
r=F(1)
for _ in range(10):r=r-(r*r-b)*(2*r).inv()
pi=pi*r
assert pi*pi==-F(3)''')
    ns={'coef':coef};exec(src,ns)
    F,a,pi,ze,row,span,over=[ns[k] for k in ('F','a','pi','zeta','row','span','over')]
    def root(x):
        if x.res()!=1:return None
        u=F(1)
        for _ in range(10):u=u-(u*u-x)*(2*u).inv()
        assert u*u==x
        return u
    def points(C):
        rng=Random(761)
        for Z in [F(1),F(-1),1+a,1-a,1+a*a,1-a*a]+[a**k for k in range(1,e//2+1)]:
            yield from point(C,F(1),Z)
        for _ in range(120):
            W=a**rng.choice([0,0,0,0,1,1,2])
            Z=sum(a**j*rng.randrange(3) for j in range(6))
            if Z.val()>4 or (W.val()>0 and Z.val()>0):continue
            yield from point(C,W,Z)
    def point(C,W,Z):
        disc=W**6-4*C*Z**3
        v=disc.val()
        if v>18 or v%2:return
        A=root(disc.div(v))
        if A is None:return
        J=(-W**3+A*a**(v//2))*F(2).inv()
        if not J.res():J=-W**3-J
        assert (J*(W**3+J)+C*Z**3).val()>65
        yield J,W,Z
    def basis(C):
        d={};out=[]
        for J,W,Z in points(C):
            n,b,_=row(d,J)
            if not b:continue
            out.append((J,W,Z))
            if len(d)==e//2+1:break
        return out,d
    def mixed(C,pairs):
        D,rho,alpha=over(F,a,C,e)
        V=[J for P in pairs for (J,W,Z) in P]
        T=span([D(x) for x in V],rho,9*e//2)
        piv=set(T)
        R=[]
        for sg,arr in zip((1,-1),pairs):
            for J,W,Z in arr:
                den=J+W**3
                x=D(W**3+ze**2*den)-pi*alpha**sg*W*Z
                n,t=x.val(),3*den.val()
                R.append(x.div(n)*D(den).div(t).inv()*rho**((n-t)%3))
        K={}
        for i,v in enumerate(V):
            n,b,f=row(K,v,[int(j==i) for j in range(len(V))])
            if b:continue
            h=D(1)
            for j,k in enumerate(f):
                if k:h=h*R[j]**(k if j<len(pairs[0]) else 3-k)
            row(T,h,[0]*len(V),rho,9*e//2)
        return sorted(set(T)-piv)
    return locals()
def check(e,coef,depths=None):
    ns=profile(e,coef)
    F,a,basis,span,mixed=[ns[k] for k in ('F','a','basis','span','mixed')]
    for t in depths or range(1,3*e//2):
        if t%3==0:continue
        C=1+a**t
        P,d=basis(C);N,h=basis(C.inv())
        V=span([x[0] for x in P+N])
        print('t',t,'dims',len(d),len(h),len(V),'pivots',sorted(V),end=' ',flush=True)
        if len(V)==len(d)==len(h)==e//2+1:
            print('extras',mixed(C,[P,N]),flush=True)
        else: print('',flush=True)
if __name__=='__main__':
    print('cyclotomic')
    check(6,[1,3,6,7,5,2])
    print('pure')
    check(6,[1,0,0,0,0,0])


def exact(profile_data,b,r,quiet=False):
    ns=profile_data
    F,a,pi,ze,beta,valcode,over,row,span=[ns['ns'][k] for k in ('F','a','pi','zeta','beta','valcode','over','row','span')]
    basis,mixed=ns['basis'],ns['mixed']
    assert pi==a**3
    k=(b-1).val()
    R=(r**3-1).div(k)*(b-1).div(k).inv()
    j=(1-R).val()
    assert j%3==0
    C=(1-R).div(j).inv()
    w=b.inv()
    T=R.div(3*(R.val()//3))*(C*b).inv()
    if not quiet:print('C',valcode(C),'w',valcode(w),'T',valcode(T))
    assert valcode(C)[0]==5
    pts0,W0=basis(T)
    if row(W0.copy(),C)[1]:return 'no companion'
    pts1,L=basis(C);pts2,L2=basis(C.inv())
    assert all(len(B)==4 for B in [W0,L,L2])
    assert sorted(L)==sorted(L2)==[5,7,8,9]
    D,rho,alpha=over(F,a,C,6)
    def rat(x,y):
        n=x.val();t=y.val()
        return x.div(n)*y.div(t).inv()*rho**((n-t)%3)
    def inv(q):return rat(q-ze*a**(j//3),ze*q-a**(j//3))
    k=inv(r*alpha)*inv(alpha)**2
    A=span([D(pt[0]) for pt in pts0+pts1],rho,27)
    allbase=span([D(a)]+[D(1+a**t) for t in (1,2,4,5,7,8,9)],rho,27)
    assert sorted(allbase)==[8,11,14,20,25,26,27]
    if len(A)!=5:print("unexpected dim",len(A))
    M=span([pt[0] for pt in pts2])
    n,h,f=row(M,w,[0]*4)
    assert h==0
    p=D(1)
    for j,k0 in enumerate(f):
        if not k0:continue
        J,W,Z=pts2[j];den=J+W**3
        x=D(W**3+ze**2*den)-pi*alpha**-1*W*Z
        p=p*rat(x,D(den))**(3-k0)
    def test(h,Q):
        return row(Q.copy(),h,[0]*8,rho,27)[:2]
    answer=[]
    for eps in (1,2):
        q=p*k**eps
        answer.append((test(q,allbase),test(q,A)))
    if not quiet:
        print('W0',sorted(W0),'res(W0+L)',sorted(A),'components',test(p,{}),test(k,{}))
        print('p+k and p-k in res(base) and res(W0+L)',answer)
        print('mixed',mixed(C,[pts1,pts2]))
    return answer
