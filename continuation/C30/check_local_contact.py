"""Exact identities for the contact plane and Hensel tests."""
exec(open("check_local_parameter.py").read().split("X=-y")[0])
P=1-t;Q=A-t*B
assert not (P-8*H*(63-120*H+64*H**2)*F(1,81)).d
assert not (Q**2-4*R*P**2-F(64,81)*H**2*(1-H)**2*(3-8*H)**2*(1-8*H)*D).d
assert not (Q**2-4*R*P**2-R*W*P-F(4096,81)*H**2*(1-H)**4*(3-8*H)**2*D).d
f=eq(h**2*w,1,h*y,h*y)
assert not any(v for (i,*_),v in f.d.items() if i<6)
g=Laurent({(0,*j):v for (i,*j),v in f.d.items() if i==6})
assert not (g-F(56,9)*y**3+72-24*w*y+72*w**3).d
print("Four contact-plane identities verified.")
exec(open("check_local_parameter.py").read().split("# Roots over")[1].split("def residue")[1].split("cnt=0")[0].join(["def residue",""]))
cnt=0
for m in range(1,512,2):
    local(F(m,2));assert D%2==0
    def f(x):return residue(32*eq(0,1,D*x/4,D*x/4)/D**2,2)
    n=int(D%4==0)
    assert f(n)==0
    assert residue(32*(1-t)*(3*(D*n/4)**2-3*R)*(D/4)/D**2,2)==1
    cnt+=1
for j in range(1,9):
 for m in range(1,103):
    if not m%3:continue
    local(F(m*3**j))
    n=3*j
    def f(v,x):return eq(3**(2*j)*v,1,3**(j+2)*x,3**(j+2)*x)/3**(2*n+2)
    r=[v for v in (1,2) if residue(f(v,0),3)==0]
    assert len(r)==1
    sol=[x for x in range(3) if residue(f(r[0],x)/3,3)==0]
    assert len(sol)==1
    X=3**(j+2)*sol[0];q=3**(2*j)*r[0]
    assert residue(3**(j+2)*((3*X**2-3*R+6*q*X)*(1-t)-3*q*(A-t*B))/3**(2*n+3),3)
    cnt+=1
print(cnt,"additional dyadic and triadic tests.")
