"""Finite tests for C25/variation.md. Everything is over small finite fields."""
from itertools import product, combinations

def dot(x,y,p):
    return sum(a*b for a,b in zip(x,y))%p

def rank(rows,p):
    a=[list(row) for row in rows]
    k=0
    for col in range(len(a[0])):
        pivot=next((i for i in range(k,len(a)) if a[i][col]%p),None)
        if pivot is None: continue
        a[k],a[pivot]=a[pivot],a[k]
        a[k]=[(x*pow(a[k][col],-1,p))%p for x in a[k]]
        for i in range(len(a)):
            if i!=k and a[i][col]:
                a[i]=[(x-a[i][col]*y)%p for x,y in zip(a[i],a[k])]
        k+=1
    return k

def geom(p):
    units=range(1,p)
    cube=sorted({i**3%p for i in units})
    # Every square root of an F_p-element lives in F_{p^2}.
    nonsquare=next(i for i in units if pow(i,(p-1)//2,p)!=1)
    sqrts={}
    for z in range(p):
        sqrts[z*z%p]=(z,0)
        sqrts[nonsquare*z*z%p]=(0,z)
    def smooth(plane,d):
        # A plane with diagonal surface sum d_i X_i^3 is tangent iff
        # some signed sum of sqrt(l_i^3/d_i) is zero.
        sq=[sqrts[a**3*pow(b,-1,p)%p] for a,b in zip(plane,d)]
        return all(any(dot(sign,vec,p) for vec in zip(*sq))
                   for sign in product((1,-1),repeat=4))
    checks=0
    for C1,C2 in product(cube[:3],repeat=2):
        x1,x2=[next(t for t in units if (t**3-C*C)%p) for C in (C1,C2)]
        A1,A2=[(x**3-C*C)*pow(C,-1,p)%p for x,C in ((x1,C1),(x2,C2))]
        d=(pow(A1*C1,-1,p),-C1*pow(A1,-1,p)%p,
          -pow(A2*C2,-1,p)%p,C2*pow(A2,-1,p)%p)
        seed=(x1,1,x2,1)
        assert dot(d,[v**3 for v in seed],p)==0
        roots=[[i for i in units if (i**3-C*C)%p==0] for C in (C1,C2)]
        assert list(map(len,roots))==[3,3]
        for b,c in product(units,repeat=2):
            plane=(1,b,c,(-x1-b-c*x2)%p)
            if all((a+b)%p and (c*a2+plane[-1])%p
                   for a,a2 in product(*roots)) and smooth(plane,d):
                break
        else: raise ValueError('no suitable section')
        # Degree-five ambient forms restrict to a degree-15 bundle.
        # Verify boundary interpolation and each additional first jet.
        expo=[e for e in product(range(6),repeat=4) if sum(e)==5]
        def mono(x,e):
            out=1
            for u,w in zip(x,e): out=out*pow(u,w,p)%p
            return out
        def dmono(x,e,t):
            return sum(t[i]*w*mono(x,e[:i]+(w-1,)+e[i+1:]) for i,w in enumerate(e) if w)%p
        rows=[]; deriv=[]
        for a,a2 in product(*roots):
            z2=-(a+b)*pow((c*a2+plane[-1])%p,-1,p)%p
            x=(a,1,a2*z2%p,z2)
            assert dot(x,plane,p)==0 and dot(d,[i**3 for i in x],p)==0
            grad=[3*j*k*k%p for j,k in zip(d,x)]
            tangent=next(t for t in ((i,0,j,k) for i,j,k in product(range(p),repeat=3))
                         if any(t) and not dot(plane,t,p) and not dot(grad,t,p))
            assert dot(grad[:2],tangent[:2],p) # T has simple zero.
            rows.append([mono(x,e) for e in expo])
            deriv.append([dmono(x,e,tangent) for e in expo])
        assert rank(rows,p)==9
        for dr in deriv: assert rank(rows+[dr],p)==10
        checks+=1
    print('p =',p,'smooth diagonal plane sections',checks,'independent extra jets',9*checks)

def beta(y,z):return (y[0]*z[0]-y[1]*z[1]+y[2]*z[2])%3
def prod(g,h):
    return tuple((x+y)%3 for x,y in zip(g[:6],h[:6]))+((g[6]+h[6]-beta(g[:3],h[3:6]))%3,)
def inv(g):
    return tuple(-x%3 for x in g[:6])+((-g[6]-beta(g[:3],g[3:6]))%3,)
def commutators():
    # Central extension with dP=beta(Y cup Z).
    elems=[v+(0,) for v in product(range(3),repeat=6)]
    checks=0
    # By additivity in three orthogonal coordinates, overlapping
    # basis pairs plus a full test for an arbitrary generator suffice.
    basis=[v for v in elems if sum(v)==1]+[(1,2,1,2,1,2,1)]
    for g,h in product(elems,basis):
        c=prod(prod(g,h),prod(inv(g),inv(h)))
        expect=(-beta(g[:3],h[3:6])+beta(h[:3],g[3:6]))%3
        assert c==(0,)*6+(expect,)
        checks+=1
    print('primitive commutator signs',checks)

def projected():
    # Evaluate every y on dim-5 characters c,b,psi,gamma,a.
    # In P the unramified test allows a multiple of gamma*t.
    checks=0
    for gamma in ((0,0,0,1,0),(0,1,1,0,0),(0,)*5):
        allowed=[]
        for g in product(range(3),repeat=2):
            h=(0,0,0)+g
            if not dot(h,gamma,3): allowed.append(h)
        scalars=list(product(range(3),repeat=5))
        for y in scalars:
            passed=all(not dot(h,y,3) for h in allowed)
            expected=any(all((y[j]-a*gamma[j])%3==0 for j in (3,4)) for a in range(3))
            assert passed==expected
            checks+=1
    print('projected scalar annihilator tests',checks)

for p in (13,19,31,37,43):geom(p)
commutators()
projected()
