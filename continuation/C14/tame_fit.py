"""Finite S-unit test for tame.py. Sparse bit rows for F3 elimination."""
import tame as t

def add(x,y):
    a,b=x;c,d=y
    return ((a&~(c|d))|(c&~(a|b))|(b&d),
            (b&~(c|d))|(d&~(a|b))|(a&c))

def tri(row):
    return sum(1<<i for i,r in enumerate(row) if r%3==1), sum(1<<i for i,r in enumerate(row) if r%3==2)

def red(b,row):
    while 1:
        r=row[0]|row[1]
        if not r:return -1
        mask=r&-r; i=mask.bit_length()-1
        if i not in b:
            b[i]=row if row[0]&mask else row[::-1]
            return i
        row=add(row,b[i] if row[1]&mask else b[i][::-1])

def solve(b,n):
    values=(1<<n,0)
    for i,row in sorted(b.items(),reverse=True):
        v=(bin(row[0]&values[0]).count("1")+bin(row[1]&values[1]).count("1")
            -bin(row[1]&values[0]).count("1")-bin(row[0]&values[1]).count("1"))%3
        if v==1:values=(values[0],values[1]|(1<<i))
        if v==2:values=(values[0]|(1<<i),values[1])
    return [((values[0]>>i)&1)-((values[1]>>i)&1) for i in range(n)]

def names_and_row(out,extra=None):
    names,f,fc,x,tt=out
    if extra:
        names,f,fc=extra(names,f,fc)
    n=len(names)
    labels=[]
    row=[]
    for i in range(n):
        for j in range(i):
            labels.append((names[j],names[i]))
            row.append(f[j].cup(f[i])-fc[j].cup(fc[i]))
    return labels,row+[tt[0]]

def check(samples,extra=None):
    b={}
    for p,u,s,i,k,out in samples:
        if t.p != p:t.init(p)
        names,row=names_and_row(out,extra)
        pivot=red(b,tri(row))
        if pivot==len(names):
            print('No solution via paired global symbols. rank',len(b)-1,'inconsistency key',p,k)
            return
    a=solve(b,len(names))
    print('rank',len(b),'solution',[(x,y) for x,y in zip(names,a) if y])
    return list(zip(names,a))

if __name__=='__main__':
    cnt,samples=t.search(n=250)
    print(cnt)
    check(samples)
    check([x for x in samples if x[4] in (7,8,9,0)])


def certificate(samples,extra=None,silent=False):
    b={}
    selected=[]
    nmax=1024
    for p,u,s,i,k,out in samples:
        if t.p != p:t.init(p)
        names,row=names_and_row(out,extra)
        n=len(names)
        nr=tri(row)
        pivot=red(b,(nr[0]|(1<<(n+1+len(selected))),nr[1]))
        if pivot>n:del b[pivot]
        if pivot<=n:selected.append((p,u,s,i,k,out))
        if pivot==n:
            cert=b[n]
            result=[]
            for j,site in enumerate(selected):
                m=1<<(n+1+j)
                c=int(bool(m&cert[0]))-int(bool(m&cert[1]))
                if c:
                    p,u,s,i,k,out=site
                    _,f,fc,x,tt=out
                    info=(c,p,k,list(map(str,f[2:5])), {nm:el.v for nm,el in zip(out[0],f) if el.v},x,tt[0])
                    if not silent:print(info)
                    result.append((site,c))
            return result
