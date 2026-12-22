# The reflected cyclic construction with 27 branch labels

Research note, 21 December 2026. This construction replaces the cyclic model of [cyclic-polarization.md](cyclic-polarization.md) when a residual system with no fixed Jacobian summand is preferable. It pairs a moving plane with its reflection in the marked plane in ordered-triple coordinates. The final quotient is by an involution, so evaluation upstairs still gives a zero-cycle of degree prime to three. It avoids treating the four old Jacobian directions as mobile.

Use the geometric cyclic model of [cyclic-lower.md](cyclic-lower.md), including [cyclic-hesse.md](cyclic-hesse.md) for the line frame. The results about the geometry hold for any smooth cyclic cubic. The elementary local prime and arithmetic applications assume the indicated marked and line hypotheses.

## 1. Construction over the original field of the marking

Take $X:T^3+G=0$ smooth, with plane branch cubic $C_0:G=0$, $J_0=\operatorname{Jac}(C_0)$, hyperplane class $H_0$. Take a transverse marked triple $P_j^0$ on $C_0$, with its given Galois action on indices $j\mapsto \epsilon(g)j+c(g)$. Write $\mathcal B$ for the abelian surface of ordered collinear triples, twisted by that index action and with the marked triple as origin. Over the algebraic closure it is the fibre
$$
                     P_0+P_1+P_2=H_0 .
$$
The rational involution $\iota$ is inversion about the origin, so $P'_i=2P_i^0-P_i$. Let
$$
 \Delta_i^+=\{P_{i+1}=P_{i+2}\},\qquad
 \Delta_i^-=\iota\Delta_i^+ .
$$
Take the mark sufficiently general that corresponding opposite curves $\Delta_i^+,\Delta_i^-$ are disjoint. Explicitly this requires $2(P_{i+1}^0-P_{i+2}^0)\ne0$. These are open conditions compatible with the Hilbert and approximation conditions.

Each of the two triples has nine common transverse intersections, over flexes of $C_0$. No member of the other triple passes through them. For $j\ne k$, $\Delta_j^+$ and $\Delta_k^-$ meet transversely in nine points, since their slope vectors in the plane of sum zero have determinant three in integral coordinates on $J_0^2$. All 54 of these mixed points are distinct. None of the sixteen fixed points $\mathcal B[2]$ belongs to any of the six curves by the disjointness condition. Blow up the two sets of nine triple points, the 54 mixed points and the sixteen fixed points. Denote the result by $\mathcal B'$. In particular the strict transforms of all six curves are disjoint.

Let $f$ be the Kummer function for the marked binary comparison, chosen regular and equal to one at the origin. Its divisor modulo three on the surface blown up just at the first nine flexes consists of the three positive collision curves, with exponent one. Write $f'=\iota^*f$. For a scalar twist $t$ form the two simultaneous covers
$$
                     u^3=f/t,\qquad v^3=f'/t .
$$
These are independent by their disjoint generic branch loci. Let $\widetilde Z$ be the normalization on the stated blowup. Equivalently first resolve the two sets of triple points, then take simultaneous covers and blow up the preimages of each remaining mixed point and each two-torsion point. At a mixed point the equations are $u^3=x,\ v^3=y$ after locally removing cubes and units. The blowup of $(u,v)$ is the normalization over the blowup of $(x,y)$: in its chart $u,v/u$ the map is the two separate cubings of these coordinates. The construction is smooth. At the two-torsion points the maps are étale. All these descriptions are geometric.

The diagonal rotation $\tau$ of $(u,v)$ has quotient $\widetilde Y$, with function field given by $s^3=f/f'$ for $s=u/v$. This is independent of $t$. The exchange involution on $(u,v)$ covering $\iota$ acts on $s$ by inversion. Define
$$
    Y=\widetilde Y/\iota,\qquad Z=\widetilde Z/\iota,\qquad Z\to Y .
$$
These are smooth projective surfaces. In detail, over $\mathcal B[2]$ exactly one local sheet of $\widetilde Y$ is fixed, the ratio-one sheet, and the other two are exchanged. On $\widetilde Z$ the fixed sheets have $u=v$. These facts can also be expressed using the canonical identification of the two original covers at a fixed point, independently of local equations. The tangent action is minus identity before the last blowups, and on the blowup the fixed sheet has the exceptional line pointwise fixed with normal character minus one. The quotients are smooth there. There are no other involution-fixed points.

At each mixed point the exceptional on $\widetilde Z$ is fixed pointwise by $\tau$. Its image $E_{jk,p}$ in $\widetilde Y$ has square $-3$, since the map from this line of square $-1$ is an isomorphism and has ramification index three. The map $\widetilde Y\to\mathcal B'$ over the blown-up mixed point instead has degree three on this line, branched at the two ends. Off the mixed exceptional lines $\tau$ has no fixed points; no new ones occur on passing to $Z$, because $(\tau^i\iota)^2=\tau^{2i}$ and the two fixed loci are disjoint. Thus $Z\to Y$ is a smooth cyclic triple cover branched exactly on 27 disjoint rational curves of square $-3$, all with the same exponent one after compatible choice of generator.

The exceptional over the marked origin on the ratio-one sheet gives a rational curve on $Y$ away from the branch. At $t=1$ it lifts on the sheet $u=v=1$. Choose a rational point on this exceptional as the new mark. Away from finitely many primes the construction has good integral models, including the exceptional mark.

For the application, a zero-cycle prime to three on the cyclic pullback of a suitable slice of $Y$ and a point on the companion $E_t$ (the plane cubic before passing to its Jacobian) suffice. Move the cycle off the exceptional and degenerate loci and lift along the degree-two quotient. It now has twice its old degree, still prime to three. The first factor is a point of the original cyclic moving cover, so evaluation with the same companion point gives the required cycle on $X$. If the point of the companion needs to be moved, use its rational divisor class of degree one and move a divisor by Riemann–Roch. No degree-three descent through the quotient is involved.

## 2. Arithmetic labels

For a mixed point take $i$ the remaining index and $j=i+1,k=i+2$ cyclically. The representative with positive collision $j$, negative collision $k$, has
$$
       P_i=P_k=a,\qquad P_j=H_0-2a,\qquad P'_i=P'_j.
$$
This yields $3a-H_0=2(P_i^0-P_j^0)$. Therefore $Q=P_i^0-a$ satisfies
$$
                    3Q=P_j^0-P_k^0 .
$$
The exchanged representative replaces $Q$ by $-Q$ when reversing $j,k$. Thus the 27 geometric branch labels after the quotient are exactly
$$
              (i,Q),\qquad 3Q=P_{i+1}^0-P_{i+2}^0,
           \qquad g(i,Q)=(gi,\epsilon(g)gQ).
$$
They form the affine torsor of cyclic-lower §3. Its translation group is the three-dimensional module $F$ of that note, isomorphic to $N[\lambda]$ in the trace frame. Full arithmetic translation image can be imposed by the Hilbert argument there. The proof below also identifies this torsor by incidence values on the new cover.

## 3. The new surface has no mod-three first cohomology

All cohomology in §§3–4 is geometric, with $\mathbf F_3$ coefficients. Write $\pi:\widetilde Y\to\mathcal B'$ for the cyclic triple map and $\sigma$ for its geometric deck generator, rotating $s$. Let $D_i^\pm$ be the six strict ramification curves on $\widetilde Y$. They are pointwise fixed by $\sigma$. Every mixed exceptional line $E_{jk,p}$ joins $D_j^+$ to $D_k^-$ and is preserved by $\sigma$.

First,
$$
 H^1(\widetilde Y)^\sigma=\pi^*H^1(\mathcal B').
$$
Indeed a $\sigma$-invariant triple torsor admits a commuting lift of $\sigma$ fixing a point above one ramification curve. The cube is a translation fixing that point, so is identity. The shift at other fixed points is constant along each ramification curve. The torsor is trivial on each rational bridge $E_{jk,p}$, and a lift there has the same translation at its two fixed ends. The bipartite graph on the six curves with edges $j\ne k$ is connected. Hence the lift fixes every fibre over ramification and the torsor descends through the quotient, étale also along those curves by the trivial stabilizer action on fibres. Conversely pullbacks are invariant. Pullback is injective by genuine ramification.

Suppose now $\alpha=(\sigma-1)\theta$ is invariant. As a class on $\mathcal B'$, $\alpha$ annihilates the images of all loops on each $D_j^\pm$ and of all paths closed by moving along these six curves and the rational bridges. Indeed $\sigma$ fixes the curves pointwise, and paths in a rational bridge with the same ends are homologous. It suffices to use any fixed pair $D_j^+,D_k^-$ with their nine bridges. Their images downstairs, after blowdown, generate the integral first homology of $\mathcal B$ by such loops.

Here are explicit details. Translate the two elliptic images in the abelian surface to meet at zero. The addition map from their product to $\mathcal B$ is an isogeny of kernel the anti-diagonal of their nine common points. Its image on first homology has that kernel as cokernel, by the universal cover of a complex torus. A path from zero to a common point $z$ in the first elliptic and one from $z$ to zero in the second lift in the product to a path ending at $(z,-z)$, since in the second segment one keeps the first coordinate at $z$. On $\widetilde Y$ close these paths by the bridges over $z$ and over zero. Their images account for the entire cokernel as $z$ varies. Blowups do not change first homology. This proves $\alpha=0$.

Since $\sigma-1$ is nilpotent modulo three, there are therefore no additional characters at all on $\widetilde Y$. Its first cohomology is exactly that of $\mathcal B$, and the exchange involution acts on it by minus identity. Taking invariants for the degree-two quotient proves
$$
                         H^1(Y,\mathbf F_3)=0 .
$$

## 4. Exactly the four affine branch relations

We show that the kernel of the map from functions on the 27 labels to $\operatorname{Pic}(Y)/3$ given by the branch curves has dimension four. The relation space is the full affine space (constants and linear functions) for the labels of §2.

### Upper bound

Given a relation, pull it to $\widetilde Y$ and write $3L=\sum c_{jk,p}E_{jk,p}$ in its Picard group, taking coefficients equal on exchanged representatives. Use the pullback of a root on $Y$, so $\iota L=L$. Then
$$
                 (\sigma-1)L\in\operatorname{Pic}(\widetilde Y)[3].
$$
This is independent of the choice of root by §3, and of the integer lifts of the coefficients. Its restriction to each $D_i^\pm$ vanishes, since these are fixed pointwise. By §3 and the Kummer sequence it lies in the part of $H^1(\mathcal B)$ annihilating the elliptic slopes of these curves. Modulo three all slopes have the same image, the diagonal $J_0[3]$ in the sum-zero plane. Thus this target has dimension two.

When $(\sigma-1)L=0$ one can linearize $L$ for $\sigma$: scale an isomorphism to make its cube identity. By twisting by integer multiples of the six ramification divisors one kills the stabilizer character all along the fixed locus. The resulting bundle descends. Thus
$$
                L=\pi^* L_0+\sum u_i^\pm D_i^\pm .
$$
Adding the $\iota$-translate expresses $2L$ in the same way with the two coefficients for each $i$ equal, say $w_i$. The pullback $\pi^*$ is injective on line bundles: a kernel element has cube trivial by norm, and a nontrivial one would produce an étale cyclic triple cover dominated by the ramified cover of the same degree. Since $\pi^*\Delta_i^{\pm,\mathrm{strict}}=3D_i^\pm$ and the pullback of a mixed exceptional downstairs is its reduced bridge upstairs, the equality for $3(2L)$ descends. Compare the coefficients in the blowup decomposition of $\operatorname{Pic}(\mathcal B')$ modulo three. The old triple-point exceptionals force $\sum_i w_i=0$. At every mixed exceptional,
$$
                       2c_{jk,p}= -w_j-w_k \pmod3 .
$$
This accounts for at most two more dimensions, giving the upper bound four.

### Fixed incidence and the lower bound

Use the map of cyclic-polarization §§1–2 to $N^\vee$ on the original surface, understood up to translation. Its integral coordinate maps for the two functionals $\lambda e_0,(1,1,1)$ are $D_0$ and $\sum D_i/\lambda$. The division characters of these two maps are pulled from $\mathcal B$ and form the two-dimensional annihilator of the common elliptic slope. Their geometric computation via ratios of flex tangents uses only the Hesse model of cyclic-hesse §1. Consequently, pullback on both factors to $\widetilde Z$ and **addition** of the two maps kills these characters: $\iota$ on $\mathcal B$ acts by minus one. The sum is invariant under exchange and its two division characters on $Z$ also vanish, by injectivity of pullback under the degree-two quotient. The same lattice calculation as in cyclic-polarization §2 therefore gives an integral map
$$
                     \Psi:Z\longrightarrow N
$$
up to translation. More explicitly the two characters are exactly the two kernel tests for lifting through $\alpha:N\to N^\vee$, and either an étale lifting or the universal property of the Albanese gives this map after choosing a geometric origin. The homomorphism descends since the linear lift through the isogeny is unique. Normalize at one $\tau$-fixed point. Then $\tau$ acts by the scalar $\rho$ on the map, by uniqueness, so all fixed curves map to $F=N[\lambda]$.

The 27 values are distinct. Projection to a single line map $f_{00}$ gives the sum of the two binary flexes with indices $j,k$ at a mixed point. These sums distinguish the missing index $i$; this follows from the collinear flex relation, or by taking the three points in a coset of a subgroup of order three. To check distinctness for fixed $i$, use the two further integral coordinates obtained by dividing the sum of the two $D_0$ maps by $\lambda$, and similarly for $\sum D_i/\lambda$. For either old map $h$, let $\alpha_h$ be its division character on $\mathcal B$. The old map vanishes on every collision component, since it is a root difference, or a sum of such differences. On $\widetilde Z$ take any two fixed exceptional curves of indices $j,k$ and connect their ends by a path along $\Delta_j^+$ downstairs, from the first mixed point to the second. The path lifts to the ramification curve of the positive factor, with any necessary closing segments along the exceptional lines. On it the positive map is zero; the increment of the chosen division of the sum is entirely the transport of the negative division torsor. The alternative path in $\Delta_k^-$ between the same two mixed points has zero negative contribution since that factor is fixed along it. In both cases paths can be lifted starting and ending over the mixed points: the cover on a fixed factor is the other cyclic cover ramified at the mixed endpoints, and the blowups merely replace the endpoints by rational exceptional lines. The maps are constant on those lines. Therefore the difference of the values of the normalized division of the sum on the two fixed curves is the character $\alpha_h$ of §3 on the closed loop made of the two paths, up to the common inversion sign from the negative factor. This is a transport comparison for the *one* negative character, not a claim that the sum character has nonzero monodromy.

By the explicit product-isogeny computation in §3, the nine mixed points for this pair map bijectively to the cokernel of the two elliptic homology sublattices. This cokernel is already killed by three. The two $\alpha_h$ are its full character basis. Thus the two increments distinguish all nine points. In fact they are affine-linear in $Q$ of §2: the difference of two mixed points in the elliptic intersection is the diagonal of $a'-a$, with $a'-a=Q-Q'$ killed by three. Together with the first coordinate this proves distinctness.

We also get the full affine identification independently of coordinate normalizations. At the initial twist, let $\tau_{\rm mark}$ be the residual marked cocycle of the cyclic slice, using a ramification point and the marked rational lift as in prym §1. Write $r$ for the induced evaluation on $P$. As in cyclic-polarization §4, applying $\lambda$ to a representative $M$ with coboundary $\tau_{\rm mark}$ gives
$$
       \iota_N^\chi\,\lambda r M=-2(D_i(p_0))_i ,
$$
where $\iota_N:N\to\mathcal T$ is the lattice isogeny of that note. Indeed every $D_i$ vanishes at the fixed curves and at the mark the two factors give identical evaluations. Hence $r\tau_{\rm mark}=-2x_{\rm tr}$ in the trace notation, with the analogous lift for the general Hesse model. The extra sign in cyclic-hesse §2 changes the rational kernel test to the character $\epsilon a$, still nontrivial by independence of $\epsilon$. The values of $\Psi$ on the labels thus give the torsor under $F$ of this class, since the projection from base pullbacks is zero. In the full-translation case, the labels of §2 and these incidence coordinates are two affine descriptions with the same geometric translation subgroup: on the kernel of the linear data each has full additive image, and the equivariant bijection intertwines all translations. More intrinsically one may use the $\Psi$-values themselves to define the affine coordinates.

For each functional on $F$, pull back the $\lambda$-division torsor for the corresponding integral map to $E$. Its scalar linearization descends on the free locus of $\tau$ to a cubic character whose local residues are the values at these fixed points up to one common unit. This follows by applying $(\rho-1)/\lambda$ to a fixed value in $E[\lambda]$; the normal weight of $\tau$ is the same everywhere. The Kummer residue sequence gives the corresponding divisor relation on $Y$. The three independent functionals and the constant relation of the cyclic cover itself give four independent relations, attaining the upper bound. Even without full arithmetic translations these are the affine functions in the incidence coordinates, and the arithmetic linear part is intrinsic from $F$.

## 5. Scalar and local generation

Let $p:\widetilde Y\to Y$ be the exchange quotient. On $\mathcal B'$ let $Z_+,Z_-$ be the two sets of nine triple-point exceptional curves, $Z_\times$ the set of 54 mixed exceptionals and $Z_2$ the set of sixteen fixed-point exceptional curves, using the symbols also for their reduced sums. Put
$$
         \mathcal H=m\Theta-b(Z_++Z_-)-dZ_\times-eZ_2,
$$
with $b,d,e>0$ and $m$ sufficiently large. Here $\Theta$ is the actual pullback of the line hyperplane class via the positive triple, symmetric **numerically** under the involution. Use $L$ on $Y$ given by the norm of $\pi^*\mathcal H$ under $p$; its pullback is numerically $2\pi^*\mathcal H$, since inversion preserves $\Theta$ in the Néron–Severi group. All classes are defined over the marking field. The norm is ample by finite pullback. On each of the 27 branch curves its degree is $6d$, as $\pi$ has degree three on each rational bridge and $p$ identifies distinct pairs.

For a high multiple $aL$ through the new mark use the complete system. The restriction of $\Psi$ to the cyclic slice gives
$$
       R:J_C\to N,\qquad s:Q\to N,\qquad r=sj:P\to N,
       \qquad I=s^\vee:N^\vee\to P .
$$
Both $I$ and $jI$ are injective at three. Indeed the characters of the division torsors for the three basis maps have nonconstant independent weights modulo constants at the 27 labels. No nontrivial combination is a pullback from the base curve. The dual isogeny argument gives the assertion, including injectivity in the quotient by the base pullbacks. It follows that $\ker r$ and $\ker s$ have component groups prime to three. The residual inclusion is $F^*=N^\vee[\lambda]\subset U$ given by linear functions on the labels, and $s$ on $U$ is the first moment into $F$ under the dual pairing. The original $T$-kernel is retained. In particular in contrast to the unreflected trace square, one does not need to remove $S_0$ from $T$.

With the product-form coordinates of the trace note the symmetric restriction map is
$$
                 rI=36a(m-b)\,\alpha^{-1}:N^\vee\to N .
$$
The inverse denotes the rational inverse of the product polarization, so the displayed map is integral. For the calculation, pull back to $\widetilde Z$, then divide by the degree two of the quotient. In the sum of the two evaluations the cross terms vanish because the separate order-three rotation on one factor preserves the numerical class and acts by a primitive scalar on only that factor. Each individual contribution uses degree three over the original surface on forgetting the other root. For that factor only its own nine flex exceptionals contribute; the remaining exceptional curves are contracted. Thus cyclic-polarization §3 gives $3\cdot6(m-b)$ times the product form per factor; the factor two in the pullback of $L$ cancels the quotient degree. This proves the formula. If $l=36a(m-b)$ then its kernel is the quotient $N[l]/\ker\alpha$ carried by $\alpha$, and is killed by $l$. These facts are useful when applying deep-glue calculations with nonprincipal factors.

Take a fixed very ample multiple of $L$ and increase $a$ through further multiples. The mark lies off the branch and the new marked exceptional is subtracted only once. All individual branch degrees are $6ad$. The old-place argument of vertex-polarization §6 applies unchanged to these $r,s$, since the evaluation has full derivative span by the positive form. It gives a bound independent of $a$ on the exponents of both old local defects. At the extra good primes of vertex-sieve §§5–6, the fixed-label test for primitivity on normalizations applies directly, with $N$ in place of its sixfold: the full set of $\lambda$ weights is present as long as each label retains a simple point. There is no common tangent-character discrepancy here. Thus the local images are surjective on the 3-parts at those places.

## 6. Full relative monodromy and local choices

The degree of $Y$ as a cover is immaterial here. All the inputs of the final section of [vertex-pro3.md](vertex-pro3.md) now hold with 27 blocks, affine space of functions of dimension four and $H^1(Y)=0$. In particular for the complete sufficiently ample system through the exceptional mark the geometric group on $T=J_D[3]$ and the letters is
$$
                  \operatorname{Sp}(T)\times\prod_{27} S_n,\qquad n=6ad.
$$
On the marked relative module the translation kernel is
$$
         \operatorname{Hom}(\mathbf F_3[\Omega]/N_{\rm aff},T)
$$
where $N_{\rm aff}$ consists of the four-dimensional affine functions on the labels. In brief, a block-constant vector annihilating all translations must admit a third root of its block divisor minus degree times the mark. Indeed the complementary action then factors through the displayed linear group, and the central minus on the symplectic part gives an invariant root. Extending the divisor over the projective incidence forces precisely a relation modulo three on the surface. The exceptional mark subtracts a multiple of three and is disjoint from the branch. Conversely every such relation supplies a root. A nonconstant vector in the annihilator would give a pair difference by subtracting a transposition, hence all differences on that block and then the whole block sum since $3\mid n$. A single block indicator is not affine. This proves the assertion by the full symplectic linear action as in the cited proof. The degree-one marked translation is independent, and the linear functions have compatible lifts by uniqueness of the division on the ambient surface. Rationality of the branch curves creates no extra restriction in this argument.

The tangency calculation of vertex-sieve §3 applies without modification, including the option to have no sign eigenvalues in $T$ at the one parity-changing collision. To see fresh ramified surjectivity directly, suppose the marked label action has a fixed origin. Choose at least one fixed letter above each fixed label, and for sign minus use exchanged pairs above opposite labels in any negative eigendirection of Frobenius. Take their differences with the origin letter or with their exchanged partner. These are moment witnesses, giving surjectivity $U^g\to F^g$ and likewise in the other grade. On the fixed affine subspace the moment vanishes, since the sum of every product of two coordinate functions over $\mathbf F_3^3$ is zero. Prescribe zero connecting values on the witnesses by the available translation kernel. The prescribed maps can be extended linearly to the full quotient by affine functions. Also kill the marked displacement at the origin letter. This gives surjectivity of the invariants of $W$ onto those of $F$ on both grades, and hence surjectivity of $r$ and $s$ on the local 3-parts at a ramified twist, as in image §5. No perfect invariant form on $F$ is needed here: the relevant branch submodule is $F^*$ and the moment target is $F$. As in vertex-sieve the prescribed coset must be the actual arithmetic one, and primes must be chosen sufficiently large for the already fixed system.

The arithmetic twisting function on $Y$ can be obtained by cubing $u+v$. This is exchange invariant and transforms by the diagonal cubic rotation. At the initial twist the rational function is $(1+s)^3 f'$ on the ratio cover and it descends to $Y$. For general twist divide by $t$ as before. It is nonzero generically and the marked value is eight at $t=1$. This also gives the local twist convention at the new mark.

## 7. Scope of the reduction

The variable geometric inputs have thus been put in the same form as the larger ordered-vertex construction. In particular the extra fixed summand of [cyclic-lower.md](cyclic-lower.md) is genuinely absent, and the label space is the affine torsor of the actual marked residual incidence cocycle. The embedding uses $N^\vee$, the projection uses $N$, and the restriction polarization has the finite lattice adjustment in §5. Arithmetic arguments that identify both by a *principal* polarization or use a nondegenerate invariant symmetric form on $F$ still require that adjustment. Nothing here assumes such an identification or proves the final Selmer switching step.

## 8. Nonprincipal substitutions for the deep-glue and intrinsic-pairing calculations

This is a dictionary for [deep-glue.md](deep-glue.md) and [prym-deep-pairing.md](prym-deep-pairing.md) under their other hypotheses. In this section restore the two grades. To isolate the variance put
$$
 A_i=(N^\vee)^{\chi^i},\qquad B_i=N^{\chi^i}=A_i^\vee,\qquad
 \delta_i:A_i\to A_{i+1},\quad \bar\delta_i:B_i\to B_{i+1}
$$
for the CM uniformizers, with $\delta_i^\vee=-\bar\delta_{i+1}$, indices modulo two. Set
$$
 H_i=r_i I_i=s_i J_i=\ell\alpha_i^{-1}:A_i\to B_i,
 \qquad \ell=36a(m-b),\qquad J_i=j_i I_i .
$$
Here $H_i$ denotes the restriction isogeny, not the notation for a finite kernel used elsewhere. It is symmetric, and $H_{i+1}\delta_i=\bar\delta_i H_i$. The inclusion kernels at the residual level are $F_i^*=A_i[\delta_i]$, the moment targets $F_i=B_i[\bar\delta_i]$. The pairing $F_i^*\times F_{i+1}\to\mu_3$ is the isogeny pairing of $\delta_i$. No invariant form on a single $F_i$ is used.

Choose $h=3^{c+2}$ where $3^c$ kills both old geometric local defects. Require $h^2$ to divide $H_i$ as a homomorphism. It suffices that $3h^2\mid\ell$ since $\ker\alpha_i$ is killed by three. The assumption that three kills the relevant Tate–Shafarevich groups is retained; for the reflected trace case it follows for both $A_i,B_i$ from the vanishing on the intermediate elliptic products by the uniformizer factorizations through $\mathcal T$. A larger fixed bound $3^b$ works on replacing $h$ by $3^{c+b+1}$.

1. All common Mordell–Weil data and pointed divisions refer to $B_i(k)$ and the $\bar\delta$ arrows. All ambient global and local torsor classes $\beta$ in the glue calculation are in $H^1(A_i)$, and their dual tests are in $B_i(k_v)$. Thus the old relevant subgroups $rP,sQ$ are subgroups of $B_i(k_v)$, as required. The glue kernel is $A_i[H_i]$; the self-dual Kummer condition is the $H_i$-Kummer from $B_i$. A class killed by $h$ lifts first into $A_i[h]\subseteq A_i[H_i]$, and the ambiguity changes its Kummer by a point of $(H_i/h)A_i(k_v)\subset 3^c B_i(k_v)$. In particular the admissible membership tests are unchanged. In the projected $g$ test, the values of $x$ remain in $T_i$ and the second summand in $A_i[H_i]$: restriction of the polarization to $\ker r_i$ has kernel $T_i\oplus I_i A_i[H_i]$ with the second pairing the inverse of the $H_i$-pairing. This follows by gluing the orthogonal complementary subvarieties, or by the same kernel and degree calculation as image §1.

2. Use the following literal presentation for the $f_i b_i$ kernel, with $j=i+1$:
$$
 \{(z,u)\in A_i[H_j\delta_i]\oplus U_i:H_i z=-s_i u\}
                      /\{(w,-J_iw):w\in F_i^*\}.
$$
The image under $\delta_i z$ belongs to $A_j[H_j]$. Applying $H_i/\delta_i:A_j\to B_i$ to it gives $-\pi_i y$ in $F_i$ for the projected $V_i$ class $y$, where $\pi_i=s_i|_{U_i}$. Explicitly $H_i/\delta_i=-(H_i/3)\delta_j$. It kills the $A_j[h]$ terms, and on a global $H_j$-Kummer for $M_y\in B_j(k)$ gives the $\bar\delta_i$-Kummer for $M_y$. Here the identity $\bar\delta_i(H_i/\delta_i)=H_j$ checks the direction. The starting cocycle $z_0$ in the presentation is a division of $M_y$ by $\bar\delta_i H_i=H_j\delta_i$. Its $H_i$ image is the required $F_i$ cocycle. For the local correction $w_v$ with $hw_v=\mathrm d u_v$ in $A_i$, take $(H_i/h)u_v\in B_i(k_v)$ and split off its $H_i$-Kummer. This leaves a cochain in $A_i[h]$.

3. In the composition pairing the small terms annihilate each other under $e_{H_i}$ since $h^2\mid H_i$. Restricting the first entry to $F_i^*$ projects the other entry to $B_j[\bar\delta_j]$ by adjointness of the factorization through $\delta_i$. More explicitly that projection is $(H_i/\delta_i)^\vee:A_i\to B_j$. Thus on an $H_i$-Kummer of $M\in B_i(k)$ it is the $\bar\delta_j$-Kummer of $M$ up to sign. For the local division decomposition write $H_i=\bar\delta_j\mu_i$, so $\mu_i:A_i\to B_j$. A difference of two $H_i$-divisions whose $\mu_i$ image is $hD$ with $D\in B_j(k_v)$ splits as $hE_1+E_2$ with $\mu_i E_1=D,\ \mu_i E_2=0$. Terms against its differential vanish for exactly the two reasons in deep-glue §4: the kernel of $\mu_i$ annihilates $F_i^*$, and the $h$ factor kills the small cochain leaving the ordinary Kummer against an ordinary Kummer. Symmetry of $H_i$ replaces the use of the principal identification throughout.

4. For the intrinsic pairing of prym-deep-pairing §§1–4 use $H_j,\delta_j,\bar\delta_j$ in the corresponding presentation with $W'_j$ in place of $U_j$. Write the $g_i a_i$ lift as $(x,z_s+\partial_{H_i} M_x)$, $z_s$ in $A_i[h]$, $M_x\in B_i(k)$. Now $z_0$ divides $M_x$ by $H_i\delta_j=\bar\delta_j H_j$ and the cochain $u$ in $W'_j$ has $d_j u=x,\ s_j u=-H_j z_0$. The correction lifting $z_s$ under $\delta_j$ takes values in $A_j[h\delta_j]$. Pair it by the isogeny pairing with $B_i[h\bar\delta_i]$, using the $h\bar\delta_i$-division of $-M_y$. Restriction to $F_j^*$ multiplies the second entry by $h$. The local cancellation with a change of the lift by an $F_j^*$ cochain is then exactly the finite isogeny adjunction. For the step at an old place involving $\delta_j\widetilde D=D$, $hD\in A_i(k_v)$, use
$$
            H_j\widetilde D=-(H_j/(3h))\delta_i(hD)
                                \in 3^c B_j(k_v).
$$
The pointed changes on $M_x,M_y$ lie in the corresponding local $B$ groups. The cup against the last change is between ordinary Kummers for the dual arrows $h\delta_j$ and $-h\bar\delta_i$. At neutral places the residual acyclicity used there applies by filtration because all constituent signs at the required Frobenius are negative for both $F$ and $F^*$.

These substitutions address the lattice issue in those two comparison calculations. They require matching the common arithmetic data on the **projection** factor $N$, which is the one carrying the marked point. They do not prove a supply of twists with those data or dispose of any separate exceptional jet tests.
