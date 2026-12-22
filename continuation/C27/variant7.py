from profile7 import *
def graded(R):
    D=valcode(R)[0]
    if D>21:return 'zero'
    B=[R]
    for i in range(1,8):
        if 2*i*3<D:
            try:B.append(small(1+a**i,R)[0])
            except AssertionError:pass
        B.append(small(-1+a**i,R)[0])
    disc=1-4*R
    j=disc.val()
    if j%2==0 and j<22 and disc.div(j).res()==1:
        y=F(1)
        d=disc.div(j)
        for _ in range(8):y=(y+d*y.inv())*F(2).inv()
        h=(y*a**(j//2)-1)*F(2).inv()
        assert (h*(1+h)+R).val()>65
        B.append(h)
    return sorted(span(B))
def variants():
    for d,h,z in product((2,4),[1,-1],[1,-1]):
        A=h*a**(16-3*d)
        V=-1+z*a**d
        m=A*(1+V**3)*(1+A*V**3).inv()
        C=1-m
        T=C*(1+V**3*C).div(3*d)
        T=T*F(z)
        b=graded(T)
        print('d,h,z',d,h,z,'C digits',(C-1).div(16).res(),(C-1+h*z*a**16).div(20).res(), 'T',valcode(T),b, 'X',sum(i%2==0 for i in b))
if __name__=='__main__':variants()
