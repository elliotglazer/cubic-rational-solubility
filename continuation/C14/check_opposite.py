"""Finite tests for opposite.md §§2,4. Checks first spaces only."""
from random import Random
from check import rank, null, linear, dot
from check_branch import combine, neg, solve


def witness(rstar, h, sign, ordered_alpha, seed):
    # C coupled, A active, X positive g-input donor, J common y pivot,
    # F direct supplementary. At X the extra g input is detected by z.
    r0, r1 = [(rstar+j)%3 for j in (1,2)]
    slopes = [r0,r1,rstar,r0,r0,r1,r1,rstar,rstar]
    bvalues = [0,0,-h,h,h,0,0,-h,-h]
    m = len(slopes)
    sites = ['C']*m+['A','X','J']+['F']*20
    n = 2*len(sites)
    zero = [0]*n
    def A(i,u,t):
        x = zero.copy()
        x[2*i:2*i+2] = [u%3,t%3]
        return x
    def O(i,u,t):
        return A(i,t,-u)
    alpha,beta,gamma,tau,sigma,y,z,w,b,psi,cf,cg,ct = [
        zero.copy() for _ in range(13)]
    D,E,G,L,P,fresh = [],[],[],[],[],[]
    for i,kind in enumerate(sites):
        t = O(i,0,1)
        a = A(i,0,1)
        if kind=='C':
            r = slopes[i]
            d = bvalues[i]
            s = r-d
            D.append(a)
            alpha = linear(alpha,a)
            beta = linear(beta,a,r)
            cf = linear(cf,t,-r)
            if i in (3,4) and not ordered_alpha:
                j = 1 if i==3 else -1
                gamma = linear(gamma,a,j)
                ct = linear(ct,t,-j)
            if i in (5,6):
                z = linear(z,t,1 if i==5 else -1)
            if i in (7,8) and not ordered_alpha:
                w = linear(w,t,1 if i==7 else -1)
            tau = linear(tau,t)
            sigma = linear(sigma,t)
            y = linear(y,t,s)
            b = linear(b,t,d)
            psi = linear(psi,t,r*d)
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
            if ordered_alpha:
                y = linear(y,t0,-1)
            else:
                w = linear(w,t0)
            cf = linear(cf,t0,-1)
            cg = linear(cg,t0,-sign)
            L += [neg(t0)+u+zero,O(i,-sign,0)+zero+u]
            P += [t+a+A(i,0,sign)]
        else:
            D.append(a)
            e = O(i,int(kind=='F'),1)
            E.append(e)
            G.append(e)
            L += [e+zero+zero,zero+zero+a,zero+a+zero]
            if kind=='X':
                z = linear(z,t)
                P += [zero+zero+A(i,1,0)]
                continue
            tau = linear(tau,t)
            sigma = linear(sigma,e)
            if kind=='J':
                y = linear(y,t)
            else:
                j = len(fresh)
                fresh.append(i)
                if j in (0,1) and not ordered_alpha:
                    gamma = linear(gamma,a,1 if not j else -1)
                if j==2:
                    b = linear(b,O(i,1,0))
                if j==3:
                    psi = linear(psi,O(i,1,0))
                if j==4:
                    z = linear(z,t)
                if j==5 and not ordered_alpha:
                    w = linear(w,t)
    L += P
    p = len(P)
    R = [alpha,beta] if ordered_alpha else [alpha,beta,gamma]
    odd = [tau,y,z] if ordered_alpha else [tau,y,z,w]
    cuts = [cf,cg] if ordered_alpha else [cf,cg,ct]
    ann = odd+[sigma,b,psi]
    assert rank(E+[sigma,y]+cuts)==len(E)+2+len(cuts)
    assert rank(ann)==len(ann)
    assert all(not dot(v,e) for v in R for e in ann)
    assert all(not dot(v,e) for v in R[:2] for e in G)
    rows = [[dot(v,u) for u in P] for x in odd
            for v in (zero+x+zero,zero+zero+x)]
    assert rank(rows)==len(odd)+2
    K = [combine(c,P)[:n] for c in null(rows,p)]
    assert len(K)==p-len(odd)-2
    k = next(i for i,v in enumerate(K) if dot(beta,v))
    K[0],K[k] = K[k],K[0]
    tests = []
    for j in range(p-4):
        private = [O(i,0,1) for i in fresh[6:6+p-4]]
        restrictions = ann+private
        rhs = [0]*len(ann)+[int(i==j) for i in range(len(private))]
        if j<len(cuts):
            restrictions += E+cuts
            rhs += [0]*len(E)+[int(i==j) for i in range(len(cuts))]
        else:
            restrictions += G+K
            rhs += [0]*len(G)+[int(i==j-len(cuts)+1) for i in range(len(K))]
        tests.append(solve(restrictions,rhs,n))
    Y = R[:2]+tests
    assert len(Y)==p-2
    assert rank(Y+D)==len(D)+len(Y)-2
    assert all(not dot(v,e) for v in Y for e in ann+E)
    assert rank([[dot(v,x) for x in K] for v in Y[1:2]+tests[len(cuts):]])==len(K)
    assert rank([[dot(v,x) for x in cuts] for v in Y])==len(cuts)
    fixed = R+tests
    assert rank(D+fixed)==len(D)+len(fixed)-len(R)
    assert rank([[dot(v,e) for e in E] for v in fixed])==len(fixed)-len(Y)
    random = Random(seed)
    avail = null(ann,n)
    for attempt in range(200):
        H = fixed+[combine([random.randrange(3) for x in avail],avail)
                   for _ in range(n-len(D)-1-len(fixed))]
        if rank(H)!=len(H) or rank(H+D)!=n-len(odd):
            continue
        J = null(H,n)
        if rank(J+E)==len(J)+len(E):
            break
    else:
        raise AssertionError("No simultaneous section")
    assert rank(null(J+E,n)+Y)==len(Y)
    assert rank(J+E+cuts)==len(J)+len(E)+len(cuts)
    B = ([v+zero+zero for v in J]+[zero+v+zero for v in H]
         +[zero+zero+v for v in H])
    wanted_B = [sigma+neg(alpha)+zero,zero+zero+alpha]
    wanted_A = [neg(alpha)+neg(tau)+zero,zero+zero+tau]
    if not ordered_alpha:
        wanted_B += [zero+zero+gamma]
        wanted_A += [zero+zero+y]
    assert rank(B+wanted_B)==len(B)
    assert rank(L+wanted_B)==len(L)
    assert all(not dot(v,t) for v in wanted_A for t in L+B)
    assert rank(wanted_A)==rank(wanted_B)==len(R)
    assert rank(B+L)==3*n-len(R)
    assert len(B)+len(L)==3*n
    return len(Y),attempt+1


if __name__=='__main__':
    for a in (False,True):
        checks = [witness(r,h,k,a,seed) for r in range(3) for h in (1,-1)
                  for k in (1,-1) for seed in (7,23)]
        print("ordered alpha",a,len(checks),tuple(map(max,zip(*checks))))
