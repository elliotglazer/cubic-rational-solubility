from subprocess import check_call,run
check_call(['clang++','-O3','-std=c++17','six_res5.cpp','-o','six_res5'])
n=0
for d in range(1,4):
    r=run(['./six_res5',str(d)],check=True,capture_output=True,text=True)
    print(r.stderr.strip())
    assert not r.stdout
    for s,row in zip((1,3),r.stderr.splitlines()):
        size=(1596-12*d if s==1 else 15840-144*d)*11**(6-2*d)*[0,1,9*12,9*106*12][d]
        assert row.startswith(f'd={d} s={s} tested {size} ') and row.endswith(' kept 0')
        n+=size
assert n==671022576
print(n,'degree-five tests complete')
