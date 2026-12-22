"""C30/nodal.md exact determinant tests; use the elementary polynomial ring only."""
exec(open('phi_identity.py').read().split('A_inv=')[0])
from itertools import permutations
def det(M):
    n=len(M)
    return sum((-1)**sum(P[i]>P[j] for i in range(n) for j in range(i+1,n))*
               M[0][P[0]]*M[1][P[1]]*M[2][P[2]]*M[3][P[3]]
               for P in permutations(range(n)))
t=s
x,y,z=3*t,3*t*t,-1-t**3
L=q*x+u*y+1*z
def nodal(L):
    return [[2*x,z,y,2*A*x],[z,2*y,x,2*B*y],[y,x,0,-2*z],[2*A*x,2*B*y,-2*z,2*L]]
D=(A*x*x-B*y*y)**2+z**4-4*x*y*z*z+2*A*x*z*(x*z-2*y*y)+2*B*y*z*(y*z-2*x*x)
S=1-t**6+9*A*t**2-9*B*t**4
assert not (det(nodal(L))-4*(D+4*L*x*y*z)).d
assert not (S**2-D-t**3*(1+t**3)*(32*(1+t**3)-144*B*t-144*A*t*t)).d
L0=F(4,3)*(B*x+A*y)+F(8,9)*z
assert not (det(nodal(L0))-4*S**2).d
print('nodal determinant identity and forced square verified')
x,y,z=t*t,t**3,1
L=B*x+q*y+u*z
M=[[-6*x,0,0,A*z],[0,2*z,2*y,0],[0,2*y,0,2*z+A*x],[A*z,0,2*z+A*x,2*L]]
assert not (det(M)-4*t*t*(12+12*A*t*t+4*A*A*t**4+12*u*t**6+12*B*t**8+12*q*t**9)).d
print('cuspidal determinant identity verified')
