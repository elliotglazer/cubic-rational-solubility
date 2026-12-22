from five_brank import *
def key(frame):
    pr,l,n,(p,z),B,x,y=frame
    arr=polys(frame)
    M=arr[0]
    g=[]
    for a in M:g=gcd(g,a,p)
    if not g:return 'empty',0,[]
    M=[div(a,g,p)[0] for a in M]
    d=discr(M,p)
    if len(odd(d,p))>11:return 'odd',len(odd(d,p))-1,[]
    sections=[]
    for t in range(9):
        if all(val([val(h,s,p) for h in M],((1-s*s)*pow(s,-1,p),-s-1,1-s)[t//3]*pow(z,t%3,p),p)==0 for s in x):
            sections.append(t)
    if not M[0]:sections.append(9)
    if not M[-1]:sections.append(10)
    if sections:return 'sections',len(odd(d,p))-1,sections
    if not d:return 'zero',0,[]
    return 'other',len(odd(d,p))-1,[]
def run1():
    dat=[(p,l,n) for p,l,n,m,B in run() if B and rank(p,B)==1]
    cats=Counter()
    for frame in bsample(dat,24):
        pr,l,n,(p,z),B,x,y=frame
        c,o,ss=key(frame);cats[c]+=1
        if c!='odd':print(c,pr,l,n,len(B),'odd',o,'sections',ss)
    print('totals',cats)
if __name__=='__main__':run1()
