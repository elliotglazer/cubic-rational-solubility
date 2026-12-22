from class_numbers import *
from fractions import Fraction as Q
def unit3(a):
 return (a.numerator*pow(a.denominator,-1,9))%9
def at3(D,n,u,v):
 h=0
 while n%3==0:n//=3;h+=1
 c=next(j for j in range(1,9,3) if (j*j+D//3)%9==0)
 x,z=Q(u,2),Q(v*c,2)
 for i in range(3*h):x,z=z,-x/3
 return unit3(x),unit3(z)
def do(a,b,p):
 D=discr(a,b)
 for n,m,c,u,v in three_torsion(D):
    if pow((u+sqrtmod(D,p)*v)*pow(2,-1,p),(p-1)//3,p)!=1: continue
    print(a,b,n,u,v,at3(D,n,u,v))
if __name__=='__main__':
 for a,b,p in [(-57,64,817723),(-192,73,21622681)]:do(a,b,p)
