"""C06 AK. Scalar checks over θ^6 = -3(1+θ²), through θ^10."""
from itertools import product

def red(x):
    # 3 = -θ^6+θ^8 (mod θ^10).
    a=list(x)[:10]+[0]*max(0,10-len(x))
    for i in range(10):
        r=(a[i]+1)%3-1
        q=(a[i]-r)//3
        a[i]=r
        if i+6<10:a[i+6]-=q
        if i+8<10:a[i+8]+=q
    return tuple(a)
def plus(x,y):
    return red([a+b for a,b in zip(x,y)])
def times(x,y):
    z=[0]*10
    for i,a in enumerate(x):
        if a:
            for j,b in enumerate(y[:10-i]):z[i+j]+=a*b
    return red(z)
def power(x,n):
    y=one
    for i in range(n):y=times(y,x)
    return y
def scale(x,k):
    return red([k*a for a in x])
def gen(i):
    return plus(one,red([0]*i+[1]))
def add(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
def neg(x):return tuple((-a)%3 for a in x)
def sub(x,y):return add(x,neg(y))
def span(gens):
    A={zero}
    for g in gens:A=A|{add(g,x) for x in A}|{sub(x,g) for x in A}
    return A
def s(x):return ''.join(map(str,x))
def basis(A):
    out=[]
    for x in sorted(A):
        if x not in span(out):out.append(x)
    assert span(out)==A
    return [s(x) for x in out]

one=red([1])
zero=(0,)*8
cubes={power(red([a,*x]),3) for a in (1,-1) for x in product(range(3),repeat=3)}
generators=[gen(i) for i in (1,2,4,5,7,8,9)]
codes={}
for ex in product(range(3),repeat=7):
    y=one
    for g,j in zip(generators,ex):y=times(y,power(g,j))
    for h in cubes:
        t=times(y,h)
        assert t not in codes
        codes[t]=(0,)+ex
assert len(codes)==2*3**9
# j=-θ³ / sqrt(1+θ²) and ζ=(-1+j)/2. Newton inverse square root.
D=one
for _ in range(4):D=scale(times(D,plus(red([3]),scale(times(gen(2),power(D,2)),-1))),14)
assert times(gen(2),power(D,2))==one
j=scale(times(red([0,0,0,1]),D),-1)
assert power(j,2)==red([-3])
zeta=sub(codes[plus(j,red([-1]))],codes[red([2])])
beta=sub(codes[plus(one,scale(j,3))],codes[plus(one,scale(j,-3))])
U=codes[D]
M=neg(U)
C=(0,0,0,0,1,1,2,0)
ws=[add(zeta,t) for t in (zero,beta,neg(beta))]
labels={zero,U,M,C,neg(C)}|{add(M,w) for w in ws}|{sub(M,w) for w in ws}
A={d:{zero,d,neg(d)} for d in labels}
for n in range(10):
    for h,H in codes.items():
        hp=plus(one,red([0]*n+list(h)))
        if hp[0]==0:continue
        x=(n%3,)+H[1:]
        y=codes[hp]
        d=add(x,y)
        if d in A:A[d].update((x,y,neg(x),neg(y)))
assert all(len(t)==81 for t in A.values())
L={v for v in codes.values() if not any(v[:4])}
assert A[zero]==A[C]==A[neg(C)]==L
print("ζ β U c",*[s(x) for x in (zeta,beta,U,C)])
for d in sorted(A):print(s(d),*basis(A[d]))
for w in ws:
    assert w in L
    assert A[zero]&A[add(M,w)]&A[sub(M,w)]==span([beta])
    for t in (zero,beta,neg(beta)):
        g=add(C,t)
        assert C in A[U] and g in A[U]&A[zero]
        assert g not in A[M] and C not in A[M]
        assert add(g,C) in A[add(M,w)] and sub(g,C) in A[sub(M,w)]
print("All three w and all three γ verified.")
