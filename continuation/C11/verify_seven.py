from seven_a import *
from five_rows import rows
from five_b7 import quintic
from five_b8 import UB
from five_pen import PEN
import subprocess
def change(pr,l):
    k,e,h,v,i,j,q,w,A,B,t=pr
    a,b,c,d=l;r=1 if d else 0
    if (c,d)==(-1,-1):
        a,b,c,d=2-a,2-b,0,-1
        A,B,t=B,A,3-t;r=2
    return (k,e,h,v,i,j,q,w,A,B,t),(a,b,c,d),r
def classify(data):
    T=Counter();rem=[]
    for pr,l,n,W in data:
        if pr[0]<=8:continue
        (k,e,h,v,i,j,q,w,A,B,t),(a,b,c,d),r=change(pr,l)
        if a in (0,1) and b==1 and (c,d) in [(-1,0),(0,-1)]:
            H=1-e-v
            assert abs(H)<=1 and i<=4 and j<=4 and e+h-3==2*H
            if a==0:
                assert (A,B,t)==(2,2,1) and (j<4 or H>=0)
                T['D' if r else 'A']+=1
            else:
                assert (A,B,t) in [(1,2,1),(3,1,2)] and i==j+A+B-4-H
                if A==1:assert i<=3 or H==-1
                T['C' if r else 'B']+=1
        else:rem.append((pr,l,n,W))
    print('profiles',T,'remain',len(rem),len(set(l for _,l,_,_ in rem)))
    assert T==Counter(A=24,D=74,B=45,C=152)
    return rem
def checktable():
    m,M=maInterp()
    assert m==1 and max(len(h) for q in M for h in q)<=9
    for s in range(2,26):
        for g,h in ((1,0),(0,1),(1,1)):
            Q=norm_a(s,K(1),g,h)
            assert Q==[g*g*valK(x,s)+2*g*h*valK(y,s)+h*h*valK(z,s) for x,y,z in zip(*PEN)]
        assert ma(s)==[[valK(h,s) for h in q] for q in M]
        for r in (K(1),rho):
            U=UB((r.a,r.b))
            assert max(len(h) for q in U for h in q)<=9
            assert quintic(r,s)==[[valK(h,s) for h in q] for q in U]
    print('both A and B tables verified at 24 fibres')
    D=discM(M)
    fac,Q=cutfactors(D,[K(0),K(1),K(-1),s0,-s0])
    assert fac==[0,6,6,2,0] and max(map(len,Q))==31
    return cases()+[transpose(Q)]
def pull(R,g,h):
    F=columns(R)
    out=F[16];t=[1]
    for j in range(15,-1,-1):
        t=mul(t,g,7);out=add(mul(out,h,7),mul(F[j],t,7),7)
    return out
def enumerate7(R,k,mode,c,expected,ratios):
    width=31 if mode==3 else 25
    assert len(R)<=width
    mat=columns(R)
    assert len(mat)==17
    stdin='\n'.join(' '.join(map(str,f+[0]*(width-len(f)))) for f in mat)
    run=subprocess.run(['./seven',str(mode),str(c)],input=stdin,text=True,capture_output=True,check=True)
    print(k,run.stderr.strip())
    assert int(run.stderr.split()[5])==expected
    freq=Counter()
    for row in run.stdout.splitlines():
        a,b,f=row.split();a,b=int(a),int(b);d=trim(list(map(int,f)))
        assert d and len(odd(d,7))<=11
        g,h=decode(a),decode(b)
        if mode in (0,3):
            g=mul(g,[-1,1],7);h=mul(h,[1,1],7)
        assert pull(R,g,h)==d
        freq[normalized(a,b,mode)]+=1
    print('ratios',freq)
    assert freq==ratios
def local(W,k):
    R=fromK(W,7)
    const_inf=trim([a[16] if len(a)==17 else 0 for a in R])
    inf=len(odd(const_inf,7))-1
    print(k,'infinite parameter odd part',inf)
    if k=='A':
        for v in [const_inf,trim([val(a,0,7) for a in R])]:
            assert len(odd(extract(v,7)[1],7))==7
    else:assert inf>10
    for s in (1,-1):
        if k in 'AD':
            T=tau(R,s,7)
            m=len(odd(T,7))-1;m+=m%2
            print('sign',s,'odd values',m,'ratio one evaluation',val(T,1,7))
            assert m>=8 or (k=='D' and s==-1 and m==4 and val(T,1,7))
        else:
            Q=[transZ1(v,s)[::-1] for v in zip(*W)]
            assert not any(Q[i][j] for i in range(6) for j in range(6-i))
            T=trim([modQ(Q[j][6-j],7) for j in range(7)])
            assert not T[0] and len(T)==7 and len(odd(T,7))==7
            print('sign',s,'tangent',T)
        L=trim([val(a,int(k in 'AD'),7) for a in R])
        assert L
        assert extract(L,7)[0][1 if s>0 else 2]%2==0
    return R
def main(data=None):
    data=rows() if data is None else data
    rem=classify(data)
    check_output(['clang++','-O3','-std=c++17','seven.cpp','-o','seven'])
    z=((1,),());o=((1,),(1,))
    for k,W in zip('ABCD',checktable()):
        R=local(W,k)
        if k=='A':
            enumerate7(R,k,0,1,6725201,Counter({z:400,o:400}))
        elif k in 'BC':
            c=1 if k=='B' else prime_z(7)
            enumerate7(R,k,1,c,6722800,Counter({z:400}))
            enumerate7(R,k,2,c,823543,Counter({z:49}))
        else:
            enumerate7(R,k,3,modQ(s0,7),960743,Counter({o:400}))
    print('seven tests complete')
    return rem
if __name__=='__main__':main()
