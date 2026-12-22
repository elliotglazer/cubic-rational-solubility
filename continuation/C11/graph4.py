"""Check all survivors of the b=4 filter by the original exact polynomial identity."""
from graph_height import verify
from height import pairs
import subprocess
from collections import defaultdict
seen=defaultdict(int)
survivors=[]
proc=subprocess.Popen(['./graph4'],stdout=subprocess.PIPE,text=True)
for line in proc.stdout:
 p,w,z,y,x=map(int,line.split())
 seen[p]+=1
 a=verify([w,z,y,x,1],p)
 if a:survivors.append((p,a))
assert proc.wait()==0
print('p, number checked',sorted(seen.items()))
assert set(seen)=={p for p,j,k in pairs(4)}
print('survivors',survivors)
assert not survivors
