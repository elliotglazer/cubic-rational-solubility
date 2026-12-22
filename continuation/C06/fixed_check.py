"""Small F3 checks for C06/fixed.md. No arithmetic theorems are tested here."""
from itertools import product

def rank(rows):
    mat = [[v % 3 for v in row] for row in rows]
    n = 0
    for i in range(len(mat[0])):
        pivot = next((j for j in range(n,len(mat)) if mat[j][i]),None)
        if pivot is None:
            continue
        mat[pivot],mat[n]=mat[n],mat[pivot]
        vec=mat[n]
        mat[n]=[x*vec[i]%3 for x in vec]
        for j in range(n+1,len(mat)):
            vec=mat[j]
            mat[j]=[(x-vec[i]*y)%3 for x,y in zip(vec,mat[n])]
        n+=1
    return n

p = [[1,0,1,0,0,1,0],[1,0,0,1,0,1,0],[1,0,0,0,1,1,0],[1,-1,0,0,0,0,0]]
c=[1,1,-1,-1,-1,0,0]
t=[1]*7
b=[0,0,0,0,0,1,-1]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))%3
assert rank(p)==4==rank([row[:5] for row in p])
assert rank(p+[b])==5
assert all(dot(row,v)==0 for row in p+[b] for v in [c,t])
count=0
for row in product(range(3),repeat=7):
    if dot(row,c):
        assert rank([r[:5] for r in p+[row]])==5
        assert rank(p+[b,row])==6
        count+=1
print(f"Ordinary ranks 4, 5, 6, 5 verified for all {count} exceptional rows.")

for e in (1,-1):
    for k in range(3):
        points={(a,b) for a,b in product(range(3),repeat=2) if (a+k-b-e*b)%3==0}
        assert points=={(((e+1)*b-k)%3,b) for b in range(3)}
        if e==1:
            assert {(a+b)%3 for a,b in points}=={(-k)%3}
        elif k==0:
            assert {a for a,b in points}=={0}
print("Diagonal H, R lines and translated H evaluation checked.")

for prime in [103,151,211,307,499]:
    z=next(x for x in range(2,prime) if x**3%prime==1)
    j=(2*z+1)%prime
    inv2j=pow(2*j,-1,prime)
    log={pow(z,i,prime):i for i in range(3)}
    powers=[1,z,z*z%prime]
    rows=set()
    for x,y in product(range(1,prime),repeat=2):
        if (x**3-y**3)%prime==0:
            continue
        r=[(powers[i]*x-powers[-i]*y)*inv2j%prime for i in range(3)]
        assert sum(r)%prime==0
        assert (-12*r[0]*r[1]*r[2]-(x**3-y**3)*inv2j)%prime==0
        rows.add(tuple(log[pow(v,(prime-1)//3,prime)] for v in r))
    assert len(rows)==27
    print(f"All 27 linear residue rows and product identity at p={prime}.")
