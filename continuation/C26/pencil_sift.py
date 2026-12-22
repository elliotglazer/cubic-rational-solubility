from sift import *
def candidate(m,n):
    if n%2==0 or m%2==0 or gcd(m,n)>1 or (m-n)%5 or m%3==0:return
    a=9*n**3;b=(m**3-54*m*n*n-27*n**3)//10
    if b<0:a,b=-a,-b
    if b%3!=1:return
    M=b**3-4*a**3;N=b**3-3*a**3
    if M<=0:return
    if b%2==0:
        v=remove(b,2)[1]
        if v%2 or 3*a*(b//(2**v))%4!=1:return
    if remove(N,2)[1]%3:return
    return a,b,M,N
def gen(h):
    for n in range(1,h+1,2):
        for m in range(-h+(h+n)%10,h+1,10):
            c=candidate(m,n)
            if c:yield m,n,c
def small(c,ps):
    a,b,M,N=c
    for x,e in [(b,2),(M,2),(N,3)]:
        for p in ps:
            if p*p>x:break
            if x%p:continue
            x,v=remove(x,p)
            if v%e:return False
        if x%3==2 and (e==2 or x<=ps[-1]**2):return False
    return True
if __name__=='__main__':
    import sys
    ps=[p for p in primes(20000) if p%3==2]
    out=[]
    for m,n,c in gen(int(sys.argv[1])):
        if small(c,ps):out.append((m,n,c))
    print(len(out))
    for row in sorted(out,key=lambda w:w[2][1])[:15]:print(row)
def possible(c,ps):
    out=[]
    for x in c[1:]:
        f=[]
        for p in ps:
            if p*p>x:break
            if x%p:continue
            x,v=remove(x,p)
            f.append((p,v))
        if x>1:
            if x%3==2 or pow(2,x-1,x)!=1:return
            f.append((x,1))
        out.append(f)
    return out
