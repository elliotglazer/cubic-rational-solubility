"""Verify the additive Hesse sources and repeat the finite checks.

Run python3 -B verify-family.py. Add --build to run cached Tectonic in
an isolated directory. Neither mode verifies the mathematical hypotheses.
"""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

base = Path(__file__).resolve().parent
pages = {'wild':54, 'additive':60, 'degrees':4, 'elliptic-input':3,
         'rank-input':4, 'rational':8, 'inverse':9}
tests = ['universal_check','extension_checks','../C16/comparison_check',
         '../C18/check_additive','../C24/branch_check','../C24/profiles_check',
         '../C24/ordered_check','../C24/twisted_check','checks','geometry_check',
         'degree_checks','elliptic_checks','rank_checks','../C24/shift_check',
         'inverse_checks']
replay_math = {
    'rank_checks': 'import rank_checks as m; m.test_norm(); m.test_dimensions()',
    'inverse_checks': 'import inverse_checks as m; m.check_probabilities(); m.check_characters(); m.check_shifts()',
}

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

def check_source(name, expected, build, scratch):
    p = base / (name + '.tex')
    src = p.read_text()
    assert digest(p) == expected[p.name], p
    labels = Counter(re.findall(r'\\label\{([^}]+)\}',src))
    refs = set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',src))
    assert max(labels.values(),default=0)<=1 and not refs-labels.keys(), name
    assert src.count(r'\end{document}') == src.count(r'\documentclass') == 1
    assert '% Pending' not in src
    print(p.name,digest(p),len(labels),'labels',len(refs),'distinct references')
    if build:
        (scratch / p.name).write_bytes(p.read_bytes())
        result = subprocess.run(['tectonic','--untrusted','--only-cached','--keep-logs',p.name],
                     cwd=scratch, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(result.stdout)
        log = (scratch / (name+'.log')).read_text()
        assert f'{name}.xdv ({pages[name]} pages,' in log, name
        assert not re.search(r'^!|Overfull|Underfull|LaTeX Warning|[Uu]ndefined|[Mm]ultiply defined',log,re.M), name
        doc = (scratch / (name+'.pdf')).read_bytes()
        assert len(doc)>10000 and doc.startswith(b'%PDF-') and doc.rstrip().endswith(b'%%EOF')
        print('  clean build,',pages[name],'pages')

def check_run(stem, expected):
    script = base / (stem+'.py')
    evidence = script.with_suffix('.txt')
    assert digest(script)==expected[stem+'.py'] and digest(evidence)==expected[stem+'.txt'], stem
    ref = evidence.read_text().strip()
    args = [script.name]
    if stem in replay_math:
        args = ['-c',replay_math[stem]]
        marker = 'wild ' if stem=='rank_checks' else 'rational '
        ref = ref.split('\n'+marker,1)[0].rstrip()
    result = subprocess.run([sys.executable,'-B',*args],cwd=script.parent,
                             capture_output=True,text=True,check=True)
    if result.stderr or result.stdout.strip()!=ref:
        raise AssertionError((stem,result.stdout,result.stderr,ref))
    print(stem,'matched')

def main():
    if not __debug__:
        raise RuntimeError('Enable Python assertions for this replay.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build',action='store_true',help='also run Tectonic using cached packages')
    build = parser.parse_args().build
    expected = {}
    for line in (base/'family.sha256').read_text().splitlines():
        h,name = line.split()
        assert re.fullmatch('[0-9a-f]{64}',h) and name not in expected
        expected[name] = h
    assert set(expected)==({n+'.tex' for n in pages}|{n+ext for n in tests for ext in ('.py','.txt')})
    with TemporaryDirectory() as folder:
        for name in pages:
            check_source(name,expected,build,Path(folder))
    for name in tests:
        check_run(name,expected)
    print('Verified',len(pages),'sources and',len(tests),'finite tests.')
    if build:
        print(sum(pages.values()),'pages in seven local builds.')
    print('Ordinary rank parity remains a hypothesis.')

if __name__=='__main__':
    main()
