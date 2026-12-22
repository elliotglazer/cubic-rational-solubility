"""Exact finite field checks for auxiliary.md over 600 base specializations."""
from mordell import samples


def test(row):
    p,z,u,s,w,alpha,beta,M,rho=row
    inv=lambda x:pow(x,-1,p)
    cls=lambda x:pow(x,(p-1)//3,p)
    d=z-z*z
    T=s**3
    v=lambda j:(u*pow(z,j,p)+inv(u*pow(z,j,p)))%p
    psi=lambda j:3*(s+1)*(s*v(j)-s*s-1)*inv(v(j)-1)%p
    count=0
    for j in range(3):
        X=u*pow(z,j,p)%p
        A=X**3-T
        E=X**3*T-1
        for k in range(3):
            Y=s*pow(z,k,p)%p
            D=lambda i:(Y*v(j)-pow(z,i,p)*Y*Y-pow(z,-i,p))%p
            N,H=X-Y,X*Y-1
            Uj=X*(X-1)
            Sk=Y*(Y-1)
            bj=beta*alpha**j%p
            P=3*(Y+1)*D(0)*inv(v(j)-1)%p
            assert cls(P)==cls(psi(j))*pow(bj,-k,p)%p
            B=z*D(1)*(Y+z*z)*inv(D(2)*(Y+z))%p
            Bp=B*pow((Y+z)*inv(Y+z*z),3,p)%p
            assert (B-1-(z-1)*Y*(Y-1)*(v(j)-1)*inv(D(2)*(Y+z)))%p==0
            assert (Bp-1-(z-1)*Y*(Y*Y-1)*(v(j)+2)*inv(D(2)*(Y+z*z)**2))%p==0
            for W,C,L in [
               (A*inv(E),alpha,M*rho),(-A*inv(E),alpha,u**3-1),
               (A*H**3*inv(E*N**3),alpha,P*rho*Uj*Sk),
               (B,bj,Sk*inv(P)),(Bp,bj,Sk*inv(P*rho)),
               (-B,bj,(Y*v(j)+2*Y**2-3*Y+2)*inv(D(0)))]:
                assert cls(W)==C
                assert cls(W*(W-1))==cls(L)
                count+=1
    G=-d**3*(u**3-T)%p
    Gb=d**3*(inv(u)**3-T)%p
    Gp=G*inv(s*u**3)%p
    Gpb=Gb*u**3*inv(s)%p
    M0=(G+Gb)*G*Gb%p
    assert M0==(Gp+Gpb)*Gp*Gpb%p
    assert cls(M0)==cls((u**3-1)*rho)
    t=d*(u-inv(u))*(s*v(0)-s**2-1)%p
    l=(v(0)*(1+s**2)+s*(v(0)**2-2))*inv(2)%p
    assert (t+6*l-2*(1-z*z)*(z*u-inv(u))*(s*v(2)-s*s-1))%p==0
    expected=(u*z*z*(u*z*z-1))*inv(u*(u-1))*psi(2)*inv(psi(0))
    assert cls((t+6*l)*inv(2*t))==cls(expected)
    return count


if __name__=='__main__':
    print(sum(test(row) for p in (1009,20011,40009) for row in samples(200,p)), 'table entries')
