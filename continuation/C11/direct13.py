from direct import *
def spec13(key,g):
    D,W,V=table(key,g,24)
    deg=D+8
    W=primitive(W)
    B=[[modQ(x,13) for x in w] for w in W]
    from five_abcheck import kernel
    assert not kernel(zip(*B),len(W),13)
    M=sampleNorm(W,V[:deg+1])
    R=[[trim([modQ(x,13) for x in row]) for row in Q] for Q in M]
    return deg,W,B,R
def ratio13(a,b):
    x=trim([a//13**i%13 for i in range(5)]);y=trim([b//13**i%13 for i in range(5)])
    if not x:return (),(1,)
    t=gcd(x,y,13)
    g,h=div(x,t,13)[0],div(y,t,13)[0]
    v=pow(g[-1],-1,13)
    return tuple(scale(g,v,13)),tuple(scale(h,v,13))
def run13(d,B,R):
    inp=[len(B),d]+sum(B,[])
    for Q in R:
        for row in Q:inp+=row+[0]*(d+1-len(row))
    proc=subprocess.run(['./direct13'],input=' '.join(map(str,inp)),text=True,capture_output=True)
    if proc.returncode: print(proc.stderr);proc.check_returncode()
    z=proc.stderr.split()
    assert int(z[7])==(13**len(B)-1)//12
    counts=Counter()
    for row in proc.stdout.splitlines():
        a,b,w,ds=row.split()
        q=trim([ord(x)-48 for x in ds])
        t=[ord(x)-48 for x in w]
        c=[sum(x*y for x,y in zip(t,r))%13 for r in zip(*B)]
        assert int(a)==sum(v*13**i for i,v in enumerate(c[:5])) and int(b)==sum(v*13**i for i,v in enumerate(c[5:]))
        assert len(odd(q,13))<=11
        counts[ratio13(int(a),int(b)),len(odd(q,13))-1]+=1
    return counts,proc.stderr.strip()
def survey13(indices):
    G=list(groups().items())
    for i in indices:
        key,g=G[i]
        d,W,B,R=spec13(key,g)
        print(i,key,len(g),'d',d,'n',len(B),flush=True)
        counts,info=run13(d,B,R)
        print(info,'counts',counts.most_common(10),'distinct',len(counts),flush=True)
if __name__=='__main__':survey13([14,13,29,39,15,30,31,38,40])
