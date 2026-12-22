"""Finite checks for bounded.tex. Run with Python 3, standard library only.

The source, TeX log and the seven input manuscripts are checked when
available. None of those files is necessary to run the arithmetic replay.
The tests do not establish global duality, prime distribution or parity.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path

def rot(v,a):
    # multiplicative cube root of unity w, with w^2+w+1=0
    x,y=v
    for _ in range(a): x,y=-y%5,(x-y)%5
    return x,y

def conj(v):return ((v[0]-v[1])%5,-v[1]%5)
def field_neg(v):return (-v[0]%5,-v[1]%5)

def orbits(mode):
    F=list(product(range(5),repeat=2))
    V=set(product(F,repeat=2))
    count=Counter()
    while V:
        x,y=V.pop()
        if mode=="U2":
            orbit={(rot(x,a),rot(y,a)) for a in range(3)}
            orbit|={(u,field_neg(v)) for u,v in orbit}
        elif mode=="U3":
            orbit={(rot(x,a),rot(y,b)) for a,b in product(range(3),repeat=2)}
            orbit|={(conj(u),conj(v)) for u,v in orbit}
        else:orbit={(x,rot(y,a)) for a in range(3)}
        count[len(orbit)]+=1
        V.difference_update(orbit)
    assert sum(m*k for m,k in count.items())==625
    if mode=="U2":assert count=={1:1,3:8,6:100}
    if mode=="U3":assert count[1]==1 and count[3]==8 and count[9]==16
    if mode=="tame":assert count=={1:25,3:200}
    print(mode,dict(count))

def test_tower(e):
    # Basis 1,pi,...,pi^(e-1) modulo 9. The first cube-invisible
    # depths are 3 for e=2 and 5 for e=3, both strictly below 2e.
    elements = list(product(range(9), repeat=e))
    one = (1,) + (0,)*(e-1)
    zero = (0,)*e
    pi = (0, 1)+(0,)*(e-2)
    units = [x for x in elements if x[0] % 3]
    @lru_cache(None)
    def mul(a,b):
        c=[0]*(2*e-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                c[i+j]+=x*y
        for h in range(2*e-2,e-1,-1):
            c[h-e]+=3*c[h]
            if e==3:
                c[h-1]-=3*c[h]
        return tuple(x%9 for x in c[:e])
    def add(x,y):
        return tuple((a+b)%9 for a,b in zip(x,y))
    def power(a,n):
        if n==0:
            return one
        half=power(mul(a,a),n//2)
        return mul(half,a) if n%2 else half
    @lru_cache(None)
    def inv(x):
        v=power(x,len(units)-1)
        assert mul(v,x)==one
        return v
    def div(x,y):
        return mul(x, inv(y))
    cube={power(x,3) for x in elements}
    uc={power(x,3) for x in units}
    assert len(units)==len(uc)*3**e
    assert power(pi,e)==(3,0) if e==2 else power(pi,e)==(3,0,6)
    def test(name,v,T,expected):
        # Scalar pi^v*T. For u=Y/scalar, u(1+u)=X^3/scalar^2.
        # Small u are parameterized by pi^(3-2v)*x^3/T^2.
        # Also 1/u satisfies a small-root equation in the pole case.
        R=div(power(pi,3 if not v else v),power(T,2))
        taken={(0,one),(v,T),((-v)%3,inv(T))}
        for c in cube:
            a=mul(c,R)
            u=zero
            for _ in range(2*e):
                u=div(a,add(one,u))
            assert mul(u,add(one,u))==a
            z=add(one,u)
            taken.add(((-v)%3,inv(mul(T,z))))
            taken.add((v,mul(T,z)))
            taken.add((0,z))
        if v==0:
            for u in units:
                if mul(mul(T,T),mul(u,add(one,u))) in uc:
                    taken.add((0,mul(T,u)))
        covered={(m,mul(t,c)) for m,t in taken for c in uc}
        assert all(((m+n)%3,mul(x,y)) in covered
                   for m,x in taken for n,y in taken)
        dim_size=len(covered)//len(uc)
        assert dim_size == 3**expected, (e,name,dim_size)
        print(f"e={e}. {name}: {len(elements)} residues, {len(uc)} unit cubes, "
              f"{dim_size} Kummer classes, dimension {expected}.")
    if e==2:
        test('9',1,one,2)
        test('1/9',2,one,2)
        test('6/9',1,add(one,one),2)
        test('54',0,add(one,one),1)
    else:
        six=div(add(one,one),(1,0,8))
        test('pi',1,one,3)
        test('6*pi',1,six,3)
        test('6/pi',2,six,2)
        test('1',0,one,2)
        test('6',0,six,2)


def units(f):
    # Mod pi^5, pi^3=3, over C or C_1 with optional unramified factor.
    def red(z,m):
        return complex(z.real % m,z.imag % m)
    def plus(a,b):
        return tuple(red(x+y,m) for x,y,m in zip(a,b,(9,9,3)))
    def mul(a,b):
        x,y,z=a
        u,v,w=b
        return red(x*u+3*(y*w+z*v),9),red(x*v+y*u+3*z*w,9),red(x*w+y*v+z*u,3)
    g9=[complex(x,y) for x in range(9) for y in range(9 if f==2 else 1)]
    g3=[complex(x,y) for x in range(3) for y in range(3 if f==2 else 1)]
    units=[a for a in product(g9,g9,g3) if red(a[0],3)]
    cubes={mul(a,mul(a,a)) for a in units}
    assert len(cubes)==(6 if f==1 else 72)
    for U,expected in [
        ((1,0,0), f+1), ((2,0,0),f), ((4,0,0),1 if f==1 else 3),
    ]+([((1,0,1),2), ((1,0,2),3)] if f==1 else []):
        readings={w for w in units if mul(w,plus(w,U)) in cubes}
        # Nonunit factors contribute only torsion and grade four.
        extra={(1,3*z,0) for z in g3}
        covered={mul(w,d) for w,d in product(extra,cubes)}
        for w in readings|{U}:
            if w not in covered:
                covered |= {mul(x,y) for x,y in product(covered,(w,mul(w,w)))}
        print('f',f,'unit',U,len(covered)//len(cubes),'classes')
        assert len(covered)==len(cubes)*3**expected


def determinant(A):
    # Bareiss elimination for multiplication in the integral power basis
    A=[list(r) for r in A]
    old=1
    for h in range(len(A)-1):
        new=A[h][h]
        assert new
        for i,j in product(range(h+1,len(A)),repeat=2):
            t=A[i][j]*new-A[i][h]*A[h][j]
            assert t%old==0
            A[i][j]=t//old
        old=new
    return A[-1][-1]


def norms():
    # f=X^9+3X^3-3 mod 9 suffices. Use quotient Z[X]/(X^9+3X^3-3).
    def poly(j):
        if j<9: return tuple(int(j==i) for i in range(9))
        return tuple(3*x-3*y for x,y in zip(poly(j-9),poly(j-6)))
    results=[]
    for j in range(1,15):
        M=[[int(i==l)+poly(j+i)[l] for l in range(9)] for i in range(9)]
        results.append(determinant(M)%9)
    assert results==[7,4]+[1]*12
    print("Degree-nine unit norms mod 9",results)


def conditions(e):
    # Orders O/(pi^5), O/(pi^14), with pi^e=3-3pi^(e/3) respectively.
    q=(e+1)//2
    cutoff=e+q
    mods=(9,)*q+(3,)*(e-q)
    def plus(a,b):return tuple((x+y)%m for x,y,m in zip(a,b,mods))
    def neg(a):return tuple((-x)%m for x,m in zip(a,mods))
    def mul(a,b):
        r=[0]*(2*e-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): r[i+j]+=x*y
        for h in range(2*e-2,e-1,-1):
            r[h-e]+=3*r[h]
            r[h-e+e//3]-=3*r[h]
        return tuple(x%m for x,m in zip(r,mods))
    one=(1,)+(0,)*(e-1)
    pi=(0,1)+(0,)*(e-2)
    zero=(0,)*e
    def power(a,n):
        x=one
        while n:
            if n&1:x=mul(x,a)
            a=mul(a,a)
            n//=2
        return x
    def inv(a):
        t=power(a,26)
        assert mul(a,t)==one
        return t
    def grade(a):
        r=plus(a,neg(one))
        return min([i+(e if x%3==0 else 0) for i,x in enumerate(r) if x]+[cutoff])
    def theta(a):
        assert e==9 and a[0]%3==1
        return (a[1]+a[2]+a[1]*a[1])%3
    def depths(readings):
        basis={}
        for a in [power(plus(one,power(pi,j)),3) for j in range(1,q)] + list(readings):
            assert a[0]%3==1
            for d,b in sorted(basis.items()):
                if grade(a)==d:
                    u=mul(a,b)
                    a=u if grade(u)>d else mul(u,b)
                    assert grade(a)>d
            if grade(a)<cutoff:basis[grade(a)]=a
        return sorted(d for d in basis if d%3)
    def small(u):
        w=zero
        for _ in range(cutoff):w=plus(u,neg(mul(w,w)))
        assert mul(w,plus(one,w))==u
        return plus(one,w)
    cubes={power((0,)+s+(0,)*(e-q),3) for s in product(range(3),repeat=q-1)}
    assert len(cubes)==3**(q-1)
    def all_nonunit(T):
        rows={T}
        for c in cubes:
            r=one
            u=mul(T,c)
            for _ in range(q+1):r=plus(one,mul(u,mul(r,r)))
            assert plus(one,mul(u,mul(r,r)))==r
            rows.add(r)
            rows.add(small(mul(c,inv(mul(T,T)))))
        return rows
    if e==3:
        v=plus(plus(one,neg(pi)),neg(mul(pi,pi)))
        for a,expected in [(1,[1]),(2,[1,4])]:
            T=inv(v) if a==1 else v
            rows=all_nonunit(T)
            assert depths(rows)==expected
            print("B unit representing",3**a,"depths",depths(rows))
    if e==9:
        v=plus(plus(one,neg(pi)),neg(mul(pi,pi)))
        V=mul(pi,v)
        assert (1+theta(v))%3==0
        gen1=[small(mul(V,power(pi,j-1))) for j in (1,4,7,10,13)]
        gen2=[small(mul(mul(V,V),power(pi,j-2))) for j in (2,5,8,11)]
        assert depths(gen1)==[1,4,7,10,13]
        assert depths(gen2)==[2,5,8,11]
        assert {theta(a) for a in gen1}=={0}
        assert theta(gen2[0])
        print("P nonunit parameters, theta values",[theta(a) for a in gen1],[theta(a) for a in gen2])
        U=plus(one,power(pi,5))
        for T,expected in [(U,[5,8,13]),(inv(U),[5,8,11,13])]:
            rows=all_nonunit(T)
            assert depths(rows)==expected
            assert {theta(a) for a in rows}=={0}
            print("P unit parameters, generated depths",depths(rows))
        assert depths([plus(one,power(pi,j)) for j in range(7,14)])==[7,8,10,11,13]


def budgets():
    # degree,k1,k2,kF,inverse 0,inverse 1
    Qneg=[(1,1,0,2,2,2),(1,1,1,1,2,2)]
    Q2=[(1,1,0,4,2,0),(1,2,1,1,1,2)]
    C2=[(3,1,2,2,1,2),(3,1,1,3,1,1)]
    CD=[(3,1,2,2,2,1),(3,1,1,3,1,2)]
    B=(3,2,1,2,1,1)
    W2=(2,2,2,3,2,1)
    Z2=(6,3,2,5,2,3)
    W4=(2,2,1,4,2,2)
    cases=[
        ("negative",Qneg,-1,1,(1,-1,2),range(3),[0]),
        ("nonunit",CD,-1,-1,(-1,1,1),range(2),[0]),
        ("V8-1",Q2+C2,1,1,(1,0,0),[0],[0,6]),
        ("V8-5",Q2+C2+[B]*4,1,5,(3,-8,-4),[0],[0,6]),
        ("D2",[W2,Z2],-1,1,(1,-2,-1),range(2),[0]),
        ("D4",[W4],-1,1,(1,0,0),range(2),[0]),
        ("D1",[],0,0,(0,0,0),range(2),[0]),
        ("D1-active",[],2,0,(0,0,0),range(2),[0])]
    cnt=0
    N=625
    for name,rows,i,delta,expected,rs,cts in cases:
        deg,k1,k2,kf,b0,b1=[sum(t[j] for t in rows) for j in range(6)]
        assert deg%2==0 and (k1-deg//2,kf-2*k1,b0-k1)==expected
        assert b0==b1 and k1-k2==delta
        w0,c0,a0=expected
        for r,ct in product(rs,cts):
            e=3-2*r-2*i-c0-ct
            z0=1-i-a0-e
            tp,tm=max(z0,0),max(-z0,0)
            x,y=(3,0) if name.startswith('V8') else (8,6)
            H=16-x+2*y-2*e+w0+tm-1-i
            w=(H+2)//3
            t0=3*w-H
            z=w+e+x-y
            u=32-x-y-z-w
            if name.startswith('V8'):
                assert 1<=w<=8 and 6<=z<=13 and 15<=u<=17 and 1<=tp+tm+t0<=7
            else:
                assert 4<=w<=8 and 7<=z<=13 and 0<=u<=3 and 1<=tp+tm+t0<=6
            assert 0<=t0<=2 and tp+tm+t0<=8
            split=N-(deg+32*9)//2
            a=k1+split+6*x+5*y+3*z+4*w+5*u+tm+t0
            f=kf+2*split+11*(x+y)+7*(z+w)+10*u+ct+2*(tm+t0)
            b=b0+split+5*x+6*y+4*z+3*w+5*u+tp+t0
            assert (a-N-1,f-2*N-2,b-N-1)==(i,3-2*r,1)
            cnt+=1
            print(name,"r,ct",r,ct,"P",x,y,z,w,u,"inert",tp,tm,t0)
    print(cnt,"schedules, all four indices pass.")




# Permutation characters for the degree-9 and degree-3 fields over K.
# (u,v,c,s) acts on roots by translation, common inversion, exchange
elements=list(product(range(3), range(3), range(2), range(2)))

def mul(g,h):
    u,v,c,s=g
    x,y,b,t=h
    if s:
        x,y=y,x
    return (u+(-1)**c*x)%3,(v+(-1)**c*y)%3,c^b,s^t

def cosets(H):
    return {frozenset(mul(g,h) for h in H) for g in elements}

def perm(H):
    Z=cosets(H)
    assert all(len(z)==len(H) for z in Z)
    assert len(Z)*len(H)==36
    return [sum(frozenset(mul(g,y) for y in z)==z for z in Z) for g in elements]

def character(criterion):
    return perm([g for g in elements if criterion(*g)])

m=character(lambda x,y,c,s: not x and not s)
k=character(lambda x,y,c,s: not s)
p9=character(lambda x,y,c,s: not x and not y)
pos=character(lambda x,y,c,s: (x+y)%3==0)
neg=character(lambda x,y,c,s: (x-y)%3==0)
def parity_fields():
    relative=[a-b for a,b in zip(m,k)]
    assert all(a==b-c-d+1 for a,b,c,d in zip(relative,p9,pos,neg))
    assert sum(x*x for x in relative)==36
    assert (m[0],k[0],p9[0],pos[0],neg[0])==(6,2,9,3,3)
    # Each lift of ct giving an involution has a translation along (1,1).
    for x in range(3):
        j=elements.index((x,x,1,1))
        assert (m[j],k[j],p9[j],pos[j],neg[j])==(0,0,3,1,3)
    assert 6*625==3750 and 9*625==5625
    assert 6*5*2*3==180
    for x in (1,625):
        assert (3*x,9*x) in ((3,9),(1875,5625))
    print("Permutation identity on all 36 elements, degrees and real places verified.")


def valuation_one():
    # degree, split indicator, k1 = k2, kF, k' for the relevant b
    P0=(6,1,4,8,4)
    P1=(12,1,7,14,7)
    common=7*[P0]+100*[P1]
    Q=(1,0,1,3,2)
    C2=(2,0,2,4,2)
    W2=(6,0,3,7,2)
    W1=(6,0,3,7,3)
    Cpi=(3,0,3,5,2)
    Cunit=(3,0,2,4,2)
    profiles=[
      ('A11.3 r=0 or A11.5',[Q,Q,W2],0,0,0),
      ('A11.3 r=1',[C2,W1],0,1,1),
      ('A11.4',[C2,Cpi,Cunit],2,0,0)]
    for name,small,i,r,extra in profiles:
        degree,l,a,f,b=map(sum,zip(*(small+common)))
        assert degree==1250
        h=626+l
        assert (a-h,f-2*h,b+extra-h)==(i,3-2*r,1)
        print(name,'k1-h=k2-h, kF-2h, aux-h',a-h,f-2*h,b+extra-h)


def margins():
    assert 625==25+3*200 and 625==1+3*8+6*100
    assert 1000+100<=1250 and 500+125<=625 and 2*308<=625
    assert 150+30<=200
    assert min(1000-700-24,500+625-724,500-625+724)>100
    assert 2*2+6*4+3+7+6+8==52
    assert min(150-52-32,308-150-52-30,8*4+6*5)>=60
    assert max(2*(2*5-3+2),6+2)<30
    # Worst two-auxiliary multiplier and two union bounds of S3 / I4.
    inflation=1+Fraction(1,3**20)
    assert inflation*(1-Fraction(136,243)+Fraction(1,2)+Fraction(2,3**6))<1
    for r in range(3):
        line=Fraction(3**r,2)+Fraction(2,3**30)
        excess=line/Fraction(3**(r+1)-1,2)
        estimate=(Fraction(1,6)+excess+Fraction(2,3**30)
            +Fraction(129*3**r,3**30)+Fraction(81*3**(r*r),3**30)
            +Fraction(1,2*3**30))
        assert inflation*estimate<1
    print("Margins and conditioned incidence inequalities verified.")


def manuscript():
    folder=Path(__file__).resolve().parent
    entries={"wild":"204f120fb5a8","additive":"d9a3e043675f","degrees":"d9d7eb4cd7df",
             "elliptic-input":"c0a327609120","rank-input":"9908eabe0b7f",
             "rational":"578be73e6483","inverse":"83614b9f8322"}
    for key,digest in entries.items():
        files=(folder/(key+'.tex'),folder.parent/'C09'/(key+'.tex'))
        file=next((f for f in files if f.is_file()),None)
        if file is not None:
            assert sha256(file.read_bytes()).hexdigest().startswith(digest),file
            print('Verified',file.name,digest)
    log=folder/'bounded.log'
    if log.exists():
        data=log.read_text()
        assert 'Output written' in data
        assert not any(word in data for word in ('Overfull','Underfull','Warning','undefined'))
        print(next(line for line in data.splitlines() if 'Output written' in line))
    for suffix in ('.tex','.pdf'):
        file=folder/('bounded'+suffix)
        if file.is_file():
            if suffix=='.tex':
                source=file.read_text()
                assert all(x in source for x in entries.values())
                assert all(x in source for x in ('3750','5625','1875','180'))
            print('SHA256',file.name,sha256(file.read_bytes()).hexdigest())


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run with assertions enabled.")
    for mode in ('U2','U3','tame'):orbits(mode)
    for e in (2,3):test_tower(e)
    for f in (1,2):units(f)
    norms()
    for e in (3,9):conditions(e)
    valuation_one()
    budgets()
    margins()
    parity_fields()
    manuscript()
    print("Finite checks passed.")
