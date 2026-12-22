"""Cross-check signed box counts on two diagonal cubic surfaces."""
from collections import Counter
from subprocess import check_output
H=254
def count(a,b):
    return Counter(a*x**3+b*y**3 for x in range(-H,H+1) for y in range(-H,H+1))
for a,b,c,d in [(1,1,1,1),(3,-1,7,-11)]:
    P=count(a,b)
    T=sum(P[-k]*v for k,v in count(c,d).items())
    co=[0]*20
    co[0],co[10],co[16],co[19]=a,b,c,d
    out=check_output(['./box'],input='0 1 '+' '.join(map(str,co))+'\n',text=True)
    assert 1+2*int(out.split()[-1])==T
    print(a,b,c,d,'nonzero solutions up to sign',(T-1)//2)
