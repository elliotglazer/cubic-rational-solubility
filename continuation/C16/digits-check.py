"""Small local finite-jet check of C16/higher-digits.md. Coefficients a+bi encoded by a+3b."""
from itertools import product

A = [[(x%3+y%3)%3+3*((x//3+y//3)%3) for y in range(9)] for x in range(9)]
M = [[(x%3*(y%3)-x//3*(y//3))%3+3*((x%3*(y//3)+x//3*(y%3))%3) for y in range(9)] for x in range(9)]
n = M[2]
I=3
def add(*a):
    u=0
    for x in a:u=A[u][x]
    return u
def cube(x):return M[x][M[x][x]]
# Formal jet in t up to cubic, over F9, for p=p1*t, q=q1*t, R=R1*t.
def jet(p,q,r):
    y=[I,0,0,0]
    v=[2,0,0,0]
    z=[0]*4
    for k in range(1,4):
        v[k]=add(*(M[y[j]][y[k-j]] for j in range(1,k)))
        s=add(v[k],M[A[p][q]][v[k-1]],M[A[p][n[q]]][y[k-1]],r if k==1 else 0)
        y[k]=M[n[I]][s]
        v[k]=add(v[k],M[n[I]][y[k]])
        z[k]=add(v[k],n[y[k]],cube(y[1]) if k==3 else 0)
    return z
for p,q,r in product(range(9),repeat=3):
    z=jet(p,q,r)
    assert z[1]==add(M[I][p],n[q],M[5][r])
    if not r:
        zp=jet(p,0,0)
        assert z[2]==add(zp[2],M[n[I]][M[p][q]],M[n[I]][M[q][q]])
        if not p:assert z[3]==M[n[I]][cube(q)]
print("F9 jet: 729 triples verified.")
for chi in [1,2,3,6]:
    # square chi ensures mu3 in L
    inv=next(x for x in range(9) if M[x][chi]==1)
    h=next(x for x in range(9) if M[x][x]==n[inv])
    hi=next(x for x in range(9) if M[h][x]==1)
    top={M[hi][add(n[q],M[5][cube(M[inv][q])])]%3 for q in range(9)}
    assert len(top)==3
    sizes=[]
    for alpha in range(9):
        vals={add(M[I][cube(q)],M[n[alpha]][q],M[I][cube(M[inv][q])]) for q in range(9)}
        sizes.append(len(vals))
    print("e=8, chi=", chi, "image sizes",sizes,"classes per sign",3*sum(sizes))
