from five_bpoly import *
def rank(pr,B,p=1000000009):
    i=pr[4];j=pr[5];u=i+1;v=u+j+1
    for s in range(2,26):
        rows=[(val(w[:u],s,p),val(w[u:v],s,p),val(w[v:],s,p)) for w in B]
        if any((x[a]*y[b]-x[b]*y[a])%p for x in rows for y in rows for a,b in [(0,1),(1,2),(2,0)]):return 2
    return 1
def get(data):
    stats=defaultdict(Counter)
    for pr,l,n,m,B in data:
        if B:
            h=len(B);r=rank(pr,B)
            stats[h][r]+=1
            if r==2:
                k,e,o,v,i,j,q,w,A,C,theta=pr
                chi=(n-1)-2*(i+2*j)-5+e+3
                stats['chi',h][chi]+=1
    for h,ct in sorted(stats.items(),key=lambda x:str(x[0])):print(h,ct)
if __name__=='__main__':get(run())
