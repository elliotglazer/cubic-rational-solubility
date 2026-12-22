"""Local unit classifications for n=1. No claim about global primary radicals."""
from itertools import product

def local(b):
    # O/(pi^(3b/2)), pi^b=3, b even. Depth 3b/2 is cubical by
    # x -> x+x^3 on residue F3. For units v enumerate Y=pi^(3m) v.
    modulus = (9,)*(b//2) + (3,)*(b//2)
    def times(x,y):
        c=[0]*b
        for i,xi in enumerate(x):
            for j,yj in enumerate(y):
                k=i+j
                if k<b:
                    c[k]+=xi*yj
                else:
                    c[k-b]+=3*xi*yj
        return tuple(ci%mi for ci,mi in zip(c,modulus))
    def add(x,y):
        return tuple((xi+yi)%m for xi,yi,m in zip(x,y,modulus))
    def pi(j):
        return tuple(3**(j//b) if i==j%b else 0 for i in range(b))
    units=[v for v in product(*(range(m) for m in modulus)) if v[0]%3]
    cubes={times(v,times(v,v)) for v in units}
    assert len(units)==3**b*len(cubes)
    image=set(cubes)
    depths=[]
    keys=set()
    for j in range(0,3*b//2,3):
        for v in units:
            if j==0:
                tests=[add(v,pi(0))]
            else:
                tests=[add(v,pi(j)),add(pi(0),times(v,pi(j)))]
            if any(times(v,u) in cubes for u in tests):
                keys.add(j)
                if v not in image:
                    image.update({times(v,u) for u in image})
                    image.update({times(v,u) for u in image})
    for j in range(1,3*b//2):
        if j%3 and add(pi(0),pi(j)) in image:
            depths.append(j)
    assert len(image)==len(cubes)*3**len(depths)
    assert depths==({2:[],6:[4,5,7,8]}[b])
    print('Degree',b,'units',len(units),'K(1) grades',depths,'tested valuations',sorted(keys))

def profiles():
    C2=(2,0,3); C3=(3,2,4); C6=(6,4,7)
    # row: inert, r, wild copies, tame k1,k2,kF, number of real places
    rows=[
        (True,0,[C2,C2],(2,1,3),0),
        (True,1,[C2],(1,0,2),0),
        (False,0,[C2,C2,C6],(0,0,0),2),
        (False,1,[C3,C3,C2],(0,0,0),0),
    ]
    num=0
    for (inert,r,old,(tk1,tk2,tkf),real),J in product(rows,[100,102,104,120,1000]):
        d,k,f=(sum(column) for column in zip(*old))
        N=d+12*J
        assert N%2==0 and N%3!=0
        l=J
        k1=k+7*J+tk1
        k2=k+7*J+tk2
        kf=f+14*J+tkf
        h=1+l+(N-real)//2
        assert k1-h==-1 and k2-h==-1-int(inert)
        assert kf-2*h==3-2*r
        assert 8*J+J+40<N and 8*J-7*J>=100
        assert 2*(5*J+J//2)+40<N and 2*3*J+40<N
        assert (5+3-7)*J>=100 and (5-3+7)*J>=100
        num+=1
    print('Signature, indices, growing block capacities:',num,'profiles')

if __name__=='__main__':
    local(2)
    local(6)
    profiles()
