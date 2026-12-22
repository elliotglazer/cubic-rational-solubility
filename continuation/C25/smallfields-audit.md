# C25. Three smaller fields

I checked [C17/smallfields.tex](../C17/smallfields.tex) and reran the integer [character calculation](../C17/weyl_parity.py). The parity and both size bounds follow with the hypotheses in the note. In particular:

* [Mazur–Rubin, Proposition 5.2 and Theorem 6.4](https://arxiv.org/pdf/math/0512085#page=13) apply to $L/L^{\langle r\rangle}$ over $L^{H_r}$, with their intermediate $M=K$ in Proposition 5.2. The corank over the norm-kernel coefficient ring is $(s(L)-s(K))/2$. Their torsion corrections cancel. Fixed nonsplit places are totally ramified by Lemma 6.5, with the good reduction cases covered by Theorem 5.6 and Lemma 6.6 away from three and Theorem 6.7 at three.
* The multiplicity of a fixed $D$-conjugacy class of embeddings of $H$ in $D$ is $|N_G(H)|/|N_D(H')|$, counting conjugate subgroups. Each place counted has the same norm term since $E$ descends. The two local field tests in the note follow. The odd extension and self-duality steps for characters, including the split-class inverse check, give the stated row-by-row bounds. Finiteness over the three smaller fields suffices by rational restriction and corestriction. The geometric map on the root lattice is nonzero modulo torsion by the $W^+$ argument on $E(L)_{\rm tors}$.

One can also count all nonsplit places by $J=\langle r\rangle$, without first pairing by the involution. They are precisely the $J$-fixed elements of $G/D$, and the same count gives $|N_G(J)|/|N_D(J')|$. The two normalizer orders for $x,y$ respectively are $432,216$ for $W$ and $216,108$ for $W^+$. Thus for $x$ the local degree must be a multiple of 48 or 24 respectively to have any odd multiplicity. For $W^+$ its possible contribution is confined to places over two or three. Indeed a Sylow two-subgroup $P$ of $N_{W^+}(J_x)$ is dihedral of order eight, and its centralizer of $J_x$ is Klein four. At an odd place away from three the tame inertia in $P J_x$ is cyclic. It contains $J_x$ since $P$ acts by inversion, and intersects $P$ in a subgroup of order at least four since $P$ has no cyclic quotient larger than two. This subgroup centralizes $J_x$, impossible. Here the wild inertia intersects $P J_x$ trivially.

For reproducibility these checks can be appended to the character calculation.

~~~python
for group, orders in [(W,[432,216]),(G,[216,108])]:
    assert [sum(conj(a,x) in (x,inv(x)) for a in group)
            for x in (single,double)] == orders
N = {a for a in G if conj(a,single) in (single,inv(single))}
b = word('14')
assert any(ordg(a)==2 and ordg(comp(a,b))==4 and
           len(generate([a,b]))==8 for a in N)
C = centralizer(G,single)
assert len(C)==108 and all(ordg(a)!=4 for a in C)
~~~
