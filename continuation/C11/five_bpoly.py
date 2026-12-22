from five_branch import *
from five_disc import *
from itertools import groupby
from subprocess import check_output
from math import comb
from functools import lru_cache

def bsample(rows,N=28,p=1000000009,z=0):
    res=sorted((l,pr,n) for pr,l,n in rows)
    inp=[];idx=0
    for l,g in groupby(res,key=lambda z:z[0]):
        inp.append((-1,)+rtuple(l))
        for _,pr,n in g:
            inp.append((idx,)+branch_coeffs(pr,l)+(pr[1]+pr[2],)+branch_signed(pr,l,dot6(l)[0]));idx+=1
    ss='\n'.join(' '.join(map(str,t)) for t in inp)+'\n'
    out=check_output(['./five_poly',str(N),str(p),str(z)],input=ss.encode()).decode().splitlines()
    assert len(out)==len(res)+1
    p,Z=map(int,out[0].split())
    for (l,pr,n),line in zip(res,out[1:]):
        i,m,h,*v=map(int,line.split())
        assert res[i]==(l,pr,n)
        size=pr[4]+2*pr[5]+3
        basis=[v[j*size:(j+1)*size] for j in range(h)]
        vals=v[h*size:];width=1+3*h*(h+1)
        assert len(vals)%width==0
        xx=vals[::width]
        yy=[vals[j::width] for j in range(1,width)]
        yield pr,l,n,(p,Z),basis,xx,yy
def small(N=6):
    for frame in bsample([(p,l,n) for p,l,n in branch_candidates() if p[0]<=N],24):
        pr,l,n,(p,z),B,x,y=frame
        if not B or len(B)>1:continue
        M=polys(frame)[0];d=discr(M,p)
        g=[]
        for a in M:g=gcd(g,a,p)
        print(pr,l,n,'odddisc',len(odd(d,p))-1,'deg',len(d)-1,'content',len(g)-1,'disc val',extract(d,p)[0])
        if n==1:
            print(B)
            print([[h if h<p/2 else h-p for h in a] for a in M])
            print('odd disc',odd(d,p))
if __name__=='__main__':small()
