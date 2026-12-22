# The 3-primary line groups of a smooth cubic surface

21 December 2026. This is a finite reduction and a list of arithmetic cases for the proposed descent. It does not claim solubility in the rank-one cases. The computation beside this note is Weyl-prime-to-three.mjs.

## 1. Reduction and the eleven groups

Let $X$ be a smooth cubic surface over a number field $k_0$. By [Alexeev–Schreieder, Theorem 1.2](https://arxiv.org/pdf/2609.15930#page=2) an extension of degree prime to three preserves the decision in both directions. Thus for purely geometric purposes one may restrict the line image to a Sylow 3-subgroup $S$. To keep a nontrivial cyclotomic character, use §3 instead. It is important to distinguish these two reductions.

Write the $E_6$ root and dual lattices as in neighbor.md §1, with internal Eisenstein integers $\mathcal O_d$, uniformizer $\lambda_d$, and three orthogonal coordinates. The positive form is the trace Hermitian form. The Weyl group has order $51\,840$ (also [Elsenhans–Jahnel, §1.1](https://wwwuser.gwdg.de/~jjahnel/Arbeiten/trie7c.pdf#page=1)). Independent rotations $r_d$ of the three coordinates by powers of $\zeta_d$ and the cyclic permutation $p=(123)$ generate a Sylow 3-subgroup
$$
 P=V\rtimes\langle p\rangle,\qquad V=\mathbf F_3^3 .
$$
Independent negative conjugations on the internal coordinates, and permutations multiplied on all coordinates by their sign, belong to the Weyl group. Indeed they preserve the lattices and the generator of $\Lambda/R$ (odd permutations alone negate the latter). These give the monomial group of order $1296$. Put
$$
 I=\langle(1,1,1)\rangle,\quad A=\{d:\textstyle\sum d_i=0\},\quad
 b=(1,0,0),\quad g=r_b p .
$$
A vector named as a group element denotes its rotation. In particular $g^3$ generates $I$.

Here is the entire list up to Weyl conjugacy, apart from the trivial group. The normalizer column is in the full Weyl group. The companion code independently verifies the normalizer column, pairwise nonconjugacy and conjugacies used in the proof.

| name | order | generators or description | normalizer | geometric outcome |
|---|---:|---|---:|---|
| support 1 | 3 | $\langle b\rangle$ | 432 | fixed line |
| support 2 | 3 | $\langle(1,1,0)\rangle$ | 216 | stable six skew lines |
| $I$ | 3 | scalar rotations | 1296 | rank one |
| Zero | 9 | $d_3=0$ | 432 | stable six skew lines |
| Rep | 9 | $d_2=d_3$ | 216 | rank one |
| $A$ | 9 | sum zero | 324 | rank one |
| $C_9$ | 9 | $\langle g\rangle$ | 54 | rank one |
| $V$ | 27 | all rotations | 1296 | rank one |
| $H$ | 27 | $\langle A,p\rangle$, exponent 3 | 1296 | rank one |
| $B$ | 27 | $\langle A,g\rangle$, exponent 9 | 162 | rank one |
| $P$ | 81 | full Sylow | 324 | rank one |

For completeness any subgroup of $V$ is classified by the support size of a generator or defining covector, by the independent inversions and permutations. In the other cases the intersection with $V$ is $p$-stable, hence $0,I,A$ or $V$ by the single length-three Jordan block. A lift $r_d p$ of $p$ may be changed by conjugacy to $p$ or $g$ because the image of $p-1$ is $A$ and a simultaneous inversion changes the sign of the sum. The latter lift requires $I$ in the intersection. Pure $p$ is conjugate to support 2 and $\langle I,p\rangle$ is conjugate to $A$. One can use the Fourier matrix $(\zeta_d^{ij})_{0\le i,j<3}/\lambda_d$ for these last two statements. It is unitary, sends each coordinate vector into the root lattice and the glue vector to a signed coordinate vector. If necessary change its overall sign to preserve the generator of the discriminant group. Finally the two choices of lift are the same group when all rotations occur. This proves exhaustion.

## 2. What reduces directly, and what does not

The 27 line weights can be taken as
$$
 \frac{\zeta_d^a e_i-\zeta_d^b e_j}{\lambda_d},\qquad
 (i,j)=(1,2),(2,3),(3,1),\quad a,b\in\mathbf F_3 .
$$
These are the norm-$4/3$ weights in one nonzero discriminant coset, with choice of common sign. Indeed a nonzero residue in each of two coordinates is necessary, and minimal norm requires unit numerators, which have the indicated phases and opposite residue signs. The primitive projections of the 27 lines have just this norm and coset. The intersection number of two distinct lines is $1/3$ minus the trace Hermitian product of their weights. For support 1 a weight not involving the rotating coordinate is fixed. For any subgroup of $d_3=0$, use the three $(3,1)$ weights with first phase fixed and second varying, and the three $(2,3)$ weights with second phase fixed and first varying. Choose different fixed phases on coordinate 3. All six weights have pairwise product $1/3$, by $\operatorname{Re}\zeta_d=-1/2$. The six lines are skew and stable as a set. Contracting them descends to a form of the projective plane. If $X$ has points everywhere locally then so does that plane form, which splits by the Brauer–Hasse–Noether theorem. A rational point off the finite exceptional image lifts. This suffices even if the field used to achieve the given 3-subgroup contains $\mu_3$.

Every one of the other eight groups contains $I$ in its displayed marking. Since its scalar rotation has no fixed vector on the rational root space, the invariant geometric Picard rank is one, and remains one after every further extension of degree prime to three. In particular there is no invariant disjoint union of exceptional lines to contract. A nonempty disjoint union would have negative square, whereas a multiple of the anticanonical class cannot. Nor is there an invariant line or a pencil of conics with its fibre class. This does not preclude a rational point.

An elementary line group contained in $V$ does **not** by itself make the equation geometrically diagonal. Smooth diagonal cubics are geometrically Fermat. Being geometrically Fermat is a separate geometric test, invariant under all extensions. In Picard rank one a birational equivalence to another rank-one smooth cubic surface also forces an isomorphism by [Manin’s rigidity theorem](https://www.cambridge.org/core/books/abs/rational-and-nearly-rational-varieties/cubic-surfaces/8848ECFA4328B7AC44B006769746D649). Thus identifying a subgroup with one realized by diagonal cubics is not a reduction to diagonal equations.

If the actual surface is geometrically Fermat, the four coordinate centres are intrinsic, e.g. from the rank-one polar condition. Restriction to the Sylow field leaves either all four fixed or one fixed and a cyclic orbit of three. Choosing the corresponding eigenlines gives respectively a diagonal equation or
$$
 a x^3+\operatorname{Tr}_{L/k}(d y^3)=0,\qquad [L:k]=3.
$$
For the trace form choose a basis vector of one vertex line over $L$ and its conjugates for the other two, so that the descended coefficients are conjugate. A non-elementary 3-group cannot be the line action of a diagonal equation even after a prime-to-three extension since the lines then split after adjoining $\mu_3$ and cube roots of coefficients. Conversely, testing whether the four centres are fixed is still required in an elementary case. For a general non-Fermat surface the coordinate argument is unavailable. Special cases with rank-one polars or Eckardt symmetries can of course admit other geometric reductions as in vertex-special-cubics.md.

## 3. Retaining the cyclotomic sign

Work in the joint image of the line action and the mod-three cyclotomic character $\chi$. If $\mu_3\not\subset k_0$, this image is either the graph of a sign on the line group or its product with an independent sign. Let $S$ be a Sylow 3-subgroup of the joint image. Its normalizer surjects onto $\chi$: conjugate a sign-negative translate of $S$ back by a sign-positive element, using Sylow conjugacy inside the sign kernel. Taking an odd power gives an element of 2-power order $x$ with $\chi(x)=-1$. Passing to the fixed field of $\langle S,x\rangle$ has degree prime to three. Call this field $k$. Its cyclotomic sign remains nontrivial. If the sign is independent we can simply take the identity as line image of $x$. When other normalizing involutions are available, they may instead be coupled to $\chi$. In the dependent case a nontrivial 2-element in the Weyl normalizer is required. Taking another extension of degree prime to three does not permit assuming a normalizing involution in a sign-negative coset of order four or eight modulo $S$.

The following is the complete set of possibilities for such a 2-element **in the Weyl normalizer**, up to its conjugacy there and identification of generators of the same cyclic subgroup. The actual Galois image may supply only a subset. A sign string gives the three internal conjugation signs (minus means negative conjugation), composed on the left of the indicated signed permutation. In the table $\nu$ denotes a signed transposition. Its index is arbitrary for $V,A,H,P,I$, it swaps 2 and 3 in Rep, and for $C_9$ it swaps 1 and 3 in the displayed marking. For $B$ any such transposition is allowed, since multiplication by an augmentation rotation does not change the group.

| group | available representative types of the line image of $x$ |
|---|---|
| $I,H$ | $---$, $+++\nu$, a nonmonomial element of order 4, or a nonmonomial element of order 8 |
| Rep | $-++$, $+--$, $---$, or any of $+++,-++,+--,---$ followed by $\nu$ |
| $A,P$ | $---$, $+++\nu$, $---\nu$ |
| $C_9,B$ | $---\nu$ only |
| $V$ | $-++$, $--+$, $---$, $+++\nu$, $---\nu$, $-++\nu$ or $-+-\nu$ with $\nu$ swapping 1 and 2 in the last two entries |

The last two $V$ entries have order four. For $I,H$, $---\nu$ is conjugate to $---$. The order-four class centralizes the scalar subgroup and the order-eight class inverts it. The two conjugacy classes of order-eight generators are fifth powers of one another. The nonmonomial cases cannot be removed just by another choice of the same kind of marking: inside the monomial group every 3-subgroup lies up to conjugacy in $P$, and the list of §1 there shows all copies of $I$ or $H$ are monomial-conjugate to the displayed one. Their monomial normalizers have no elements of order four or eight.

The computer check uses the five-dimensional reduction $R/3\Lambda$ with basis $h,e_1,e_2,e_3,z$ as in three-elliptic.md. A rotation $r_j$ sends $h\mapsto h-e_j-z$, $e_j\mapsto e_j-z$. A negative conjugation negates $e_j$. The root reflection at $h$ sends $h\mapsto-h$ and $z\mapsto z-h$. These are integral root-lattice operations. The generated matrix group has $51\,840$ elements, proving faithfulness as well as generation of the Weyl group. The program takes normalizers by testing the displayed generators, and enumerates every conjugate of each 2-element within its normalizer. A class label in the output uses $s=-(12)$ and $p=(123)$, with the rightmost factor applied first. In particular a minus in a sign string is independent of the scalar minus attached to an odd permutation.

## 4. Which simultaneous elliptic arguments apply

For this section retain $x$ and write $k$ for the field of §3. The following bookkeeping concerns the neighbor method, with a companion $E$ having $\lambda$ kernel $\epsilon$. It is not needed if a different method avoids the factorization.

The standard rational lattice splits over the external CM field into six coordinate eigenspaces indexed by $(i,\pm)$ as in neighbor.md §1. A monomial element that permutes coordinates by $\pi$ and has internal conjugation sign $\delta_j$ on the output coordinate $j$ acts on the six indices by
$$
 (i,t)\longmapsto(\pi(i),t\,\chi\,\delta_{\pi(i)}).
$$
Indeed internal conjugation interchanges the two embeddings, and so does external conjugation of the coefficient field. The scalar sign on each eigencoordinate before normalizing basis is $\rho\chi\delta_{\pi(i)}$, where $\rho$ is permutation sign. Negating every minus-oriented basis vector removes the factor $\chi\delta_{\pi(i)}$. Rotations act by the corresponding root of unity or its inverse. Each orbit therefore gives, over the field of a signed-coordinate stabilizer, one elliptic factor for $T^\chi$ of kernel character $\epsilon\chi\rho$ restricted there, with the indicated rotation as cubic twisting class. Its contribution over $k$ is a Weil restriction. This is a rational decomposition, and integral gluing effects at three still have to be controlled separately as in neighbor.md. Repetitions of the same elliptic twist can be dropped for vanishing of its Sha.

For a 3-group acting by rotations only:

* With line lift $---$ the six orbits are singletons. The existing no-permutation calculation of neighbor-no-permutation.md applies to the indicated elliptic part if its old exclusions and other assumptions hold. There are two, four, six and six distinct signed characters for $I$, Rep, $A$ and $V$, respectively. The graph and higher-lift requirements remain separate. In particular one should recheck shared character directions for Rep and $I$.
* If $x$ fixes an index but its sign there is plus, the two orientations instead give one orbit over $k(\zeta_3)$. If $x$ moves two indices by a transposition of order two on the lattice, there are two orbits of size two on those indices, each over $k(\zeta_3)$. The sign on the fixed index is treated by the preceding rule. Its elliptic kernels when that sign is minus are now $\epsilon$ because $\rho=\chi$.
* If the moving pair has opposite internal signs, the four oriented coordinates in it give one orbit over the cyclic quartic constant extension containing $k(\zeta_3)$. This is the order-four monomial case for $V$. If the line lift is the identity, all three pairs instead use the CM quadratic extension. Analyses requiring a nontrivial cyclotomic character on the field of each elliptic curve do not directly apply to these factors.

For a 3-group containing a coordinate permutation:

| retained lift | signed-coordinate decomposition | extra issue |
|---|---|---|
| $---$ | two cubic orbits over the cyclic field $L/k$ | full rotations $P$ or rank-two $H$, with the exclusions of three-elliptic.md §§6–7 |
| $---\nu$ | two cubic orbits over a non-Galois cubic $L/k$ | the quadratic resolvent is $k(\zeta_3)$ and both $\lambda$ kernels restrict from $\epsilon$, the same as the companion |
| $+++\nu$ | one sextic orbit | its field contains $\mu_3$, and the cubic permutation and the sign are coupled |
| identity | one sextic orbit | compositum of a cyclic cubic and the cyclotomic quadratic |
| nonmonomial order four or eight | no such simultaneous monomial marking | occurs in this part for $H$, and also without permutation for $I$ |

The bare 3-action of the cyclic order-nine and modular order-27 groups has a permutation lift of order nine, so the pure-permutation assumption in three-elliptic.md fails. With dependent sign their only possible lift is $---\nu$. Over the quadratic resolvent the rotation ranks are respectively one and two. In the cyclic-nine case the three rotation coordinates are equal on the subgroup fixing a coordinate. The rotation character on that subgroup does not extend to a cubic character of the cyclic-nine group, since the subgroup is generated by cubes. One cannot simply replace this by a scalar class from the base. In the modular case the relation among the rotations is their zero sum. In both cases a mean-value or Selmer argument treating three independent rotations at the splitting primes is not justified. If $H$ has an involution inverting its centre, it can instead be marked by $---$ as in §3. For $P$ the same change is not generally available.

For $I,H$ the order-four and order-eight cases describe a problem of descent of the arithmetic argument. Restriction to the 3-group does remove those lifts for geometric purposes, but simultaneously loses the nontrivial cyclotomic sign. At no point does the list show that the ground field choices around a companion or the old local exclusions themselves are available. In particular, the action on the lines and the geometric permutation action on a branch cover are different inputs.

## 5. A separate norm-form reduction

After restricting to the Sylow group alone, every elementary case in §2 of Picard rank one has a stable grid of nine lines. In a block $(i,j)$ of the displayed weights write a line as $(a,b)$. The triples $b=a+c$ and $b=-a+c$ are tritangent triples: each triple has sum zero in the projected weights, so its sum of line classes is a hyperplane section. Each of the two triples of planes is stable, with its action on the three planes given respectively by $d_j-d_i$ and $d_j+d_i$.

Choose plane forms over the relevant étale cubic algebras. The products from the two families cut out the same reduced divisor on $X$, so differ there by a nonzero scalar. They are distinct as polynomials in the ambient coordinates because no two of the six planes coincide. Their difference after scaling therefore gives the cubic equation. The six linear forms span four dimensions, since otherwise the surface would be a cone. This is the Cayley–Salmon presentation
$$
 \operatorname N_{L_1/k}(u)=a\,\operatorname N_{L_2/k}(v)
$$
in six linear coordinates with two linear relations. For the relation with Steiner trihedra see [Elsenhans–Jahnel](https://arxiv.org/pdf/1006.1474). For $I$ and Rep choose a block of equal rotation characters: one algebra is split and one is a cyclic cubic field. For $A,V$ the two displayed cubic characters are independent, yielding two independent cyclic cubic fields. The relations between the two triples are part of the problem. Dropping them would give an easier equation and is not justified.

The other four nonsoluble-by-lines cases have no stable such grid. For $H,B,P$ the action is transitive on all 27 lines: already the augmentation group acts transitively in each block of nine, and the permutation moves the blocks transitively. For $C_9$ all line orbits have size nine since the cube of the generator is the scalar rotation with no fixed line. But the automorphism group of a grid of Steiner planes embeds in $(S_3\times S_3)\rtimes C_2$ whose Sylow 3-group has exponent three. Thus no single grid supports one of those order-nine orbits.

In summary the fixed-line and skew-contraction tests close three nontrivial primary types. In the remaining eight, special geometry can give diagonal, trace, or other special models. A generic argument still needs to cover the displayed rank-one possibilities, including cyclotomic sign couplings unless it avoids the use of a nontrivial cyclotomic sign entirely.
