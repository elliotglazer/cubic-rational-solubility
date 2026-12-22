"""Finite checks for four.tex. No arithmetic duality or global existence claims."""
from itertools import product
from collections import Counter

def wild_orbits():
    vectors = set(product(range(7),repeat=4))
    counts = Counter()
    while vectors:
        x,h,y,k=vectors.pop()
        orbit=set()
        for a,b in product((1,2,4),repeat=2):
            c,d,e,f=(x*a%7,h*a*a%7,y*b%7,k*b*b%7)
            orbit.update({(c,d,e,f),(d,c,f,e)})
        vectors.difference_update(orbit)
        fixed=[(x,y) for x,h,y,k in orbit if x==h and y==k]
        assert len(fixed)==len(orbit)%2
        if fixed:
            u,v=fixed[0]
            counts["P" if u and v else "C" if u else "B" if v else "Q"]+=1
        else: counts["split"]+=len(orbit)
    assert (counts["Q"],counts["C"],counts["B"],counts["P"])==(1,6,6,36)
    assert counts["split"]+1+12*3+36*9==2401
    assert 2401==7+399*6==49+3*784
    print("Wild orbit counts (split weighted by degree)",dict(counts))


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
    N=2401
    for name,rows,i,delta,expected,rs,cts in cases:
        deg,k1,k2,kf,b0,b1=[sum(t[j] for t in rows) for j in range(6)]
        assert deg%2==0 and (k1-deg//2,kf-2*k1,b0-k1)==expected
        assert b0==b1 and k1-k2==delta
        w0,c0,a0=expected
        for r,ct in product(rs,cts):
            e=3-2*r-2*i-c0-ct
            z0=1-i-a0-e
            tp,tm=max(z0,0),max(-z0,0)
            x,y=15,0 if name.startswith('V8') else 9
            H=36-x+2*y-2*e+w0+tm-1-i
            w=(H+2)//3
            t0=3*w-H
            z=w+e+x-y
            u=72-x-y-z-w
            assert 3<=w<=14 and 17<=z<=27 and 12<=u<=27
            assert 0<=t0<=2 and tp+tm+t0<=8
            split=N-(deg+72*9)//2
            a=k1+split+6*x+5*y+3*z+4*w+5*u+tm+t0
            f=kf+2*split+11*(x+y)+7*(z+w)+10*u+ct+2*(tm+t0)
            b=b0+split+5*x+6*y+4*z+3*w+5*u+tp+t0
            assert (a-N-1,f-2*N-2,b-N-1)==(i,3-2*r,1)
            cnt+=1
            print(name,"r,ct",r,ct,"P",x,y,z,w,u,"inert",tp,tm,t0)
    print(cnt,"schedules, all four indices pass.")


if __name__=='__main__':
    wild_orbits()
    norms()
    for e in (3,9): conditions(e)
    budgets()
