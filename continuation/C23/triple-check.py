"""Residual consistency checks for triple.md. No tests of arithmetic existence."""
from itertools import product

F = tuple(range(3))
E = (1,1,-1,-1)
Frow = (1,-1,1,-1)
G = (1,-1,-1,1)
labels = tuple(zip(E,Frow,G))
dot = lambda v,w: sum(x*y for x,y in zip(v,w))%3
def app(C,v): return tuple(dot(c,v) for c in C)
def mul(c,x): return tuple(c*y%3 for y in x)
def sign(z): return 1 if z > 0 else -1
def triples():
    count=0
    for j,col in enumerate(labels):
        z=mul(col[2],col)
        assert z[2]==1 and dot(z,z)==0
        for k in range(4):
            if k==j:continue
            a,b=(labels[i] for i in range(4) if i not in (j,k))
            w=tuple((x-y)%3 for x,y in zip(a,b))
            assert dot(w,w)==2 and dot(w,z)==0
            n=w.index(0)
            cases=0
            for d,e,f,g,h,i in product(F,repeat=6):
                C=((d,e,f),(e,g,h),(f,h,i))
                if any(app(C,w)): continue
                t=app(C,z)
                c=t[2]
                if t!=mul(c,z):continue
                cases+=1
                assert (f-z[0]*i-z[0]*c*(1-n))%3==0
                assert (h-z[1]*i-z[1]*c*(0,1,-1)[n])%3==0
                count+=1
            assert cases==9
    return count
def cyclic():
    count=0
    # Differentiate only formal 2-cochains, checking each 3-input expression.
    for a,b,c,d,e,f,g,h,i in product(F,repeat=9):
        v1=(a*e-b*d)*i
        v2=-a*(e*i-f*h)
        v3=(a*e+b*d)*i
        v4=-a*(e*i+f*h)
        assert (v1+v2+v3+v4)%3==0
        count+=1
    return count
if __name__=='__main__':
    print('Toric residual tables:',triples())
    print('Cyclic identities:',cyclic())
