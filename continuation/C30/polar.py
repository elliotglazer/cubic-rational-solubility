exec(open('phi_identity.py').read().split('A_inv=')[0])
U=q;V=u;D=A-B
from functools import lru_cache
@lru_cache(None)
def mon(k,m):
    if k>=3:return 3*mon(k-2,m)+A*mon(k-3,m)
    if m>=3:return 3*mon(k,m-2)+B*mon(k,m-3)
    return U**k*V**m
def red(p):
    return sum((a*A**i*B**j*mon(k,m)
                    for (i,j,k,m,l),a in p.d.items()),Laurent(0))
def fmt(p):
    return ' '.join((('+' if b>=0 else '')+str(b)+''.join(str(k)+'^'+str(m)+' ' for k,m in zip('abUVt',a) if m)) for a,b in sorted(p.d.items(),key=lambda a:a[0][::-1]))
P=[0,1,-U-V,U*V]
Q=[1,-U-V,U*V,0]
T=[Q[i]+(U+V)*P[i] for i in range(4)]
M={(i,j):red(T[i]*T[j]-(U*U+V*V+U*V-3)*P[i]*P[j]) for i in range(4) for j in range(i,4)}
if __name__=='__main__':
 for ij,c in M.items():print(ij,fmt(c))
from itertools import permutations
def det(M):
    n=len(M)
    return sum((-1)**sum(P[i]>P[j] for i in range(n) for j in range(i+1,n))*
               M[0][P[0]]*M[1][P[1]]*M[2][P[2]]*M[3][P[3]]
               for P in permutations(range(n)))
def mat(a,b,r,h,l,m):
    return [[r,3*h+(a+b)*l,(a+b)*h,a*b*m],[-l,-h,3*l-r,0],[m,2*l,2*h-3*m,r-3*l],[0,-m,-l,3*m-h]]
def poly(a,b,r,h,l,m):return det(mat(a,b,r,h,l,m))
if __name__=='__main__':
    print(fmt(poly(A,B,q,s,u,1)))
