# Arithmetic over F_121 = F_11[r]/(r^2-7), stored as a + 11b.
from itertools import product
from collections import Counter
p=11
q=121
A=[[(i%p+j%p)%p+p*((i//p+j//p)%p) for i in range(q)] for j in range(q)]
M=[[((i%p)*(j%p)+7*(i//p)*(j//p))%p+p*((i%p*(j//p)+i//p*(j%p))%p) for i in range(q)] for j in range(q)]
I=[0]+[next(j for j in range(1,q) if M[i][j]==1) for i in range(1,q)]
def power(a,k):
    y=1
    for _ in range(k):y=M[y][a]
    return y
def trim(a):
    while a and not a[-1]:a.pop()
    return a
def add(a,b):
    if len(a)<len(b):return add(b,a)
    return trim([A[x][y] for x,y in zip(a,b)]+a[len(b):])
def mul(a,b):
    if not a or not b:return []
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=A[c[i+j]][M[x][y]]
    return trim(c)
def sc(a,x):return trim([M[u][x] for u in a])
def powp(a,k):
    y=[1]
    for _ in range(k):y=mul(y,a)
    return y
def val(a,x):
    y=0
    for t in reversed(a):y=A[t][M[x][y]]
    return y
def divide(a,b):
    a=list(a);c=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        i=len(a)-len(b);c[i]=M[a[-1]][I[b[-1]]]
        for j,y in enumerate(b):a[i+j]=A[a[i+j]][M[M[c[i]][10]][y]]
        trim(a)
    return c,a
def pgcd(a,b):
    while b:a,b=b,divide(a,b)[1]
    return a
def oddpart(a):
    if len(a)<2:return a
    da=trim([M[i%p][x] for i,x in enumerate(a)][1:])
    if not da:return oddpart([power(x,11) for x in a[::11]])
    g=pgcd(a,da)
    if len(g)==1:return a
    x=divide(a,g)[0];y=oddpart(g);z=pgcd(x,y)
    return mul(divide(x,z)[0],divide(y,z)[0])
def test():
    roots=[i for i in range(q) if power(i,3)==9]
    assert roots==[4,64,75] and all(power(i,11)==j for i,j in zip(roots,[4,75,64]))
    r=11;s=110
    assert power(r,11)==s and 1+3*power(r,2)==22
    nums=Counter()
    for a,b in product(roots,repeat=2):
        if a==b or power(b,11)==a:continue
        for e in range(1,q):
            # (t-a)/(t-b) = e (v-r)/(v-s)
            P=add(sc([r,1],a),sc([s,1],M[10][M[e][b]]))
            Q=add([r,1],sc([s,1],M[10][e]))
            assert val(P,r)==M[a][val(Q,r)] and val(P,s)==M[b][val(Q,s)]
            assert len(pgcd(P,Q))==1 and max(len(P),len(Q))==2
            R=[1,0,3];X=powp(P,3);Y=powp(Q,3)
            K=add(sc(R,6),[2])
            F=mul(P,add(mul(X,powp(add(X,mul(K,Y)),2)),sc(mul(powp(R,3),powp(Y,3)),7)))
            d=len(oddpart(F))-1
            nums[d+d%2]+=1
    print('conjugate pairs',nums)
    assert sum(nums.values())==480 and min(nums)>4
if __name__=='__main__':test()
