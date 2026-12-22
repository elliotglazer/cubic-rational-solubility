from six_res_pair import *
def verify(line):
    V,W,X,Y=(trim(list(map(int,z.split()))) for z in line.split('|')[1:5])
    S=mul(W,W);R=add(S,sc(mul(V,V),3));K=add(sc(R,6),sc(S,2))
    C=add(mul(S,powp(X,3)),mul(K,powp(Y,3)))
    P=add(mul(mul(powp(X,3),mul(C,C)),S),sc(mul(powp(R,3),powp(Y,9)),7))
    F=mul(X,P)
    assert len(pgcd(X,P))==1 and len(pgcd(V,W))==len(pgcd(X,Y))==1
    assert all(val(X,z) or val(P,z) for z in range(q))
    d=len(oddpart(F))-1
    return d+d%2
if __name__=='__main__':
    print([verify(line) for line in open('six_res67.log') if line.startswith('d ')])
