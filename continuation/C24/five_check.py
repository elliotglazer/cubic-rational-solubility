"""Arithmetic checks for five.tex. No geometric or global claims are tested."""
from itertools import product
from collections import Counter


def orbits(cyclic):
    # Last coordinate is the cubic character or the trivial module.
    vectors = set(product(range(7), repeat=5))
    powers = [1, 2, 4]
    types = Counter()
    degrees = Counter()
    while vectors:
        v = vectors.pop()
        orbit = set()
        for a, b, c in product(range(3), range(3), range(3 if cyclic else 1)):
            x,y,h,k,z=(i*powers[j] % 7 for i,j in zip(v,(a,-a,b,-b,c)))
            orbit.add((x,y,h,k,z))
            orbit.add((y,x,k,h,z))
        vectors.difference_update(orbit)
        fixed = [(x,y,z) for x,h,y,k,z in orbit if x==h and y==k]
        assert len(orbit)%2 == bool(fixed)
        degrees[len(orbit)]+=1
        if fixed:
            x,y,z=fixed[0]
            label=("x" if x else "")+("y" if y else "")+("z" if cyclic and z else "")
            types[label or 'Q']+=1
            assert len(orbit)==3**len(label)
    if cyclic:assert types['Q']==1 and types['x']==6 and types['z']==2 and types['xyz']==72
    else:assert types['Q']==7 and types['x']==42 and types['y']==42
    assert sum(k*v for k,v in degrees.items())==7**5
    print("Cyclic" if cyclic else "Trivial","final coordinate, nonsplit orbits",dict(types))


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
    ]+([((1,0,2),3)] if f==1 else []):
        readings={w for w in units if mul(w,plus(w,U)) in cubes}
        # Nonunit factors contribute only torsion and grade four.
        extra={(1,3*z,0) for z in g3}
        covered={mul(w,d) for w,d in product(extra,cubes)}
        for w in readings|{U}:
            if w not in covered:
                covered |= {mul(x,y) for x,y in product(covered,(w,mul(w,w)))}
        print('f',f,'unit',U,len(covered)//len(cubes),'classes')
        assert len(covered)==len(cubes)*3**expected


def budgets():
    # degree,k1,k2,kF,aux0,aux1
    cubp=(3,1,2,2,1,2)
    cubm=(3,1,1,3,1,1)
    cubpd=(3,1,2,2,2,1)
    cubmd=(3,1,1,3,1,2)
    nmp=(1,1,0,2,2,2)
    nmm=(1,1,1,1,2,2)
    vp=(1,1,0,4,2,0)
    vm=(1,2,1,1,1,2)
    cp=(3,3,2,4,2,2)
    w2=(2,2,2,3,2,1)
    w4=(2,2,1,4,2,2)
    z2=(6,3,2,5,2,3)
    z4=(6,2,3,6,3,2)
    profiles=[
        ("negative", [nmp,nmm],144,-1, 1,(1,-1,2),range(3),[0]),
        ("nonunit", [cubpd,cubmd],144,-1,-1,(-1,1,1),range(2),[0]),
        ("V8-1", [vp,vm,cubp,cubm],144,1,1,(1,0,0),[0],[0,6]),
        ("V8-5", [vp,vm,cubp,cubm]+[cp]*4,144,1,5,(7,-8,-4),[0],[0,6]),
        ("D2", [w2]*7+[cubp]*4+[z2]*3,84,-1,-1,(5,-10,-3),range(2),[0]),
        ("D4", [w4]*7+[cubp]*4+[z4]*4,84,-1,-1,(1,8,4),range(2),[0]),
        ("D1-equal or inactive", [],84,0,0,(0,0,0),range(2),[0]),
        ("D1-active", [],84,2,0,(0,0,0),range(2),[0])]
    N=7**5
    case_count=0
    for name,rows,M,i,delta,expected,rfs,cts in profiles:
        deg,k1,k2,kf,b0,b1=[sum(t[j] for t in rows) for j in range(6)]
        assert (k1-deg//2,kf-2*k1,b0-k1)==expected, (name,k1,k2,kf,b0,b1)
        assert k1-k2==delta and b0==b1
        for rf,ct in product(rfs,cts):
            w0,c0,a0=expected
            e=3-2*rf-2*i-c0-ct
            z=1-i-a0-e
            tp,tm=max(z,0),max(-z,0)
            A,t0=divmod(1+i-w0-e+M//2-tm,3)
            B,P=A+e,M-2*A-e
            assert min(A,B,P)>=4
            assert tp+tm+t0<=14
            e0=27 if M==144 else 3
            ss=N-(e0*M+deg)//2
            q=(e0-1)//2
            a=k1+ss+(q+2)*A+(q+1)*B+q*P+tm+t0
            f=kf+2*ss+(e0+2)*(A+B)+(e0-1)*P+ct+2*(tm+t0)
            g=b0+ss+(q+1)*A+(q+2)*B+q*P+tp+t0
            assert (a-N-1,f-2*N-2,g-N-1)==(i,3-2*rf,1)
            print(name,'rF,ct',rf,ct,'filler counts',A,B,P,'inert',tp,tm,t0)
            case_count+=1
    assert 7**5==7+6*2800 and (7**5-7)//3==5600
    assert 5*2800+7**5-7*2800>=2800 and 5*2800-7**5+7*2800>=2800
    print(case_count,"wild schedules checked, plus valuation-one margins.")


if __name__=='__main__':
    for flag in (False,True): orbits(flag)
    for f in (1,2): units(f)
    budgets()
