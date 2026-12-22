"""All ordinary cyclic dihedral parity rows inside W(E6), using C17's table."""
from pathlib import Path
import sys
import io
import contextlib

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "C17"))
with contextlib.redirect_stdout(io.StringIO()):
    from weyl_parity import (I, W, G, V, chars, cid, word, generate,
        classes, reps, power, ordg, conj, inv, comp, centralizer,
        sgn, mult, invdim, H27, single, double, triple, S)

def bitrow(f):
    return sum((f(A) % 2) << i for i, A in enumerate(chars))

def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length() - 1
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)

def subgroups(P):
    allsub = [frozenset([I])]
    for H in allsub:
        for x in P - H:
            J = frozenset(generate([x,*H]))
            if J not in allsub:
                allsub.append(J)
    return allsub

def row(g, H):
    def fixed(A):
        value = sum(A[cid[comp(g,x)]] for x in H)
        assert value % len(H) == 0
        return value // len(H)
    return bitrow(fixed)

def part2(n):
    return n & -n

def orderlist():
    return sorted((ordg(g),V[cid[g]],len(centralizer(W,g)))
                  for g in reps if ordg(g)%2 == 1)

assert orderlist() == [(1,6,51840), (3,-3,648), (3,0,108),
                       (3,3,216), (5,1,10), (9,0,9)]
p,q,r = S[4], S[6], word("121321432632143263")
tau,c = word("345234123"), word("676")
t,b = word("436234312"),word("146")
configs = [
    (single, S[1], [[],[p],[r],[p,q],[comp(p,q),r],[comp(p,r)],[p,r]]),
    (double,word("14"),[[],[tau],[c],[comp(tau,c)],[tau,c]]),
    (triple,b,[[],[power(t,2),comp(t,b)]])]
ordinary = []
allrows = []
for x,reflection,lists in configs:
    C = centralizer(W,x)
    sylow = generate(lists[-1])
    assert sylow <= C and len(sylow) == part2(len(C))
    assert ordg(reflection) == 2 and conj(reflection,x) == inv(x)
    for generators in lists:
        H = generate(generators)
        assert H <= C and all(conj(reflection,h) in H for h in H)
        assert len(generate([reflection,x,*generators])) == 6 * len(H)
        ordinary.append(row(x,H))
    sub = subgroups(sylow)
    allrows.extend(row(x,H) for H in sub)
    print("order 3: trace, centralizer size, Sylow size, #subgroups",
          V[cid[x]],len(C),len(sylow),len(sub))

g = word("21436321435463")
s = word("2324632")
assert ordg(g) == 9 and ordg(s) == 2 and conj(s,g) == inv(g)
assert len(generate([s,g])) == 18
J9,J3 = generate([g]),generate([power(g,3)])
qrow = row(g,J3)
assert qrow == bitrow(lambda A:A[cid[g]])
def primitive9(A):
    n = A[0]-invdim(A,J3)
    assert n % 6 == 0
    return invdim(A,J9)-n//6
nine = bitrow(primitive9)
assert nine == row(triple,{I})
print("ranks: ordinary14, all Sylow subgroups, +quotient, +all",
      rank(ordinary),rank(ordinary+allrows),rank(ordinary+[qrow]),
      rank(ordinary+[qrow,nine]+allrows))
assert rank(ordinary) == rank(ordinary+allrows)
assert rank(ordinary+[qrow]) == rank(ordinary+[qrow,nine]+allrows)
a = power(t,4)
def semi(A):
    n = A[0]-A[cid[a]]-A[cid[triple]]+A[cid[comp(a,triple)]]
    assert n % 12 == 0
    return n//12
projected = ordinary+[bitrow(semi)]
assert rank(projected) == 12 and rank(projected+[qrow]) == 13
print("ranks with semidihedral before and after the new quotient:",12,13)

# Independent optimization by parity-column dynamic programming.
columns = [sum(((x>>i)&1)<<j for j,x in enumerate(projected+[qrow]))
           for i in range(len(chars))]
B27 = {x for x in W if x[0]==0}
def minimum(field=None,base=None,sign=False):
    # State = parity residual and base multiplicities mod two.
    table={(0,0,0):0}
    for A,col in zip(chars,columns):
        flags = {0,1}
        if A==V or (sign and A==mult(V,sgn)):
            flags={1}
        elif field is not None:
            H,group=(B27,W) if field==27 else (H27,G)
            if invdim(A,H)>invdim(A,group):
                flags={0}
        weight=A[0]-invdim(A,G)
        current={}
        for (syn,j,k),cost in table.items():
            for f in flags:
                key=(syn^(col*f), j^int(bool(f) and A==tuple([1]*25)),
                     k^int(bool(f) and A==sgn))
                current[key]=min(current.get(key,100000),cost+f*weight)
        table=current
    return min(cost for (syn,j,k),cost in table.items()
               if syn==0 and (base is None or (base==1 and j==k)
                              or (base==2 and j==k==0)))
out=[minimum(),minimum(sign=True),minimum(base=1),
     minimum(27),minimum(27,sign=True),minimum(27,base=1),
     minimum(54),minimum(54,base=1),minimum(54,base=2)]
print("dynamic-program minima",out)
assert out==[94,100,100,94,102,102,94,141,171]
for x,order in zip([single,double,triple],[16,8,16]):
    normalizer={h for h in W if conj(h,x) in (x,inv(x))}
    assert part2(len(normalizer))==order
    if x==single:
        assert not any(ordg(h)==8 for h in normalizer)
P=generate([t,b])
assert len(P)==16 and ordg(t)==8 and ordg(b)==2 and conj(b,t)==power(t,3)
assert conj(t,triple)==conj(b,triple)==inv(triple)
assert all(a in H or len(H)<=2 for H in subgroups(P))
assert all(power(t,2) in H for H in subgroups(P) if len(H)==8)
print("all semidihedral normalizer checks passed")
