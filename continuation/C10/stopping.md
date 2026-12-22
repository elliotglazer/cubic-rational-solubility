# C10. A scalar test for a first-layer stop in the ordered H3 case

The notation here follows notes/h3-mixed-terminal.md, notes/h3-flag-lifts.md and paper/cmaxesell.tex in cubic-rational-solubility. The criterion is conditional. It identifies a numerical obstruction to this particular stop as well as the systems that have to be controlled.

## Setting

Over a number field $k$ of degree prime to three containing $D_1$, assume $\zeta\notin k$ and retain the full group $H_3\rtimes C_2$ of the flag note. Put $\chi$ for the cyclotomic sign. Its involution acts by $(-1,+1,-1)$ on the graded pieces of
$$
 U\ \subset\ V=U^\perp\ \subset\ M=J[\lambda]=(\chi T_3 J)/\lambda ,
 \qquad M/V=U^*,\quad V/U=\mathbf F_3,
 \qquad U\simeq\mathbf F_3(\chi)^2 .
$$
The positive unipotent action and the mark are as in the flag note, with independent odd characters $\alpha=[q]$, $\psi=[P]$. Use actual primitive elliptic axes $w_i$ with reductions $w_1=u,w_2=u+z,w_3=u-z$ in $U$. Here $u$ denotes a vector, unrelated to the rational parameter of result.md. Use one scalar twist everywhere and write $t$ for its normalized common first digit. Assume $t,\alpha,\psi$ independent, as occurs with new scalar inertia. On the elliptic axes use the odd first kernels. The torsion and projection classes respectively are, up to nonzero multiples,
$$
 m_i=t-\alpha,\ t+\alpha+\psi,\ t+\alpha-\psi,\qquad
 b_i=\psi,\ \psi+\alpha,\ \psi-\alpha.
$$
Use $A=\operatorname{Sel}(M)$, $B=\operatorname{Sel}(M\chi)$ for the actual first-isogeny Selmers on the original fivefold. Assume $\eta\in A$.

Assume that all old places including those above three and infinity split on $\chi$. Outside the old set take good unramified conditions, except at new scalar ramification sites of split sign and trivial line action, and exactly three new good sites where the sign is negative and the line Frobenius is an involution of the indicated type. At each of these sites the original good model and its first two division layers were unramified before scalar twisting. The scalar inertia has order three. These assumptions allow a new place of either kind in the six-factor step, counted in the final number of three.

On the pullback to $U$ of the local condition on $M$, denote the dimension by $\ell_U(w)$. Define
$$
        d=\sum_{w\ {\rm old}}(\ell_U(w)-2).
$$
This is the old local index of $J\to J/U$. Define $A_T$ using $M/V=U^*$ with **projected local conditions** from $A$, and write $r=\dim A_T$. In particular a global class in this latter Selmer need not a priori lift to a global class on $M$. For $A_U$ use the inverse images of the actual local conditions on $M$ under $H^1(U)\to H^1(M)$, including local coboundaries in the image. Use the analogous $B_T,B_U$ on the opposite sign.

## Middle scalar system

At each place take the preimage of the $M$-Kummer space in $H^1(V)$, then its image in $H^1(V/U)$. Call this additive local condition $L_w$. The analogous opposite local image is its exact orthogonal $L_w^\perp$ on $\chi$. To check this, write a perpendicular using local duality, first pulling back along the projection $V\to V/U$. The orthogonal to an inverse image is the image of the dual condition in $H^1((M/U)\chi)$. A class here coming from $H^1((V/U)\chi)$ has zero projection to $H^1(U^*\chi)$, so the class in the opposite $M\chi$ condition lifts to $H^1(V\chi)$. Its middle image differs from the desired class by a coboundary from $H^0(U^*\chi)$, which can itself be lifted in $H^1(V\chi)$ by the connecting homomorphism for $M\chi$. This gives equality. At split places, therefore, $L_w$ is self-annihilating using a local identification of signs. At untouched good places the middle spaces are the ordinary unramified groups by unramified cohomology of inertia-trivial flags.

At a negative scalar site the additive condition is zero. Indeed the Kummer image in $M$ is the graph over the four negative inertia coordinates, by the scalar inertia argument of paper/basejoint.tex. The two lower coordinates with zero top are represented by the Kummers of the pure first-kernel points lifting $u,z$. Their middle images vanish since the actual axes are stable. Locally the flag splits on its residual action, an involution, so no further middle image arises. The opposite condition is full.

Write $H_{\rm add},H_{\rm odd}$ for the global Selmers of these two middle systems. Greenberg–Wiles gives
$$
        \dim H_{\rm odd}-\dim H_{\rm add}=2 .
$$
Indeed the global invariant contribution is $-1$, the split contributions above three and at the complex places cancel, and the three negative scalar sites each contribute $1$. The odd group contains $\langle\alpha,\psi\rangle$ since coboundaries from the two invariant upper vectors of $M\chi/V\chi$ project to the two displacement characters. Thus killing the additive scalar group is equivalent to having precisely these two odd classes.

## Dimension theorem

Suppose the following hold on this same twist.

1. On each of the three elliptic axes the additive first Selmer vanishes.
2. $H_{\rm add}=0$.

Then
$$
       B=B_U,\quad \dim B=d-4+r,\quad
       \dim A_U=4+d,\quad
       \dim A=3+d+r,\quad
       1\le r\le3.                                             \tag{1}
$$
In the first equality the map from $B_U$ is injective. In addition $A\to A_T$ is surjective.

**Proof.** The two top systems inject by evaluation on the three primitive axes into the corresponding products of elliptic first Selmers, by functoriality of the adjoint maps. This statement uses the images of the actual local Kummer spaces and therefore also applies to the projected conditions. Consequently $B_T=0$. On each elliptic axis the odd first Selmer now has dimension two by the same Euler computation as for the middle scalar. It contains $m_i,b_i$ by torsion and projection of the mark, so these give its basis. The three images of a top class sum to zero by the relation among the $w_i$. The sum map out of the six-dimensional tuple space has image $\langle t,\alpha,\psi\rangle$, of dimension three. This proves the upper bound for $r$. The mark gives the lower bound.

Every element of $B$ has zero top and lifts to a $V\chi$-class. Its middle image belongs to $\langle\alpha,\psi\rangle$, so is killed by subtracting the coboundary of a global upper vector. This proves surjectivity of $B_U\to B$. Injectivity follows from $H^0((M/U)\chi)=0$, since the two independent displacements preclude any invariant upper vector, leaving only the nontrivial middle sign.

The systems $A_U,B_T$ are exact duals, as are $B_U,A_T$, by local duality on $M$. The two lower systems have dimensions two at the new split sites. In fact the two lower pure axes already give independent lines, and the graph over inertia bounds the dimension by two, since the scalar first digit preserves their span. At the negative scalar sites the lower odd system is full and the lower additive system zero. Applying Greenberg–Wiles gives
$$
        \dim A_U-\dim B_T=-2+d+6,\qquad
        \dim B_U-\dim A_T=2+d-6.
$$
For $M$ the global invariant contribution is $-2$, and each negative scalar site contributes $4-1=3$. The split contributions cancel in the total by self-duality, including the degree terms at three and infinity. Thus $\dim A-\dim B=7$. This proves the dimensions.

Finally the kernel of $A_U\to A$ has dimension one from the middle invariant of $M/U$. Indeed $M^G=0$, and no upper vector of $M/U$ is invariant by the independent displacements. A class in the kernel of $A\to A_T$ lifts to $V$, with zero middle by the additive hypothesis, hence comes from $A_U$. Subtracting dimensions proves the asserted surjectivity.

## Mixed witness and direct stop

Assume a genuine compatible global Kummer cocycle of the normalized mixed surface lattice $T_{W^\circ}$ has first layer $H e_1$ in the bases of notes/h3-mixed-terminal §4, with $H$ independent of $t,\alpha,\psi$. This is the output proposed in §2 there, using a prime of each triple of linear forms with nonzero order modulo three away from fixed data. The two valuations of $H=V-U$ have opposite ratios to those on $t$, proving independence. The signs are the ones for which $e_1$ is odd in the signed lattice. The mixed cocycle, viewed in the rational Tate space, is already integral on the lattice $e_1,\lambda e_2$, since its $e_2$ coefficient vanishes on the first layer. Both residual coefficients of the normalized surface are trivial over the positive group, so the vanishing can be made literal by a coboundary. The image in $T$ is again a compatible global Kummer class. Indeed after multiplication by three this follows by the integral map $3T_{W^\circ}\to T$ and functoriality as in paper/properprecision.tex. The quotient of global Tate-module cohomology by the completed point group has no three-torsion, by the Kummer sequence and torsion-freeness of the Tate module of the Weil–Châtelet group.

The gluing generators $(v+e_1)/3$, $(\ell+\lambda e_2)/9$ with $v=(w_2-w_3)/2$, $\ell=w_1-3(w_2+w_3)/2$ give reductions $-z,-u$ of $e_1,\lambda e_2$ in $M$. The resulting lower class has $z$-coordinate $-H$. Hence $A_U$ has dimension at least seven. Six independent classes already come from $m_i w_i,b_i w_i$. To check their independence in $H^1(k,U)$, the $t$-coordinates force the three coefficients of $m_i w_i$ to coincide. Their sum is $\alpha u-\psi z$, the middle coboundary. It is independent of the three $b_i w_i$, as is seen in the four-dimensional space on $\alpha,\psi$ with values in $u,z$: those three span the symmetric maps composed with the nonsingular skew upper of the mark, whereas the middle coboundary is the scalar map. The seventh class is independent by its $z$-coordinate. Thus
$$
                               d\ge3.                          \tag{2}
$$

**Sufficient condition.** Under the hypotheses above, if $d=3$ and $r=1$, then $\eta$ is globally Kummer. Indeed (1) gives $\dim A=7,\ B=0$. The torsion Kummers have total dimension two since scalar inertia leaves just the first-kernel torsion and the global invariant dimensions are $0,2$. The free rank is at least five. Each elliptic rank is odd, the mixed rank is even by result.md §11, and it is positive by the witness. Here one may use the finiteness hypotheses of paper/prymparity.tex for the initial twist and the sign twist, including isogenous factors, and the residual hypotheses of result.md §11. The two free Kummer dimensions sum to the total rank by composing the two isogenies to multiplication by three. Hence equality holds and every first Selmer class is Kummer. The usual Fano and degree-prime-to-three descent inputs then give the point.

This does not arrange the scalar systems, the mixed witness or the two numerical conditions for general parameters. In particular (1)–(2) expose why the possibility of very large old indices has to be addressed.

## A split pole and the choice of twist

A useful local computation makes two of the numerical conditions especially explicit. Continue with the actual signed lattice data above, including the integral first neighbor and its first-digit matrix in notes/h3-branch-neighbor.md §1. Write $a$ now for the rational parameter of result.md and $Z=1-3a^3$, $q=1/Z$, $D^2=1-4Z$. Let $p\equiv1\bmod3$ be a rational prime at which $v_p(Z)>0$ is prime to three. Suppose the local test of result.md §4 passes, so $4p=i^2+2187j^2$. At either ordering place above it and over any extension $L/\mathbf Q_p$ of degree prime to three one has $\alpha\ne0$ ramified and $\psi=\epsilon\alpha$, with $\epsilon=\pm1$ opposite at the two places. This follows by $P=(1-D)/(1+D)$, $q=(1+P)^2/P$, since $P$ has nonzero valuation and the relevant principal units are cubes.

**Local assertions.** The only normalized scalar classes compatible with the mark being locally Kummer are $t=0,-\alpha$. Both are compatible. On each of them the upper local condition has dimension one, generated by the upper of the mark, and $\ell_U=3$.

For necessity the pure first elliptic Kummer condition is a line containing $\psi$ and $m_1=t-\alpha$. Thus $t\in\langle\alpha\rangle$, and $m_1\ne0$ since otherwise the first elliptic curve is the good reference model with unramified Kummer line. For sufficiency and the dimension assertion use the following details.

On the normalization $t=0$, after adjoining a cube root of $q$, the two mixed curves $D_\pm$ have equations $y^2+3Yxy+y=x^3$ with $Y^3=1+X^{\pm3}$, $X=(\lambda+D)/(\lambda-D)$, by paper/cmaxesdeep.tex. Here $X,1+X$ are units and $Y$ has positive valuation. The curves therefore have good reduction equal to $y^2+y=x^3$, the reference $E_*$ of paper/cmfour.tex. Their addition map to $W^\circ$ has degree four. The same description after this cubic extension applies to the scalar twist $t=-\alpha$. Thus inertia on the complete rational Tate representation is cyclic of order three. Choose a tame generator $c$ with $\alpha(c)=1$, and choose a Frobenius $f$ fixing the cube root of $q$. It commutes on Tate modules with $c$ by the tame relation. All three pure axes have the common Frobenius scalar $\rho=\rho_3(f)$ in either normalization.

We claim $f$ acts as identity modulo $\lambda^2$ on the original lattice. Indeed the two eigenvalues at rational $p$ on the reference curve are the norm-$p$ generators in the Eisenstein ring congruent to one modulo three by paper/cmfour.tex, proof of cmfour:ratio. They are $\pm(i+27\lambda j)/2$ and its conjugate with the common sign selected by this congruence, by unique factorization. Their difference is divisible by $\lambda^7$, which persists on taking the residue-degree powers. The mixed Frobenius has these same two possible eigenvalues by the good models above. Moreover the normalized mixed lattice splits integrally into inertia eigenspaces. Indeed $c\equiv1\bmod\lambda$ there, and the Lagrange projectors in $c$ for the three cube roots are integral since all pairwise differences have valuation one. The first digit on $e_1,e_2$ has distinct diagonal entries $t(c)+1,t(c)-1$, so the two eigenspaces are lines. Hence $f-\rho$ takes the mixed lattice into $\lambda^7$ times itself. The mixed projection of $T$ has denominators at most $\lambda^3$ from the displayed gluing generators, and $T$ contains $\lambda$ times the normalized mixed lattice. Thus $f-\rho$ maps $T$ into $\lambda^3 T$. Now $\rho\equiv1\bmod3$ gives the claim.

The local mark is zero on $f$, since the positive $H_3$ action on $M$ is faithful. It factors through the same inertia quotient. Over this cyclic group choose a fixed vector $m\in M$ with upper equal to that of $\eta(c)$. Indeed the upper annihilates the nonzero displacement $x$ in the flag note. The skew term on it is therefore a multiple of $x$, cancelled by the middle coordinate. The Kummer of the corresponding rational kernel point is given on inertia by $(c-1)\tilde m/\lambda\bmod\lambda$ and vanishes on $f$. On the two nonzero upper elliptic coordinates its value is that upper times the common nonzero scalar $m_1(c)$, by the adjoint maps. The third upper coordinate is zero. Subtract a suitable multiple. The remaining middle at $c$ can be removed by a coboundary using the nonzero displacement. The remaining lower value can be removed by Kummers of the two independent pure axes whose $m_i(c)$ coincide with $m_1(c)\ne0$. Their inertia values are $m_i(c)w_i$, again with zero Frobenius values. This proves local solubility of the mark for both choices.

For the dimension bound one can use the first neighbor $N$, where the upper system maps to the plane
$$
 Q=\{(b+c,b-c,0,-c,b):b,c\in\mathbf F_3\}
$$
in the basis $x_2,x_3,Z,E,Y$ of notes/h3-branch-neighbor.md. This is the map induced by $\lambda:T\to T'$, identifying $M/V$ with $Q$. At this split place signs agree and the upper local image is therefore contained in the $Q$-valued first Kummers on $N$.

For $\epsilon=1$ the first inertia digit on $N$, before the scalar $t(c)$, is
$$
             D_0=\operatorname{diag}(-1,0)\ \oplus\
           \begin{pmatrix}-1&-1&-1\\0&1&-1\\0&0&-1\end{pmatrix}.
$$
For $\epsilon=-1$ interchange the two axes and change the sign of $E$. The inertia projectors are again integral on $T'$, since $c\equiv1\bmod\lambda$ there. Write $N_0,N_*$ for the kernel and the image of $D_0+t(c)I$. The $N_0$ Kummer image is unramified by trivial inertia on that summand. On $N_*$ it is exactly $\alpha N_*$. Indeed inertia leaves only first-kernel torsion on those integral summands, with all its points rational, and their first Kummers have Frobenius zero and inertia digit $D_0+t(c)I$. The Frobenius assertion here also follows directly from the mixed projection of $T'$, with smaller denominators, or the displayed first-digit formula. In either case $Q\cap N_0=0$, while $Q\cap N_*$ is the line $b=c$ when $\epsilon=1$, or $b=-c$ for $\epsilon=-1$, by direct substitution. As $\alpha$ is ramified the $Q$-valued Kummers therefore have dimension one. The nonzero mark attains it. Local duality now gives $\ell_U=4-1=3$.

**Consequences.** At every old split place the lower inverse condition contains the two independent elliptic local Kummer spaces multiplied by $w_2,w_3$. Their combined dimension is $2+[k_w:\mathbf Q_3]$ at three, zero at complex places, and two elsewhere. These baseline contributions to $d$ cancel. Each active split rational pole above contributes at least two additional units to $d$. Indeed $p$ splits in $\mathbf Q(D)$, and over each of its two places at least one factor of $k$ has degree prime to three. Thus two distinct active rational poles already preclude the direct $d=3$ stop.

On the other hand a single active rational pole suffices to force $r=1$ once the elliptic systems are minimal, provided we prescribe $t=-\alpha$ at one such completion of each ordering. Write a global projected tuple as $n_i m_i+c_i b_i$. The local calculation at the two places forces respectively its third and second coordinates to be zero. In each case $b_i=0,\ m_i=-\alpha\ne0$, so $n_2=n_3=0$. Summing the tuple and using independence of $t,\alpha,\psi$ forces $n_1=0$, then $c_1=c_2=c_3$. The remaining line is that of the mark. The calculations here concern the local conditions, leaving the global choice of the twist to be justified separately.

## Numerator places

Let $p\ne3$ with $v_p(a)>0$, under the numerator test of result.md §8. Work over a finite local field $L$ above $\mathbf Q_p(D)$, which contains $\zeta$ since $1-4a^3$ is a square. Put $h=v_L(a)$ in the integral valuation of $L$. Here $q$ is a cube and $P$ is a primitive cube root of unity modulo the maximal ideal, since $D$ reduces to $\pm\lambda$. At two use $D/\lambda\equiv\pm1\bmod 2a^3$, so the same assertion follows by comparison to $(1\mp\lambda)/(1\pm\lambda)$, both numerator and denominator of that ratio having valuation $v_L(2)$. Thus $\alpha=0$, and $\psi$ is unramified and vanishes if $3\nmid h$, by the test modulo nine.

**Claim.** Either nonzero unramified normalized scalar class $t$ makes the mark locally Kummer, with full unramified upper Kummer condition and $\ell_U=2$. This gives zero excess in $d$.

Indeed $v_L(X)=\pm3h$ by the two branches $D=\pm\lambda\sqrt{1-4a^3}$, including at two. The absolute negative $j$-valuations of the two mixed elliptic curves in the normalization $t=0$ are $9h,27h$. They are split Tate curves. They have potential multiplicative reduction, and the quadratic twisting character of a Tate curve must vanish since $\zeta\in L$ and the order-three kernel generators are rational. Tate uniformization therefore makes every inertia difference $N_g$ on the product square-zero and divisible by $3^{2+v_3(h)}$ over $\mathbf Z_3$. The addition isogeny has degree four, so this holds on the mixed surface $W^\circ$. In fact
$$
                  N_g T_{W^\circ}
               \subset \lambda^{5+2v_3(h)}T_{W^\circ}.
$$
To see the extra digit, in the basis of paper/cmaxesell.tex the difference is $\left(\begin{smallmatrix}r-1&s\\\bar s&\bar r-1\end{smallmatrix}\right)$. Its trace and determinant vanish. Thus $r-1$ is purely imaginary with odd $\lambda$-valuation if nonzero, and $s$ has the same valuation. An unramified scalar twist does not affect inertia. Since the mixed projection of $T$ has denominators at most $\lambda^3$, this estimate shows that the residual $M$ and hence the line action are unramified. In particular the mark is unramified.

Choose $t$ as in the claim. For a Frobenius $f$ the mixed operator $f-1$ is $\lambda$ times an integral automorphism on $T_{W^\circ}$, since both first diagonal entries are $t(f)\ne0$. On the pure axes $f-1$ is invertible over the rational Tate field since an elliptic Frobenius eigenvalue times a root of unity is never one. For an arbitrary $a_*\in T$, take the local three-primary point represented in $T[1/3]/T$ by
$$
                         b_*=(f-1)^{-1}a_*.
$$
It is rational because the Frobenius difference is integral, and all inertia differences belong to
$$
                 \lambda^{1+2v_3(h)}T_{W^\circ}\subset T.
$$
Indeed the mixed projection of $b_*$ costs at most four digits. The first Kummer has Frobenius reading $a_*\bmod\lambda T$ and inertia readings in the lower $U$, since $\lambda e_1,\lambda e_2$ reduce into $U$. Thus every unramified upper reading occurs. Higher dimension is impossible by the elliptic projections to the ordinary unramified conditions. If $3\mid h$ the entire inertia reading vanishes, giving every unramified class in $M$. Otherwise the upper of the mark vanishes since $\alpha=\psi=0$. Every middle and lower vector is the reduction of a pure vector, using $q_C=(w_1+w_2+w_3)/\lambda$ for the middle, whose displacement is nonzero under the full positive group. Taking this pure lift for $a_*$ again gives zero inertia reading. This proves the claim.

**Line field check.** At the same cusp one can read the residual central field explicitly. Use the formulas from notes/h3-geodesic.md §6 and C26/result.md. On the branch $D\to\lambda$, the ordered variable tends to $t_{\rm ord}=-\zeta^2$ and $z_0=(1-D)/2\to-\zeta$. Write $v_i^3=z_0$, $q_i=d_{\rm ord}v_i/t_{\rm ord}$, $p_i=(1-q_i-1/q_i)/3$. The limits of $m p_i$ are $L_i=-\zeta/v_i$, satisfying $L_i^3=\zeta^2$. As $w\to\zeta^2$, the limits of the three labeling parameters are
$$
                 x_i^2=\zeta\,\frac{L_i+\zeta}{L_i+\zeta^2}.
$$
All factors are units at any $p\ne3$. For $a_9^3=\zeta$ take $L_i=a_9^2$, giving $\zeta(1+a_9)/(1+a_9^4)$. This has cube class $[1/3]$. Indeed
$$
 (1+a_9)(1+a_9^2)(1+a_9^4)=-a_9^{-1},\qquad
 3=-a_9^{-7}(1-a_9)^6(1+a_9)^4(1+a_9^2)^2 .
$$
The other values follow by conjugation. Over a local field containing the ninth roots of unity, the $v_i$ already exist by Hensel and the units above have the same cube classes as their limits. Thus in the open chart of C26 the line field there is trivial or central cubic according as $3$ is or is not a local cube. Indeed the three identical cube classes cause the same displacement of all three rotation labels, and the auxiliary quadratic signs are invisible on the labels by the line equations. This check is independent of the point construction above.

## Limitation of the stated stop in the numerator branch

The vanishing conditions of the dimension theorem cannot hold in the following natural support range. Suppose $v_3(a)>0$ for the rational parameter of result.md, and away from three that the scalar is unramified off the active poles and the sites with trivial local $\alpha$. At an active pole, impose local solubility of the mark. For example these assumptions hold for the support prescribed in the terminal construction if the old scalar has no other ramification away from three.

Indeed $\alpha$ belongs to the odd first Selmer of the first pure axis. It is zero above three because $q=1/(1-3a^3)$ is a cube there. At a pole $p\ne3$ with $3\nmid v_p(q)$, $p\equiv1\bmod3$ by the residual assumptions. On either ordering branch $P$ is $q$ or $1/q$ up to cubes, by $q=(1+P)^2/P$. The class $\alpha$ is therefore a multiple of the marked projection $\psi$ there, including upon further extension. At every other finite place away from three, either $\alpha=0$ or $q,t$ are unramified and the first axis with coefficient class $t-\alpha$ has good reduction. At a negative fresh site the unramified odd group is zero, and at the specified split fresh sites the fixed first digits vanish. These checks prove the assertion.

Consequently this one elliptic Selmer contains all of $\langle t,\alpha,\psi\rangle$, of dimension three. The Euler difference for three negative scalar sites in the setting above forces its opposite Selmer to have dimension at least one. The additive-vanishing hypothesis in (1) thus fails under this extra support prescription. This obstruction concerns the proposed direct stop and does not address a later stop using higher pairings or a scalar with different support.
