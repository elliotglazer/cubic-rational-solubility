from grids import *
from exact import comparison
if __name__=='__main__':
    # 919 is enough to see both examples.
    odd=sorted((w for w in surviving(919,False) if prod(w[0])%2 and extra(w[0])),key=lambda w:max(map(abs,w[0])))
    print(odd,flush=True)
    sift.prime_list=list(sift.primes(100000))
    for (a,b),n,m in odd:
        cert(a,b)
        comparison(a,b)
        for p in sift.prime_list:
            try:
                D=certfield(a,b,p)
                if D and graphs(a,b,p,D):break
            except ValueError:continue
        else:raise RuntimeError()
