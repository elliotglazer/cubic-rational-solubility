"""Independent finite F_3 checks of the sign, affine bracket and edge rank."""
from itertools import product,combinations

def bracket():
    # a,b are A_i(g),A_j(g), c,d are chi(g)A_i(h),chi(g)A_j(h).
    # x,y are x(g), rho_s(g)x(h). U,V and U',V' are linear transports
    # with the extra affine x omitted in U',V' until the final bracket.
    n=0
    for a,b,c,d,x,y,u,v,up,vp in product(range(3),repeat=10):
        li=a*x-u
        lp=c*y-up
        lj=d*y-vp
        lig=(a+c)*(x+y)-(u+up+c*x)
        assert (li+lp-lig+a*y)%3==0
        raw=a*lj+b*lp+a*b*y
        diff=b*li+d*lp-(b+d)*lig
        negbracket=-a*(vp+d*x)+d*u
        assert (raw+diff-negbracket)%3==0
        n+=1
    print('Independent affine bracket coordinates',n)

def rank(rows):
    # Sparse row reduction using the first nonzero coordinate.
    pivots={}
    for row in rows:
        row={i:x%3 for i,x in row.items() if x%3}
        while row:
            i=min(row)
            m=row[i]
            if i not in pivots:
                pivots[i]={j:x*m%3 for j,x in row.items()}
                break
            for j,c in pivots[i].items():
                v=(row.get(j,0)-m*c)%3
                if v: row[j]=v
                else: row.pop(j,None)
    return len(pivots)

def edges():
    basis=[tuple(int(i==j) for i in range(6)) for j in range(6)]
    h=basis[0]
    e=basis[1:]+[(0,2,2,2,2,2)]
    def lin(*terms):
        return tuple(sum(m*v[i] for m,v in terms)%3 for i in range(6))
    lines=e+[lin((1,h),(-1,x),(-1,y)) for x,y in combinations(e,2)]+[lin((2,h),(1,x)) for x in e]
    assert len(set(lines))==27
    assert rank(dict(enumerate(v)) for v in lines)==6
    # Columns in Pic/(H,3). Reflection in alpha=h-e1-e2-e3.
    alpha=lin((1,h),(-1,e[0]),(-1,e[1]),(-1,e[2]))
    def ref(x): return lin((1,x),(sum(x[:4]),alpha))
    def swap(x): return (x[0],x[2],x[1],*x[3:])
    def rot(x): return (x[0],x[3],x[1],x[2],*x[4:])
    def invrot(x): return rot(rot(x))
    def same(x): return x
    cols=lines*2
    for gens in [[(same,same,1)],[(same,same,1),(rot,invrot,1)],[(same,same,1),(rot,invrot,1),(swap,swap,-1)],[(same,same,1),(rot,invrot,1),(swap,swap,-1),(ref,ref,-1)]]:
        def equations():
            for i,c in enumerate(cols):
                yield {6*i+j:z for j,z in enumerate(c)}
            for f,inv,sign in gens:
                assert set(map(f,lines))==set(lines)
                assert all(inv(f(v))==v for v in lines)
                for i,j in combinations(range(len(cols)),2):
                    row={6*i+l:x for l,x in enumerate(f(cols[j]))}
                    row.update({6*j+l:sign*x for l,x in enumerate(inv(cols[i]))})
                    yield row
        pairs=list(combinations(range(6),2))
        def alt(x,y): return [x[i]*y[j]-x[j]*y[i] for i,j in pairs]
        def omega():
            for f,_,sign in gens:
                for x,y in combinations(basis,2):
                    yield {i:a-sign*b for i,(a,b) in enumerate(zip(alt(f(x),f(y)),alt(x,y)))}
        m=6*len(cols)-rank(equations())
        omega_dim=len(pairs)-rank(omega())
        assert m==omega_dim
        print('Edge annihilator and signed alternating dimensions',len(gens),m,omega_dim)
bracket()
edges()
