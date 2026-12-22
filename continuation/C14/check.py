"""Finite F_3 checks of the abstract local graph in result.md, §§2–7.
Model inputs only. No arithmetic existence is inferred from these examples.
"""
import random

def dot(v,w):
    assert len(v)==len(w)
    return sum(x*y for x,y in zip(v,w))%3

def linear(a,b,c=1):
    return [(x+c*y)%3 for x,y in zip(a,b)]

def rref(rows):
    pivots={}
    for r in rows:
        row=[x%3 for x in r]
        for i,v in pivots.items():
            if row[i]: row=linear(row,v,-row[i])
        if not any(row):continue
        i=next(i for i,x in enumerate(row) if x)
        if row[i]==2: row=[(-x)%3 for x in row]
        for j,v in list(pivots.items()):
            if v[i]: pivots[j]=linear(v,row,-v[i])
        pivots[i]=row
    return pivots

def null(rows,n):
    p=rref(rows)
    ans=[]
    for i in range(n):
        if i in p:continue
        a=[0]*n
        a[i]=1
        for j,v in p.items():a[j]=-v[i]%3
        ans.append(a)
    return ans

def rank(rows):
    return len(rref(rows))

def form(model,dB,seed,max_trials=120,defect=False):
    # Labels C=coupled, Z=exceptional, Y=ordinary direct sum site with y != 0,
    # N=formal nonsplit one-dimensional term U=1,D=0,L=0, F=fresh.
    pure=(model=='pure')
    mixed=(model=='mixed')
    r1=(model=='rank1')
    r2=(model=='rank2')
    dE=int(pure)
    coupled=[0,1,-1,1,1] if pure else [0,1,-1]
    if r1: coupled=[1]*3
    sites=['C']*len(coupled)+(['Z'] if mixed else [])+(['U'] if r1 else [])+(['X'] if defect else [])+['Y']+['F']*12+['N']*(dE-dB)
    n=sum(1 if s=='N' else 2 for s in sites)
    def empty():return [0]*n
    def coordinates(i,u,m,odd=False):
        v=empty()
        v[2*i:2*i+2]=[m%3,-u%3] if odd else [u%3,m%3]
        return v
    alpha,beta,gamma,tau,sigma,b,y,h,nu=[empty() for j in range(9)]
    D,E,L,private=[],[],[],[empty() for j in range(-dB)]
    n_private=[]
    c=0
    for i,s in enumerate(sites):
        if s=='N':continue
        def U(u,m):return coordinates(i,u,m)
        def O(u,m):return coordinates(i,u,m,True)
        z=empty()
        if s=='C':
            r=coupled[i]
            alpha=linear(alpha,U(0,1))
            beta=linear(beta,U(0,r))
            tau=linear(tau,O(0,1))
            sigma=linear(sigma,O(0,1))
            y=linear(y,O(0,-r if not mixed else r))
            if not mixed:
                b=linear(b,O(0,-r))
                if i>=3 and pure:gamma=linear(gamma,U(0,1 if i==3 else -1))
                if r2: h=linear(h,O(0,-r))
            else:nu=linear(nu,O(0,r*r))
            D.append(U(0,1))
            L.extend([O(1,0)+U(1,0)+z,O(0,-1)+U(0,1)+z,z+z+U(0,1)])
        elif s=='U':
            beta=linear(beta,U(1,0))
            D.append(U(1,0))
            E.append(O(1,0))
            L.extend([O(1,0)+z+z,z+U(1,0)+z,z+z+U(1,0)])
        elif s=='X':
            # Equal one-axis f defect in X and Z of the abstract test.
            D.append(U(0,1))
            E.append(O(0,1))
            L.extend([O(0,1)+z+z,z+U(1,0)+z,z+z+U(0,1)])
        elif s=='Z':
            beta=linear(beta,U(1,0))
            h=linear(h,O(-1,0))
            D.append(U(1,0))
            L.extend([O(-1,0)+U(1,0)+z,O(-1,0)+z+U(1,0),O(0,1)+U(0,1)+U(0,1)])
        else:
            tau=linear(tau,O(0,1))
            sigma=linear(sigma,O(1,1))
            E.append(O(1,1))
            D.append(U(0,1))
            L.extend([O(1,1)+z+z,z+U(0,1)+z,z+z+U(0,1)])
            if s=='Y':y=linear(y,O(0,1))
            else:
                if c==0:b=linear(b,O(1,0))
                if (mixed or r2) and c==1:h=linear(h,O(1,1))
                if r1 and c==1:n_private.append(O(1,1))
                if mixed and c==2:nu=linear(nu,O(1,1))
                if pure and c in [3,4]:gamma=linear(gamma,U(0,1 if c==3 else -1))
                if c>=5 and (c-5)//2<len(private):
                    j=(c-5)//2
                    private[j]=linear(private[j],U(1,1),1 if c%2 else -1)
                c+=1
    if r1:h=[(-x)%3 for x in sigma]
    annihilators=[tau,sigma,y,b]+([h,nu] if mixed else ([h] if r2 else []))+n_private
    R=[alpha,beta]+([gamma] if pure else [])
    rows=R+private
    assert all(dot(v,w)==0 for v in rows for w in annihilators)
    allowed=null(annihilators,n)
    rng=random.Random(seed)
    for trial in range(max_trials):
        H=rows[:]
        w=n-len(D)
        while len(H)<w+dE:
            row=empty()
            for v in allowed:row=linear(row,v,rng.randrange(3))
            H.append(row)
        if rank(H)!=len(H) or rank(H+D)!=n-2:continue
        J=null(H,n)
        if rank(J+E)!=len(J)+len(E)-len(n_private):continue
        Y=null(J+E,n)
        assert rank(Y+R)==len(Y)+len(R)-2
        z=empty()
        Brel=[u+z+z for u in J]+[z+u+z for u in H]+[z+z+u for u in H]
        BP=len(Brel)+len(L)-rank(Brel+L)
        AP=3*n-rank(Brel+L)
        if BP!=len(R)+1+int(r1 or r2)+len(n_private):continue
        assert BP-AP==dB
        wantedB=[sigma+[(-x)%3 for x in alpha]+z,z+z+alpha,h+z+beta]
        if not mixed:
            wantedB[2]=z+z+beta
            if pure:wantedB.append(z+z+gamma)
            else:wantedB.append(h+beta+z)
            wantedB.extend(row+z+z for row in n_private)
        assert rank(wantedB)==BP and rank(L+wantedB)==len(L)
        assert rank(Brel+wantedB)==len(Brel)
        wantedA=[[(-x)%3 for x in alpha]+tau+z,z+z+tau,z+z+y]
        if not mixed:wantedA.append(beta+y+z)
        if r1:wantedA.append(z+linear(y,tau)+z)
        wantedA.extend(u+z+z for u in private)
        # Convert the two odd plane entries with the opposite cup order.
        wantedA=[v[:n]+[(-x)%3 for x in v[n:]] for v in wantedA]
        assert rank(wantedA)==AP
        assert all(dot(a,v)==0 for a in wantedA for v in (L+Brel))
        if mixed:
            # The exceptional component of every middle test is unramified.
            assert all(v[2*len(coupled)+1]==0 for v in Y)
            assert rank(L+[z+z+beta])==len(L)+1
        print(model,'defect=',int(defect),'dE,dB=',dE,dB,'seed=',seed,'trial=',trial+1,
              'dim(U,H,D,E,Y)=',n,len(H),len(D),len(E),len(Y),'dim(A_P,B_P)=',AP,BP)
        return
    raise RuntimeError('no finite witness for seed')

if __name__ == '__main__':
    for seed in (7,23,101):
        form('mixed',0,seed)
        form('pure',0,seed)
        form('pure',-2,seed)
        form('rank1',0,seed,defect=True)
        form('rank2',0,seed,defect=True)
        form('mixed',0,seed,defect=True)

    count=0
    for A in [1,-1]:
        for t in [1,-1]:
            for B in [0,1,-1]:
                for r in [0,1,-1]:
                    y=(r*t-B)%3
                    v=(r*r-B*B)*t%3
                    assert (r*A+A*B*t+A*t*(y+A*(r*A)*t))%3==0
                    assert (v-y*t*B-A*t*(y*t*(r*A)))%3==0
                    count+=1
    print(count,'tame slope trials agree with (6) and (7)')
