from localram import *
Ts=defaultdict(set)
for t,l in W.items():
 for x in l: Ts[x].add(t)
def allsearch(w,u,Cs=cs,branch=True):
    for c in Cs:
        L=W[c]
        for g in L if branch else vec:
            Z=Ts[c]&{sub(m,add(u,U)) for m in Ts[g]}
            if not Z:continue
            for T in Z:
                M=add(T,u);M0=add(M,U)
                if add(g,c) not in W[add(M,w)] or sub(g,c) not in W[sub(M,w)]:continue
                I=L&W[M0]
                yield c,g,T,M0,len(I)
if __name__=='__main__':
 assert len(cs)==182
 print('label count',Counter(map(len,Ts.values())))
 print('W(c)',Counter(tuple(sorted(set(l[2] for l in W[c]))) for c in cs))
 for j,b,r in product(F,(1,),F):
    w=(0,0,b,r,0,0);u=(2,j,0,0,0,0)
    a=list(allsearch(w,u));print((j,b,r),len(a),Counter(t[-1] for t in a))
    expected=Counter()
    for h,s in product(F,(1,2)):
        c=(0,h,0,0,0,s)
        if h:
            g=(0,0,0,h,0,3-s)
            assert W[c]=={(0,t,0,beta,0,f) for t,beta,f in product(F,repeat=3)}
        else:
            g=zero
            assert w not in W[c]
        expected[c,g]=27 if h else 54
    assert Counter((c,g) for c,g,*_ in a)==expected
