"""A six-basis certificate for twenty auxiliary primes.

Check simultaneous diagonal elimination and detection of line residues,
uniformly over all coefficient rings Z/m. See twenty.md.
"""
from itertools import combinations
from eckardt_sets import triples
from strict_check import I, all_subgroups, compose, inter
from collections import Counter
from itertools import product,permutations
def stabs():
    pairs=[tuple(x for x in triples[t] if x) for t in range(5)]
    others=[x for x in I if not inter[0][x]]
    index={tuple(sorted(j for p in pairs for j in p if inter[i][j])):i for i in others}
    assert len(index)==16
    for p in permutations(range(5)):
        for flip in product([0,1],repeat=5):
            h={0:0}
            for j,(a,b) in enumerate(pairs):
                h[a]=pairs[p[j]][flip[j]];h[b]=pairs[p[j]][1-flip[j]]
            for vec,i in index.items():
                k=tuple(sorted(h[j] for j in vec))
                if k not in index:break
                h[i]=index[k]
            else:
                assert all(inter[i][j]==inter[h[i]][h[j]] for i in I for j in I)
                yield tuple(h[i] for i in I)
def plane_action(g):
    return tuple(triples.index(tuple(sorted(g[i] for i in t))) for t in triples)

def sylow2():
    J=frozenset((frozenset((0,1)),frozenset((2,3))))
    H=[]
    for h in stabs():
        p=plane_action(h)
        if {frozenset(p[i] for i in s) for s in J}==J:H.append(h)
    assert len(H)==128
    return H

def bases():
    for s in combinations(I,6):
        if any(inter[i][j] for i,j in combinations(s,2)):continue
        for L in I:
            if sum(inter[i][L] for i in s)!=2:continue
            B=s+(L,)
            A=tuple(x for x in I if x not in B)
            rows={}
            for x in A:
                d=sum(inter[i][x] for i in s)//3+1
                assert (sum(inter[i][x] for i in s),d) in [(2,1),(5,2)]
                rows[x]={i:inter[i][x]-d*inter[i][L] for i in s}
                rows[x][L]=-d
                rows[x][x]=1
            yield B,A,rows

def forces_zero(g,base):
    # The action matrix A has entries A_ij = rows[i][g[j]].
    # If A^t D is alternating for diagonal D, every unit entry A_ij
    # with A_ji=0 kills d_i. If both are nonzero propagate along links.
    B,J,rows=base
    D=set(J)
    pairs=[]
    for i in J:
        R=rows[i]
        for j in J:
            a=R.get(g[j],0)
            if abs(a)!=1:continue
            if i==j or not rows[j].get(g[i],0):D.discard(i)
            else:pairs.append((i,j))
    while D:
        n=len(D)
        for i,j in pairs:
            if j not in D:D.discard(i)
        if len(D)==n:break
    return not D

def skew(H,base):
    B=base[0]
    S=[i for i in B if all(g[i] in B for g in H)]
    return all(not inter[i][j] for i,j in combinations(S,2))

def subgroup_bits(mult):
    # BFS with left cosets and integer masks.
    order=len(mult)
    one=1
    seen={one}
    queue=[(one,())]
    while queue:
        H,gens=queue.pop()
        yield H
        todo=((1<<order)-1)^H
        while todo:
            elt=(todo&-todo).bit_length()-1
            neighbours=mult[elt]
            for h in bits(H):todo&=~(1<<neighbours[h])
            gs=gens+(elt,)
            new=H
            stack=[h for h in bits(H)]
            while stack:
                i=stack.pop()
                for g in gs:
                    j=mult[g][i]
                    mask=1<<j
                    if not (new&mask):
                        new|=mask
                        stack.append(j)
            if new not in seen:
                seen.add(new)
                queue.append((new,gs))

def bits(b):
    while b:
        a=b&-b
        yield a.bit_length()-1
        b^=a


certificates = [
    (0, 4, 8, 10, 14, 15, 20),
    (0, 8, 14, 16, 19, 24, 15),
    (5, 7, 9, 13, 19, 21, 15),
    (3, 7, 13, 15, 19, 23, 8),
    (2, 3, 10, 17, 18, 22, 6),
    (0, 4, 11, 15, 21, 25, 8),
]


def verify(second_enumeration=True):
    H = sylow2()
    assert H[0] == I and len(set(H)) == 128
    index = {g:i for i,g in enumerate(H)}
    mult = [[index[compose(g,h)] for h in H] for g in H]
    table = {b[0]:b for b in bases()}
    assert len(table) == 1080
    assert all(any(B[-1] == i and j not in B for B in table)
               for i in I for j in I if i != j)
    subgroups = set(subgroup_bits(mult))
    if second_enumeration:
        second = {sum(1 << index[g] for g in K)
                  for K in all_subgroups(frozenset(H))}
        assert second == subgroups
    print('subgroups by order',Counter(bin(s).count('1') for s in subgroups))
    pending = subgroups - {1}
    for key in certificates:
        b = table[key]
        # As an independent check of the quotient coordinates, verify that
        # every column relation has trivial intersection with all 27 lines.
        for i in b[1]:
            rel = b[2][i]
            assert all(sum(a*inter[j][k] for j,a in rel.items()) == 0
                       for k in I)
        good = sum(1 << j for j,g in enumerate(H) if forces_zero(g,b))
        pending = {K for K in pending
                   if 2*bin(K & good).count('1') <= bin(K).count('1')
                   or not skew([H[i] for i in bits(K)],b)}
        print(key, 'good elements', bin(good).count('1'),
              'remaining groups', len(pending))
    assert not pending


if __name__ == '__main__':
    verify()
