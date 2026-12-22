from further import *
P,aux=first_lifts()
A,B=map(embD,productR([aux])[::-1])
for (H,zp,sgn,qp),sign in zip(P,(1,-1)):
 x,y=tangent_R_Q(qp,zp)
 if sgn*sign==1:A=A*x;B=B*y
 else:A=A*y;B=B*x
def resid(x):
    x=x.div(3*(x.val()//3))
    if x.val():return x.val()
    return fix(x,54,rho)[1]
def rescode(x):
    x=x.div(3*(x.val()//3))
    if x.val():return x.val(),x.div(x.val()).res()
    y,n=fix(x,54,rho)
    if n>54:return 55,0
    return n,(x*y.inv()**3-1).div(n).res()
if __name__=='__main__':
 x=A.div(A.val())*B.div(B.val()).inv()
 reps=[embed(z) for z in (a,zeta,1+a,e)]
 for h in reps:
    print('gen',h.val(),rescode(h))
 print('expected',rescode(x))
 # F3 row reduce
 data={}
 for i,v in enumerate(reps+[x]):
    n,r=rescode(v)
    expr=[0]*5
    expr[i]=1
    while n<=54 and n in data:
        vp,k,d=data[n]
        j=(-r*k)%3
        expr=[(u+j*y)%3 for u,y in zip(expr,d)]
        v=v*vp**j
        print('subtract',n,j,'expr',expr)
        n,r=rescode(v)
    print('reduced',n,r,expr)
    if n<=54:data[n]=(v,r,expr)
