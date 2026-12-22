"""Check the local active tower of shift.tex by exact finite rings."""
from functools import lru_cache
from itertools import product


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


for e in (2,3):
    test_tower(e)

def test_unit_W():
    # W=Q3(zeta9)^+(i). Uniformizer pi^3=3 mod pi^5.
    # Exact small integer Gaussian coefficients throughout.
    def red(z,m):
        return complex(z.real % m,z.imag % m)
    def plus(a,b):
        return tuple(red(x+y,m) for x,y,m in zip(a,b,(9,9,3)))
    def mul(a,b):
        x,y,z=a
        u,v,w=b
        return red(x*u+3*(y*w+z*v),9),red(x*v+y*u+3*z*w,9),red(x*w+y*v+z*u,3)
    g9=[complex(x,y) for x in range(9) for y in range(9)]
    g3=[complex(x,y) for x in range(3) for y in range(3)]
    units=[a for a in product(g9,g9,g3) if red(a[0],3)]
    cubes={mul(a,mul(a,a)) for a in units}
    assert len(cubes)==72
    U=(2,0,0)
    readings={a for a in units if mul(a,plus(a,U)) in cubes}
    # Grade four from small roots with leading X/pi arbitrary in F9.
    extra={(red(1+3*z*z*z,9),0,0) for z in g3}
    covered={mul(a,b) for a,b in product(extra,cubes)}
    assert U in covered and readings <= covered
    assert len(covered)==9*len(cubes)
    print(f"W. 2: {len(units)} units, {len(cubes)} unit cubes, "
          f"{len(readings)} pairs of units all in the 9 Kummer classes, dimension 2.")

test_unit_W()
