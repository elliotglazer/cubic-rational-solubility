"""Supplement isolated.py with norms from an unramified quadratic."""
from isolated import *
def conj(z):return z[0],neg(z[1])
def norm(z):return plus(mul(z[0],z[0]),mul(z[1],z[1]))
def inv(z):
    d=power(norm(z),-1)
    return tuple(mul(x,d) for x in conj(z))
def qadd(*Z):
    z=0,0
    for w in Z:z=plus(z[0],w[0]),plus(z[1],w[1])
    return z
def qneg(z):return tuple(neg(x) for x in z)
def qmul(*Z):
    x,y=1,0
    for s,t in Z:x,y=plus(mul(x,s),neg(mul(y,t))),plus(mul(x,t),mul(y,s))
    return x,y
def normrows(C):
    def row(T):
        a1=qadd(T,(-1%3,0)) # overwritten
        a1=qadd(T,(neg(1),0))
        b=qadd(T,(neg(a),0))
        A=log_unit(norm(T));D=log_unit(norm(a1));B=log_unit(norm(b))
        return add(times(2,B),times(-1,A),times(-1,D))+add(A,times(-1,D))
    def F(T):
        b=qadd(T,(neg(a),0))
        return qmul((C,0),T,qadd(T,(neg(1),0)),b,b)
    def derivative(T):
        b=qadd(T,(neg(a),0))
        return qmul((C,0),b,qadd(qmul(qadd(T,T,(neg(1),0)),b),qmul((2,0),T,qadd(T,(neg(1),0)))))
    rows=[]
    for a0 in range(3):
        T0=(a0,1)
        z0=qmul(*([F(T0)]*3))
        if norm(derivative(T0))%3==0:continue
        for s,t in [(0,0),(1,0),(0,1),(0,3),(3,0),(1,1)]:
            z=qadd(z0,(3*s,3*t))
            z3=qmul(z,z,z)
            T=T0
            for i in range(4):
                T=qadd(T,qmul(inv(derivative(T)),qadd(z3,qneg(F(T)))))
            assert F(T)==z3
            rows.append(row(T))
    return rows

def run(C, verbose=False):
    E,B=Kummer(C)
    for u0 in range(3**5):
        if len(E)>=4:break
        u=plus(neg(1),3*u0)
        z=prod(C,u,plus(u,neg(1)))
        if not any(log_unit(z)):E=basis(E+[log_unit(u)])
    if len(B)<8:B=basis(B+normrows(C))
    E0=pure(B);F0=pure([r[7:]+r[:7] for r in B])
    de=len(basis(E+E0))-len(E)
    df=len(basis(E+F0))-len(E)
    print('C',log_unit(C),'ranks',len(E),len(B),'pure',len(E0),len(F0),'extra',de,df)
    if verbose or de and len(E)==4:print('  E',E,'E0',E0,'F0',F0)
    return len(E),len(B),len(E0),de,df
if __name__=='__main__':
    for C in [1, *(1+3**j for j in grades),Z]:
        run(C)

# Additional tests over F9 at critical residues.
def qpow(z,n):
    if n<0:return qpow(inv(z),-n)
    if n==0:return (1,0)
    if n==1:return z
    t=qpow(z,n//2)
    return qmul(t,t,z) if n&1 else qmul(t,t)
def qmod(z,j):return tuple(x%(3**j) for x in z)
res9=[(s,t) for s in range(3) for t in range(3)]
@lru_cache(None)
def check_cube(z,j):
    a,b=z[0]%3,z[1]%3
    assert a or b
    z=qmul(z,qpow((a,b),-9))
    for i in range(1,j):
        t=tuple(x//3**i%3 for x in z)
        if t==(0,0):continue
        if i%3:return False
        if i==9:return t[0]==0
        s=qmod(qpow(t,3),1)
        z=qmul(z,qpow((1+s[0]*3**(i//3),s[1]*3**(i//3)),-3))
    return True
def crit(C,verbose=False):
    def F(T):
        b=qadd(T,(neg(a),0))
        return qmul((C,0),T,qadd(T,(neg(1),0)),b,b)
    def row(T):
        a1=qadd(T,(neg(1),0))
        b=qadd(T,(neg(a),0))
        A=log_unit(norm(T));D=log_unit(norm(a1));B=log_unit(norm(b))
        return add(times(2,B),times(-1,A),times(-1,D))+add(A,times(-1,D))
    queue=[(2,1)]
    for j in range(1,9):
        new=[]
        for z in queue:
            for s,t in res9:
                w=(z[0]+s*3**j,z[1]+t*3**j)
                if check_cube(qmod(F(w),j+2),j+2):new.append(w)
        queue=new
        if verbose:print(j,len(queue))
        if not queue:break
    return basis([row(z) for z in queue])
