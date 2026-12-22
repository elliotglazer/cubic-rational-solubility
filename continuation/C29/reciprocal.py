"""Local tame checks for reciprocal.md and exploratory Kummer symbol search.
No rational point or global arithmetic hypothesis is inferred from sampling.
"""
from random import Random
from collections import Counter
from math import gcd
rng=Random(17511)
class V(tuple):
    def __new__(cls,v,z):return tuple.__new__(cls,(v,z%3))
    def __add__(x,y):return V(x[0]+y[0],x[1]+y[1])
    def __neg__(x):return V(-x[0],-x[1])
    def __sub__(x,y):return x+(-y)
    def __mul__(x,i):return V(x[0]*i,x[1]*i)
    def __matmul__(x,y):return (x[1]*y[0]-y[1]*x[0])%3
    def zero(x):return x[0]%3==0 and x[1]==0

def raw_cases(p,w,count):
    for _ in range(count):
        m=rng.randrange(1,3*p*p)
        n=rng.randrange(1,3*p*p)
        a=rng.randrange(1,p**5)
        i=rng.choice([0,1,2])
        wi=pow(w,i,p**10)
        if m%p and n%p:
            yield a,m,n
            # opposition
            m-= (m+wi*n)%p
            yield a*p,m,n
            yield a*p**2,m,n
            # U nonunit, single or overlap
            m+=1
            yield a-(a+w*w*m**3+w*n**3)%p,m,n
            m-=(m-wi*n)%p
            yield a-(a+w*w*m**3+w*n**3)%p**2,m,n
            yield a-(a+w*w*m**3+w*n**3)%p**3,m,n
            m-=(m-wi*n)%p**2
            yield a-(a+w*w*m**3+w*n**3)%p**4,m,n
            # D nonunit
            m+=1
            x=m**3+n**3+3*m*n*(wi*m+wi*wi*n)
            yield a-(a+x)%p**3,m,n
            # m or n nonunit, plus possible D excess at boundary
            m*=p
            x=m**3+n**3+3*m*n*(wi*m+wi*wi*n)
            for l in (1,2,4):
                b=a-(a+x)%p**l
                yield b,m,n
                yield b,n,m

def directed_cases(p,w,count):
    # Add sparse cases for simultaneous high valuations and cancellations.
    for j in range(count//4):
        m=rng.randrange(1,p);n=rng.randrange(1,p);a=rng.randrange(1,p)
        wi=w**(j%3)
        for ell in (1,2):
            y=m*p**ell
            for z in (1,2,3,4):
                yield a*p**z-y**3-n**3,y,n
                yield a*p**z-y**3-n**3,n,y
            if ell==2:continue
            for z in (1,2,3):
                b=m*p**z-n*wi
                # bounded representatives while preserving 10 digits
                b%=p**10
                if (b**3+n**3)%p:continue
                for val in (1,3,4,6):
                    yield a*p**val,b,n
                    yield a*p**val-b**3-n**3,b,n
                M=(wi*b+wi*wi*n)%p**10
                yield a*p**(3*z+3)-M**3,b,n
                c=m*p**z+n*wi
                c%=p**10
                yield a*p**3+n**3,c,n
                yield a*p**3+c**3,c,n
                x=c**3+n**3+3*c*n*(wi*c+wi*wi*n)
                yield a*p**(3*z)-x,c,n
    yield from raw_cases(p,w,count)

def cases(p,count,geom=False,core=False):
    depth=24
    mod=p**depth
    w=next(x for x in range(2,p) if x**3%p==1)
    for _ in range(5):
        w=(w-(w*w+w+1)*pow(2*w+1,-1,mod))%mod
    assert (w*w+w+1)%mod==0
    logs={pow(w,j,p):j for j in range(3)}
    residues=[0]+[logs[pow(b,(p-1)//3,p)] for b in range(1,p)]
    cube={b**3%p:b for b in range(1,p)}
    def lead(v):
        v%=mod
        if not v: raise ValueError
        h=0
        while v%p==0:v//=p;h+=1
        return h,v%p
    def cl(v):
        h,x=lead(v)
        return V(h,residues[x])
    L,A=cl(3),cl(w)
    for a,m,n,flip in ((a,m,n,flip) for a,m,n in directed_cases(p,w,count) for flip in range(2 if geom else 1)):
        if not a*m*n*(m-n)*(m+n)*(a-m**3)*(a-n**3): continue
        if not (a%p or m%p or n%p):continue
        d=a+m**3+n**3
        D=d**3-27*a*(m*n)**3
        if not d*D: continue
        try:
            t,au=lead(a)
            vD,Du=lead(D)
            if (t-vD)%3: continue
            b=au*pow(Du,-1,p)%p
            if b not in cube: continue
            U,Ub=a+w*w*m**3+w*n**3,a+w*m**3+w*w*n**3
            X,Y=cl(U),cl(Ub)
            h,j=X[0],Y[0]
            if h<j:continue
            if h>2*j and j and (h+j)%3 and A[1]:continue
            D0,D1,D2=[cl(d+3*m*n*(w**i*m+w**(2*i)*n)) for i in range(3)]
            z=cl(d)[0]
            M,N=cl(m),cl(n)
            mv,mu=lead(m*n)
            u,Theta=X-Y,D2-D1
            rho=cl(a)
            assert (D0+D1+D2-rho).zero()
            H=cl(m-w*n)-cl(m-w*w*n)
            G=cl(m+w*n)-cl(m+w*w*n)
            nums={
               'L':L,'m/n':M-N,'a':rho,'d':cl(d),
               'D0':D0,'N':X+Y,'m−n':cl(m-n)-N,'m+n':cl(m+n)-N,
               'm²+mn+n²':cl(m*m+m*n+n*n)-N*2,
               'm²−mn+n²':cl(m*m-m*n+n*n)-N*2,
               'a−m³':cl(a-m**3),'a−n³':cl(a-n**3),
               '2a−m³−n³':cl(2*a-m**3-n**3),
            }
        except ValueError:continue
        extras,signs={},{}
        if geom:
            try:
                if not j and h%3 and A[1]:continue
                W=D-4*d*(a*a+m**6+n**6-a*m**3-a*n**3-m**3*n**3)
                qw,rw=lead(W)
                if (qw-vD)%2 or pow(rw*Du,(p-1)//2,p)!=1:continue
                T=(W//p**qw)*pow((D//p**vD),-1,mod)%mod
                sq=next(i for i in range(1,p) if (i*i-T)%p==0)
                for _ in range(5):sq=(sq-(sq*sq-T)*pow(2*sq,-1,mod))%mod
                vv=(qw-vD)//2
                V0=p**max(0,-vv)
                sq*=p**max(0,vv)
                if flip:sq=-sq
                S,T=V0+sq,V0-sq
                s=cl(S)-cl(T)
                P=[cl(U*T-w**i*Ub*S)-Y-cl(T) for i in range(3)]
                Q=[cl(U*S-w**i*Ub*T)-Y-cl(T) for i in range(3)]
                C=[cl(U+w**i*Ub)-Y for i in range(3)]
                B=[cl(S+w**i*T)-cl(T) for i in range(3)]
                alpha=sum(B,V(0,0))-sum(P,V(0,0))
                beta=P[2]-P[1]+Q[1]-Q[2]+B[1]-B[2]-A
                btest=P[1]-P[2]+Q[1]-Q[2]+C[1]-C[2]
                if not btest.zero() or not (sum(C,V(0,0))-sum(B,V(0,0))-rho).zero():continue
                if alpha[0]%3 and L[1]:continue
                if (alpha@beta):continue
                if (h>j and (h+j)%3 and s[0]) and not beta.zero():continue
                extras={'s':s,'s+1':B[0],'s−1':cl(S-T)-cl(T),'1+s³':sum(B,V(0,0)),
                   '1−s³':cl(S**3-T**3)-cl(T)*3,
                   **{'C'+str(i):C[i]*2-u-A*i for i in range(3)}}
                signs={'α':alpha,'β':beta,'s+ζ':B[1]-B[2],
                    's−ζ':cl(S-w*T)-cl(S-w*w*T),
                    **{'P'+str(i):P[i]-Q[i]+u+A*i for i in range(3)}}
            except (ValueError,StopIteration):continue
        case='unit'  if not vD and not h else 'single' if not j and h else (
             'overlap' if j else 'Dpole' if not z else 'border' if mv else 'opposition')
        for idx in range(3):
            ku=cube[b]*pow(w,idx,p)%p
            r0=3*mu*ku%p
            r=V((t-vD)//3+mv,residues[r0])
            def gr(i):
                if r[0]<0:return r+A*i
                if r[0]>0:return V(0,0)
                c=(1+pow(w,i,p)*r0)%p
                if c:return V(0,residues[c])
                return V(3*z-vD,-residues[3*Du%p])
            W0,W1,W2=map(gr,range(3))
            assert (W0+W1+W2+rho).zero()
            Z=L+X+Y-W0
            toric=Z@u if case=='single' else 0
            target,prior=0,0
            if case=='opposition' and t%3:
                i=next(i for i in range(3) if (m+w**i*n)%p==0)
                l=next(l for l in range(3) if (r0+w**l)%p==0)
                target=i*l*(A@rho)%3
                prior=-i*((L+A*l)@rho)%3
            cur=((Z@u)+((L+W0)@Theta)-toric)%3
            old=((Z@u)+((L+r)@Theta)-toric)%3
            assert cur==target and old==prior,(case,p,a,m,n,r0,cur,target,old,prior,h,j)
            core_symbols={}
            if core:
                try:
                    # A³=a, W=d·k/A, W³=1+r³. A return value lists
                    # the Kummer classes at all extensions of this prime.
                    def split_sum(norm,c0,c1):
                        v,e=c0
                        w,f=c1
                        out=[]
                        for j in range(3):
                            g=((e if v<=w else 0)+(f*w0**j if v>=w else 0))%p
                            out.append(V(min(v,w),residues[g]) if g else None)
                        if None in out:
                            out[out.index(None)]=norm-sum((x for x in out if x),V(0,0))
                        assert (sum(out,V(0,0))-norm).zero()
                        return out
                    def lift(v,x):
                        return V(3*v,residues[x%p]-v*e*rho[1])
                    w0=w%p
                    if t%3:
                        e=t%3
                        A3=V(t,rho[1]*((1-e*t)//3))
                        W3=lift(z,lead(d)[1])+lift((t-vD)//3,ku)-A3
                    elif t>=0 and not rho[1]:
                        av,ax=t//3,cube[au]
                        wv,wx=z-vD//3,lead(d)[1]*ku*pow(ax,-1,p)%p
                    def values(base,tag,norm):
                        if t%3:
                            b0=lift(*base)
                            b1=A3 if tag==0 else W3
                            assert b0[0]!=b1[0]
                            return [min(b0,b1)]
                        if rho[1]:
                            assert not norm[0]%3
                            return [V(norm[0]//3,norm[1])]
                        if tag==0:return split_sum(norm,base,(av,ax))
                        return split_sum(norm,base,(wv,-wx))
                    # T_i -> M_i+ζ^s A. Q_i -> 1+ζ^i r−ζ^s W.
                    funcs={}
                    for i in range(3):
                        funcs['T',i]=values(lead(w**i*m+w**(2*i)*n),0,[D0,D1,D2][i])
                        c=(1+w0**i*r0)%p
                        qbase=(r[0],w0**i*r0%p) if r[0]<0 else (
                            (0,1) if r[0] else (0,c) if c else
                            (3*z-vD,lead(d)[1]**3*pow(3*Du,-1,p)%p))
                        funcs['Q',i]=values(qbase,1,L+A*i+r+[W0,W1,W2][i])
                    def get(name,i,j):
                        xs=funcs[name,i%3]
                        if len(xs)==1:
                            # In a totally ramified cubic, rotation of the
                            # term of smaller valuation changes its angular
                            # component. In an unramified cubic ζ is a cube.
                            return [xs[0]+A*j] if t%3 and xs[0][0]%3 else xs
                        return [xs[(h*(1 if name=='T' else -1)+j)%3] for h in range(3)]
                    plus={};minus={}
                    for typ in 'TQ':
                        for ip,jp in ((0,0),(0,1),(1,0),(1,1),(1,2)):
                            nm=typ+str(ip)+str(jp)
                            a1=get(typ,ip,jp);a2=get(typ,-ip,-jp)
                            plus[nm]=[x+y for x,y in zip(a1,a2)]
                            if ip or jp:minus[nm]=[x-y for x,y in zip(a1,a2)]
                    core_symbols={('cor '+x,y):sum(a1@a2 for a1,a2 in zip(v1,v2))%3
                        for x,v1 in plus.items() for y,v2 in minus.items()}
                except ValueError:continue
            yield case,target,{**nums,'r':r,'1+r':W0,**extras},{**signs,
               'ζ':A,'u':u,'Θ':Theta,'H':H,'G':G,'Γ':W1-W2,
            },core_symbols

def reduce_row(rows,v):
    v=[i%3 for i in v]
    for i in range(len(v)):
        a=v[i]
        if not a:continue
        if i not in rows:
            rows[i]=[(a*b)%3 for b in v]
            return
        v=[(x-a*y)%3 for x,y in zip(v,rows[i])]
def solve(rows,cols):
    if len(cols) in rows:return None
    v=[0]*len(cols)+[1]
    for i,r in sorted(rows.items(),reverse=True):
        v[i]=-sum(x*y for x,y in zip(v,r))%3
    return {c:a for c,a in zip(cols,v) if a}
def run(count,geom=False,core=False):
    tally=Counter();rows={};cols=None
    for p in (7,13,19,31,37,43):
        for case,target,nums,antis,core_symbols in cases(p,count,geom,core):
            tally[case,bool(target)]+=1
            if not cols:cols=[(x,y) for x in nums for y in antis]+list(core_symbols)
            row=[nums[x]@antis[y] if x in nums else core_symbols[x,y] for x,y in cols]
            if len(cols) not in rows and (target or any(row)):reduce_row(rows,row+[-target])
    print('Local residue cases',sum(tally.values()),dict(tally))
    print('Exploratory symbol system',len(rows),'pivots /',len(cols),'symbols, solution:',solve(rows,cols))
if __name__=='__main__':run(100)
