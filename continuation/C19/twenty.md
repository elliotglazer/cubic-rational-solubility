# Sharp twenty-prime theorem for the full unit torus

This sharpens [odd.md](odd.md) and [all-moduli.md](all-moduli.md). Their elementary valuation normalization, local realization, Poitou–Tate, reference swap, and quadratic operations are used below. No finiteness conjecture on abelian varieties occurs.

**Theorem.** Let $X/k$ be a smooth cubic surface over a number field with points everywhere locally. Let $U$ be the complement of the lines and $z:U\to T$ the normalized rank-twenty unit map of [absolute.md](absolute.md). There is a fixed $S_0=S_0(X,z)$ such that for every finite $S\supset S_0$, prescribed $P_v\in U(k_v)$ at $v\in S$, and integer $m>1$, the following are equivalent.

1. The prescribed points, completed arbitrarily elsewhere, satisfy the Brauer sums on $X$ for the two-primary part if $2\mid m$ and the three-primary part if $3\mid m$.
2. There is one $t\in T(k)$ and actual $P_v\in U(k_v)$ elsewhere with $t/z(P_v)\in T(k_v)^m$ for **every** place. The valuations of $t$ outside $S$ vanish except at twenty distinct good primes. At each of these they equal the column $r_L$ of one Frobenius-fixed geometric line, and the twenty columns form an integral basis of $\Lambda=X_*(T)$ in the chosen labellings. The local points are transverse of valuation one there and integral on $U$ at all other places off $S$.

The primes can avoid any further finite set and split in any prescribed Galois extension of degree coprime to $m$. The count twenty is sharp for prescribed local data under the stated one-line support restriction. The rational torus point and the primes may vary with $m$. The additional equations for $t\in z(U(k))$ are given in [unit-equations.md](unit-equations.md).

There is a further exact-valuation variant in §6 with full Brauer conditions. Even the valuations at the prescribed finite places can then be required to equal those of the given surface points.

## 1. The omitted basis and the geometric rows

Use $P=\mathbb Z^{\mathcal L}$, $A=\operatorname{Pic}\bar X$, $N=\ker(P\to A)$, $\Lambda=N^\vee$, with $r_L$ the image of the $L$-coordinate in $\Lambda$. Choose six mutually skew lines $E_1,\ldots,E_6$ and omit them and a seventh line $L_{12}$ meeting just $E_1,E_2$ among them. In the blowdown coordinates $L_{12}=h-E_1-E_2$, so these seven omitted lines $B$ are a basis of $A$. Hence the twenty retained columns indexed by $J=\mathcal L\setminus B$ form a basis of $\Lambda$. The precise choice of $B$ according to the Galois action is in §4.

For any alternating form $\Omega$ on $\Lambda/m$, the conditions $\Omega(r_L,-)\in B_L$ of [odd.md](odd.md), §3, on the retained lines imply them on all lines. Indeed on the bipartite incidence graph of lines and geometric crossing points set
$$
                f_{L,x}=\Omega\left(r_L,\sum_{M\ni x}r_M\right).
$$
The sum at each crossing point is zero by alternation. At each line the sum is zero because $\sum_{M\ne L,\ M\cap L\ne\varnothing}r_M=r_L$, the relation from intersection with $L$. The asserted row conditions exactly say the edge values at that line vanish. The remaining incidence graph on the seven omitted lines and their crossing points is a forest, since its only intersections among the omitted lines are $L_{12}$ with $E_1,E_2$. Repeated deletion of leaves proves all remaining values vanish, over any coefficient ring. This works in every Eckardt configuration.

## 2. Why twenty lines suffice for the reference tests

For the choice of §4 the omitted lines whose **entire** Galois orbit is omitted are pairwise skew. Write $D\subset B$ for their union. In the trivial line action we instead use $D=B$. In either case the map $\mathbb Z^D\to A$ on line classes is equivariantly split injective. For skew lines the retraction has coordinates given by negative intersection with each line. In the trivial action case use the inverse of the basis map.

Consider any combination $\alpha$ of the linear and quadratic tests in [all-moduli.md](all-moduli.md), §4, or the odd version. Each line residue is an ordinary character of its field of definition, constant along that line. On $\bar U$ these residues vanish geometrically, so $\bar\alpha$ extends over $\bar X$, where its Brauer class vanishes by rationality. Therefore the residue vector in
$$
                  H^2(k,P)=
              \bigoplus_{L\bmod G_k} H^1(k(L),\mathbb Q/\mathbb Z)
$$
belongs to the kernel of $H^2(k,P)\to H^2(k,A)$.

For precision, the exactness needed here follows from $\operatorname{Pic}\bar U=0$, as the lines generate the Picard lattice. By Hochschild–Serre, $\alpha$ is represented by a two-cocycle of $\bar k[U]^\times$, whose divisor two-cocycle thus lies in $N$. The valuation map at $L$ on this cocycle computes the corresponding residue under $H^2(k(L),\mathbb Z)=H^1(k(L),\mathbb Q/\mathbb Z)$, by the usual unramified splitting-field formula. Indeed over the henselization at the line, the finite constant-field extension splitting the cocycle is unramified. Applying the valuation to its multiplicative two-cocycle and the connecting isomorphism for $\mathbb Z\subset\mathbb Q$ gives the residue, as is seen also on a uniformizer cup a character. This proves the kernel assertion. The common residue sign has no effect here.

If the character evaluations vanish on the stabilizers of all retained labels, their remaining support lies in $D$ by conjugacy. Split injectivity shows that the entire vector vanishes. Therefore the negative old functional used in the reference construction already lies in the span of evaluations on retained labels. As before combine all evaluations for each label by a product in its stabilizer. Use one position for each of the twenty lines, even for zero readings. This proves that the reference and swap steps can be run with just these positions.

## 3. Restoring the diagonal invariance equations

The defect annihilator in [odd.md](odd.md), §7, gives rows $z_i$ at the retained labels. The identity group element on the off-diagonal edges, together with $z_i(r_i)=0$, gives an alternating form $\Omega$ in the basis of §1. Its row conditions propagate by §1. For any element of the auxiliary Galois group let $C$ be its **untwisted** action matrix on $\Lambda$ in this basis, and write $\chi$ for its cyclotomic character modulo $m$. The off-diagonal equations say that
$$
              D_C=\Omega C-\chi^{-1} C^{-t}\Omega
                     \quad\text{is diagonal}.
$$
Here forms are matrices over $\mathbb Z/m$. Since
$$
                   C^tD_C=C^t\Omega C-\chi^{-1}\Omega
$$
is alternating, $D_CC=-C^tD_C$, and $D_CC$ is alternating too. We show $D_C=0$ on generators.

If $C$ has odd order $n$, let $h=C^{(n+1)/2}$. Then $D_CC=\pm h^tD_Ch$ by repeated use of the preceding identity. Thus $D_C$ is itself alternating and diagonal, so zero, even in characteristic two. This also proves the claim on the full kernel of the map to the line action.

For a chosen basis and element call the element good if the following integral elimination forces a diagonal $D$ with $C^tD$ alternating to vanish. If $C_{ii}=\pm1$, set $d_i=0$. Also set $d_i=0$ whenever $C_{ij}=\pm1$ and either $C_{ji}=0$ or $d_j=0$ is already established. Iterate until stable. These implications use only $d_iC_{ij}+d_jC_{ji}=0$ and zero diagonal of the alternating matrix. The test works simultaneously over every modulus.

For a nontrivial Sylow two-subgroup of the line image we choose $B$ so that more than half of its elements are good. Thus the good elements generate this Sylow. The odd-order elements together with a Sylow two-subgroup generate the full group, since the quotient by the normal subgroup generated by odd-order elements is a two-group. The argument for odd-order matrices, and the elimination for good ones, work on **all** their lifts to the auxiliary Galois group. Hence $\Omega$ satisfies the full arithmetic equivariance. Together with §1 this recovers exactly the test annihilator required by [all-moduli.md](all-moduli.md).


## 4. A finite certificate for the basis choice

[twenty.py](twenty.py) uses the abstract Fermat graph labelling of [strict_check.py](strict_check.py). It constructs a Sylow two-subgroup of the full graph group as follows. Fix line 0. Its ten neighbours form five tritangent pairs. The other 16 lines are distinguished by which member of each pair they meet. Enumerate permutations of the pairs preserving the partition $\{\{0,1\},\{2,3\}\}$ and fixing pair 4, with all choices of flips, retaining those which permute the 16 patterns. There are 128 different graph automorphisms. Closure and each intersection are checked. This is Sylow, since the action of the whole graph group on ordered sixers is free and the total number of ordered sixers is $72\cdot6!=51840$ with two-part 128. Hence we may relabel to put any Sylow two-subgroup of the line image inside this fixed group.

All its subgroups are enumerated twice, once as integer masks by adjoining elements and closing under the enlarged generating set, and independently with the tuple-permutation implementation of [strict_check.py](strict_check.py). The resulting lists coincide. Counts for orders $1,2,4,8,16,32,64,128$ are respectively $1,43,167,215,111,31,7,1$. For each nontrivial subgroup $H$, check the following six choices of $B$ in order. The last index in each row is the additional line meeting two of the six skew lines.
$$
\begin{array}{c|r|r}
 B & \#\text{ good in the 128} & \#\text{ groups left}\\ \hline
 (0,4,8,10,14,15,20)&117&32\\
 (0,8,14,16,19,24,15)&114&9\\
 (5,7,9,13,19,21,15)&113&7\\
 (3,7,13,15,19,23,8)&117&3\\
 (2,3,10,17,18,22,6)&108&1\\
 (0,4,11,15,21,25,8)&114&0
\end{array}
$$
A row covers $H$ when more than half of $H$ is good, and the lines in $B$ whose $H$-orbit stays in $B$ are pairwise skew. The latter implies the same for the full line image.

For clarity about the integral matrix check, the script uses the coordinates of each column $r_b$ for $b\in B$ in the retained basis. For a retained line $M$, let $d=h\cdot M$, equal to one or two as it meets two or five of the sixer. Its row value on $L_{12}$ is $-d$, and on $E_i$ is $E_i\cdot M-d(E_i\cdot L_{12})$. These are exactly the coefficients to add to $M$ to get a relation in $N$. The script checks each resulting relation by intersection with all lines. The matrix entry $C_{ij}$ is that row for retained $i$ evaluated on the transported line $g j$.

If the line image has odd order and is nontrivial, no elimination is needed. Pick a moved line $L$ and $g L\ne L$. One can choose $B$ having $L$ as its seventh member and excluding $g L$. The script checks this for all ordered distinct pairs from the 1,080 possible bases. Then $D$ of §2 lies in the six skew lines. In the trivial action use any of these bases and the inverse map of §2.

## 5. Finish and sharpness

Replace 27 by twenty in the proof of [odd.md](odd.md), §§4–7, with the modifications in [all-moduli.md](all-moduli.md) for even moduli. Section 2 supplies the smaller reference list. Sections 1 and 3 supply all the annihilator forms, with the same quadratic tests. The finite pool argument works with twenty positions. All other steps, including the passage from a higher finite class to one rational torus point and the exact valuation adjustment, are unchanged. Conversely apply [line-brauer.md](line-brauer.md), §2, and reciprocity at each prime dividing $\gcd(m,6)$.

For sharpness take a split cubic surface over a field containing $\mu_p$ for any $p\mid m$, and choose twenty large old places $v_i$. Choose twenty scalar characters unramified there with Frobenius readings $\delta_{ij}$, by weak approximation and Kummer theory. Include all their ramification in $S$. At $v_i$ put the surface point near the corresponding basis line with transverse valuation in $\{1,\ldots,p\}$. On the space of tests given by these scalar characters tensored with all twenty covectors modulo $p$, the old pairing matrix varies by an arbitrary diagonal, with all other old choices fixed. Some choice is invertible, since its determinant is multi-affine with nonzero top coefficient. The Brauer quotient is trivial on the split surface. Every further prime with one line residue contributes rank at most one to this matrix, and the remaining places contribute zero. Reciprocity forces at least twenty new primes for these data. This is sharpness for prescribed old data with one-line support, without a claim on prime counts for unconstrained rational points.

## 6. Exact valuations at the old finite places too

Assume full Brauer orthogonality. Let $B_0/k$ be a fixed finite Galois splitting field of $T$, and $h=[B_0:k]h(B_0)$ with $h(B_0)$ the ideal class number. Then $h$ kills the cokernel of
$$
      T(k)\longrightarrow \bigoplus_{v\text{ finite}}\operatorname{ord}_v T(k_v).
$$
At arbitrary places record valuations at a chosen prime upstairs in $B_0$, using the normalized upstairs valuation, so the displayed target means the actual images of the local torus points. Indeed transport a tuple of local valuations to all primes of $B_0$, giving a Galois-invariant divisor with coefficients in $\Lambda$. Multiplication by the class number makes it the divisor of a point of the split torus over $B_0$. Its norm gives $h$ times the original tuple at every finite place.

Apply the theorem first at modulus $hm$. At all finite places the valuation discrepancies from $z(P_v)$, divided by $hm$, belong to the local valuation images. Thus their discrepancies divided by $m$ are globally attainable. Divide the rational torus point by the corresponding global $m$-th power. This gives the same local exponent-$m$ congruences and exact valuations of $z(P_v)$ at **all** finite places, including the prescribed ones. The optional splitting extension here should have degree coprime to $hm$. The points and primes may still vary with the modulus.

This last variant can also avoid enlarging $S_0$ for the original valuation-surjectivity argument. It is enough to solve first at high modulus without any global valuation adjustment, and then make this one adjustment over all places.
