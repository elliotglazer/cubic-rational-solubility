import sys
sys.path.insert(0,'../C14')
from coinvariants import *
# use grid index 2 for added diagonal tritangents if necessary
Ts=tri1[:6]+tri2+tri1[6:]
def row(r):
    return [int(i in r) for i in range(27)]
M=[row(t)+[int(i==k) for i in range(len(Ts))] for k,t in enumerate(Ts)]
D=red(M)
print('rank',[(j,len(red([row(t) for t in Ts[:j]]))) for j in [33,45]])
def coord(v):
    z=[*v,*([0]*len(Ts))]
    for i,m in sorted(D.items()):
        if i<27:z=[(x-z[i]*y)%3 for x,y in zip(z,m)]
    assert not any(z[:27])
    u=[(-x)%3 for x in z[27:]]
    assert sum(u)%3==0
    return u
def label(k):
    if k<6:return ('Y'+str((-k)%3)) if k<3 else 'X'+str(k%3)
    if k<33:return 'T'+''.join(map(str,L[k-6]))
    return ('Yp','Xp','Ypp','Xpp')[(k-33)//3]+str(((-1 if (k-33)//3 in (0,2) else 1)*k)%3)
def vectors():
    z=[int((j+1)%3==0)-int(j==0) for j,a,b in L]
    h=[int(b==0)-int(a==0) for j,a,b in L]
    ee=[[b*int((j+1)%3==i)-a*int(j==i) for j,a,b in L] for i in range(3)]
    for label,x in zip(['z','h','e1','e2','e3'],[z,h]+ee):
        yield label,coord(x)
for l,u in vectors():print(l,' '.join(('+'if a==1 else '-')+label(i) for i,a in enumerate(u) if a))
for d in range(3):
    # v(Y_j) variation j; tri1 indexing for s=1 is j=b-a, so opposite
    ev=[(-j)%3 for j in range(3)]+[0]*3+[(a-b)*int((a+b+c)%3==d)%3 for a,b,c in L]+[(d-j)%3 for j in range(3)]+[0]*3+[(-d-j)%3 for j in range(3)]+[0]*3
    print('d',d,[(l,sum(a*b for a,b in zip(u,ev))%3) for l,u in vectors()])
    assert [sum(a*b for a,b in zip(u,ev))%3 for l,u in vectors()]==[0,d,1,1,1]
