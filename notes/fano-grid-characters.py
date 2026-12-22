"""Independent exact checks for fano-grid-characters.md. Requires SymPy."""
from sympy import *
A,B,T,q,r,s,t=symbols("A B T q r s t")
V=[q,r,s,t]
def N(a,w):return a**2*q**3 - 3*a*q**2*r - 3*a*q*r*w + a*r**3 + 9*q**2*w + 6*q*w**2 - 3*r**2*w + w**3
F=N(A,s)-T*N(B,t)
import itertools
def mons(n):return [prod(a) for a in itertools.combinations_with_replacement(V,n)]
M2,M4=mons(2),mons(4)
def vect(P):return [P.coeff_monomial(M) for M in M4]
D=[diff(F,v) for v in V]
Q=Matrix([vect(Poly(e*m,*V)) for e in D for m in M2]).T
H=Matrix([vect(Poly(q*diff(F,w),*V)) for w in [A,B,T]]).T
div=Matrix([diff(m,v) for v in V for m in M2]).T

from sympy.polys.matrices import DomainMatrix

def connection(vals):
    M=DomainMatrix.from_Matrix(Q.subs(vals).row_join(H.subs(vals)))
    R,D,piv=M.rref_den(method='FF')
    assert len(piv)==34 and max(piv)<40
    R=R.to_Matrix()
    X=(R[:34,-3:]/R[0,0])
    k=T**4*(T*(4-B**2)-(4-A**2))**2*(A-B)**2*(4-A**2)*(4-B**2)
    vector=Matrix([q*diff(k,w)/(6*k) for w in [A,B,T]])
    assert (X.T*div.T[list(piv),:]-vector.subs(vals)).applyfunc(cancel).is_zero_matrix
    print("connection",vals,"verified")
from itertools import product
def resultant4(F,V):
  systems=[diff(F,v) for v in V]
  monomials=mons(5)
  A=[]
  extras=[]
  for i,m in enumerate(monomials):
    where=[j for j,v in enumerate(V) if degree(m,v)>=2]
    if len(where)>=2:extras.append(i)
    j=where[0]
    g=Poly(expand(systems[j]*(m/V[j]**2)),*V)
    A.append([g.coeff_monomial(mk) for mk in monomials])
  M=Matrix(A)
  return M,extras
M,k=resultant4(F,V)
def evals(v):
 X=M.subs(v)
 a=X.det(method="domain-ge")
 b=X[k,k].det(method="domain-ge")
 if b==0:
   raise ArithmeticError(v)

 d=T**14*(A-B)**6*((4-A**2)*(4-B**2))**3*(T*(4-B**2)-(4-A**2))**2*(T*(B+2)-(A+2))*(T*(B-2)-(A-2))
 g=cancel(a/(b*d.subs(v)))
 assert not g.free_symbols and g
 print("disc",v,g)
for v in ({A:5,B:3},{B:3,T:7},{A:3,T:7}):
    connection(v)
    evals(v)

# All computations below are in F_1009, with the indices 0,1,2
# denoting powers of the fixed primitive cube root 374.
p=1009
roots=[pow(374,i,p) for i in range(3)]
def inv(x):return pow(x,-1,p)
def L(x):return roots.index(pow(x,(p-1)//3,p))
def di(t):return (t+inv(t))%p

def mult(f,g):
    return [sum(f[j]*g[(i-j)%3]*(1 if j<=i else r) for j in range(3))%p for i in range(3)]
def norm(f):
    x,y,z=f
    return (x**3+y**3*r+z**3*r**2-3*x*y*z*r)%p
def inverse(f):
    x,y,z=f
    t=inv(norm(f))
    return [(x*x-r*y*z)*t%p,(r*z*z-x*y)*t%p,(y*y-x*z)*t%p]
def S(x,U):
    c,u=r*r*x**3%p,U**3%p
    a,b,d=map(di,(u,c,r))
    h=r*x%p
    AX=-3*r**2*(c-u)*(x-U)*(c*u-1)*(x*U-1)*inv(U**2*(c-r)**2*(U**2-1)**2*(h-1)**2)
    AY=-27*r**3*(x-U)**3*(c*u-1)*(h*h+h+1)*inv((c-r)**2*(h-1)**2*(r*u-1)**2)
    ps=(x-U)*inv(x*U-1)%p
    f=mult([-h*U*ps,ps,0],inverse([-h,U,0]))
    g=mult([-U,1,0],inverse([-1,U,0]))
    v=mult(f,mult(g,g))
    X=norm(v)
    Y=norm([1-v[0],-v[1],-v[2]])
    nu=(1-X-Y)*inv(3)%p
    e=(X+nu)*inv(1-nu)%p
    k=(3*e-3*v[0])%p
    assert e**3%p==X and (1-e)**3%p==Y
    K2=(inv(AX*k)+inv(AY))%p
    return K2*(d-b)*(a-b)%p
def rows():
    global r
    Us={}
    for U in range(2,p): Us.setdefault(di(U**3),U)
    for r in range(2,100):
      for x in range(3,100):
        c=r*r*x**3%p
        h=r*x%p
        D=(h*(h+2)*x*x-2*h-1)%p
        if not D: continue
        a=(-r*r*x+3*c-2*r+2*r*x**4-3*x+x**3)*inv(D)%p
        if a not in Us or len({2,p-2,a,di(c),di(r)})!=5: continue
        m=[11,r,x,2*r*x*x-r*x+x-2,2*r*x*x+r*x+x+2,D,x-1,x+1,
            r-1,r+1,c-1,c+1,r*x**3-1]
        for z in roots:
            m.extend([h-z,h+z])
        try:
            z=tuple(map(L,m+[S(x,Us[a])]))
        except ValueError: continue
        yield z
rowslist=list(itertools.islice(rows(),200))
assert len(rowslist)==200
M=DomainMatrix.from_Matrix(Matrix(rowslist)).convert_to(GF(3))
print("Scalar class",len(rowslist),"rows, rank",M.rank())
assert M.rank()==19 and M[:,:19].rank()==19
assert all((z[-1]-z[1]-z[5]+z[13])%3==0 for z in rowslist)
print("Verified [psi]=[rD/(h-1)].")
