from collections import defaultdict
def determinant(M):
 D={0:{0:1}}
 for row in M:
  H=defaultdict(lambda:defaultdict(int))
  for S,Q in D.items():
   for j,entry in enumerate(row):
    if entry is None or S&(1<<j):continue
    idx,mul=entry
    if (bin(S>>(j+1)).count('1'))%2:mul=-mul
    R=H[S|(1<<j)]
    for mon,c in Q.items():R[mon+(1<<(4*idx))]+=c*mul
  D=H
 R=next(iter(D.values()))
 return {j:c for j,c in R.items() if c}
def res(A,B):
 def row(S,k):return [None]*k+S+[None]*(len(A)+len(B)-2-k-len(S))
 return determinant([row(A,i) for i in range(len(B)-1)]+[row(B,i) for i in range(len(A)-1)])
def terms(n):
 F=[(i,1) for i in range(n,-1,-1)]
 G=[(i,i) for i in range(n,0,-1)]
 disc=res(F,G)
 d=defaultdict(int)
 for mon,c in disc.items():
  assert mon>>(4*n)
  d[mon-(1<<(4*n))]-=c*(-1)**(n*(n-1)//2)
 plus=res([t for t in F if t[0]%2==0],[t for t in F if t[0]%2])
 for a,x in plus.items():
  for b,y in plus.items():d[a+b]+=x*y
 assert all(v%4==0 for v in d.values())
 for mon in sorted(d):
  if (d[mon]//4)%2==0:continue
  m=[j for j in range(n+1) for x in range((mon>>(4*j))%16)]
  assert len(m)==2*n-2
  yield m
if __name__=='__main__':
 with open('six_berl.hpp','w') as f:
  for n in range(2,7):
   T=list(terms(n));print(n,len(T),T[:5])
   print('constexpr unsigned char terms%d[][%d]={'%(n,2*n-2),file=f)
   for t in T:print('{'+','.join(map(str,t))+'},',file=f)
   print('};',file=f)
