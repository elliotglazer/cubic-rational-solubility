from five_e import *
from pathlib import Path
from ast import literal_eval
def rows(rebuild=False):
    f=Path('branch_cases.dat')
    if rebuild or not f.exists():
        data=[(pr,l,n,W) for pr,l,n,B,W in filtered() if pr[0]>=8 and W and rank(pr,W)==2 and newfix(pr,l)<len(W)]
        f.write_text('\n'.join(map(repr,data))+'\n')
    return [literal_eval(line) for line in f.read_text().splitlines()]
if __name__=='__main__':
    allr=rows(True)
    print(len(allr))
    for l in sorted({x[1] for x in allr}):
        P=[(p,n,len(W)) for p,v,n,W in allr if v==l]
        a,b,c,d=l
        print(l,len(P),min(p[0] for p,n,h in P),max(h for p,n,h in P),abs(a)+2*abs(b)+2*abs(d))
