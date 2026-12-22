"""At F=Q_3(sqrt3), γ=c=0, classify normalized H-points."""
from pathlib import Path
from collections import defaultdict
src=Path('../C07/ram2.py').read_text()
ns={'__name__':'local'}
exec(src,ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('_')})
def count():
    for sigma,q in product([1,2],range(3)):
        out={}
        for u,(j,l) in funits.items():
            h0=mul(r(4),u) # 4 is same class as -1/2
            arr=[]
            for x,y in product(range(9),repeat=2):
                B=r(x,y,1)
                if labels.get(mul(h0,B))==(sigma,q,0):
                    arr.append((x,y,x%3))
            if arr:out[j,l]=arr
        print('w',sigma,q,out)
if __name__=='__main__':count()
