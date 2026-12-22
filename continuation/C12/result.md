# C12. One twist with both elliptic points in the nonsplit degree-three exchange

22 December 2026. References are to the cubic-rational-solubility snapshot 8983a79.

**Result.** On the depth-one neighboring lattice the only prescribed linear combination of the two elliptic labels is their difference. For either sign of the exchange I obtain explicit rational formulas for actual points realizing this difference, with simultaneous weak approximation on the twist and both points. They preserve any compatible finite old local prescription, including division choices through any fixed precision in the sense below. This does not select the twist's support. I give a sufficient splitting condition on three explicit norm values for the entire common first kernel at new places. There is no Sha assumption in these steps. The continuation [support.md](support.md) supplies this support selection for geometric Brauer–Manin data **over one further extension of degree prime to three**. The final comparison is reduced in [gluing.md](gluing.md) to the exact test (13) and a sufficient rank test (14). Selection over the fixed ground field and attaining the global arithmetic conditions remain open.

Further continuations give a [mixed-only Selmer criterion](relative.md), its [improvement (36) by an unramified geometric test](projected.md), and [additional projected tests](quadratic.md). In the principally polarized Picard case see the [full first digit and scalar](firstdigit.md), an [explicit comparison by curve evaluations](evaluation.md), and [equations for a mixed divisor](divisor.md). These are reductions. They do not prove global solvability of the remaining system.

For subsequent variation see the [fixed-field family and uniform first-Selmer bound](fixed.md), the [individual cube conditions and calculation of the elementary quotient](hierarchy.md), and the [cochain preserving projected length two](preserve.md). The last argument is conditional on a compatible seed lift or a suitable choice of its remaining local defects.

For full rotation image the [angular correction](angular.md) addresses the common-kernel cases in the initial-seed hypothesis (45) of [C25/direct.md](../C25/direct.md). With [C25/secondary.md](../C25/secondary.md), these arguments produce a compatible length-two Selmer lift under the stated geometric inputs. The mixed radical dimension and the actual lower comparison remain open.

The [height argument](tower.md) in conjunction with [C25/height.md](../C25/height.md), [C25/commutator.md](../C25/commutator.md) and [C25/second.md](../C25/second.md) produces compatible mixed Selmer lifts of any preassigned finite height under the hypotheses there. The final field and twist can depend on that height. At height three the additional condition is automatic except for [two negative commuting patterns](exceptions.md), each admitting absolutely simple examples and a further second-digit test. On the final twist at height three, a mixed radical of dimension at most one modulo torsion would suffice for actual lower gluing under finite mixed three-primary Sha. Proving this bound or replacing it remains open.

For cyclic cubic $D$ with full rotations, [exceptions.md](exceptions.md) §§7–8 reduces the height-three negative commuting criterion to a single cyclotomic family. The [local criteria](local.md) use auxiliary completions with exact comparison to exclude further cases, including every 3-adic nonunit $h$ of (81). A [further primary calculation](inert.md) treats the case where $h\equiv-1\bmod3$ and $D$ is inert at three. The remaining unit cases are listed at the end of that note.

## 1. Setup and meaning of the difference

Use paper/definitepair.tex, Lemmas definitepair:fieldlemma, definitepair:model, definitepair:glue and Remark definitepair:depth. Take the nonsplit exchange with primitive generators $w_\pm$ reducing to the same $z$, equal norms $3c_\pm$, $c_\pm\equiv1\bmod3$. We need only equality of the residues. In particular these hypotheses apply to degree three itself. Work after the preliminary field choice, over $k$ with $K=k(\zeta)$ quadratic, retaining the exchange involution on the two axes. Over $K$ suppose the line group acts by rotations $r_v$, $v=(v_1,v_2,v_3)$, and the two elliptic axes are separate with trivial action on their first kernels. These conditions hold in the depth-one table after removing prime-to-three positive actions. More explicitly, with $D$ the reduced definite plane, its radical $Z$ is intrinsic, so the line group preserves $Z$. The stabilizer on $Z^\perp/Z$ is a signed permutation group. Preserving $D/Z$ of support two cuts its order to a power of two. The kernel on all graded pieces is a three-group, so the positive line Sylow is normal and one may retain an actual complex conjugation over the original rationals. The finite positive character action on the two axes has normal three-Sylow as well. This uses the cyclic projective situation of Proposition definitepair:separate. The case of a single nonzero middle coordinate was disposed of by Corollary scalarell:rotations. For $I$, use Corollary scalarell:scalar to normalize the common reduction. This argument does not treat a split definite lattice or degree divisible by nine.

As in paper/negativeinterface.tex, equation negative:common, use $T=\chi T_3J$ and
$$
 T_0=\{x\in T:\bar x\in z^\perp\},\quad T'=T_0+\mathcal O w_+/\lambda,\quad
 e_\pm=w_\pm/\lambda,\qquad Q=\lambda h\bmod\lambda T',
$$
where $h$ lifts the top basis vector, $H(h,z)=-1\bmod\lambda$, and $H$ is linear in the first variable, with middle dot product. These two $e_\pm$ belong to $T'$ because $(w_+-w_-)/\lambda\in T_0$. Their reductions have norm one and $Q\cdot e_\pm=1,\ Q^2=0$. Consequently they give orthogonal unit lines, leaving a self-dual mixed threefold lattice. At degree three they give actual elliptic factors of $J'$ as in negativeinterface.tex. For degrees $3c_\pm$ use the corresponding splitting at three as in properprecision.tex, subsection properprecision:lattices, up to prime-to-three isogenies. We only need the factors over $K$. Write $M'=T'/\lambda T'$, $N=T_0/\lambda T_0$. One has
$$
 N=z^\perp\times_{z^\perp/Z} Q^\perp,\qquad
 Q^\perp/\langle Q\rangle=z^\perp/Z.
$$
Indeed the two maps have kernels with zero intersection by $T\cap T'=T_0$, and the dimensions agree. The line $\langle Q\rangle$ and the lattice $T'$ are stable also under exchange. With $y_0=e_+-e_-$, use signed permutations to arrange that its middle image is $(1,1,0)$ since its norm is two. In the $I$ case change the marking of the rotation group also. The sign of $z$ on conjugation is denoted $\epsilon=\pm1$. On $M'$ conjugation carries $e_+$ to $-\epsilon e_-$ and $Q$ to $-\epsilon Q$. Over $K$ the action on $M'$ is trivial, since the action on $Q^\perp/Q$ is trivial, $Q$ and $e_\pm$ are fixed, and the residual isometry fixes a nondegenerate plane containing $Q$ (take $Q,e_+$).

Start with the actual mark $\eta$ in $z^\perp$ from the initial line $\ell_{12}(0,0)$. Over $K$ its middle is $(-v_1,v_2,0)$. Its extension over $k$ can be made zero at the involution when that involution preserves the $12$ pair of indices, by a coboundary in $z^\perp$. In the support-two marking this pair is preserved, because the action on the middle preserves the support of $y_0$. One can conjugate the involution by a rotation to remove the unipotent part, by averaging over its order two. For clarity, signed permutations on the middle are lifted by permutations times their sign and the individual negative conjugations of definitepair:model. They preserve the underlying unordered pairs of indices. The kernel on the graded pieces consists of rotations, by the orthogonal form (an element acting trivially there is specified by the middle displacement of $h$). The $12$ grid of nine labels is thus stable and the involution has a fixed label there. A rotation makes that label $\ell_{12}(0,0)$ without changing the rotation formulas.

Write $X\in Q^\perp$ for an upper cocycle compatible with $\eta$ in $N$, $X_\pm=X\cdot e_\pm$. Its only elliptic constraint is
$$
 X_+-X_-=b_0,\qquad b_0=v_2-v_1.                                      \tag{1}
$$
In fact $X$ is determined by its middle and $X_+$, since adding $aQ$ adds $a$ to both elliptic coordinates. Thus (1) and the conjugation relation suffice to recover a unique compatible $X$. This is a statement about cocycles on $G_K$, where these coordinates have trivial action. It does not assert that the remaining threefold projection is Kummer.

On $K$ use the elliptic **target** $E_{AT}:y(y+AT)=x^3$, $A\in K^\times$ fixed and $T\in k^\times$ the common variable twist (inverting a twist convention throughout is harmless). The second target is $E_{\bar A T}$. The first Kummer label is $[y]$ in $K^\times/K^{\times3}$, up to a fixed common sign, by the divisor $3(0,0)-3(O)$, as in notes/fano-norm-torus.md §1. Here the target curves over $K$ have the rational order-three kernel, so are of this form by completing the square on a $j=0$ equation. Normalize signs of the two generator identifications compatibly. In cube classes conjugation introduces an additional minus by the change of primitive cube root. Thus the second point is $\epsilon$ times the conjugate of the first, and its label is $\epsilon[\bar y]$. Equivalently, $X_-(g)=-\epsilon X_+(sgs^{-1})$ for $g\in G_K$, $s$ conjugation. If independent sign conventions for generators are used, negate the second point as needed. Write $b$ for the cube class corresponding to $b_0$ in this convention. The constraint now reads
$$
                     [y/\bar y^\epsilon]=b.                          \tag{2}
$$
In particular $\bar b=-\epsilon b$ in additive notation. All local formulas below include the split quadratic algebra, where the two entries of $y$ are independent and describe both points.

## 2. Both local inverses and one global point

Use $j^2=-3$, $\operatorname{Im}(r+uj)=u$. Brackets mean classes modulo cubes. At any old place let $P=(x,y)$ meet (2) on the prescribed $E_{AT}$. On the dense open of nonzero finite coordinates write
$$
 y=B s^3 t,\qquad x=s q,\qquad U=q^3/(BA),\qquad V=B s^3/A .
$$
Then $T=U/t-Vt$. The letters $s,q$ in these formulas are parameters in the quadratic algebra.

**Case $\epsilon=+1$.** Choose $B$ with $[B/\bar B]=b$, possible by taking an inverse representative of $b$. Now $y/B$ is invariant modulo cubes. It is a scalar modulo cubes, by taking the inverse norm in the cube-class group. Thus we can take $t$ a scalar. Put
$$
 F=\operatorname{Im}U,\quad G=\operatorname{Im}V,\quad
 H=\operatorname{Im}(V\bar U),\quad R=F/G .
$$
For free $s,q$ with all denominators and outputs nonzero set
$$
 T=R U-R^2 V=F H/G^2,\qquad x=s qR,\qquad y=B s^3R^2.               \tag{3}
$$
The imaginary part vanishes and $y+AT=R q^3/B$, proving the equation. Conversely in the local decomposition $F=t^2G$. Change $(s,q,t)$ to $(ts,q/t,t^{-2})$, leaving the point unchanged. With these new letters $t=r^2$ is square. Give (3) the inputs $s,q/r$. Its ratio $R$ is exactly $r$, so it recovers **the same coordinates and the same scalar $T$**.

**Case $\epsilon=-1$.** Choose $B\in k^\times$ with $[B^2]=b$, possible by invariance. Take $t\bar t=1$. Indeed $C=y/B$ has $N(C)=h^3$ with $h$ scalar (restriction on scalar cube classes is injective). Then $s=C/h$ has norm $h$, and $t=C/s^3$ has norm one. For free inputs $s,q$ and a free scalar $l\ne0$, put
$$
 D=U+\bar V,\quad u=lD,\quad t=(u/\bar u)^2,\qquad
 x=N(u)sq,\quad y=B\bar u^3s^3t,\quad
 T=l^3 N(D)(N(U)-N(V)).                                           \tag{4}
$$
Indeed replace $q,s$ by $u q,\bar u s$. Then $U/t-Vt$ with the replaced inputs equals $N(u)(\bar u U-u V)$, the scalar in (4).
Conversely for the original local decomposition the reality of $T$ says $D/\bar D=t^2$. Replace $(s,q,t)$ by $(ts,q/t,t^{-2})$ so that the new $t=r^2$ with $N(r)=1$. Choose $u/\bar u=r$ by Hilbert 90. Input $s/\bar u,q/u$ into (4). Its $D_{\rm in}=D/u^3$ satisfies $D_{\rm in}/\bar D_{\rm in}=r$, so $l=u/D_{\rm in}$ is scalar. This gives exactly the prescribed point and $T$. The free scalar $l$ avoids any fourth-root requirement in this inverse.

The deleted loci do not compromise open local prescriptions, even at 2 or 3. With $T\ne0$ fixed, in (3) the extra degeneracy is $\operatorname{Im}(y/A)=0$. In (4) it is $T+\operatorname{Tr}(y/A)=0$ since $D=t(T+\operatorname{Tr}(y/A))$ for the decomposed point. These and the boundary points are proper closed conditions on the restriction of scalars of a smooth elliptic curve. Arbitrarily small perturbations avoiding them exist in every open, preserving first labels and any fixed finite division data. This follows by taking an étale local coordinate at an ordinary point of the open, or by perturbing by sufficiently divisible multiples. At complex places the same open-density observation applies. The same perturbations can be made upstairs when the original data come from the common abelian variety, since its projection to the two factors is surjective and smooth in characteristic zero.

Choose these inverses independently at the finite old set. Ordinary weak approximation on the free affine inputs gives a single global $T$ and actual conjugate pair as close as desired to all of them. Nearby twists are identified by the cube root close to 1 of the scalar quotient, scaling $x,y$ by its square and cube. Because every fixed division map in characteristic zero is étale, chosen local divisions can be continued nearby, with identical cocycles after the identification and compatible choice of geometric roots. This gives equality of finite local Kummer data, not a claim that a *fixed global representative* of every higher cocycle has the prescribed local values without coboundaries.

For the geometric source of the local data, if $\eta$ is locally Kummer on $J$, take a geometric cobounding point and lift it through the isogeny from the common variety with lattice $T_0$. The preimage of $z^\perp\subset J[\lambda]$ is contained in its first kernel, by the description of $N$ and the order-three kernel of the isogeny. Projecting to $J'$ therefore gives local $X$ with (1) and the required actual elliptic points. This applies to the chosen local geometric twists in the manner of paper/negativeold.tex, Proposition negativeold:local. Conversely after interpolation the new $X$ from (1) agrees at the old places with the old one on $G_K$ using the unaltered mark. Because the residual $N$-action and both residual maps are independent of the scalar twist, the common first-kernel class stays locally Kummer there, by restriction and transfer on passing down from $K$.

## 3. Exact new-place criterion on the common first kernel

This criterion is independent of the choice of the overall Kummer sign. Enlarge the old set to contain primes over 3, all bad or ramified places for the untwisted data, and nonunit constants. At a remaining place work at a prime of $K$ above it, using restriction and transfer for degree two. Write $v$ for the rotation vector of its arithmetic Frobenius. If $\operatorname{ord}T=0\bmod3$, the full class on $N$ is unramified and hence locally Kummer by good reduction. Indeed the global elliptic points give unramified first classes, and $\eta$ is unramified, so the uniqueness following (1) gives the assertion.

Suppose now $\operatorname{ord}T\ne0\bmod3$. Normalize the torsion Kummer map by taking the difference of the two deck powers as uniformizer. For a residual fixed vector $x\in M'$, its torsion Kummer is $D x=(g-1)\tilde x/\lambda\bmod\lambda$ with the appropriate target sign over $K$. The action on $M'$ is trivial over $K$, so this is independent of the lift. At a fresh ramified scalar place, every local first Kummer class on an elliptic factor is a multiple of the torsion class, and its inertia determines the multiple. Indeed the scalar inertia is a primitive cube root, forcing all rational primary torsion into the first kernel. Local points modulo divisions are accounted for by primary torsion, since away from 3 the remaining subgroup is uniquely 3-divisible. More explicitly the group of local points is an extension of a finite group by an open pro-residue-characteristic group. The inertia of the torsion Kummer is multiplication by the same nonzero scalar on both factors. By (1), which is unramified, the two multiples coincide. Write the common multiple as $a\in\mathbf F_3$. In particular
$$
              a=0\quad\Longleftrightarrow\quad \operatorname{ord}y=0\bmod3.
$$
As $Q\cdot e_\pm=1$, the elliptic projections of $a DQ$ equal those of $X$. The middle of $DQ$ is $-v$ on Frobenius, by lifting $Q$ by $\lambda h$ and using definitepair:rotations. Consequently
$$
           v_2-v_1=-a(v_1+v_2).                                     \tag{5}
$$
The following is necessary and sufficient for the common class at this place:
$$
  \boxed{\ a\ne0\ \Longrightarrow\ v_3=0,\qquad
          a=0\ \Longrightarrow\ v_1+v_2=0.\ }                        \tag{6}
$$
In fact by (5) these tests say precisely $(-v_1,v_2,0)=-a v$. For $a=1$ the second coordinate of $v$ vanishes, for $a=-1$ the first, and for zero the first two must both vanish.

To prove this equivalence, use the common first-kernel torsion represented by $a\lambda h\in T_0$, whose two images are $0,aQ$. It is fixed by $G_K$. Its Kummer on the two sides has representatives $a(g-1)h,aDQ$, by literal division of the lift. If the middle identity holds, then $X=aDQ$ by its common middle and its two projections. The remaining difference on $J$ is an unramified cocycle into $Z$. It vanishes for $v=0$, and otherwise it is a coboundary already on $N$, since a middle vector $m$ in $z^\perp$ maps by Frobenius minus one to $-(m\cdot v)z$ and its compatible component in $M'$ is fixed. This proves sufficiency. Conversely the inertia of the desired common class agrees with that of this particular torsion Kummer because the mark and its middle are unramified, and the elliptic projections agree. The same primary torsion argument on the common abelian variety shows that no other local Kummer can have this inertia. Indeed scalar inertia on its full lattice again forces primary torsion into the first kernel, and dividing a nonzero fixed vector gives nonzero inertia. Thus its middle must agree, proving necessity. At inert places one uses the Frobenius over $K$ here, without assuming that the original negative Frobenius is itself a rotation.

## 4. The explicit arithmetic problem

In (3), the fresh valuations modulo three of $T$ and $y$ are respectively those of
$$
       F G H,\qquad (F/G)^2,\qquad
       H=\operatorname{Im}((B/\bar B)(s\bar q)^3)/N(A).             \tag{7}
$$
Thus there are two free binary cubic forms and a third binary cubic applied to their relative direction. In (4) the two valuation tests are those of
$$
       D\bar D\,L,\qquad(D/\bar D)^2,\qquad
 D=\frac{q^3+B^2(A/\bar A)\bar s^3}{BA},\qquad
 L=\frac{N(q)^3-B^4N(s)^3}{B^2N(A)}.                                 \tag{8}
$$
In (8) the formula for $[y]$ uses that $B$ is a unit outside the fixed set, so this is a valuation equality. The free scalar $l$ never affects the tests.

A convenient sufficient prescription in (7) is to require $v_3=0$ on nonzero valuations modulo three of either $F,G$, and $v_1+v_2=0$ on those of $H$. In (8) replace $F,G,H$ by $D,\bar D,L$, taking valuations over $K$. To check possible overlaps: if the first two valuations agree and are nonzero modulo three, then $v_1+v_2=0$ automatically. For (7), a valuation of $\operatorname{Im}U$ nonzero modulo three implies $[U/\bar U]=0$ locally, as the two terms of $U-\bar U$ have valuations divisible by three, forcing cancellation and a principal-unit ratio. Similarly for $V$. Together they give $[A/\bar A]=0$. For (8), nonzero valuations modulo three on both $D,\bar D$ similarly imply both $[B^2 A/\bar A]=0$ and $[B^2\bar A/A]=0$, again giving $[A/\bar A]=0$. In either case the two torsion Kummer digits then agree locally. Their difference on Frobenius is $-(v_1+v_2)$ by the calculation of $DQ$ above. This proves sufficiency including overlaps. The exact condition (6) is weaker and can be used directly.

The remaining selection problem is simultaneous approximation on the free inputs of (3) or (4) with (6) at **every** new prime ramifying in $T$. Even its solution would still require global control of the mixed threefold and the lower comparison through $N$. The single-cubic theorem in paper/normprimes.tex does not apply to the whole system. The two-norm variant in notes/reverse-twonorm.md §§1–3 permits **linear** forms in $s\bar q$ in addition to the two binary cubics, which covers the shape in (7) when $[B/\bar B]=0$. In the nonzero case the third cubic generally does not split. Any prescribed Artin classes must also meet the product conditions there. This argument has made no assumption that each projected label is separately fixed globally. Only their required difference is fixed. Requiring both labels individually in advance would be a different selection problem.
