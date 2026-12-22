"""Deterministic finite tests in the notation of C30/parameter.md.
The determinant and outside readings are also tested away from the final locus."""
from collections import Counter
from itertools import product
from polar import det,mat
hits=Counter()
for p in [19,31,37,43,61,67,73]:
    def div(a,b):return a*pow(b,-1,p)%p
    def ok(a,b,r):return all(x%p for x in [r,r*r-1,a*a-4,b*b-4,a-b,a*r-r*r-1,b*r-r*r-1])
    def verify(A,B,e,h,v,Z,a,b,k,n,mode):
        D=A-B; m=A+B; R=a*A+b*B
        W=[a*A-b*B+3*n,k,n,A-B]
        G=mat(a,b,R+3*e,h,e,m)
        assert all(sum(x*y for x,y in zip(row,W))%p==0 for row in G),(p,A,B,e,h,v,Z,a,b,k,n,mode)
        assert det(G)%p==0
        def partial(a,I,J,K):return ((8*I+a*K-2*J)%p,(-2*K-4*a*I+a*J)%p)
        qa,xa=partial(a,A*A,A*(k+h),A*(n+e))
        qb,xb=partial(b,-B*B,B*(k-h),B*(n-e))
        d=(v+div(1,v))%p if mode!='AB0' else 0
        if mode=='AB0' and (a*b)%p==0:return
        Q=((d-b)*qa+(d-a)*qb)%p; X=((d-b)*xa+(d-a)*xb)%p
        if mode=='AB0':
            assert (X+Z*Q)%p==0 and Q
        else:
            if mode=='m0':
                Q0=(1-e*e+div(v*(v-d),4))%p
                scale=-4*e
            else:
                Q0=(div(e*e-D*D,1-D*D)+div(v*((1+e*e)*v-d*e*e),4*e*(e+v)))%p
                scale=div(-4*D*(1-e*e)**2*(e+v),e**4)*div(e,e+Z)
            assert (Q-scale*(Q0+div(v*Z,2)-Z*Z))%p==0,(mode,p,Q,scale,Q0,Z,v)
            assert (X-scale*(-div(v,2)-Q0*Z+div(d*Z*Z,2)))%p==0
            if (2*Q0-1)%p==0:
                assert (X-Q*(Z+div(1,Z)))%p==0
                hits['outside']+=1
        hits[mode]+=1
    for e,Z in product(range(1,p),repeat=2):
        v=pow(Z,3,p)
        if any(x%p==0 for x in [e*e-1,e+Z,e+v,v*v-1]):continue
        a,b=(v-2*e)%p,(v+2*e)%p
        if ok(a,b,v):
            verify(div(1,2),-div(1,2),e,-e*Z,v,Z,a,b,1+Z*Z,Z,'m0')
        for D in [1,2,3,4,5,-1,-2,-3]:
            A=div(1+D,2);B=div(1-D,2)
            R=(div((1-e*e)*v,e*e)-2*e)%p
            E=(-D*(R+2*e+div(2,e)))%p
            a=div(R+E,2*A) if A else 3
            b=div(R-E,2*B) if B else 3
            if (not A or not B) and (e+v)%p:continue
            if not ok(a,b,v):continue
            n=div(D*(1+e*Z),e+Z)
            k=D*(1-div((1-e*e)*Z*Z,e*(e+Z)))
            h=(1+div((1-e*e)*Z,e))%p
            verify(A,B,e,h,v,Z,a,b,k,n,'main')
    for Z in range(1,p):
        v=pow(Z,3,p);e=-v
        if (e*e-1)%p==0 or (e+Z)%p==0:continue
        for D in [1,-1]:
            A=div(1+D,2);B=div(1-D,2)
            R=(-e-div(1,e))%p
            a,b=(R,3) if A else (3,R)
            if (a*a-4)*(b*b-4)*(a-b)%p==0:continue
            n=div(D*(1+e*Z),e+Z)
            k=D*(1-div((1-e*e)*Z*Z,e*(e+Z)))
            h=(1+div((1-e*e)*Z,e))%p
            verify(A,B,e,h,v,Z,a,b,k,n,'AB0')
    for e,D in product(range(2,p-1),repeat=2):
        w=1-e*e
        N=3-4*e*e+D*D
        P=(1-D)**2-4*e*e;Q=(1+D)**2-4*e*e
        r=div(e*N,1-D*D)
        a=(div(4*w*w,e*(1+D)**2)-e-div(1,e))%p
        b=(div(4*w*w,e*(1-D)**2)-e-div(1,e))%p
        if not ok(a,b,r):continue
        c=div(a*r*r-2*r,r*r-1)
        assert c==div(-e*N*(7+4*D+D*D-4*e*e),(1+D)**2*Q)
        assert ((b*c-c*c-1)%p==0)==((4*(1-D*D)**2+4*D*(1-D)*(D+3)*Q+8*D*Q*Q+D*Q**3)%p==0)
        ci=div(2*r-a,r*r-1)
        assert ci==div((D+3)*(1-D),e*Q)
        assert ((b*ci-ci*ci-1)%p==0)==((4*e*e-D*(D+3))%p==0)
        hits['elimination']+=1
        if (4*e*e-D*(D+3))%p==0 and ci:
            H=div(r,ci)
            assert (r*r-H*(9-8*H))%p==0
            assert (a-r*(8*H-7+div(1,H)))%p==0
            hits['final']+=1
print(sorted(hits.items()))
from polar_param import Y0,NN,CC,d0,d1,Q0,l
assert not (-Y0*NN**2*CC-4*d1**3*(d1-d0)*(d1+d0)**3*Q0*(l+1)*(2*l*l+l+2)).d
assert not ((l+1)**3*Y0*NN**2+l**3*(2+3*l+3*l*l+2*l**3)*4*d1**2*(d1*d1-d0*d0)**2).d
print('Exact polynomial checks on the I parametrization passed')
