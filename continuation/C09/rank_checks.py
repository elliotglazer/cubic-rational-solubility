"""Small consistency checks for rank-input.tex. They cannot certify global existence."""
from fractions import Fraction
from itertools import product
from pathlib import Path
from hashlib import sha256

def test_norm():
    count = 0
    for d,a,b in product([-14,-5,-2,2,3,5,9,14],range(-8,9),range(-8,9)):
        if not a*b:
            continue
        a,b=Fraction(a,3),Fraction(b,5)
        # The multiplication-by-(a δ+b δ²) matrix in the basis 1,δ,δ².
        w=((0,b*d,a*d),(a,0,b*d),(b,a,0))
        norm=sum(w[0][i]*(w[1][(i+1)%3]*w[2][(i+2)%3]-
                          w[1][(i+2)%3]*w[2][(i+1)%3]) for i in range(3))
        t=-norm
        x,y=-d*a*b,d*a**3
        assert norm==d*a**3+d**2*b**3
        assert t and y+t==-d**2*b**3
        assert y*(y+t)==x**3
        assert (y+t/2)**2==x**3+t**2/4
        # Minimal polynomial by trace zero and the quadratic coefficient.
        assert 3*x==-sum(w[i][j]*w[j][i] for i in range(3)
                         for j in range(i+1,3))
        count+=1
    print(f"Tested {count} rational ordered norm identities, both elliptic models and the first reading.")

def test_dimensions():
    rows=[('F',0,3,2,0,0),('E1 mixed or V',1,2,1,0,1),
          ('E2 mixed, V, A11.3',1,1,1,0,0),('E2 active',1,1,1,0,0),
          ('E2 inactive',2,2,1,2,0)]
    for name,a,o,m,b,minimum in rows:
        t=a+o-m-b
        possible=[]
        for rank,corank,i in product(range(6),repeat=3):
            # I=G[lambda] intersect lambda G. Perfect finite evenness only when corank=0.
            if rank<minimum or a+o!=m+rank+i or i<b+corank or (corank==0 and i%2):
                continue
            possible.append((rank,corank))
            assert rank+corank==t
            if rank%2==t%2:
                assert not corank
        assert sorted(possible)==[(t-1,1),(t,0)]
        print(f"{name}: possible (rank,Sha-corank) under these bounds {possible}; Selmer corank {t}.")

if __name__=='__main__':
    test_norm()
    test_dimensions()
    for name in ('wild','additive','degrees','elliptic-input','rank-input'):
        source=Path(name+'.tex').read_bytes()
        log=Path(name+'.log').read_text()
        assert not any(term in log for term in ('Undefined control','Overfull','LaTeX Warning:', 'Underfull'))
        assert Path(name+'.pdf').stat().st_size>10000
        print(name,sha256(source).hexdigest())
    print("All five TeX logs and output checks passed.")
