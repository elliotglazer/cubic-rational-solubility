"""Exact low-k checks. Run after compiling five_poly.cpp."""
from five_disc import *
from five_pen_exact import check_table
from collections import Counter,defaultdict
def allowed(pr,l,which):
    k,e,h,v,i,j,q,w,a,b=pr
    if a+b==5 and l[2:]!=(0,0):return False
    if which=='split':return k in (4,5,11,12,13,14)
    if which=='additive':return k in (4,5,6,10,11,12,13,14,15) and not (e and not v)
    return True
def main():
    check_table()
    cases=Counter()
    for frame in sample(examples(),24):
        pr,l,n,(p,z),B,x,y=frame
        if not B:continue
        if not any(allowed(pr,l,which) for which in ('split','additive')):
            cases['local or outer restriction']+=1;continue
        k,e,h,v,i,j,q,w,a,b=pr
        assert len(x)==24
        if l==(0,1,-1,0):
            assert (k,e,h,v) in ((4,1,0,1),(5,0,1,2))
            assert (i,j,q,w,a,b)==(0,0,0,1,0,3)
            assert coeffs(pr,l)==(0,0,1,-1,0,0)
            assert len(B)==2
            cases['pencil']+=1
        elif l in ((1,1,0,-1),(1,1,-1,-1)):
            assert (k,e,h,v) in ((5,1,0,1),(6,0,1,2))
            assert (i,j,q,w)==(1,0,1,0)
            assert (a,b)==((0,4) if l[2]==0 else (4,0))
            assert len(B)==1
            cases['reducible']+=1
        else:
            assert pr==(6,1,0,1,0,1,1,1,2,0) and l==(1,-1,1,0)
            assert len(B)==1 and B[0][0]
            M=polys(frame)[0]
            assert max(map(len,M))<=7
            a=discr(M,p)
            assert len(a)==27
            w,f=extract(a,p)
            assert w==[0,2,2] and len(f)==23 and len(sqrfree(f,p))==23
            print('isolated class',pr,l,'ζ',z,'basis',B)
            print('reduced norm quintic in Z, s coefficients ascending',M)
            print('reduced odd discriminant',f)
            cases['discriminant']+=1
    assert cases=={'pencil':2,'reducible':4,'discriminant':1,'local or outer restriction':17},cases
    print('all survivors k<=6',cases)
if __name__=='__main__':main()
