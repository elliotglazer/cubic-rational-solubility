from subprocess import check_call
from sys import executable
for name in ('two','four','five','finish'):
    print(name)
    check_call([executable,'-Bu','verify_six_'+name+'.py'])
print('all finite tests for the degree-six trigonal case have passed')
