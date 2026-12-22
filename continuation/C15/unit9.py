"""Fixed witnesses for the scalar Kummer spaces over Q3(zeta9) times the unramified cubic."""
import itertools
import random

# ring=(Z/27)[a,pi]/(a^3-a-1,pi^6+6pi^4+9pi^2+3).
# Element x stored 18 coefficients x[3*j+k] on pi^j a^k.
zero=(0,)*18
unit=(1,)+(0,)*17
pi=(0,0,0,1)+(0,)*14

def plus(x,y):
    return tuple((a+b)%27 for a,b in zip(x,y))


def scale(x,n):
    return tuple((a*n)%27 for a in x)


def conjugate(x):
    return tuple(((-1)**(i//3)*a)%27 for i,a in enumerate(x))


def mul(x,y):
    z=[0]*35
    for i,a in enumerate(x):
        if not a:continue
        for j,b in enumerate(y):
            if not b:continue
            k=i+j
            z[k]+=a*b
            if i%3+j%3>=3:
                z[k]-=a*b
                z[k-3]+=a*b
                z[k-2]+=a*b
    for k in range(32,17,-1):
        a=z[k]
        z[k-18]-=3*a
        z[k-12]-=9*a
        z[k-6]-=6*a
    return tuple(a%27 for a in z[:18])


def power(x,n):
    a=unit
    while n:
        if n&1:a=mul(a,x)
        x=mul(x,x)
        n//=2
    return a


def inv(x):
    return power(x,26*3**4-1)


def residue(x):
    return tuple(a%3 for a in x[:3])


def lift(a):
    return tuple(a)+(0,)*15


def div(x):
    assert residue(x)==(0,0,0)
    q=[-a//3 for a in x[:3]]
    y=list(x[3:])+q
    for j in range(3):
        y[3+j]+=9*q[j]
        y[9+j]+=6*q[j]
    v=tuple(a%27 for a in y)
    assert mul(v,pi)==x
    return v


def split(x):
    v=0
    while not any(residue(x)) and v<10:
        x=div(x)
        v+=1
    return v,x


def leading(x,d):
    for _ in range(d):x=div(x)
    return residue(x)


res=list(itertools.product(range(3),repeat=3))
squares={residue(mul(lift(a),lift(a))):lift(a) for a in res[1:]}
canon={a:inv(power(lift(a),27)) for a in res[1:]}
digits=[None]
for j in range(1,10):
    table={}
    for r in res:
        g=unit
        for k,c in enumerate(r):
            mon=lift([int(i==k) for i in range(3)])
            g=mul(g,power(plus(unit,mul(power(pi,j if j not in (3,6) else j//3),mon)),c))
        if j in (3,6):g=power(g,3)
        d=leading(plus(g,scale(unit,-1)),j)
        table[d]=inv(g)
    assert len(table)==27
    digits.append(table)


def cl(x):
    assert any(residue(x))
    y=mul(x,canon[residue(x)])
    out=[]
    for j in range(1,10):
        r=leading(plus(y,scale(unit,-1)),j)
        if j not in (3,6):
            if j==9:out.append(r[2])  # trace of 1,a zero, trace a^2 nonzero.
            else:out.extend(r)
        y=mul(y,digits[j][r])
    return tuple(out)


def sub(a,b):
    return tuple((x-y)%3 for x,y in zip(a,b))


def rank(M):
    B={}
    for x in M:
        for i in range(len(x)):
            if not x[i]:continue
            if i not in B:
                B[i]=tuple(u*x[i]%3 for u in x)
                break
            x=tuple((a-x[i]*b)%3 for a,b in zip(x,B[i]))
    return list(B.values())


def root(x):
    v,x=split(x)
    if v>6 or v%2 or residue(x) not in squares:return None
    y=squares[residue(x)]
    for _ in range(5):
        y=scale(plus(y,mul(x,inv(y))),14)
    assert split(plus(mul(y,y),scale(x,-1)))[0]>=10
    return mul(power(pi,v//2),y)


def point(C,z):
    # Discriminant for z^3=C u(u-1).
    D=plus(unit,mul(scale(power(z,3),4),inv(C)))
    r=root(D)
    if r is None:return None
    u=scale(plus(unit,r),14)
    if not any(residue(u)):u=plus(unit,scale(u,-1))
    assert any(residue(u))
    assert split(plus(mul(C,mul(u,plus(u,scale(unit,-1)))),scale(power(z,3),-1)))[0]>=10
    return u


def space(C,seed=1):
    assert conjugate(C)==C
    full=[cl(C)]
    anti=[]
    rng=random.Random(seed)
    for j in range(180):
        z=tuple(rng.randrange(27) for i in zero)
        if j%4==0:z=plus(scale(unit,-1),mul(z,power(pi,2)))
        if j%4==1:z=mul(z,pi)
        u=point(C,z)
        if u is None:continue
        v=cl(u)
        anti.append(sub(v,cl(conjugate(u))))
        full=rank(full+[v])
        if len(full)==10:return rank(anti),full
    raise AssertionError(('rank',len(full)))


def make_C(j,r=1):
    return plus(unit,scale(power(pi,j),r))


def certificate(epsilon):
    assert epsilon in (1,-1)
    C=make_C(4)
    if epsilon==-1:C=inv(C)
    a=lift((0,1,0))
    r=lift((0,0,1))
    b=plus(a,scale(r,2))
    Z=[mul(r,pi),mul(a,pi),scale(unit,2) if epsilon==1 else pi,
       a,mul(a,plus(unit,pi)),b]
    Z.extend(mul(power(pi,2),w) for w in [r,a,unit])
    U=[C]+[point(C,z) for z in Z]
    full=[cl(u) for u in U]
    anti=[sub(cl(u),cl(conjugate(u))) for u in U]
    print("epsilon",epsilon)
    for i,(v,m) in enumerate(zip(full,anti)):
        print(i,''.join(map(str,v)),''.join(map(str,m)))
    assert len(rank(full))==10
    assert len(rank(anti))==(3 if epsilon==1 else 4)
    return anti


if __name__=='__main__':
    rng=random.Random(3141)
    for _ in range(10):
        x,y=[plus(unit,mul(tuple(rng.randrange(27) for _ in zero),pi)) for _ in range(2)]
        assert cl(mul(x,y))==tuple((a+b)%3 for a,b in zip(cl(x),cl(y)))
        assert not any(cl(power(x,3)))
        assert mul(x,inv(x))==unit
    A=certificate(+1)
    B=certificate(-1)
    assert len(rank(A+B))==4
    assert len(rank(A+[B[1]]))==4
    print("D(+) contained in D(-), codimension 1; z=pi*a^2 detects the quotient.")
