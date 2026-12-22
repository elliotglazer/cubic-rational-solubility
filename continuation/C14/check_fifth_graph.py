"""Finite simultaneous tests of fifth.md §6.
No arithmetic existence, fourth tests or distribution inputs are inferred.
"""
from random import Random
from check import rank, null, linear, dot
from check_branch import combine, neg, solve


def witness(rstar, h, sign, donor, seed):
    # C = coupled ordinary. A = active. Z = missing f donor.
    # J = common scalar y pivot. F = direct new supplementary.
    r0, r1 = [(rstar+j)%3 for j in (1,2)]
    slopes = [r0, r1, rstar, r0, r0, r1, r1]
    bvalues = [0,0,-h,h,h,0,0]
    m = len(slopes)
    sites = ['C'] * m + ['A'] + ['Z']*donor + ['J'] + ['F']*20
    n = 2*len(sites)+1-donor
    zero = [0]*n
    def coord(i, u, t, dual=False):
        x = zero.copy()
        x[2*i:2*i+2] = [t % 3, -u % 3] if dual else [u % 3, t % 3]
        return x

    def A(i, u, t):
        return coord(i, u, t)
    def O(i, u, t):
        return coord(i, u, t, True)

    alpha, beta, gamma, tau, sigma, y, b, psi, cf, cg, ct = [
        zero.copy() for _ in range(11)]
    D, E, G, L, P, fresh = [], [], [], [], [], []
    A0, B0 = 1-rstar*rstar,-rstar-h
    for i,kind in enumerate(sites):
        t = O(i,0,1)
        a = A(i,0,1)
        if kind=='C':
            r = slopes[i]
            u = bvalues[i]
            s = r-u
            assert not (r*r-u*u-A0-B0*r-h*s)%3
            D.append(a)
            alpha = linear(alpha,a)
            beta = linear(beta,a,r)
            cf = linear(cf,t,-r)
            if i in (3,4):
                j = 1 if i==3 else -1
                gamma = linear(gamma,a,j)
                ct = linear(ct,t,-j)
            tau = linear(tau,t)
            sigma = linear(sigma,t)
            y = linear(y,t,s)
            b = linear(b,t,u)
            psi = linear(psi,t,r*u)
            G.append(t)
            P.append(O(i,1,0)+A(i,1,0)+zero)
            L += [neg(t)+a+zero,zero+zero+a]
        elif kind=='A':
            u = A(i,1,0)
            t0 = O(i,1,0)
            D.append(u)
            G.append(t0)
            beta = linear(beta,u)
            b = linear(b,t0,sign)
            psi = linear(psi,t0)
            cf = linear(cf,t0,-1)
            cg = linear(cg,t0,-sign)
            L += [neg(t0)+u+zero,O(i,-sign,0)+zero+u]
            P += [t+a+A(i,0,sign)]
        else:
            D.append(a)
            e = O(i,int(kind=='F'),1)
            E.append(e)
            G.append(e)
            L += [e+zero+zero,zero+zero+a]
            if kind=='Z':
                continue
            L += [zero+a+zero]
            tau = linear(tau,t)
            sigma = linear(sigma,e)
            if kind=='J':
                y = linear(y,t)
            else:
                j = len(fresh)
                fresh.append(i)
                if j in (0,1):
                    gamma = linear(gamma,a,1 if not j else -1)
                if j==2:
                    b = linear(b,O(i,1,0))
                if j==3:
                    psi = linear(psi,O(i,1,0))
    L += P
    p = len(P)
    R = [alpha,beta,gamma]
    assert rank(E+[sigma,y,cf,cg,ct])==len(E)+5
    ann = [tau,sigma,y,b,psi]
    assert rank(ann)==len(ann)
    assert all(not dot(v,e) for v in R for e in ann)
    assert all(not dot(v,e) for v in R[:2] for e in G)
    rows = [[dot(v,u) for u in P] for v in (zero+tau+zero,zero+y+zero)]
    assert rank(rows)==2
    section = [int(i==5)-int(i==6) for i in range(p)]
    K = [combine(c,P)[:n] for c in null(rows+[section]*donor,p)]
    assert len(K)==p-2-donor
    k = next(i for i,v in enumerate(K) if dot(beta,v))
    K[0],K[k] = K[k],K[0]
    tests = []
    cuts = [cf,cg,ct]
    for j in range(p-donor):
        private = [O(i,0,1) for i in fresh[5:5+p-donor]]
        restrictions = ann+private
        rhs = [0]*len(ann)+[int(i==j) for i in range(len(private))]
        if j<3:
            restrictions += E+cuts
            rhs += [0]*len(E)+[int(i==j) for i in range(3)]
        else:
            restrictions += G+K
            rhs += [0]*len(G)+[int(i==j-2) for i in range(len(K))]
        tests.append(solve(restrictions,rhs,n))
    Y = R[:2]+tests
    assert len(Y)==p+2-donor
    assert rank(Y+D)==len(D)+len(Y)-2
    assert all(not dot(v,e) for v in Y for e in ann+E)
    assert rank([[dot(v,x) for x in K] for v in Y[1:2]+tests[3:]])==len(K)
    assert rank([[dot(v,x) for x in cuts] for v in Y])==3
    fixed = R+tests
    if donor:
        for j,c in enumerate(null(rows,p)):
            x = combine(c,P)[n:2*n]
            x = linear(x,A(m+1,0,1),dot(c,section))
            free = [A(i,0,1) for i in fresh]
            restrictions = ann+[O(i,1,1) for i in fresh[13:19]]
            rhs = [-dot(v,x) for v in ann]+[int(k==j) for k in range(6)]
            change = solve([[dot(v,f) for f in free] for v in restrictions],
                           rhs,len(free))
            x = linear(x,combine(change,free))
            fixed.append(x)
    assert rank(D+fixed)==len(D)+len(fixed)-3
    assert rank([[dot(v,e) for e in E] for v in fixed])==len(fixed)-len(Y)
    random = Random(seed)
    avail = null(ann,n)
    for attempt in range(200):
        H = fixed+[combine([random.randrange(3) for x in avail],avail)
                   for _ in range(n-len(D)+1-len(fixed))]
        if rank(H)!=len(H) or rank(H+D)!=n-2:
            continue
        J = null(H,n)
        if rank(J+E)==len(J)+len(E):
            break
    else:
        raise AssertionError("No simultaneous section")
    assert rank(null(J+E,n)+Y)==len(Y)
    assert rank(J+E+cuts)==len(J)+len(E)+3
    B = ([v+zero+zero for v in J]+[zero+v+zero for v in H]
         +[zero+zero+v for v in H])
    wanted_B = [sigma+neg(alpha)+zero,zero+zero+alpha,zero+zero+gamma]
    wanted_A = [neg(alpha)+neg(tau)+zero,zero+zero+tau,zero+zero+y]
    assert rank(B+wanted_B)==len(B)
    assert rank(L+wanted_B)==len(L)
    assert all(not dot(v,t) for v in wanted_A for t in L+B)
    assert rank(wanted_A)==rank(wanted_B)==3
    assert rank(B+L)==3*n-3
    assert len(B)+len(L)==3*n
    return len(Y),attempt+1


if __name__=='__main__':
    for q in (0,1):
        checks = [witness(r,h,k,q,seed) for r in range(3) for h in (1,-1)
                  for k in (1,-1) for seed in (7,23)]
        print("f deficit",q,len(checks),tuple(map(max,zip(*checks))))
