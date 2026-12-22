"""Identity and local checks for the repeated nonradical 6,9 parameter."""
exec(open("phi_identity.py").read().split("A_inv=Laurent")[0])
h,w,y,z,q=A,B,q,u,s
H=h**3
D=9-8*H
R=H*D
A=(8*H**2-7*H+1)*D
B=9-7*H
t=D*(3-8*H)**2*F(1,81)
W=-8*(1-H)**2*(3-8*H)**2
assert not (R*W-A*A+4*R+t*(B*B-4*R)).d
assert not (81*(A-t*B)-H*D*(-72-264*H+448*H**2)).d
def eq(q,X,U,V):
    def part(C,Y):return Y**3-3*R*X**2*Y+R*C*X**3+3*q*(Y**2-C*X*Y+R*X**2)
    return part(A,U)-t*part(B,V)+W*q**3
X=-y
V=9*(y+z)*(1-H)-H*y
U=V+8*(2*y+3*z)*H*(H-1)
def c(n):return n**3-3*n*z**2-F(9,4)*z**3
assert not (eq(h*w,X,U,V)-H*W*(c(w)+3*(1-h)*w*z**2-D*c(y))).d
print("Plane identity, scalar identity and 3-adic leading term verified exactly.")
# Roots over the two fixed cubic fields.
for a in [F(3,2),F(3,4)]:
    v=y; vi=F(1,a)*v**2
    u=v+vi
    r=v+vi*h
    def e(n):return n**3-3*n-F(9,4)
    poly=e(r)+3*(1-h)*r-D*e(u)
    terms=defaultdict(F)
    for (i,j,k,m,n),v in poly.d.items():
        terms[i,j,k%3,m,n]+=v*a**(k//3)
    assert not any(terms.values()),a
print("Constant cubic field points checked.")
def residue(x,p):
    a=F(x)
    assert a.denominator%p!=0
    return a.numerator*pow(a.denominator,-1,p)%p
def local(h):
    global D,R,A,B,t,W
    H=h**3;D=9-8*H
    R=H*D;A=(8*H**2-7*H+1)*D;B=9-7*H
    t=D*(3-8*H)**2*F(1,81)
    W=-8*(1-H)**2*(3-8*H)**2
cnt=0
for m in range(1,512,2):
    local(F(m,2));assert D%2==0
    def f(x):return residue(32*eq(0,1,D*x/4,0)/D**2,2)
    n=int(D%4==0)
    assert f(n)==0
    assert residue(32*(3*(D*n/4)**2-3*R)*(D/4)/D**2,2)==1
    cnt+=1
for d in range(1,7):
    n=3*d
    for m in range(1,127):
        if m%3==0:continue
        local(F(m*3**d))
        q=9 if d==1 else 0
        u=27 if d==1 else 3**(n-1)
        def f(x):return residue(eq(q,1,u*x,0)/3**(2*n+2),3)
        sols=[x for x in range(3) if f(x)==0]
        assert len(sols)==1
        assert residue((3*(u*sols[0])**2-3*R+3*q*(2*u*sols[0]-A))*u/3**(2*n+2),3)
        cnt+=1
print(cnt,"dyadic and triadic simple-root tests.")
