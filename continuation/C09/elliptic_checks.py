"""Auxiliary finite checks of elliptic-input.tex, not proofs of global finiteness."""
from collections import defaultdict
from fractions import Fraction as F

def check_parameters():
    tested=0
    for denominator in range(1,13):
        for numerator in range(-30,31):
            a = F(numerator,denominator)
            if not a or abs(a)==3:
                continue
            r1, r2=(1+a/3)**3,(1-a/3)**3
            b=r1-r2
            a0=(r1+r2)/b
            c=2*(a0-1)
            assert b==2*a*(a*a+27)/27
            assert c==4*r2/b and c+4==4*r1/b and a0*a0!=1
            for z in [F(-3),F(-2),F(1),F(5),F(6,7)]:
                h=(z-r1*r2/z)/b
                w3=(z-r1)*(z-r2)/(z*b)
                assert h*h==w3*w3+2*a0*w3+1
                assert 2*z==b*(w3+h)+r1+r2
            tested+=1
    print(f"Checked {tested} rational parameter specializations and 5 z values per specialization.")

def add(p,c,q,r):
    # v^2=u^3+9u^2-6cu+c^2, infinity represented by None
    if q is None:
        return r
    if r is None:
        return q
    x,y=q
    u,v=r
    if x==u:
        if (y+v)%p==0:
            return None
        slope=(3*x*x+18*x-6*c)*pow(2*y,-1,p)%p
    else:
        slope=(y-v)*pow(x-u,-1,p)%p
    z=(slope*slope-9-x-u)%p
    return z,(slope*(x-z)-y)%p

def quotient(p,c,w,h):
    if w is None:
        return 0,c*h%p
    if w==p-1:
        return None
    inverse=pow(w+1,-1,p)
    u=c*w*inverse**2%p
    v=c*h*inverse**3%p
    assert (v*v-u**3-(c-3*u)**2)%p==0
    return u,v

def involution(p,w,h):
    if w is None:
        return 0,h
    if w==0:
        return None,h
    inv=pow(w,-1,p)
    return inv,h*inv**3%p

def test_models():
    curve_count,point_count=0,0
    for p in (7,13,19,31,37,43,61,67,73,79,97,103):
        zeta=next(x for x in range(2,p) if pow(x,3,p)==1)
        roots=defaultdict(list)
        for x in range(p):
            roots[x*x%p].append(x)
        def rotation(point):
            w,h=point
            return (zeta*w%p if w is not None else None),h
        for a0 in range(p):
            if a0 in (1,p-1):
                continue
            c=2*(a0-1)%p
            assert (c*(c+4))%p!=0
            origin=(0,c)
            assert add(p,c,origin,origin)==(0,p-c)
            assert add(p,c,origin,(0,p-c)) is None
            assert quotient(p,c,0,1)==quotient(p,c,None,1)==origin
            points=[(None,1),(None,p-1)]
            points.extend((w,h) for w in range(p)
                          for h in roots[(w**6+2*a0*w**3+1)%p])
            for first in points:
                second=rotation(first)
                last=rotation(second)
                assert rotation(last)==first
                flip=involution(p,*first)
                assert involution(p,*flip)==first
                assert involution(p,*rotation(flip))==last
                q,r,s=(quotient(p,c,*z) for z in (first,second,last))
                assert q==quotient(p,c,*flip)
                assert add(p,c,add(p,c,q,r),s) is None
                point_count+=1
            curve_count+=1
    print(f"Checked {curve_count} smooth genus-two models over 12 prime fields and all {point_count} rational points on them.")
    print("The elliptic equations, flexes, involution, conjugation law, branch identification and three-term trace agree.")

if __name__=="__main__":
    check_parameters()
    test_models()
