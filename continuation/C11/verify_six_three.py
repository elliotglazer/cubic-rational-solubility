from subprocess import check_call,run
from six_res_pair import test
from five_disc import odd,trim,mul,add,scale
test()
p=11
H=[-9%p,0,0,1]
U=[(6*4-9)%p,0,0,1]
Y=mul([0,1],add(mul([0,0,0,1],mul(U,U,p),p),[-4*4**3%p],p),p)
assert len(odd(Y,p))==11
check_call(['clang++','-O3','-std=c++17','six_residual.cpp','-o','six_residual'])
r=run(['./six_residual'],capture_output=True,text=True,check=True)
print(r.stderr.strip())
print('survivor',r.stdout.strip())
T=[tuple(map(int,row.split()[3::2])) for row in r.stderr.splitlines()[1:]]
assert T==[(1,1),(24,0),(3936,0),(475224,0),(0,0),(0,0),(3672,0),(422496,0),(0,0),(0,0),(1176,0),(123264,0)]
assert list(map(int,r.stdout.split()))==[1,0,1,2,0,1,0,0,1,0,0,0,4,0,0,0,1,0,0,0]
print('residual trigonal test complete')
