"""Small exact checks for C09. Run with the standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

def transpose(m):
    return list(map(list,zip(*m)))
def matmul(a,b):
    return [[sum(x*y for x,y in zip(r,c))%3 for c in transpose(b)] for r in a]
def matadd(*mats):
    return [[sum(entries)%3 for entries in zip(*rows)] for rows in zip(*mats)]
def scale(n,m):
    return [[n*x%3 for x in row] for row in m]
def matrix(n):
    return [[0]*n for _ in range(n)]
def identity(n):
    a=matrix(n)
    for i in range(n): a[i][i]=1
    return a
def rowrank(rows):
    m=[list(r) for r in rows]
    if not m: return 0
    k=0
    for j in range(len(m[0])):
        pivot=next((i for i in range(k,len(m)) if m[i][j]%3),None)
        if pivot is None: continue
        m[k],m[pivot]=m[pivot],m[k]
        m[k]=[x*m[k][j]%3 for x in m[k]]
        for i in range(k+1,len(m)):
            if m[i][j]%3: m[i]=[(x-m[i][j]*y)%3 for x,y in zip(m[i],m[k])]
        k+=1
    return k
def flatten(m):
    return sum(m,[])

# Full affine representation in order r,h,z,b,b*,y.
r,h,z,b,u,y=range(6)
id6=identity(6)
d=matrix(6)
d[b][r]=d[u][r]=d[y][h]=1
d[z][y]=-1
t=matrix(6)
t[y][r]=1
t[b][h]=t[z][u]=-1
c=identity(6)
for i in [h,z,b,u]: c[i][i]=2
def exp(x):
    return matadd(id6,x,scale(2,matmul(x,x)))
D,T=exp(d),exp(t)
assert matmul(D,T)==matmul(T,D)
assert matmul(c,matmul(D,c))==matmul(D,D)
assert matmul(c,matmul(T,c))==T
assert matmul(D,matmul(D,D))==id6 and matmul(T,matmul(T,T))==id6

def wedge(i,j):
    m=matrix(6)
    m[i][j],m[j][i]=1,2
    return m
alternating=[wedge(i,j) for i in range(6) for j in range(i+1,6)]
def form_constraints(a):
    return sum((flatten(matadd(matmul(transpose(g),matmul(a,g)),scale(-s,a)))
                for g,s in [(D,1),(T,1),(c,-1)]),[])
dim=len(alternating)-rowrank([form_constraints(a) for a in alternating])
omega=matadd(wedge(r,b),wedge(y,h))
assert dim==3
for a in [wedge(r,h),wedge(r,u),omega]: assert not any(form_constraints(a))
print('Alternating affine forms:',dim)

# Compute dual cocycles of the finite affine group by generator relations.
di,ti,ci=transpose(matmul(D,D)),transpose(matmul(T,T)),transpose(c)
def relation_errors(vec):
    gens={'D':(di,vec[:6]),'T':(ti,vec[6:12]),'C':(ci,vec[12:])}
    errors=[]
    for word in ('DDD','TTT','CC','DDTDT T','CDCD','CTCTT'):
        a=id6
        v=[0]*6
        for letter in word.replace(' ',''):
            g,w=gens[letter]
            v=[(v[i]+sum(a[i][j]*w[j] for j in range(6)))%3 for i in range(6)]
            a=matmul(a,g)
        assert a==id6
        errors.extend(v)
    return errors
n_z=18-rowrank([relation_errors(row) for row in identity(18)])
n_b=rowrank(sum([matadd(m,scale(-1,id6)) for m in [di,ti,ci]],[]))
assert n_z-n_b==3
print('Dimension H^1(affine group, V dual):',n_z-n_b)

# Tensor submodule r,u=b+b*,y,z'=-z. Verify all signed elements.
embed=transpose([id6[r], [0,0,0,1,1,0], id6[y], [0,0,2,0,0,0]])
for i,j,sgn in product(range(3),range(3),(1,-1)):
    m=matmul(exp(scale(i,d)),matmul(exp(scale(j,t)),id6 if sgn==1 else c))
    a=[[sgn,0,0,0],[i*sgn,1,0,0],[j*sgn,0,sgn,0],[i*j*sgn,j,i*sgn,1]]
    assert scale(sgn,matmul(m,embed))==matmul(embed,a)
print('Tensor representation verified on all 18 elements')

# True rational positive nonzero residue example for result.md.
par=Q(9,10)
delta=2*par*(par**2+27)
h0=(par**2-9)/(par**2+27)
x0,y0,U0,V0=206,20,-927,-927
eq=(delta*x0**3+delta**2*y0**3+U0**3-h0*V0**3+
    delta*((par**2-9)*V0-(par**2+3)*U0)*x0*y0/4)
assert delta==Q(25029,500) and h0==Q(-91,309) and eq==0
assert (3+10**2)==103 and (103-1)//3%3!=0 and pow(3,34,103)==1
print('a = 9/10, normalized form =',eq,', positive tame residue test =',(103-1)//3%3)

# Dimensions of the two pure odd elliptic conditions at the marked filler.
for e in [3,7,11,15,27,243]:
    grades=[i for i in range(1,3*e//2+1) if i%3]
    assert len(grades)==e
    assert sum(i%3==1 for i in grades)==(e+1)//2
    assert sum(i%3==2 for i in grades)==(e-1)//2
    assert ((e-1)//2)%2==1
print('Odd filler e=27 gives opposite dimension',(27-1)//2)

# Arithmetic lemma over all admissible signed residues.
for A,B,g in product(range(1,10),range(1,10),(1,2)):
    if (A*B)%3==0: continue
    p=(B+3*A)*pow(g,-1,9)%9
    q=(B-3*A)*pow(g,-1,9)%9
    assert p%3==q%3 and p!=q and not (p in (1,8) and q in (1,8))
print('One usable direction for all admissible residues modulo 9')
