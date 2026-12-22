# Parity for the mixed surface complementary to a pure threefold

Proof for the cubic-surface project, 22 December. This extends paper/prymparity.tex (abbreviated PP) to one pure summand of dimension three with arbitrary finite descent. No invariant set of elliptic lines is assumed. The non-unimodular case has an extra comparison with an elliptic curve. This is a parity result, not a stopping argument.

## 1. Setup and statement

Assume as in PP that the smooth cubic surface over $\mathbf Q$ has a Brauer-orthogonal adelic point. Let $C\subset J$ be a deck-stable abelian threefold over $\mathbf Q$ of the majority type, meaning that $\sigma^2$ acts by $\zeta$ on all its regular differentials. Write $W$ for the complementary factor, of dimension two. Assume finiteness of the three-primary Tate–Shafarevich groups used in the rank calculation and finiteness as needed for elliptic parity in §3.

**Claim.** The field $K$ in the initial affine lift of basejoint.tex can be chosen of degree prime to three over $\mathbf Q$, retaining its disjointness and precision properties, with prescribed local twists giving
$$
                     \operatorname{rank} W_t(K)\equiv1\pmod2.
$$
This parity is unchanged at the subsequent good primes, even at inert ones. One may require odd rank on $C_t$ as a whole by the optional additional prime of basejoint.tex. If $C$ itself is a product up to isogeny, this last assertion concerns its total rank.

As in PP, use $\lambda=\sigma^2-\sigma$, the cyclotomic quadratic character $\chi$ and $d_D(A)$ for the local index of $\lambda:A^\chi\to A$. Use reverse $\lambda$ consistently. Put $E_0:y^2=x^3+1$ with $\sigma^2:x\mapsto\zeta x$. Its first kernel is rational. Every geometric pure factor is deck-isomorphic over $\overline{\mathbf Q}$ to a power of $E_0$ by the period-lattice argument of PP. If $C$ is the maximal pure part of this dimension it is defined over $\mathbf Q$, since the eigenvalue and the geometric automorphism are conjugated together. In particular this applies to the image of the full evaluation map on geometric deck homomorphisms from $E_0$.

## 2. The integral CM lattice

Write $\mathcal O=\mathbf Z[\zeta]$ and $\mathcal O_3=\mathcal O\otimes\mathbf Z_3$. On the rank-three $\mathcal O$-module of geometric deck homomorphisms from $E_0$ to $C$ the Galois action is semilinear of finite image. Evaluation is an isomorphism after choosing a geometric basis, since the period-lattice isomorphism gives one such basis. Polarizations compatible with the deck action correspond to positive definite Hermitian matrices, with the product polarization as identity. Indeed every endomorphism on the geometric product is a matrix over $\mathcal O$, the product Rosati involution is conjugate transpose, and the Riemann form is positive precisely for a positive definite matrix. Start with the restricted polarization from $J$.

In the rational local homomorphism space choose a maximal Galois-stable integral lattice $L$ containing the starting lattice for this Hermitian form $h$. This is a finite problem inside the initial dual lattice. The change is realized by a deck isogeny over the ground field. One may take the unique global lattice with this completion and all other completions unchanged, tensor with $E_0$ and descend, or quotient by the corresponding stable finite torsion subgroup. The same rational form is integral at all primes and gives a polarization $P:C\to C^\vee$ on the new model, which we again call $C$.

The dual lattice satisfies
$$
                 L\subseteq L^\#\subseteq\lambda^{-1}L.
$$
Indeed if $s\ge2$ is least with $\lambda^s L^\#\subseteq L$, adjoining $\lambda^{s-1}L^\#$ gives a strictly larger stable integral lattice since $h(L^\#,L^\#)\subseteq\lambda^{-s}\mathcal O_3$. The induced pairing $\lambda h\bmod\lambda$ on $L^\#/L$ is perfect alternating and transforms by $\chi$. Thus this quotient has dimension zero or two. Any stable line would allow another enlargement by its inverse image. In the dimension-two case it is irreducible.

Consequently $P$ has either trivial three-primary kernel or a symplectic plane $T=C[P](3)\subset C[\lambda]=V$ with determinant $\chi$. Here the symplectic pairing is the polarization pairing into $\mu_3$ and is perfect on the primary kernel. Concretely the kernel is $(L^\#/L)\otimes_{\mathbf F_3}\chi$, as the Tate lattice of $E_0$ modulo $\lambda$ has character $\chi$ in the ordinary untwisted Tate-module convention. Equivalently it is the radical of $h\bmod\lambda$ inside $V=L/\lambda L$ by evaluation at a rational generator of $E_0[\lambda]$. These descriptions agree by multiplying by $\lambda$. If $T\ne0$, the quotient $V/T$ is an orthogonal line. If $T=0$, $V$ is orthogonal. These modules and the polarizations persist on twisting by $t$, with the first kernels unchanged.

Use the eight-dimensional module
$$
               U=M\oplus V,\qquad \Delta=\det U
$$
for the local indices of $J_t,C_t$. Throughout a quadratic character evaluated in parity expressions denotes its bit, with $-1$ contributing one. For the summands on a subgroup where $\chi=1$, semisimplified reduction modulo $\lambda$ is independent of the choice of lattice. To see this compare nested lattices and use the isomorphic composition factors of kernel and cokernel of multiplication by $\lambda$ on their finite quotient. In particular on dyadic inertia after cutting the action to a two-group,
$$
                     U|_I \simeq R|_I\oplus (V|_I)^{\oplus2},
          \qquad R=W[\lambda].
$$
One may take $R$ using the actual complementary subvariety in $J$. The restriction of $R$ to this inertia is self-dual, since $M$ and $V$ are self-dual there. This claim does not impose a nonsingular symmetric form on $R$ over the full group.

## 3. The parity defect and its elliptic comparison

For the rest of the argument $K$ is the global field to be chosen, with $\chi$ nontrivial by disjointness, and $K'=K(\mu_3)$. Write $A=C_t$, $B=A^\chi$, $\varphi=\lambda:B\to A$, $\bar\varphi=-\lambda:A\to B$. For any isogeny $f$ write $n_f$ for the three-exponent of its index on free global point lattices. Write $\tau_A,s_A$ for the three-exponents of rational torsion and of the Tate–Shafarevich group respectively. Greenberg–Wiles for $\varphi$ and $\varphi^\vee$ gives
$$
 \sum_v d_{K_v}(A)= n_\varphi-n_{\varphi^\vee}
  +\tau_A-\tau_B-\tau_{B^\vee}+\tau_{A^\vee}+s_B-s_A .
$$
Indeed the kernel dimensions on global torsion cancel those in Greenberg–Wiles. The images on the two primary Tate–Shafarevich groups have equal size by adjunction, and the groups for $A$ and $A^\vee$ have equal order by duality. Since $P_B\bar\varphi=\varphi^\vee P_A$ and the free indices of $\varphi,\bar\varphi$ sum to $\operatorname{rank} A(K)$,
$$
 \operatorname{rank} A(K)
 \equiv \sum_v d_{K_v}(A)+e(A)+e(B),\qquad
 e(A)=n_{P_A}+\tau_A+\tau_{A^\vee}+s_A
 \pmod2.
$$
The polarization Cassels–Tate pairing is alternating at three with radical $\Sha(A)[P_A](3)$ by perfect duality and antisymmetry (PP, index lemma). Thus $s_A$ agrees modulo two with the exponent of this radical, giving
$$
           e(A)=\dim\operatorname{Sel}_{P_A}(A/K)(3)-\dim T(K)
                  \pmod2.
$$
The same formula holds for $B,T\chi$. If $T=0$ these corrections vanish. Otherwise restriction to $K'$ and eigenspaces under its involution identify their sum with $\dim\operatorname{Sel}_{P_A}(A/K')(3)-\dim T(K')$ modulo two, including the local conditions by restriction and norm.

Choose an elliptic curve $E/K$ with $E[3]\simeq T$. Use the level-three construction in fano-hesse-level-three.md (§§1–2) with the local choices of §6 here. The pairing is identified up to sign, which suffices. For a place $w$ of $K'$ compare the $P_A$ primary and $[3]$ local Kummer images $L_C,L_E$ in $H^1(K'_w,T)$. They are maximal isotropic for the symmetric local Tate pairing by duality for isogenies. Put
$$
             d(L_C,L_E)=\dim L_C-\dim(L_C\cap L_E)\pmod2.
$$
Then
$$
 \boxed{\displaystyle
 \operatorname{rank} W_t(K)\equiv
     \sum_v(d_{K_v}(J_t)+d_{K_v}(C_t))
       +\sum_{w}\big([w(E/K'_w)]+d(L_C,L_E)\big)\pmod2 .}       \tag{1}
$$
The second sum is absent for $T=0$, and brackets take the bit of a root number.

For completeness take a finite set containing all places where the two conditions might differ and use unramified conditions elsewhere. The global localization image with these places relaxed is maximal isotropic by Poitou–Tate. Intersecting with either product of local conditions gives the corresponding Selmer dimension after subtracting the common strict group. In a split orthogonal space the parity of the codimension of intersection of two maximal isotropics is additive over triples. Indeed the determinant of any isometry taking one to another is the sign of this codimension, by swapping hyperbolic pairs in a common adapted basis and since the stabilizer has determinant one. This proves the comparison. The ordinary three-Selmer dimension minus rational three-torsion has the parity of the elliptic rank under finiteness by Cassels–Tate. Finally [T. and V. Dokchitser, *Root numbers and parity of ranks of elliptic curves*, Corollary 1.6](https://arxiv.org/pdf/0906.1815) gives this rank parity over the quadratic extension under finiteness of the two-primary group there. One can instead invoke their Theorem 1.2 under the indicated finiteness over the two-torsion field.

At places split in $K'/K$ the second sum has cancelling pairs, with both local conditions defined over $K$. The combined local index is even there by the argument in PP with total dimension eight. At a real place the combined index gives the bit of $\Delta$ at complex conjugation. The comparison when present contributes one since the complex root number is $-1$ and the local cohomology is zero.


## 4. Finite places away from three

At a nonsplit place $v\nmid3$ write $D=K_v$ and $D'=K'_w$. This extension is unramified quadratic. We use
$$
                   [w(E/D')]=a(E/D)\bmod2
$$
by [Česnavičius, Theorem 1.6](https://www.imo.universite-paris-saclay.fr/~kestutis.cesnavicius/constant-quadratic.pdf). There is no $E$ term if $T=0$.

Suppose first $T\ne0$ unramified. If $E$ has good reduction its local Kummer subgroup is unramified and its root bit is zero. Otherwise $E$ is multiplicative. Indeed the kernel of reduction modulo three on $\mathrm{GL}_2(\mathbf Z_3)$ is torsion-free, so finite inertia would force good reduction. For potentially multiplicative reduction the splitting character is unramified since a sign times a unipotent cannot reduce to the identity unless the sign is positive. Consequently $E$ is split multiplicative over $D'$. The Tate parameter has valuation divisible by three since $T$ is unramified. The distance of the elliptic Kummer subgroup from the unramified subgroup is one. In fact the Tate description identifies $E(D')/3$ with the multiplicative group modulo cubes and the parameter. Its Kummer residues span exactly one dimension, coming from the valuation coordinate with a uniformizer attaining the bound. This cancels the conductor bit one. Thus in (1) we can replace $L_E$ by the unramified subgroup and omit the root term, by additivity of distance. This also covers any new bad places of the auxiliary curve.

At good places of the original data with unramified scalar both local indices are zero and $L_C$ is unramified. At any other good place with scalar ramification, inertia fixes just the first kernel on the three-primary torsion of the twisted varieties and their duals, exactly as in PP. Thus
$$
 d_D(J_t)+d_D(C_t)
    \equiv \dim M^{g^2}+\dim V^{g^2},
$$
where $g$ is Frobenius over $D$. The $M$ term is odd by the Cayley transform argument of PP. If $T=0$ then $V$ is orthogonal and contributes one as well. Otherwise the determinant of $g$ on $T$ is $-1$, so either $T^{g^2}=0$ or $g^2$ is the identity there. In the former case $\dim V^{g^2}=1$ and the entire local $H^1(D',T)$ is zero.

In the latter case put $f=g^2$. On $V$ the map induced by $P$ has rank one and kernel $T$. Its image line has trivial $f$ action. The unramified part of $L_C$ has dimension
$$
               \dim P(V)^f-\dim P(V^f)=3-\dim V^f .
$$
Indeed primary points of the target are represented by torsion, hence by the first kernel of the dual fixed by $f$. An unramified connecting class means precisely that there is a preimage over the maximal unramified extension, again necessarily in the first kernel because the target point is torsion. Quotient by the image from the ground field. This proves the equality. The dimension of $L_C$ is two by duality and the local Euler characteristic, so distance to the unramified subgroup cancels the displayed index sum. No semisimplicity of $g$ on $M$ or $V$ was used.

At an initial finite place $q\ne3$ take the same odd-degree field $D/\mathbf Q_q$ as in PP, including all needed original second kernels for $J,C$ and the duals, and twist by a uniformizer. Let $I$ be the inertia image. Over a nonsplit such field the index parity is
$$
                    \dim U^I\pmod2 .
$$
Indeed the scalar on second kernels over an inertia subgroup is nontrivial even after raising a generator of its order-three quotient to a suitable power of two. Thus the actual torsion fixed by inertia is exactly the invariant part of the first kernel. The Frobenius signs give the parity of the full inertia invariants by semisimplicity, orthogonality on $M,V/T$ (or $V$) and the fact that $T^I$ is either zero or all of $T$ with Frobenius of determinant $-1$. This last alternative follows because inertia has two-power order and determinant one on $T$.

If $T$ is unramified the preceding comparison with the unramified subgroup now gives zero distance for $L_C$, since $P(V)^{G_{D'}}=P(V^{G_{D'}})$ by semisimplicity. The argument with inertia preimages uses $P(V)^{G_{D'}}$ because inertia invariants are exact as well. When $T$ is ramified the local cohomology vanishes. Then $E$ is potentially good with inertia acting faithfully modulo three. Potentially multiplicative reduction would allow an additional unipotent part, but in that case ramification on $T$ is by a nontrivial quadratic sign on inertia, and the conductor exponent is twice the exponent of that sign, so still even. The latter case follows either from the definition of conductor with monodromy or by twisting the Tate curve. For odd $q$ the potentially good case has tame inertia and conductor two. For $q=2$ only the Swan term can contribute, and then it equals the Swan conductor of the residual representation (wild inertia acts through a two-group independently of reduction).

For odd $q$, cyclic inertia gives $\dim U^I=[\Delta(\mathrm{rec}_D(-3))]$ by the determinant, since $T|_I$ is symplectic. In the dyadic case a separate argument in §7 will take care of the possible Swan term.

## 5. Local indices at three

Include in the choice of $D_0,H_0$ of PP the finite semilinear image on $L$, and $T$ when present. The tame ramification index $a$ is still $2,4$ or $8$, since a two-group acts faithfully on $L/\lambda L$ by the pro-three congruence kernel and a two-element of $\mathrm{GL}_3(\mathbf F_3)$ has order at most eight. As in PP enlarge the residue field by odd degree as needed, then take a totally ramified cubic $D/D_0$, $H=DH_0$, and $t$ a uniformizer of $D$.

On the Kummer filtration of PP the threefold contributes exactly its first kernel $V$ at valuation and at all type-two unit grades, with zero at type one. Indeed over $H$ this is the calculation for the product $E_{0,t}^3$. For descent the same assertion holds with the branch-coordinate action on $V$, since $E_0[\lambda]$ is rational, the equations are over $D$, and the semilinear coefficient action on the quotient by $\lambda$ acts by the ordinary residual matrices on $L/\lambda L$. The evaluation $x-x_i$ action is this same permutation action, as in PP. Thus the type-one rank for $J_t\oplus C_t$ is still one. For $T=0$ the PP argument applies literally to the even orthogonal module $U$. When $T\ne0$ it applies to the even orthogonal piece $M\oplus(V/T)$ since the action factors through a two-group and is semisimple. The additional $T$ valuation plus subtracted kernel contribution is even. In the ordinary case inertia has eigenvalues $1,-1$, and Frobenius fixing $\mu_3$ acts by equal signs. In the other case inertia has primitive eighth roots and neither sign occurs. By the type-two table of PP the unit contribution is odd for either $1,-1$ or either primitive pair $\{1,3\},\{5,7\}$ of exponents at $a=8$. This is exactly the bit of $\chi(\mathrm{rec}_D(-3))=-1$ in the determinant. Consequently
$$
             d_D(J_t)+d_D(C_t)=1+[\Delta(\mathrm{rec}_D(-3))].
$$

## 6. The comparison at three

Here $T\ne0$ and $D'=D(\mu_3)\subset H$. Use fano-hesse-level-three.md to choose the ordinary split or supersingular comparison over $D$ according to the inertia type, fixing orientation by the latter when necessary. In the supersingular case the possible twist by $\chi$ disappears over $D'$. In both cases $E$ has good reduction over $D'$, giving positive root number. We claim
$$
                      d(L_C,L_E)=1\pmod2.                     \tag{2}
$$

Use the weight filtration on $H^\times/H^{\times3}$ by valuation and unit depths $m\in[1,B]$ with $B=3e_H/2$, $e_H=v_H(3)$. Its nonzero grades are valuation, depths prime to three below $B$, and depth $B$ of dimension one. The last is the unramified line. Indeed for a uniformizer $\pi$ the cube law kills the lower depths divisible by three by extracting the leading term, and above $B$ by Hensel on $(1+\pi^{e_H/2}X)^3$. In depth $B$ the reduced equation for $X$ is a separable additive cubic with a split kernel of size three (from $\mu_3$). This leaves a one-dimensional cokernel and gives an unramified extension for its nonzero classes. The filtration is self-dual, pairing complementary depths by the Hilbert symbol. Vanishing for $m+n>B$ already follows from the Steinberg relation applied to $-u$ and to $-u(1+v)$ with $v_H(u)=m,v_H(v)=n$, since $1+u(1+v)$ and $1+u$ differ by a cube. Dimension and perfectness give the rest. Tensor with $T$ and take invariants for $\operatorname{Gal}(H/D')$. This is exact since it is a two-group and restriction of local duality multiplies by a unit.

Distances modulo two can be computed on the associated graded in this self-dual filtration. Here the middle grade is absent (either the midpoint is not integral or it is divisible by three). Explicitly take the maximal isotropic of strictly upper grades. The distance to it is the number of lower grades occupied counted with dimensions. By additivity over triples the mutual distance is the sum of those two numbers modulo two. Equivalently one can use the maximal isotropics in the graded split orthogonal space. This observation is important because the individual lifts inside a grade need not coincide.

Over $H$, Smith reduction of $P$ at three has entries $1,\lambda,\lambda$ up to units. Hence $L_C$ is $T$ tensored with the $\lambda$-Kummer subgroup of $E_{0,t}$ in multiplicative Kummer coordinates (using the fixed primitive cube root). Integral matrix operations over $\mathcal O_3$ act on pro-three completions and their primary connecting images, and changes among source first-kernel generators act by ordinary residual matrices. On $H/D'$ the cyclotomic character is trivial so that the tensor description descends. Thus there is a full $T$ at valuation and at all unit grades $m\equiv-2a\bmod3$ below $B$, and no other contributions.

**Ordinary case.** Over $D'$ the comparison torsion is the sum of the connected and étale lines with the same unramified sign $\delta_0$. Over $H$ the local comparison condition gives the full units on the connected line and just the unramified classes on the étale line. This follows by the split finite flat sequence from the explicit ordinary model (its rational point reduces to a generator of the étale quotient), finite-flat Kummer and vanishing of $H^1(\mathcal O_H,E)$ by Lang and smoothness. The valuation and full selected unit grades for $T$ descend in pairs of identical dimensions. The intersection in the associated graded on each selected unit grade is exactly the connected line. There are $e(D/\mathbf Q_3)$ such grades divisible by $a/2$, by counting $m\equiv -2a\bmod3$ and $m\equiv0\bmod a/2$ between $1$ and $B-1$. Each gives dimension the residue degree of $D$ by semilinear descent, even if $\delta_0$ is nontrivial. Their sum is odd, proving (2).

**Supersingular case.** Write $e=e(D/\mathbf Q_3)$, odd, so $e_H=8e$, $B=12e$. Over $D'$ we can use $E_s:y^2=x^3-x$. Its nonzero three-torsion points have formal parameter of valuation $e$ in $H$, since $3x^4-6x^2-1=0$ for the $x$-coordinate. The entire three-primary quotient is represented on the formal group since supersingular reduction has no geometric three-torsion points.

For any order-three subgroup $G\subset E_s[3]$ factor $[3]=\beta\alpha$ through $E_s/G$. These isogenies between good models reduce to purely inseparable degree-three maps. Indeed the quotient by the finite flat closure of $G$ is an abelian scheme, and the special three-torsion has no étale part. Thus in formal parameters each map has reduction of order three and a unit cubic coefficient. For $\alpha$ the nonzero kernel parameters have valuation $e$; for $\beta$ they have valuation $3e$. For the latter assertion factor $\alpha(z)$ into its three zero factors and a unit. For a three-torsion point outside $G$ its differences from all three kernel points have valuation $e$ by the group law, giving the assertion.

The projection to $T/G$ of the three-Kummer class of a point with parameter $x$ of valuation $n<9e$ is the connecting class of $\beta$. Each small root $y$ of $\beta(y)=x$ has valuation $n/3$ by the preceding factorization. In a ramified splitting extension of degree three, with normalized valuation $v$, a nontrivial automorphism $\gamma$ has
$$
         v(y)=n,\qquad v(\gamma y-y)=9e .
$$
This uses translation by a nonzero kernel point and the formal group law. The ramification break is thus at most $9e-n$, with equality when $3\nmid n$. In fact for a totally ramified cyclic cubic of break $b$, $v(\gamma y-y)\ge v(y)+b$, with equality for valuation prime to three, by expanding in a uniformizer. If $3\nmid n$ the extension is necessarily ramified. A cubic Kummer class at depth $m$ prime to three below $B$ has break $B-m$, by applying the same calculation to the cube root of $1+\pi^m u$ minus one, whose valuation in the extension is $m$ and whose difference from its conjugate has valuation $B$. The valuation classes have break $B$ by the same argument. These facts give lower depth $3e+n$ for the projected image, exact if $3\nmid n$. For $n\ge9e$ the equation rescales by the kernel depth to a separable additive cubic in the residue field (two nonzero kernel roots), so the class is unramified. In particular the image in $H^1(H,T)$ is supported in depths above $3e$.

By self-duality it contains all depths above $9e$. In every middle grade $3e<m<9e$ prime to three it has at least one copy of the residue field as an additive group, from $n=m-3e$ and the formal filtration. Indeed the next formal step has strictly higher depth and every parameter of exact depth $n$ gives a nonzero projected class. This already saturates its dimension $8e[\kappa_H:\mathbf F_3]+2$. The upper grades give $4e[\kappa_H:\mathbf F_3]+2$ and the $4e$ middle grades give the rest. Thus in each middle grade the formal quotient at $n$ maps isomorphically onto the graded image, equivariantly over $D'$. This argument does not require the image to be a line over the residue field.

The inertia order over $D'$ is four. Its characters on $T$ have exponents $1,3$ on a fundamental fourth root. Thus the ambient unit grades descend with one residue dimension for odd $m$ and zero for even $m$, and the valuation and top grades vanish. The middle comparison grade survives precisely when $4\mid n$, since the formal parameter of $E_s$ is over $D'$. By Galois descent each nonzero grade contributes the odd residue degree of $D$. The distance of the two graded spaces therefore has parity the cardinality of
$$
  \{\,m<9e: m>0,\ m\ {\rm odd},\ m\equiv2\bmod3,\
           (m<3e\ \text{or}\ m\not\equiv3e\bmod4)\,\}.
$$
Indeed these are exactly the selected $C$ grades omitted by the comparison. To count, $m\equiv5\bmod6$ and below $3e$ there are $(e-1)/2$ such integers. In the interval $(3e,9e)$ there are $e$, of the form $3e+2+6l$, $0\le l<e$. The omitted ones have $l$ even, hence number $(e+1)/2$. The sum is $e$, proving (2).

## 7. The dyadic switch

Take initially the odd-degree extension of $\mathbf Q_2$ in §4. This is tamely ramified. The Swan term of $T$, if present, is multiplied by the odd ramification index. We prove the same alternative as in PP using the combined bit from (1).

### 7.1. Even Swan term

Assume first that $T=0$ or its Swan term is even. Inertia on $T$ has no quaternion subgroup unless its wild inertia is $Q_8$. Indeed it lies in $\mathrm{SL}_2(\mathbf F_3)$ and the odd-order tame quotient acts on wild inertia. If wild inertia is cyclic then the whole inertia is abelian, as $\operatorname{Aut}(C_4)$ and $\operatorname{Aut}(C_2)$ have two-power order. In this case the Swan term stays even over every further extension. For nontrivial wild image the two-dimensional faithful wild action has no invariants until the last upper break, an integer by Hasse–Arf applied over an unramified field killing the residue action. Its Swan contribution is twice this break. If wild inertia is $Q_8$, the restriction of $R$ to inertia after the odd-degree extension is the faithful two-dimensional quaternionic representation. To see this, on the two-group consider its normal wild image, which here is the entire inertia. The irreducible module $T|_I$ has only alternating invariant forms, as the endomorphisms of the standard $Q_8$ module are scalars. Hence $M$ contains it an even number of times, necessarily twice, while $V$ contains it once. The decomposition in §2 proves the assertion on $R$. In particular $\Delta|_I=1$ and $\dim U^I$ is even in this case. The combined bit is then already $[\Delta(\mathrm{rec}_D(-3))]=0$, so there is no need to enlarge further here.

For all remaining cases take the two-dimensional representation $R$ on the whole decomposition group and its inertia image $I\subset\mathrm{GL}_2(\mathbf F_3)$. It is self-dual on inertia and $\Delta|_I=\det R|_I$. If there is a negative determinant element $x$ in $I$ whose cyclic subgroup is normalized by a lift of Frobenius, the argument of PP gives a totally ramified extension with inertia exactly this cyclic image on $R$, and then a further totally ramified quartic preserving it. Over the final field the parity is odd with a uniformizer twist. Otherwise $\Delta(\mathrm{rec}_D(-3))=1$. Here is the verification. We need only treat nontrivial determinant on inertia. An element of order eight on $R$ is impossible since its primitive eigenvalues $\alpha,\alpha^3$ do not form an inverse pair. Thus all negative elements are involutions and $I_+=I\cap\mathrm{SL}_2(\mathbf F_3)$ is cyclic of order at most four. Indeed a Sylow two subgroup of $\mathrm{SL}_2(\mathbf F_3)$ is quaternion of order eight, and an $I$ of order sixteen would contain a Singer cycle of order eight by Sylow conjugacy. Choose negative $x$, which inverts $I_+$ since every $xn$ is an involution. Write $\phi x\phi^{-1}=xn$ for a Frobenius lift. Then $n$ is not a square in $I_+$, since changing the lift by an element of $I_+$ changes $n$ by an arbitrary square. The character $\alpha$ trivial on $x$ and nontrivial on $I_+$ satisfies $\Delta|_I=\alpha\alpha^\phi$. By the transfer proof of Lemma prymdyadic:switch this implies the assertion. If the parity $\dim R^I$ is odd, use the further totally ramified quartic of PP to retain it. Otherwise the initial bit is as required.

### 7.2. Odd Swan term

Now suppose $T$ has odd Swan conductor over $\mathbf Q_2$. We prove there is a totally ramified extension of degree four on which its wild image is still $Q_8$ and its conductor is still odd. Composing with the initial odd extension retains these properties by tame base change. As shown in §7.1 the combined local index before adding the Swan bit is zero. Thus this field gives the desired sole odd switch in degree divisible by four.

Work before the odd-degree extension. The wild image on $T$ must be $Q_8$ by §7.1. Inertia is either $Q_8$ or $\mathrm{SL}_2(\mathbf F_3)$, the latter with tame quotient of order three. In both cases each nontrivial wild subgroup has no invariants and the Swan conductor equals twice the last upper jump $s$. Pass through the unramified part and then the tame quotient of degree $c=1,3$ in the finite Galois extension given by $T$. The quaternion extension left is totally ramified and has nonintegral last upper jump $cs$. By [Elder–Hooper, *On wild ramification in quaternion extensions*, Theorem 1.3, quoting Fontaine](https://www.numdam.org/item/10.5802/jtnb.576.pdf), its biquadratic quotient has just one break $b$ and the central lower break is $3b$. The same paper, §1.2, gives $b$ odd with $1\le b<2c$. Thus $cs=3b/2$ and
$$
                         s\in\{1/2,3/2,5/2\}.
$$
For $s<2$ take the successive fields obtained by adjoining $\sqrt 2$ and then $\sqrt[4]2$. The quadratic breaks are $2$ and $4$, respectively, both strictly larger than $s$, so the ramification filtration through this quotient is unchanged. Here and below this follows from the upper-numbering subgroup rule of Herbrand. Alternatively a quadratic character with jump greater than the last jump is nontrivial even on the kernel of the given quotient above that last jump, and the Herbrand change of variable is the identity below its own jump.

The remaining case has $c=3,b=5,s=5/2$. Over $D_1=\mathbf Q_2(\sqrt 2)$ the projective image still has last jump $5/3$, while the linear image has last jump $2s-2=3$ by the Herbrand formula for the quadratic extension of break two. The wild image is still $Q_8$, since it maps onto the projective four group and no proper subgroup does so. Let $P_0/D_1$ be the Galois extension given by the projective representation (the scalar kernel in the linear group is just the center of $Q_8$). Its ramification index is twelve and its upper change of variable is
$$
                \psi_{P_0/D_1}(u)=5+12(u-5/3)\quad(u\ge5/3).
$$
The scalar quadratic character on $G_{P_0}$ consequently has jump $21$. Take any quadratic character $\theta$ of $D_1$ of jump three, for instance that given by adjoining $\sqrt{1+\sqrt 2}$. The latter has this jump since subtracting one from the square root gives a uniformizer and the conjugate difference has valuation four. Its restriction to $G_{P_0}$ also has jump $21$.

These two quadratic characters on $G_{P_0}$ have identical leading term. Indeed by reciprocity the restrictions to $1+\mathfrak p_{P_0}^{21}$ are nonzero linear characters of the grade $21$ of the units. Both are invariant under $\operatorname{Gal}(P_0/D_1)$, the first by centrality. Any lift of arithmetic Frobenius acts on this grade by $u\mapsto c_0u^2$ with $c_0\ne0$, since $D_1$ has residue field $\mathbf F_2$. Its fixed space has dimension at most one over $\mathbf F_2$, hence the same is true on the dual. Thus the linear representation multiplied by $\theta$ has upper jump strictly less than three over $D_1$, with projective action unchanged.

After removing the unramified and tame part the biquadratic jump is still $5$. If $b_3$ is the central lower jump of the twisted representation, then $b_3\ge10$ by the commutator inclusion $[G_5,G_5]\subset G_{10}$. Also $b_3<21$ by strict reduction of the last jump, and $3\mid b_3$ because the tame quotient of order three acts trivially on the center but on the last lower grade by the $b_3$-rd power of the fundamental tame character. Finally $b_3$ is odd. The central extension over $P_0$ is quadratic and $2e(P_0)=48>21$, so the only possible even break, $2e(P_0)$, is excluded. Hence $b_3=15$, giving last upper jump
$$
                  5/3+(15-5)/12=5/2 .
$$
Pass to the quadratic extension defined by $\theta$. Its break is three, larger than $5/2$, so this jump is unchanged there. The twist now disappears, yielding the claimed quartic field for the original representation. This finishes the dyadic argument.

## 8. Assembly

Exactly as in PP, use either the sole dyadic switch with the remaining places filled by the degree-four direction and cyclotomic algebras, or use an odd-degree special field at each place with odd repetition, filling all remaining dimensions by those degree-four algebras. All special fields at finite places still have a line, and all the repetitions can be made divisible by the fixed power of three needed in basejoint.tex. The product formula gives odd combined parity in the nonswitch case. Indeed every special index at a place $q$ is $[\Delta(\mathrm{rec}_{\mathbf Q_q}(-3))]$ except that three adds one. If the comparison is present, it adds one at three and one at infinity, leaving the sum unchanged. All further good places contribute zero by §4. In the sole-switch case all contributions except the specified dyadic one vanish. The optional good negative prime changes $J_t$ by one and hence also $C_t$ by one. This proves the claim.
