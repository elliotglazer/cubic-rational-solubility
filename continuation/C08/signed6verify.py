"""d=6 and six geometric branches. Reproduce the k>=6 proof."""
import signed6one as so
import signed6low as lo
import signed6disc as sd
import signed6exact as se
import signed6pencil as sp
import signed6inv as si
from collections import Counter

def verify():
    low=[(l,p,g) for l,p,g in so.candidates() if p[3]+2*p[4]+6-p[0]<=5]
    assert len(low)==48
    assert max(sum(map(abs,so.row(l))) for l,p,g in low)==9
    assert max(abs(so.coeffs(l,p)[2]-so.coeffs(l,p)[3]) for l,p,g in low)==2
    count=Counter()
    record=[]
    lo.setprime(13,3)
    for l,P,gen in low:
        e,h,v,i,j,q,w,A,B,th=P
        k=i+2*j+6-e
        m=lo.solve(l,P)
        count[k,len(m)]+=1
        if not m:continue
        entries=sd.entries(l,P,m)
        good=[]
        for n in sd.proj(len(m)):
            M=sd.vals(entries,n)
            d=sd.discr(M)
            if d:
                r=sd.ram(d,2)
                assert r==si.ram2(d,2)
                s0=next(i for i,x in enumerate(d) if x)
                odd=r-s0%2
                if odd>10-e:continue
            good.append(n)
        print('k',k,'class',l,'profile',P,'dimension',len(m),'survivors',len(good))
        if good:record.append((l,P,len(m)))
    print('dimension counts',count)
    assert count=={(4,0):7,(4,1):3,(5,0):25,(5,1):11,(5,2):2}
    assert len(record)==6
    se.start()
    flags=Counter()
    for l,P,n in record:
        m=lo.solve(l,P)
        assert len(m)==n
        if l!=(1,1,0,0):
            assert n==1
            assert not m[0][0].get(0,{}) and not m[0][1].get(0,{})
            flags['fixed zero']+=1
            continue
        expected=({3:{-2:2,0:7},0:{-3:-1,-1:3,1:-3,3:1}},{0:{-2:1}})
        if n==2:
            assert tuple(m[0])==({4:{0:1},1:{-3:-1,-1:3,1:-3,3:1}}, {})
            assert tuple(m[1])==expected
            flags['pencil']+=1
        elif P[7:]==(2,2,1):
            assert tuple(m[0])==expected
            flags['first']+=1
        else:
            assert P[7:]==(4,1,2)
            Q=lo.norm(l,P,m[0],m[0])
            Q=[lo.scale(a,4) for a in Q]
            assert Q==[{0:-1,2:5,4:-10,6:10,8:-5,10:1},{},{},{1:8,3:-15,5:6,7:1},{},{},{2:-16}]
            flags['second']+=1
    print('exact remaining systems',flags)
    assert flags=={'fixed zero':3,'first':1,'second':1,'pencil':1}
    sp.unitcheck()

if __name__=='__main__':verify()
