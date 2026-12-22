from twelve_short import *
def data2():
 st=set()
 for data in cases(4):
  (e,h,v,i,j,beta),inf,(a,b,E,F),l=data
  if any(l) or E or F or a!=b or not a or inf[0]%6 or inf[1]%6:continue
  for ed in range(e//3+1):
   k=a//3;u=4-2*k;d=j+v+ed
   if d<u or d<v+ed or d==0:continue
   W=5*d-2+4*k-3*v-4*ed
   st.add((d,k,v,ed,j,W))
 return sorted(st)
if __name__=='__main__':
 print('b,k,v,eΔ,j,D/2, margin before sign, infinity costs')
 edge=[]
 for b,k,v,ed,j,W in data2():
  margin=W-4-(b-4+2*k)//2-2*j+ed
  assert b<=5
  if margin<=3+2*(min(b-1,2) if k==2 else 0):edge.append((b,k,v,ed,j,W,margin))
  print(b,k,v,ed,j,W,margin)
 assert edge==[(2,1,0,1,1,8,3),(2,1,1,0,1,9,3),(2,1,2,0,0,6,2),(2,2,2,0,0,10,5)]
