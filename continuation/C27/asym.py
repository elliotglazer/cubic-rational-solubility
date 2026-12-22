from quartsearch import *
def dims(c):
    x=X(c);z=X(neg(c))
    return dm(x),dm(z),dm(x&z),dm(x)+dm(z)-dm(x&z)
def xsum(c):return wid(X(c)|X(neg(c)))
def ysum(c):return wid(Y(c)|Y(neg(c)))
def upper(j,r,Cs):
    u,w=twist(j,r)
    yy={c:ysum(c) for c in Cs}
    for t in vecs:
        m=add(t,u);m0=add(m,U9)
        p=W(add(m,w))
        for c in X(t)&Cs:
            for g in Y(c)&Y(neg(c))&Y(m0):
                if add(g,c) in p:
                    yield c,g,t,m0,dm(X(t)),dm(X(m0)),w in yy[c]
def run():
 print('dim data',Counter(dims(c) for c in vecs))
 Cs={c for c in vecs if dims(c)==(2,2,1,3)}
 print('candidates',len(Cs),Counter(c[:4] for c in Cs))
 for j,r in product(F,F):
    vals=list(upper(j,r,Cs))
    print('input',j,r,len(vals),'profile',Counter((a,b,g==zero,p) for c,g,t,m0,a,b,p in vals))
    print('c,g',Counter((c[:5],g[5:]) for c,g,*_ in vals).most_common(5))
if __name__=='__main__':run()
