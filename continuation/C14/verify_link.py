"""Independent tame checks of linking.md (8),(9) in both orientations."""
import tame as t
from fractions import Fraction
import random

def score(v):
    z,c,u,s,w=v[:5]
    D,E,C,S,H,T,L=[v[5+3*i:8+3*i] for i in range(7)]
    omega=L[2]/(z*L[1])
    psi=c*S[0]*D[0]*E[0]/(C[1]*C[2])
    val=(z*omega).cup(psi)
    if u.v:
        target=c*s*S[0] if abs(u.v)>abs(s.v) else c*L[0]
        val-=u.cup(target)
    return val

def run(n=250):
    random.seed(60)
    stats={}
    for p in (7,13,19,31,61,67,73):
        t.init(p)
        for j in range(n):
            u,s=t.random_site(j)
            if j%6==0:
                u=Fraction(p)**random.randint(1,8)*random.randint(1,p-1)
                s=Fraction(p)**(random.choice([1,-1])*random.randint(1,8))*random.randint(1,p-1)
            for k in range(3):
                try:out=t.pair(u,s,k)
                except ZeroDivisionError:continue
                if not out:continue
                names,f,fc,x,tt=out
                residual=(x+score(f)-score(fc))%3
                a,b=abs(f[2].v),abs(f[3].v)
                kind=('unit' if not a else 'unilateral' if not b else
                      'u smaller' if a>b else 's smaller' if b>a else 'tie')
                stats[kind]=stats.get(kind,0)+1
                assert not residual,(p,u,s,k,x,score(f),score(fc))
    print(stats,sum(stats.values()))

if __name__=='__main__':run()
