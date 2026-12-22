# Three lattice factors without a permutation field

Conditional argument, 21 December 2026. Use [neighbor.md](neighbor.md), [neighbor-skew.md](neighbor-skew.md) and [three-elliptic.md](three-elliptic.md). Sections 1–5 handle the indicated **elliptic arithmetic** problem when no coordinates permute and the involution is simultaneous negative conjugation. In particular these hypotheses do not follow for every Weyl subgroup. The joint first-row compatibility proved in §6 has additional hypotheses, including an initial exclusion. No solution of the full Prym or arbitrary cubic problem is claimed.

## 1. A one-sided exponent condition

Use $M_0=M$, $M_1=M^\chi$, $T_0=T$, $T_1=T^\chi$ as in neighbor.md. For its two-row pairing argument it suffices to have
$$
                    \Sha(T_1)[3^\infty]=0.
$$
Indeed $\lambda:M_0\to T_1$ and $\lambda:T_1\to M_0$ compose to $-3$. Consequently $3\Sha(M_0)[3^\infty]=0$. The first row puts the image of $\theta$ in $\ker\lambda\cap\operatorname{im}\lambda$ on the finite paired group of both grades. By the second row this image goes to zero on its quotient by $\ker\lambda\cap\operatorname{im}\lambda^2$, by the perfect pairing in the $r=2$ calculation of [second-skew.md](second-skew.md). In grade zero this last subspace vanishes. This deduction needs no exponent bound on $\Sha(M_1)$.

In the setting of this note
$$
 T_1=\prod_{j=1}^3\prod_{\pm}(E^\chi)_{\pm a_j}.
$$
Here $a_j$ are cubic twisting characters in $H^1(k,\chi)$ giving the internal rotations, $\epsilon$ is the independent sign of $E[\lambda]$, and $\chi$ is the nontrivial mod-three cyclotomic character. Assume each $a_j$ is nonzero. Collapse repetitions among the signed characters and denote the resulting distinct twists by $E_l$, $1\le l\le r\le6$. Repetitions do not affect the target. Write $E_0=E$ for the companion. All relevant 3-primary Tate–Shafarevich groups are assumed finite, and all pairings refer to the indicated principal polarizations.

The four kinds of ordinary isogeny Selmer spaces, after any common twist, are
$$
 A\subset H^1(k,\epsilon),\qquad B\subset H^1(k,\epsilon\chi)
$$
for $E$ and its dual direction, and
$$
 C_l\subset H^1(k,\epsilon\chi),\qquad D_l\subset H^1(k,\epsilon)
$$
for $E_l$ and its dual direction. We assume the starting Euler differences $\dim A-\dim B$ and $\dim C_l-\dim D_l$ are all zero, as in the old split-character setup of three-elliptic.md.

Use the affine cocycle $\theta=(c,b)$ of neighbor.md with full translation image over the kernel of both signs and the rotation action. Its top coordinate on $b$ is $\gamma$. Assume $0\ne c\in A$ and $0\ne\gamma\in C_l$ for all $l$. These projections are the marked conditions from the lattice and companion. Require $c\notin D_l$ for each $l$. A sufficient condition for this last exclusion is, for each nonzero rotation character, a protected place split in both signs where $c$ is ramified, $E$ is a good curve twisted by a ramified cubic scalar and that rotation character is nonzero unramified. The two slopes then differ as in three-elliptic.md §2. This exclusion does not require $\gamma$ to miss $B$.

The target is simultaneous global Kummer membership of $c$ and the one-sided exponent condition. All new primes used below keep $\theta$ locally zero. The old protected places include the bad primes of the curves and all the data, primes over three and the archimedean places. We assume the ordinary local marking at the start. The argument below does not produce the initial marking.

If some rotation character vanishes while another is nonzero, a separate reduction is available in the no-permutation case. After removing the simultaneous involution by an extension of degree at most two, choose a line weight supported on the fixed and moving coordinates, with entries $1/\lambda_d$ and $-1/\lambda_d$ up to common sign. Its three conjugates have mutual trace pairing $1/3$, because the moving coordinate contributes $-1/3$ and the fixed coordinate $2/3$. Contract the three skew lines as in neighbor-skew.md §5. If all rotations vanish, the lines already split after the same extension.

## 2. Freedom of evaluation

Put $K\subset\mathbf F_3^3$ for the rotation image. The possible extra affine restrictions when $K$ is smaller than the full group are important. Use $b=(t,x,u)$ in the residual five-space. The coinvariants of $\epsilon\chi\mathcal R$ by $K$ are the top $\epsilon\chi$ and the middle $\epsilon(\mathbf F_3^3/K)$, since the rotation differences span $K$ in the middle together with the bottom. Write
$$
 X=\langle c,\ h\cdot x(b)\ (h\in K^\perp)\rangle\subset H^1(k,\epsilon),\qquad
 Y=\langle\gamma\rangle\subset H^1(k,\epsilon\chi).
$$
In particular $\dim X\le3$. Some of these extra characters may be unavoidable in the elliptic Selmer spaces.

For an auxiliary prime prescribe the signs and a compatible rotation part. Subject to $\theta=0$ on Frobenius, one may prescribe freely a functional on any finite space of $\epsilon$-characters killing $X$, and independently a functional on any finite space of $\epsilon\chi$-characters killing $Y$. Here and below the finite spaces can always be enlarged to contain $X,Y$. In using a character on an inactive sign require its value to be zero after normalizing the cocycle representatives. The assertions used for unramified cohomology concern characters on the active sign.

To see the freedom, restrict first to the common kernel of the signs and the internal action. Independent cohomology classes of each sign stay independent as additive characters, since restriction past the two signs is injective and the rotations have character $\chi$, distinct from both sign types. The full joint affine image has only the indicated common quotients with these sign modules, by the coinvariant calculation. Once these quotients are fixed, commutators of rotations with elements in the common kernel adjust the residual translations by all the rotation differences while fixing the sign readings. Equivalently use the joint image in the sum of the translation module and the two independent character spaces. The restrictions on that image come exactly from their common quotients. Negative $\epsilon$ and the conjugation sign also show that there is no common exponent-three abelian quotient with the ray class field of $k$: the signs kill both character types, every affine translation and the rotations themselves. Thus impose trivial ray class in the exponent-three quotient for a deep enough modulus at all protected places. Each prime then supplies an individual multiplier of valuation one modulo three, a local cube at the protected places, of valuation divisible by three elsewhere. Protect each earlier prime in subsequent steps.

## 3. The first dimensions

Use the following primes of good reduction away from the protected set. At each impose $\theta=0$ on Frobenius by §2.

| type | $\chi$ | $\epsilon$ | effect on the Euler difference for $E$ | effect for every $E_l$ |
| --- | ---: | ---: | ---: | ---: |
| $N$ | $-1$ | $-1$ | $+1$ | $-1$ |
| $P$ | $-1$ | $+1$ | $-1$ | $+1$ |
| $Q$ | $+1$ | $+1$ | $0$ | $0$ |

These are the local changes of three-elliptic.md §2 with individual twists over $k$. At $N$ the groups $B,C_l$ change from an unramified line locally to zero. No new member can appear. Repeat $N$ until $C_l=Y$ for every $l$ and $B\subset Y$. Each unwanted class is detected by some allowed evaluation. Put $b_0=\dim B\in\{0,1\}$. Continue using $N$ until the Euler difference $m$ for $E$ is arbitrarily large, odd for $b_0=0$ and even for $b_0=1$. At this stage
$$
 \dim A=m+b_0,\qquad \dim D_l=m+1 .
$$
The extra characters $X$ need not be removed from these spaces.

### Separation by split twists

Denote by $W_0$ the image of $A$ in $H^1(k,\epsilon)/\langle c\rangle$, and by $W_l$ the image of $D_l$ there. The map on $D_l$ is injective by the old exclusion. At the split $Q$ primes the old unramified condition changes to a transverse line of slope $h$ for $A$ and $h+s\,a_l(g)$ for $D_l$ in the common $\epsilon$-cohomology, with a common nonzero scalar $s$ and $g$ the prescribed rotation. Here $a_l$ denotes the signed character defining $E_l$. Thus for any pair of indices, including zero, we can choose $g$ so their new slopes differ.

At each such step impose nonzero old evaluation on $A$ and every $D_l$ at once. This is possible even with one further prescribed nonzero value on a class outside $X$: the fraction excluded by that value is $1/3$ if only nonvanishing is required, and the sum of the fractions excluded by the remaining tests tends to zero with $m$. All the old small dual spaces are locally zero by the choice of $\theta$. Reciprocity against the old evaluations forbids any new ramified class on the small side. Hence those groups persist unchanged, and so do the large dimensions.

If $W_j\cap W_l$ has a member outside $X/\langle c\rangle$, choose the corresponding slopes different and make that member evaluate nontrivially. A new common class modulo $c$ must be locally zero, as the two new slopes differ and $c$ is locally zero. It is therefore an old common class in the kernel of the evaluation. **This argument by itself controls only the pairs whose slopes differ.** To make all pairs small simultaneously we use the sequence argument below.

Let $d=\dim(X/\langle c\rangle)+5$. Require nonzero evaluation on **every** current pairwise intersection of dimension at least $d$. Each of these requirements excludes at most $3^{-5}$ of the choices, so even with 21 pairs the total is less than one, including the large-space tests for large $m$. For any pair, the kernel of the new inertia map on its new intersection lies in its old intersection in the kernel of evaluation: modulo $c$ the inertia map is well-defined, and a new class with zero inertia on either member has zero localization since the new condition is transverse. Hence this pair can gain at most one dimension, and if its old dimension is at least $d$ it cannot increase. A selected pair of dimension greater than $d$ drops at least one by choosing different slopes. The sum of the excesses over $d$ now proves that all pairwise intersections can be bounded by $d$ simultaneously.

If $b_0=1$ use one final $P$. Choose the functional zero on $A+X$ and nonzero on each $D_l$. This is possible because each $D_l$ has dimension modulo $A+X$ at least $m+1-d-\dim X$ by the intersection bound. Thus $A$ is unchanged, all $D_l$ lose one dimension, the $C_l$ remain $Y$, and $B$ grows to dimension two. If $b_0=0$ omit this step.

Writing $m'$ for the resulting odd Euler difference of $E$, the final dimensions are
$$
 \dim A=m'+\dim B,\quad \dim B=0\ \text{or }2,\quad
 \dim C_l=1,\quad\dim D_l=m'+1 .
$$
Consequently the spaces $W_0,W_l$ all have even dimension $m'+O(1)$, with pairwise intersections bounded independently of $m'$.

## 4. A simultaneous alternating-form lemma

Let $W_i$ be at most seven subspaces of a finite vector space $V$ over $\mathbf F_3$, of even dimensions $m+O(1)$ tending to infinity, with every pairwise intersection of bounded dimension. On each $W_i$ let $P_i$ be any fixed alternating form and $u_i$ any nonzero scalar. There exists an alternating form $Q$ on $V$ such that all
$$
                     P_i+u_i Q|_{W_i}
$$
are nondegenerate, for sufficiently large $m$. The bound is uniform in the fixed forms. Only pairwise intersections are bounded. The spaces need not have direct sum.

For the proof take $Q$ uniform, put $Z_i$ equal to the cardinality of the radical of the $i$-th displayed form. The mixed moments $\mathbb E \prod Z_i^{s_i}$ for $0\le s_i\le2$ differ by $o(1)$ from the product of the marginal moments. To see this, count ordered tuples of at most two vectors per space required to lie in the corresponding radicals. Separate their ranks $r_i$ within each space and choose independent representatives of that rank, with a bounded multiplicity depending only on $r_i,s_i$. For their spans $L_i$, the equations on $Q$ are affine conditions on the spaces
$$
                   L_i\wedge W_i\subset\bigwedge^2 V.
$$
For independent representatives within $W_i$ the individual codimension is $r_i\dim W_i-r_i(r_i+1)/2$ and the conditions are individually consistent.

For the generic tuples the chosen representatives are jointly independent, and $W_i\cap\sum L_j=L_i$ for all $i$. Indeed a new relation or an extra intersection requires a nonzero combination involving a vector of some other $W_j$ to land in $W_i$, of probability $O(3^{-m})$ by the pairwise hypothesis and the bounded tuple size. For these generic tuples the condition spaces are in direct sum: first project into $(\sum L_j)\otimes(V/\sum L_j)$ and then use the direct sum of the $\bigwedge^2 L_i$. Even for nongeneric tuples with jointly independent representatives the loss of codimension is bounded by $\dim\bigwedge^2(\sum L_i)$ by the same projection. These exceptions have negligible contribution.

For the remaining tuples take a joint basis of size $s<\sum r_i$ from the listed representatives. There are $O(3^{sm})$ possible tuples since the other vectors are linear combinations with boundedly many choices of coefficients. The basis vectors alone give $sm-O(1)$ independent equations on $Q$ by the preceding projection. Some further vector $w\in W_j$ in the tuple has a basis coefficient nonzero at an index belonging to $W_l$, $l\ne j$, by the within-space independence. The equations from $w\wedge W_j$ add at least $m-O(1)$ dimensions: in that basis coordinate of $(\sum L_i)\otimes(V/\sum L_i)$ the preceding image belongs to the projection of $W_l$, whose intersection with the projection of $W_j$ is bounded dimensional. This proves that these tuples too contribute negligibly. Inconsistency of any affine equations can only decrease the estimate. This proves the claimed mixed moments.

For a single alternating form on a growing even-dimensional space of dimension $n$, direct counting gives
$$
 \mathbb E Z=1+(3^n-1)3^{1-n}\to 4,\qquad
 \mathbb E Z^2=1+4(3^n-1)3^{1-n}+(3^n-1)(3^n-3)3^{3-2n}\to 40 .
$$
The factor four counts the nonzero rank-one pairs after division by the two choices of nonzero generator of a line. Since each $Z$ lies in $\{1,9,81,\ldots\}$, we have
$$
 L(Z)=(9-Z)/8\ \le\ \mathbf1_{Z=1}\ \le\ U(Z)=(9-Z)(81-Z)/640 .
$$
The upper bound is nonnegative. The product of the indicators is at least
$$
 \prod U_i-\sum_i(U_i-L_i)\prod_{j\ne i}U_j ,
$$
by telescoping. Taking expectations and using the moments gives for $s\le7$ spaces the limiting lower bound
$$
 \left(\frac{409}{640}\right)^{s-1}\frac{409-9s}{640}>0 .
$$
This proves the assertion.

## 5. Silent primes and the conclusion

Choose good silent primes with $\chi=+1$, $\epsilon=-1$, and trivial internal action. All the ordinary Selmer spaces are unchanged since all their local degree-one cohomologies at the prime are zero. The same applies to the full residual module. By the primary variation calculation in neighbor.md §3, twisting there allows a common arbitrary alternating form on the span of the $\epsilon$-classes to be added, up to the individual fixed nonzero scalars, to the primary pairings on $A,D_l$. Independently we can add any alternating form on $B$, since its sign is $\epsilon\chi$. More explicitly the restrictions of independent one-dimensional character classes on the kernel of both signs and internal rotations are jointly independent by §2. The commutator prescription for two arbitrary evaluation vectors adds their elementary exterior product to all the corresponding restrictions. A product of commutators supplies every alternating form. On a Frobenius given by an order-two lift followed by this product, all the old primary cocycles, normalized to vanish at that lift, vanish. The exponent-three ray prescription is unchanged. Since the affine shift also vanishes at that lift after normalization, these moves preserve the local marking.

First choose one form whose addition makes the $c$ row on $A$ zero, possible by extending a linear functional off $A/\langle c\rangle$. Then choose a further form on the quotient by $c$ using §4, with the resulting fixed pairings on $W_0$ and the images $W_l$ as the offsets. This gives radical exactly $\langle c\rangle$ on $A$ and nondegenerate primary forms on each $D_l$. Also choose the independent form on $B$ to make its pairing nondegenerate.

To see the arithmetic consequence, on either pair of grades let $U_i$ be the kernel of $\lambda$ on the finite 3-primary Tate–Shafarevich group in grade $i$. The dimensions of $U_0,U_1$ have the same parity: the map in one direction is dual up to sign to the reverse map, so their image sizes agree, and the paired finite groups have square orders. The primary Selmer pairings pull back the alternating pairings on these kernels. For $E_l$, nondegenerate $D_l$ implies that the corresponding kernel has even dimension. The opposite kernel has dimension at most one since $C_l$ is a line. It must vanish by parity. Since a priori this only kills the $\lambda$ kernel on $\Sha(E_l)$, one additional check is needed to deduce vanishing of that whole 3-primary group.

Indeed $\operatorname{im}\lambda\cap\ker\lambda'=0$ on the $D_l$ side because the image of $\lambda$ is orthogonal to $\ker\lambda'$ by duality and the restriction there is nondegenerate. Any point of $\Sha(E_l)[3]$ maps into this intersection since $\lambda'\lambda=-3$. Its image must be zero, hence it too is zero. This proves $\Sha(T_1)[3^\infty]=0$.

For $E$ the radical of the primary kernel on the $A$ side has dimension at most one, and its dimension is even by the same parity comparison with the nondegenerate $B$ side. Therefore it vanishes. In particular the class $c$ is globally Kummer. This completes the two arithmetic targets, without having to remove the extra characters in $X$.

The further changes in neighbor.md §§3–6 use silent primes too. To maintain this conclusion for those changes include all primary representatives and the comparison primitives for **every** elliptic pairing above in the protected data. The order-two lifts and iterated commutators of §§4–6 then leave them unchanged. For the first row in neighbor.md §3 use commutators with their effects on those primary pairings constrained appropriately. The compatibility of that first row is examined next.

## 6. Compatibility with the primary row on the sixfold

There is a genuine additional question in combining the preceding steps with neighbor.md. An independent correction of the primary row there can change the elliptic pairings. Here is a sufficient set of conditions under which both tasks can be achieved in a single primary variation:

1. $\gamma$ is **not** in the initial $B$, so the final $B$ is zero.
2. $A\cap X=\langle c\rangle$ and $D_l\cap X=0$ by protected local exclusions.
3. There is an allowed rotation $g=n_a$ for which $(g-1)\ell$ has nonzero image in $\mathcal R_g$, with $\ell=(1,-1,0)/\lambda_d$ as in neighbor-skew.md. For example take all three $a_i\ne0$. This is possible since the union of three proper hyperplanes over $\mathbf F_3$ does not exhaust the rotation space. The middle coordinate of the discrepancy is proportional to $(a_1,-a_2,0)$ and does not lie in the span of $a$.

The second condition holds automatically for full rotations with the stated $c$ exclusions. It can also be arranged for the rank-two plane with no two characters equal up to sign if the following marked places are available. Write $h$ for a generator of $K^\perp$. Its three entries are nonzero. The functional $h_1a_1-h_2a_2$ on $K$ is nonzero and is not proportional to any $a_j$ on $K$, using the relation $\sum h_i a_i=0$. At a split-sign old $\Gamma_2$ place with Frobenius $n_a$ and ramified $c$, put $\omega=h\cdot x(b)$. The same length-two calculation as in neighbor-skew.md §4 gives
$$
 \omega_F-h_E\omega_I = u\,(h_1 a_1-h_2 a_2)c_I ,
$$
where $h_E$ is the slope of $E$ and $u$ a unit. This follows by applying the invariant functional $h$ to $(g-1)\ell$ instead of using the top coordinate. Take one such place with nonzero right side to exclude every mixture with nonzero $\omega$ component from $A$. Take such places with $a_j=0$ for each $j$ to exclude them on the corresponding $D_l$ as the slope there is the same as $E$'s. Use the separate old $c$ exclusions as well.

After the split separation of §3 add further split $Q$ primes with this fixed $g$ to arrange
$$
 \{z\in A:z\text{ is locally zero at all these further primes}\}
 \subseteq X .
$$
Whenever the current candidate space has a member outside $X$, require nonzero evaluation on that member. This costs only a third of all choices and so is consistent with all the large-space and intersection-preservation tests in §3. Members locally zero at the new prime belong already to the preceding candidate space and vanish under the current test. The process terminates, preserving the bounded pairwise intersections. At every such prime the new Kummer condition on $M$ contains no nonzero pure $i$-axis class. Namely an inertia residue on that axis forces a nonzero root discrepancy $(g-1)\ell$ in coinvariants, as in neighbor-skew.md §4, and there is no unramified intersection.

Now write $x=\theta$ as in neighbor.md. In the space of commutator increments the simultaneous rows $C_M(x,y)$, $C_E(c,z)$, $y\in S_0$, $z\in A$, have no shared nonzero constraint. Indeed any such relation is
$$
          \beta(x\wedge y)=u\, c\wedge z
$$
on the common residual kernel, for a scalar $u$. Subtract $u z/r$ times the $i$-axis from $y$, where $\beta(i,i)=r$. The result is $Lx$ for an equivariant self-adjoint map $L$ by the full translation argument of neighbor.md §3. This is a cohomological identity globally, by the central negative sign. At the further primes just chosen $x$ is locally zero and $y$ would be a pure $i$-axis class. Thus for $u\ne0$ one has $z\in A\cap X=\langle c\rangle$. The relation is then already zero on the elliptic side. On the sixfold side self-adjoint entries already vanish by the marked argument of neighbor.md. Hence one can simultaneously set both primary rows to zero.

For the subsequent unrestricted alternating-form addition use only commutators of elements killing the full translation $x$. On the $\epsilon$-classes these realize arbitrary forms on the quotient by $X$, by §2. They keep the whole sixfold row fixed. The spaces $A/\langle c\rangle$ and $D_l$ inject into that quotient by the second hypothesis, and projection costs at most $\dim X$ in the pairwise intersection bounds. Their dimensions are even since $B=0$. The lemma of §4 therefore supplies the required nondegenerate restrictions. This proves the simultaneous primary targets under the three extra conditions. The protected-data reasoning then covers the secondary variations.

## 7. What is left open

Condition 1 in §6 is substantive. If $\gamma$ belongs to the initial $B$, the elliptic targets alone can use the $P$ prime of §3, but the required nonzero entry on the final two-dimensional $B$ could overlap the sixfold row involving the bottom coordinate of $\mathcal R$. The final commutators fixing $\theta$ do not change such an entry. When two rotation characters agree up to sign, the coordinate-difference characters may be forced elements of $D_l\cap X$, so condition 2 must also be addressed differently. The independent elliptic construction in §§1–5 is insufficient to claim compatibility in those cases.
