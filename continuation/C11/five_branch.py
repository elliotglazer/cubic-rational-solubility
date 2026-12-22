"""d=5 geometric branch profiles."""
from five import *
from subprocess import check_output
from itertools import groupby
def branch_profiles():
 for p,vals,bars,bound in profiles():
    k,e,h,v,i,j,q,w,A,B=p
    if A<1 or B<1 or A+B<3:continue
    # A=a+2 B=b+1 if contact adjacent A+, reverse otherwise
    inf=(q,w,w)
    for theta in [1,2]:
        a=A-theta;b=B-(3-theta)
        if min(a,b)<0:continue
        lim=bound-12
        if lim<0:continue
        yield p+(theta,),vals,bars,lim
def branch_coeffs(p,l):
    k,e,h,v,i,j,q,w,A,B,theta=p
    r=rtuple(l);m=5-sum(map(abs,r))
    H=sum(map(abs,r[3:6]))-v-e
    rp=sum(max(-c,0) for c in r[:3])+sum(max(c,0) for c in r[6:9])
    rm=sum(max(c,0) for c in r[:3])+sum(max(-c,0) for c in r[6:9])
    s=rp-A;t=rm-B
    if (s-t+3*theta)%9:return
    pp=(2*s+t)//3; mm=(2*t+s)//3
    assert (mm-pp-theta)%3==0
    assert i+m+H+pp+mm==j
    assert (q-sum(map(abs,r[0:9:3])))%2==0
    assert (w-sum(map(abs,r[1:9:3])))%2==0
    return i,j,m,H,pp,mm
def branch_signed(p,l,dot):
    k,e,h,v,i,j,q,w,a,b,theta=p
    gp=2*a+b;gm=a+2*b
    ix=(q,w,w)
    ans=[]
    for n in range(9):
        for sign in (1,-1):
            gpm,gmm=(gp,gm) if sign==1 else (gm,gp)
            m6=2*(3*i+15-(2*gmm if n<3 else 3*e+3*v+gpm))-3*ix[n%3]-sign*dot[n]
            assert m6>=0 and m6%6==0
            ans.append(m6//6)
    return tuple(ans)
def branch_candidates(outer=True):
    pp=list(branch_profiles())
    limit=max(p[-1] for p in pp)
    bounds=tuple(isqrt(limit*num//den) for num,den in ((4,27),(4,27),(1,12),(1,18)))
    print('Branch profiles and search bounds',len(pp),limit,bounds)
    dic=defaultdict(list)
    for l in product(*(range(-b,b+1) for b in bounds)):
        if l<=tuple(-n for n in l):continue
        dot,height=dot6(l)
        if height<=limit and not short(l):
            dic[tuple(z%6 for z in dot)].append((l,dot,height))
    for p,vals,bars,bound in pp:
        for l,dot,height in dic[tuple(z%6 for z in vals)]:
            if height>bound:continue
            if any(x<d or y<-d for x,y,d in zip(vals,bars,dot)):continue
            if outer and p[8]+p[9]==5 and l[2:]!=(0,0):continue
            if not branch_coeffs(p,l):continue
            assert (bound-height)%12==0
            yield p,l,(bound-height)//12
def run(N=24):
    res=sorted((l,p,n) for p,l,n in branch_candidates())
    inp=[];idx=0
    for l,g in groupby(res,key=lambda z:z[0]):
        inp.append((-1,)+rtuple(l))
        dot,_=dot6(l)
        for _,p,n in g:
            inp.append((idx,)+branch_coeffs(p,l)+branch_signed(p,l,dot));idx+=1
    ss='\n'.join(' '.join(map(str,t)) for t in inp)+'\n'
    out=check_output(['./five_signed',str(N)],input=ss.encode()).decode().splitlines()
    assert len(out)==len(res)
    for (l,p,n),line in zip(res,out):
        i,m,h,*v=map(int,line.split())
        assert res[i]==(l,p,n)
        size=p[4]+2*p[5]+3
        assert len(v)==h*size
        yield p,l,n,m,[v[j*size:(j+1)*size] for j in range(h)]
def show(data):
    print('before',len(data),'vectors',len({l for p,l,n,m,B in data}),'samples',Counter(x[3] for x in data),'nullities',Counter(len(x[4]) for x in data))
    rest=[(p,l,n,m,B) for p,l,n,m,B in data if B]
    print('after',len(rest),'vectors',len({l for p,l,n,m,B in rest}),'k',Counter(p[0] for p,l,n,m,B in rest))
    print('p_a',Counter(n for p,l,n,m,B in rest))
    for k in sorted({p[0] for p,l,n,m,B in rest}):
        sub=[x for x in rest if x[0][0]==k]
        print(k,'number',len(sub),'vectors',len({x[1] for x in sub}),'p_a',min(x[2] for x in sub),max(x[2] for x in sub),'nullity',Counter(len(x[4]) for x in sub))
    for p,l,n,m,B in rest:
        if p[0]<=7:print(p,l,n,B)
if __name__=='__main__':show(list(run()))
