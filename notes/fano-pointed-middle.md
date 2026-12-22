
# Pointed middle lift and the scalar length-four test

Research proof for audit, 21 December 2026. Read after fano-middle-brauer, fano-middle-interpolation, fano-secondary-brauer and fano-secondary-geometry. These are two ingredients for the secondary use of the middle neighbor. The first gives the required pointed lifting at the original places, even for the full elementary rotation image. The second evaluates the exceptional self-adjoint test in the remaining second-and-third-digit scalar case. Neither asserts surjectivity of the lifting for every positive class or vanishing of all secondary tests.

## 1. Pointing by a relative primary obstruction

Use $V\times\langle\chi\rangle$, $B=\theta=0$, the independent sign, the simultaneous tangent assignment of fano-middle-brauer and $K=k(\mu_3)$ over the current field. Work in the neighbor $M'=E\oplus\chi U$, and put
$$
             x=(Na,d u),\qquad U=\langle u,v\rangle,\qquad
             N=\operatorname{diag}(-1,1,0).
$$
Letter $t$ denotes the twist, and $a$ the three positive rotation characters. Over $K$ the first digit has form
$$
        f_g u=-a_g+c_g u,\qquad f_g e=A_g e+a_g^t e\,v,
                    \qquad f_g v=c_gv .
$$
Take the normalization with $\beta(u,v)=-1$. The chosen local lift at each initially protected place is the differential obtained in fano-middle-brauer §3 by dividing the point $Q'$ on the neighbor once by $\lambda$, and the analogous threefold division supplies a four-layer Kummer lift $W$. The bottom of $W$ is the residual cocycle $x$ literally. Use an auxiliary gauge place of inert sign, trivial line action, scalar support and zero marked residue, **outside** this initially pointed set. Maintain the ray corrections from fano-middle-brauer, augmented as in §4 below when used for the secondary comparison.

We can find a twist and a global $X\in Z^1(k,J'^\chi[3])$ with these properties.
* $X$ is locally Kummer everywhere and reduces to $x$.
* At the initially protected places $X$ agrees with the indicated geometric lift modulo a coboundary from the kernel layer, allowing change of local twist identification by a deck scalar if the place contains $\mu_3$.
* All additional supports may be taken either inert on the sign with line-identity or axial rotation, or split on both with $d$ identically zero there. The original scalar $Z$ test can be maintained.

Here and below the actual local cochains may be compared over $K$; restriction of all stated obstructions to $K$ is injective. More explicitly use the two-layer sequence
$$
 0\longrightarrow M'\chi\longrightarrow J'^\chi[3]
                    \longrightarrow M'\longrightarrow0.
$$
Lift the cocycle $x$ as a global continuous cochain. Its differential has values in the kernel. Prescribe trivializations of this obstruction at the originally protected places by the indicated lifts, allowing a subspace of differences as follows. If $\mu_3$ is present, allow the single line spanned by $x$ in $H^1(k_w,M'\chi)$ after identifying signs; this is exactly the change of two-layer lift under the three deck scalars. Otherwise require zero difference. Elsewhere allow all local Kummer differences in $M'\chi$. The latter are exactly the ordinary freedom of two-layer lifts of a fixed residual class, by the isogeny Kummer sequences. Use unramified choices almost everywhere.

Poitou–Tate for the kernel module tests existence of the required lift by the relative primary obstruction evaluated on the following positive group $A^{\rm rel}$. At the originally pointed places the only condition is $\beta(x_w\cup y_w)=0$ in $H^2(k_w,\mathbf F_3)$ (at places of nonsplit sign this entire cohomology group is zero by local duality). At other places $y$ must be ordinarily Selmer. In particular every ordinary positive class is a test. The relative obstruction is calculated just as in fano-secondary-brauer §4, pairing a kernel-valued two-cocycle and its local trivializations against this dual class. It agrees with ordinary primary Cassels–Tate on ordinary tests. For every relative test there is a scalar primitive
$$
                      \partial\Phi_{xy}=\beta(x\cup y).
$$
Indeed the class vanishes locally by the definition and ordinary Kummer orthogonality, then globally by passing to $K$ and applying Brauer reciprocity. This is the reason for keeping the one-line freedom at a split place.

Cut the $E$ projection of this relative group down to inflations. At any previously good inert place with trivial line action, after scalar ramification the positive local Kummer image has zero $E$ projection. This follows from the graph with both cross columns zero in fano-middle-interpolation (7). Its projection before the switch was unramified. No new $E$ ramification there is possible. Therefore start with the finite space of all $E$ classes unramified outside the places already in use and choose enough such inert Frobenii to test every noninflation. For a detecting element over the line and sign field multiply by an involution over the negative sign with trivial line image on the finite quotient, which contributes zero to the positive $E$ characters. Use Frobenii in inverse pairs with old ray prescriptions, $d$ increment zero. Include the analogous axial places for all three axes with the prescribed $-N_i$ increments of $d$. At each axis the new $E$ projection is still unramified and parallel to that axis. Hence every surviving $E$ projection is $X_0a$ with $X_0$ diagonal. One may perform the initial negative-plane and original $Z$ cuts simultaneously. The old local twist identifications and the marked assignments are unchanged.

Subtract positive torsion Kummers to normalize all relative tests to zero reading on the gauge inertia. This does not change their obstruction since torsion tests are ordinary. Each normalized test is now
$$
                     y=(X_0 a,r u+e v).
$$
For $e=q d$ the relative obstruction vanishes by the same proof as fano-middle-brauer §§3–7. In detail the contracted cochain is the cup of the differential of the global lift of $x$ with $y$, and the local correction is the cup with the **chosen** local trivialization for $x$. The derivation of formula (6) there uses no local point on $y$ and the terms involving $r$ cancel as cochains. At fresh supports use the prescribed fixed-line witness for $x$, as allowed at ordinary places. This gives precisely that formula and its Brauer and ray cancellation also for the relative test.

For the others use the single terminal switch of fano-middle-interpolation §7 over $K$. Its active Frobenii are either trivial, gauge inertia $\tau_0$, or $\tau_0 s$ with $s$ a product of commutators in $G_K$. The relative system is preserved in precisely the same dimensions, since the old correction is zero on the entire local space and the relaxed conditions at old sites are unchanged. All normalized old classes remain literally, so together with the transported torsion Kummers they account for every new test. The scalar $d$ is zero at every new prime. The relative obstruction varies by the same formula (8) of fano-interpolation: the global differential changes by the scalar cup with $x$, the correction primitive by the scalar cup with $\Phi_{xy}$, the old local terms cancel by the cube identifications, and the new ones use that $x,y$ vanish there. This calculation is valid because the same scalar primitive exists and the prescribed old lifts are transported. Its possible changes are thus the evaluations from (12) of fano-middle-interpolation on normalized tests, up to a common nonzero factor. The middle contribution is zero since $NX_0$ is symmetric. The annihilator consists precisely of the classes with $d\wedge e=0$ on $G_K$, hence $e=q d$ since $d\ne0$ by the inert axes. We have just shown vanishing on that annihilator. A single choice therefore kills the relative obstruction on all tests and proves the assertion.

## 2. Scalar hypotheses and the four-layer class

Return for the geometric construction to the field before choosing the tangent quadratic extension, adjoining $\mu_3$ as usual. Use the hyperbolic neighbor lattice $T'=T_3(J')\otimes\chi$, with Hermitian form conjugate-linear in the first variable. In $T'/\lambda^4$ write $e_9$ for a fixed unit times the coefficient of $\lambda$ in the form, modulo nine, with $\lambda^2=-3$. The similitude over the sign field is the cyclotomic character $\kappa$ in $\mathbf Z_3^\times$. Write $R_g$ for the action on $T'$ and $\rho_g=(R_g)_{u,u}$. Use the following hypotheses on top of $B=\theta=0$:
$$
 (R_gv)_E\equiv0\pmod{\lambda^4},\qquad
 (R_gv)_v\equiv\rho_g\pmod{\lambda^3}\qquad(g\in G_K).           \tag{1}
$$
Thus the gauged second $v$-to-$E$ and the third $v$-to-$E$ digits vanish and the two diagonal second digits agree. Use the constant isotropic lifts. A gauge by $v\mapsto v-\lambda w+O(\lambda^2)$ eliminating the second $v$-to-$E$ digit must be accompanied by the adjoint isometry and the corresponding recalculation of the third digit. The present statement assumes (1) in the chosen coordinates.

Isotropy gives $(R_g v)_u\in\lambda^3$ since its first digit is zero and its second digit is forced zero by the norm. Orthogonality against $R_ge$ therefore gives $(R_ge)_u\in\lambda^4$ for every $e\in E$. Also $(R_g u)_v$ has order at least two. Consequently $\rho_g$ is multiplicative modulo $\lambda^5$. Pairing $R_gv$ with $R_gu$ gives
$$
               \overline{(R_gv)_v}\,\rho_g=\kappa_g
                                  \pmod{\lambda^5}.
$$
Thus $\bar\rho_g\rho_g=\kappa_g\bmod\lambda^3$, which for these rational scalars gives the congruence modulo nine. This also implies $(R_gv)_v=\rho_g\bmod\lambda^4$. Define
$$
                \vartheta_g=(\bar\rho_g\rho_g-\kappa_g)/9
                                    \pmod 3 .                    \tag{2}
$$
It is a character, since multiplicativity modulo $\lambda^5$ gives multiplicativity of the norm modulo $27$. It is unchanged by scalar twisting. One may take the coordinates compatible with the finite involution over the negative sign through this precision, so conjugation sends $\rho_g$ to $\bar\rho_g$ and $\vartheta$ extends to the ground field. Equivalently this compatibility follows by choosing the initial lifts with the order-two element acting by the sign matrix and coefficient conjugation: lift the residual hyperbolic basis by averaging under the involution in the finite quotient, then normalize the Gram matrix by successive symmetric corrections respecting the involution. If starting from the inner second-digit exception, the order-one adjustment of $v$ there respects this involution because both $\lambda$ and $v$ have negative sign. We assume this gauge in (1).

Take $\Pi:u\mapsto v$ zero on $v,E$, self-adjoint, with reduction $P$ on the two layers. It commutes through three layers by the congruences just proved. Over the sign field its order-three commutator coefficient sends $u$ into $u$, $E$ to zero and $v$ into $v$. At any tangent-direction point take the four-layer cocycle $W$ from §1. It reduces to $x=(Na,d u)$ with zero $v$ coordinate. Thus
$$
                      \mathcal F(W)=\tfrac12 e_9(W\cup\Pi W)       \tag{3}
$$
is a cocycle: its differential contracts two copies of $x$ with that commutator and is identically zero. Concretely $w=W_u$ is a cocycle for $\rho\bmod\lambda^4$, since the residual $v$ coordinate is zero, and
$$
        \mathcal F(W)(g,h)=
                 \frac{\epsilon}{2} [\bar w_g\rho_g w_h]_\lambda ,
                                                                  \tag{4}
$$
where brackets denote the $\lambda$ coefficient and $\epsilon$ is a fixed unit absorbing the minus sign of the hyperbolic pairing. Here multiplication by $\Pi$ is performed before transporting, and (1) makes the formula exact modulo nine.

This gives a single class on the function field of the tangent-direction surface $Q$ over the sign field with parameter $t=F(w_1)$ for the chosen direction generator $w_1$. Changing the geometric lift $Q_0$ under $\hat p$ in fano-middle-brauer §3 adds a constant multiple of the residual $u$ point to $Q'$. Dividing this difference by $\lambda^3$ changes $W$ by a coboundary of a vector reducing to a multiple of $u$. Its upper coordinate changes by an ordinary $\rho$-coboundary, since the vector has zero residual $v$ coordinate. Other division choices preserving $Q'$ likewise add coboundaries from $\lambda T'$. Formula (4) is unchanged in cohomology by these changes, since $\bar\rho\rho=\kappa\bmod9$. Multiplication by the deck scalar also preserves it. Thus the construction is independent of all choices, and is unramified away from the branch by the same finite étale argument as in fano-secondary-geometry §3. It can be calculated using the indicated lines over any field where the tangent data are defined.

## 3. Exact branch and fresh-site residue

At a generic branch valuation, or at an auxiliary good place with chosen fixed-line witness, use the fixed line of height $l$ in fano-middle-brauer §4. After the untwisting extension, the formal group correction to the point and its divisions is uniquely divisible and contributes nothing. Consequently $W$ is the differential of the vector represented by
$$
                      \lambda^{-5}(l u+\lambda m_E).
$$
In the four-layer coordinates, the scalar part of this differential is
$$
                         w_g=l\,(\rho_g-1)/\lambda
                                          \pmod{\lambda^4},       \tag{5}
$$
because the $u$ row from $E$ has order at least four. Integral choices of $l$ suffice. Let $\tau$ be a tame generator and $s=\rho_\tau$ the corresponding deck scalar. If $s=1$ the data are unramified. Otherwise $s$ has order three and $[s]_\lambda\bmod3$ is a fixed nonzero unit times the normalized scalar ramification exponent.

For precision one must account for the nontrivial action on $\mu_9$. The residue detected on a residue-field element $g$ with a chosen unramified lift is, in additive notation, the defect of the relation
$$
                   \widetilde g\widetilde\tau
                       =\widetilde\tau^{\kappa_g}\widetilde g
$$
in the extension defined by the 2-cocycle. This follows by lifting the pro-three tame inertia generator to split the extension over that procyclic inertia and evaluating the crossed action of the residue group. The exponent is the cyclotomic character and the defect is independent of the lift of inertia because it is also the action on the coefficients. In our formula the finite data factor through inertia of order three with central image. Thus with the canonical section of the cocycle extension the defect is
$$
   \mathcal F(g,\tau)-\mathcal F(\tau,g)
        -\frac{\kappa_g-1}{3}
                     \left(\mathcal F(\tau,\tau)
                             +\mathcal F(\tau^2,\tau)\right).
$$
The quotient by three in this formula is in $\mathbf Z_3$, before reduction.

By (4) and (5), using $\lambda\bar\lambda=3$,
$$
\begin{aligned}
 \mathcal F(g,\tau)-\mathcal F(\tau,g)
     &=\frac{\epsilon l^2}{2}[s]_\lambda
                              \frac{\bar\rho_g\rho_g-1}{3},\\
 \mathcal F(\tau,\tau)+\mathcal F(\tau^2,\tau)
     &=\frac{\epsilon l^2}{2}[s]_\lambda.
\end{aligned}
$$
For the second equality use $-(s-1)^2=3s$ and $(1-s^2)(s-1)=-3$. Thus the actual defect in $\mu_9$ coordinates is
$$
                      3\,\frac{\epsilon l^2}{2}[s]_\lambda
                                   \,\vartheta_g .               \tag{6}
$$
It lies in $\mu_3$. Omitting the inertia-cube correction would incorrectly retain the entire cyclotomic term. With the usual residue convention (6) gives the same scalar multiple of $l^2\vartheta$ times the scalar ramification exponent for geometric divisors and local valuations. This calculation uses compatible generators, or equivalently the scalar cup residue normalized by the same action of $\mu_3$.

At a fresh ramified place the actual local $X$ need only be a Kummer lift of $x$. The Kummer images for the two layers and one layer project isomorphically there: all rational three-primary torsion is killed by $\lambda$ by scalar inertia, and local reduction away from three identifies the quotients with those on this torsion. Thus $X$ differs from the geometric two-layer lift by the differential of a vector whose residual value is invariant locally, because the residual cocycle agrees literally. Lift this change to the four layers. At an inert place the invariant lies in $E$ and makes no change to (4) in cohomology. At a split place with $d=0$ take $l=0$ and (5) is zero. The upper cocycle from the change is a $\rho$-coboundary plus terms of order at least three (from the residual $v$ entry), so its quadratic class (4) is zero. More generally when $l\ne0$ at a split place, either a pointed match or vanishing of the third $v$-to-$u$ digit there suffices. We make no assertion for arbitrary unpointed split places of nonzero marked residue with nonzero third $v$-to-$u$ digit.

## 4. Simultaneous correction and Cassels–Tate conclusion

Include both $\xi$ of fano-middle-brauer and $\vartheta$ in the initial ray data. The two desired invariant sums, in the order-three normalization of (6), have fresh contributions of the same form $l^2\xi$ and $l^2\vartheta$ times the ramification exponent up to fixed nonzero factors. Although (3) is initially a nine-torsion class on $Q$, the normalized arithmetic sum is in the subgroup of order three: multiply (3) by three and use (6), purity and the pushforward Brauer evaluation on both directions. This reasoning is over the sign field, summing both lifts of a split place or the restriction to the quadratic completion at an inert place. As in §5 of fano-middle-brauer the extra common factor two does not matter.

For any linear combination whose normalized residue character $b$ is a combination of the $a_i$, say $b=\sum b_i a_i$, subtract the scalar cup
$$
                              t\cup\sum b_i N_i^2 a_i
$$
in the same normalization. The corrected class has zero residues above every divisor of the original cubic surface by (6) and $l=-N_i$ on an axis. Its norm to the original surface and then down the sign field is a Brauer class by purity. Thus the corresponding combination of the sums is forced zero by the Brauer–Manin test, exactly as in fano-middle-brauer §6 Case A. Fix the initial protected set large enough for these finitely many classes. For independent directions modulo the $a_i$ use triples of inert identity-line places with the same ray class and $l=0,1,-1$. They preserve both original ray prescriptions, while their joint increments in the two invariant sums span the image of $(\xi,\vartheta)$ on the kernel of $a$. This image is exactly the annihilator of the preceding relations. Consequently one can achieve both zero sums simultaneously. Duplicate triples in sets of three if a detecting prime is needed. Later inert inverse pairs with equal $l$ contribute opposite values, and places of zero marked inertia contribute zero. Each comparison is compatible with transport of previously chosen geometric points.

Finally suppose that $X$ has the pointing of §1 and that $PX$ is Selmer for $J'^\chi[3]$ as well. Lift $X$ globally as an arbitrary cochain $\widetilde X$ in $J'^\chi[9]$. Its projection is literally $x$, so the commutator contribution to the differential of (3) is identically zero. Use local Kummer lifts $W$ of $X$, adjusting them by kernel coboundaries and scalings at the pointed sites, and as in §3 at fresh sites. At unramified good sites choose unramified lifts. The computation (3) of fano-secondary-brauer §2 applies with zero correction primitive. Indeed its only use of the fixed residual cocycle was to identify the commutator term in the two differentials, both zero here. It follows that
$$
              \operatorname{CT}_{J'^\chi}(X,PX)
                     =\pm\sum_w \operatorname{inv}_w\mathcal F(W_w)=0.
$$
We have identified the sum after the quadratic sign restriction, which suffices by odd primary order. This does **not** remove the requirement that $PX$ be Selmer or treat an arbitrary pointed condition changed by a subsequent operation. For $Y=PX+\lambda z$ a further term may be present even if $PX,Y$ are both Selmer, since a kernel-layer class $z$ belongs to the negative primary and need not lift through $\lambda$.


## 5. Relaxed negative observations eliminate the correction

We now allow the zero-output middle observations of fano-grid-third §2, under (1), and consider $Y=PX+\lambda Z$ a Selmer lift of $d v$. Choose the literal matching of reductions on the full group, so $Z\in Z^1(k,M'\chi)$. Normalize $X,Y$ to have zero gauge inertia as detailed below. Then every exceptional direction $Z$ in the sense of fano-grid-third (8), even after adding any linear combination of ordinary normalized negative classes to it, **must be zero in cohomology** with the following preparations.

At initial old places allow all local conditions in the negative grade, and elsewhere impose the ordinary negative Kummer condition; call this enlarged Selmer group $B^{\rm rel}$. Its gauge complement $B^{\rm rel}_0$ is given by zero inertia at the chosen gauge. These are finite spaces. Indeed the initial places for relaxation are fixed before the later inert cuts. Keep them distinct from all fresh supports, and never relax this negative system at the later auxiliary sites.

First eliminate pure $U$ classes of $B^{\rm rel}$ by inert tests. Their coefficient module is two copies of the trivial representation. Any such class is unramified at a fresh inert site since the coefficients are trivial there and its residue characteristic differs from three, while the new negative Kummer graph intersects the unramified subspace trivially. Thus the tests shrink the possible pure $U$ classes to zero. First use line-identity primes to reduce to inflations and then the three axes. Each pair with inverse Frobenius on the protected ray and all tested data retains the required ray and fixed-row corrections. The negative classes with zero $E$ projection over $L$ are precisely these pure $U$ classes because the negative $E$ characters have negative sign and the rotations have positive sign. Therefore the $E$-readings span the entire dual of $B^{\rm rel}_0$, including classes which need not be locally Kummer at the initial old places.

Make ordinary triangular observations on **all** $B^{\rm rel}_0$, recording private $E_-$ values. There is no need for positive $E$ observations if all positive $E$ projections were first cut to inflations, even under the relative conditions of §1. Each ordinary negative class may be included as part of the chosen basis, and the entire operation uses literal $E_-$ word blocks with no action on positive $E$ or either scalar plane. Require $\xi=\vartheta=0$ on the actual split sites. This is possible because the requested digits and $E_-$ readings are of negative sign, so their defining types may be taken in the simultaneous kernel, and the gauge inertia has both characters zero. Keep all previously required scalar systems and the $J''$ first layer by using invertible zero-output observations in those systems too, as in fano-grid-third §2. The other steps of the ordinary preparations are unchanged. In particular the old freedom on $B^{\rm rel}$ is respected: the effective correction is zero on the **entire old local space**, regardless of whether the initial conditions were Kummer or relaxed. The positive continuation of an inflated-middle class has only $U$ changes. Zero input on the positive $E$ projection over $L$ forces zero $E$ response at every physical site because the scheme on these modules is block diagonal. The earlier gauge and axes are untouched.

Two minor refinements of §1 are necessary.

1. At each of these new split sites require partial pointing: among the allowed differences $\lambda z$ of lifts at that site, allow only negative first-layer Kummer differences $z$ whose $v$ coordinate vanishes as a class. This is the inertia condition $m_v=0$ from §3, since the local first Kummer graph on the $U$-plane is scalar and block diagonal. The relative positive condition enlarges from ordinary by **pure $u$** local classes only, by local duality. In particular $\beta(x\cup y)$ still has zero local class since $x_v=0$ in the sense of the coordinate $v$, and there is no enlargement on $E$. Thus the relative positive $E$ projection remains inflated and every test has diagonal middle, exactly as before. For precision, even if this partial relaxation adds new positive classes, its effect on their $E$ projections is zero: the local $E$ system at every added site is unchanged, and the invertible zero-output operation applies to the pure projected $E$ system, allowing full initial old conditions on $E$.

2. At the gauge itself require the zero local lift through two layers modulo kernel coboundary. The residual class $x$ is literally zero there over the sign field; its assigned point for the relative test calculation can be zero, since $a=d=0$ and the cochain equalities of fano-middle-brauer (5) then hold with zero local lift. The relative condition for positive tests here becomes unrestricted, which still admits normalization by subtracting torsion Kummers. Their inertia must be in $U$ by the sign, and their $E$ component at the gauge is unramified. In making the initial inert tests, include this gauge among the already chosen places, so the required positive $E$ inflation still holds. This arrangement gives $X(\delta)=0$ on the gauge inertia without changing any pointed local condition. For $Y$ the same normalization is made by a coboundary as in fano-grid-third §3, which does not affect its Kummer membership.

With these refinements perform the terminal commutator change in §1, simultaneously setting the ordinary negative matrix to any allowed alternating form by the ordinary private readings. This causes no conflict: the positive tests with zero gauge reading and the negative relaxed tests with zero gauge reading all persist, since the new Frobenii are trivial on them and the old effective correction vanishes also for both relative systems. The ordinary negative-private commutators vanish on the **marked positive row** as well. Here is the necessary check in the presence of the partial relaxation of item 1. Every positive relative $e$ coordinate belongs to the scalar $v$ system ordinary at the observation sites and unrestricted at all earlier sites. Indeed item 1 only enlarges $u$ there, and the $U$ graph is scalar. The earlier set for this assertion is that just before the triangular observations. The recorded private negative elements read zero on **the entire scalar system** by the invertible triangular operation with vanishing recorded block on positive $U$, independently of the old conditions on that scalar system. Thus each such element kills $e$ on every relative test, kills $d$ on $x$, and has zero rotation. Formula (12) of fano-middle-interpolation then gives zero change of the positive marked row upon using it in a commutator. Use arbitrary commutators first to kill the relative marked row, then add the negative-private commutators to set the ordinary negative matrix. This also shows that these markers kill the residual field $L_1$ of fano-grid-third §4, including every pure positive $v$ class, since all the above scalar coefficients are characters of negative sign.

Finally $Z$ is indeed an element of $B^{\rm rel}_0$. At good unramified primes $PX$ is unramified. At all fresh ramified primes $PX$ itself is locally Kummer: work over the sign field, so $P$ commutes with the action through three layers by (1). All three-primary rational points away from three are in the first layer by scalar inertia, so local two-layer Kummers are represented by differentials of $\lambda^{-3}m$ with residual $m$ rational. Applying $P$ gives the differential of $\lambda^{-3}\Pi m$ and is again locally Kummer. This descends by degree prime to three. Consequently the local preimage property for the kernel layer shows that $Z$ is ordinary at every place other than the initial old set. Its gauge reading is zero by normalization. This argument does not require $PX$ to be locally Kummer at the initial old places.

If a combination of the correction $Z$ and ordinary negative tests has all quadratic readings (8) of fano-grid-third zero, use its private $E_-$ elements in $G_{L_1}$ and an element $g$ with $Na_g\ne0$. Private readings of arbitrary vectors in $E$ show that this combination is cohomologically zero, by the injectivity of the observations on $B^{\rm rel}_0$. Hence either the correction is quadratically independent modulo the ordinary tests, or the corrected exceptional lift may be taken exactly as $PX$ in cohomology and is automatically Selmer. In the latter case §4 supplies the required zero constant for that test. This resolves the correction issue under the stated assumptions, independently of whether the second-neighbor exponent hypothesis is attained.


## 6. Third digit from the bottom line, when the diagonal second digits agree

We extend §§2–5, retaining the scalar diagonal condition but assuming only
$$
                (R_g v)_E=\lambda^3 k_g\bmod\lambda^4 .
$$
The second $v$-to-$E$ digit has been gauged away. Here $k$ is an ordinary **positive** character with values in $E$: additivity is by multiplication using the vanishing of all lower $E$ terms and of the $u$ term through order two, and the signs of $\lambda^3$ and $v$ cancel. It is unchanged by scalar twists. Require $k=0$ at all active *split* observations, which is possible together with $\xi=0$ since the digits and required $E_-$ readings have negative sign. The commutator and gauge-inertia sites automatically have $k=0$. The commutator $R\Pi R^{-1}-\Pi$ for the constant $u\mapsto v$ still has order at least three: the earlier argument for $\rho_v=\rho_u\bmod\lambda^4$ uses only order at least three in the $E$ entry, since the $E$ component of $R u$ has order at least one. Thus §5 still eliminates every exceptional correction.

For use below, write the order-three coefficient of the commutator for the modified integral map
$$
                      \Pi=P_0+\lambda^2 S,\qquad
           P_0:u\mapsto v,\qquad S=S^t\text{ on } E
$$
as $C_g$, over the sign field. Here $P_0$ is zero on $E,v$, and $S$ zero on $u,v$. Direct multiplication gives
$$
 \begin{split}
 C_g u&=k_g+S a_g+h_g u,\qquad C_gv=-h_gv,\\
 C_g m&=[A_g,S]m+(k_g+S a_g)^t m\,v\qquad (m\in E).
 \end{split}                                                       \tag{7}
$$
The last coordinate follows also by skew-adjointness. The term $h_g$ is the third $v$-to-$u$ digit. All these entries are independent of the scalar twist.

There are two useful general cochain facts.

* The differential of (3) is the contraction of $x\cup C\cup x$ up to a fixed nonzero scalar in order-three coefficients. For any fixed global primitive of this contracted cocycle, the relative calculation of fano-secondary-brauer §2 identifies the sum of (3) minus the primitive with $\operatorname{CT}(X,PX)$ up to a common sign when $PX$ is Selmer. When changing the twist while keeping $x$ literally unchanged we may keep the very same primitive.
* If the chosen four-layer lift at one place changes by a coboundary $\partial m$ with $m$ reducing to $m_0$ over the sign field, the resulting local change, modulo a coboundary and in the same normalization, is
$$
               -\tfrac12\{\beta(m_0,C\cup x)
                                +\beta(x,C m_0)\}.               \tag{8}
$$
Indeed apply the cup differential rule to the two mixed terms of (3); the pure term contributes nothing since $\partial m$ has zero reduction over the sign field. All reductions are constant coefficient vectors here. In particular at a fresh scalar-ramified prime with marked residue $l$, changing the two-layer target by the coboundary of $m_0\in E$ changes the local invariant by a fixed nonzero factor times
$$
                            l\, m_0^t(k_q+S a_q).                \tag{9}
$$
The inertia contribution of $C$ is zero. At an inert prime the unramified quadratic extension to the sign field multiplies ordinary-character readings by two, the same common factor at all such primes. At the split observation sites with $a=k=0$, (8) is zero whenever $m_0$ has no $v$ component, precisely the partial pointing of §5. At an inert site with $a=k=0$ the allowed arbitrary difference is automatically of this form. At a terminal split site with $x=0$ the contribution of (3) itself is zero because one may take $X$ locally a coboundary there and use integration by parts as in fano-secondary-geometry §4. A primitive fixed before the terminal switch has trivial local invariant at its new unramified sites.

We may normalize the PT targeting more precisely at a finite list of distinguished inert primes while preserving all previously attained conditions. Start with an actual lift $X$ from §5 and take its local values as the new targets at the distinguished places, modulo kernel-layer coboundaries. In testing a change of these targets the dual at these places is the entire local positive space. Every positive $E$ component is still unramified there by the sign; the relaxation therefore does not prevent cutting its global projection to inflations by **other** inert identity-line tests. In the initial preparation, choose the needed distinguished places first and then use enough such other tests. Even for the enlarged system every normalized relative positive test then has middle $X_0 a$ for a matrix $X_0$ which need no longer be diagonal. The other positive preparations, including the pure $v$ scalar observation condition of §5, persist for these relaxed tests. At an inert place the local cup against $x$ still vanishes by $H^2(k_w,\mathbf F_3)=0$; the relative primitive always exists.

Changing a local two-layer target by the coboundary of a lift of $m_0\in E$ with $m_0\perp a_q$ shifts the relative primary obstruction against such a test by a common nonzero factor times
$$
                             m_0^t X_0 a_q.                      \tag{10}
$$
Indeed the normalized kernel-layer Kummer difference has inertia $m_0$ and vanishing unramified $U$ projection by the first-digit formula and $m_0\perp a_q$. The unramified $E$ coordinate of the positive test is $X_0a_q$ and its scalar $U$ characters pair trivially with this difference. Formula (10) follows by the tame cup pairing.

### Case A. $k$ is nonzero on the line-and-sign field

Use $S=0$ and add an inert identity-line inverse pair on which $k$ is nonzero with $l=1$ at both. This is possible by its being an ordinary character nonzero on the line kernel; include its readings in the joint finite quotient. Use all scalar-ramified inert sites with $l(k_q+S a_q)\ne0$ as the distinguished list. Extra inert identity-line tests for the $E$ cut have $l=0$. Change $m_0$ at just the first selected prime with $m_0^t k_q\ne0$. There is no obstruction (10). Thus the three multiples of this change give global lifts for the same twist, same initial pointing and same assignments at every other distinguished site. At the initially protected places the possible local identification changes are deck scalings and do not affect (3). The fresh local conditions on $PX$ do not change, by the argument at the end of §5. If $PX$ is ordinarily Selmer, (9) gives all three values of its secondary pairing with $X$; otherwise §5 has already disposed of the exceptional test.

### Case B. $k=C_0 a$ for a nonsymmetric matrix $C_0$

Choose the marking so the two nonzero diagonal entries of $N$ are at $i,j$ with $(C_0)_{ij}\ne(C_0)_{ji}$. The change is a cyclic rechoice of diagonal representative modulo scalars, as in fano-diagonal-partners §1. Choose a symmetric $S$ such that $N(C_0+S)$ is symmetric: solve each off-diagonal equation separately since $N_i-N_j$ is always invertible for distinct indices. Put $M=C_0+S$. By (7), up to fixed factors the contraction $x\cup C\cup x$ is a sum of the fixed constant contraction involving $[A,S]$ and
$$
               a^t N M a\,d - d\,a^t M^t N a .
$$
The latter has primitive $Qd+dQ$ with $Q(g)=-a_g^t N M a_g/2$. The constant contraction has a primitive over the original sign field and can be included in the old data. In fact for the variation below one only needs **some** primitive fixed prior to a new terminal switch, since the marked residual cocycle does not change. The explicit choice verifies that every fresh terminal site is unramified.

Distinguish all ramified inert axial sites with $l\ne0$. Choose one place each with $a_q=e_i,e_j$ (include these in the initial list before the final inert cuts). At these two places change the targets, using respectively
$$
                         m_i=-N_j e_j,\qquad m_j=N_i e_i .
$$
Their contribution (10) against any enlarged relative test is proportional to
$$
                       N_i(X_0)_{ij}-N_j(X_0)_{ji}.             \tag{11}
$$
This is exactly the middle commutator functional of §1 evaluated at two rotations with $a=e_i,e_j$. Take the positive-sign part of the two evaluations on $G_K$, so that $d$ and all other negative-sign scalar characters vanish there. A terminal switch with the appropriate multiple of this commutator cancels (11) on the whole enlarged relative group. If necessary restore the negative ordinary matrix by the negative-private commutators of §5, whose contribution to the positive marked row remains zero on the enlarged relative group. All previous scalar and first-layer controls persist by the same identity type calculation. In particular all three multiples of the target changes give global pointed lifts on twists with identically the same residual $x$. The simultaneous preservation of any additional **second-neighbor** primary controls, if required, is a separate matter.

The difference of the secondary sums for the first target change is, by (9), proportional to
$$
                         N_iN_j\{(C_0)_{ji}-(C_0)_{ij}\},
$$
which is nonzero; $S$ drops out because it is symmetric. Here all old restrictions are transported via local cube scalings, at other distinguished inert primes the assignments remain fixed, and all remaining fresh contributions are unchanged by (8) or the zero-mark terminal calculation. The same primitive is used throughout. Consequently there is again a choice with the desired zero secondary value if $PX$ is Selmer.

### Case C. $k=C_0 a$ for a symmetric matrix $C_0$

Use $S=-C_0$. Then (7) has no $E$-to-$v$ or $u$-to-$E$ term. The differential of (3) is constant, given entirely by the $E$ contraction
$$
                   (Na)^t\cup [A,S]\cup(Na).
$$
The commutator removes the scalar twist in $A$. Subtract a fixed primitive over the initial sign field. Invariance under every change of division with fixed residual point follows from the integration-by-parts identity (8) with $m_0=0$. Changing the intermediate lift $Q_0$ changes $m_0$ by a multiple of $u$ and still gives zero in (8), since neither $x$ nor $Cx$ has a $v$ component. Hence the corrected class is defined on the tangent-direction field as in §2.

For clarity we give the residue in this more general situation without assuming that $\rho$ separately acts on the upper coordinate. Let $r=l u+\lambda m_E$ and regard $W_g=(R_g-1)r/\lambda$ as in §3. At scalar inertia $s$ and unramified lift $g$ with action $R$, direct sesquilinearity gives
$$
 \mathcal F(g,\tau)-\mathcal F(\tau,g)
 =\frac{\epsilon_0}{6}
      [(s-1)\{(\kappa_g-1)H(r,\Pi r)-H(r,[R,\Pi]r)\}]_\lambda ,
$$
where $H$ is the Hermitian form and $\epsilon_0$ the Weil normalization before absorbing the hyperbolic sign. Indeed use $H(Rr,R\Pi r)=\kappa_g H(r,\Pi r)$ and $s\bar s=1$ in the two terms. The correction from the inertia cube is exactly the first term on the right by the computation of §3 with $H(r,\Pi r)$ in place of the scalar norm. The old constant primitive is unramified.

Write $[R,\Pi]=\lambda^3 C+\lambda^4 D\bmod\lambda^5$. Since $Cu\in\langle u\rangle$ and $C(E)\subset E$,
$$
                 H(r,[R,\Pi]r)=\lambda^4 l^2 H(u,D_g u)
                                                       \pmod{\lambda^5}.
$$
The scalar $\vartheta'_g=H(u,D_g u)\bmod\lambda$ is an ordinary character independent of twisting. For additivity use $[R_gR_h,\Pi]=R_g[R_h,\Pi]+[R_g,\Pi]R_h$. The cross terms on the $(u,u)$ pairing are zero since $f u\in E+\langle u\rangle$, $Cu\in\langle u\rangle$ and $C(E)\subset E$. The same vanishing handles scalar twisting; even order and the sign-compatible basis give the positive sign. Thus the residual defect is the same normalized multiple of $l^2\vartheta'$ as in (6). Use the simultaneous corrections of §4 with this character. The split observation sites may be required to have $\vartheta'=0$ by sign, and their partial $v$ pointing makes (8) zero. All fresh inert sites use only $m_0\in E$, for which (8) vanishes locally: $Cu\in\langle u\rangle$, $C(E)\subset E$ and the inertia component of $C$ is zero. This proves the claimed exceptional value also in the symmetric case, subject to the original assumptions on the primary controls.
