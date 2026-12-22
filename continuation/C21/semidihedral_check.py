"""Independent permutation and local-group checks on the 27 line classes."""
from itertools import combinations,product
from collections import Counter
from math import gcd

def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(n,x):return tuple(n*a for a in x)
def ip(x,y):return x[0]*y[0]-sum(i*j for i,j in zip(x[1:],y[1:]))
def sub(x,*ys):
    for y in ys:x=add(x,mul(-1,y))
    return x
h,*e=[tuple(int(i==j) for i in range(7)) for j in range(7)]
lines=e+[sub(h,x,y) for x,y in combinations(e,2)]
lines.extend(sub(mul(2,h),*r) for r in combinations(e,5))
assert len(set(lines))==27
def refl(root):return tuple(lines.index(add(l,mul(ip(l,root),root))) for l in lines)
roots=[sub(e[i],e[i+1]) for i in range(5)]+[sub(h,*e[:3]),sub(h,*e[3:])]
idp=tuple(range(27))
S=[idp]+[refl(x) for x in roots]
def compose(x,y):return tuple(x[i] for i in y)
def inv(x):
    a=[0]*27
    for j,i in enumerate(x):a[i]=j
    return tuple(a)
def word(w):
    v=idp
    for i in w:v=compose(v,S[int(i)])
    return v
def group(gens):
    out={idp};todo=[idp]
    for x in todo:
        for s in gens:
            y=compose(s,x)
            if y not in out:out.add(y);todo.append(y)
    return out
def order(x):
    v=x;n=1
    while v!=idp:v=compose(v,x);n+=1
    return n
W=group(S[1:7])
g=word('124567');b=word('146');t=word('436234312');a=compose(t,t);a=compose(a,a)
assert order(g)==3 and order(a)==2 and order(t)==8 and order(b)==2
J=group([g]);P=group([t,b]);R=group([g,b,t])
def conjugate(h,x):return compose(h,compose(x,inv(h)))
def normalizer(G,gens,H):return {h for h in G if all(conjugate(h,x) in H for x in gens)}
NJ=normalizer(W,[g],J)
NR=normalizer(NJ,[t,b],R)
print('group sizes W,J,P,R,NJ,NR:',*(len(x) for x in (W,J,P,R,NJ,NR)))
# tr(V(w)) by intersection pairing of the seven h,e_i images.
def trace(w):
    images=[lines[w[i]] for i in range(6)]
    imageh=add(lines[w[6]],add(images[0],images[1]))
    return imageh[0]+sum(v[i+1] for i,v in enumerate(images))-1
all_order3={w for w in W if w!=idp and compose(w,compose(w,w))==idp}
assert len(W)==51840 and len(P)==16 and len(R)==48
print('Order-three elements by root trace',Counter(trace(w) for w in all_order3))
fixedpointfree={w for w in all_order3 if trace(w)==-3}
assert all(trace(j)==-3 for j in J if j!=idp)
assert len(fixedpointfree)==2*len(W)//len(NJ)
assert len(NJ)%16==0 and len(NJ)%32!=0
assert len(NR)//len(R)%2==1
print('P-fixed places having nontrivial J decomposition for D=R:',len(NR)//len(R))
# independent verification of SD16 action on E[3].
Mats=[(a,b,c,d) for a,b,c,d in product(range(3),repeat=4) if (a*d-b*c)%3]
def matmul(m,n):
    a,b,c,d=m;e,f,g,h=n
    return ((a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3)
def matord(u):
    n=1;v=u
    while v!=(1,0,0,1):v=matmul(v,u);n+=1
    return n
Z=(2,0,0,2)
assert all(matmul(x,x)==Z for x in Mats if matord(x)==4)
assert len(Mats)==48
print('GL2(F3) orders',Counter(matord(x) for x in Mats))
print('All checks passed.')
