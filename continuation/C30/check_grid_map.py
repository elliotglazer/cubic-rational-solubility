"""Exact Laurent checks for grid-map.md, no external package."""
exec(open('phi_identity.py').read().split('A,B,q,u,s=')[0])
zero=(0,)*9
def var(i,s=1):
    return Laurent({tuple(s*int(k==i) for k in range(9)):1})
R,m,x,L,U,V,X,q,r=[var(i) for i in range(9)]
Rinv=var(0,-1)
n=R*var(1,-1);y=R*var(2,-1)
A=m+n;B=x+y;al=m-n;be=x-y
u=al**2;v=L*be**2
D=u-v
Cn=B*u-A*v
def coeff(p,i,k):
    return Laurent({j[:i]+(0,)+j[i+1:]:a for j,a in p.d.items() if j[i]==k})
def cubic(x,y,be,U,V,X):
    j=m*x-R
    a1=m*X-U;b1=U-n*X;c1=x*X-V;d1=V-y*X
    a=r*a1-m*b1-al*q;b=r*b1-n*a1-al*q
    c=r*c1-x*d1-be*q;d=r*d1-y*c1-be*q
    h=j*(a1*be+c1*al)+(r*q-m*x*X)*al*be
    return (j*(n*be**3*a**3-y*al**3*c**3)
          +3*R*al*be*(-x*be*a*a*d+m*al*c*c*b+x*al*a*d*d-m*be*c*b*b)
          +3*R*h*(be*be*a*b-al*al*c*d))
P=cubic(x,y,be,U,V,X)
assert not coeff(P,8,2).d
assert not (coeff(P,8,1)+3*R*coeff(P,8,3)).d
print('Formula (3) has',len(P.d),'terms before reducing the outside cubic, no residual r or r^2.')
s,t=U,V
P=cubic(y,x,-be,m*s+n*t,x*s+y*t,s+t)
Z=(u*m-v*x)*s**3+(u*n-v*y)*t**3
def modF(P):
    assert max(k[7] for k in P.d)<=4
    return (D*P-(q**3*D-3*R*s*t*q*D+R*Z)*(coeff(P,7,3)+q*coeff(P,7,4)))
P=coeff(P,8,0)*D+R*Cn*coeff(P,8,3)
rho=R*var(1,-1)*var(2,-1)
expected=R*al**3*be**3*y*(m-x)**3*(s**3-rho**2*t**3)
assert not modF(P-D*expected).d
assert not (modF(u*(m*s**3+n*t**3+q**3*Rinv-3*s*t*q))-u*v*(x-m)*(s**3-rho*t**3)).d
print('Both grid restrictions (5) verified exactly.')
def det(M):
    if not M:return Laurent(1)
    return sum((-1)**i*a*det([row[:i]+row[i+1:] for row in M[1:]]) for i,a in enumerate(M[0]))
M=[[2*s*(u*m-v*x),-D*q,-D*t,u*(2*m*s+q)],
   [-D*q,2*t*(u*n-v*y),-D*s,-u*(q+2*n*t)],
   [-D*t,-D*s,2*D*q*Rinv,u*(s-t)],
   [u*(2*m*s+q),-u*(q+2*n*t),u*(s-t),2*u*(m*s+n*t+q)]]
h=det(M)
assert not (modF(h)-4*D*u**2*v**2*(m-x)**2*(s**2-rho*t**2)**2).d
print('Hessian formula (5) verified exactly from',len(h.d),'terms.')
assert not ((s-rho)**3*(s**3-rho)-rho*(s-1)**3*(s**3-rho**2)-(1-rho)*(s**2-rho)**3).d
print('Norm constants verified.')
