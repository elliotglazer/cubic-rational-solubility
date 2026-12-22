"""Certify the final possible scalar at denominator valuation two."""
from denomcheck import coefficients,val,deriv
def third(E,b):
 F={m:sum(q*pow(b,i,729) for i,q in f.items())%729 for m,f in E.items()}
 D=[deriv(F,i) for i in range(4)]
 M=[[deriv(g,j) for j in range(4)] for g in D]
 p=[0,0,1,b]
 assert val(F,p)%3==0
 for j in (9,81,729):p[1]=(p[1]-val(F,p)*pow(val(D[1],p),-1,j))%j
 assert val(F,p)%729==0
 f=pow(val(D[1],p),-1,729)
 a=[1,-val(D[0],p)*f%729,0,0];c=[0,-val(D[3],p)*f%729,0,1]
 def B(P,u,v):return sum(val(M[i][j],P)*u[i]*v[j] for i in range(4) for j in range(4))*365%729
 A,L,C=B(p,a,a),2*B(p,a,c)%729,B(p,c,c)
 assert A%3==0 and A%9 and L%9==0 and (L*L-4*A*C)%243==0
 s=(-L//3)*pow(2*A//3,-1,81)%81
 V=[s*u+v for u,v in zip(a,c)]
 assert val(F,V)%81 in (36,45)
 assert sum(u*val(g,V) for g,u in zip(D,a))%27==0
 assert B(V,a,a)%3==0
if __name__=='__main__':
 E=coefficients()
 for b in range(729):
  if b%3:third(E,b)
 print('Third-class certificate verified for all 486 residue classes')
