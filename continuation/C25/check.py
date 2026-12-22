"""Local charts modulo p^3 and F3 linear algebra checks for C25."""
from itertools import product

def split_test(p):
    m=p**3
    cubes={pow(i,3,m) for i in range(1,p)}
    def exp(x): return 2 if x%p**2==0 and x%m else 0 if x%p else 9
    def div(a,b): return a*pow(b,-1,m)%m
    def cls(a): return pow(a,(p-1)//3,p)
    count=0
    # Reduced angular constants: A=(A,1), B=(B,1) for plus,
    # B=(B,B) for minus.  Test all unit residue representatives.
    for eps, A,B in product((1,-1), range(1,p),range(1,p)):
        b1,b2=B,1 if eps==1 else B
        found=set()
        expected={0} if cls(B)==1 else set()
        if cls(A*(B if eps==1 else B**2))==1: expected.add(1)
        if cls(div(A,B if eps==1 else B**2))==1: expected.add(2)
        if not expected: continue
        for q1,q2,s1,s2 in product(cubes, repeat=4):
            u,v,x,y=div(q1,A*b1),div(q2,b2),div(s1*b1,A),s2*b2%m
            def outputs(u,v,x,y):
                if eps==1:return u-v,x-y,x*v-y*u
                return u+y,v+x,u*v-x*y
            f=outputs(u,v,x,y)
            if sum(d%p==0 for d in f)!=1: continue
            # Lift the specified output on its residue solution.
            i=next(i for i,d in enumerate(f) if d%p==0)
            a=(1,2,0)[i]
            if a in found: continue
            coord=0 if i in (0,2) else (2 if eps==1 else 1)
            inp=[u,v,x,y]
            for h in range(p*p):
                t=inp.copy(); t[coord]=t[coord]*pow(1+p*h,3,m)%m
                e=tuple(map(exp,outputs(*t)))
                if e[i]==2 and e.count(0)==2:
                    found.add(a); break
            if found==expected: break
        assert found==expected,(eps,p,A,B,expected,found)
        count+=1
    print('split',p,count,'charts with at least one admissible nonunit output')

def inert_test(p):
    m=p**3
    def mul(x,y):a,b=x;c,d=y;return ((a*c-3*b*d)%m,(a*d+b*c)%m)
    def cb(x):return mul(x,mul(x,x))
    def norm(x): return (x[0]**2+3*x[1]**2)%m
    def bar(x):return x[0],-x[1]%m
    def dv(x,y):return mul(mul(x,bar(y)),(pow(norm(y),-1,m),0))
    def two(x):return x%p**2==0 and x%m!=0
    units=[x for x in product(range(p),repeat=2) if norm(x)%p]
    cnt=0
    # Local cube classes b=[A/bar A]=0 permit A,B scalar
    # times cubes. Use general cube input and scalar components in both signs.
    for a,b in product(range(1,p),repeat=2):
        A,B=(a,0),(b,0)
        for q in units:
            U=dv(cb(q),mul(A,B)); V=dv(mul(B,cb(mul(q,(1,p*p)))),A)
            if U[1]%p and V[1]%p and two(mul(V,bar(U))[1]): break
        else:raise ValueError('plus')
        # Solve N(s/q)^3=B^{-4} modulo p^3. For p=2 mod 3
        # every scalar unit is a cube, allowing s/q scalar.
        root=pow(b,pow(3,-1,(p-1)*p*p),m)
        s0=(pow(root,-2,m),0)
        U=dv((1,0),mul(A,B)); V=dv(mul(B,cb(mul(s0,(1+p*p,0)))),A)
        assert (U[0]+V[0])%p and two(norm(U)-norm(V))
        cnt+=2
    print('inert',p,cnt,'order-two charts')

def dimension_test():
    # V full. Unknowns for a class modulo torsion are y' on v1,v2,v3 and w.
    # Three axis tests uniquely set y' from w. Independently enumerate
    # first derivatives of the (r,t) block on the rotation kernel.
    n=0
    for a,b,c in product(range(3),repeat=3):
        if (a*c+b*b)%3==0: continue
        good=[]
        for e,r,t in product(range(3), repeat=3):
            if (a*r+b*t)%3 or (-b*r+c*t)%3: continue
            good.append((e,r,t))
        assert good==[(0,0,0),(1,0,0),(2,0,0)]
        n+=1
    print('invertible self-adjoint blocks',n)
    for eps,delta in product((1,-1),repeat=2):
        m=1+(eps==-1)+(eps*delta==1)
        assert (3-2*m)%2
        print('epsilon delta m_plus parity_shift',eps,delta,m,3-2*m)

for p in (7,13):split_test(p)
for p in (5,11,17):inert_test(p)
dimension_test()
