exec(open('phi_identity.py').read().split('A_inv=')[0])
t=s; i=Laurent({(0,0,0,0,-1):1})
def fmt(p):
    for a,b in sorted(p.d.items(),key=lambda a:a[0][::-1]):print(str(b),''.join(str(k)+'^'+str(m)+' ' for k,m in zip('ABqut',a) if m),end='+')
    print()
x,y,z=3*t,3*t*t,-1-t**3
L=F(4,3)*(B*x+A*y)+F(8,9)*z
Q=A*x*x+B*y*y-z*z
a=-F(1,3)*x*z*i**2
b=-F(1,3)*Q*i**2+2*B*y+F(2,9)*z*(y*y+x*z)*i**3
c=F(2,9)*z*Q*i**3+L
S=1-t**6+9*A*t*t-9*B*t**4
if __name__=='__main__':
    for p in [a,b,c,b**2-4*a*c,S**2, b+F(1,3)*S*i*i,b-F(1,3)*S*i*i]:fmt(p)
M=q
P=[x,y,z,Laurent(0)]
v=[-F(1,3)*t**5,-F(1,3)+3*A*t**2-3*B*t**4,F(5,9)*t-2*B*t**2-3*A*t**3+F(5,9)*t**4+B*t**5,t+t**4]
v0=[-F(1,3)-t**3,-t-F(1,3)*t**4,-A*t+F(4,3)*t**2-B*t**3,t**2]
def cub(X,Y,Z,W):
    return X**3+Y**3+3*X*Y*Z+3*W*(A*X*X+B*Y*Y-Z*Z)+W**2*(4*(B*X+A*Y)+F(8,3)*Z)+M*W**3
for v1 in (v,v0):
    assert not (cub(*(x+u*y for x,y in zip(P,v1)))-u**3*cub(*v1)).d
if __name__=='__main__':
    fmt(cub(*v))
    fmt(cub(*v0))

def deriv(p):
    return Laurent({(a,b,q,u,i-1):v*i for (a,b,q,u,i),v in p.d.items() if i!=0})
def grad(x,y,z,w):
    return [3*(x*x+y*z)+6*A*x*w+4*B*w*w,
            3*(y*y+x*z)+6*B*y*w+4*A*w*w,
            3*x*y-6*w*z+F(8,3)*w*w,
            3*(A*x*x+B*y*y-z*z)+8*w*(B*x+A*y)+F(16,3)*w*z+3*M*w*w]
def dot(P,Q):return sum(x*y for x,y in zip(P,Q))
PT=[deriv(x) for x in P]
dv=grad(*v)
H=dot(PT,[a-b-c for a,b,c in zip(grad(*(x+y for x,y in zip(P,v))),grad(*P),dv)])
Q0=dot(PT,dv)
test=[Q0*x-H*y for x,y in zip(P,v)]
if __name__=='__main__':
    for j,x in enumerate(test):
        print('column',j)
        print(sorted((a,b,c,i,int(v*729)) for (a,b,c,u,i),v in x.d.items() if i in (0,1,2,3,12,13,14,15)))
