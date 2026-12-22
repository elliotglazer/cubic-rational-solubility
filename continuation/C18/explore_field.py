"""Search the two square-root patterns of flexible.md in small odd prime degrees."""

from collections import Counter

def field(l):
    q=3**l
    digits={x:tuple((x//3**i)%3 for i in range(l)) for x in range(q)}
    def encode(xs):
        return sum((x%3)*3**j for j,x in enumerate(xs))
    neg=[encode(-x for x in digits[i]) for i in range(q)]
    def add(x,y):
        return encode(a+b for a,b in zip(digits[x],digits[y]))
    def sub(x,y): return add(x,neg[y])
    def mul(x,y):
        c=[0]*(2*l-1)
        for i,a in enumerate(digits[x]):
            if a:
                for j,b in enumerate(digits[y]): c[i+j]+=a*b
        for i in reversed(range(l,2*l-1)):
            if c[i]%3:
                for j,b in enumerate(poly):
                    c[i-l+j]+=b*c[i]
        return encode(c[:l])
    def power(x,n):
        ans=1
        while n:
            if n&1:ans=mul(ans,x)
            x=mul(x,x)
            n//=2
        return ans
    if l>1:
        for i in range(1,q):
            if not i%3:continue
            poly=digits[i]
            if power(3,q)==3 and power(3,3)!=3:
                break
    else:poly=[1]
    sq=[mul(i,i) for i in range(q)]
    roots={j:i for i,j in enumerate(sq)}
    cubes=[mul(i,sq[i]) for i in range(q)]
    nineth=[cubes[i] for i in cubes]
    return locals()

if __name__=='__main__':
 for l in [1,3,5,7]:
    globals().update(field(l))
    assert len(roots)==(q+1)//2
    inv=[0]+[power(x,q-2) for x in range(1,q)]
    f=[0]+[mul(inv[x],inv[x]) for x in range(1,q)]
    data=Counter()
    best={}
    for x in range(1,q):
        if sq[x]==1:continue
        B=mul(f[x],inv[sub(1,sq[cubes[x]])])
        if B in roots:
            data[B]+=1
    print('l',l,'poly',poly,'b²=1+a kernels',Counter(data.values()),'examples',[(x,roots[x]) for x,y in data.items() if y==8][:5])
    cases=Counter()
    examples=[]
    for r in roots.values():
        if not r:continue
        A=sq[r]
        s=roots.get(sub(2,A))
        if not s:continue
        for t in [s,neg[s]]:
            b=add(r,t)
            if not b:continue
            B=sq[b]
            M=[sub(sub(mul(A,cubes[3**i]),3**i),mul(B,nineth[3**i])) for i in range(l)]
            W={0}
            for x in M:
                W|={add(y,x) for y in W}|{sub(y,x) for y in W}
            cases[q//len(W)]+=1
            if q//len(W)==9: examples.append((sub(A,1),b,r,t))
    print('b=r+s',cases,'examples a,b,r,s',examples[:8])
