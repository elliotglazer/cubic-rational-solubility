# Exceptional symmetric exchange at one order below the top jet

Argument for audit, 21 December 2026. This is a proposed supplement to [jet.md](jet.md), in its notation and subject to its hypotheses and cochain calculations. It concerns an extra obstruction in the rank-two monomial case. It does not supply a uniform exponent bound in rank one.

## 1. Criterion

Let $n\ge3$ be odd. Assume the relative equations through length $n$ have been solved. In particular fix a global first lift $X_2=x+\lambda x_1$ through length two. Use a CM Hermitian lift of the residual form $\beta$ to $D/\lambda^2$, with conjugation negating $\lambda$ and semilinear sign $\chi$. In computations choose a basis making this lift constant over $\mathbf F_3$ modulo $\lambda^2$. This is possible: the coefficient of $\lambda$ in a Hermitian matrix is skew, and a first-order basis change removes it since two is invertible. Write $\rho(g)$ for the linear action on the residual space.

Take an extra test $y=Lx$, with $L$ an equivariant self-adjoint endomorphism of the residual space. Suppose:

1. $y$ is an allowed test of the length-$n+1$ obstruction after allowing the cochain boundary changes in jet.md §8.
2. $L$ does **not** lift to an equivariant self-adjoint map on $D/\lambda^2$.
3. On the kernel $G^0$ of all the linear data, now including $D/\lambda^2$, the image of $x$ is still the full residual space. There is a lift of the auxiliary order-two element used in jet.md acting by $-1$ on the residual space with $\chi=1$.

Then the value against $y$ can be prescribed as well as the values in jet.md outside the exceptional space. With several such tests the criterion is that no nonzero combination of the additional maps lift, modulo maps already dealt with by an actual integral lift or a local exclusion. Treat the additional tests first, then the usual top-order tests. The first-order case $n=1$ needs the original marked argument, not this supplement.

In the situation of [neighbor.md](neighbor.md), retaining the full image in hypothesis 3 follows by adjoining the linear data of the underlying elliptic curve on $E[3]$ to the finite quotient for the signs and internal linear data. The new kernel is a subquotient of a scalar cubic character of type $\chi$. The central negative sign on the old quotient acts trivially on this new kernel, but by $-1$ on the old translation space. Thus the image on restriction cannot decrease: its quotient by the new image would be a simultaneous quotient of the two modules. The same negative sign can be lifted with order two and trivially on a finite 3-primary ray class field.

## 2. A first lift on the test side

The test $y$ has a global lift $Y_2=y+\lambda y_1$ through length two, with unrestricted ramification in a finite enlarged old set. Indeed, at each old place the allowed changes of the obstruction include
$$
 \ker(H^1(k_v,F\chi^n)\to H^1(k_v,D_{n+1}))
$$
with the appropriate sign on the length-$n+1$ module $D_{n+1}$. Its annihilator is the image of the dual projection in local cohomology, by local Tate duality. In particular the local $y$ lifts through length two, using the pairing and $n$ odd. At all other places an unramified lift exists. The global obstruction in $H^2(k,F\chi)$ is zero: its everywhere locally zero subgroup is dual to the analogous subgroup in $H^1(k,F)$ by Poitou–Tate. A locally trivial class in this last group restricts to zero on the kernel of the finite residual linear data by Chebotarev, and its inflation term vanishes by the central negative sign. This proves the assertion. One may also enlarge the old set by good detection primes before applying the restricted version of the argument. Classes that are locally zero at the newly added primes introduce no new ramification there. Such good primes admit compatible unramified local Kummer targets for $X_n$.

Only finitely many tests $Lx$ are under consideration. Enlarge the old set to contain the ramification of the lifts of all of them and the necessary class group generators. Reapply the same argument to a new base twist whenever moving to a higher precision. The lifts $Y_2$ need not be Selmer classes.

## 3. The commutator computation

Use $n-2$ preparatory blocks and a last block. As in jet.md consider one direction in each preparatory block with square-zero variables $z_j$ of sign $\chi$. For this calculation retain also the dual-number coefficient $s=\lambda\bmod\lambda^2$ of sign $\chi$, and conjugation negating $s$ and all the $z_j$. Use the action of $D/\lambda^2$ and multiply by the formal twisting factor
$$
                    \Psi=\prod_j(1+z_j A_j).
$$
Prepare the cocycles $P,Q$ with constant terms $X_2,Y_2$ and the prescribed transported local data through all these squarefree coefficients. This uses the pool construction of jet.md §3 also at the next grade: each coefficient with one fresh direction is linear in that direction, since it occurs just once. It is enough to require the two residual cohomological projections of its defect to vanish successively. The number of conditions is bounded independently of the pool size. The same preparation at the residual level is made for all residual cohomology bases in both signs.

Let $J$ be a tuple containing one direction in each preparatory block. The product
$$
             G_J=[\beta(P\cup\overline Q)]_{s z_J}
$$
is a 2-cocycle with trivial coefficient, since $1+|J|=n-1$ is even. It is locally trivial by cancellation of the old transports, acyclicity at the auxiliary places, and unramifiedness elsewhere. Let $g_J$ be a primitive normalized at the earlier auxiliary places as in jet.md §4. Use the iterated commutators of jet.md §6, now of depth $|J|=n-2$ before taking the last commutator with $h'$:
$$
 l_J=[\tau_1,[\tau_2,\ldots,[\tau_{n-2},h]\ldots]],\qquad c_J=[l_J,h'] .
$$
Choose $h,h'\in G^0$, making the earlier twisting characters zero on both by the chosen private inertia generators. These inertia adjustments preserve $X_2,Y_2$ because the base lifts are unramified at the new primes. The values of $P,Q$ on $l_J$ are $z_J X_2(h),z_J Y_2(h)$, and $c_J$ fixes all the cocycle data in the calculation.

Up to a common nonzero sign the value $g_J(c_J)$ is
$$
 \beta(x(h),\, y_1(h')-Lx_1(h'))+
 \beta(x(h'),\, y_1(h)-Lx_1(h)).                                  \tag{1}
$$
Indeed the commutator antisymmetrizes the product, and conjugating $z_J$ introduces a minus sign since $|J|$ is odd. Taking the coefficient of $s$ gives the indicated expression by self-adjointness. The corresponding last-block obstruction in the residual coefficient without $s$, tested against an arbitrary residual dual class $w\in H^1(k,F\chi)$, has variation up to sign
$$
              \beta(x(h),w(h'))+\beta(x(h'),w(h)).                    \tag{2}
$$
All terms of smaller support are unaffected at that residual grade. As in jet.md the empty-subset test is fixed because every such commutator uses at least one auxiliary inertia absent from the empty-subset finite quotient.

If (1) were a linear combination of (2), there would be a residual cocycle $w$ such that
$$
                 y_1(h)-Lx_1(h)-w(h)=A x(h)\qquad(h\in G^0)
$$
for some skew-adjoint linear $A$. In fact the expression vanishes on the kernel of $x|_{G^0}$ by the pairing and full image, hence factors through $x$, and the symmetric sum gives the skew condition. But $Y_2-s w$ and $(L+s A)X_2$ would then agree on $G^0$. Conjugation by any $g$ shows that $L+sA$ intertwines the actions on $D/\lambda^2$: the two cochains on $G^0$ are additive and $X_2(G^0)$ generates the length-two module, by surjectivity modulo $s$. The conjugation identity on the right means applying the fixed linear map $L+sA$ to the conjugation identity for $X_2$; it does not assume this map already intertwines the actions. The resulting lift is self-adjoint because $A$ is skew. This contradicts hypothesis 2.

Consequently products of these commutators can shift (1) arbitrarily with every (2) held at zero. All the other tuples of the same size have zero value on this particular commutator, by the private inertia calculation. Linear independence for several additional maps follows by taking linear combinations.

## 4. A corrected test function

One cannot simply take the next coefficient of an obstruction paired with the constant residual test. Some of the earlier equations involving the last direction may fail in the extra dual-number coefficient. The following correction is needed.

Use the eliminated error **cochain** $E(\mathbf a)$ of jet.md §2. At a newly added prime one may also put the local zero target into the relative complex, since both signs are acyclic there at every height. Use a linear functional on relative cochains of degree three extending evaluation on compactly supported top cohomology with coefficient $\mathbf F_3\chi$. It suffices to extend evaluation from cocycles to cochains linearly and lift this functional linearly over $\mathbf Z_3$ in the odd coefficient coordinate, as for the elimination splittings. No assertion that this functional kills lifted differentials over the larger coefficient ring is needed.

Build a test cochain $\widetilde Q(\mathbf a)$ supported on the preparatory variables alone, using arbitrary integral lifts of the squarefree mixed coefficients of the formal $Q$ of §3. A coefficient indexed by $I$ enters multiplied by $\lambda^{|I|}\prod_{i\in I} a_i$ and includes its next coefficient $s=\lambda$. As in jet.md these integral lifts use fixed linear sections of the cochains; the coefficient and first correction are needed only modulo $\lambda^2$. Only choose coefficients consistently across subsets. Define the corrected test as the odd-coordinate evaluation of
$$
                   \beta(E(\mathbf a)\cup\overline{\widetilde Q(\mathbf a)})
                         \pmod{\lambda^{n+1}}.                     \tag{3}
$$
Use the ordinary relative cup of a relative degree-two cochain and an absolute degree-one cochain, with the actual twisted action in the cup, and the CM sesquilinear convention (bar written explicitly). On the solution of all lower equations this test has just the original top value against $y$: the error starts in filtration $n$, and only the constant term modulo $\lambda$ is used. Its lower coordinates vanish automatically there. This definition before imposing the lower equations is a device to compute the mixed coefficient without misleading contributions from the choice of lower cochain splittings.

Take the coefficient with one direction from each of the $n-2$ first blocks, and one last direction $B$. Work one grade further than its support size $n-1$, keeping the part odd separately in each of these variables. The squarefree formal computation through the dual-number coefficient gives exactly this part. To check it, choose representatives $0,1,-1$ of input values. For each nonconstant scalar factor
$$
 \zeta^{a b}-1=\lambda a b/2+\lambda^2 a^2 b^2/2
                  \pmod{\lambda^3}
$$
for signed representatives $a,b$, and a harmless rescaling gives the $A_j$ above. The extra term of order two is even. A repeated occurrence of a variable at this weight is even as well. Integral carries in the odd linear part cost two additional grades. Hence using distinct variables and the extra $s$ computes exactly the required odd part. This also applies to the old local transport terms. One can see it directly by applying the inclusion-exclusion expansion of jet.md §2 and the odd projection in each variable before reducing.

For the directions under consideration write the cochain with the last variable $w$ as $P+wR$ in the formal ring through $s$. By preparation the $P$ side has zero error at this precision. The error in the $w$ component consists of $d_\Psi R+B\cup P$ with the old relative trivializations, up to the common sign convention. Pairing with the **whole** $\overline Q$ and taking $s z_J$ removes the $R$ term by the product differential because $Q$ is a cocycle over the preparatory ring through $s$. This is why it is unnecessary to solve the lower $w$-equations in the extra coefficient. More explicitly, at an old place the local target for $P$ is the transported $X_2$ plus a coboundary. Multiplication of that transport by $1-w b_v$ for $B=db_v$ gives the relative trivialization $b_vP$ as in jet.md §4, modulo the product differential, including the contribution of the changed local zero-cochain. At the auxiliary primes acyclicity supplies the local primitive of $P$. Thus the remaining relative class is represented by $B\cup G_J$ with those trivializations. Jet.md §4 applies coefficientwise to it: the earlier local characters of the primitive can be made unramified, and its new Frobenius value is shifted by (1). At this stage the evaluated coefficient is a genuine relative cocycle, so the arbitrary cochain extension in (3) has no effect.

## 5. Avoiding terms of full support

In the additional-test stage require **every** residual squarefree equation for $x$ on at most $n-1$ directions to have zero obstruction. Use the extra dual-number coefficient on preparatory tuples only. In particular coefficients of the eliminated error on $l\le n-1$ distinct directions start one grade later than $l$. This includes tuples using several choices from the last block.

The corrected test (3) then has no term of support $n$. Indeed work with any $n$ distinct directions in the ordinary graded squarefree ring. All proper residual equations for $x$ hold, so the coefficient of the product against $\widetilde Q$ uses only $y=Lx$. The top obstruction against such a self-adjoint map is zero for odd $n$ by a graded product identity, even if $L$ does not lift. To verify, write $P$ for the eliminated cochain over this ring; its differential is a top coefficient $T$. At each old place write $P=P_{v,\mathrm{transported}}+d b_v+z_{[n]}S_v$, taking $b_v$ with zero constant term by choosing the same representatives of $x$ there. The relative differential gives local top term $S_v$. Apply the differential to $\beta(P\cup L\overline P)$. Its top coefficient is
$$
             \beta(T\cup Lx)+\beta(x\cup LT),
$$
as bar negates a monomial of odd length. Locally one may subtract $d b_v$ before taking the top coefficient of the primitive: the change is a coboundary there, because products of $b_v$ with the top differential are zero. The transported constant product has zero top coefficient. The remaining terms in the local primitive are $\beta(S_v\cup Lx)-\beta(x\cup LS_v)$ with the usual relative sign for the second product. In compactly supported cohomology the two products of degrees two and one consequently sum to zero, and they are equal by graded commutativity and self-adjointness. Thus twice the evaluation against $Lx$ is zero. The same calculation uses a zero local target at the auxiliary places. This proves the asserted support bound.

Here are the simultaneous choices needed for that requirement. Choose all first blocks by the pool argument. Then add the last directions **one at a time**. At each addition retain the residual ordinary preparation for every test cocycle on subsets of size at most $n-2$, and for $x$ on subsets of size at most $n-1$. This is possible by the order-two Frobenius and empty-subset test of jet.md §§4–5, applied to the previously prepared subsets with their primitives. For the largest residual subsets one only needs the previous test cocycles through size $n-2$. Include also the data of §§3–4 above for the first blocks and their primitives. The commutators $c_J$ leave the residual tests on shorter subsets fixed, and their values on the size-$n-1$ residual tests are exactly (2) for the corresponding tuple or zero when a preparatory direction is missing. They fix all required cocycle data and earlier empty-subset data. Thus (1) can be prescribed independently with all these residual tests held zero. Including previous last directions among the earlier data ensures the assertion even on subsets containing two or more last directions. All the fields at one choice are finite; no infinite simultaneous Chebotarev prescription is used.

## 6. Extracting the two stages

In the first stage use $n-1$ blocks and prescribe (1) as a diagonal tensor, with $m$ tuples on disjoint variables for each additional test, all other tuples across the blocks zero. Every coordinate of the lower obstruction through grade $n-1$ is a sum of functions of at most $n-2$ input variables: at support $n-1$ only the residual squarefree coefficient could have occurred, and this was killed. The probability that the lower equations hold is bounded below independently of $m$, since they hold at zero and the bounded-degree ternary indicator argument of jet.md §7 applies.

For precision about the last test, apply finite Fourier expansion to the lower output and the corrected coordinates (3), taken in their bounded additive groups. On the lower-zero event the corrected coordinates take values only in their top grade. Each character nontrivial on this grade has negligible average after multiplication by any character of the lower output. Here is the detail needed beyond the multilinear case in jet.md. Represent each independent uniform ternary input by an independent support indicator of probability $2/3$ and a uniform sign $+1,-1$ on that support. **Condition on the support indicators.** On functions of signs every term using a variable evenly is independent of its sign. Terms missing an entire block are harmless in the repeated Cauchy–Schwarz bound over the blocks. There are no terms of support $n$. Consequently among terms using every one of the $n-1$ blocks only the term odd in each variable survives the full mixed difference. This is exactly the prescribed diagonal tensor on the active supports. A character nontrivial on an additional test uses at least $m$ independent tuples. On an active tuple the sign difference in every block is nonzero with probability $2^{-(n-1)}$, and the product then has either nonzero sign equally often. The corresponding phase average is
$$
             1-\tfrac32\,2^{-(n-1)} .
$$
A tuple is active with probability $(2/3)^{n-1}$. Taking the expectation over supports after the repeated Cauchy–Schwarz bound, using concavity for the final root, gives an exponentially decreasing bound with $m$. This argument does not require multilinearity on the original ternary inputs.

On the lower-zero event finite Fourier inversion therefore gives asymptotically uniform top values of the corrected tests. More explicitly extend each character of their top subgroup to the bounded additive target, and use the finite Fourier expansion of the indicator of the lower-zero event. The top-trivial term is the probability of the lower-zero event divided by the cardinality of the top subgroup. All other terms are negligible. This gives a twist solving those lower and exceptional equations, with no assertion yet on the other grade-$n$ tests.

For the second stage use this twist as reference, put the new primes among the protected ones and use the ordinary $n$ blocks for the remaining top equations. The obstruction at the additional exceptional tests now vanishes at zero. Retain residual preparation of $x$ through **all** subsets of size $n-1$, using sequential choices of the final primes as in §5 and retaining residual auxiliary test preparation through size $n-2$ on arbitrary subsets. On the first $n-1$ blocks prepare the ordinary residual auxiliary tests through size $n-1$ as well. The depth-$n-1$ commutators used for the ordinary top tuples do not change any of the smaller conditions. Each exceptional test is now of support at most $n-1$ by §5 (the bare residual pairing suffices here). Treat it as part of the lower output in the ordinary argument of jet.md §7. This produces all the desired values simultaneously. Tests excluded by allowed local boundary changes can be disposed of after the projected equations vanish; liftable exceptional maps still require the actual zero argument of jet.md §8.

## 7. The exchange fails to lift already at length two

Here use the coordinates and normalizations of [neighbor-skew.md](neighbor-skew.md), with the simultaneous-conjugation group containing the augmentation rotation plane and the pure cyclic permutation. Write $e=(1,1,1)$ in the middle three-space. The exceptional symmetric exchange $L$ sends the $i$ axis to $e$ and a middle vector $X$ to a nonzero scalar times $(e\cdot X)i$. All other components are zero.

Take the rotation $g=n_d$ for $d=(0,1,-1)$, and use $X=e_1,Y=e$ in the middle three-space. All of $i,X,Y$ are fixed modulo $\lambda$. For a fixed vector $Z$ and a lift $\widetilde Z$ through length two put
$$
                     J_g Z=(g-1)\widetilde Z/\lambda\bmod\lambda .
$$
It is well defined modulo $(g-1)F$. Pairing with any fixed vector removes this ambiguity. The Hermitian form gives $\beta(J_g Z,W)=\beta(Z,J_gW)$ on fixed vectors, by expansion to first order; here $g$ has trivial cyclotomic sign. Using $\lambda\ell$ to lift $i$, with $\ell=(1,-1,0)/\lambda_d$, the middle projection of $J_g i$ is a nonzero scalar times
$$
               (d_1,-d_2,0)=(0,-1,0)
$$
up to a multiple of $d$. This is exactly the discrepancy $(g-1)\ell$ reduced in the root quotient. An extra scalar Frobenius contribution along $i$ is immaterial. Thus $\beta(Y,J_g i)\ne0$.

If $\widetilde L$ were any equivariant lift, then $J_g(LX)-LJ_gX$ would vanish in coinvariants by applying $\widetilde L$ to a lift of $X$. But pairing with $Y$ gives
$$
        \beta(Y,J_g(LX))-\beta(LY,J_g X)\ne0,
$$
because $LX$ is a nonzero multiple of $i$ while $LY=0$. This proves that even an equivariant lift without a prescribed adjoint is impossible.

The other residual symmetric directions admit direct old tests in the situation of [three-elliptic.md](three-elliptic.md) §7. At the pure permutation place with $b_I=0$, the $i$-projection and $t\mapsto u$ terms are excluded as in jet.md §8; an exchange can be considered separately, since $e$ has a permutation-fixed integral lift and $\delta_F=0$ at this pure permutation place using $\ell=(1,-1,0)/\lambda_d$. At the pure rotation place $d=(0,1,-1)$ the remaining rank-one middle form $X\mapsto(e\cdot X)e$ gives a nonzero unramified class, since $\delta_F\ne0$ and $e$ survives in the coinvariants. Such a class is excluded by the ramified Kummer condition. If the exchange itself supplies a local discrepancy there, separate its coefficient as follows. On inertia the exchange maps $c_I i$ to $c_I e$. The resulting Frobenius Kummer discrepancy is along $i$ and equals the $i$ component of the transformed discrepancy by symmetry of $J_g$ on fixed vectors. Indeed a lift of $e$ in the root lattice contributes only on $i$ through $(g-1)e\in3\Lambda$, besides the common scalar slope. Hence this exchange introduces no discrepancy in the middle $e$ direction. This leaves the scalar identity and possibly the exchange. The identity lifts and the exchange falls under §§1–6.

These calculations rely on the protected local inertia and Frobenius hypotheses of three-elliptic.md §7, not just on the linear Galois group. In particular the old nonzero-inertia assertion is about $c$, whereas $b_I=0$ here is an additional local hypothesis. The corrected test function, compactly supported cup conventions and the filtration-sensitive cochain construction should be independently audited before this argument is used.
