"""Check all floor-count inequalities used in donor_bound.md up to e = 240."""
def shallow(e,t):
    initial={t+3*k for k in range(-e,e+1) if -t<6*k and 2*k<=e-t}
    high={n for n in range(e+1,2*e) if 3*e-t<2*n<3*e and n%3}
    L=initial|high
    assert len(L)==len(initial)+len(high)
    if e%2==0:
        assert len(L)==e//2,(e,t,L)
    elif t%6 in (1,2):
        assert len(L)==(e+1)//2,(e,t,L)
    else:
        assert len(L)==e//2,(e,t,L)
        j=t%6-3
        k=(e-t-j)//2
        assert k>=0 and k*2==e-t-j
        n=e+k
        assert n not in L and n%3 and 2*n<3*e
        assert n<2*t+3*k
        if k==0:assert 2*t>e
        L.add(n)
    return L

def deep(e):
    L={n for n in range(e+1,2*e) if 2*n<3*e and n%3}
    if e%3:
        L.add(e)
        for k in range(1,e//6+1):
            assert 6*k<e
            L.add(e-3*k)
        if e%6==5:
            k=e-2
            assert 3*k>e and 2*e+k<3*e and (e+k)%3
            assert (e+k)//2 not in L
            L.add((e+k)//2)
    else:
        d=2 if e%2 else 1
        m=d*e//2
        for k in range(1,m):
            if k*3<m or k%3==0 or (m+k)%d:continue
            assert (m+k)%3 and (2*m+k)%3
            n=(m+k)//d
            assert n not in L
            L.add(n)
    return L

def run(max_e=240):
    num=0
    for e in range(1,max_e+1):
        for t in range(1,e):
            if not t%3:continue
            L=shallow(e,t)
            assert len(L)>=(e+1)//2
            assert all(n>0 and 2*n<3*e and n%3 for n in L)
            num+=1
        L=deep(e)
        assert len(L)>=(e+1)//2,(e,L)
        assert all(n>0 and 2*n<3*e and n%3 for n in L)
    print('checked',num,'shallow and',max_e,'deep ramification counts')
    for e in range(1,19):
        print(e,sorted(deep(e)))
if __name__=='__main__':run()
