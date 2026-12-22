from collections import Counter
from math import comb

# Let h=t^3, u=r^2-1, G=h(h-9-6u)^2+4u^3.
def deriv(h,u):return h*(h-9-6*u)**2+4*u**3
for u in range(-4,8):
 for h in range(-3,9):
    G=deriv(h,u)
    gh=(h-9-6*u)*(3*h-9-6*u)
    gu=-12*h*(h-9-6*u)+12*u*u
    v=h*(h-9-2*u)*gh+u*(h-3-2*u)*gu
    if G and v%G:print('fail',u,h)
    if G and u in (-2,1,2) and h in (0,1,2):print(u,h,v//G)
