from subprocess import check_call,run
from sys import executable
def compile_and_test(name,options):
    check_call(['clang++','-O3','-std=c++17',name+'.cpp','-o',name])
    for option in options:
        r=run(['./'+name]+option,capture_output=True,text=True,check=True)
        if r.stderr:print(r.stderr.strip())
        yield r.stderr.strip(),r.stdout.strip()
check_call([executable,'-Bu','verify_six_three.py'])
for d,((err,out),total) in enumerate(zip(compile_and_test('six_res4',[['1'],['2'],['3']]),[19167720,16968528,14727144]),1):
    assert not out
    assert err.splitlines()[-1]==f'd={d} k=4 tested {total} kept 0'
[(err,out)]=compile_and_test('six_pair4',[[]])
assert out=='p=11^2 tested 1742400 retained 0'
print(out)
[(err,out)]=compile_and_test('six_ell',[[]])
assert err.splitlines()==['curves 22','d=2 tuples 2402 systems 363316 tested 4359792 kept 0','d=3 tuples 286504 systems 385960 tested 4631520 kept 26']
assert len(out.splitlines())==26 and all(row.endswith(' mask 1') for row in out.splitlines())
print('all 26 remaining elliptic configurations force a split geometric cover')
