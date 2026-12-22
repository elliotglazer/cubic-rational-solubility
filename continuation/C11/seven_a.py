from seven import *
from five_b8_pencils import ip,valK,modQ
from five_b7 import interpZ,bdiscZ,remZ
from math import lcm
rho=K(0,1)
s0=-(1+2*rho)/3
def norm_a(s,rho,g,h):
    fp,fm=K(s)*g,K(s)*h
    D=1-s*s;d=K(D)/s;W=2*d**3*(3*s*s+1)
    p=-rho*(s+1);q=-(rho**2)*(s-1)
    Wp=(s+1)**3*(3*s*s+3*s+1);Wq=(s-1)**3*(3*s*s-3*s+1)
    def den(z):return (z*z+d*z+d*d)*(z-p)*(z-q)
    B=(fp-fm)*den(0)/(2*D**3);A0=(fp+fm)*den(0)/2
    assert B==(K(h)-g)/(2*s)
    c0=(A0-B*W)/d**2
    def line(z,wy):return (-B*(wy+W)/(z*z+d*z+d*d)-c0)/z
    c2=(line(p,Wp)-line(q,Wq))/(p-q);c1=line(p,Wp)-c2*p
    def A(z):return B*W+(z*z+d*z+d*d)*(c0+c1*z+c2*z*z)
    def normZ(z):
        F=(D**3-3*s*(s*s+2)*z**3)**2+4*s**3*z**9
        return -K(4)*(A(z)**2-F*B**2)/den(z)
    Q=ip([normZ(t) for t in range(11)])
    assert len(Q)<=6
    return Q+[K()]*(6-len(Q))
def ma(s):
    v=(3*s+1+2*rho)**2
    M=[[v*x for x in norm_a(s,rho,g,h)] for g,h in [(1,0),(1,1),(0,1)]]
    M[1]=[a-b-c for a,b,c in zip(M[1],M[0],M[2])]
    return M
def maInterp():
    X=[ma(s) for s in range(2,14)]
    M=[[ip(w,2) for w in zip(*r)] for r in zip(*X)]
    m=lcm(*(z.denominator for q in M for v in q for x in v for z in (x.a,x.b)))
    M=[[[(m*x).integer() for x in v] for v in q] for q in M]
    return m,M
def discM(M):
    deg=max(len(h)-1 for a in M for h in a)
    S=[]
    for s in range(1,8*deg+2):
        X=[[valK(h,s) for h in a] for a in M]
        T=interpZ([bdiscZ([a+t*b+t*t*c for a,b,c in zip(*X)]) for t in range(-8,9)],-8)
        S.append(T+[K()]*(17-len(T)))
    return [interpZ(w,1) for w in zip(*S)]
def cutfactors(A,roots):
    B=[trim(list(f)) for f in A];facs=[]
    for s in roots:
        n=0
        while all(not valK(g,s) for g in B):
            B=[remZ(g,[-s,K(1)])[0] for g in B]
            n+=1
        facs.append(n)
    return facs,B
def transpose(S):
    m=max(map(len,S))
    return list(zip(*(f+[K()]*(m-len(f)) for f in S)))
def inspect(R,p):
    A=fromK(R,p)
    for c in [None]+list(range(p)):
        f=trim([v[16] if len(v)==17 else 0 for v in A] if c==None else [val(v,c,p) for v in A]);w,h=extract(f,p)
        print('ratio',c,w,len(f)-1,len(odd(f,p))-1,'rem',len(odd(h,p))-1)
    for s in (1,-1,0,modQ(s0,p)):
        T=tau(A,s,p);print('s',s,'deg',len(T)-1,'odd',len(odd(T,p))-1,extract(T,p)[0])
def Rstar():
    mult,M=maInterp();print('A* denominator',mult,'degree',max(len(h)-1 for a in M for h in a))
    D=discM(M)
    print('raw discriminant',max(map(len,D))-1)
    facs,Q=cutfactors(D,[K(0),K(1),K(-1),s0,-s0])
    print('orders',facs,'remaining degree',max(map(len,Q))-1)
    return transpose(Q)
if __name__=='__main__':
    R=Rstar()
    inspect(R,7)
