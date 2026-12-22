"""Check the regular order-three element and two normalizing involutions."""
from itertools import product, combinations

def basis(i):return tuple(int(i==j) for j in range(7))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(c,x):return tuple(c*a for a in x)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def dot(x,y):return x[0]*y[0]-sum(x[j]*y[j] for j in range(1,7))
def root(i,j,k):return sub(basis(0),add(add(basis(i),basis(j)),basis(k)))
def diff(i,j):return sub(basis(i),basis(j))
def refl(a,x):return add(x,mul(dot(a,x),a))
def matrix(f):return tuple(f(basis(i)) for i in range(7))
def apply(A,x):return tuple(sum(y*r[j] for y,r in zip(x,A)) for j in range(7))
def compose(A,B):return tuple(apply(A,x) for x in B)
I=matrix(lambda x:x)
def action(rlist):
    out=I
    for r in rlist:out=tuple(refl(r,x) for x in out)
    return out
pairs=[(diff(1,2),diff(2,3)),(diff(4,5),diff(5,6)),(root(1,2,3),root(4,5,6))]
g=action([r for a,b in pairs for r in [b,a]])
b=action([a for a,_ in pairs])
gg=compose(g,g)
assert compose(b,b)==I and compose(gg,g)==I and compose(g,b)==compose(b,gg)
simples=[diff(i,i+1) for i in range(1,6)]+[root(1,2,3)]
def m3(x):return tuple(a%3 for a in x)
def normalize(x):
    assert -sum(x[1:])==3*x[0]
    v=[x[i]+(x[0] if i<=3 else 0) for i in range(1,7)]
    return m3([sum(v[:j]) for j in range(1,6)]+[x[0]])
def add3(x,y):return m3(add(x,y))
def span(vectors):
    out={(0,)*6}
    for v in vectors:out.update({add3(x,mul(i,v)) for x in out for i in (1,2)})
    return out
def cohom(g):
    gv=[sub(apply(g,x),x) for x in simples]
    return span([normalize(x) for x in gv])
R=cohom(g)
assert len(R)==27
def q(x):
    v=normalize(x)
    return min(add3(v,y) for y in R)

a=action([diff(1,2),diff(3,5),root(1,2,4),root(3,4,5)])
assert compose(a,a)==I and compose(a,b)==compose(b,a) and compose(a,g)==compose(g,a)
expected=[[2,1,0,0,0,0],[2,1,0,0,0,0],[0,2,0,2,2,2],[0,0,0,2,1,0],[0,0,0,2,1,0],[1,2,0,2,1,0]]
assert [list(normalize(sub(apply(g,t),t))) for t in simples]==expected
x,y,z=simples[0],simples[2],simples[3]
assert len(span([normalize(x),normalize(y),normalize(z)]+list(R)))==3**6
for v,sa,sb in [(x,-1,1),(add(add(x,y),z),-1,-1),(add(x,z),1,1)]:
    assert q(apply(a,v))==q(mul(sa,v))
    assert q(apply(b,v))==q(mul(-sb,v))
    print('Eigenvector',normalize(v),'signs',sa,sb)
print('All lattice and normalizer checks passed')

# The additional order-eight element normalizing J.
word=[4,3,6,2,3,4,3,1,2]
t=action([simples[i-1] for i in reversed(word)])
u=compose(t,t)
assert compose(u,u)==a and compose(b,compose(t,b))==compose(t,u)
assert compose(t,g)==compose(gg,t)
S=set()
v=I
for i in range(8):
    S.update([v,compose(v,b)])
    v=compose(t,v)
assert len(S)==16
assert len({compose(s,r) for s in S for r in [I,g,gg]})==48
els={frozenset([I])}
todo=list(els)
for H in todo:
    for m in S-H:
        B=set(H)
        visit=[m]
        for x in visit:
            if x in B:continue
            B.add(x)
            visit.extend(compose(x,y) for y in [m]+list(H))
        B=frozenset(B)
        if B not in els:
            todo.append(B)
            els.add(B)
assert all(a in H or len(H)<=2 for H in els)
assert all(any(compose(y,y)==a for y in H) or len(H)<8 for H in els)
assert {x for x in S if compose(x,g)==compose(g,x) and compose(x,u)==compose(u,x)}=={
    I,u,a,compose(a,u)}
print('Order-48 subgroup and all',len(els),'subgroups of the semidihedral group verified')
