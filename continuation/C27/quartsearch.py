from quartic import *
vv=set(vecs); aa=set(anti)
def X(t):return W(t)&vv
def Y(t):return W(t)&aa
def dm(L):
    return [3**i for i in range(11)].index(len(L))
def enumerate_upper(j,r,candidates):
    u,w=twist(j,r)
    for t in vecs:
        M=add(t,u);M0=add(M,U9)
        Wp=W(add(M,w))
        for c in X(t)&candidates:
            for γ in Y(c)&Y(M0):
                if add(γ,c) in Wp:
                    yield c,γ,t,M0,dm(X(c)),dm(X(t)),dm(X(M0)),(w in Y(c))
def run():
 cs=set(c for c in vecs if W(c)==W(neg(c)))
 print('cs',len(cs),Counter((c[0],dm(X(c))) for c in cs))
 for j,r in product(F,F):
    data=list(enumerate_upper(j,r,cs-{zero}))
    print((j,r),'total',len(data),'c',Counter((c,γ) for c,γ,*_ in data).most_common(7))
    print('profile',Counter((e,z,t,g==zero,p) for c,g,a,b,e,z,t,p in data))
if __name__=='__main__':run()
