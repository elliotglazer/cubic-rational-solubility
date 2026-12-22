# C17. Effective decision and the geometric exceptions

Audit of snapshot 8983a79, principally `paper/decision.tex`, `sections.tex`, `partition.tex`, `repeatedforms.tex`, `definitepair.tex` and `finiteness.tex`. No three-primary finiteness assertion, Hasse implication, uniform bound for endomorphism rings or Bombieri–Lang assertion is declared proved here.

## 1. What the affine reduction uses

The proposition `affine:decision` works with these two explicit premises.

* (E) For **each** elliptic curve over Q its three-primary Tate–Shafarevich group is finite.
* (W) Smooth cubic surfaces over Q with line group W or W⁺ and local points everywhere have a rational point.

Under these premises a decision procedure on smooth cubic surfaces over Q whose line group does not contain W⁺ suffices for every single polynomial over Q of total degree at most three. Conversely dehomogenization of the surfaces needs neither premise. The reduction uses no uniform bound for (E). Any additional fivefold finiteness, auxiliary two-primary finiteness etc. would enter in establishing surface implications, separately.

The following checks preserved those quantifiers.

* The radical quotient uses the trilinear polarization and retains the omitted linear form when it vanishes on the radical. A vertex entirely at infinity supplies no affine point. For a noncone geometrically integral cubic of dimension at least two, density from [Kollár, Theorem 2](https://arxiv.org/pdf/math/0005146) avoids that hyperplane. This also works for local points in the slicing argument.
* On a smooth plane cubic with Jacobian E, the flex torsor maps to the curve torsor up to sign. Naturality gives $I_r/K_3=3^{r-1}\mathrm{Sha}(E)[3^r]$ in the notation of the draft, so failure to reach the Kummer subgroup is eventually detected by finite descent under (E). If the first point is at infinity, the second search compares $I_r$ to the **image of all rational torsion** and runs affine enumeration in parallel. Equality implies rank zero at whatever stage it is detected. In rank zero it occurs eventually. Finiteness of the quotient $\mathrm{Sha}(E)[3]$ alone would not suffice. In fact a nonzero divisible three-subgroup survives every test.
* For a noncone singular threefold the reduction uses the precise exclusions in [Browning, Lemmas 3–4](https://arxiv.org/pdf/0808.0125) and the six-double-point arguments [Coray–Lewis–Shepherd-Barron–Swinnerton-Dyer, §3](https://api.pageplace.de/preview/DT0400.9783110285581_A19815788/preview-9783110285581_A19815788.pdf#page=89). At nine points one first checks rational singular points, then uses [Shepherd-Barron, Lemma 3.1, Proposition 3.2, Theorem 4.5 and Proposition 4.7](https://arxiv.org/pdf/1210.5178). The negative search by Azumaya algebras applies on the smooth projective blowup. A rational point downstairs suffices by density away from the nodes.
* In the slicing lemma $Z\subset\mathbf P^d$ has $\dim\operatorname{Sing}Z\le d-4$. A nonintegral hyperplane section has singular locus of dimension at least $d-3$. The smooth Gauss map therefore has fibre dimension at least $d-3$ there, bounding the bad image dimension by $(d-1)-(d-3)=2$. A general pencil avoids it. Properness in the parameter makes this simultaneous for all members at almost all primes. The open condition on the final section propagates through the open flag projections, so no effective prime threshold is required.
* In the plane lifting lemma the two normal quadrics on each plane of a general threefold section cut a finite complete intersection. This proves both absence of linear syzygies and injectivity of multiplication by a linear form missing that intersection. Proper incidence with zero tangent space on the general fibre becomes finite étale after shrinking in characteristic zero, justifying simultaneous formal lifts. Cancelling the first, second and third powers of the linear form forces successively $q_z\in\langle q_1,q_2\rangle$, $B(x,z,z)=0$ on its kernel and $F(z)=0$. The finitely many resulting divisors permit the incidence tests on one general five-space. A nine-plane grid gives six independent linear forms and n=6. Over the at-most-quadratic field stabilizing the bipartition a reducible cubic étale factor supplies norm zero. In the field case [Pollio–Rapinchuk, Proposition 13](https://arxiv.org/pdf/1203.0359) requires no further linear disjointness hypothesis for the two equal prime degrees. The final descent uses the line through a quadratic pair.

These checks concern the reduction and its inputs. They do not verify the entire separate proof proposed for (W).

### A weaker premise in higher dimensions

[Beauville, *Hyperplane sections of cubic threefolds*, Theorem, p. 2](https://arxiv.org/pdf/2501.07586) proves dominance of the hyperplane-section map to cubic-surface moduli for **every** smooth complex cubic threefold. Consequently the last cut in `conclusion:sections` can be required to belong to any fixed nonempty Zariski open of geometric moduli. Shrink by the finitely many conjugates if necessary. Its inverse image is dense open. The geometric line monodromy calculation in that lemma gives a regular W-cover, so Hilbert irreducibility with the same local approximations may also be applied after any fixed finite extension, requiring the specialized splitting field to be disjoint from that extension. Explicitly one uses the Galois closure of the constant extension and specializes the compositum with its full product group.

In particular it suffices for the smooth-threefold and higher-dimensional steps that the locally soluble but insoluble full-W surfaces have **nondense geometric moduli classes**. Even a fixed disjointness restriction can be included. A single counterexample threefold would force a Zariski dense set of such surface classes. This says nothing by itself about the four-variable surface step. With this weaker premise one must still supply its own decision for every full-W and W⁺ input left over. A countable union of proper closed loci need not be avoidable by the Hilbert cut.

## 2. Uniform recognition versus nonuniform decision

For smooth cubic surfaces write $X\sim_3 X'$ when they become isomorphic over a finite extension of Q of degree prime to three. This is a decidable equivalence relation. The isomorphism scheme is a finite scheme in PGL₄ because the cubic embedding is anticanonical and the action on the 27 lines is faithful. For example, an automorphism fixing all the lines descends on blowing down a six to an automorphism fixing a projective frame. Solve the finite scheme in projective matrix charts, and test its closed-point degrees. For transitivity fix a pro-three Sylow P of the absolute Galois group. An isomorphism of prime-to-three orbit size has a P-fixed conjugate by orbit counting, and every P-fixed isomorphism has prime-to-three orbit size. Now compose P-fixed representatives. By [Alexeev–Schreieder, Theorem 1.2](https://arxiv.org/pdf/2609.15930v3) equivalent surfaces have identical rational solubility.

On any decidable input class where **only the insoluble surfaces with nonempty Brauer–Manin set** belong to finitely many $\sim_3$-classes, a decision procedure exists. Fix one insoluble rational equation for each of these finitely many classes. Test against these, search for a rational point, and run the negative Brauer–Manin enumeration of [Poonen, §8.2.6](https://math.mit.edu/~poonen/papers/Qpoints.pdf#page=249). None of the negative branches can accept a soluble input, and at least one accepts every insoluble input. The same argument works for a promise oracle on that class. There is no need to recognize the exact exceptional locus, list all its twists, compute its threshold, know the entire Brauer group, or even have a finite list of **soluble** exceptions.

This is nonuniform existence. It produces no concrete program from an ineffective proof of finiteness alone. For example, to combine a nonuniform exceptional list with a recursive low-degree oracle, one must guarantee the oracle receives only valid inputs or use a total sound one-sided procedure. Running an arbitrary promise oracle on an unrecognized input and trusting a negative answer is invalid.

## 3. The automorphism bound at large gluing

Use the intrinsic minority factor W of dimension m, pure complement C and exponent $N=\exp(C\cap W)$ of `partition:minority` and `gfinite:large`. The letter W here denotes the abelian factor. Geometrically the principal polarization of the intermediate Jacobian J is indecomposable, as follows for example from the isolated triple point of its theta divisor. The minority line is the extra-coordinate direction for the cubic threefold $F(x)=z^3$.

**Lemma.** For $m\ge4$ the geometric automorphism group of X has order prime to three. For $m=3$ the same is true unless $N=3$ and the pure rank-two Eisenstein lattice has Gram matrix $\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$. For $m=2$ and $N>6$, an automorphism of order three forces a unique moving pure plane of that same Gram matrix. This plane, its perpendicular singleton in C and the unordered pair of norm-three axes of the plane descend to Q.

**Proof.** Normalize a projective order-three automorphism to a matrix $A^3=1$. Write $F(Ax)=cF(x)$. If $c\ne1$, every eigenspace $V_a$ lies in the cubic and smoothness on it requires $\dim V_{ca}\ge\dim V_a$, since all possibly nonzero derivatives are quadrics in that many directions. Equality all around would make four divisible by three. Thus $c=1$.

The lift $\operatorname{diag}(A,1)$ acts on the five tangent directions with the spectrum of $\det(A)\operatorname{diag}(A,1)$ by the degree-one Griffiths residue computation of `repeatedforms:finite` (using inverse actions throughout merely inverts all eigenvalues). The action on W is a deck power, since its order divides three in the field $\operatorname{End}^0_E(W)$ containing $E=\mathbf Q(\zeta)$. Its minority eigenvalue is $\det(A)$, hence each of its $m-1$ majority eigenvalues is $\det(A)^2$. Thus **A itself has eigenvalue $\det(A)$ with multiplicity at least $m-1$**. Multiplication of A by a cube root multiplies its determinant by the same scalar, so the following list is exhaustive up to this change and inversion.

| Spectrum of A | Multiplicity of its determinant | Implication |
|---|---:|---|
| $1,1,1,\zeta$ | 1 | $m\le2$ |
| $1,1,\zeta,\zeta$ | 0 | $m=1$ |
| $1,1,\zeta,\zeta^2$ | 2 | $m\le3$ |

In the first row with $m=2$, divide by the deck power on W. The adjusted action on C is a nonidentity scalar cube root. It fixes $C\cap W$, hence $\lambda=\zeta-\zeta^2$ kills this intersection and $N\mid3$.

In the last row the lifted automorphism B acts trivially on W. Put $U=\operatorname{im}(B-1)\subset C$. This pure plane has eigenvalues $\zeta,\zeta^2$ and polarized complement $\ker(B-1)^0$ in J. The kernel of its restricted polarization is its intersection with that complement. It is fixed by B and contained in $\ker((B-1)|_U)$, of order $|(1-\zeta)(1-\zeta^2)|^2=9$, killed by three. The polarization kernel has square order and cannot be trivial, since J is indecomposable. Thus its order is nine, the Hermitian determinant of U is three, and when $m=3$ we have $U=C,\ N=3$.

Here and below the pure lattices are integral Hermitian lattices on the powers of the equianharmonic elliptic curve. Purity of the deck type makes the complex period lattice a free Eisenstein module, giving those powers integrally. The polarization degree is the squared determinant. In a shortest-vector basis of U let the first norm be a. Its primitive first generator extends to a basis, and the off-diagonal entry can be reduced to modulus at most $a/\sqrt3$ by the Eisenstein covering radius. The determinant is at least $2a^2/3$. Norm one would split off a principal elliptic factor, so $a=2$. The off-diagonal squared norm is at most $4/3$, hence one, and the second norm is two. Scale to make the off-diagonal entry one.

For $m=2$, suppose U and another such plane differ. Their lattices in C supply two basis vectors of U and a third norm-two vector outside its span. The determinant of these three is at most $3\cdot2=6$ by orthogonal projection. A full-rank sublattice has determinant an integral multiple of that of C. Finally $N\mid\det H_C$ by the polarization type, or by the adjugate of its integral matrix. This contradicts $N>6$.

The norm-two directions of U are precisely $(1,0),(0,1),(1,-1)$ up to units. Its norm-three directions are $(1,\zeta),(1,\zeta^2)$, orthogonal and equal modulo $\lambda$. Indeed the norm is at least $|x|^2+|y|^2$. The projective isometry group acts faithfully on the three norm-two directions since three points determine a projectivity of a line. Its order-three subgroup acts trivially on the unordered pair of norm-three directions, so these are the two eigendirections of B. Uniqueness makes U, its complement in C, and the unordered pair Galois stable. This proves the lemma.

**Consequence.** Under exactly the two extra hypotheses of `gfinite:large` (finitely many geometric endomorphism-ring types of abelian fivefolds over Q and weak Bombieri–Lang over number fields in dimension two), the entire $m=3,\ N>\max(3,N_*(3))$ tail contributes only finitely many rational-solubility tests, with no condition on isotropy or arithmetic characters. A finite geometric list with $m=2,\ N>6$ has the same property away from the moving-plane case. The arguments for these consequences use no finiteness of Tate–Shafarevich groups. They do rely on geometric finiteness as a premise, separately from the automorphism lemma.

### Strengthening the affine equivalence

The premise (W) of §1 can be replaced by

* (Wf) Among everywhere locally soluble smooth cubic surfaces over Q with line group containing $W^+$, the insoluble ones occupy only finitely many **geometric** isomorphism classes.

The full equivalence of the two decision problems holds under (E) and (Wf), in the sense of existence of algorithms. In dimensions at least three use the strengthened cut of §1 to avoid this finite set. At the four-variable step, the action of $W^+$ on $M=R/3\Lambda$ is irreducible. Indeed in the notation of `definitepair:model` the rotation group V fixes exactly the line of z. Its conjugate by the root reflection in h fixes exactly the line of $z-h$. Both groups of order 27 belong to $W^+$, so every nonzero invariant subspace contains both fixed lines by orbit counting. It contains h, hence all of the middle space by applying V. This proves irreducibility. By the residual identification in `fano:residual`, a nonzero pure complement $C$ would give the nonzero proper invariant subspace $C[\lambda]$. Thus $m=5$. The preceding lemma and prime-to-three descent now show that **all** Q-forms of a bad geometric class are insoluble. Hardwire one equation per bad class, test geometric isomorphism on large-group inputs, and use the rational-point and local-obstruction searches on the rest.

The only use of a finite list in the proof at the four-variable step can equivalently be left as a finite list of insoluble equations as in §2. The proof does not extract those equations from (Wf). If a uniform oracle reduction with no such fixed constants is intended, retain (W) or supply the list as extra input. Nondensity alone only controls higher dimensions.

## 4. A canonical norm equation for the surviving twists

The uniqueness argument of §3 works already for $m=2,\ N>4$. If two moving planes differ, among the norm-two generators of the second choose one v outside the first and not orthogonal to it. This is possible by using $e,f,e-f$ for a norm-two basis with $\langle e,f\rangle=1$. If both e and f are outside and orthogonal to the first plane they would lie in a line. If exactly one lies inside, the difference supplies a nonorthogonal choice if necessary. The three-vector determinant now equals $6-b^*\operatorname{adj}(H_U)b$ for a nonzero Eisenstein pairing column b. The adjugate has minimum two since changing the sign of one coordinate recovers $H_U$. Thus $N\le4$, a contradiction.

For either $m=3$ or $m=2,\ N>4$, suppose $3\mid|\operatorname{Aut}(\bar X)|$. There is exactly one projective subgroup of order three. Indeed the adjusted lifts of all such elements act trivially on the orthogonal complement of the same U. On U their eigenlines are the unique norm-three pair, and the eigenvalues $\zeta,\zeta^2$ allow only one action up to inversion. The projectivized tangent representation recovers the projective matrix on the branch surface. Thus the two-dimensional fixed block and the unordered nontrivial eigenlines in the four branch coordinates descend over Q. Cyclic surfaces are excluded by the first row of §3.

**Normal form.** Apart from an immediately soluble case, every rational form of such a geometric class is
$$
  X_D\colon\quad N_{D/\mathbf Q}(u)+p z^3+z t^2+r t^3=0,
  \qquad t=-\tfrac13\operatorname{Tr}_{D/\mathbf Q}(u),
  \qquad (u,z)\in D\oplus\mathbf Q,
$$
where the two constants $p\ne0,r\in\mathbf Q$ are fixed by the **geometric** class and only the cubic étale algebra D varies. All these equations are geometrically isomorphic.

**Proof.** In the descended fixed block choose rational coordinates and in the two eigenlines choose geometric x,y. The equation has the form
$$
 x^3+y^3+3txy+G(z,t)=0
$$
after rescaling x,y. The coefficients of the two cubes are nonzero since otherwise the respective eigenpoint is singular. The cross term is nonzero since the cyclic case is excluded. Initially t is a geometric linear form in the fixed block. Galois permutes x,y with cube-root multipliers by the pure cube terms. Consequently $t^3$ is rational. Write $t=s t_0$ with $t_0$ rational and $s^3$ rational. Replace x,y by $x/s,y/s$, divide the equation by $s^3$ and rename $t_0$ as t. Then take any rational complementary coordinate z. Now Galois permutes x,y with mutually inverse cube-root multipliers. Hence the forms
$$
       X_i=\zeta^i x+\zeta^{-i}y-t,\qquad i=0,1,2,
$$
are Galois permuted. Their sum is $-3t$ and their product is $x^3+y^3+3txy-t^3$. Together with z they are coordinates. Descend the permuted triple as the components of an element of D. This gives the norm form with binary polynomial $H=G+t^3$.

If the coefficient of $z^3$ in H vanishes, the z-point is rational. Otherwise depress $H(z,1)$ by translating z, then scale z to make the linear coefficient one. This coefficient cannot vanish since z would split off as a single cube. Both changes are rational. For a geometric isomorphism between two such surfaces the unique order-three subgroup forces preservation of the two blocks and the unordered eigenpair. Thus the first two coordinates change by factors $a,b$ up to exchange, with $a^3=b^3$, and the mixed term forces $t\mapsto ct$, $abc=a^3=b^3=c^3$. The remaining coordinate maps to $dz+et$. The binary polynomials $H(z,1)$ therefore differ only by the affine substitution $z\mapsto(dz+e)/c$. Depression and the unit linear coefficient eliminate this freedom. This proves invariance of p,r. In normalized coordinates the remaining projectivities are exactly the six permutations of the $X_i$.

A split factor of D gives a rational point by taking a nonzero element of trace and norm zero in the complementary two-dimensional summand. A rational root of $G(z,1)=p z^3+z+r-1$ gives a point with x=y=0. For cubic fields $D,D'$ distinct up to isomorphism the equations are **not** $\sim_3$-equivalent. In fact an isomorphism over a prime-to-three extension would give a P-equivariant bijection of the three embeddings by the projectivity description. The joint image on both triples then has Sylow order three. Each Galois closure has group $C_3$ or $S_3$; the degree formula for their compositum forces an intersection of degree divisible by three. Neither group has a proper quotient of order divisible by three. The closures therefore agree and the cubic fields are isomorphic. Thus the finite-class argument of §2 cannot automatically dispose of this family.

### Two explicit exclusions

First, outside the finite set dividing 3, a denominator, the leading coefficient or the discriminant of G, every prime q totally ramified in the cubic field D must admit a root of G modulo q for local solubility. Normalize u integral over $\mathbf Z_q$ and z integral, not both divisible by q in their integral lattices. If u is a unit, its norm reduces to $\bar u^3$ and its trace to $3\bar u$ in the common residue field, giving $G(z,t)=0$ with $t\ne0$. If u is in the maximal ideal, then $t,z\in q\mathbf Z_q$ by reduction. The norm equation forces $v_q(Nu)\ge3$. Total ramification gives $v_D(u)=v_q(Nu)$ in integer normalization, so $u\in q\mathcal O_D$, a contradiction. Conversely a simple residue root lifts to a local point with x=y=0.

Second, write
$$
 H(z)=p z^3+z+r,\quad G(z)=H(z)-1,\quad
 \Delta=\operatorname{disc}H,\quad
 J_0(z)=H(z)+\Delta/(27p^2).
$$
Smoothness forces $G,H$ separable. For G use the line x=y=0. For H use the presentation $\prod X_i+H(z,t)$, where points with two $X_i=0$ give a singularity at a repeated root. Expansion gives $\operatorname{disc}J_0=-\operatorname{disc}H\operatorname{disc}G/(27p^2)$.

If $J_0$ has a rational root then **every locally soluble twist has a rational point**. To see this, number the roots $r_i$ of H. In addition to the nine lines $X_i=0,\ z=r_j t$, the other eighteen are
$$
 X_i=c_{\pi(i)}(w)(z-r_{\pi(i)}t),\qquad
 c_j(w)=\frac{3(r_j-w)}{\prod_{k\ne j}(r_j-r_k)}
$$
for $\pi\in S_3$ and w a root of $J_0$. As in the direct identity of `negative:interface`, Lagrange interpolation gives $\sum c_j=0,\ \sum r_j c_j=3,\ \prod c_j=-p$. These are distinct lines since none of the $c_j$ vanish and the linear forms in the independent coordinates z,t recover each root assignment and w. Thus the splitting field is exactly the compositum of the splitting fields of D, H and $J_0$. Galois permutations on the first grid recover the first two triples and the remaining lines recover the third.

Pass to the field of a Sylow three-subgroup of this compositum. It fixes the $J_0$-roots and preserves the parity of $\pi$. Take the three even permutations at one root w and the three odd permutations at a different root $w'$. Within a triple, intersection would force all three $X_i$ equal, as the relative permutation is a three-cycle. Equivalently the three values $c_j(w)(z-r_j t)$ are all $-t$. Then the quadratic polynomial
$$
    3(T-w)(z-Tt)+t(3T^2+1/p)
$$
vanishes at all three $r_j$. Its linear and constant coefficients give $z=-wt$ and $t(3w^2+1/p)=0$, impossible by separability of $J_0$. Across triples the relative permutation fixes a unique j. Equality at that coordinate forces $z=r_jt$. For the other two indices k,l one has $c_k(w)(r_j-r_k)=-3(r_k-w)/(r_k-r_l)$, so equality across the transposition forces $w+w'=r_k+r_l=-r_j$. The third root of $J_0$ would be $r_j$, impossible since $J_0-H\ne0$. This proves the six lines are skew. Contracting them gives a form of the projective plane with local points, which splits by Brauer–Hasse–Noether. Lift a point away from the centres and descend solubility by Alexeev–Schreieder.

In summary the surviving fixed-parameter families require G and $J_0$ irreducible over Q and D a cubic field meeting the explicit ramification test. These are necessary tests, with no claim of sufficiency.

## 5. Arithmetic of a fixed pair p,r

Let L be the Galois compositum of the splitting fields of H and $J_0$, together with $\mathbf Q(\zeta)$. If a cubic field D is contained in L it belongs to an effectively finite list. Otherwise $\operatorname{Gal}(\overline{\mathbf Q}/L)$ acts transitively on the three D-embeddings and its image contains a three-cycle. A positive Sylow therefore realizes a **pure D-rotation**, acting trivially on the other two triples. This is exactly a geometric order-three automorphism on the 27 lines by the formulas of §4. The whole Sylow on the lines is a subgroup of the product of the three cyclic permutation groups, so is elementary abelian. Its action on all lines is explicit.

Put $\delta_D=\operatorname{sgn}(D)$, the sign character of the permutation of the three embeddings. The character permuting the two pure eigenaxes is $\epsilon=\chi\delta_D$. Indeed those axes are the two nontrivial Fourier directions on the permuted triple, conjugation of the cube roots contributing $\chi$. Also
$$
             \det U[\lambda]=\delta_D.
$$
Here is a verification independent of a sign choice on the reference elliptic curve. The three reflections in transpositions of the D-coordinates preserve the original polynomial, fix the extra coordinate and generate $S_3$. Their projective action on the two-dimensional standard block is faithful. By the tangent representation it induces the same projective action on U. It permutes the three norm-two directions of U faithfully, as they are three distinct points of a projective line. This identifies the $S_3$-set of directions with the set of three transpositions by sending a direction to its stabilizing involution. This bijection is Galois equivariant, since both the correspondence to U and conjugation of the automorphisms are equivariant. A transposition is identified with its omitted D-embedding. The norm-two directions reduce to three distinct lines of $U[\lambda]$, with the fourth line fixed. In $\operatorname{PGL}_2(\mathbf F_3)$ the sign on the four projective lines equals the determinant character, as seen on transvections and $\operatorname{diag}(1,-1)$. This proves the formula.

On the positive pro-three Sylow the two pure eigencharacters are distinct. For $m=2$ the singleton character is distinct from both as well. To verify the assertion even with choices of cubic scalar, compare with the rational split-D model. The isomorphism of the geometric surfaces is given by ordering the components of u, with a lift fixing z and the extra coordinate of the threefold. Its cocycle is just the permutation action on D. Enlarge L once and for all to trivialize also the finite pure Hom action of the split-D model. Exclude again the finitely many D contained in this enlarged L. On a pure D-rotation over L the action on the plane has eigenvalues $\zeta,\zeta^2$ and on the singleton it is one. Multiplying all three by the same scalar preserves the distinction.

The following further reductions are **conditional on the arithmetic propositions cited, with all their finiteness and interpolation hypotheses**. They apply after ruling out Brauer–Manin obstruction. They are separate from the geometric reductions of §§3–4.

* For $m=3$, a sign $\delta_D=\chi$ makes both axes rational. If $\delta_D\notin\{1,\chi\}$, the positive group interchanges the two axes, with noncyclic projective image because it also contains the order-three rotation. The separated argument of `partition:three` and `definitepair:separate` applies in both cases. Only cyclic cubic D remains here.
* For $m=2,\ \delta_D=\chi$, the three axes descend individually to Q, so `cmaxes:qcases` applies. For $\delta_D\notin\{1,\chi\}$ the positive plane is irreducible since an element interchanges the two distinct Sylow character axes. This is the setting of `cmaxes:inert`. Its determinant hypothesis holds whenever the quadratic sign of D ramifies at a prime $q\equiv2\bmod3$.
* In that last setting a prime $q\equiv2\bmod3$ totally ramified in D and unramified in L gives the other operation, `cmaxes:rotation` (a). Indeed three-inertia acts through a pure D-rotation on the three triples and the two eigencharacters have nonzero ratio reading. On M this permutation s has fixed space $U[\lambda]^\perp$. To see equality, the complement of U in J has dimension three and is fixed by the geometric rotation. The order-three element s has no fixed lines in either the grid or the other eighteen. By `definitepair:sylow` and `definitepair:rotations` this excludes support one, and the other two possibilities both have a three-dimensional fixed space. Its radical is thus the unique radical line of $U[\lambda]$, as that space has rank one. Both norm-three axes give a stable primitive Tate lift of this line for a positive three-generator. This verifies the extra local hypothesis in `cmaxes:cyclic` (iii), including the case in which the inertia lift to the second kernel has larger order.

These leave infinitely many possible arithmetic parameters even with H fixed. Unconditionally, quadratic descent lets one pass to a cyclic cubic field over the quadratic field of $\delta_D$ when D is non-Galois. These quadratic base fields may vary. A procedure only for cyclic cubics over Q would be insufficient for this step.

### Checks

`python3 checks.py` verified the 81 ordered spectral labels, the norm-two and norm-three directions, 16,308 finite-field instances of the discriminant identity, and all 52,326 graph intersections in 342 split line configurations, including 2,052 skew sixes. These are checks on the algebra, not evidence about rational points on the unfixed families.

## 6. Effective recognition of the intrinsic stratum

For **an individual equation** one can compute m and N without any uniform moduli bound or Tate–Shafarevich assumption.

1. Compute the Fano surface S of $F=z^3$ in the Grassmannian and choose a basepoint over a finite extension, for instance a branch line. Enumerate smooth projective connected abelian fivefolds A with explicit group laws over number fields and pointed morphisms $a:S\to A$. One can use finite affine charts with polynomial equations and rational formulas on opens, checking the defining axioms, coverage and compatibility by elimination. Require the reduced image $D=a(S)-a(S)$ to be a divisor with $D+D=A$, and the degree of the intersection of five general translates of D to be $5!$. The latter is a finite algebraic test over the function field of the translation parameters. Generic intersections are proper by the dimension theorem for translation on a group, or directly by counting dimensions in the incidence with five independent translation parameters.
2. This recognizes the actual Albanese up to pointed isomorphism. By the Albanese property a factors through $f:J\to A$. The sum condition makes f an isogeny. Write $d=\deg f$. The inverse image of D is the union of the d translates of the difference theta divisor $\Theta$ by $\ker f$. They are distinct since $\Theta$ defines a principal polarization, and reduced since f is étale. Consequently $d D^5=(f^*D)^5=d^5\Theta^5$. The required $D^5=\Theta^5=5!$ forces $d=1$. Existence and hence termination follow from the [Clemens–Griffiths](https://publications.ias.edu/sites/default/files/intermediatejacobian.pdf) difference formula as in `mastergeo.tex`. Recover the deck endomorphism by the identity $\sigma_A a(s)=a(\sigma_S s)-a(\sigma_S s_0)$, for example by enumerating morphisms. No prior equations for the intermediate Jacobian are needed.
3. Pass to a number field containing all of $A[3]$. Every geometric endomorphism is defined there. Indeed the Galois image on the geometric endomorphism lattice is finite and acts trivially modulo three, since an endomorphism killing $A[3]$ factors through multiplication by three. The principal congruence subgroup at three is torsion-free. Use the unconditional endomorphism computation of [Alpöge–Lawrence, Algorithm 7.6 and Theorem 7.7](https://arxiv.org/pdf/2408.11653#page=22) over this field. For clarity, one can obtain rational rank by simultaneous enumeration of endomorphisms and upper bounds from commutation on $A[3^n]$. The eventual mod-three reductions of the commutants coincide with the reduction of the integral commutant by compactness, and Faltings identifies the latter with the completed endomorphism lattice. Rational independence of enumerated maps is decidable by derivatives. Saturate any resulting full-rank order by the trace discriminant bound and the criterion for division by n on $A[n]$.
4. Compute the central primitive idempotents of the rational algebra commuting with $\sigma_A$. This is linear algebra and factorization in its finite étale centre. By `partition:minority` the commutant is a product of the field on W and, when C is present, a full matrix algebra over the Eisenstein field on C. There are no deck-linear cross maps. The unique central primitive idempotent acting as one on the multiplicity-one tangent line is $e_W$; the rank of its derivative is m. The least positive integer n making $n(1-e_W)$ integral in the geometric endomorphism lattice is N. Indeed on $C\times W$ the map $(x,y)\mapsto nx$ factors through J precisely when n kills the antidiagonal subgroup $C\cap W$. This works even where absolute deck-forgetting Hom groups need separate care.

For a fixed recognized rational surface of §4 the constants and D can also be recovered by finite computation. Solve for its finite automorphism group, take the unique order-three subgroup, split the indicated linear spaces, perform the normalizations and descend the permuted triple. Alternatively enumerate rational cubic étale algebras and $p,r\in\mathbf Q$ and test rational isomorphism by the finite isomorphism scheme. If the $z^3$ coefficient vanishes the rational z-point is already known, and can be detected by the same coordinates or parallel search. None of this computes the whole exceptional list.

## 7. The precise elliptic obstruction

**Equivalence without (E).** Deciding affine plane cubics over Q is equivalent to computing the ranks of all elliptic curves over Q.

* Given rank, enumerate the Kummer classes of rational points until their span has dimension $\operatorname{rank}E(\mathbf Q)+\dim_{\mathbf F_3}E(\mathbf Q)[3]$. Mordell–Weil assures termination and equality with $K_3$. Compare with the flex cocycle. If the projective answer is positive and rank is positive, density on the curve suffices. In rank zero find one point by enumeration and check all translates by rational torsion against the omitted line. The reducible, singular and lower-degree exceptions are elementary as in §1.
* Conversely compute $\operatorname{Sel}_3(E)$ by [finite descent](https://math.mit.edu/~poonen/f01/weakmw.pdf). Each element twists the embedding by $|3O|$ by its cocycle of translations in $E[3]$, which act projectively because they preserve the linear system. The resulting genus-one curve C is embedded in a Brauer–Severi plane. At every completion the curve has a point since the class is Selmer, so its ambient plane splits locally. By Brauer–Hasse–Noether this plane splits globally. The construction is effective, even by enumerating projective linear changes over a splitting field trivializing the projective cocycle. See also [Cremona–Fisher–O'Neil–Simon–Stoll, *Explicit n-descent I*](https://mathe2.uni-bayreuth.de/stoll/papers/paperI-01-03-06.pdf). A rational point on the resulting ternary cubic is equivalent to membership in $K_3$. Test its three affine charts by the oracle. Counting the successful Selmer elements recovers the rank by the first formula.

**Weaker sufficient hypothesis.** It suffices that for each rational elliptic curve, except possibly finitely many Q-isomorphism classes, **some prime** $\ell$, allowed to depend on the curve and not supplied to the algorithm, has finite $\ell$-primary Tate–Shafarevich group. Interleave finite descent over all $(\ell,r)$ and enumeration of rational points. For each $\ell$ the span of found Kummer classes lies between zero and the full Kummer image, itself contained in
$$
     I_{\ell,r}=[\ell^{r-1}]\operatorname{Sel}_{\ell^r}(E).
$$
Equality of the found span with $I_{\ell,r}$ certifies the rank, subtracting the known $\ell$-torsion dimension. A good prime ensures eventual equality, without recognizing which prime is good. The finitely many exceptional equations and their ranks may be hardwired nonuniformly and recognized by Weierstrass isomorphism. This argument needs no finiteness statement for every prime of each curve.

## 8. Combined quantifiers and remaining gap

Fix an integer $B\ge4$ for which the geometric classes with $m=2,3,\ N>B$ are finite. This is an explicit premise, for instance the output claimed in `gfinite:large` under its two hypotheses after increasing the bound. Assume (Wf). Then decidability of all single affine cubics over Q is equivalent, as an existence assertion, to the following three requirements together.

1. One algorithm computes ranks of rational elliptic curves.
2. One algorithm decides smooth cubic surfaces over Q with line group not containing $W^+$, omitting only the cases $m\in\{2,3\}, N>B$. This includes m=1 and all other dimensions of the minority factor outside the omitted range.
3. For each fixed pair $p,r\in\mathbf Q$ whose smooth norm form of §4 has $m=2,\ N>B$, with G and $J_0$ both irreducible, there exists a decision algorithm in the variable cubic field D. It suffices to promise the total-ramification test of §4. The algorithm for each fixed pair may depend on that pair.

Necessity follows from §7 and the chart tests. For sufficiency use §§1–3 and §7. Apply §6 before using the promise in item 2. Among the omitted cases, $m=3$ and all $m=2$ cases with automorphism order prime to three yield finitely many tests up to $\sim_3$. The remaining geometric list yields only finitely many fixed coefficients in item 3 by §4. Tests of geometric isomorphism or direct normalization route each input correctly. In particular no uniformity in p,r is needed in item 3. The bound B is fixed before the low-range algorithm is invoked. The conclusion has not supplied the missing algorithms in items 2 or 3. In (Wf), item 1 and geometric finiteness one may retain the stronger original assumptions whenever available.

## 9. A discriminant restriction on the unsolved norm families

This restriction is independent of the parity constructions. Assume $m=2,N>4$ and the surviving case of §§4–5 with $J_0$ irreducible, and D a cubic field not contained in the compositum of the splitting fields of H and $J_0$. Write $\delta_H,\delta_G,\delta_J$ for the three discriminant signs. Denote the pure singleton by $C_0$, with primitive Eisenstein generator $w_0$ of norm n.

**Claim.** If $X_D$ has local points everywhere but no rational point, then $3\mid n$ and at least one of
$$
               \delta_H,\quad\delta_G,\quad\delta_J
$$
is the cyclotomic sign $\chi$. If the singleton reduction differs from the common first kernel of the pair, H and $J_0$ have identical splitting fields and $\delta_G=\chi$. If the reductions coincide, put $b=n/3\bmod3$. Then
$$
\begin{array}{c|c}
 b &\text{necessary sign condition}\\ \hline
 0 &\delta_H=\chi\\
 -1 &\delta_J=\chi\\
 1 &\delta_H=\delta_G=\delta_J=\chi.
\end{array}
$$
In every case $N=n$.

**Proof.** Consider *all* formal permutations on the three triples in §4, independently of their joint Galois image. They preserve incidence on the 27 lines. For clarity a grid line meets another precisely in the same row or column, and meets a graph exactly for the root assignment specified by its two indices. Of the graph lines with the same w two meet for relative permutation a transposition, since only one independent linear equality remains. They are skew for a three-cycle by §4. For different w and equal permutation they are skew since all $z=r_it$ would be required, and for relative permutation a transposition they are skew by §4. The other four graphs all meet the given graph since every line meets ten others. Thus the product of the three permutation groups embeds in the incidence group W. In particular its group of rotations of order 27 is a conjugate of V by `definitepair:sylow`. None of this requires that all three splitting fields be independent.

Number the three independent rotations as D, H and $J_0$. Nonzero elements fixing nine lines are exactly those on the $J_0$-axis or the two axes $D\pm H$, by direct inspection of the grid and graphs. These are exactly the three support-one axes in V. After signs and an ordering the rotation vectors of the three triples themselves are
$$
       d=(1,1,0),\qquad h'=(1,-1,0),\qquad j=(0,0,1).
$$
The actual Sylow S contains d and at least one further independent rotation because $J_0$ is irreducible. Here an element of S is a rotation in this marking. Every Galois element normalizes the formal V. If $\alpha$ is its sign on Z, its action on the middle quotient $Z^\perp/Z$ has eigenlines d, $h'$, j with signs
$$
          \alpha\delta_D,\quad \alpha\delta_H,\quad\alpha\delta_J
$$
respectively. Indeed conjugation on the three rotations is by their permutation signs, and applying the conjugated rotation to a vector dual to Z introduces the common $\alpha$ by the rotation formula.

For the two norm-three axes choose primitive $w_+,w_-$ with reductions z. To check this marking, the geometric d-rotation is induced by B on the Jacobian and $(B-1)J=U$. Its image on M has dimension two, hence $U[\lambda]=\operatorname{im}(r_d-1)=\langle z,d\rangle$. Its radical is Z. The two generators reduce to its radical by the norm-three computation of §3. Their divided difference $(w_+-w_-)/\lambda$ reduces to the direction d modulo Z, by the explicit basis $(1,\zeta),(1,\zeta^2)$ and the equality of their reductions. This also fixes the common normalization of the Hermitian reduction on the middle quotient as dot product: the divided difference has norm two and $d\cdot d=2$.

The singleton is defined over Q. If its norm is prime to three, `axis:point` applies directly. Thus $3\mid n$, and the nonzero reduction $\bar w_0$ is isotropic and fixed by S. If outside Z, it must project to a nonzero isotropic vector perpendicular to the rotation vectors of S. In fact all fixed vectors lie in $Z^\perp$ by the rotation formula. The perpendicular of d in the middle quotient is spanned by $h'$ and j, and its isotropic lines are $\langle h'\pm j\rangle$. Thus the H- and $J_0$-readings on S are nonzero proportional characters. The two splitting fields agree by the degree argument in §4 for cubic fields. The discriminant identity $\delta_J=\chi\delta_H\delta_G$ then gives $\delta_G=\chi$.

Suppose now that the singleton generator also reduces to z, after adjustment by a unit. Throughout, use the natural saturated Eisenstein Tate lattices of the geometric abelian subvarieties. Equivalently one can compute on the pure integral Hom lattice tensored with the Tate lattice of the reference equianharmonic elliptic curve. The three-dimensional $D_C=C[\lambda]$ lies in $Z^\perp$. Otherwise rotation differences of a vector outside $Z^\perp$ would span at least two middle directions since S has rank at least two. But $D_C\cap Z^\perp$ would have dimension two and already contain Z.

Consider the integral vectors
$$
 s=(w_++w_- -2w_0)/\lambda,\qquad d'=(w_+-w_-)/\lambda .
$$
The projection of s to the middle quotient is nonzero. Otherwise s reduces to a multiple of z. Adjust $w_0$ by a power of $\zeta$ to kill this multiple. Then $s/\lambda$ is integral in C, but its pairing with $w_+$ is a unit since $H(w_+,w_+)=3$ and $\lambda^2=-3$, contradicting $D_C\subset Z^\perp$. Also $s\perp d'$ and $H(s,s)=2+4n/3$. Thus the projection of s is a nonzero vector in the $h',j$ plane of dot square $2+b$. It lies on the $h'$ axis for $b=0$, on j for $b=-1$, and on one of the two isotropic lines for $b=1$.

On the other hand, this projected vector transforms by the sign $\alpha\chi$. In fact the three generators are Galois permuted up to units with the singleton distinguished, all units agreeing modulo $\lambda$ since their three reductions are z. The common scalar from the reference elliptic Tate generator has the same effect on all three. After division by $\lambda$, the differences from a common coefficient contribute only to Z, and semilinearity on $\lambda$ contributes $\chi$. Comparing with the three middle signs proves the table.

Finally $w_0,s,d'$ give a basis locally at three by independence on reduction. Away from three U and the singleton split integrally since their intersection is killed by three and the two norm-three axes have index three in U. Consequently the Hermitian determinant of C is n, either by the basis change or by the index nine of the sum of the three axes. At three the reduction has rank two except when $b=1$, in which case it has rank one. In the rank-two case there is just one nonunit elementary divisor. In the rank-one case $v_3(n)=1$, so the remaining two elementary lengths are both one and give $\mathcal O/(\lambda)\oplus\mathcal O/(\lambda)$, of exponent three. Thus in all three common-reduction cases $N=n$. Away from three the entire discriminant comes from the singleton of norm n. In the different-reduction case $U\cap C_0=0$, so the polarization is the product with exponent $\operatorname{lcm}(3,n)=n$ as well.
