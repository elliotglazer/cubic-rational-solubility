from itertools import product
def norm(p):
    p=list(a%3 for a in p)
    while p and p[-1]==0:p.pop()
    return tuple(p)
def add(p,q):return norm(tuple((p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q)))))
def mul(p,q):
    r=[0]*(len(p)+len(q))
    for i,a in enumerate(p):
        for j,b in enumerate(q):r[i+j]+=a*b
    return norm(r)
def div(p,q):
    assert q
    r=[]
    while len(p)>=len(q):
        t=(0,)*(len(p)-len(q))+(p[-1]*q[-1]%3,)
        r=add(r,t)
        p=add(p,mul(mul(t,q),(2,)))
    return r,p
def gcd(p,q):
    while q:p,q=q,div(p,q)[1]
    return mul(p,(p[0],)) if p[0] else mul(p,(p[-1],))
def reduce(p,q):
    assert p[0]==q[0]==1
    g=gcd(p,q)
    return div(p,g)[0],div(q,g)[0]
def af(n):return sorted({norm((1,)+c) for c in product(range(3),repeat=n)})
def cube(p):return not any(a for i,a in enumerate(p) if i%3)
def show(p):
    return ''.join(('+' if a==1 else '-')+(['1','T'][i] if i<2 else 'T^'+str(i)) for i,a in enumerate(p) if a).lstrip('+')
def rat(p,q):return show(p) if q==(1,) else f'({show(p)})/({show(q)})'
def classify():
    D2=af(2)
    for aa,bb in product(D2,repeat=2):
        if len(gcd(aa,bb))!=1 or ((aa+(0,))[1]-(bb+(0,))[1])%3!=1:continue
        d=max(len(aa),len(bb))-1
        t=4*d-2
        for cc,dd in product(af((t-1)//2),af(t//2)):
            if len(gcd(cc,dd))!=1:continue
            w2=mul(dd,dd)
            w1=add(w2,(0,)+mul(cc,cc))
            v1,v2=reduce(mul(w1,bb),mul(w2,aa))
            if cube(v1) and cube(v2):
                yield d,(aa,bb),(cc,dd),(v1[::3],v2[::3])
if __name__=='__main__':
    solutions=list(classify())
    for d,a,c,v in solutions:
        print(d,rat(*a),'|',rat(*c),'|',rat(*v))
    print('total',len(solutions))

def distinct(p):
    # Inputs in this check are of degree at most two.
    assert len(p)<=3
    if len(p)==3 and (p[1]**2-4*p[0]*p[2])%3==0:return 1
    return len(p)-1
def survives(s):
    d,a,c,v=s
    return 2*(len(a[1])-1+distinct(c[0]))<=5
if __name__=='__main__':
    assert len(solutions)==11
    rem=[s for s in solutions if survives(s)]
    assert len(rem)==5
    print('After the finite pole count')
    for d,a,c,v in rem:
        print(d,rat(*a),'|',rat(*c),'|',rat(*v))
    final=[s for s in rem if s[2]==((1,),(1,))]
    assert len(final)==2
    assert {rat(*s[1]) for s in final}=={'1+T','(1)/(1-T+T^2)'}
    assert {(a,b) for b in range(3,6) for a in range(1,b)
            if 6*a>b and 2*a<b and (b-2*a)%3==0}=={(1,5)}
    from fractions import Fraction as Q
    A0,B0=6,9
    for x in range(4):
        w=4+Q(x,3)
        assert (1+6*w)**2/4-w**3==-(x**3+Q(A0**2,4)*x*x-Q(9*A0*B0,2)*x-B0*(A0**3+Q(27*B0,4)))/27
    print('Remaining after the annulus argument:',len(final))
    print('Transition radius and elliptic chart identity checked.')
