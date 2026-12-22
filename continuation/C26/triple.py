from pencil import *
from fractions import Fraction as Q
from sift import *
import sift
def norm(v):
    x,y,z=v
    return x**3+3*y**3+9*z**3-9*x*y*z
def cube(x):
    s=1 if x>=0 else -1;x=abs(x)
    r=round(x.numerator**(1/3));t=round(x.denominator**(1/3))
    if r**3==x.numerator and t**3==x.denominator:
        return s*Q(r,t)
def maps(d,h=(3,-2,0)):
    x,y,t=mul(mul(d,mul(d,d)),h)
    if not y*y-x*t:return
    b=cube(-Q(norm(h)*t,y*y-x*t))
    if b is None:return
    k=Q(-t,y*y-x*t)
    v=x+k*(x*x-3*y*t)
    u=y+k*(3*t*t-x*y)
    r=b*norm(d)
    if u:return u,r,v
def search(h):
    count=0
    for d in product(range(-h,h+1),repeat=3):
        if not primitive(d):continue
        m=maps(d)
        if m:
            print(d,m)
            count+=1
    print('count',count)
if __name__=='__main__':
    import sys
    search(int(sys.argv[1]))
