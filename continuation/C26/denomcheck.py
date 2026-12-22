"""Finite Hensel certificates for the denominator branch with v3(u)=-2."""
from deepcoeff import allcoef,Q,vp,reduce
from deeptangent import val,deriv
def coefficients():
 out={}
 for m,f in allcoef().items():
  row={j:q*3**j for j,q in f.items()}
  assert all(vp(q)>=0 for q in row.values())
  out[tuple(map(int,m))]={j:reduce(q,729) for j,q in row.items()}
 return out
def test(E,b):
 F={m:sum(q*pow(b,i,729) for i,q in f.items())%729 for m,f in E.items()}
 D=[deriv(F,i) for i in range(4)]
 M=[[deriv(g,j) for j in range(4)] for g in D]
 p=[0,0,1,-b]
 assert val(F,p)%3==0
 for j in (9,81,729):p[1]=(p[1]-val(F,p)*pow(val(D[1],p),-1,j))%j
 assert val(F,p)%729==0
 f=pow(val(D[1],p),-1,729)
 a=[1,-val(D[0],p)*f%729,0,0];c=[0,-val(D[3],p)*f%729,0,1]
 def B(u,v):return sum(val(M[i][j],p)*u[i]*v[j] for i in range(4) for j in range(4))*365%729
 A,L,C=B(a,a),2*B(a,c)%729,B(c,c)
 assert A%3==L%9==C%81==0 and A%9 and L%27
 R=[A//3,L//9,C//27]
 roots=[s for s in range(27) if (R[0]*s*s+R[1]*s+R[2])%27==0]
 assert len(roots)==2 and all((2*R[0]*s+R[1])%3 for s in roots)
 w=[val(F,[3*s,3*s*a[1]+c[1],0,1])%81 for s in roots]
 assert sorted(min(x,81-x) for x in w)==[9,18]
if __name__=='__main__':
 E=coefficients()
 for b in range(729):
  if b%3:test(E,b)
 print('486 residue classes verified')
