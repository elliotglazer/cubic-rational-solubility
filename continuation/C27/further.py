from branch import *
from extensions import monogenic, over, fix, isc
gamma=beta*e.inv()
M,sigma,q=over(F,a,gamma,4)
# Products use Ext element on the left if factors have different types.
N,rho,Z=over(M,sigma,M(C),12)
def embed(x):
    return N(M(x))
def embD(x):
    t=(Z-1).div(9)
    # div(9) removes rho^9, correct to remove a itself
    Delta=t*embed(a).div(9).inv()
    return Delta**2*x[2]+Delta*x[1]+x[0]
def first_lifts():
    c=(0,1,0,0,0,1)
    target=(0,0,0,1,0,2)
    E=(0,0,0,0,0,1)
    lifts=[]
    for b in (c,localram.neg(c)):
        H,zp,s=next(points(b,target))
        # qP^3=−H, ratios lie in class gamma^s.
        ratio=(-H*gamma**(-s)).cube_root()
        qp=q**s*ratio
        assert (qp**3+H).val()>80
        lifts.append((H,zp,s,qp))
    aux=next(points(c,E))
    return lifts,aux
def tangent_T_Q(qp):
    return qp-zeta, qp*zeta-1
def tangent_R_Q(qp,zp):
    # π(1−Z/q)/(q−1)
    return (N(qp)-embD(zp))*pi,N(qp*(qp-1))
def run():
    print('tower valuations',sigma.val(),rho.val(),(q-1).val(),(Z-1).val(),(embD(z)-Z).val())
    P,aux=first_lifts()
    At,Bt=productR([v[:3] for v in P])
    assert cube(At,Bt*e)
    print('middle restriction to D verified')
    u=productR([aux])
    print('aux sign',aux[2])
    three=[M(1),M(zeta),M(zeta**2)]
    n_ok=0
    for i,j in product(range(3),repeat=2):
        A,B=M(1),M(1)
        qps=[]
        for (H,zp,sgn,qp),k in zip(P,(i,j)):
            qp=qp*three[k]
            qps.append(qp)
            x,y=tangent_T_Q(qp)
            if sgn==1:A=A*x;B=B*y
            else:A=A*y;B=B*x
        if not isc(A,B*e,18,sigma):continue
        print('middle restriction to M verified',i,j)
        B,A=map(embD,u)
        for (H,zp,sgn,_),sign,qp in zip(P,(1,-1),qps):
            x,y=tangent_R_Q(qp,zp)
            if sgn*sign==1:A=A*x;B=B*y
            else:A=A*y;B=B*x
        print('vals',A.val(),B.val())
        assert isc(A*embed(e), B*embed(1+a),54,rho)
        print('slope class in DM = [1+a]-[e]')
        n_ok+=1
    assert n_ok==3
if __name__=='__main__':run()
