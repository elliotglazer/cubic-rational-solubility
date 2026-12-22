"""F_3 checks for C06. Counts test only the finite steps in result.md."""
from itertools import product
F=range(3)
V=list(product(F,repeat=2))
def add(x,y):
    return tuple((a+b)%3 for a,b in zip(x,y))
def mul(t,x):
    return tuple(t*a%3 for a in x)
def sym(x,y):
    return (x[0]*y[1]-x[1]*y[0])%3
z=(0,0)
def plane(c,h,U):
    return {(add(mul(a,c),mul(b,U)),add(mul(-a,h),mul(b,c))) for a,b in V}

def old_tests():
    # Fix a nonzero w by symplectic transitivity
    w=(0,1)
    n=m=0
    for c,g,h,U,T in product(V,repeat=5):
        if sym(T,c) or sym(add(T,U),g): continue
        if any(sym(add(T,mul(i,w)),add(g,mul(i,c))) for i in (1,2)): continue
        if (sym(c,w)+sym(U,g))%3 or (sym(c,g)-sym(h,w))%3: continue
        n+=1
        assert sym(w,g)==0
        if sym(h,w):
            m+=1
            assert sym(c,w)!=0 and sym(add(h,U),w)==0
            for a,b in V[1:]:
                assert any((-a*sym(w,h)+i*b*sym(w,c))%3 or
                           (i*a*sym(w,c)+b*sym(w,U))%3 for i in (1,2))
        if c[0] and U[0]==h[0]==0 and T!=z:
            assert False,"impossible good split site"
    print("Scalar and cup-compatible readings",n,"with h cup w nonzero",m)

def probe_tests():
    mats=set(product(F,repeat=4))
    bad=set(V)
    for i,j,U1,H1 in product((1,2),F,(1,2),(1,2)):
        c=(i,j); U=(0,U1); h=(0,H1)
        s,t=c,mul(-1,h)
        W=plane(c,h,U)
        assert (s,t) in W
        assert all(x!=z or y==z for x,y in W)
        mats={m for m in mats if (add(mul(m[0],s),mul(m[1],t)),
                                 add(mul(m[2],s),mul(m[3],t))) in W}
        bad={(a,b) for a,b in bad if not sym(add(mul(a,t),mul(b,s)),add(c,U))}
        W0=plane(c,h,z)
        assert (z,c) in W0 and (c,z) not in W0
        assert all((mul(k,c),mul(l,c)) not in W0 for k in (1,2) for l in F)
    assert mats=={(a,0,0,a) for a in F}
    assert bad=={z}
    print("probe coefficient matrices",sorted(mats),"joint excluded-test kernel",bad)

def alternating_test():
    count=0
    for a,b,c,d,e in product(F,repeat=5):
        if (a*d-b*c)%3==0: continue
        count+=1
        A=((0,e,a,b),(-e,0,c,d),(-a,-c,0,0),(-b,-d,0,0))
        assert not any(all(sum(r*t for r,t in zip(row,x))%3==0 for row in A)
                       for x in product(F,repeat=4) if any(x))
    print("invertible full alternating completions",count)

def dimension_test():
    for n,e in [(0,0),(1,0),(2,2)]:
        X=7+e;Y=6+2*n
        x=X-7+8-6;y=Y-6+8-7
        assert x==2+e and y==1+2*n
        assert [q for q in range(2*n,y+1) if (q-e)%2==0]==[2*n]
        print("surviving w directions",n,"preterminal",X,Y,"terminal",x,y)
if __name__=="__main__":
    old_tests()
    probe_tests()
    alternating_test()
    dimension_test()


def dependent_probes():
    tested=0
    for i,j,u0,k,l,u1 in product((1,2),F,(1,2),(1,2),F,(1,2)):
        matrices=set(product(F,repeat=4))
        lower=set(product(F,repeat=3))
        for ix,U,c in [(1,(0,u0),(i,j)),(2,(0,u1),(k,l))]:
            W=plane(c,z,U)
            C0=add(c,U)
            s,t=(c,z) if ix==1 else (U,c)
            assert (s,t) in W
            matrices={a for a in matrices if (add(mul(a[0],s),mul(a[1],t)),
                                            add(mul(a[2],s),mul(a[3],t))) in W}
            lower={(r,a,b) for r,a,b in lower if any(
                x==mul(r,t) and not sym(add(mul(a,t),add(mul(b,s),mul(2,y))),C0)
                for x,y in W)}
        assert lower=={(r,0,0) for r in F}
        assert matrices=={(a,b,0,a) for a,b in V}
        tested+=1
    print("dependent probe pairs checked",tested)

def dependent_indices():
    for d,delta in product(F,range(2)):
        m=d+delta
        for e in [0,max(0,2*m-2)]:
            X,Y=7-delta+e,6+d+m
            assert X-Y==1-2*m+e
            assert X-(7-delta)+8-6==2+e
            assert Y-6+8-(7-delta)==1+2*m
        D=3-2*m
        for f in [3,5,7,9]:
            if m:
                assert min(f+1-m,m-1)>=0 and (f+1-m)+(m-1)==f
                assert 1-2*f+2*(f+1-m)==D
                assert -D*(f-1)+D*f==D and abs(D)<=f and (f-D)%2==0
    print("all 6 dependent cases and both sign schedules passed")
if __name__=="__main__":
    dependent_probes()
    dependent_indices()


def equal_u_checks():
    w=(0,1)
    cnt=0
    types={}
    for c,g,h,U,T in product(V,repeat=5):
        if not sym(h,w): continue
        if sym(T,c) or sym(add(T,mul(-1,U)),g): continue
        if any(sym(add(add(T,U),mul(i,w)),add(g,mul(i,c))) for i in (1,2)): continue
        if (sym(c,w)+sym(U,g))%3 or (sym(c,g)-sym(h,w))%3: continue
        if (w,g) not in plane(c,h,U): continue
        cnt+=1
        assert sym(w,U)!=0
        assert sym(c,g)!=0
        assert sym(w,c)==sym(U,g) or (sym(w,c)-sym(U,g))%3==0
        for a,b in V[1:]:
            assert any((mul(a,w),mul(b,w)) not in plane(mul(i,c),h,U) for i in (1,2))
            assert any((mul(a,U),mul(b,U)) not in plane(mul(i,c),h,U) for i in (1,2))
        ext=[(a,b) for a,b in V if all((add(mul(i,g),mul(a,w)),mul(b,w)) in
                                      plane(mul(i,c),h,U) for i in (1,2))]
        assert len(ext)<=1 and all(a==0 and b for a,b in ext)
        types[tuple(ext)]=1+types.get(tuple(ext),0)
    print("u=U local nonzero pressure choices",cnt,"admissible additional rows",types)
    for c,h in product(V,V):
        if not sym(c,h):continue
        W=plane(c,h,z)
        s,t=c,mul(-1,h)
        assert (s,t) in W
        assert all(x!=t for x,y in W)
        mats={(a,b,r,d) for a,b,r,d in product(F,repeat=4) if
             (add(mul(a,s),mul(b,t)),add(mul(r,s),mul(d,t))) in W}
        assert mats=={(a,0,r,a) for a,r in V}
if __name__=="__main__":
    equal_u_checks()
