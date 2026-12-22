"""Exact low-order cochain identities for split.md §7.  Coefficients mod 9,
 λ²=−3.  Galois and cocycle data are symbolic local digits."""
from itertools import product

def add(*args):
    return tuple(sum(z)%9 for z in zip(*args))
def neg(a): return tuple(-x%9 for x in a)
def sub(a,b): return add(a,neg(b))
def mul(*args):
    x,y=1,0
    for a,b in args:
        x,y=(x*a-3*y*b)%9,(x*b+y*a)%9
    return x,y
def lam2(n):return ((-3*n)%9,0)
def mod3lambda(a):return a[0]%9,a[1]%3
def half(n):return (2*n)%3
def sigma(t):return [(1,0),(4,5),(4,4)][t]
def char(t):return (sigma(t)[1]%3)
def divlambda(a):
    assert a[0]%3==0
    return a[1],(-a[0]//3)%3
n=0
for tg,th,x,X,y,Y,l,L in product(range(3),repeat=8):
    T,V=char(tg),char(th)
    sig,siH=sigma(-tg),sigma(-th)
    dg,dh=add((1,0),lam2(x),(0,-3*l)),add((1,0),lam2(X),(0,-3*L))
    m,M=half(x*x),half(X*X)
    hE=divlambda(sub(mul(siH,dh),(1,0)))
    hT=divlambda(sub(siH,(1,0)))
    B=(x,y)
    BT=add(B,lam2(m))
    delta=mod3lambda(sub(mul(BT,sig,hT),mul(B,sig,dg,hE)))
    d2=m*V-x*L-y*X+(T+V)*x*X
    assert delta==mod3lambda(add((0,-x*X),lam2(d2)))
    # modulo 3, use coboundaries of x*mixed second letter and m*T
    r=x+X; s=y+Y+T*X
    dxy=x*y+X*Y-r*s
    dmT=m*T+M*V-half(r*r)*(T+V)
    alt=x*Y+x*T*X-y*X
    assert (d2+x*L+dmT-half(alt+dxy))%3==0
    assert (m+M-half(r*r)+x*X)%3==0
    n+=1
print('All toric cup changes and degree-two coboundary identities passed for',n,'digit assignments.')
