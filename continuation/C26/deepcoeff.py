from deeptangent import model,Q,vp,reduce

def scaled_g(a):
 return {k:q*(Q(3,a)**k[-1]) for k,q in model(-a*a).items()}
def reconstruct(f):
 y=list(f);coeff=[];g=[Q(1)]
 for k in range(len(y)):
  for i,q in enumerate(g):
   if len(coeff)<=i:coeff.append(Q(0))
   coeff[i]+=y[0]*q
  y=[(v-u)/(k+1) for u,v in zip(y,y[1:])]
  g=[r-(k+1)*p for r,p in zip([0]+g,g+[0])]
 return coeff
def allcoef():
 s=[scaled_g(i) for i in range(1,22)]
 return {''.join(map(str,k)):{j:q for j,q in enumerate(reconstruct([u.get(k,0) for u in s])) if q} for k in s[1]}
if __name__=='__main__':
 for k,v in sorted(allcoef().items()):print(k,' '.join(str(q)+'a^'+str(j) for j,q in v.items()))
