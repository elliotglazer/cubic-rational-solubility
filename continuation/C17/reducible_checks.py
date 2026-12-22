"""C17/reducible.md and ratio.md finite checks. Standard library only."""
from itertools import product
from fractions import Fraction as Q

def rank(rows):
    a = [[x % 3 for x in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r,len(a)) if a[i][j]), None)
        if i is None: continue
        a[r],a[i] = a[i],a[r]
        a[r] = [a[r][j]*x%3 for x in a[r]]
        for i in range(len(a)):
            if i!=r:
                a[i] = [(x-a[i][j]*y)%3 for x,y in zip(a[i],a[r])]
        r += 1
    return r

# Section labels A_n, B_n, C_n. Section and triangle action in §6.
F = range(3)
sections = set(product(F,repeat=2))
def line(i,l):
    return {(0,l%3),(1,(l-i)%3),(2,(l+i)%3)}
def rotate(x): return ((x[0]+1)%3,x[1])
def reflect(x): return ((1-x[0])%3,(-x[1])%3)
def twist(x,k): return (x[0],(x[1]+k)%3)
for x in sections:
    assert rotate(rotate(rotate(x)))==reflect(reflect(x))==x
    assert reflect(rotate(reflect(x)))==rotate(rotate(x))
n=0
for i,l,k in product(F,repeat=3):
    for op,out in [(rotate,l+i),(reflect,i-l),(lambda x:x,l)]:
        assert {twist(op(x),k) for x in line(i,l)} == line(i,out+k)
        n+=1
assert set.union(*(line(0,i) for i in F))==sections
for i in F:
    assert {rotate(rotate((0,i))),(0,i),rotate((0,i))} == line(0,i)
print("component/affine checks",n)

# §5 counts on the three base flexes, all j.
for j in F:
    inds = [[(i+f)%3 for f in (0,1+j,2*j)] for i in (0,1)]
    counts = [[ind.count(l) for l in F] for ind in inds]
    assert rank(counts)==2

# Terminal row checks, including variation preserving sum zero.
r=0
for x,y,z in product(F, repeat=3):
    if (x+y+z)%3: continue
    if x!=y: assert rank([[1,1,1],[x,y,z]])==2
    if x==y: assert x==y==z
for x,y,z,t,u in product(F,repeat=5):
    if (x+y+z+t+u)%3 or t==u: continue
    rows = [[1,0,0,1,1],[0,1,0,1,1],[0,0,1,1,1],[x,y,z,t,u]]
    assert rank(rows)==4
    r+=1
print("private four-row rank checks", r)

# Cubic norm identity K_i+iW_i=0 in (I).
for w,k0,k1,k2 in product(F, repeat=4):
    if k0!=k1: continue
    if all((k+i*w)%3==0 for i,k in enumerate([k0,k1,k2])):
        assert w==k0==k1==k2==0

# ratio.md example, exact over Q.
P,Q0,R=Q(1,9),Q(-10,9),Q(-12,9)
assert P**3+Q0**3 == 1+R**3 and P+Q0==-1
x,y=(Q0/R)**3,(P/R)**3
a,b=(1-x)/y,(1-y)/x
assert (a,b)==(Q(-728),Q(1729,1000))
assert a==1-1/P**3 and b==1-1/Q0**3
print("exact ratio example",x,y,a,b)

def fermat(q):
    z=next(x for x in range(2,q) if pow(x,3,q)==1)
    def f(x):
        return (x-z)*pow(x-z*z,-1,q)%q
    n=0
    for u,v in product(range(q),repeat=2):
        if (u**3+v**3-1)%q:continue
        if any((t-z*z)%q==0 for t in [u,v,u+v]):continue
        assert f(u)*f(v)%q==pow(f(u+v),3,q)
        n+=1
    return n
print("Fermat substitutions",sum(fermat(q) for q in (7,13,19,31,37,43,61,67)))

# The simultaneous coincidence uses K_1=K_2 in place of K_0=K_1.
for w,k0,k1,k2 in product(F, repeat=4):
    if k1!=k2: continue
    if all((k+i*w)%3==0 for i,k in enumerate([k0,k1,k2])):
        assert w==k0==k1==k2==0
for d in (3,5):
    all_ones=[1]*d
    scalar=[0]*(d-2)+[1,-1]
    rows=([[1]*3] if d==3 else
          [[1,0,0,1,1],[0,1,0,1,1],[0,0,1,1,1]])
    assert rank(rows)==d-2 and rank([scalar,all_ones])==2
    assert all(sum(a*b for a,b in zip(row,scalar))%3==0 for row in rows)
    assert all(sum(row)%3==0 for row in rows)

# Exact residue certificates for the two vertical families.
assert pow(2,14,43)==1
assert [a for a in range(43) if (a**3-a-1)%43==0]==[10]
assert 9*pow(11,-1,43)%43==36 and pow(36,14,43)==6
assert not [a for a in range(5) if (a**3-9*a+4)%5==0]
assert 487%9==1 and pow(487,6,19)==1
assert (232**2+232+1)%487==0
assert ((232+7*232**2)%487,(232**2+7*232)%487)==(62,417)
assert [a for a in range(487) if (a**3-21*a-56)%487==0]==[126,407,441]
for a in (126,407,441):
    assert pow((a-62)*pow(a-417,-1,487),162,487)==232
print("vertical examples at 43 and 487 verified")

# The tritangent equation for varying d and all ordered roots.
from itertools import permutations
n=0
for q in (5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
    for d in range(1,q):
        roots=[x for x in range(q) if (x**3-x+d)%q==0]
        for x,y,z in permutations(roots,3):
            delta=(y-z)*(3*x*x-1)%q
            assert (delta*delta-4+27*d*d)%q==0
            e=9*d*pow(delta+2,-1,q)%q
            A=[((delta+4)-2*e*t-6*t*t)*pow(3*delta,-1,q)%q
               for t in [x,y,z]]
            assert sum(A)%q==1
            for S in (0,1):
                Z=[3*(x-t)*(S-t)*pow(3*t*t-1,-1,q)%q for t in (0,1,-1)]
                assert (sum(a*b for a,b in zip(A,Z))+e*S)%q==0
            n+=1
print("tritangent plane checks",n)

# Two content orders at 3 for all admissible residual d modulo 81.
def valuation(x,p):
    assert x
    y=Q(x)
    n=0
    a,b=abs(y.numerator),abs(y.denominator)
    while not a%p:
        n+=1
        a//=p
    while not b%p:
        n-=1
        b//=p
    return n
for d in range(1,81):
    if d%3==0: continue
    orders=[]
    for delta in range(81):
        if (delta*delta-4+27*d*d)%81: continue
        e=Q(9*d,delta+2)
        orders.append(min(valuation(c,3) for c in
                          [e,1+Q(4,delta),-2*e/delta,Q(-6,delta)]))
    assert sorted(orders)==[-1,1]
print("tritangent contents at 3 verified for 54 residual units")

# Cone exponents for all positive shifts modulo three, first 100 per sign.
for n in range(100):
    for i,(e,ee) in [(1,(2,4)),(2,(1,2))]:
        v=3*n+i
        assert v+e==3*(n+1)
        assert v+(e+ee)//3-2*(n+1)==n+1
        assert 3*(n+1)>ee-e>0
print("cone exponent checks",200)
