# The exchanged pair via induction, two obstructions and a restricted construction

The symbols used here come from the Hesse frame in cyclicbridge.tex and the marking in cyclicinit.tex. The constructions produce marked sections and necessary tests. They do not by themselves prove rational solubility.

## 1. Frame, characters and a central cup product

Suppose $k$ has characteristic zero, $K=k(\zeta)$ is quadratic, and the axis permutation interchanges 1 and 2 exactly at the negative cyclotomic sign $\chi$. Write $X_i^3=A_i x_i^3$, where $A_0=u\in k^*$, $A_2=\bar A_1$, $x_2=\bar x_1$ and $v=A_1A_2$. Put $U=uv$, $d=\delta\sqrt[3]U$, $D=1-\delta^3$. Thus $d\in k$ and $d^3-U\ne0$. The norm-one class $A_2/A_1$ defines up to sign a character $w\in H^1(k,\mathbf F_3)$. We assume it is nonzero and denote its cyclic cubic field by $L$.

In terms of the positive rotations $(d_0,d_1,d_2)$, the character on the three flexes with $X_0=0$ is $d_2-d_1$ up to sign. Their differences generate a constant group $H=\langle Q\rangle$. The plane cubic $\Gamma$ is a translation twist by $wQ$ of its Jacobian $J$. To see this, take one of these flexes as geometric origin. Equivalently start with
\[
 J:\quad U x_0^3+x_1^3+x_2^3-3d x_0x_1x_2=0,\qquad O=(0:1:-1).
\]
Here and in comparing the two models the pair of coordinates 1,2 has the indicated semilinear transposition. To give a rational origin in that form take the anti-diagonal point as a projective point. The other two flexes are individually fixed too. Match the products of the three axis scalings. The discrepancy between the two triples of scalings has product one and is, projectively, a power of the fixed-point-free translation $\operatorname{diag}(1,\zeta,\zeta^2)$.

Take $\phi:J\to J'=J/H$, $\nu:J'\to J$ with $\nu\phi=[3]$. The kernel of $\nu$ identifies with $\mu_3$ via the Weil pairing with $Q$. The class $h=\partial_\nu Q$ is
\[
                          h=\pm[d^3-U]\quad \text{in } k^*/k^{*3}.
\]
Indeed it suffices to calculate over $K$. Take $m_j=x_1+\zeta^j x_2+d\zeta^{2j}x_0$ and take $Q$ represented by the flex at $m_1$. Then $f=m_1/m_0$ has divisor $3(Q)-3(O)$, and $m_0m_1m_2=(d^3-U)x_0^3$ on $J$. In the chart $x_1=1$, with local parameter $x_0$ at these two flexes, the ratio of the leading coefficients of $f$ at $Q$ and $O$ is
\[
            \frac{(d^3-U)^2}{(1-\zeta)^3(1-\zeta^2)^3}
            =\frac{(d^3-U)^2}{27}.
\]
This is the stated Kummer computation. For example evaluate the function on $(Q+R)-(R)$ over the Laurent series field with $R$ a formal point at the origin. Changing local parameter by the derivative of translation only contributes a cube. The character evaluated by $f$ on $J[3]$ is nonzero, with kernel $H$, by the divisor argument in cyclicinit.tex. This also explains why calculating only over the field with $\sqrt[3]U$ would lose a possible factor of $U$.

For a section let $c$ be the cubic class with coefficient $\epsilon$, the sign of its three points. Let $\gamma$ be the coordinate of $\beta$ on the factor indexed by the **omitted** axis 0. It has coefficient $\epsilon\chi$. Then, with the choice of signs understood,
\[
                        c\cup\gamma=\pm w\cup h .                 \tag{1}
\]
Here is a direct verification. First work above the signs $\epsilon,\chi$ and use additive notation. Under the geometric trivialization with $G$-action translated by $wQ$, write $P_i$ for the ordered section points, with sum zero. Lift to $Y_i\in J'$ with $\nu Y_i=P_i$, $\sum Y_i=0$. Write $\widetilde Q\in J'[3]$ for a lift of $Q$ and $R$ for a generator of $\ker\nu$. Thus, on the untwisted groups,
\[
  g\widetilde Q=\widetilde Q+h_gR,\qquad
  gY_i=Y_{i+c_g}-w_g\widetilde Q+(A_g+i B_g)R .
\]
The last three coefficients sum to zero, hence are affine linear in $i$. Composition gives
\[
          B_{gs}=B_g+B_s,\qquad
          A_{gs}=A_g+A_s+B_g c_s-h_gw_s .
\]
Consequently $c\cup B=w\cup h$. The character $B$ descends with coefficient $\epsilon\chi$. More intrinsically its torsor records the unordered lifts of the triple modulo diagonal translation by $\ker\nu$, with the twisted descent by $w\widetilde Q$. Its ambiguity is the sum-zero plane on the three entries in $\ker\nu$ modulo the diagonal, with the asserted sign.

For comparison with $\gamma$, first use the generic line. Over the joint splitting field of its three points and the frame, $B$ measures $\nu$-division of $P_2-P_1$. By the tangent determinant ratio in cyclicinit.tex, pairing the three-division of this difference with the difference of the two flexes on $X_0=0$ gives the character $\gamma$ up to sign. All three coordinates of $\beta$ agree over that field. There is no inflation ambiguity. The joint group is the direct product of the binary $S_3$ and the frame group. On the frame subgroup the binary sign kills a possible restriction. On the binary subgroup the independent cyclotomic sign does the same. This proves $B=\pm\gamma$ on the generic line and hence on the open of definition of these finite étale torsors. Indeed a generic isomorphism of finite étale covers over a normal base extends over it.

Restriction to the sign splitting field was injective by corestriction, so (1) follows. A further consequence, for number fields, is
\[
                             \gamma=0\quad\Longrightarrow\quad c\cup w=0 .
                                                               \tag{2}
\]
In fact over the two sign splitting field the paired factors have marked classes $c,-c$ up to common sign. At parameter 1 both are globally Kummer. Pair these locally with the Kummer classes of the fixed $\lambda$-torsion on each corresponding elliptic curve. The alignment of the two copies of the initial CM curve identifies their kernels and pairings. The torsion characters differ by a nonzero multiple of $w$, by the first-order action $\rho^{-m_i}$ on the second kernel and $m_1-m_2=\pm w$ in omitted-axis indexing. Thus both cups vanish locally and their difference gives (2) by the Brauer invariant theorem.

## 2. A local limitation on induced modes

Suppose one seeks to realize both $c,\gamma$ over a field $k'$ of degree prime to 3 in modes induced from $k'L$, with each class in the image of corestriction from there. The projection formula forces both cups against $w$ to vanish. At every finite place away from 3 where $w\cup h$ was nonzero, this is impossible. Indeed choose a place of local degree prime to 3 over it and adjoin the two signs locally. The invariant remains nonzero. The local $H^1$ with coefficients $\mathbf F_3$ is a two-dimensional symplectic space by Kummer theory and local duality. Both classes are orthogonal to the same nonzero vector $w$ and hence to each other, contrary to (1). This applies, for example, to both classes having trace zero in a quartic extension with $A_4$ closure containing $L$. The augmentation representation is induced from a nontrivial sign of the normal Klein subgroup, so its cohomology projects into the stated corestriction image at a vertex. Directly, after extending to the quartic the other three vertices are an orbit over $L$, and the vanishing trace expresses the distinguished value as minus their trace.

This limitation does not exclude adding torsion classes, or using integral lattices which are not induced even when the characteristic-zero representation is.

## 3. Obtaining a trace-zero $c$ and vanishing $\gamma$ when $w\cup h=0$

We record an algebraic marking result. This does not assert the local solubility of a chosen companion, nor does it supply the subsequent Selmer argument.

Let $L'/k$ have group $A_4$ with cyclic quotient $L/k$. Such an extension can be made using a quadratic character over $L$ with conjugates spanning the augmentation plane of the cyclic permutation representation. For instance choose an element of $L$ of valuation one at one place of a split triple and zero at the other two, take its ratio with a cyclic translate, and adjoin the three conjugate square roots. The product of the ratios is one, so the normal subgroup is the Klein group, with transitive cyclic action on its three nonzero elements.

Allow an extension $k_1/k$ of degree prime to three disjoint from any previously fixed finite extension, including $L'$ and the frame field. Put $k'=k_1(L')^{C_3}$ for the quartic fixed by a vertex stabilizer. If $w\cup h=0$, one can arrange a graph line over $k'$ with $\gamma=0$, with sign $\epsilon$ descending to $k_1$, and
\[
                      \operatorname{cor}_{k'/k_1}c=0 .
\]
The conjugate cubic characters have the full sum-zero plane of dimension three over the joint constant and sign field, and the binary sign can be independent of the fixed data.

### The single-section surface

Let $V$ be the surface of ordered triples $Y_i$ as above, modulo the diagonal $\ker\nu$. Use the translation action by $w\widetilde Q$ for descent. It is well-defined modulo this diagonal. This surface maps to ordered triples on $\Gamma$ and is a torsor under an abelian surface. The three-cycle $\tau$ rotates entries. Over the simple line locus a point of $V/S_3$ is exactly a section with $\gamma=0$ together with a choice of its lift. This follows from the description of $B$ above.

The open of $V/S_3$ obtained by deleting the coordinate hyperplanes in the following model is rational if $w\cup h=0$. Before twisting, use the complete linear system $|3(0_{J'})|$ divided by diagonal translation by $\ker\nu$. This group acts diagonally on projective coordinates $z_i$ with the three distinct weights. Indeed the bundle is $\nu^*\mathcal O_J(0)$ with its natural linearization, and the three eigensummands downstairs are degree-one line bundles, each with a one-dimensional space of sections. On the open the quotient coordinates are $r_i=z_i^3/\prod z_j$ with product one. These determine the orbit by taking cube roots with fixed product. Translation by $\widetilde Q$ cycles the eigenspaces with scalar multipliers $a_i$. This follows from its nontrivial Weil commutator with $\ker\nu$, or from the fact that each eigensection vanishes on a fibre of $\nu$ and these fibres are moved. The induced multipliers $b_i=a_i^3/\prod a_j$ are in $k$ with product one. Their ratio $b_1/b_0$ has class $\pm h$, since variation of $\widetilde Q$ by $h_gR$ multiplies the $a_i$ up to common factor by the corresponding three weights. Thus the twist reads $r_i=b_i s(r_{i+1})$ for a generator $s$ of $L/k$, after a possible reversal. This identifies the open with $N_{L/k}r_0=b_0^2b_1$. The norm equation has a point by the cyclic-algebra criterion, and rational parametrization by cyclic Hilbert 90. Take a point of this open in the generic section locus.

### Four sections

Form the product of four copies of $V$, indexed by the vertices of the $A_4$ set with that permutation descent. Divide by the rotations
\[
 H_0=\{(\tau^{b_i})_i:\ \sum b_i=0\}
\]
and then by simultaneous reversal. Call the result $Z$. On the free open, this imposes precisely the indicated common sign and trace condition on the ordered sections. Over the constants splitting the data, the finite cover of this open by the ordered product is geometrically integral with group $H_0\rtimes C_2$. Thus a specialization retaining this group gives the full translations asserted above.

Here is the index argument supplying such a specialization. Temporarily use the quartic fixed by a vertex, labelled 0, and also adjoin $\zeta$ and the orientation of the single section chosen above. Denote this auxiliary field by $k_0$. Its degree over $k$ is prime to three. The other vertices are cyclically permuted over $k_0$ through $L$. At vertex 0 take the chosen section lift, ordered up to rotation, with class $c_0$ over $k_0$. At the other three vertices take a triple of coincident flexes on each, permuted over $Lk_0$. This is possible on $V$: over $L$ the untwisted origin gives three coincident zero entries on $J'$, and we take its conjugates. Each such point is fixed by $\tau$. The resulting tuple descends to the quotient since a rotation at 0 can be offset by a rotation at one of the other vertices.

We need a point above the free locus or on its smooth completion, not just on this singular quotient. At each of the last three points one has formal coordinates $z_i,z'_i$ with eigenvalues $\zeta,\zeta^{-1}$ for the rotation. The tangent is the sum-zero plane of the cyclic permutation of the three tangent spaces of $J'$, and one can average parameters into eigenvectors and then take their conjugates. Keep $z'_i=0$ at first. The residual stabilizer has $\sum_{i=1}^3 b_i=0$ on these three axes. Its invariant coordinates
\[
            U_i=z_i^3,\qquad R=z_1 z_2 z_3,\qquad R^3=U_1 U_2 U_3
\]
have descent cycling the $U_i$ and multiplying $R$ by the character $\pm c_0$. Indeed a compensating rotation accounts for the displacement at 0, and changing its placement does not affect the invariants. By (2), the Kummer representative of $\pm c_0$ is a norm from $Lk_0$. Choose $u\in Lk_0$ and $r$ in the indicated eigenline with $r^3=N u$. Substituting the conjugates of $s^3u$ and $s^3r$ for $U_i,R$ respectively gives the required arc, with formal parameter $s$. The eigenline already separates the three tangent entries. More generally one can take $z'_i=a_i z_i^2$ for arbitrary conjugate coefficients, which is compatible with every rotation. This allows avoidance of any further proper closed subset of the individual section loci: a nonzero formal series cannot vanish identically after that substitution for indeterminate $a_i$. The zeroth vertex was taken in the prescribed open. Thus the generic point of the arc is in the free simple-section locus.

A proper smooth model of $Z$ therefore has a $k_0$-point by the valuative criterion. The use of resolution here is only in characteristic zero. In particular there is a smooth closed point of degree prime to three on a geometrically integral model. A general complete-intersection curve through this closed point, using high multiples of a very ample system, is geometrically integral and the prescribed finite covers remain geometrically integral on its open. One way to see the latter assertion is to pull the linear system back to normalizations in the finite covers and apply Bertini irreducibility with finite base locus, at each stage while the image has dimension at least two. The curve can be taken smooth at the chosen point, which remains a point of the same degree on its normalization. By Riemann--Roch a large multiple of this divisor of degree prime to three gives a base-point-free pencil of degree prime to three. Hilbert irreducibility on that pencil applied to the entire tower, also after adjoining the chosen constants, now gives $k_1$ with the desired disjointness and maximal geometric group. Here one can take the fixed constants to be Galois. A geometrically integral cover of the curve remains a field after adjoining them, and irreducibility of the combined fibre gives both requirements.

### What the construction buys

The trace-zero module $\rho$ on the four vertices is the sum of the three nontrivial characters of the Klein subgroup with a cyclic permutation. In characteristic zero over the Eisenstein integers, $\rho\otimes w\simeq\rho$, by the diagonal multipliers $1,\zeta,\zeta^2$ on those three summands. This intertwiner is the identity modulo $1-\zeta$. Thus a trace-zero label can be placed in a single signed self-dual mode even for the conjugate twists. This statement only concerns the representation. Performing arithmetic on it requires compatibility of the initial twists and of all local conditions.

The bottom of $\theta$ was not constrained. As $N[\lambda]=F$ descends to $k_1$ when the common binary sign is used, its trace from $k'$ has image zero in the axis plane. Hence that trace comes from the bottom character $\epsilon$. The bottom embeds via the axis indexed by the omitted 0, through multiplication by $\lambda$ on the corresponding elliptic factor with its sign reversed. Thus a sufficient way to clear that part is to show its class Kummer on that elliptic curve. This is still an arithmetic requirement.

## 4. A different obstruction for a fixed globally defined mark

Here let $G$ be a finite group, $P$ a Sylow 3-subgroup, $w:G\to \mathbf F_3$ a nonzero character and $t:P\to\mathbf F_3$ a character. Use multiplicative notation via $\zeta$ for induction, and a sufficiently large characteristic-zero splitting field with the valuation above 3. In $R=\operatorname{Ind}_P^G t$ use the monomial integral lattice. Its reduction has the constant vector $e$ of norm $[G:P]$, a unit.

If a common irreducible $W$ in the two inductions for $t+w$ and $t-w$ is to admit a lift of $e$ in each, then $W\simeq W\otimes w$. Indeed after untwisting both back to $R$, distinct irreducible types are orthogonal, incompatible with the nonzero norm of the common reduction. Here one uses the unitary form in the coset basis, for instance over a cyclotomic field stable under conjugation at the place in use. For a split-type argument without that assumption one must instead pair the marked lifts in the two dual lattices.

No finite 3-solvable group has an irreducible $W\subset R$ with $W\simeq W\otimes w$ and a unit constant lift in $W$. This assertion does not require a self-dual integral lattice. Here 3-solvable means a group admitting a subnormal series with 3-groups and groups of order prime to three as its factors.

Indeed a normal subgroup of order prime to three can be averaged out, preserving the lift and then passing to the quotient. For a nontrivial normal 3-subgroup $N$, put $\xi=t|_N$ and $D=I_G(\xi)$, its inertia group. The two characters $\xi,\xi+w|_N$ are conjugate by the self-twist and Clifford theory. They are fixed by $P$, so they are conjugate by a member of $N_G(P)$: conjugate the two resulting Sylows inside the stabilizer of the target character. Iteration shows $w|_N=0$ since the normalizer quotient has order prime to three. Now restriction of induced functions to $D$ kills all the $N$-types except $\xi$, and retains the constant lift. The $\xi$-part of $W$ is irreducible for $D$ by Clifford theory and is still invariant under twist by $w$. The character $\xi$ extends to $D$ by corestriction of $t$ divided by $[D:P]$: restriction back to $N$ is the sum of the conjugates of $\xi$. Untwist by that extension and pass to $D/N$. The constant lift is unchanged modulo the maximal ideal. This induction is possible at each nontrivial stage of a 3-solvable group, and $w$ remains nontrivial as every inertia group used contains $P$.

A useful further necessary condition, independent of solvability, is as follows. Suppose $H\subseteq G$ has Sylow $D=H\cap P$ and $t|_D$ extends to a cubic character $\widetilde t$ of $H$. Then $W$ must occur in $\operatorname{Ind}_H^G\widetilde t$. To see this, evaluation at the identity coset is a $D$-eigenfunctional on $W$. Average its translates over $H/D$ with the indicated character. On the lift of $e$ the resulting functional has value $[H:D]$ modulo the maximal ideal. It is therefore nonzero. If also $W\simeq W\otimes w$, Mackey decomposition requires a double coset representative $g$ for which
\[
           \widetilde t^g-\widetilde t=w
                   \quad\text{on } H\cap gHg^{-1}.
\]
For example in $\operatorname{PGL}_n(q)$, $3\mid n$ and $3\mid q-1$, take $w$ the determinant modulo cubes, $P$ monomial, $H$ upper triangular. The restriction to the diagonal 3-part extends by zero on the remaining upper triangular factors. Every Bruhat double coset has a permutation representative, so the restriction $\xi$ to this diagonal 3-part and $\xi+w$ must be permutation-conjugate. Both are fixed by the permutation Sylow. As before Sylow conjugacy in the stabilizer gives a conjugator in its normalizer and hence a contradiction.

These tests concern an individual irreducible supporting a whole constant lift. They do not by themselves treat integral gluing of several irreducibles or the possibility of changing representatives by coboundaries.
