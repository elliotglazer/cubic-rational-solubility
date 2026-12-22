from local import *
def ok(w,u,A,B):
 C,G,T,M,rx,ry,sg=A
 C1,G1,T1,M1,rx1,ry1,sg1=B
 if (rx+rx1)%3 or (ry+ry1)%3:return
 if pair(w,add(C,C1)) or any(pair(add(G,G1),b) for b in [u,(2,0)]):return
 delta=tuple((x+y)%2 for x,y in zip(sg,sg1))
 if any(delta[:3]):return
 return (ax(T)+ax(T1)-2+delta[-1],ax(M)+ax(M1)-2+delta[-1],delta[-1])
cho=explore()
if __name__=='__main__':
 for w in vec:
  for u in vec:
   Xs=cho[w,u]
   out=Counter(r for a,b in product(Xs,repeat=2) if (r:=ok(w,u,a,b)))
   print(w,u,' '.join('%s:%d'%(''.join(map(str,k)),v) for k,v in sorted(out.items())))
