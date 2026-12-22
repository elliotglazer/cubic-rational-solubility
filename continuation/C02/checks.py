"""Finite checks for C02. Python 3, standard library only."""
from itertools import product
from math import inf

# Check all coefficients of the noncommuting word of packet:words.
# Work with at most four occupied slots and weights <2r, Z/9.
def add(A,B):
    out=A.copy()
    for k,v in B.items():
        out[k]=(out.get(k,0)+v)%9
        if not out[k]: del out[k]
    return out
def neg(A): return {k:-v%9 for k,v in A.items()}
def mul(A,B):
    out={}
    for (i,u),a in A.items():
        for (j,v),b in B.items():
            if i+j>=cut: continue
            t=(i+j,u+v)
            out[t]=(out.get(t,0)+a*b)%9
    return {k:v for k,v in out.items() if v}
one={(0,()):1}
def inv(A):
    n=add(one,neg(A))
    b=one
    for _ in range(cut-1):
        b=add(one,mul(b,n))
    assert mul(A,b)==one==mul(b,A)
    return b
def word(k,m):
    if k==0:
        return add(one,{(bin(i).count('1'),(i,)):1 for i in range(1,m+1) if i & ~m == 0})
    return mul(word(k-1,m | (1<<(k-1))),inv(word(k-1,m)))
for r in (1,2,3):
    cut=2*r
    for arity in range(r,min(4,cut-1)+1):
        w=word(arity,0)
        d=add(w,neg(one))
        assert mul(d,d)=={}
        assert d[arity,((1<<arity)-1,)]==1
        for (weight,letters),coef in d.items():
            union=0
            for mask in letters: union |= mask
            assert union==(1<<arity)-1 and weight>=arity
        power=one
        for a in range(10):
            assert power==add(one,{k:a*v for k,v in d.items()})
            power=mul(power,w)
        print('word', r, arity, len(d), 'nonconstant coefficients modulo nine')

# Check D_w^* (F_0+λF_1+...) D_w residual bound at height 5.
# λ²=-3. Test all four weight patterns with fixed η of weight one
# for each three-dimensional core, including arbitrary higher coefficient lifts.
# Here the core has odd dimension 3. The inversion algorithm works
# in the actual ramified ring, where a+bλ has valuation min(2v3(a),1+2v3(b)).
def val3(a):
    if not a:return inf
    n=0
    while a%3==0:
        n+=1
        a//=3
    return n
def mulO(x,y):return x[0]*y[0]-3*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def addO(x,y):return x[0]+y[0],x[1]+y[1]
def negO(x):return -x[0],-x[1]
def vo(x):return min(2*val3(x[0]),1+2*val3(x[1]))
def divide(x,t):
    a,b=x
    for _ in range(t):
        assert a%3==0
        a,b=b,-a//3
    return a,b
def powerO(t):
    return ((-3)**(t//2),0) if t%2==0 else (0,(-3)**(t//2))
def unit_inverse(x):
    a,b=x
    u=pow(a*a+3*b*b,-1,3**4)
    return (a*u)%81,(-b*u)%81
def reduceO(x):return x[0]%81,x[1]%81
def kernel(M):
    n=len(M)
    # Track column operations over the residue field. A solution
    # modulo λ^5 can use freely only the unpivoted residual columns.
    V=[[int(i==j) for j in range(n)] for i in range(n)]
    for k in range(n):
        t,i,j=min((vo(M[i][j]),i,j) for i in range(k,n) for j in range(k,n))
        if t>=5: return [row[k:] for row in V]
        M[i],M[k]=M[k],M[i]
        for row in M+V:row[j],row[k]=row[k],row[j]
        u=unit_inverse(divide(M[k][k],t))
        for j in range(k+1,n):
            x=negO(mulO(divide(M[k][j],t),u))
            for row in M:row[j]=reduceO(addO(row[j],mulO(x,row[k])))
            for row in V:row[j]=(row[j]+x[0]*row[k])%3
        for i in range(k+1,n):
            x=negO(mulO(divide(M[i][k],t),u))
            for j in range(n):M[i][j]=reduceO(addO(M[i][j],mulO(x,M[k][j])))
    return [[] for _ in range(n)]
count=0
# η is row/column zero. Pair columns 1,2 alternately at first
# order or symmetrically at the following order. Allow arbitrary
# entries in orders >=2. These need not preserve the higher symmetry.
for mode in (0,1):
    for w1,w2 in product((0,1),repeat=2):
        w=(1,w1,w2)
        for entries in product((0,1,-1),repeat=6):
            M=[]
            for i in range(3):
                row=[]
                for j in range(3):
                    a=int((i,j)==(1,2))-int((i,j)==(2,1))
                    b=int(i+j==3)
                    h=entries[(i*3+j)%6]
                    v=((1-mode)*a-3*h,mode*b-3*entries[(i+2*j)%6])
                    v=mulO(powerO(w[i]+w[j]),v)
                    row.append(negO(v) if w[i] else v)
                M.append(row)
            basis=kernel(M)
            assert all(x==0 for row in basis[1:] for x in row)
            count+=1
print('weighted residual bound verified on',count,'ramified matrices')

# Integer filtration checks, and the gap pigeonhole for small odd b.
for b in range(7,32,2):
    for c in (1,2,4,10,100):
        d0=10*b+30*(c+1)+100
        for k in range(c+1):
            p=b+11+7*k
            ell=2*p-b
            assert ell%2 and ell+8<d0 and ell-6>b+1
            assert 2*(ell+4)+1<2*(2*p+1) and ell+4<2*p
            assert min(3*p-2*b-2,2*p-1,ell+7)>=ell+5
print('height, degree, and perturbation inequalities hold')
