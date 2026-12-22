# Long-pair comparison at three

This note supplements [C28/positive-packet.md](../C28/positive-packet.md) §§2–3. Work over a fixed finite extension $H$ of $K=\mathbf Q_3(\zeta)$, $v(\lambda)=1$ for $\lambda=\zeta-\zeta^2$. The purpose is to remove the possible third-letter defect at a sufficiently large auxiliary place with coefficient $C$ of nonzero valuation modulo cubes. All field enlargements in the hypotheses are **fixed before choosing the coefficient**. The ordinary model is treated first.

## 1. A cyclic cover comparison

Use the ordinary model of C28/result.md §2
$$
  W^3=c(T-x)(T-y)T(T-1)/(y(y-1)),\quad
  W_E^3=c\,t(t-1),\qquad T=y+(x-y)t,\quad C=[c].
$$
Here $x-y=s^3$, $R^3=x/y$, $S^3=(x-1)/(y-1)$, and the isolated gap satisfies
$$
      d=v(x-y)-\max\{v(y),v(y-1)\}\ge6 .
$$
Take the roots R,S nearest one, so $v(R-1),v(S-1)\ge4$, and choose $H$ to contain the cube roots of every difference among the nine labels below and among the three elliptic labels, as well as those for the original labels and the normalizing constants. Require that the positive first and second movement data used in C28/positive-packet.md and any depth-six unramified errors there vanish over $H$. These are finite cubic extensions or a finite compositum with a cubic tower. In particular all untwisted first action digits are zero over $H$. When these data are defined over a sign field one can include their conjugates in the compositum. An involution lifting the sign then gives the negative local field of odd degree over $\mathbf Q_3$ with this sign extension.

At d=6 and $v_H(c)$ prime to three, include the unramified cubic of K in H. Then the unramified terms in (B) vanish on all the integral samples used here. Indeed $t(t-1)c$ being a cube forces t to reduce to zero or one. In each nearest-root expression $X(t)=(1+a t)^{1/3}$ with $v(a)\ge6$ the replacement by that residue changes the root to relative depth strictly greater than four. This changes the associated ratio $V(X(t)/X(b_i))$ to relative depth strictly greater than three by the fractional-linear determinant. At the lifted residues $0,1$ the ratios relative to the fixed $V(1)$ lie in K at depth at least three, so their classes are killed by this unramified cubic. This explains why the disappearance of these errors on the auxiliary field does not assume that every unramified class of the auxiliary field vanishes.

The two unramified degree-three covers used here have
$$
 z^3=(T-x)/(T-y)=(t-1)/t,\qquad
 v_P^3=c\,\frac{(z^3-R^3)(z^3-S^3)}{z^3-1},\qquad
 v_E^3=c(z^3-1).
$$
The ordinates on the base curves are $s^2zv_P/(z^3-1)$ and $zv_E/(z^3-1)$. The deck on these covers for the trigonal Kummer calculation acts by multiplying the ordinate by $\zeta$, and the cover to the original curve has group $(z,v)\mapsto(\zeta z,\zeta^2v)$. Write $\pi_P,\pi_E$ for the two maps to the original curves. On $P'$ the finite labels are $a_{ip}=\zeta^iR_p$ with $i\in\mathbf F_3$, $R_p=R,S,1$ and weights $m_p=1,1,-1$. On $E'$ they are $a_i=\zeta^i$ with weights one.

Use integral elliptic parameters $t$ off the labels with the indicated elliptic ordinate over H. They suffice for the elliptic first Kummer space $\mathcal D(C)$ by C28/positive-packet.md §2. In particular the coefficient class occurs by taking a parameter near zero. Take the reference $t_0$ sufficiently close to zero with a lift and $[t_0]=-[c]$. Compare the differences of the sections at these parameters. Multiplying the elliptic ordinates by $s^2$ times the cube roots nearest one of the two exterior unit factors gives exactly the Picard ordinates. If $a$ is the first scalar Kummer of this difference then
$$
       \langle a,C\rangle=\langle [t],C\rangle.
$$
Indeed the $t$ coordinate with the indicated reference is the first Kummer up to a fixed unit. We consider $a,C$ independent. The other case will use the torsion row. Pass **only for the calculation** to $L=H(\sqrt[3]c,\sqrt[3]t)$. Both points lift to both covers over L. Use the same choices of z on the two covers. In particular
$$
            v(z^3-1)=-v(t)\le0,\qquad
            v(z-\zeta^i)=\min\{v(z),0\}\le0
$$
and likewise at $t_0$.

## 2. Weighted second letters on the two covers

Here are details of the variant of scalarkummer:cochains for a punctured base with finite labels $a_j$ of weights $m_j=\pm1$ and $\sum m_j=0\bmod 3$, all label differences cubes and the coefficient a cube. For clarity write $u_j$ for the characters of the cubic roots of $z-a_j$. The $D_{jk}$ of scalarkummer:coord have differential $u_k\cup u_j$. On the punctured base put
$$
 B_j=m_j u_j^2/2-\sum_{k\ne j} m_k D_{jk}.
$$
Then $dB_j=-(\sum m_k u_k)\cup u_j$ and the restriction to the curve is additive. Use the same choices as in scalarkummer:cochains, with the weighted product of the roots equal to the ordinate divided by the coefficient root. For any $w$ with $\sum w_j=0$ the characters $\sum w_j u_j,\sum w_j B_j$ on the curve give the two geometric letters of a section difference, up to additive first letters in the second coordinate. Here is a verification of the qualifications.

The first characters are the dual of the branch-divisor space with the single relation from the weights, by the divisors of the linear factors. Their values as a vector lie in $\{u:\sum m_ju_j=0\}$ modulo constants. At finite omitted points the same factorization as in scalarkummer:cochains shows that every character is unramified. At infinity choose all the roots with the same leading coefficient, and opposite roots of opposite constant differences. A tame element with all $u_j=1$ then gives $D_{jk}=1$, since the quotient of the two normalized roots in the definition of $U_1$ tends to $-1$, and the cube of the additional root is a unit. Thus $B_j=m_j/2+m_j=0$ there. For the other points at infinity conjugate on the punctured base by an element of deck degree one. The resulting shift in B is a multiple of the vector $u$ on this inertia, hence is annihilated by $w$. This verifies the geometric factoring through the complete curve. The same conjugation calculation as in scalarkummer:cochains shows the effect of the deck is $(u,B)\mapsto(u,B-u)$ on section differences. In particular the second character for w is determined by its contraction by deck minus identity up to a geometric first character. Indeed the geometric first characters have dimension the number of labels minus two, exactly half the geometric three-torsion dimension by the cyclic cover genus formula, and deck minus identity has image equal to its kernel on that torsion. Arithmetic characters agreeing geometrically give the same section differences once the compatible roots are used. Any change of a second character by a geometric first character adds a linear form in first differences. These statements also follow by the Abel-map construction of the last paragraph of scalarkummer:cochains.

Consider the two contractions
$$
                    w_{ip}=i m_p,\qquad w_i=i.
$$
Their first and second values on the chosen differences agree, **up to a linear form in the three first elliptic entries in the second value**. We give the details. For each i choose $x_i^3=z-\zeta^i$ with $\prod x_i=v_E/\sqrt[3]c$. Use for the corresponding roots on $P'$ the $x_i$ times the nearest cube roots of
$$
                 (z-\zeta^iR_p)/(z-\zeta^i).
$$
The extra factors are one to depth at least two and their weighted product is the required one by uniqueness of the near-one roots. Hence $u_{ip}=u_i$ for all p, and the two first contractions agree. For the second calculation the pair reversal identity is
$$
              D_{jk}+D_{kj}=-u_ju_k+\text{linear terms in the }u .
$$
This equality is on differences, with the product interpreted pointwise before taking differences. In fact the sum with the product is additive on the punctured base by the differential. Its geometric character is a linear combination of the two characters by first cohomology of the twice-punctured affine line. The remaining constant cancels. Thus the within-cluster terms, together with the squares, give modulo first terms
$$
     i\left(\frac{\sum_p m_p^2}{2}
                   +\sum_{p<q}m_pm_q\right)u_i^2
                    =i\,u_i^2/2.
$$

For $i\ne j$ the crossed terms are paired in the **same order of i,j**, interchanging p and q. Write
$$
        E_{pq}=\frac{\zeta^jR_q-\zeta^iR_p}{\zeta^j-\zeta^i}.
$$
Each $E_{pq}$ is one to depth at least three. Its product with $E_{qp}$ is one to depth at least four, since the sum of the first differences is $R_p+R_q-2$. We can choose cube roots $e_{pq}$ with $v(e_{pq}-1)\ge1$ and $v(e_{pq}e_{qp}-1)\ge2$, by the cube hypotheses and the nearest-root rule for the product. Use the same choices in the reversed comparison with opposite signs of the difference roots. For p=q take the nearest cube root of $R_p$.

In the notation of scalarkummer:cochains let $\xi,b$ be the normalized roots for the pair i,j on $E'$, and $\xi_l,b_l$ their counterparts on the two indicated pairs on $P'$. Both $\xi_l/\xi$ and $b_l/b$ are one to depth at least one and the product of the two ratios of either type is one to depth at least two. Moreover $v(\xi)\le-1/3$. For $V(X)=(1-\zeta X)/(1-\zeta^2 X)$ we obtain
$$
 v\left(\frac{V(\xi_1)V(\xi_2)}{V(\xi)^2}-1\right)
                \ge 1-v(\xi)+2>3.
$$
Indeed $V(\xi(1+x))/V(\xi)-1$ is $A x/(1+B x)$ with $v(A)=1-v(\xi)$ and $B$ integral. The two x terms sum to depth at least two. Likewise the product of the two $U_a$ terms relative to $U_a(\xi,b)^2$ differs from one to depth at least two for all $a=0,1,2$, by their explicit linear fractional formulas. The product of the two auxiliary cube roots relative to the square of the elliptic one can be chosen one to depth strictly greater than one. Hence on taking any Galois difference the resulting cube root of unity is one. This gives
$$
       D_{ip,jq}+D_{iq,jp}=2D_{ij}
$$
at either section, including the diagonal p=q by the same estimate. Since the two coefficients are $-i m_pm_q$ and $\sum m_p=1$, the sum of crossed terms agrees exactly. This pairing of denominators is needed at d=6. A separate first-order estimate for just one ordered pair would not suffice.

Thus the two second contractions differ only by first terms, as claimed.

## 3. Descent of the third letter

Take the ordinary adapted Tate g coordinate and the matching scalar coordinate on E, normalized so the two first readings are both a. Choose the same z on the two covers as above. This is a condition on the two paths in the Kummer comparison, namely that their first-division orders agree in the two cyclic covers. It is precisely the compatible root choice of C28/positive-packet.md §2: the quotient of the inner roots is z on both sides. The very close exterior factors have the chosen roots on the P side. One can first choose the paths on the base with these root choices and lift them to the cyclic covers. Alternatively fix the two paths on the covers. Their pushforwards then define paths downstairs whose inner root ratios coincide. Changing the root choices downstairs with this quotient fixed adds a first division vector with zero g coordinate. On the indicated splitting field this has no effect through the third g letter, since the g row off g is zero through order two and the scalar twist is killed on L.

Here are the geometric maps needed to pass from §2 to that letter. Use covariant Tate modules and denote the integral long functional by $p_g$ on P and by $p_E$ on E. Then
$$
             l_P=\lambda^{-1}p_g\pi_{P*},\qquad
             l_E=\lambda^{-1}p_E\pi_{E*}
$$
are integral on the two cover Tate modules. Indeed the first g character is, up to a nonzero factor, the character of $(T-x)/(T-y)$, killed on pullback. The elliptic assertion is identical. Up to units the residual first character of $l_P$ is the pairing with the pullback of a three-point Y on P such that $\lambda Y=P_x-P_y$. To check the division by $\lambda$, take the self-dual Tate pairing and write the functional using the dual primitive long vector. Pulling back this vector gives a vector divisible by $\lambda$ since the first point is killed, and after division its induced first-kernel point is just the pullback of the chosen $\lambda^{-2}$ vector. Adjointness can change the fixed unit. By the divisor computation C28/result.md §2 we may choose Y with pullback $D'$ of weights $i m_p$. Changing the original Y by a first-kernel point changes $p_g$ by $\lambda$ times an integral functional, modulo $\lambda^2$. We keep that change in the calculation below. The elliptic calculation is identical using just $z^3-1$ in the cover. More directly, the pullback of the elliptic lift is nonzero since the covering has degree three and kills only the first kernel of the elliptic curve. Thus its pairing gives the unique nonzero first direction up to scale, represented by weights i at the three labels. The pairing with a weighted branch divisor gives the corresponding product of the linear-factor evaluation characters by the usual divisor pairing, since three times its divisor is that of the indicated product. The weights used here have ordinary sum zero by taking $i=0,\pm1$.

After restriction to L the first characters downstairs vanish. The two second letters in the g and E coordinates agree there. Indeed C28/positive-packet.md §2 gives precisely this equality modulo a multiple of a, and all second e,f letters are zero on restriction by (B) and the unramified hypothesis. If needed before restriction add $\lambda$ times a Kummer with first entry proportional to the original g entry to arrange exact agreement. Its third g contribution on restriction is a multiple of the common second letter. The only ambiguity from changing the adapted Y just described is also a multiple of that letter, since on restriction the second e,f entries are zero. Terms multiplied by $\lambda^2$ use zero first entries there.

Write B for this common second letter on $G_L$. It is nonzero. On $G_H$ the scalar second cochain above a has differential $-\tau\cup a$, with $\tau$ a fixed nonzero multiple of C. Thus for $g_1,g_2$ dual to $C,a$,
$$
                           B([g_1,g_2])\ne0.                    \tag{1}
$$
The commutator belongs to $G_L$. On the other hand the first differences on $E'$ span just this one direction, since their space modulo constants is a line and the pushforward calculation above takes the first contraction to B. Those on $P'$ are the same entries repeated in each cluster. In particular every linear error in §2 on the actual section differences is a multiple of B. Equality of the first contractions of §2 and nonvanishing of B fix the relative unit of the two maps $l_P,l_E$. Their second readings therefore agree modulo B by the second comparison there. Pushforward of sections under $\pi_P,\pi_E$ is functorial for actual division paths. Multiplying the two cover calculations by $\lambda$ now gives
$$
             (z_g-c_E)/\lambda^2\bmod\lambda\big|_{G_L}
                                      \in\langle B\rangle,        \tag{2}
$$
where the two cocycles downstairs have their lower letters matched. The sign linking a contraction to its second letter is the same in both calculations because both use the ordinate deck and the same $\lambda$. Here $c_E$ denotes the completed Kummer of the elliptic section difference. If $z_g$ is multiplied by a unit congruent to one to match its second letter above a, this costs only a multiple of B in (2).

The left side of (2) **extends to a character of $G_H$**. Indeed the first entries agree, the second entries agree and through the third g letter the g row acts as the scalar on the cocycle in use: the only possible off-diagonal second contribution is from the e first coefficient, which is zero. Its restriction must vanish on the commutator in (1). Thus the multiple in (2) is zero and the character belongs to $\langle C,a\rangle\subset\mathcal D(C)$ by elementary Kummer theory. This proves that the V entry of the shortened Kummer in C28/positive-packet.md (A)–(B) is scalar. The cases $a\in\langle C\rangle$ follow directly from the kernel division $t_{U'}$ on a place with $\beta'=0$. In particular
$$
                T_C=0
$$
on the indicated auxiliary fields when $C\ne0$ and the lower separation holds. The argument requires neither independence of the two lifts after restriction nor any ramification assertion on an arbitrary scalar point. The only test of nonextendibility is (1).


## 4. Active H at gap at least seven

At $d\ge7$ the calculation holds over **any** finite $H/K$, with the lower comparison as in C28/positive-packet.md §§2–3. Here is the argument without killing the constant differences. Use the weighted version of scalarkummer:coord
$$
 B_j=m_j u_j^2/2+
     \sum_{k\ne j}m_k(-D_{jk}+u_k l_{jk}-l_{jk}^2/2),
 \qquad l_{jk}=[a_k-a_j].
$$
Then $dB_j=-(\sum m_k u_k)\cup u_j+
\sum_{k\ne j}m_k l_{jk}\cup(u_j-u_k)$ with cup products as written. At the level of the contraction $w_{ip}=i m_p$, the terms involving labels from the same cluster cancel in the last sum. For crossed terms $l_{ip,jq}=l_{ij}$ because $E_{pq}$ differs from one to depth at least four. Since $l_{ij}=[\lambda]-(i+j)Z$ (use $\zeta^j-\zeta^i$ up to sign), the coefficient $\sum_{j\ne i}(i-j)l_{ij}$ is independent of i. Thus the last sum vanishes on the two covers over L by the weighted sum of the first entries. This verifies that the contracted B is an additive arithmetic character on either cover. The geometric proof in §2 is unchanged.

For intracluster terms with indices j,k the corrected reversal identity reads
$$
             D_{jk}+D_{kj}+(u_j-l_{jk})(u_k-l_{jk})
            =\text{a first character plus a constant}.
$$
Thus the two $u_k l_{jk}$ terms and the constant square terms in the weighted B contraction restore precisely the same product as in §2. All crossed terms compare directly, including the same $l_{ij}$ on the two sides. Here the individual root ratio errors are one to depth at least two, so there is no need to pair them. For a Galois element the $U$-index is $u_i-l_{ij}$ on both sides. The root-of-unity argument in §2 applies verbatim. The extra linear terms still have coefficients independent of the sections.

In §3 the projected g action off its axis can now be nonzero on the second action digit, but the e coefficient of the first Kummer is exactly zero. Thus the character assertion for the discrepancy still holds. Changes of the first division path with g coefficient zero would require care if they changed the e coefficient when the second g action digit is nonzero. One may instead start with the paths of C28/positive-packet.md (A)–(B), including their specified exterior roots, and lift these paths to the cubic covers. Their endpoints have the same z by the common quotient of the inner roots. On the covers one is evaluating additive characters, so changing the paths there with these endpoints fixed does not affect the section differences. Equivalently one chooses the paths on the bases first, then the section paths of §2 above them. In particular (A)–(B) are retained literally. This proves (2) also on these fields.

For $C\ne0$, the commutator proof applies without change. In this argument it is sufficient that the two leading rows be matched and the pure e,f errors on the second letter vanish over L. This last condition is (B) for $d\ge7$. When $a\in\langle C\rangle$ one uses the $t_{U'}$ row exactly as before, including $\beta'=0$ from C28/positive-packet.md. Thus in the separated notation of that paper there is no residual $T_C$ for nonzero C even at a place with active movement.

### Uniformity of the second-letter coefficient

The same conclusion extends to $C=0$ if all sections are taken with the above common choices. Indeed all the geometric linear errors in §§2–3 are independent of c. To see this first identify the curves for the different coefficients by scaling the ordinates over an algebraic closure. The choices of the difference roots and of the function-field roots $x_i$ are made on that geometric curve. All other roots with given cube affect no character. The maps of covers respect the same scaling, with the same generator of the cover on each side. The reverse-pair errors are geometric first characters on the punctured base. The choice of lift of the Tate functional, the relative scale of the corresponding first contraction and its second lift all come from the identified geometric Tate maps. Thus the second error on the section differences on the covers is a fixed linear form in the first elliptic entries, hence a fixed multiple of B. The first equality on those entries fixes the relative unit by evaluating once with independent $C,a$ as in (1). A change of the representative of $p_g$ by $\lambda$ times a fixed functional costs a fixed multiple of B as well, since the first e,f entries and their second restrictions are zero on L.

On the bases, the raw second g comparison differs from the elliptic one by a fixed multiple of a. This follows directly from C28/positive-packet.md §2: the two intrapair terms coincide, the common exterior terms drop out of the difference of the two inner B entries, and all remaining terms are precisely the constant geometric reversal errors or the linear change of Tate coordinates. In particular use that particular multiple of $\lambda c_E$ to correct the lower comparison for every coefficient, leaving all choices geometrically fixed. No variable first Kummer correction is needed. The total multiple of B in (2) is now common to all coefficients. It is zero by applying (1) once to a nonzero coefficient admitting an independent a. Such a coefficient exists over the same H, since $\mathcal D(C)$ has dimension $1+[H:\mathbf Q_3]/2\ge2$ and contains C. Thus the restriction in (2) is zero for $C=0$ as well, with L just the field cut out by a. Its kernel on characters remains contained in the scalar local condition. This argument for zero C is only needed when the direct sign argument or the independent choice of a nonzero auxiliary coefficient is unavailable.


## 5. The original fields at gap six

Now take $d=6$ over any finite H carrying the comparison and with **unit** coefficient c. Crossed denominator differences $E_{pq}$ in §2 are one to depth at least three, so become cubes over the unramified cubic $H_1/H$. Indeed the residual equation for $(1+\lambda X)^3$ after subtracting one and dividing by $\lambda^3$ is $X^3-X$, with unit derivative. Its roots are over the residue field cubic extension. The new e,f errors in C28/positive-packet.md (B) are unramified, hence vanish over $H_1$. Use §§2–4 over $H_1$, retaining the intracluster $l$ corrections of §4. For the resulting calculation only the roots of the crossed $E_{pq}$ are needed. The path choice and the correction of the raw second letter by a **fixed** multiple of a are as in §4.

The zero-coefficient uniformity argument there applies even if the original a or C dies on restriction to $H_1$. To specify the ordering of the argument, use over $H_1$ one generic pair $a_*,C_*$ with $C_*\ne0$ and independent to fix the coefficients in (2). Formula (B) holds over that field with all the depth-six errors zero since they are already restrictions of unramified classes from H for sections defined over H. For arbitrary sections over $H_1$ they may still be unramified **over $H_1$**. To avoid assuming their vanishing for the generic pair, apply the generic comparison first over an unramified cubic extension of $H_1$ with $a_*,C_*$ remaining independent. Such a choice is possible with $C_*$ a uniformizer and any independent $a_*\in\mathcal D(C_*)$: the unramified line pairs nontrivially with $C_*$ and hence does not lie in that isotropic space. The paths and linear substitutions have fixed geometric coefficients and the unramified errors disappear on this additional restriction. The commutator determines the multiple in (2) exactly as before. In particular this multiple remains zero for the original sections and the original field of restriction $H_1(\sqrt[3]c,\sqrt[3]t)$.

The raw discrepancy $(z_g-c_E)/\lambda^2\bmod\lambda$ is still a character on H: the first e coefficient is zero and the g coefficient is matched through two letters. Its restriction to the indicated extension is zero. Hence it belongs to $\langle C,a,\mathrm{unramified}\rangle$. All three directions are in $\mathcal D(C)$: for c a unit the scalar first Kummer space consists of unit classes, by valuations in $W_E^3=c\,t(t-1)$, and contains the unramified line by local duality. We conclude that the shortened row can be taken with V entry scalar for every a, even in the presence of the unramified e,f errors in (B).

There is a useful way to remove the latter errors at the original places in C28/positive-local.md. Assume the first Kummer on $K'$ contains the pure unramified directions e and f. A lift of each to a local completed Kummer maps integrally to M with just its indicated first direction and a possible V error, by the lattice formula of C28/positive-packet.md §3. Indeed its first g coordinate is zero. Pair this row against the shortened rows for all a just computed. The e,f entries of those rows are sums of fixed multiples of a and unramified classes, hence units. The V entry is scalar and the U entry is a. The V error must therefore annihilate every a and so lies in $\mathcal D(C)$ by local scalar duality. The true V inclusion now removes this error. This proves the pure unramified assertion on M itself.

For the fixed e coefficient in (B), an alternative to varying the coefficient by the torsion test of C28 is to compare a row also with the sign conjugate of the row for the conjugate local scalar. The e coefficient is geometrically fixed and changes sign relative to U on conjugating. The f and V coefficients have the same relative sign as U. Averaging the rows therefore removes $k_e$ without disturbing $k_f$. Here one works with both corresponding completions if the place splits, and uses the original Tate coordinates with sign before descent. This gives a fixed $U'=U+k_f f+lV$ with $U'\mathcal D(C)$ contained in the first plane after the unramified corrections; choose l to make it isotropic. The same averaging applies over sign-stable auxiliary fields with the indicated vanishing of the unramified errors.

## 6. The six-label auxiliary model

Here use C28/six-rank.md §1. The positive pair G is at $0,\infty$, and we write the normalized labels as $t_1,\ldots,t_4$ with $t_3=1$. Put
$$
 W^3=c T\prod_{p=1}^4(T-t_p),\qquad
 W_E^3=c T(T-1),\qquad v(t_p-1)\ge d\ge6 .
$$
The common scalar normalization makes the displayed coefficient correct up to a cube by the first digit on G. The first comparison uses samples with $t=1/(1-T)$ integral, exactly the same parametrization as in §1. Indeed $T=(t-1)/t$ turns $T(T-1)$ into $-t(t-1)/t^3$. The ratio of the first model to the second, after removing $(T-1)^3$, is a product of the factors $1+(t_p-1)t$. Their roots nearest one are the exterior roots in §1. Thus the only changes in the base lower comparison are the presence of **three** exterior factors and the label at infinity. In the t-coordinate the ordinary finite labels are 0,1 and the three $1/(1-t_p)$ for $p\ne3$. The exponent sum five is a unit mod three, so the projection along the constants in scalarkummer:cochains applies. For each exterior label the two crossed terms in the second inner difference agree up to the fixed linear reversal error: their normalized roots are $X(t)/X(b_i)$ with $X(u)=(1+(t_p-1)u)^{1/3}$, $b_i=0,1$, and the product identity in C28/positive-packet.md §2 applies. In the exterior reading both first linear factors and all exterior terms are constant on the sample differences. Thus (A)–(B) hold on G with all perpendicular second readings fixed multiples of a plus unramified errors at d=6 or zero errors at $d\ge7$. More explicitly the exterior first entries are constant because $1+(t_p-1)t$ is a cube, and the two inner terms involving $l_{ip}$ in the exterior second entry cancel by constancy of the sum of their first entries. The remaining $D_{pi}$ ratios have depth at least $d-3$. This also verifies that the scalar adjustment at the second G reading is independent of the coefficient.

For the covers use
$$
        z^3=T,\qquad v_P=W/z,\quad v_E=W_E/z,
 \qquad v_P^3=c\prod_{p=1}^4(z^3-t_p),\quad v_E^3=c(z^3-1).
$$
The four $R_p$ now are roots of $t_p$ nearest one, each to depth at least four. All four weights are 1. Their sum is again one mod three. Since $z^3-1=-1/t$, the section bounds and all crossed estimates of §2 are unchanged. The dual first contraction $i m_p$ on pullback is the branch divisor of C13/sextic.md §9: one may change adapted roots to the nearest roots since changes cost only a first-kernel point downstairs, as in §3. The same first and second calculation therefore applies to the G coefficient. The grade-two action off G on the base is zero except possibly on e, by the diagonal and off-diagonal divisibilities in C28/six-rank.md §1. This verifies the character assertion in (2). All assertions concern the curve or its Jacobian over the sign field, using the specified local principalization there.

If G is a rotation of the actual g vector and the added scalar vector $E_0$, take the G reading by the normalized Hermitian projection onto G. It is an integral combination $a_0 p_g+b_0 p_{E_0}$ with $a_0$ a unit. Choose G in the exact span as in C28. The actual $E_0$ projection gives an honest scalar Kummer. Subtract $b_0$ times that Kummer from the scalar comparison on G and divide both sides by $a_0$. The first g input is still a nonzero multiple of the original first input, since the first row before projection is along G and G has nonzero g component. The e and f second errors have exactly the form required in (B). This gives the third g comparison on $K'$ and hence on the packet. In particular no estimate for a third letter on the other rotated direction is needed. The unramified removal in §5 uses the original e,f first Kummer rows obtained by projection from the six-label model.

These calculations control the long direction at $b=2$. At larger b the shortening to M requires more digits, and the same proof does not claim them.
