"""Verify the small linear map in critical.md over F_27[i]."""
from isolated_rank import add, d, ker, pmul, pw, psub, R, rank, sub, times

c,t=11,5  # base three digits u²−1, u−1
assert d(c)==(2,0,1) and d(t)==(2,1,0)
assert pw((3,0),3)==(4,0)
assert pw((0,1),2)==(2,0)
b=psub((0,2),(c,0))
k=psub((0,1),(t,0))
def scalar(x):return R((c,0),(add(1,t),0),(x,0))[0]
M=[]
for j in range(6):
    x,y=(3**j,0) if j<3 else (0,3**(j-3))
    real,imag=R(b,k,(y,x))
    M.append(d(sub(imag,scalar(x)))+d(sub(real,scalar(y))))
print("Rows of the difference matrix")
for row in M:print(*row)
K=ker(M)
E=ker([v[3:] for v in M[:3]])
F=ker([v[:3] for v in M[3:]])
P=[v[3:] for v in M]
G=ker(P)
print('K, E, F',K,E,F)
assert K==[(0,0,0,0,0,1)]
assert E==[(2,1,1)] and F==[(0,0,1)]
mu=times(E[0],M[:3])[:3]
assert mu==(0,0,1)
assert rank(P)==2 and rank(P+[mu])==3
assert len(G)==4 and rank([times(v,M)[:3] for v in G])==3
print("The pure middle row has deviation",mu,"outside the plane image.")
