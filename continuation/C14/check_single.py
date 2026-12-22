"""Finite models for single-active.md §5. No assertions about arithmetic."""
from random import Random
from check import rank, null, linear, dot
from check_branch import combine, neg, solve


def witness(donor, three_slopes, independent_b, sign, seed):
    slopes = [0, 1, 2 if three_slopes else 0, 1, 1, 0, 0]
    m = len(slopes)
    sites = ['C']*m + ['Z*']
    if donor == 'toric':
        sites += ['Z0']
    else:
        sites += ['G']
    sites += ['J'] + ['F']*17
    n = 2*len(sites) + int(donor == 'toric')
    # The final formal 1-dimensional local summand has D=L=0
    # in the additional-toric case, so both branches have dE=1,dB=0.
    zero = [0]*n
    def A(i,u,t):
        w = zero.copy()
        w[2*i:2*i+2] = [u%3,t%3]
        return w
    def O(i,u,t):
        return A(i,t,-u)
    alpha,beta,gamma,tau,sigma,b,y,cf,cg,ct,h0,ky,nu,xi = [
        zero.copy() for _ in range(14)]
    L,D,E,G,P,F = [],[],[],[],[],[]
    for i,kind in enumerate(sites):
        r = slopes[i] if i<m else 0
        a = A(i,0,1)
        t = O(i,0,1)
        if kind == 'C':
            D.append(a)
            G.append(t)
            w = int(i==3) - int(i==4)
            alpha = linear(alpha,a)
            beta = linear(beta,a,r)
            gamma = linear(gamma,a,w)
            tau = linear(tau,t)
            sigma = linear(sigma,t)
            y = linear(y,t,r)
            ky = linear(ky,t,r*r)
            cf = linear(cf,t,-r)
            ct = linear(ct,t,-w)
            L += [neg(t)+a+zero,zero+zero+a]
            P += [O(i,1,0)+A(i,1,0)+zero]
        elif kind in ('Z*','Z0'):
            u = A(i,1,0)
            t0 = O(i,1,0)
            D.append(u)
            G.append(t0)
            if kind == 'Z*':
                beta = linear(beta,u)
                cf = linear(cf,t0,-1)
                cg = linear(cg,t0,-sign)
            else:
                h0 = linear(h0,t0,-sign)
            L += [neg(t0)+u+zero,O(i,-sign,0)+zero+u]
            P += [t+a+A(i,0,sign)]
        elif kind == 'G':
            D.append(a)
            E.append(t)
            G.append(t)
            L += [t+zero+zero, zero+a+zero]
            xi = linear(xi,O(i,1,0))
        else:
            D.append(a)
            e = O(i,int(kind=='F'),1)
            E.append(e)
            G.append(e)
            tau = linear(tau,t)
            sigma = linear(sigma,e)
            L += [e+zero+zero, zero+a+zero, zero+zero+a]
            if kind == 'J':
                y = linear(y,t)
            else:
                j = len(F)
                F.append(i)
                if j in (0,1):
                    gamma = linear(gamma,a,1 if j==0 else -1)
                if j==2:
                    nu = linear(nu,e)
                if independent_b and j in (3,4):
                    b = linear(b,O(i,1,0))
                if j==5:
                    xi = linear(xi,t)
    L += P
    p = len(P)
    assert rank(E+[sigma,y,cg,ct,cf]) == len(E)+4
    assert rank(E+[sigma,y,cg,ct,ky]) == len(E)+4+int(three_slopes)
    assert rank(E+[linear(linear(cf,y),cg,-sign)]) == len(E)
    R = [alpha,beta,gamma]
    ann = [tau,sigma,y]
    if independent_b:
        ann += [b]
    if three_slopes:
        nu = linear(nu,ky)
        ann += [nu]
    if donor=='g':
        ann += [xi]
    assert rank(ann) == len(ann)
    assert all(not dot(v,e) for v in R for e in ann)
    assert all(not dot(v,e) for v in R[:2] for e in G)
    A1 = [zero+tau+zero,zero+y+zero,zero+zero+tau,zero+zero+y]
    K = [combine(c,P)[:n] for c in null(
        [[dot(v,z) for z in P] for v in A1],p)]
    assert len(K) == p-2
    k = next(i for i,v in enumerate(K) if dot(beta,v))
    K[0],K[k] = K[k],K[0]
    cuts = [cg,ct] + ([h0] if donor=='toric' else [])
    tests = []
    count=p-int(donor=="g")
    for j in range(count):
        fresh = [O(i,0,1) for i in F[7:7+count]]
        constraints = ann + fresh
        rhs = [0]*len(ann) + [int(k==j) for k in range(count)]
        if j < len(cuts):
            constraints += E+[ky]+cuts
            rhs += [0]*(len(E)+1)+[int(k==j) for k in range(len(cuts))]
        else:
            constraints += G + K
            rhs += [0]*len(G)+[int(i==1+j-len(cuts)) for i in range(len(K))]
        tests.append(solve(constraints,rhs,n))
    Y = R[:2]+tests
    assert len(Y)==count+2
    assert rank(Y+D) == len(D)+len(Y)-2
    assert all(not dot(v,e) for v in Y for e in E)
    assert rank([[dot(v,t) for t in K] for v in [beta]+tests[len(cuts):]]) == len(K)
    assert rank([[dot(v,t) for t in cuts] for v in tests]) == len(cuts)
    random = Random(seed)
    avail = null(ann,n)
    for attempt in range(500):
        H = R+tests
        H += [combine([random.randrange(3) for _ in avail],avail)
              for _ in range(n-len(D)+1-len(H))]
        if len(H)!=rank(H) or rank(H+D)!=n-2:
            continue
        J = null(H,n)
        if rank(J+E)==len(J)+len(E):
            break
    else:
        raise AssertionError("No simultaneous section")
    assert rank(J+E+[cg]) == len(J)+len(E)+1
    if donor=='toric':
        assert rank(J+E+[cg,h0]) == len(J)+len(E)+2
    assert rank(null(J+E,n)+Y) == len(Y)
    B = ([v+zero+zero for v in J]+[zero+v+zero for v in H]
         +[zero+zero+v for v in H])
    target = [sigma+neg(alpha)+zero, zero+zero+alpha,
              y+neg(beta)+linear(zero,beta,sign), zero+zero+gamma]
    assert rank(B+target)==len(B)
    assert rank(L+target)==len(L)
    assert rank(B+L)==3*n-4
    assert len(B)+len(L)==3*n
    rows_A = null(B+L,3*n)
    A = [neg(alpha)+neg(tau)+zero,zero+zero+tau,zero+zero+y]
    if donor == 'g':
        A += [zero+zero+xi]
        primary = zero+zero+A_global_g_shift(n,m+1)
    else:
        primary = linear(ky,h0)+zero+zero
    assert rank(rows_A+A)==len(rows_A)==4
    assert rank(A)==len(A)
    assert any(dot(v,primary) for v in rows_A)
    return len(Y),attempt+1


def A_global_g_shift(n,i):
    w = [0]*n
    w[2*i+1]=1
    return w


if __name__ == '__main__':
    for mode in ('toric','g'):
        checks=[witness(mode,q,b,k,seed) for q in (False,True)
                for b in (False,True) for k in (1,-1) for seed in (7,23)]
        print(mode,len(checks),tuple(map(max,zip(*checks))))
