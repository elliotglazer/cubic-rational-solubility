"""Exact degree-six test for the signed constant-character memo. Python 3."""
from itertools import product
from math import isqrt

def gram6(i,j):
    # flatten (row,column) in row order 0,+,-, column order 0,1,2
    return 13 if i==j else -2 if i//3==j//3 else 1 if i%3==j%3 else 4

def dot6(L):
    a,b,c,d=L
    x=(a,b,b,c,d,0,c,0,d)
    y=tuple(sum(t*gram6(i,j) for i,t in enumerate(x)) for j in range(9))
    return y,sum(t*z for t,z in zip(x,y))

def profiles():
    for r,i,j in product(range(2),range(6),range(3)):
        # h_O=6r, I=3i, I_+=I_-=3j
        if i+2*j>5:continue
        beta=3*(1+i-j+r)
        if not 0<=beta<=6:continue
        for q,h in product((0,3,6),(0,3)):
            if q+2*h>6:continue
            for e,f in product(range(3),repeat=2):
                for a in range(beta-3*(e+f)+1):
                    b=beta-3*(e+f)-a
                    yield (r,i,j,beta),(q,h,h),(a,b,e,f)

def lattice():
    # L is thrice a signed lattice vector. 6h <= 6*(2*d*I + d^2) <= 1296.
    bounds=tuple(isqrt(1296*num//den) for num,den in ((4,27),(4,27),(1,12),(1,18)))
    assert bounds==(13,13,10,8)
    for l in product(*(range(-(k//3),k//3+1) for k in bounds)):
        if l<=tuple(-y for y in l):continue  # zero impossible, allow hyperelliptic involution
        dot,h=dot6(tuple(3*y for y in l))
        if h<=1296:yield l,dot,h

def candidates():
    lat=list(lattice())
    pro=list(profiles())
    print('profiles',len(pro),'nonzero signed vectors up to sign',len(lat))
    for p,inf,chain in pro:
        r,i,j,beta=p
        a,b,e,f=chain
        A=a+2*e+f
        B=b+e+2*f
        gp=2*A+B   # three times potential at A_+
        gm=A+2*B
        assert gp+gm==3*beta
        corr6=108*(1-r)+4*(A*gp+B*gm+6*(e*e+e*f+f*f))+3*sum(u*u for u in inf)
        vals=[2*(9*i+18 - (2*gm if n<3 else 9*(1-r)+gp))-3*inf[n%3] for n in range(9)]
        bars=[2*(9*i+18 - (2*gp if n<3 else 9*(1-r)+gm))-3*inf[n%3] for n in range(9)]
        for l,dot,height in lat:
            square6=6*(36*i+36)-corr6-height
            if square6<0:continue
            # 6 times each section intersection must be a nonnegative multiple of 18.
            if any(t<d or u<-d or (t-d)%18 or (u+d)%18 for t,u,d in zip(vals,bars,dot)):continue
            yield p,inf,chain,l

def length(l,z):
    """An explicit length for a representative of l+3zH, avoiding all opposite pairs."""
    a,b,c,d=l
    return min(abs(a+i+j)+2*abs(b+i+j)+abs(c-i)+abs(c-j)+abs(d-i)+abs(d-j)
               +abs(i)+abs(j)+3*((i-j+z)%3!=0)
               for i,j in product(range(-3,4),repeat=2))

def main():
    cases=list(candidates())
    vectors=sorted(set(c[-1] for c in cases))
    print('after section tests',len(cases),'vectors',len(vectors))
    for l in vectors:
        print('vector, lengths at -3H, 0, 3H',l,tuple(length(l,z) for z in (-1,0,1)))
    allowed=[]
    for p,inf,chain,l in cases:
        for z in (-1,0,1):
            w=length(l,z)
            assert w<=6
            if w>=3:continue
            assert z==0
            # name of residual pair, and its intersections with E_1 and E_-1
            pair,y={(0,1,0,0):('V',0),(0,0,1,0):('B0',1),(1,0,0,0):('U+O',1)}[l]
            r,i,j,beta=p
            gap=6-beta-3*y
            print('survivor (r,i,j,beta), infinity, chain, residual pair, outer gap',p,inf,chain,pair,gap)
            allowed.append((p,inf,chain,pair,gap))
    assert len(allowed)==5
    assert [a for a in allowed if not a[-1]]==[((1,1,2,3),(0,0,0),(3,0,0,0),'B0',0)]
    print('four profiles require positive genus over both signs')
    print('the last requires positive genus at zero and at a sign')

if __name__=='__main__':
    main()
