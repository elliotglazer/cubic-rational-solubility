# Checks on the case divisions and valuation inequalities in uniform.md
from collections import Counter
def test(m,d):
    e=2*m
    R=lambda n:6*m+n if n>d else 6*m+3*n-2*d
    assert (3*m)%3==0 and d%3
    if d<m:
        assert R(2*d)==6*m+2*d<8*m and (2*d-d)%3
        return 'shallow'
    if d==m:
        assert 2*m+4*m/3>3*m and (e-m)%3
        return 'middle'
    if d<e:
        assert R(e)==8*m<6*m+2*d
        if (e-d)%3:return 'first'
        b=(e-d)//3
        r=(m-3*b)//3+1
        if b!=1 or m%3==2:
            assert m-3*b<3*r and 6*r<2*m-3*b
            n=d-3*r
            assert 0<n<m and n%3
            return 'low'
        assert d==e-3 and m%3==1 and m>=4
        assert d%2==1
        l=1
        case='e−3'
    elif d==e:
        if m%2==0:return 'residue'
        if m==1:return 'unramified'
        l=2 if m%3==2 else 4
        case='critical'
    else:
        assert 2*d>3*m
        return 'deep'
    k=m-l;N=m+k
    assert k*3>m and d>3*l and l%3==m%3 and m<N<e
    assert min(6*k,3*k+d)>N and 3*(m+4*k)>R(N)
    assert N%3==m%3 and d%3==e%3
    if d==e:assert 3*N+2*d>R(N)
    else:assert (3*N+2*d==R(N))==(m==4) and 3*N+2*d>=R(N)
    if 2*k<=m:assert m==7
    return case
if __name__=='__main__':
    print('counts',Counter(test(m,d) for m in range(1,500) if m%3 for d in range(1,3*m) if d%3))
    print('irreducible residues',[(x,x**3-x**2-x-1,(x**3-x**2-x-1)%3) for x in range(3)])
    # S(S+3)^2 and (1+3S)(1+k^2/C) expansion through degree 4
    for s in range(6):
        assert (1+3*s)*(1+s*(s+3)**2)-(1+s)**3 == 3*s**4+18*s**3+30*s**2+9*s
    print('product identity OK')
