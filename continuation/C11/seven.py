from five_b8_all import *
from subprocess import check_output
from pathlib import Path
def build():
    ws=cases()
    for k,W in zip('ABC',ws):
        F=columns(fromK(W,7))
        Path('seven'+k+'.in').write_text('\n'.join(' '.join(map(str,g+[0]*(25-len(g)))) for g in F))
def decode(x):return trim([x//7**i%7 for i in range(5)])
def normalized(a,b,mode):
    g=decode(a);h=decode(b)
    if mode in (0,3):g=mul(g,[-1,1],7);h=mul(h,[1,1],7)
    t=gcd(g,h,7)
    u,v=div(g,t,7)[0],div(h,t,7)[0]
    c=pow(u[-1],-1,7)
    return tuple(scale(u,c,7)),tuple(scale(v,c,7))
def read(k,mode,file):
    cnt=Counter();total=0
    for r in open(file):
        a,b,s=r.split();a=int(a);b=int(b);d=trim(list(map(int,s)))
        if len(odd(d,7))<=11:
            total+=1;cnt[normalized(a,b,mode)]+=1
    print(k,mode,total,len(cnt),cnt.most_common(20))
    return cnt
if __name__=='__main__':build()
