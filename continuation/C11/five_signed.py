from five import *
from subprocess import check_output
from itertools import groupby
from sys import argv

def runs(N=24):
    res=sorted((l,p,n) for p,l,n in candidates() if coeffs(p,l))
    inp=[];idx=0
    for l,g in groupby(res,key=lambda z:z[0]):
        inp.append((-1,)+rtuple(l))
        for _,p,n in g:
            inp.append((idx,)+coeffs(p,l)+signed_data(p,l));idx+=1
    ss='\n'.join(' '.join(map(str,t)) for t in inp)+'\n'
    out=check_output(['./five_signed',str(N)],input=ss.encode()).decode().splitlines()
    assert len(out)==len(res)
    for (l,p,n),line in zip(res,out):
        i,m,h,*v=map(int,line.split())
        assert res[i]==(l,p,n)
        size=p[4]+2*p[5]+3
        assert len(v)==h*size
        yield p,l,n,m,[v[j*size:(j+1)*size] for j in range(h)]

if __name__=='__main__':
    data=list(runs(int(argv[1]) if len(argv)>1 else 24))
    print('Checked:',len(data),'samples:',Counter(x[3] for x in data))
    print('Nullities',Counter(len(x[4]) for x in data))
    for which in ('all','split','additive'):
        rest=[(p,l,n) for p,l,n,m,v in data if v]
        summary(rest,which)
    for p,l,n,m,v in data:
        if p[0]<=6 and v:print('small',p,l,n,len(v))
