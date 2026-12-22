"""Check F_5-affine orbit counts and reduced index schedules in small.tex."""
from itertools import product
from collections import Counter

def rot(v,a):
    # multiplicative cube root of unity w, with w^2+w+1=0
    x,y=v
    for _ in range(a): x,y=-y%5,(x-y)%5
    return x,y

def conj(v):return ((v[0]-v[1])%5,-v[1]%5)
def neg(v):return (-v[0]%5,-v[1]%5)

def orbits(mode):
    F=list(product(range(5),repeat=2))
    V=set(product(F,repeat=2))
    count=Counter()
    while V:
        x,y=V.pop()
        if mode=="U2":
            orbit={(rot(x,a),rot(y,a)) for a in range(3)}
            orbit|={(u,neg(v)) for u,v in orbit}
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


if __name__=='__main__':
    for m in ('U2','U3','tame'):orbits(m)
    budgets()
