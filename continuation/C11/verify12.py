"""Run all degree-twelve tests from source with assertions enabled."""
from subprocess import run
from sys import executable

def run_python(label,script,*args):
    print('checking',label,flush=True)
    with open(label+'.log','w') as out:
        run([executable,'-B',script,*args],stdout=out,check=True)
if __name__=='__main__':
    assert __debug__
    run_python('twelve','nine.py','4')
    lines=open('twelve.log').read().splitlines()
    print(lines[:3],flush=True)
    assert lines[1]=='cases 14451 vec 259'
    run_python('twelve_w','twelve_w.py')
    run_python('twelve_expressions','twelve.py')
    run(['c++','-std=c++17','-O3','twelve.cpp','-o','twelve'],check=True)
    run_python('twelve_reconstruct','twelve_reconstruct.py','81','89')
    run_python('twelve_exact','twelve_exact.py')
    run_python('twelve_height','twelve_minors.py','h')
    run_python('twelve_disc','twelve_minors.py','d')
    for name in ('twelve_double','twelve_short','twelve_pair','tw_zero_count','tw_linear'):
        run_python(name,name+'.py')
    print('all degree-twelve certificates passed')
