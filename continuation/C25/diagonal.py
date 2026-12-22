"""Residue grids of the two diagonal plane sections in diagonal.md."""
from itertools import product
from collections import Counter

def data(grid):
    x=grid[0][0]
    p=(grid[1][0]-x)%3
    q=(grid[0][1]-x)%3
    assert all(grid[a][b]==(x+p*a+q*b)%3 for a,b in product(range(3),repeat=2))
    if p*q:kind='R'
    elif p+q:kind='H'
    else:kind=str(x)
    triples=sum(int(len(set(row))==1 and row[0]==2) for row in list(grid)+list(zip(*grid)))
    return kind,triples

def verify():
    counts=Counter()
    for i,k,j,t,s in product(range(3),repeat=5):
        for eps in (1,-1):
            u,v=i+j,k+j
            L=[[(eps*(u-a)-1+t*(i-a)+s*(b+k))%3 for b in range(3)] for a in range(3)]
            M=[[(eps*(c-v)-1+t*(d+i)+s*(k-c))%3 for d in range(3)] for c in range(3)]
            for sign in (1,2):
                A=[[(sign*x)%3 for x in r] for r in L]
                B=[[(sign*x)%3 for x in r] for r in M]
                r,n=data(A)
                r1,n1=data(B)
                if r1=='R':
                    r,r1=r1,r
                    n,n1=n1,n
                chi={('H','H'):4,('R','R'):2,('R','H'):3,('R','0'):0,('R','1'):3,('R','2'):9}
                key=(r,r1)
                assert key in chi
                coeff={'0':0,'1':1,'2':2,'R':1,'H':1}
                def square(grid):
                    return sum(grid[a][b]*(-grid[a][b]+sum(grid[a])+sum(row[b] for row in grid)-2*grid[a][b]) for a,b in product(range(3),repeat=2))
                cross=sum(A[a][b]*B[c][(a+b-c)%3] for a,b,c in product(range(3),repeat=3))
                assert cross==27*coeff[r]*coeff[r1]
                square9=square(A)+square(B)+2*cross
                assert square9%9==0
                assert 1+(square9//9-3*(coeff[r]+coeff[r1]))//2==chi[key]
                assert n+n1=={'H':1,'R':0,'0':0,'1':0,'2':6}[r]+{'H':1,'R':0,'0':0,'1':0,'2':6}[r1]
                counts[(key,chi[key]-n-n1)]+=1
    print('Grid pairs and adjusted Euler characteristics',sorted(counts.items()))
    print('Total checks',sum(counts.values()))

if __name__=='__main__':verify()
