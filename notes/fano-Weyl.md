# The Fano method at the actual line and cyclotomic group

Research note, 21 December 2026. This concerns the construction of [fano-ambient.md](fano-ambient.md). The companion computation is [fano-Weyl.mjs](fano-Weyl.mjs). In particular the positive result in §§1–3 is independent of the calculation. All dimension counts are over $\mathbf F_3$.

## 1. Criterion and conclusion

Write $W=W(E_6)$, $W^+=\ker\det$, $G$ for the image on the lines, $\chi$ for the mod-three cyclotomic sign, and $\Gamma\subset W\times\{\pm1\}$ for the joint image. In this note the five-space is
$$
 M=R_X/3\Lambda_X,\qquad \eta(g)=(g-1)\ell\bmod3\Lambda_X,
$$
where $\ell$ is a projected line. Use the positive root form on $M$, changing its sign if necessary. The line action preserves it, and the pairing identifies $M\chi$ with the Tate dual. Use $S_0$ for the Selmer group with kernel $M$ and $S_1$ for the opposite with kernel $M\chi$ on the twist under consideration. In particular $S_0$ comes from $\lambda:J_t\to J_t^\chi$. The marked condition is $\eta\in S_0$. The group on lines and the two residual modules do not change under cubic twisting.

**Claim.** Suppose $G$ contains $W^+$ and $\chi$ is nontrivial. Given an initial marked twist, one can reach
$$
                     S_0=\langle\eta\rangle,\qquad S_1=0
$$
using only good primes. All the new primes may be required to fix a line, and all preassigned old local cube classes may be preserved. This conclusion holds for each of the three possible joint groups. No assumption that the initial twist is unramified outside the bad reduction of $X$ is needed.

Assume the three-primary Tate–Shafarevich groups are finite. The two opposing maps have composite $-3$ and are negative adjoints. Put $A=\Sha(J_t)[3^\infty]$, $B=\Sha(J_t^\chi)[3^\infty]$. Since $B\to A$ is injective, its adjoint $A\to B$ is surjective by perfect duality. Thus
$$
                   |A|/|B|=|\ker(A\to B)|\le3 .
$$
Both orders are squares by the nonsingular alternating pairings at three arising from the principal polarizations. Consequently $\ker(A\to B)=0$, which already gives the required global Kummer membership of $\eta$. In fact both maps are now isomorphisms and the composite is multiplication by $-3$, so both groups vanish. The construction and descent of fano-ambient §§1–5 then give the point on $X$ under their hypotheses.

## 2. Irreducibility, inflations and Frobenius

The six simple root images span $M$, with exactly one relation modulo three. Number the diagram by the central vertex, its short arm and two longer arms of length two. Solving the Cartan matrix modulo three shows that the radical vector has support precisely the four vertices on the two longer arms. In particular any three distinct simple roots are independent on $M$. The usual reflection argument proves $W$-irreducibility. A nonzero invariant subspace has a vector pairing nontrivially with some root, so contains it by subtracting a reflection, and then contains all roots by adjacency. The restriction to $W^+$ is irreducible too. Otherwise a proper nonzero subspace and its translate by one reflection have $W$-stable sum and intersection, thus give a direct sum decomposition into equal dimensions, impossible in dimension five. The same statements hold upon twisting by a character.

For completeness,
$$
 H^1(W,M)=\mathbf F_3\eta,\qquad H^1(W,M\det)=0 .
$$
A cocycle in the first space is specified by one multiple of each of six simple roots at the corresponding reflections. Coboundaries have dimension five. The marked class is nonzero on the scalar $z$ of [Weyl-prime-to-three.md](Weyl-prime-to-three.md). Indeed use the basis $h=(e_1+e_2+e_3)/\lambda_d,e_1,e_2,e_3,e=\lambda_d e_1$ and $\ell=(e_1-e_2)/\lambda_d$. Then $(z-1)M=\langle e_1+e_2+e_3,e\rangle$ while $(z-1)\ell$ is a nonzero multiple of $e_1-e_2$ modulo that image. This proves the first assertion.

For the second assertion, a cocycle $f$ has $f(s_i)\in\alpha_i^\perp$ for each simple reflection, because the twisted action is $-s_i$. The affine lines
$$
                 D_i=f(s_i)/2+\mathbf F_3\alpha_i
$$
are exactly the choices of $u$ with $f(s_i)=(1+s_i)u$. For commuting reflections, the cocycle relation $(1+s_j)f(s_i)=(1+s_i)f(s_j)$ implies $D_i\cap D_j\ne\varnothing$, by projecting to the simultaneous orthogonal complement. Three pairwise meeting lines with linearly independent directions are concurrent. Apply this first to the three terminal vertices. Each remaining vertex commutes with two of those three terminals, so every line contains the same point, proving the coboundary assertion.

By Shapiro for the two cosets, $H^1(W^+,M)=\mathbf F_3\eta$. If the sign is independent, the central factor of order two acts by minus on the opposite module, eliminating all its cohomology; on $M$ the cohomology is unchanged. Otherwise the only available negative character is $\det$ on $W$, since the simple reflections are conjugate, generate $W$, and $W^+$ has no quotient of order two (it is generated by products of adjacent simple reflections). Thus in every case
$$
 H^1(\Gamma,M)=\mathbf F_3\eta,\qquad H^1(\Gamma,M\chi)=0.
$$

Take a Coxeter element $g$ of an $A_4$ subdiagram. It has order five, acts without fixed vectors on that nondegenerate four-space (determinant five), and fixes the perpendicular line. Hence its width on both modules is one and it lies in $W^+$. It fixes a geometric line since $27\not\equiv0\pmod5$. At $(g,+)$ the unramified evaluation of $\eta$ is zero.

For any $c_0\in S_0\setminus\langle\eta\rangle$ and $0\ne c_1\in S_1$, their restrictions to the joint kernel are nonzero homomorphisms by the inflation calculation, and both are surjective by irreducibility. So there is a Frobenius of joint type $(g,+)$ on which both project nontrivially modulo $(g-1)M$. One can simultaneously require zero image in the elementary abelian three ray quotient that makes the new uniformizer a principal idèle modulo cubes, old local cubes and units elsewhere. Indeed in the compositum first lift $(g,+)$ with ray component zero, using a power divisible by three congruent to one modulo five. Restricting further to the ray kernel does not kill either surjection. Otherwise the irreducible nontrivial target would be a quotient of a trivial $\Gamma$-module. The two vanishing conditions on this further kernel are therefore proper affine hyperplanes in its joint elementary abelian image. Their union cannot cover it. This reasoning does not require disjointness of the two cocycle fields. Chebotarev supplies such primes avoiding any finite set. Conjugation preserves all the specified nonvanishings.

## 3. The good switches

Include in the old set all places over three, all bad places of the original varieties and twists, all ramification of the finite residual data and all places where an earlier switch must be preserved. At a new prime write $d_+=\dim\ker(g-1)$ and $d_-=\dim\ker(g+1)$ on $M$. The old local condition in grade zero is unramified of dimension $d_+$. For a twist by a local uniformizer, inertia acts through a primitive deck rotation, so the inertia invariants on geometric three-power torsion are exactly the $\lambda$-kernel. Thus on local three-power torsion the new isogeny has zero image, and its target has dimension $d_+$ if $\chi=+$ and $d_-$ if $\chi=-$. These are the local Kummer dimensions, since away from three the formal group has no contribution and the finite non-three-primary quotients make none. Each new class is transverse to the unramified subgroup. In fact a nonzero target torsion point $P$ has a preimage $Q$ with $\lambda Q=P$, and the cocycle at a generator of the cubic tame inertia sends it to $(\sigma^{\pm1}-1)Q$, a unit multiple of $P$. The same proof works in the opposite grade with the two characters exchanged.

By the Selmer comparison formula for mutually dual local conditions, a negative prime changes $\kappa=\dim S_0-\dim S_1$ by $d_- -d_+$. For $W$ with dependent sign take the product of one or of three mutually orthogonal simple reflections. The jumps are $-3,+1$. For either group with independent sign take the identity or a product of four orthogonal reflections and attach a negative sign. The jumps are $-5,+3$. For the four roots one may use $E_1-E_2,E_3-E_4,E_5-E_6,2H-\sum E_i$ in the plane marking ($H$ here denotes the plane line). All these elements have order dividing two and fix geometric lines by odd cardinality. They have lifts with zero ray component as above. These two jumps in each case generate all integers as a nonnegative additive semigroup, so first make $\kappa=1$.

Now if $S_1\ne0$ choose $c_0,c_1$ as in §2. At the resulting split prime each old localization surjects onto its one-dimensional unramified space. Every new class pairs to zero at the prime with the old opposite class, by reciprocity and unchanged dual conditions elsewhere. The old opposite localization therefore forces the new localization back into the old line. By transversality it is zero. Thus each Selmer group shrinks by one, with $\eta$ preserved. In both kinds of switch the ray condition gives a global twisting scalar with exactly the desired valuation modulo cubes, preserving the old local classes and giving only unramified twists elsewhere. Iterating proves §1.

## 4. Finite test on every remaining actual joint group

The qualification *actual* means we work with the group acting on the lines and the sign before passage to any Sylow field. We list all group-theoretic possibilities compatible with an involution over the negative sign, as required by a real place. No assertion that each joint image is attained is necessary.

Use the Sylow types and generators of [Weyl-prime-to-three.md](Weyl-prime-to-three.md). Exclude the cases handled by triviality, a line or contraction. For each remaining type $S$ the table counts conjugacy classes of underlying groups $G$ and joint signed images $\Gamma$. A split element is called admissible here if $\dim M^g=1$ and $\eta(g)\in(g-1)M$. Every such element fixes a line. Test the following sufficient condition for unrestricted *mobile* classes, meaning classes nonzero on the joint kernel. For every pair of nonzero $G$-submodules $U,V$ of $M$, some admissible split element has both their projections to $M/(g-1)M$ nonzero. This is the simultaneous module test before ray constraints. The sign twist on the opposite grade preserves the list of submodules.

* None means there are no admissible elements.
* Blind means admissible elements exist, but some nonzero submodule projects to zero for every one.
* Apart means each nonzero submodule projects nontrivially somewhere, but some pair cannot do so simultaneously.
* Pass means the simultaneous test holds. The following two columns are independent diagnostics. Hidden indicates a nonzero inflation class in $H^1(\Gamma,M)/\langle\eta\rangle$ or $H^1(\Gamma,M\chi)$ which all admissible elements miss. Balance counts groups whose raw negative jumps generate $\mathbf Z$ as a nonnegative semigroup.

| Sylow | $G$ | $\Gamma$ | None | Blind | Apart | Pass | Hidden | Balance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $I$   |16|32|5|27|0|0|5|21|
| Rep   |23|65|24|38|3|0|30|45|
| $A$   |5|11|8|3|0|0|11|4|
| $C_9$ |2|3|3|0|0|0|0|1|
| $V$   |23|73|17|56|0|0|46|54|
| $H$   |9|17|5|12|0|0|12|10|
| $B$   |2|3|3|0|0|0|2|1|
| $P$   |14|28|8|17|0|3|22|17|
| Total |94|232|73|153|3|3|128|153|

Precisely the three cases in §§1–3 pass. The three Apart cases have line orders $576,1152,1152$. The first two have independent sign, the last dependent sign. All three have no extra inflation classes. There is a conceptual reason for failure on reducible modules. If $U$ is a nonzero stable totally isotropic subspace, the fixed vector of any width-one element is orthogonal to $U$. Otherwise it induces a nonzero invariant functional on $U$, so $U$ itself has a nonzero invariant, which must be the fixed vector, a contradiction. Since the fixed line pairs perfectly with the coinvariant line, $U$ is blind. A degenerate stable subspace has such a radical. For a proper nondegenerate stable subspace, its orthogonal complement is stable too, and a width-one fixed line lies in just one summand. In particular simultaneous detection is impossible for the pair. Conversely on an irreducible module any admissible element works for mobile classes in this test.

Failure of the test does not show a particular global Selmer group fails to shrink. Classes arising globally may have additional constraints and there are other types of switch. Likewise raw negative jumps describe the changes at single primes, without asserting that all the indicated Frobenii avoid ray obstructions.

### Reproduction and exhaustiveness

Run [fano-Weyl.mjs](fano-Weyl.mjs) in Node. Its output gives a row for every signed group, with the order, detection category, number of admissible elements, dimension of the common blind space, dimensions of $H^1$ in grades zero and one, dimensions missed by every admissible element after factoring out the marked line in grade zero, and the list of raw negative jumps. The first component of the row identifies the Sylow type, a serial number for $G$ and a sign mask. An independent sign is mask zero, so adjoin the central negative involution. Otherwise the listed generator signs give the character. The absolute generator codes are row-major ternary digits of the line matrices on $h,e_1,e_2,e_3,e$, acting on columns.

1. Generate $W$ by the three internal elementary rotations, three negative conjugations, and reflection at $h$. The script checks order $51840$ and the indicated Sylow normalizer orders. The Gram matrix has diagonal $(2,2,2,2,0)$ and the two off-diagonal $h,e$ entries equal one. On the three rotation generators the cocycle for $\ell=(e_1-e_2)/\lambda_d$ has values $-e_1-e,e_2+e,0$, since $(\zeta_d-1)/\lambda_d=(1+\lambda_d)/2$. Its value on every other generator is zero. Extend by the cocycle law and check every generator edge. Thus the affine orbit of zero gives the 27 lines. For speed the script uses their permutation action to multiply group elements and verifies that a tuple of five line images distinguishes all elements.
2. Fix a displayed Sylow subgroup $S$ and $N=N_W(S)$. Any element $x$ of a desired overgroup has three-primary part conjugate into $S$, and $|\langle S,x\rangle|$ is not divisible by $3|S|$. These tests throughout each generated group give the preliminary list $U$. They are constant under left and right multiplication of $x$ by $S$ and conjugation by $N$ since these operations preserve the generated group up to conjugation. A closure can be abandoned if an inadmissible intermediate element is found or size exceeds $640|S|$ by Lagrange.
3. Starting at $S$, for every obtained $D$ append successively one $x\in U$ and form $\langle D,x\rangle$ inside the same bounds. It suffices to take representatives up to double cosets by $D$, inversion, and conjugation by $N\cap N_W(D)$. Identify resulting subgroups by conjugation in $N$. This is equivalent to conjugacy in $W$ for groups with $S$ as a Sylow subgroup, by adjusting a conjugation inside the target. Every sought group has a generator chain from $S$ satisfying all these tests. For each $G$ keep the independent sign and enumerate all nontrivial sign assignments to generators, checking the Cayley relations and requiring a negative involution. Quotient by the full normalizer of $G$.
4. Compute fixed lines, admissibility and the jumps by the two eigenspaces. For the mobile test it suffices to use the spans of the orbits of individual projective points of $M$. Every nonzero submodule contains one, and the nonvanishing of projection is monotone. Conjugate elements give the same support on such orbits. For the inflation tests solve the generator cocycle equations on the Cayley graph, quotient by the principal cocycles and by the marked line in grade zero, then compute the kernel of evaluation on all the admissible conjugacy classes. In independent sign the opposite inflation group is zero by the central involution. The raw negative jumps are computed both with the residual condition and with actual fixed lines, giving the same lists in this enumeration. The two tests on individual elements do differ, for instance on some elements of order ten.

## 5. Algebra test one level higher

Let $L$ be any collection of self-adjoint operators on $M$, for instance from the first congruence image on the sign and line kernel at the next uniformizer level. Form the unital algebra $\mathscr A=\mathbf F_3[G,L]$. The following statements are just linear algebra, without an assumption that the congruence image of a particular surface is large. Use the basis in §4 and $U=\mathscr A e$.

* The algebra equals $\operatorname{End}(M)$ if and only if $U=M$. In fact $(z-1)^2$ for scalar $z$ is a nonzero multiple of $e\otimes e^\flat$, by the displayed rotation formulas. The algebra is closed under adjoints. Thus it contains $(a e)\otimes(b e)^\flat$ for every $a,b\in\mathscr A$.
* If $U\subset e^\perp$, its radical is nonzero, stable and contains $e$. Hence the algebra preserves either the line $e$ or one of the four totally isotropic planes generated by $e$ and a middle vector $(\pm1,\pm1,\pm1)$ up to common sign. Conversely such a stable proper space always prevents fullness. Preservation of the line alone is insufficient as a test even for $V$. For example any of these planes is $V$-stable. Relative to a Witt basis $u_1=e,u_2$ of that plane and dual $v_1,v_2$, the self-adjoint operator sending $u_1\mapsto u_2$, $v_2\mapsto v_1$ and the other basis vectors to zero preserves it. One can take the span of all its $V$-conjugates.
* If $U$ contains a vector outside $e^\perp$, applying the rotation differences to that vector and adding multiples of $e$ puts the whole rotation direction space in $U$ in middle coordinates. This gives fullness for $V$ and $P$. It also gives fullness for $C_9$ and $B$ by using $g=r_1p$ instead. The first $(g-1)$-image now has middle coordinates of nonzero sum, and its cyclic translates modulo $e$ span all three coordinates, by the regular module $\mathbf F_3[p]/(p-1)^3$.
* In this second situation, for $A,H$ the only alternative to fullness is a stable line $\langle e_1+e_2+e_3+c e\rangle$ for some $c\in\mathbf F_3$. For Rep the alternative is a stable line $\langle e_2-e_3+c e\rangle$. Indeed $U$ contains at least four independent vectors and $U^\perp$ if nonzero is such a line by orthogonality to $e$ and to the two-dimensional rotation direction space. These alternatives are isotropic for $A,H$ and anisotropic for Rep. For $I$ the same argument gives a possible nonzero stable space in $e^\perp$ projecting bijectively to a subspace of the sum-zero middle plane, rather than necessarily a line.

In particular for $P,V,C_9,B$ it suffices that a single $f\in L$ satisfy $(e,fe)\ne0$. The argument does not claim this nonvanishing universally.
