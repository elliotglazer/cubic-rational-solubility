"""Weighted local contributions in §5 of split.md, using arithmetic in the period ring."""
from math import isqrt
from central import generator, log3
from norm import admissible_primes


def eps_mod9(p,cubes,reps):
    # Polynomial in x mod (x^p-1,9), binary masks for the ternary digits.
    one=(1<<p)-1
    a,b,c,d=1,0,0,0
    for i in cubes:
        n=p-i
        ap=((a<<i)&one)|(a>>n)
        bp=((b<<i)&one)|(b>>n)
        cp=((c<<i)&one)|(c>>n)
        dp=((d<<i)&one)|(d>>n)
        at=one^a^b
        bt=one^ap^bp
        borrow=(at&(ap|bp))|(a&bp)
        a,b=(a&bt)|(b&ap)|(at&bp),(b&bt)|(a&bp)|(at&ap)
        ct=one^c^d
        dt=one^cp^dp
        r,s=(c&dt)|(d&cp)|(ct&dp),(d&dt)|(c&dp)|(ct&cp)
        c,d=(r&~borrow)|(s&borrow),(s&~borrow)|((one^r^s)&borrow)
    def coeff(i):
        return ((a>>i)&1)+2*((b>>i)&1)+3*((c>>i)&1)+6*((d>>i)&1)
    return [coeff(i) for i in reps]


def weighted9(p):
    assert p%9==1 and log3(3,p)==0
    g=generator(p)
    reps=[0,1,g,g*g%p]
    cosets=[{x for x in range(1,p) if log3(x,p)==j} for j in range(3)]
    def expand(V):
        v=list(V)
        return tuple((y-v[0])%9 for y in v[1:])
    def basis(i,j):
        return expand(sum((k-x)%p in cosets[j] for x in cosets[i]) for k in reps)
    tab={(i,j):basis(i,j) for i in range(3) for j in range(3)}
    def mul(A,B):
        return tuple(sum(A[i]*B[j]*tab[i,j][k] for i,j in tab)%9 for k in range(3))
    A=expand(eps_mod9(p,cosets[0],reps))
    B=A[1:]+A[:1]
    C=A[-1:]+A[:-1]
    assert mul(A,mul(B,C))==((-p)%9,)*3
    W=mul(B,mul(C,C))
    W2=mul(W,W)
    assert len(set(W2))==1 and W2[0]%3==2
    return ((-W2[0]-1)//3)%3


def pairs(exponent,maximum):
    B=3**exponent
    for p in admissible_primes(maximum,exponent):
        if p%9!=1:continue
        for w in range(2,isqrt(4*p//B)+1):
            if isqrt(4*p-B*w*w)**2 != 4*p-B*w*w:continue
            if not any(w%d==0 and d%3==2 for d in range(2,w+1)):continue
            yield p,w
            break


if __name__=='__main__':
    for exponent in (5,7):
        print("Exponent",exponent)
        for p,w in pairs(exponent,20000):
            i=weighted9(p)
            print(p,w,i,flush=True)
            if i==0:break


def reversed_weight(p):
    z=pow(generator(p),(p-1)//9,p)
    residues=[(2-pow(z,pow(2,-i,9),p)-pow(z,-pow(2,-i,9),p))%p
              for i in range(3)]
    return sum(i*log3(y,p) for i,y in enumerate(residues))%3


if __name__=='__main__':
    for p in (919,9109):
        print('Reversed weight for',p,reversed_weight(p))
        assert reversed_weight(p)==2
