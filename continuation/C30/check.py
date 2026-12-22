"""Independent finite-field checks of the phase and orientation formulas in ordered.md.
Test all r with r^3 != 1 and all Fermat pairs on the listed split primes.
These checks exercise the identities, not any global finiteness claim.
"""
primes = [7,13,19,31,37,43,61,67,73,79,97,103,109,127,139,151,157,163,181,193,199]
nr = nf = 0
for p in primes:
    def div(a,b):
        return a*pow(b,-1,p)%p
    for z in (z for z in range(2,p) if (z*z+z+1)%p==0):
        lam=(2*z+1)%p
        def R(r):
            s=(1+r+r*r)%p
            return (-s%p,(1-z*r)*s%p)
        for r in range(1,p):
            a=(1-r**3)%p
            if not a:continue
            x,y=R(r)
            assert (y*y+3*x*y+a*y-x**3)%p==0
            assert (3*x**3+9*x*x+9*a*x+3*a*a)%p==0
            l=div(y,x)
            xx=(l*l+3*l-x)%p
            yy=(-(l+3)*xx-a)%p
            assert (xx,yy)==R(z*z*r%p)
            ty=(2*y+3*x+a)%p
            m=div(3*x*x-3*y,ty)
            assert (m-lam*(r-z*z))%p==0
            assert (1-div(m*x,y))%p==z
            nr+=1
        for X in range(1,p):
            for Y in range(1,p):
                if (Y**3-X**3-1)%p:continue
                q=div((1+X)**3,1+X**3)
                U=div(1+X,Y)
                assert (U**3-q)%p==0 and (q-1-div(3*X,X**2-X+1))%p==0
                assert div((Y-X)*(Y-1),X)==div((U-1)**3,q-1)
                assert div(q-1,3*q)==div(X,(X+1)**2)
                def matched(X,Y):
                    return [(R(div(z**i*X,Y))[0],R(div(1,Y))[0]) for i in range(3)]
                match=matched(X,Y)
                assert len({a for a,b in match})==3 and len({b for a,b in match})==1
                nf+=1
print(f"Passed {nr} normalized three-torsion tests and {nf} Fermat/phase tests.")
