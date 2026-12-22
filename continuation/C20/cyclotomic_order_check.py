"""First coefficient certificate and small-residue checks for cyclotomic-order.md."""
from pathlib import Path
src=Path('../../checks/scalar-plane.py').read_text()
exec(compile(src.split('def S4')[0],'scalar-plane.py','exec'))
N=(0,0,0,0,0,1)
z=add(ka((-1,1,0,0)),ka((2,0,0,0)),-1)
A_i=(0,0,1,2,0,0)
W=span([z,N])
for f in (1,2):
    S=make(f)
    if f==1:
        assert span(S[N])&W==span([N])==span(S[neg(N)])&W
        assert len(span(S[N]+S[neg(N)]))==27
        assert all(span(S[c])==W for c in W-span([N]))
    for m in (0,1,-1):
        h=add(z,N,m)
        for sig in (0,) if f==1 else (1,-1):
            possible={c for c in S if (not sig or act(c,sig)==c) and h in span(S[c])&span(S[neg(c)])}
            expected=(W-span([N]))|{Z} if f==1 else ({Z} if sig==1 else {Z,A_i,neg(A_i)})
            assert possible==expected
            print('f,m,sig',f,m,sig,'count',len(possible))
    if f==1:
        assert {c for c in S if act(c)==c and z in span(S[c])&span(S[neg(c)])}=={Z}
print('z,N,A_i',z,N,A_i)

# Verify the log identity for a first digit over residue F_27, F_81 and F_19683.
# In W_2(k) use the projection equations from the text, separately from the
# simplified pair of additive maps. Build F_{3^d} via a monic modulus.
def check_intersection(d,modulus):
    n=3**d
    def vector(u):return tuple(u//3**i%3 for i in range(d))
    vectors=[vector(u) for u in range(n)]
    def make_number(v):
        t=0
        for b in reversed(v):t=3*t+(b%3)
        return t
    def addk(a,b):return make_number([i+j for i,j in zip(vectors[a],vectors[b])])
    def times(a,b):
        if a==0 or b==0:return 0
        return exp[(log[a]+log[b])%(n-1)]
    def step(u):
        v=list(vectors[u])
        return make_number([i-v[-1]*j for i,j in zip([0]+v[:-1],modulus)])
    # modulus chosen primitive below
    exp=[1]
    for _ in range(n-2):exp.append(step(exp[-1]))
    assert step(exp[-1])==1 and len(set(exp))==n-1
    log={u:j for j,u in enumerate(exp)}
    def div(a,b):return 0 if not a else exp[(log[a]-log[b])%(n-1)]
    def cub(a):return 0 if not a else exp[(log[a]*3)%(n-1)]
    def negk(a):return times(2,a)
    def subtract(a,b):return addk(a,negk(b))
    def R(x):return 0 if not x else exp[(log[x]*(n//3))%(n-1)]
    def ell(d):return addk(subtract(d,R(d)),subtract(d,cub(d)))
    # alpha=+-1 and arbitrary beta. Test alpha=1 and beta=0.
    for a in range(3,n,1 if d<=4 else 19):
        r=cub(a)
        z=div(r,subtract(r,1))
        dd=div(1,addk(1,z))
        b=negk(div(a,times(subtract(a,1),subtract(a,1))))
        y=negk(ell(dd))
        y_lhs=addk(div(y,dd),addk(b,times(2,times(times(z,subtract(1,z)),times(dd,dd)))))
        assert y_lhs==0
    A=[x for x in range(n) if not ell(x)]
    assert len(A)==(9 if d%3==0 else 3)
    assert all(cub(cub(cub(x)))==x for x in A)
    print('d',d,'first digits in intersection',len(A),'all fixed by Fr^3')
check_intersection(3,[1,2,0])
check_intersection(4,[2,1,0,0])
check_intersection(9,[1,0,0,0,2,0,0,0,0])

from math import isqrt
V=58810
U=2910897
D=8476779960709
d=29407
assert V*V+U*U==D and D%8==5 and 4**3+12*D==4*d**3
assert U%3**7==0 and U%3**8
assert (D-16)==3**5*11**2*61*157*30103
assert all(all(p%q for q in range(2,isqrt(p)+1)) for p in (11,61,157,30103))
R=1;m=3
while m<3**20:
    R=next(r for r in (R,R+m,R+2*m) if (r*r-D)%(3*m)==0)
    m*=3
assert (R-4-2*d*3**5)%3**6==0
p,r,Y=97,83,47
c=2*d*pow(r+4,-1,p)%p
for t,J,N0 in [(1,32114709110,225478724598000001),
               (4,9845205446,225478799757574867),
               (7,62735276648,225478724598000001),
               (3,17268373334,225478724598000001)]:
    assert N0*N0>J*J*D and (N0-J*R)%3 and N0%2 and J%2==0
    s=-1+3**7*t
    assert ((V+R)*(N0+J*R)-s*U*(N0-J*R))%3**18==0
    assert (1+s**3)//3**8%27==t
    assert (V+r)*(N0+J*r)*pow(U*(N0-J*r),-1,p)%p==5
    checks=[]
    for q in (11,61,157,30103):
        a=(V+4)*(N0+4*J)%q;b=U*(N0-4*J)%q
        assert a and (N0-4*J)%q and (a**3+b**3)%q
        checks.append((q,'pole' if not b else a*pow(b,-1,q)%q))
    print('t,J,N',t,J,N0,'97 s=5; tame',checks)
s=5
assert (r*r-D)%p==0 and (Y*Y-(1-s**3)**2-4*s**3*pow(c,-3,p))%p==0
src=Path('ordering_split.py').read_text()
exec(compile('x='+src.split('\nx=',1)[1],'ordering_split.py at 97','exec'))
assert F==(1,-12,84,-173,8148,-112908,912673) and l==53
