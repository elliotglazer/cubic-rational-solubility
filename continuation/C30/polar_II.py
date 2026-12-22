from polar_param import *
N=1-9*l*l
Den=8*(1-l*l)
r2N=N*(9*Den-8*N)
r2D=Den**2
uN=8*N**2-7*N*Den+Den**2+(Den-N)*(3*Den-8*N)*l
uD=2*N*Den
def small(p):
    for u in (1+l,1-l,1+3*l,1-3*l,1+9*l,1-9*l,l):
        n=0
        while True:
            z,r=divpol(p,u)
            if r.d:break
            p=z;n+=1
        if n:print('(',fmt(u),')^',n,end='')
    print(fmt(p))
if __name__=='__main__':
    for p in [r2N,r2D,uN,uD,uD-uN,uN*r2N-uD*r2D]:small(p)
