"""Check the polynomial identities of ordered.md over formal split coordinates."""
from fractions import Fraction as Q
from itertools import product


def lines(x,y):
    return (2*y,x-y,-x-y)


def check():
    count=0
    for a,b,c,d in product(range(-3,4), repeat=4):
        # xi=a+b*lambda, u=c+d*lambda
        F=lines(a,b)
        G=lines(a*c-3*b*d,b*c+a*d)
        g=lines(c,d)
        if min(map(abs,F+G+g))==0: continue
        U,V=F[0]*F[1]*F[2],G[0]*G[1]*G[2]
        h=-g[0]*g[1]*g[2]*U*V
        for i in range(3):
            Y=[F[j]*G[(i-j)%3] for j in range(3)]
            for j in range(3):
                assert Y[j]-Y[(j+1)%3]==-g[(i+j-1)%3]*(a*a+3*b*b)
            s=Q(g[i]*Y[0],g[i-1]*Y[2])
            x=Q(h,g[i-1]*Y[2])
            y=h*s
            assert s+1==Q(-g[(i+1)%3]*Y[1],g[i-1]*Y[2])
            assert x**3==y*(y+h)
            count+=1
    print(count)

if __name__=='__main__':check()
