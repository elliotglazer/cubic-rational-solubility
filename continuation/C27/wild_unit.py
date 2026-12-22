"""Check the two small H windows of C07/wild3.py and their slope valuations."""
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,'../C07')
from wild3 import Ext
from itertools import product

for b in (-1,1):
    E=Ext(b)
    mu=E.f0([1,0,0,0,0 if b<0 else -1])
    h=E.mul(E.base,mu)
    data=E.h_opts(h)
    assert E.xt(E.one)==E.xt(mu)==3
    for g in (E.one,mu):
        assert len(E.x[0,E.cl(g)])==3
    for w in product([1,2],range(3)):
        opts=data[w]
        assert len(opts)==2 and all(not any(a[:3]) for a in opts)
        assert opts[0][3]!=opts[1][3]
        r,s=map(E.f0,opts)
        diff=E.add(r,E.scale(s,-1))
        v=lambda v:next(i for i,t in enumerate(v) if t)
        assert v(diff)==6
        assert v(E.add(r,E.mul(h,E.j)))==3
        print(b,w,'digits',opts[0][3],opts[1][3],'q^3-1 depth',6-3)
