from subprocess import run,check_call
from six_survive import verify
def compile_and_run(name,options):
    check_call(['clang++','-O3','-std=c++17',name+'.cpp','-o',name])
    for opt in options:
        r=run(['./'+name]+opt,capture_output=True,check=True,text=True)
        print(name,*opt)
        if r.stderr:print(r.stderr.strip())
        yield r.stdout.strip(),r.stderr.strip().splitlines()

[(out,err)]=compile_and_run('six_ell',[['extra']])
assert not out and err==['curves 22','d=2 tuples 4804 systems 665032 tested 7980384 kept 0','d=3 tuples 0 systems 0 tested 0 kept 0']
[(out,err)]=compile_and_run('six_pair6',[[]])
print(out)
assert not err and out.splitlines()==['s=1 tested 1713481 loose 1713481 kept 0','s=3 tested 209116919 loose 0 kept 0']
opts=[['2','6'],['3','6'],['3','6','full'],['3','7']]
rows=[
    (108,[1710720,18519732,203589936]),
    (11448,[1507586,15972536,176852950]),
    (3888,[46098,491188,5460562]),
    (11448,[17854755,173739306]),
]
for (out,err),args,(count,tests) in zip(compile_and_run('six_res67',opts),opts,rows):
    assert err[-1-len(tests)]==f'd={args[0]} k={args[1]} denominator choices {count}'
    for j,c in enumerate(tests):
        s=2*j+int(args[1])%2
        r=4 if args[1]=='7' and s==1 else 0
        row=err[-len(tests)+j]
        assert row.startswith(f's={s} matched ') and row.endswith(f' tested {c} loose {r} kept {r}')
    if args[1]=='7':
        assert all(line.startswith('d 3 k 7 s 1 |') for line in out.splitlines())
        deg=[verify(line) for line in out.splitlines()]
        print('exact odd-part degrees',deg)
        assert deg==[52]*4
    else:assert not out
[(out,err)]=compile_and_run('six_ell6',[[]])
assert not out and err==['curves 22','d=2 tuples 2402 admissible 1522 matrices 219168 systems 26930204 rejected 404456 tested 28881948 kept 0','d=3 tuples 286504 admissible 183096 matrices 34931808 systems 31099886 rejected 666054 tested 30433832 kept 0']
print('remaining degree-six and degree-seven tests complete')
