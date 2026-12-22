from five_bfix import *
def main():
    data=list(run())
    assert len(data)==6212 and all(m==24 for p,l,n,m,B in data)
    rest=[(p,l,n,B) for p,l,n,m,B in data if B]
    print('all nonzero test spaces',len(rest),'vectors',len({x[1] for x in rest}))
    assert len(rest)==1931
    fixed=[];oddrows=[];large=[]
    for p,l,n,B in rest:
        f=fixed_rank(p,l)
        assert f<=len(B)
        if f==len(B):fixed.append((p,l,n))
        elif rank(p,B)==1:oddrows.append((p,l,n))
        else:large.append((p,l,n,len(B)))
    print('reducible spans',len(fixed),'discriminant trials',len(oddrows),'rank-two',len(large))
    assert (len(fixed),len(oddrows),len(large))==(207,539,1185)
    D=Counter()
    for frame in bsample(oddrows,24):
        pr,l,n,(p,z),B,x,y=frame
        assert len(x)==24
        Q=polys(frame)
        assert max(len(w) for q in Q for w in q)<=2*pr[4]+6+pr[1]+pr[2]
        base=Q[0];g=[]
        for a in base:g=gcd(g,a,p)
        assert g
        norm=[div(a,g,p)[0] for a in base]
        f=next(i for i,t in enumerate(norm) if t)
        for q in Q:
            assert all(mul(a,norm[f],p)==mul(b,q[f],p) for a,b in zip(q,norm))
        disc0=discr(norm,p)
        t=len(odd(disc0,p))-1
        assert t>10
        D[t]+=1
    print('odd degree histogram',sorted(D.items()))
    large=[x for x in large if not x[0][1] or x[0][2]]
    print('left after e=1 forces h positive',len(large),'vectors',len({x[1] for x in large}),'k',sorted(Counter(x[0][0] for x in large).items()))
    assert len(large)==940
    print('all checks passed')
if __name__=='__main__':main()
