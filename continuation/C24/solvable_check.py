"""Finite sanity checks for solvable.tex, 22 December 2026.
No global geometry, field existence or Selmer theory is tested here.
"""
from collections import Counter
from itertools import product


def orbits():
    # Check every orbit at r=1 for the n != 1 wild group.
    # The initial z-coordinate in F7 is fixed and contributes factor 7.
    Q = 7
    vectors = set(product(range(Q), repeat=6))
    omega = (1, 2, 4)
    nonsplit = Counter()
    lengths = Counter()
    while vectors:
        z = vectors.pop()
        orb = set()
        for a, b, t in product(range(3), repeat=3):
            powers = a, -a, b, -b, a+t, -a+t
            x, y, h, k, v, w = (z[i]*omega[powers[i] % 3] % Q for i in range(6))
            orb.add((x, y, h, k, v, w))
            orb.add((y, x, k, h, w, v))
        assert z in orb
        vectors.difference_update(orb)
        lengths[len(orb)] += 7
        fixed = [z for z in orb if z[0] == z[1] and z[2] == z[3] and z[4] == z[5]]
        if fixed:
            assert len(orb) % 2
            x, _, y, _, v, _ = fixed[0]
            if y and v:
                assert len(orb) == 27 and len(fixed) == 3
                nonsplit["Kcirc"] += 7
            elif x and not y and not v:
                assert len(orb) == 3 and len(fixed) == 1
                nonsplit["Cu"] += 7
            elif x or y or v:
                assert len(orb) in (3, 9)
                nonsplit["other"] += 7
            else:
                assert len(orb) == 1
                nonsplit["rational"] += 7
        else:
            assert len(orb) % 2 == 0
    assert nonsplit["Kcirc"] == 7*Q*(Q-1)**2//3
    assert nonsplit["Cu"] == 7*(Q-1)
    assert nonsplit["rational"] == 7
    assert sum(i*n for i,n in lengths.items()) == 7**7
    print("Wild group r=1. Orbit counts", dict(sorted(lengths.items())))
    print("Nonsplit by distinguished subfield", dict(nonsplit))


def cubics():
    # O/(pi^6) = O/(9), pi^3=3u for u=1,4,-2.
    # All three give the same ring, unit cubes detected modulo pi^5.
    elements = list(product(range(9), repeat=3))
    units = [w for w in elements if w[0] % 3]
    for u in (1, 4, -2):
        def mul(a,b):
            x,y,z = a
            r,s,t = b
            return ((x*r+3*u*(y*t+z*s)) % 9,
                    (y*r+x*s+3*u*z*t) % 9,
                    (z*r+y*s+x*t) % 9)
        def cube(a):
            return mul(mul(a,a),a)
        cubes = {cube(x) for x in units}
        assert len(units) == 27*len(cubes)
        # Nonunit readings have depths >=3 after torsion. Compute all unit pairs.
        deep = {(1+3*i,3*j,3*k) for i,j,k in product(range(3), repeat=3)}
        assert len({mul(x,b) for x,b in product(deep,cubes)}) == 3*len(cubes)
        sizes = []
        for T in (1,2,4):
            reached = set()
            for Y in units:
                Yp = ((Y[0]+T) % 9,Y[1],Y[2])
                if mul(Y,Yp) in cubes:
                    reached.add(Y)
            # The torus generators and the Y(Y+T)=pi^3 small root.
            reached.update({(1,0,0),(T,0,0),((T+3*u*pow(T,-1,9)) % 9,0,0)})
            span = set(cubes)
            for Y in reached:
                if Y not in span:
                    span |= {mul(x,z) for x,z in product(span,(Y,mul(Y,Y)))}
            assert deep.issubset(span)
            sizes.append(len(span)//len(cubes))
        assert sizes == [9,3,3]
        print(f"Cubic pi^3=3u, u={u}. Unit parameters 1,2,4 give sizes {sizes}.")


def profiles():
    # Fields represented by degree, K1,K2,KF,aux0,aux1. Split fields
    # have no effect on the quantities checked here.
    cup=(3,1,2,2,2,1)
    cum=(3,1,1,3,1,2)
    cn4=(3,1,2,2,1,1)
    q2m=(1,2,1,1,1,1)
    w2=(2,2,2,3,3,3)
    w4=(2,2,1,4,3,3)
    qmp=(1,1,0,2,2,2)
    qmm=(1,1,1,1,2,2)
    data=[
        ("n<0", -1, 3, [qmp,qmm]*3, range(3), [0]),
        ("n>=4,1 mod 3", -1, -1, [cup,cum], range(2), [0]),
        ("n>=5,2 mod 3", -1, 1, [cup,cum,q2m,q2m], range(2), [0]),
        ("n=2,m2=1", 1, 1, [cup,cum]+[q2m]*2, [0], [0,6]),
        ("n=2,m2=5", 1, 5, [cup,cum]+[q2m]*6, [0], [0,6]),
        ("n>=6,D=2", -1, -1, [cup,cum]+[w2]*7, range(2), [0]),
        ("n>=6,D=4", -1, -1, [cn4]*8+[w4]*7, range(2), [0]),
        ("n>=6,D=1,eq or inact", 0, 0, [], range(2), [0]),
        ("n>=6,D=1,act", 2, 0, [], range(2), [0]),
    ]
    for j in range(5):
        r,m=3**j,3**(j+1)
        Q=7**r
        N=7*Q**6
        M=14*Q*(Q-1)**2//3
        assert (Q-1)%m == (N-7)%m == (N-7)%6 == M%2 == 0
        trials=0
        max_plus=max_minus=max_zero=0
        for name,i,delta,rows,rfs,cs in data:
            for rf,ct in product(rfs,cs):
                degree,k1,k2,kf,aa,bb=(sum(t[i] for t in rows) for i in range(6))
                assert degree%2==0 and k1-k2==delta and aa==bb
                w0,c0,a0=k1-degree//2,kf-2*k1+ct,aa-k1
                e=3-2*rf-2*i-c0
                z=1-i-a0-e
                tp,tm=max(z,0),max(-z,0)
                A,t0=divmod(1+i-w0-e+M//2-tm,3)
                B,P=A+e,M-2*A-e
                max_plus=max(max_plus,tp)
                max_minus=max(max_minus,tm)
                max_zero=max(max_zero,t0)
                assert min(A,B,P) >= 12
                # Add neutral terms for all remaining sign-split places.
                ss=N-(27*M+degree)//2
                assert ss >= 0
                adj1=k1+ss+15*A+14*B+13*P+tm+t0
                adj2=k2+ss+15*A+14*B+13*P+tm+t0
                adjf=kf+2*ss+29*(A+B)+26*P+ct+2*(tm+t0)
                adjb=aa+ss+14*A+15*B+13*P+tp+t0
                h=1+N
                assert (adj1-h,adj1-adj2,adjf-2*h,adjb-h)==(i,delta,3-2*rf,1)
                trials+=1
        # n=1 nonsplit components K1,KF,Kaux by the reciprocal table.
        J=(N-7)//6
        for i,rf,plus,rows in [
                (0,0,0,[(1,3,2)]*2+[(3,7,2)]),
                (0,1,1,[(2,4,2),(3,7,3)]),
                (2,0,0,[(2,4,2),(3,5,2),(2,4,2)])]:
            a,f,g=(sum(t[i] for t in rows) for i in range(3))
            h=1+N
            assert (a+3+6*J-h, f+6+12*J-2*h, g+plus+3+6*J-h)==(i,3-2*rf,1)
            trials+=1
        print(f"j={j}, m={m}. {trials} profiles passed. "
              f"Maximal inert counts {max_plus}, {max_minus}, {max_zero}.")


if __name__ == "__main__":
    orbits()
    cubics()
    profiles()
