"""Ordered Picard off-block descent tests, all arithmetic finite."""
import sys
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"C25"))
import picard_check as pc


def test(p):
    pc.field(p)
    z=pc.zeta
    div=pc.div
    phi=pc.phi
    norm_count=class_count=0
    for a,h in product(range(1,p),repeat=2):
        if (a**3+1)*(h**3+1)%p==0:
            continue
        g=div(a**3+1,h**3+1)
        A=(a+z)*(a+z*z)%p
        B=(a+z*z)*(h+1)%p
        C=(h+z)*(h+1)%p
        norm=(A**3+B**3*g+C**3*g*g-3*A*B*C*g)%p
        D=(a+z)**2*(a+z*z)*(h+z)*(h+z*z)**2
        P=-3*(1-z)*(h-z*a)*(h-z*z*a)**2
        assert div(norm,A**3)==div(P,D),(p,z,a,h,norm)
        norm_count+=1
        if (a**3-1)*(a**3-h**3)*(a**3*h**3-1)%p==0:
            continue
        u=a**3%p
        x=(u-h**3)%p
        y=u*(1-u*h**3)%p
        values=(x,y,u*x%p,div(y,u))
        if not pc.all_cubes(values):
            continue
        A,D,C=pc.second(values)
        M=pc.coeffs(values[0],values[2],values[1],values[3])[0]
        J1=(phi(div(h,a))+phi(h*a)+phi(-h))%3
        J2=(phi(div(h,a))-phi(h*a)+phi(-a)-phi(-div(1,a)))%3
        assert M==pc.cc(norm),(values,M,pc.cc(norm))
        assert (J1-2*D)%3==0 and (J2+A+C)%3==0,(values,A,D,C,J1,J2)
        class_count+=1
    return norm_count,class_count


if __name__=="__main__":
    checks=[test(p) for p in (7,13,19,31,37,43,61,73,97,103,127,139,151,163,181,193,199,211)]
    print("Norm identities, off-block digit comparisons",tuple(map(sum,zip(*checks))))
