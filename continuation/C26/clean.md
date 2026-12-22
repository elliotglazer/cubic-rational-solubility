# Retaining one boundary orbit without new additive characters

Use the hypotheses of higher.md, with $n\ge2$. Write $L/k$ for the order-108 field. For a root $a$ of the scalar boundary let $K_a=L(a)$. Say here that a tower $F/E$ has no additive subextension if
$$
 \operatorname{Hom}(\Gamma_E,\mathbf F_3)\longrightarrow
 \operatorname{Hom}(\Gamma_F,\mathbf F_3)
$$
is injective, equivalently if $F$ contains no cyclic cubic extension of $E$. This condition composes in towers. Suppose initially that one $K_a/L$ has this property. In the primary construction this holds if one retains the full geometrically symmetric group in C10/splitcurve.md §6 under Hilbert specialization. Indeed the corresponding block over $L$ is a point stabilizer in a symmetric group of degree at least four, hence maximal of index nonprime or greater than three. To retain the full group apply the incidence argument there also to its finite Galois closure viewed over $k$.

**Claim.** In the generic step of higher.md one can keep at least one boundary orbit with no additive subextension over $L$. More precisely for each original root one can provide a new root above it whose field after adjoining $L$ has no additive subextension over the previous root field with $L$ adjoined. Here and below the notation for the fields incorporates the successive extensions of constants. The extension of constants can be disjoint from any prescribed finite extension, so previous conditions can be preserved.

There is one change to the step: before killing the regularized cocycles, modify $x_n$ in its bottom layer by a normalized angular class. This preserves its specialization at the original base value and its entire reduction through length $n-1$. It may change the length-$n$ class away from that value.

## 1. A preparatory deformation

Use the maps of C10/splitcurve.md §§3, 6–7 and higher.md §2, based at infinity. The old boundary may have any finite number of orbits, with at least two geometric points in total. Partition the preimages of each old orbit into several labelled blocks, taking their label fields to be copies of $K_a$ over $k(a)$, so that every new root field contains $L$. One type of block, called type 0, will have zero coefficient in the following correction. Choose also, for each old orbit, five additional types with arbitrary vector coefficients forming a basis of $M$ at a chosen label. Coefficients on other labels are transported by $M\chi^n$, the action on a bottom coefficient multiplied by a Kummer character. They are well defined since the label fields contain $L$.

Here are details for realizing the partitions. Use as many distinct primitive orbits as needed in the initial monic polynomial $P$, with the primitives in a single common finite Galois splitting extension. For each primitive assign independently one label over each original geometric boundary root. Transport all these choices equivariantly to the conjugates. For each old root this gives a factorization of $P-s\theta t$ at $s=0$, with one irreducible-orbit type of conjugate factors per type used. Require each type to occur and repeat its assignments sufficiently often that all block sizes are at least four. Equal sizes are only needed among conjugates of a single type, and are automatic by equivariance. The norm derivative with several types is still the Chinese remainder isomorphism. The full product symmetric-group argument still applies since a product of the monic polynomials of independent primitives has geometrically dominant coefficient map. Thus the new root field above a fixed old label field $K_a$ is the field of one point of a full symmetric block. In particular it has no additive subextension over $K_a$. Keep all these finite Galois group assertions by the incidence and Hilbert argument of C10/splitcurve.md §6.

At a large prime split in the fixed finite data require the original roots to be units with distinct reductions, and the old regularized classes unramified. Use weak approximation for the primitives to obtain pairwise distinct unit residues of all conjugates. At the single degree-one copy above this prime under the moving lemma take $v(s)$ positive and not divisible by three. This is possible by moving the simple point independently within an arbitrarily small neighborhood as in C10/primary.md §6. At this completion every new boundary point is rational by Hensel. Those near one fixed primitive form a cluster with pairwise distances of valuation $v(s)$; all distances to other clusters are units.

For later use choose the assignments to include **all** individual replacements of one label in any cluster, leaving the others fixed. Arbitrary additional combinations are possible by using enough primitives. In particular for each original root $a$ and chosen type-0 label above it, there are clusters with that label at $a$ and only type 0 elsewhere. There are also five clusters with this same label at $a$ and exactly one nonzero coefficient, at another root $b$, ranging through a basis. Such a choice can be made at every $a$, and for any fixed old root there are conjugate new roots in the same symmetric block over $K_a$ carrying these assignments.

## 2. The new regularized classes

Let $\xi_i$ be the new boundary roots, $m_i$ their assigned coefficients. Add to the pulled-back $x_n$ the bottom-layer class
$$
                    \lambda^{n-1}\sum_i m_i[1-t/\xi_i] .
$$
The sum means corestriction per orbit and zero first branch at $t=0$. It is unramified at infinity: the sum of all the coefficients is zero. Indeed for each type the sum is a multiple of the full norm over $G$ applied to a single coefficient, since each labelling field contains $L$. This norm vanishes on each sign twist of $M$. For example sum first over the center, where the action is unipotent with square-zero difference and $1+c+c^2=(c-1)^2=0$. All other unauthorized ramification is absent. The class is unchanged at zero.

At a type-0 root $\xi$ the correction is already regular in the parameter direction, since its own coefficient vanishes. Thus the new regularized class in higher.md §2 is exactly the restriction of $d_a$ plus the evaluation of this bottom term divided by $\lambda^{n-1}$. At the chosen probe its inertia is therefore
$$
                        v(s)\sum_{i\text{ in its cluster}}m_i .
$$
Here $d_a$ is unramified at the probe, and the signed identifications all use one fixed primitive cube root locally. Hence as the type-0 root varies among its conjugates over $K_a$, the inertia vectors include zero and a basis. It is essential that the comparison is over the **same** old labelled root field.

Let $E_0$ denote the field of this type-0 root, containing $K_a$, and $E_1/E_0$ the extension cut out by its regularized class after modification. Since $L\subset E_0$, this is an elementary abelian extension attached to a genuine homomorphism to the five-dimensional module. Suppose a character on $K_a$ vanishes over $E_1$. Its restriction to $E_0$ is therefore a linear functional of the regularized class. At all of the indicated probe completions over the same prime of $K_a$ the original character has identical inertia readings. The zero and basis readings force that linear functional to be zero. The character hence vanishes by the absence of additive subextensions of $E_0/K_a$. This proves the required assertion for $E_1/K_a$.

## 3. Completing the generic step

Kill the modified regularized classes as in higher.md §2, taking exactly $E_1$ as the specified extension for the type-0 roots just discussed. Other roots may use their own splitting fields. The additional symmetric-block argument again preserves the absence of additive subextensions over these $E_1$. To dispose of the projective line obstruction in higher.md §3, use another generic deformation of degree divisible by three with no extra residue extension prescribed, instead of the power map there. Take blocks of size at least four and require the full symmetric group. This degree kills the geometric Chern class while retaining the field condition. This finishes the proof.

The result supplies suitable root fields for prime selection by transfer from $L$. In particular the stabilizer of a clean root in $\Gamma_L$ realizes arbitrary values on every fixed finite-dimensional space of additive characters of $\Gamma_L$, by duality over $\mathbf F_3$. It makes no assertion of this kind about arbitrary nonabelian extensions.
