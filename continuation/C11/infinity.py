from fractions import Fraction as Q
from math import gcd
def coeff(t,k):
    def conv(a,b):
        out=[Q(0)]*(k+1)
        for i,x in enumerate(a):
            for j,y in enumerate(b[:k+1-i]):
                if i+j<=k:out[i+j]+=x*y
        return out
    h=conv(conv(t,t),t)
    a=h[:]
    a[0]-=3;a[2]-=18
    v=[-1,0,3]
    return conv(h,conv(a,a))[k]+4*conv(v,conv(v,v))[k]
t=[1,2]
for i in range(2,9):
    base=coeff(t,i+1)
    diff=coeff(t+[1],i+1)-base
    t.append(-base/diff)
    print(i,base,diff,t[-1])
print('D',t[2]*t[2]-t[1]*t[3])
den=t[2]*t[2]-t[1]*t[3]
B=(t[4]*t[1]-t[3]*t[2])/den
C=(t[3]*t[3]-t[2]*t[4])/den
print('B,C',B,C,'disc',(B+t[1])**2-4*(C+B*t[1]+t[2]),'5th',t[5]+B*t[4]+C*t[3])
