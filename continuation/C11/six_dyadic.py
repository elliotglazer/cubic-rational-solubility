from six_stats import *
from six_profiles import vector_data
def envelope():
 G=defaultdict(list)
 for row in load_result():
  l,p,g,b,n,m,t,K=row
  if not K or p[0]<7:continue
  i,u,H,pp,mm,e,q,w,*ds=vector_data(l,p)
  j=p[5];beta=p[8]+p[9]
  G[l,beta,pp,mm].append(p)
 return G
def prepare():
 fp=open('six_dyadic.in','w')
 G=envelope()
 print('groups',len(G),'linear kernels',sum(len(x) for x in G.values()))
 stats=Counter()
 for idx,((l,beta,pp,mm),ps) in enumerate(G.items()):
  r=rtuple(l)
  n0=sum(map(abs,r[:3]));n1=sum(map(abs,r[3:6]));P=n0+2*n1
  j=max(p[5] for p in ps);q=min(p[6] for p in ps);w=min(p[7] for p in ps)
  c=0
  for y in (0,1):
   for t in range((P+6-9*y)//2+1):
    lo=min(max(t+3*y-n0-n1-p[1]-p[3]-j,-n0-j,-n0-j+(t-n1-p[3]+2)//3) for p in ps)
    hi=beta+n1-6*y-t
    c+=max(0,hi-lo+1)
  stats[c]+=1
  print(idx,*l,beta,pp,mm,j,q,w,max(p[1]+p[3] for p in ps),max(p[3] for p in ps),file=fp)
 fp.close()
 print('max kernel cols',max(stats),'sum',sum(n*t for n,t in stats.items()),'gaps',Counter(mm-pp for l,b,pp,mm in G))
if __name__=='__main__':prepare()
