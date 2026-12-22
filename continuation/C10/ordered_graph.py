from random import Random
def check(edges):
    # F vertices 0..5, G vertices 6..11, indices modulo 3
    n=12
    components=[]
    unseen=set(range(n))
    while unseen:
        comp={next(iter(unseen))}
        while True:
            new=comp.union(*[{i,j} for i,j in edges if i in comp or j in comp])
            if new==comp:break
            comp=new
        unseen-=comp
        components.append(comp)
    if len(components)!=2:return
    if any(len(comp)%3 or False for comp in []):return
    if any(not len(comp)%3 or sum(1 if i<6 else -1 for i in comp)%3 for comp in components):return
    def flow(b):
        # row+column sums b via peeling
        E=list(edges); y=b[:]; x={}
        while E:
            found=False
            for i in range(n):
                incident=[e for e in E if i in e]
                if len(incident)==1:
                    e,=incident
                    j=sum(e)-i
                    x[e]=y[i]%3
                    y[j]-=y[i]; y[i]=0
                    E.remove(e);found=True; break
            if not found:return None
        if any(v%3 for v in y):return None
        return x
    w=flow([1]*n)
    for C in range(3):
        b=[C if i<6 else -C for i in range(n)]
        for (i,j),t in w.items():
            b[i]-=(i-j)*t;b[j]+=(i-j)*t
        r=flow(b)
        if r is None: continue
        ct=sum((i*i-j*j)*r[i,j] for i,j in edges)%3
        signs={(i-j)%3 for (i,j),t in w.items() if t}
        if ct and len(signs)==2:
            print(components,C,ct)
            for i,j in sorted(edges):print(i,j,w[i,j],r[i,j])
            return True

if __name__=='__main__':
    E=[(i,j) for i in range(6) for j in range(6,12) if (i-j)%3]
    gen=Random(0)
    for _ in range(100000):
        if check(gen.sample(E,10)):break
