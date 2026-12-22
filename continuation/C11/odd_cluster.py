from math import comb,gcd

def coeff(i):
    # 4^i * [x^i](1-x)^.5
    return 0 if i<0 else 1 if i==0 else -2*comb(2*i-2,i-1)//i

def det(M):
    n=len(M)
    l=1
    for i in range(n-1):
        if not M[i][i]:
            j=next((j for j in range(i+1,n) if M[j][i]),None)
            if j is None:return 0
            M[i],M[j]=M[j],M[i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                value=M[j][k]*M[i][i]-M[j][i]*M[i][k]
                assert value%l==0
                M[j][k]=value//l
        l=M[i][i]
    return abs(M[-1][-1])
def strip(n):
    if not n:return 0
    for p in range(2,61):
        while not n%p:n//=p
    return n
for d in range(15):
    J=max(2,(d+2)//2+1)
    for b in range(3):
        rows=[k for k in range(1-J,d+1) if k%3!=b][:d+1]
        assert len(rows)==d+1
        D=det([[coeff(i-k) for i in range(d+1)] for k in rows])
        print(d,b,D,strip(D))
        assert strip(D)==1
