"""Algebraic checks for terminal.md. No arithmetic lifting assumptions.
Small class-two groups with mixed 3/9-valued primitives, and exact
elliptic coordinate checks over prime finite fields.
"""
from itertools import product

def linear_checks():
    # The coordinates (s,theta,v,u) are additive. O includes the primitive
    # of s cup theta, and W1,W2 use genuinely order-nine coordinates.
    def flat(g): return g[:5]
    def multiply(g,h):
        x=[(g[i]+h[i])%3 for i in range(4)]
        return tuple(x+[(g[4]+h[4]-g[0]*h[1])%3,
                        (g[5]+h[5]-3*g[0]*h[2])%9,
                        (g[6]+h[6]-3*g[0]*h[3])%9])
    identity=(0,)*7
    basis=[tuple(int(i==j) for j in range(7)) for i in range(7)]
    def cube(g):return multiply(multiply(g,g),g)
    def inverse(g):
        return tuple([(-g[i])%3 for i in range(4)]+[
           (-g[4]-g[0]*g[1])%3,(-g[5]-3*g[0]*g[2])%9,
           (-g[6]-3*g[0]*g[3])%9])
    def comm(g,h):
        return multiply(multiply(g,h),multiply(inverse(g),inverse(h)))
    n=0
    for g in product(*([range(3)]*5+[range(9)]*2)):
        assert multiply(g,inverse(g))==identity
        assert flat(cube(g))==flat(identity)
        assert cube(g)[5:]==(3*g[5]%9,3*g[6]%9)
        for h in basis:
            z=multiply(g,h)
            assert (g[4]+h[4]-z[4])%3==g[0]*h[1]%3
            assert (g[5]+h[5]-z[5])%9==3*g[0]*h[2]%9
            assert (g[6]+h[6]-z[6])%9==3*g[0]*h[3]%9
        n+=1
    assert comm(basis[0],basis[2])==inverse(cube(basis[5]))
    assert comm(basis[0],basis[3])==inverse(cube(basis[6]))
    # In particular neither primitive descends modulo three on U: its
    # value on the indicated commutator would equal minus a cube.
    C={comm(basis[0],(0,0,i,j,0,0,0)) for i,j in product(range(3),repeat=2)}
    assert len(C)==9 and all(flat(z)==flat(identity) for z in C)
    for g in basis:
        assert len({multiply(g,z)[5:] for z in C})==9
    print('class two group of size',n,'old quotient exponent three,',
          'joint correction size',len(C))

def ordered_checks():
    for p in [7,11,13,17,19,31,37,43,73]:
        cases=0
        def ratio(a,b):return a*pow(b,-1,p)%p
        for T in range(1,p):
            c=ratio(T,2)
            for x in range(1,p):
                for y in range(1,p):
                    if (y*y-x**3-c*c)%p:continue
                    xp=(ratio(y-c,x)**2-x)%p
                    xm=(ratio(y+c,x)**2-x)%p
                    if not xp*xm or len({x,xp,xm})<3:continue
                    assert xp==ratio(-T*(y-c),x*x)
                    assert xm==ratio(T*(y+c),x*x)
                    a=ratio(-x**3-T*T,3*x*x)
                    w=[ratio(T,z) for z in (x,xp,xm)]
                    assert sum(w)%p==0 and (w[0]*w[1]*w[2]+T)%p==0
                    assert all((z**3+3*a*z+T)%p==0 for z in w)
                    assert ratio(w[1],w[2])==ratio(-(y+c),y-c)
                    assert ratio(w[1],w[2]*(y-c))==ratio(-x,y-c)**3%p
                    assert ratio((xm-xp)*x*x,2*T)==y
                    cases+=1
        print('p',p,'distinct ordered roots verified',cases)
        assert cases>0
linear_checks()
ordered_checks()
