from grids import *
from exact import comparison
if __name__=='__main__':
    for a,b in [(-6561,5808592),(-19773,7401700),(8,279),(-271,144)]:
        F=model(a,b)
        prime=next(p for p in sift.primes(100) if p>=5 and rank(F,p,5)==56)
        print(a,b,'smooth prime',prime,flush=True)
        comparison(a,b)
        for p in sift.primes(30000):
            try:
                D=certfield(a,b,p)
                if D and graphs(a,b,p,D):break
            except ValueError:continue
        else:raise RuntimeError()
