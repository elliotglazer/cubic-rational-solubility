"""Checks of auxiliary.md. Includes negative decrement and fresh ray prime."""
from random import Random
from check import rank, null, linear, dot, rref
from check_branch import combine, neg, solve


def witness(donor, sign, active_b, seed):
    slopes = [0, 1, 2, 1, 1]
    bs = [0, 0, 0, 1, 1]  # simultaneous repetitions rule out affine y
    m = len(slopes)
    sites = ['C']*m + ['Z*'] + (['Z0'] if donor == 'toric' else ['G'])
    profile = [(1,0,0,0,0)]*2 + [(2,0,0,0,0)]*2 + [(2,1,0,0,0)]*2
    profile += [(1,0,0,0,1), (0,0,0,1,0), (0,0,1,0,0), (0,1,0,0,0),
                (1,1,1,0,0), (0,1,1,0,0)]
    profile += [(0,0,0,0,0)]*16
    sites += ['u'] + ['F']*len(profile)
    n = 2*len(sites) + 1 + int(donor == 'toric')
    empty = [0]*n
    def A(i,u,t):
        w = empty.copy()
        w[2*i:2*i+2] = [u%3,t%3]
        return w
    def O(i,u,t):
        return A(i,t,-u)
    alpha,beta,gamma,tau,sigma,b,y,cf,cg,ct,h0,nu,h,psi,x1,x2 = [
        empty.copy() for _ in range(16)]
    L,D,Dp,E,G,P,F = [],[],[],[],[],[],[]
    for i,kind in enumerate(sites):
        a = A(i,0,1)
        t = O(i,0,1)
        if kind == 'C':
            r, c = slopes[i], bs[i]
            D.append(a)
            Dp.append(a)
            G.append(t)
            w = int(i==3) - int(i==4)
            alpha = linear(alpha,a)
            beta = linear(beta,a,r)
            gamma = linear(gamma,a,w)
            tau = linear(tau,t)
            sigma = linear(sigma,t)
            y = linear(y,t,r-c)
            h = linear(h,t,r)
            b = linear(b,t,c)
            nu = linear(nu,t,r*r-c*c)
            cf = linear(cf,t,-r)
            ct = linear(ct,t,-w)
            L += [neg(t)+a+empty,empty+empty+a]
            P += [O(i,1,0)+A(i,1,0)+empty]
        elif kind in ('Z*','Z0'):
            u = A(i,1,0)
            t0 = O(i,1,0)
            D.append(u)
            Dp.append(u)
            G.append(t0)
            if kind == 'Z*':
                beta = linear(beta,u)
                b = linear(b,t0,active_b)
                cf = linear(cf,t0,-1)
                cg = linear(cg,t0,-sign)
            else:
                h0 = linear(h0,t0,-sign)
            L += [neg(t0)+u+empty,O(i,-sign,0)+empty+u]
            P += [t+a+A(i,0,sign)]
        else:
            D.append(a)
            e = O(i,int(kind=='F'),1)
            E.append(e)
            G.append(e)
            L += [e+empty+empty, empty+a+empty]
            if kind!='G':
                L += [empty+empty+a]
            if kind=='F':
                j = len(F)
                F.append(i)
                q,c,d,l,s = profile[j]
                Dp.append(A(i,q,1))
                tau = linear(tau,t)
                sigma = linear(sigma,e)
                y = linear(y,t,d)
                b = linear(b,O(i,c,0))
                h = linear(h,e,s)
                nu = linear(nu,O(i,d*c+l,l))
                psi = linear(psi,O(i,q,0))
                if j<2:
                    gamma = linear(gamma,a,(-1)**j)
                if j in (2,3):
                    x1 = linear(x1,Dp[-1],(-1)**j)
                if j in (4,5):
                    x2 = linear(x2,Dp[-1],(-1)**j)
            elif kind=='u':
                Dp.append(A(i,1,0))
                psi = linear(psi,O(i,1,0))
            else:
                Dp.append(a)
    r = empty.copy()
    r[2*len(sites)] = 1
    Dp.append(r)
    E.append(r)
    G.append(r)
    tau = linear(tau,r)
    sigma = linear(sigma,r)
    psi = linear(psi,r,-1)
    L += [r+empty+empty] + P
    p = len(P)
    assert rank(E+[sigma,h,cg,ct,cf]) == len(E)+4
    assert rank(E+[linear(linear(cf,h),cg,-sign)]) == len(E)
    R = [alpha,beta,gamma]
    Rp = [alpha,beta,x1,x2]
    ann = [tau,sigma,b,y,h,nu,psi]
    assert rank(ann) == len(ann)
    assert all(not dot(v,e) for v in R+Rp for e in ann)
    assert rank(ann+E)==len(ann)+len(E)
    assert rank([[dot(a,d) for d in D] for a in ann])==5
    assert rank([[dot(a,d) for d in Dp] for a in ann])==5
    assert all(not dot(v,e) for v in R[:2] for e in G)
    A1 = [empty+tau+empty,empty+y+empty,empty+empty+tau,empty+empty+y]
    K = [combine(c,P)[:n] for c in null(
        [[dot(v,z) for z in P] for v in A1],p)]
    assert len(K) == p-2
    k = next(i for i,v in enumerate(K) if dot(beta,v))
    K[0],K[k] = K[k],K[0]
    cuts = [cg,ct] + ([h0] if donor=='toric' else [])
    tests = []
    count = p-int(donor=='g')
    for j in range(count):
        fresh = [O(i,0,1) for i in F[12:12+count]]
        constraints = ann + fresh
        rhs = [0]*len(ann) + [int(k==j) for k in range(count)]
        if j < len(cuts):
            constraints += E+cuts
            rhs += [0]*len(E)+[int(k==j) for k in range(len(cuts))]
        else:
            constraints += G + K
            rhs += [0]*len(G)+[int(i==1+j-len(cuts)) for i in range(len(K))]
        tests.append(solve(constraints,rhs,n))
    Y = R[:2]+tests
    assert len(Y)==count+2
    assert rank(Y+D)==len(D)+len(Y)-2
    assert all(not dot(v,e) for v in Y for e in E)
    fixed = R+[x1,x2]+tests
    if donor=='g':
        # A ramified active input on g must have zero prescribed donor entry.
        active = A(m,0,1)
        e1 = O(F[23],1,1)
        e2 = O(F[24],1,1)
        e3 = O(F[25],1,1)
        constraints = ann + [e1,e2,e3]
        vals = [-dot(v,active) for v in ann]+[1,-1,0]
        payment = solve([[dot(v,w) for w in D] for v in constraints],
                        vals,len(D))
        lift = linear(active, combine(payment,D))
        assert lift[2*m+3]==0
        extra = linear(linear(A(F[25],1,0),A(F[26],1,0),-1),
                       linear(A(F[25],0,2),A(F[26],0,2),-1))
        extra = linear(extra,A(m+1,0,1))
        fixed += [lift,extra]
    assert all(not dot(v,e) for v in fixed for e in ann)
    assert rank(fixed+D)==len(D)+len(fixed)-3
    assert rank(fixed+Dp)==len(Dp)+len(fixed)-4
    assert rank([[dot(v,e) for e in E] for v in fixed])==len(fixed)-len(Y)
    random = Random(seed)
    avail = null(ann,n)
    # Pick a complement once and sample independent random lift corrections.
    free = []
    base = list(fixed)
    pivots = rref(base+D)
    for x in avail:
        y0 = x.copy()
        for j,v in pivots.items():
            if y0[j]:
                y0 = linear(y0,v,-y0[j])
        if any(y0):
            free.append(x)
            pivots = rref(base+free+D)
    assert len(fixed)+len(free)==n-len(D)+1
    fibre = [combine(c,D) for c in null(
        [[dot(v,e) for v in D] for e in ann],len(D))]
    for trial in range(128):
        H = fixed + [linear(x,combine([random.randrange(3) for _ in fibre],fibre))
                     for x in free]
        if rank(H+Dp)!=n-2:
            continue
        J = null(H,n)
        if rank(J+E)==len(J)+len(E):
            break
    else:
        raise AssertionError("no section")
    assert rank(H+D)==n-2
    assert rank(H+Rp)==len(H)
    assert rank(J+[h,linear(tau,psi)])==len(J)
    assert rank(J+E+cuts)==len(J)+len(E)+len(cuts)
    B = ([v+empty+empty for v in J]+[empty+v+empty for v in H]
         +[empty+empty+v for v in H])
    target = [sigma+neg(alpha)+empty, empty+empty+alpha,
              h+neg(beta)+linear(empty,beta,sign), empty+empty+gamma]
    assert rank(B+target)==len(B)
    assert rank(L+target)==len(L)
    assert rank(B+L)==3*n-4
    assert len(B)+len(L)==3*n
    rows_A = null(B+L,3*n)
    A0 = [neg(alpha)+neg(tau)+empty,empty+empty+tau,empty+empty+y]
    assert rank(rows_A+A0)==len(rows_A)==4
    if donor=='g':
        primary = empty+empty+A(m+1,0,1)
    else:
        primary = h0+empty+empty
    assert any(dot(v,primary) for v in rows_A)
    return len(Y),trial+1


if __name__ == '__main__':
    for mode in ('toric','g'):
        checks = [witness(mode,k,b,seed) for k in (1,-1) for b in range(3)
                  for seed in (7,23)]
        print(mode,len(checks),tuple(map(max,zip(*checks))))
