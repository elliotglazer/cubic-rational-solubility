"""Finite consistency checks for the formulas in tangent.md."""
def inv(x): return pow(x,-1,p)
def div(x,y): return x*inv(y)%p
used=0
checked=0
for p in (7,13,19,31,37,43,61,67,73,79):
    el=next(i for i in range(p) if (i*i+3)%p==0)
    zeta=div(el-1,2)
    for a in range(1,p):
        H=(a*a+27)%p
        D=2*a*H%p
        if not (H*(a*a-9)*(a*a+3))%p:
            continue
        used+=1
        h=div((a-3)**3,D)
        j=div((a+3)**3,D)
        q=(j-h)%p
        m=h*j%p
        assert (h+j-1)%p==0
        A0=div((a+3)**3+(3-a)**3,D)
        assert A0==q
        r1=div((a+3)**3,27)
        r2=div((3-a)**3,27)
        b=div(-4*m,q*q)
        alpha=div(m*D,27*q)
        beta=div(-3*(a*a-9),D*q)
        assert (16*alpha*beta**3+b*b)%p==0
        for u in range(1,p):
            theta=div(a+3*el,a-3*el)
            B=(H*u**3-108*a)%p
            C=18*a*H*u%p
            Z0=((a-3*el)*B+18*a*el*(a-3*el)**2)%p
            Z1=((a+3*el)*B-18*a*el*(a+3*el)**2)%p
            S0=(D*B**3-C**3)%p
            assert (theta**2*Z0**3+inv(theta)**2*Z1**3-S0)%p==0
            P0=-Z0*Z1%p
            P1=-theta**2*Z0**3%p
            assert (P1*(P1+S0)-P0**3)%p==0
            M=(m*m*u**3+D*q)%p
            A=-3*D*m*u%p
            Z=(M-3*D*j)%p
            W=(M+3*D*h)%p
            S=(D*M**3-A**3)%p
            T=D*S%p
            L=(a-3)*Z%p
            N=(a+3)*W%p
            assert (S-L**3-N**3)%p==0
            if M*S==0: continue
            g=div(A**3,D*M**3)
            t=div(-m*m*u**3,D*q)
            assert (4*g*(t-1)**3-27*b*t)%p==0
            for v in range(1,p):
                if (t*(v*v+v+1)-(v-1)**2)%p: continue
                assert (4*g*v**3+b*(v**3-1)**2)%p==0
                def at(x):
                    z=alpha*(x**3-1)%p
                    y=div(A*x*x,D*M*M*(x**3-1)*beta)
                    assert (T*z*y**3-(z-r1)*(z-r2))%p==0
                    return z,y
                z,y=at(v)
                zb,yb=at(inv(v))
                assert (z*zb-4*alpha*alpha*g*inv(b))%p==0
                for r in (r1,r2):
                    assert ((z-r)*(zb-r)-r*r*(1-g))%p==0
                checked+=1
print(f'Checked both tangent identities in {used} specializations of a.')
print(f'Checked the genus-two quadratic points and all readings in {checked} split fibers.')

joined=coverage=0
for prime in (7,13,19,31,37,43,61,67,73,79):
    p=prime
    el=next(i for i in range(p) if (i*i+3)%p==0)
    zeta=div(el-1,2)
    for a in range(1,p):
        H=(a*a+27)%p
        D=2*a*H%p
        if not (H*(a*a-9)*(a*a+3))%p: continue
        h=div((a-3)**3,D)
        j=1-h
        q=(j-h)%p
        m=h*j%p
        c1,b1=18*a,div(-108*a,H)
        c2,b2=div(-3*D,m),div(D*q,m*m)
        e=div(c2,c1)
        k=e*b1%p
        z0=div(b2,k)
        if z0*z0%p!=e:
            for z in range(p):
                B=z*(z*z-e)%p
                if not B or z==z0: continue
                U=div(k*(z-z0),B)
                V=z**3*U%p
                assert (c1*(V+b2)-c2*z*(U+b1))%p==0
                assert (U*U*B**3-k*k*(z-z0)**2*B)%p==0
                joined+=1
        theta=div(a+3*el,a-3*el)
        def terms(V):
            M=(m*m*V+D*q)%p
            L=(a-3)*(M-3*D*j)%p
            N=(a+3)*(M+3*D*h)%p
            A=(zeta*N+zeta*zeta*L)%p
            B=(zeta*L+zeta*zeta*N)%p
            S=(L**3+N**3)%p
            assert ((L+N)*A*B-S)%p==0
            assert ((A+B+L+N))%p==0
            if S:
                X=-div(S,L+N)%p
                Y=div(S*A,L+N)
                assert (Y*(Y+S)-X**3)%p==0
                assert Y==A*A*B%p
            return M,L,N,A,B
        M,L,N,U0,V0=terms(0)
        lval=div(U0*V0,H*M*M)
        assert lval==div(a*a+3,12)
        _,_,_,U1,V1=terms(1)
        assert div(V1-V0,U1-U0)==theta
        c=div(-V0,V1-V0)
        d=div(-U0,U1-U0)
        assert c!=d
        for x in range(p):
            if (x*x-1)*(x+el)%p==0: continue
            P=div(c*(x+el)**3-d*(x-el)**3,6*el)
            V=div(P,x*x-1)
            M,L,N,A,B=terms(V)
            assert (V*(x*x-1)**3-P*(x*x-1)**2)%p==0
            assert (B*(x+el)**3-A*theta*(x-el)**3)%p==0
            A0=a*x+3
            A1=(a+3)*x-3*(a-1)
            A2=(3-a)*x-3*(a+1)
            Ha=a*x*(x*x-9)+27*(x*x-1)
            assert div(A0*A1*A2,m*m)==P
            assert (L+N+div(2*a*(a*a-9)*Ha,x*x-1))%p==0
            assert (c-div((3+a*el)**3,m*m))%p==0
            assert ((V-c)*(V-d)-div(a*a*(a*a-9)**2*(x*x+3)**3,m**4*(x*x-1)**2))%p==0
            if Ha%p==0:
                assert (A2*(x+1)*(x-3)**3-A1*(x-1)*(x+3)**3)%p==0
            if V!=0 and (x-el)%p and (A1*A2)%p:
                C=div(D*(3+a*el),(a*a-9)**2)
                Cb=div(D*(3-a*el),(a*a-9)**2)
                assert (D*C**3-c)%p==0
                kk=div(x+el,x-el)
                ap=[(Cb-kk*zeta**i*C)%p for i in range(3)]
                bp=[(1-kk*zeta**i)%p for i in range(3)]
                mp=div(D,V)
                b0=div(ap[0],bp[1])
                c0=div(ap[0]*ap[1],bp[1]*bp[2])
                assert (mp*(Cb**3-kk**3*C**3)-(1-kk**3))%p==0
                assert (ap[2]*c0*mp-bp[0])%p==0
                assert (ap[2]*bp[1]*A1*(x-1)-ap[1]*bp[2]*A2*(x+1))%p==0
                norm=(1+mp*b0**3+mp**2*c0**3-3*mp*b0*c0)%p
                assert norm
                coeff=div(norm*ap[1]*ap[2]**2*bp[1]**2*bp[2],kk**3)
                if 'known' not in globals(): known={}
                assert known.setdefault((a,p),coeff)==coeff
            coverage+=1
print(f'Checked {joined} quintic joins and {coverage} degree-seven specializations.')
print('The anti-invariant second point and both endpoint normalizations agree.')
