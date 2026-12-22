# C23. Potentially toric and ordinary reduction for a positive short norm

Assume the unequal H₃ packet over $\mathbf Q$ of C28/packet.md §§1–2 with $b\ge2$ and $u_f=+1$ modulo three. Put $K=\mathbf Q_3(\zeta)$, $\lambda=\zeta-\zeta^2$, $v(\lambda)=1$, $Z=[\zeta]$ in $K^*/K^{*3}$. The following argument separates potentially toric or positive 3-rank reduction from the compact cases. Section 1 uses no auxiliary principalization. Sections 2–4 require the ordinary Picard principalization over $K$ with the given $K'$ and metric, as in C28/result.md §2. A principalization only over an unspecified extension is insufficient for those sections.

## 1. A sign restriction on the ordinary or toric line

Suppose the mixed threefold has potential toric rank greater than zero or potentially good reduction of positive geometric 3-rank at three. Then
$$
 b=2,\qquad u_g\equiv+1,\qquad \alpha_3=\rho_3=0,\qquad
 \beta_3\text{ ramified}.                                        \tag{1}
$$
In the toric case the remaining possible character is a nonzero multiple of $Z$.

For the toric case take the rational cocharacter line on the Eisenstein Tate space, with cyclotomic factor $\kappa$. For good reduction of positive 3-rank use the dual of the étale quotient of the potential good 3-divisible group via the polarization, as in C13/packet.md §3.1. This is canonical over a sufficiently large local field and hence stable under the original decomposition group including the negative sign, by uniqueness of specialization. Its inertia action on an open subgroup is multiplication by $\kappa$, so the polarization on it is zero since the multiplier is $\kappa$, whereas the two inputs give $\kappa^2$. It is stable under deck, and thus totally isotropic also for the rational Hermitian form. Its Eisenstein dimension is one because the space is ternary. For the same reason the toric case has just one such line. The argument uses the usual Raynaud filtration and connected–étale specialization cited in C28/packet.md §5 and C13/packet.md §3.1.

Let $w$ be primitive on this line in $K'$ in the coordinates $e,f,g$. If $w_g$ were not a unit, residual isotropy would require the line $e\pm f$, since the two residues have opposite nonzero norms. But the negative element acts modulo $\lambda$ by $\operatorname{diag}(1,-1,(-1)^b)$ up to a common scalar, which switches these lines. Hence $w_g$ is a unit. On inertia the eigenvalue after Fermat normalization is $\bar\pi_E\sigma$ with $\sigma$ finite valued in $\mu_6$, $\pi_E\bar\pi_E=\kappa$, $\pi_E\equiv1\bmod\lambda^2$. The $g$ row of the normalized action of C28/packet.md §1 has all differences divisible by $\lambda^b$. Therefore $\sigma=1$ on inertia and the difference of the eigenvalue from one has valuation at least $b$. It has exact valuation two somewhere, by the ramification of $K(\mu_9)/K$ and the norm identity. This forces $b=2$ and $w_e$ a unit, since only the $e$ column can contribute in degree two of the $g$ row. Its reading is a nonzero multiple of $\beta$. Now the negative sign forces $w_f\equiv0$, and isotropy gives $u_g\equiv+1$. The first eigenvalue digit vanishes on the entire positive decomposition group by the $g$ row, so the $e,f$ rows on $w$ give $\rho=\alpha=0$ there.

For the toric case the finite character $\sigma$ is defined on the whole positive group, hence trivial there too. The second coefficient of $\bar\pi_E$ is a nonzero multiple of the cyclotomic cubic by the norm identity, since conjugation fixes the degree-two digit. This proves the last assertion. The primitive vector in the packet $M$ is then $V+\lambda h e\bmod\lambda^2$, $h$ a unit, since $w_g$ is a unit and $w_f\equiv0$. Indeed $g=\lambda U-\lambda^{-1}V$ when $b=2$. Thus the active local comparison C28/packet.md §§7–8 and the global schedule C23/packet.md §§8–9.1 are insensitive to the short norm in that branch.

## 2. The local three-cube calculation in a principal model

Assume (1) and the principal model stated above. Use $x,y,0,1$ as in C28/result.md §§2–4, with $g$ the $x,y$ difference. Since $\alpha=\rho=0$, all five classes of
$$
                  x,\quad y,\quad x-1,\quad y-1,\quad x-y
$$
are zero over $K$. Choose the adapted roots $R^3=x/y$, $S^3=(x-1)/(y-1)$ of that note. Put
$$
 \phi(t)=\left[\frac{1-\zeta t}{1-\zeta^2t}\right].
$$
The necessary conditions used here, with the signs from (I), (III) and the retained second digit of that note, are
$$
 \phi(R)-\phi(S)-\phi(S/R)+Z=0,\qquad
 \left[\frac{\lambda(R-S)}{(R-1)(S-1)}\right]=0,\qquad
 \phi(R)+\phi(S)-2Z\ \text{ramified}.                              \tag{2}
$$
For the last condition, the calculation with $L_R+L_S-2L_1$ there detects the $e$ component of the $\lambda$-Kummer of the chosen $3$-torsion generator on $g$. It is a nonzero multiple of $\beta$ up to a fixed sign since $b=2$, the other first digit on $f$ vanishes and the scalar Kummer has zero first digit. All phase choices in (2) are simultaneous. No roots are changed independently.

If $t^3-1$ is a cube, its valuation and that of $t^3$ have the following consequences. A nonzero valuation of $t$ has absolute value at least two, since depth three gives a nonzero unramified unit class over $K$. For valuation zero, reduction of $t^3$ cannot be $-1$, since then $t^3-1\equiv-2\bmod\lambda^4$ is not a cube. Thus $v(t^3-1)=m\ge6$, a multiple of three. Here the excluded value $t^3=1$ never occurs. Modulo the unramified character line,
$$
                  \phi(t)=F(v(t))Z,\qquad
               F(d)=\begin{cases}0&d>0,\\1&d=0,\\-1&d<0.\end{cases}             \tag{3}
$$
For positive valuation the ratio differs from one by depth at least three. The negative case follows from $\phi(t)+\phi(1/t)=2Z$. For a unit write $t=\zeta^i(1+s)$ with $v(s)=m-2\ge4$. Since $t^3-1=3s(1+s+s^2/3)$, we have $[s]=-[3]$. With $i=0$ the ratio differs from $-\zeta$ by relative depth at least three. With $i=1$ its class modulo unramified is $[1-\zeta^2]-[s]=[\lambda]+Z+[3]=Z$. With $i=-1$ use the reciprocal. This proves (3). The unit facts here follow from $K^*/K^{*3}$ as in C28/result.md §8, or directly by cubing the units $\pm\zeta^i(1+\lambda^2 a)$.

All of $R,S,S/R$ satisfy the hypothesis of (3) by the five cube classes above. Write $r=v(R)$ and $s=v(S)$. The first and last equations in (2) require
$$
             F(r)-F(s)-F(s-r)+1=0,\qquad F(r)+F(s)\ne2
                              \quad\text{in }\mathbf F_3 .
$$
Checking the signs of $r,s,s-r$ gives exactly $r=s\ne0$. Indeed a zero and a nonzero fail the equality, equal zeros and opposite signs fail the inequality, and distinct values of the same strict sign fail the equality. Interchange $x,y$ if necessary, replacing $R,S$ by their inverses. This negates the first and last expressions of (2) and changes the middle radicand by $-1$, so we may put $r=s=d>0$.

It follows that $v(x)=-m<0$, $v(y)=-m-3d$ with $m\ge6$ divisible by three. In fact $v(x)>0$ would give $v(x-1)=0$ and force $v(y)<0$ from $s>0$, contradicting equality of $r,s$. A unit $x$ has $v(x-1)>0$ by the unit test just used, again impossible. The bound on $m$ follows from $1-1/x$ a cube. Now
$$
       v((S/R)^3-1)=m,\qquad v(1-S/R)\in\{1,m-2\}.
$$
Taking valuations in the middle equation of (2) gives $1+d+v(1-S/R)\equiv0\bmod3$. Consequently
$$
                      d\equiv1\bmod3,\qquad d\ge4 .              \tag{4}
$$

## 3. The resulting potential torus

The three labels $0,1,x$ lie together against $y$ with gap $k=3d\ge12$. The fourth-degree Picard model here has the fifth branch at infinity of weight two. On the annulus
$$
                      v(y)+3<v(T)<v(x)-3
$$
the normalized right hand side is $T^3$ times a constant cube and the product $(1-x/T)(1-1/T)(1-T/y)$. All three factors have analytic cube roots on the annulus, by the depth bound strictly greater than three. Thus there are three disjoint sheets. At the outer Gauss valuation $v(T)=v(y)$ the residue contains the factor $t^3(t-1)$ up to a unit cube and at $v(T)=v(x)$ it contains $t^2(t-1)$. Neither is a cube of a rational function in the residue field. Hence over each endpoint there is just one point, also after extending the field of constants. The skeleton argument of C28/packet.md §5 gives positive toric rank. In more detail the harmonic map on compatible skeleta has three edges over an interior segment. Each of the three continues over both ends to the unique points above the two endpoint valuations. Their interiors over the chosen segment are disjoint, so they produce cycles. With Eisenstein deck and dimension three the toric rank is two.

It follows in this principal case that **potentially good reduction with positive 3-rank is impossible**. Whenever the character profile (1) holds it is the active toric branch, including for an a priori ordinary multiplicative line. In fact by (4) the two positive valuation terms in the last expression of (2) are both zero, not merely unramified. This also recovers $\beta_3\in\langle Z\rangle$ directly.

No compact-case first Kummer calculation is supplied by this observation, and the case of a positive short norm without the indicated principal model requires a different geometric argument for excluding a good ordinary factor.


## 4. Auxiliary six labels, and the compact placement of g

The ordinary exclusion holds also with the auxiliary six-label model of C28/six-rank.md §1 for $u_f=u_g=+1$. Here the $0,\infty$ difference is $g$, with four finite labels $t_i=A_i^3$. The $\alpha=\rho=0$ case of that note gives **all** $[t_i-t_j]=0$. Its equation (1) for the adapted roots says
$$
 \sum_{j\ne i}(\phi(A_j/A_i)-Z)=\beta' e_i,\qquad
                  \sum_{i<j}[A_i-A_j]=0,                       \tag{5}
$$
where $e=(1,1,-1,-1)$, $\beta'$ is proportional to $\beta$ for $b=2$ and zero for $b\ge3$. For the second equality subtract the sum of the quadratic-factor classes there from the sum of the classes $[t_i-t_j]$.

Set $d_i=v(A_i)$. By (3) each summand on the left of (5) is $\operatorname{sgn}(d_i-d_j)Z$ modulo unramified. If $\beta'$ is ramified, all four row sums must be nonzero. The smallest and largest heights must each have multiplicity at least two, since a unique extremum contributes three equal signs. Thus after cube scaling the heights are $0,0,d,d$, with $d\ge2$, grouped with the signs of $e$. In each equal-height pair
$$
                v(A_i-A_j)\equiv d_i+1\bmod 3
$$
by the two alternatives $1,m-2$ in the proof of (3). Every cross valuation is zero. Hence (5) gives $d+2\equiv0\bmod3$, so $d\ge4$. The triple comprising zero and the two small labels has gap $3d\ge12$ to the other three. The analogous annulus to §3 uses the two small nonzero and two large finite labels with the constant factor a cube. Again there are three sheets, and at either end the reduction is not a cube, since the coinciding pair has weight two. Thus the potential torus is nontrivial. The added elliptic curve is potentially good, so the mixed threefold is potentially toric. This proves the claimed ordinary exclusion without principalizing the threefold itself.

For later use suppose $\alpha=\rho=0$ with $\beta'$ unramified or zero. In the six-label setting, every sign sum vanishes in $\mathbf F_3$. The only height patterns in increasing order are all equal and multiplicities $1,2,1$. In the latter case scale the heights to $0,d,d,d+h$. Then the sum of valuations in (5) is $3d+1\bmod3$, impossible. For equal heights the four labels all have the same leading sign after scaling, since otherwise a difference of opposite signed unit cubes would have the noncube class of $2$. Thus all four lie in a single proper disk and $0,\infty$ form a pair, as required to put $g$ on its own tail.

In the principal model with $\alpha=\rho=0$ and $\beta$ unramified (or with $b\ge3$ and the second $g$ digit zero), the equality in (2) still holds while the inequality on $F(r)+F(s)$ is reversed to equality. The only possibilities are $r=s=0$ or opposite strict signs. Opposite signs make the valuation of the middle radicand of (2) exactly one, impossible. Thus $v(x)=v(y)$ and $v(x-1)=v(y-1)$. If one common valuation is positive, a triple sits against the other singleton with gap $k\ge6$. Both $x,y$ have the same leading residue in that triple by the difference cube, so an internal pair is closer. For $k>6$ §3 gives a torus. For $k=6$ one sees the genus-two Artin–Schreier component of C13/packet.md §3.1 with two simple poles, exactly as there. Explicitly for $x,y$ small put $T=\lambda^3 t$, factor out the constant cube and $T^3$, and write the cubic radical as $1+\lambda Y$. The two nonzero leading terms give
$$
                    Y^3-Y=a/t+b t,\qquad ab\ne0 .
$$
The pole argument or the geometric 3-torsion of that section gives positive 3-rank if the reduction is potentially good. Both alternatives contradict (1). Translating by one gives the other case. A unit $x$ cannot have $x-1$ a unit as well. It remains that $v(x)=v(y)<0$, and $x,y$ are closer to each other than to $0,1$. Thus the two pairs again place $g$ on its own tail.

These are statements about the position of the reduced axis, not yet identifications of the special Tate or Lie maps.

## 5. A good-reduction isogeny argument

This section gives a local induction for the compact case. The input concerning the first good-reduction model and the cubic torsor test is separated explicitly. Use $H=K(\sqrt\lambda,\sqrt[3]2)$, with residue field $\mathbf F_3$, $v_H(\lambda)=6$, $\epsilon=\sqrt\lambda$. Allow an unramified extension for individual lifts through two letters. Assume $\alpha_3=\rho_3=0$ and that $\beta_3$ is unramified. Define
$$
 M_j=\langle e,f,U_j,V_j\rangle,\qquad
 U_j=\lambda^{-j}(g+G),\quad V_j=\lambda^jG,\qquad 0\le j\le b-1 .
$$
Here $G$ is the true auxiliary elliptic axis opposite $g$, as in C28/packet.md. In this calculation $M_0$ is just the product with that elliptic. All the lattices are unimodular at three for the same rational form and stable, by the matrix of C28/packet.md with $b-1$ replaced in the powers by $j$. In particular the residual action is trivial over $K$, the action modulo $\lambda^2$ is trivial after the unramified cubic extension (and over $K$ itself up to $j=b-2$), and
$$
            (R-1)_{V_jU_j}\in\lambda^{2(b-j)}O.                 \tag{6}
$$
Let $\mathcal A_j$ denote the corresponding abelian schemes over $\mathcal O_H$ obtained by isogenies from an initial good model. Use their polarizations of degree prime to three, the graph group schemes and the same Tate normalization as in C28. Write $A_j$ for their special fibres and $F_j$ for the $\mathbf F_3$ Frobenius on these fibres. Assume
* $F_0^2=[-3]$, with $S_0=\lambda/F_0$ an actual automorphism of $A_0$, and one exceptional eigendirection on the special Lie algebra, of multiplicity one versus three,
* the tame involution of $H/K$ over $K(\sqrt[3]2)$ acts on $A_0$ by $[-1]$.

These statements are about the chosen good model. The induction below does not require choices of bases that split the formal group into elliptic factors at all levels.

### 5.1. The leading-coordinate pairing

Suppose at stage $j$ that $S_j=\lambda/F_j$ is an actual automorphism. We will always have $F_j^2=[-3]$ and the same tame involution by isogeny. Then $S_j^2=1$. Moreover $S_j$ is self-adjoint for the special polarization: $F_j^\dagger=3/F_j=-F_j$, $\lambda^\dagger=-\lambda$, and the two commute. The differential of $\lambda$ vanishes on the special fibre since $\lambda=S_jF_j$.

All geometric 3-torsion specializes to zero since $F_j^2=[-3]$. In integral formal parameters the depth of every nonzero $\lambda$ point is at least three in the normalization of $H$. In fact choose an inverse under $\lambda$ in the 3-torsion over the unramified extension, with coordinates of depth at least one. Applying $\lambda$ yields depth at least two by the zero differential. The resulting point is $K$-rational. The tame involution acts by $-1$ both on the residue tangent space and on a uniformizer to first order, so its first nonzero depth is odd. This proves the assertion.

The leading map
$$
       a_j:\mathcal A_j[\lambda](K)\longrightarrow \operatorname{Lie} A_j,
                        \qquad P\longmapsto P/\epsilon\bmod\mathfrak m_H
$$
is a linear isomorphism over $\mathbf F_3$. To check injectivity, use the perfect $\lambda$-pairing from the polarization and adjoint $\lambda^\dagger=-\lambda$. It extends over the integral model. In coordinates its difference from one is a sum of terms of positive degree in *each* variable, since restriction to either zero section is one. One can choose this type of lift to the ambient formal power series by subtracting the two restrictions. A point of depth greater than three would then have trivial pairing against every $\lambda$ point since the nonidentity cube roots of unity have exact depth six. The two spaces have dimension four, proving the claim. In particular reduction of the bilinear Taylor term identifies the residual $\lambda$ form with its special infinitesimal form up to a common nonzero factor. Since $S_j$ is self-adjoint and commutes with $\lambda$, its differential is self-adjoint for this form under $a_j$. This argument does not require $S_j$ itself to lift over $H$.

Choose parameters odd for inversion, by subtracting their transforms under inversion and dividing by two. In the multiplication formula for $\lambda$, all terms beyond the linear term now have degree at least three. Applying it to the $\lambda$ points shows that $d\lambda$ sends the integral tangent lattice into $\lambda$ times itself: divide their coordinates by $\epsilon$ and use the basis just proved. Put $D_j=d\lambda/\lambda$. At degree three on the special fibre the map $\lambda$ is exactly $dS_j$ applied to componentwise cubes, because $F_j$ is relative Frobenius in the rational special coordinates. Inserting the same points and dividing by $\epsilon^3$ gives
$$
                  D_j\bmod\mathfrak m_H=-dS_j.                  \tag{7}
$$
For a point $Y$ in the 3-torsion with $\lambda Y=P\ne0$, its depth is one by the same expansion and the exact depth three of $P$. If $\pi_H$ is a uniformizer, its leading vector $y$ satisfies
$$
                a_j(P)=(\pi_H^3/\epsilon)\, dS_j\, y^{(3)}
                         \pmod{\mathfrak m_H}.
$$
Thus $y$ belongs to $\mathbf F_3^4$ even if the lift needed the unramified cubic extension.

Under the normalized torsor coordinates of C13 the same identification has the fixed residual metric. Indeed for a 3-torsion lift $Y$ of a first-kernel vector, the dual character on the $\lambda$ kernel is the corresponding $\lambda$ pairing up to the fixed unit. If the derivative of its integral eigenfunction is divisible by $\epsilon$, divide by $\epsilon$ and evaluate on $a_j(P')$. This yields precisely the residual pairing against $P'$ up to the same nonzero scalar. One may use an eigenfunction normalized by inversion so that its quadratic term is half the square of the derivative. Alternatively when all nonconstant coefficients vanish on reduction this follows just by the depth calculation above. Thus if the derivative matrix is used instead of $a_j$ one conjugates (7) by the residual metric identification; it has exactly the corresponding eigenspaces. The stronger congruence modulo $\lambda$ in these coordinates needs the additional descent argument of C13.


### 5.2. Detecting the smaller eigenspace by a self-pairing

Here is C13's cubic torsor test with its use in the induction. At $j\le b-2$ the point $Y=\lambda^{-2}U_j$ in the generic 3-torsion is $K$-rational. Its multiplication-by-three Kummer paired against $Y$ is trivial. Indeed an inverse under three is $-\lambda^{-4}U_j$. By the Tate Weil form the result of pairing the resulting cocycle against $Y$ depends only on the Hermitian product of $(g-1)U_j$ with $U_j$ modulo $\lambda^4$. The $U_j$ norm is zero and the only nonzero pairing is against its $V_j$ partner. Thus (6) proves the assertion, also with the actual scalar restored. Here $g$ in $(g-1)$ is a Galois element.

For clarity, let $\chi_Y$ be its dual three-character. Push out the multiplication-by-three torsor on the formal completion by this character, using the integral duality pairing. Since the complete local ring is local, it has trivial Picard group and the resulting $\mu_3$ torsor has a unit representative $f$. There is an integral eigenfunction $h$ with $h^3=f\circ[3]$ and character $\chi_Y$, normalized to be one at zero. Indeed the pullback to its own torsor is trivial. Here $[3]$ on the formal completion is finite faithfully flat since all geometric special 3-torsion points are zero. On reduction the character vanishes because $Y$ specializes to zero. Thus $\bar h$ descends through $[3]$ by faithful flatness. Divide by the pullback of a lift of this unit and modify $f$ by the corresponding cube to arrange $h\equiv1\bmod\pi_H$. Now $h^3\equiv1\bmod\pi_H^3$, and hence $f\equiv1\bmod\pi_H^3$ by faithful flatness. At the origin $df=dh$ by differentiation and cancellation of three.

Evaluating $h$ at the $\lambda$ points as above shows $dh$ is divisible by $\epsilon$ and, for $P=\lambda Y$, that
$$
             (dh/\epsilon)(a_j(P'))=
                 c\,(P,P')_\lambda\bmod\mathfrak m_H
$$
with a fixed nonzero unit $c$. Indeed the quadratic and higher terms have depth at least seven since $h\equiv1\bmod\pi_H$, and the linear terms detect the character on these points. The value $f(Y)$ represents exactly the self-test above. Its first possible term at depth four is therefore a nonzero unit times
$$
                  \big(a_j(P),\,dS_j\, a_j(P)\big)_\lambda,      \tag{8}
$$
where we transport the metric using $a_j$. This uses $y\in\mathbf F_3^4$ and $dS_j^2=1$ in §5.1. Every higher term has depth at least five by the congruence on $f$. A unit whose difference from one has depth four cannot be a cube: if $(1+x)^3-1$ has depth less than $18$, it has depth $3v_H(x)$. Thus (8) is zero.

Since $D_j^2=1$ integrally, its two residual eigenspace dimensions are the generic dimensions three and one. By (7) the same is true of $dS_j$. Its two eigenspaces are orthogonal and nondegenerate by self-adjointness. The vector $a_j(P)$ is isotropic since $U_j$ is. In combination with (8) this shows its projection on the one-dimensional eigenspace is isotropic, hence zero. Consequently **$a_j(U_j)$ is on the majority eigenspace**, with the usual identification of residual Tate vectors with first-kernel points. This calculation uses only the diagonal condition, not a purported separate scalar subrepresentation on $U_j$.

### 5.3. Descent of the involution to the next isogenous special fibre

Consider the isogeny acting by $\lambda$ from the lattice $M_j$ to $M_{j+1}$. In the displayed bases its elementary entries are $\lambda,\lambda,\lambda^2,1$. Its kernel $\mathcal D$ is the finite flat closure in $\mathcal A_j[3]$ of the subgroup generated by the three $\lambda$ points of
$$
                \Lambda=\langle e,f,U_j\rangle
$$
and the point $\lambda^{-2}U_j$. It is of order $3^4$, maximal isotropic for the 3-Weil form since $\Lambda=U_j^\perp$ and the last generator is on the isotropic axis. The quotient is an abelian scheme with the asserted good reduction and self-dual polarization at three. Equivalently take the generic isogeny given by this subgroup and use the usual good-reduction quotient by a finite flat subgroup. The entire kernel is deck stable, so all maps commute with deck. Let $\mathcal C\subset\mathcal D$ be the closure of the three $\lambda$ points and write $C,D$ for the special subgroup schemes.

Here $C\subset A_j[F_j]=A_j[\lambda]$ is determined by the subspace $a_j(\Lambda)$ in the special Lie algebra. An explicit verification uses any equation vanishing on $\mathcal C$ in the formal parameters. On evaluating at the three points and dividing by $\epsilon$, the reduction of its differential must vanish on $a_j(\Lambda)$. Thus the tangent space of $C$ contains that three-space. The full Frobenius kernel is a product of four $\alpha_3$'s, since both Frobenius and Verschiebung are zero on it ($V_j^{\rm Ver}=-F_j$). Its subgroups are the additive linear subspaces by the height-one group scheme classification, or by the elementary truncated primitive-coordinate description. In fact a nonzero Hopf ideal in $k[x_1,\dots,x_m]/(x_i^3)$ has a nonzero linear part: take the least initial degree in the ideal. Its initial polynomial must be additive by the coproduct since all lower degrees are free; an additive polynomial with the exponents of each variable below three is linear. Equivalently use the restricted Lie description with zero bracket and zero restricted power. Thus $C$ has tangent dimension three and is the indicated subgroup. By §5.2 and the self-adjointness of $dS_j$, the orthogonal complement of $a_j(U_j)$ is preserved, so $S_j C=C$.

It remains to check $S_jD=D$. On $D$ form the pairing
$$
                       (x,y)\longmapsto e_3(x,S_jy).
$$
It is alternating by self-adjointness, and kills $C$ on both sides by $S_jC=C$ and isotropy. Hence it descends to an alternating pairing on $D/C$ of order three. Such a pairing is zero. For instance this group is local with local dual as a subquotient of the special 3-kernel, hence is $\alpha_3$; under its usual Cartier self-duality every endomorphism is multiplication by a scalar and equal to its transpose. An alternating map is then zero. This gives $S_j D\subset D^\perp=D$, and the involution descends. On the quotient its product with Frobenius is $\lambda$ by functoriality and surjectivity of the isogeny. Therefore the descended involution is exactly $S_{j+1}$. The same argument with the isogeny transfers $F_{j+1}^2=[-3]$ and the tame involution $[-1]$. Self-adjointness follows again from the Frobenius formula.

Induction proves special integrality of $\lambda/F$ and the conclusions of §5.1 at every $j\le b-1$. The last step uses (6) only for $j=b-2$. In particular there is no assumption that the final $U_{b-1}$ be a majority vector. The true $V_{b-1}$ is majority if the inclusion of the elliptic factor is smooth on its tangent direction. This smoothness follows directly: the map carries a nonzero scalar $\lambda$ point of exact depth three to one of the same depth on the packet, since both depth statements hold. Therefore its differential is nonzero on reduction and its leading map on these points commutes with the normalized differentials $D_j$. The adjoint projection is smooth by the same argument using its nonzero residual quotient on $\lambda$ points. Thus the exceptional one-dimensional Lie axis is perpendicular to $V$ for the residual form. By the signs it is either $e$ or a vector $f+cV$ (up to scale). This is the placement required for the compact donor alternatives of C23/packet.md §9.2. The conclusion on the normalized differential here is modulo the maximal ideal. To obtain it modulo $\lambda$ one also uses the torsor-coordinate descent argument of C13.


## 6. Compact short gap three with unramified movement

Here is a variant of §5 for one active branch of C28/positive-local.md. Use the ordinary labels $x,y,0,1$ with $v(y)=v(x)=-3$, $d=v(x-y)+3\ge6$, $\delta=x-y$ a cube. Write $\rho=[y(y-1)]$ up to sign, $\alpha=[y/(y-1)]$, so $\alpha$ is unramified and $\rho\in\langle[2]\rangle$. Indeed $[y(y-1)]$ is sign invariant and its valuation is divisible by three, leaving only the invariant depth-two unit class. The equality for $\alpha$ follows from $1-1/y$ of exact depth three. Write $H=K(\epsilon,\sqrt[3]4)$ as before. For this calculation the scalar is normalized to the Fermat coefficient.

**The Artin–Schreier constants vanish.** On the short tail put $T=1/2+\epsilon^3X$ with X of Gauss value zero. The correction to $T(T-1)$ is
$$
     \frac{(1-T/y)(1+\delta/y-T/y)}{1-1/y}
        =1+(1-2T)/y+O(\lambda^6),
$$
hence one to depth greater than three. On the long tail $T=y+\delta t$, $t=1/2+\epsilon^3X$, the correction to $\delta^2 t(t-1)$ is one to depth at least six. The central component is at $T=yt$, $t=1/2+\epsilon^3X$. Here normalize by $t^2(t-1)^2$. The remaining factor is
$$
         y^2\frac{1-1/(yt)}{1-1/y}
                \left(1-\frac{\delta/y}{t-1}\right)
              =y(y-1)(1+O(\epsilon^9)).
$$
The constant $y(y-1)$ is a cube over H. Thus all three components are the unshifted scalar Artin–Schreier components of C13/formal.md §5, with reversed deck on the center by replacing the square radical. For example $(t(t-1))/(-1/4)=1-4\lambda^3X^2$, giving $Y^3-Y=-4X^2$ after dividing by the constant cube root and writing the radical $1+\lambda Y$. This is why the unramified character at gap three does not introduce a translation of the special Frobenius.

For the six-label presentation of C28/positive-local.md §3, take $G$ at $0,\infty$ and $W^3=T\prod_{i=1}^4(T-t_i)$. With $\Delta=t_2-t_1$, put $s=(T-t_1)/\Delta$ and $x,y=(t_3,t_4)-t_1$ divided by $\Delta$. On the three components just discussed in s coordinates one has $T=1+O(\lambda^6)$ because the outer gap is at least six and $v(\Delta)=v(t_1-t_3)+3$. The coefficient relative to the ordinary normalized equation is therefore a cube times a unit one to depth at least six. In fact
$$
           [\Delta^4 y(y-1)]=2l_{12}+l_{14}+l_{24}=0
$$
by C28/six-rank.md §1. If necessary enlarge H by an unramified extension to realize the normalization. The relevant constant $\rho$ for the inner ordinary equation is $l_{14}+l_{24}-2l_{12}$ up to sign; it is unit-valued and invariant by the same formulas and the divisibility of the distances by three when the short gap is three. The outer G component near $T=1/2$ has equation $W^3=T(T-1)^4$ up to a correction one to depth at least six, thus again scalar after division of W by $T-1$. This reasoning concerns the four geometric components before removing the auxiliary scalar. As in C13/formal.md §5 the special Frobenius-square and sign assertions pass through the prime-to-three projection and addition of the true scalar. If an auxiliary scalar or a coefficient is defined only after a field enlargement, one must check that the listed normalizations already give the stated $\mathbf F_3$ models. In the present displayed normalization the coefficient $\Delta^4 y(y-1)$ is already a cube over K and no such enlargement is needed.

**Induction.** Use the same compact-model and exhaustion argument as C13/formal.md §5 to obtain $F_0^2=-3$, $\lambda=S_0 F_0$, and tame involution $[-1]$. For $j\le b-2$ the first digit on $M_j$ comes only from $\alpha,\rho$, so the three-torsion is rational over $H^{\rm nr}$ and $Y_U=\lambda^{-2}U_j$ is K-rational in Fermat normalization. This is enough in §§5.1–5.3. The parity of the depth is used only on the $\lambda$-point, which is K-rational; its three-point lift needs only positive integral H-depth. The self-test against $Y_U$ uses its actual K-rationality.

At $j=b-2$ the $\lambda$-Kummer of $Y_U$ after restriction to H has first possible grade ten, along $U_j$ alone. This follows from the normalized eigenfunction evaluation $df/\epsilon^3$ at that point as in C13/formal.md §4.3, using only the leading-coordinate relation of §5.1. In particular the e coefficient in degree ten vanishes. In Tate terms the e coefficient is precisely the restriction of the local $\beta$ up to a nonzero constant, since the e entry of the normalized $U_j$ column has order two. An anti-invariant class on K is a combination of the unramified class and $[\zeta]$. The latter restricts to exact grade ten over H by C13/formal.md §4.2, so $\beta$ is unramified. This justifies the last step of §5 over $H^{\rm nr}$ as well. No prior unramifiedness of $\beta$ at lengths greater than four is needed.

**The final tangent coordinates.** The exceptional norm stays negative by the argument of C13/formal.md §5.2. Its leading line at the last step is sign-stable even before the stronger congruence modulo $\lambda$ is proved. Indeed $d\lambda/\lambda$ commutes with semilinear sign descent; both numerator and denominator change sign. On the leading coordinates of $\lambda$ points the descent on the tangent space differs from the descent on the point by the single factor coming from $\epsilon$. Work over $H^{\rm nr}$ to lift the sign if needed. Thus the exceptional line, orthogonal to V by the true inclusion, is the e axis as in C13/formal.md §5.2.

To extend the final congruence of C13/formal.md §3, the only new first action on three-points under inertia is the rank-one $\rho$ operator on e. In the derivative notation there, the extended three-characters change under wild inertia by a linear combination of the $\lambda$ characters pulled back by $[\lambda]$. In a basis of characters dual to the residual coordinates that combination is $N_\rho$, up to one common sign or scalar, and supported on the e projector. This is exactly the transpose of the first action restricted to inertia. Thus $A_1$ changes modulo three by $N_\rho\,dg\,d\lambda$, by taking the derivative of the product of the eigenfunctions. In normalized coordinates the change of $A_1$ on the left is consequently
$$
          I+\lambda N_\rho\mathcal D_1
                    \pmod{\mathfrak m_H^7}
$$
up to that sign or scalar, since $A_1/\epsilon$ and $dg/\epsilon$ agree on reduction. The reduction of $N_\rho$ commutes with that of $\mathcal D_1$ by the e assertion just proved. Conjugation therefore fixes $\mathcal D_1$ modulo depth seven. The tame subgroup acts trivially on the three-characters. The comparison of $\mathcal D_1$ with $\mathcal D$ through depth six in C13/formal.md §3 uses only the existence of the three-points over $H^{\rm nr}$, which has been checked. Finally wild invariance through depth seven suffices there: terms of first possible depth two or four would have first difference of depth four or six, respectively. This proves constancy modulo $\lambda$ in the normalized coordinates also in this case.

This supplies the special model and Lie inputs for the supplementary odd donor at gap three. It does not deduce the original tangent comparison or local symmetric trials from these Lie inputs.


## 7. Initial compact models at short gaps zero and one

This calculation is for the remaining active compact configurations of C28/positive-local.md, with a positive short norm, any $b\ge2$ and the indicated principal or auxiliary model over K. Normalize the scalar to the Fermat coefficient. At the ordinary short gap $h=0$ or 1 put
$$
 v(y)=-h,\quad v(x-y)=d-h,\quad d\ge6,\qquad
 G(T)=\frac{T(T-1)(T-y)^2}{y(y-1)} .
$$
At $h=0$ both $y,y-1$ are units and $\bar y=-1$ in the residue field. Write $\rho=[y(y-1)]$, $\alpha=[y/(y-1)]$ with the permitted proportionality constants. The two critical points off the branch set satisfy
$$
       4r^2-(2y+3)r+y=0,\qquad
       u_i=2r_i-1=(2y-1\pm\sqrt{4y^2-4y+9})/4.
$$
They are distinct in either case. One has
$$
  u_1u_2=-1/2,\qquad
  G(r_i)=\frac{4r_i^2(r_i-1)^2}{(4r_i-3)(4r_i-1)},\qquad
  [G(r_i)]=[4]-\rho-2[u_i],\qquad
  [G(r_1)]+[G(r_2)]=\rho.                                  \tag{9}
$$
Indeed $y=r_i(4r_i-3)/(2r_i-1)$ gives the formulas. These assertions concern actual residue signs with the displayed normalization of $\rho$.

### 7.1. Fields and special fibers

At $h=0$ the roots are conjugate under the unramified quadratic over K. Their residues satisfy $r^2-r=1$. With $T=r_i+\epsilon^3 X$ at either root, the coefficient of $X^2$ on dividing the relative correction by $\lambda^3$ is
$$
                      \frac{G''(r_i)}{2G(r_i)}\equiv1 .
$$
Indeed the reduction is $(2r_i-1)/(2r_i(r_i-1)(r_i+1))$. Terms beyond the quadratic have larger depth. The actual equation has the additional factor $1-(x-y)/(T-y)$, one to depth at least six. Thus after taking a cube root of $G(r_i)$ the AS component is $Y^3-Y=X^2$ on both disks. The long disk $T=y+(x-y)(1/2+\epsilon^3 X)$ gives the usual scalar component, since $x-y$ is a cube. For the two critical disks the Frobenius descent interchanges the two curves. One can choose the two constant roots compatibly under this interchange. If the class of $\alpha$ is ramified then $\rho=0$ by $\alpha\cup\rho=0$ from the Steinberg relation: the invariant unit classes are generated by $[2]$ and their pairing with the first unit grade of an anti-invariant class is nonzero. By (9) the two critical-value classes are therefore opposite, and each is a nonzero class on the anti-invariant line for the unramified quadratic involution. Indeed $2y-1$ has depth one and
$$
              u_i=\pm\sqrt{1/2}+(2y-1)/4+O(\lambda^2).
$$
This gives a nonzero grade-one term in the trace-zero direction, whereas the class of $\sqrt{1/2}$ is invariant. The field obtained after the unramified quadratic by adjoining $\epsilon,\sqrt[3]4,\sqrt[3]{G(r_1)}$ suffices, with integral depth $E=v(\lambda)$ in that field equal to 18. More explicitly the two radicals can be chosen with product a cube root of the norm of $G(r_1)$ in K. A lift of the unramified involution fixing $\epsilon,\sqrt[3]4$ can then send either radical to the other and square to one. Its fixed field has residue field $\mathbf F_3$. This realizes the indicated interchange without an AS translation on the squared Frobenius.

If $\alpha$ is unramified or zero, write $s=2y-1$. The unit $y/(y-1)$ is $-1$ modulo $\lambda^3$ since its class is unramified and the reduction is $-1$; hence $v(s)\ge3$. This gives $\rho=[2]$. The relative error of $u_i$ from $\pm\sqrt{1/2}$ has depth at least three, with trace-zero coefficient at grade three over the quadratic residue extension. Thus it is a cube by $X^3-X$ on that residue field. It follows from (9) that both $[G(r_i)]=-[2]$. The roots may be chosen conjugately over $K(\epsilon,\sqrt[3]4)$, with no further ramification. Here $E=6$ and the unramified argument of §6 applies. The estimates of §6 for $\beta$ use the fact that the special coordinates and Frobenius are those on the descended $\mathbf F_3$ fiber.

At $h=1$ put $u=1/y$ and take the roots with $r_1=1/2-u/4+O(u^2)$ and $r_2/y=1/2+O(u)$. The first is obtained by taking the critical point of
$$
            (s^2-1/4)\frac{(1-u/2-us)^2}{1-u},\quad T=1/2+s.
$$
Write $u=a\lambda+b\lambda^2+O(\lambda^3)$ with $a=\pm1$. Anti-invariance of $[1-u]$ makes its norm a cube, so $2b+a^2=0$ in the residue field. Consequently
$$
        G(r_1)=\frac{-1}{4}
             \left(1+\frac{u^2+u^3}{2}+O(\lambda^4)\right)
                    \equiv 1/8\bmod\lambda^4 .
$$
In particular $[G(r_1)]=0$ and $[G(r_2)]=\rho$. On $T=r_1+\epsilon^3 X$ and $T=r_2+y\epsilon^3 X$ the normalized polynomials at the two scales are congruent, up to units, to $T(T-1)$ and $s^2(s-1)^2$ respectively in their own coordinates. Each critical point has nonzero second derivative after this scaling. The actual correction from the split long pair is one to depth greater than three on both disks. This gives two unshifted AS elliptic components over
$$
                         J=K(\epsilon,\sqrt[3]4,\sqrt[3]\rho),
                         \qquad v_J(\lambda)=18.
$$
The long pair gives the third one as before. Thus neither in this case nor in the ramified case $h=0$ is it necessary to adjoin the cubic field of $\alpha$ merely to get these good models.

In the auxiliary six-label model use the same coordinates as §6, with $v(\Delta)=d_{\rm out}+h$, $d_{\rm out}\ge6$. The additional factor T is one to depth at least six on the three inner disks. The constant relation $[\Delta^4y(y-1)]=0$ is unchanged and the normalized opposition $\rho$ has the same signed type by the label formulas. The fourth component is the outer scalar as in §6. All disks used in either calculation are disjoint. Each AS equation is smooth at its generic point with separable variable Y, and its smooth completion has genus one. As in C13/formal.md §5 they exhaust the genus, giving potential compact type and good reduction of the Jacobian over the indicated field by the same specialization and inertia argument. The tame involution on the model is $[-1]$. On the two interchanged components the square of Frobenius is the square of the Frobenius of $Y^3-Y=X^2$ over $\mathbf F_3$, namely $[-3]$. On all other components the square is also $[-3]$ since the coefficients are rational nonzero residue units and there is no constant. The deck divided by Frobenius in the form $\lambda/F$ is integral on the product, including the interchanged factors: geometric $\lambda$ is the height-one Frobenius up to an automorphism on each, and the permutation is an automorphism. This proves the initial special assertions needed for the isogeny argument. Prime-to-three changes and the projection or addition of the scalar factor preserve these assertions in the three-divisible category.

### 7.2. Split good Lie lattice without a first-space bound

The initial normalized differential $d\lambda/\lambda$ is integral also in the ramified $\alpha$ cases of §7.1. One can read this from the regular eigenforms, avoiding any assumption about depths of all the first Kummers before the Lie calculation.

For the ordinary model take the three holomorphic forms
$$
      A=dT/W,\qquad B=(T-y)dT/W^2,\qquad C=dT/W^2.
$$
They are eigenforms for deck, and are a basis by pole orders at infinity. On a disk with scale $s\epsilon^3$ and ordinate of size $w$ the coefficient of the first form on the reduction has size $s\epsilon^3/w$ times a unit, since the reduced coordinate X has nonzero differential on $Y^3-Y=aX^2$. The other two readings are given by the indicated rational ratios. Here and below sizes are given as valuations normalized by $v(\lambda)=1$.

For $h=0$ the two critical disks have $v(A)=v(B)=3/2$, and the ratios $B/A$ on their reductions are distinct. Indeed their cubes have residues
$$
                   \frac{(r_i-y)y(y-1)}{r_i(r_i-1)}
$$
with $r_i(r_i-1)=1$ and distinct $r_i$. For $h=1$ the two critical disks instead have
$$
            (v(A_1),v(A_2))=(3/2,7/6),\qquad
            (v(B_1),v(B_2))=(1/2,5/6).
$$
Here the two ordinate valuations are $0,-2/3$ respectively. In both cases the long component has
$$
           v(A)=3/2+v(\delta)/3,\qquad
           v(B)=3/2+2v(\delta)/3,\qquad v(C)=3/2-v(\delta)/3 .
$$
Thus the minimum of C is achieved only there. Normalizing each form to its least valuation gives three independent reductions on the elliptic components.

For the six-label case use the inner normalized coordinate s and ordinate $W_P$ with the cube scaling just established. The analogous forms in $s,W_P$ remain holomorphic, and the fourth is
$$
                         D=s(s-y)\,ds/W_P^2 .
$$
On the outer disk one has $v(s)=-m$, $v(ds)=3/2-m$, $v(W_P)=-(4m-2h)/3$, where $m=v(\Delta)=d_{\rm out}+h$. The valuations of $A,B,C,D$ there are respectively
$$
        3/2+(m-2h)/3,\quad 3/2+(2m-4h)/3,\quad
        3/2+(5m-4h)/3,\quad 3/2-(m+4h)/3 .
$$
Thus A,B,C retain their least valuations on the inner components, and D has strictly smaller valuation here than on any inner component. Explicitly $v(B_2s)=5/6-1$ at the outer one of the two inner critical points when $h=1$, and at $h=0$ the corresponding values are $3/2$. On the inner long component multiplication by s costs at most h from its indicated B value. This supplies the fourth independent reduction.

For completeness the lattice argument uses the usual identification of the abelian differentials with the integral dualizing differentials on a semistable compact-type model, after any further finite extension needed for that model. Nonzero reductions of these differentials are detected on the positive-genus components: the graph is a tree, so the node residues vanish by deleting leaves in succession, and any remaining rational components have no regular differentials. Hence a form with nonnegative valuation on all the elliptic components is integral. Otherwise multiply by the minimal positive power of a uniformizer to make it integral. Its nonzero reduction would vanish on all the elliptic components, a contradiction. Similarly the independent reductions above give an integral basis by the rank and Nakayama's lemma. This basis consists entirely of deck eigenvectors, on which the differential of $\lambda$ acts by $\pm\lambda$. Integrality descends along the base change of the good Lie lattice, and passes through the indicated three-adic direct summands. This proves the claimed split initial Lie property. By the expansion in C13/formal.md the $\lambda$ points then have exact depth $E/2$ and the three-points above them depth $E/6$.

This last argument concerns the initial lattice only. At active ramified $\alpha$ the preservation of sufficient Lie precision through the nontrivial $\lambda$-power isogenies requires an additional argument.


## 8. The long columns with ramified short movement

Assume $\alpha$ ramified in §7. Take $J$ to be the good field there, of $E=v_J(\lambda)=18$, **without** the additional cubic field of $\alpha$. We may work over an unramified extension whenever needed for coefficients. This section uses the integral three-torsor calculation and logarithmic-ball comparison of C13/formal.md, and the neighboring Lie criterion in C13/deep.md §4. The point is that the full first matrix need not vanish over J. Only the long point and a restriction bound on its Kummer are used to control the required column.

### 8.1. The restriction bound

Over the maximal unramified extension of K the two cubic generators of J have breaks $1,2$ if $h=0$ and $1,3$ if $h=1$ before adjoining $\epsilon$. For the first case the class of $G(r_i)$ has grade one in the trace-zero residue direction by §7.1, independent of the grade-one class of $\alpha$ in the rational direction. For the second case $\rho$ has valuation prime to three, and all Kummer classes with that valuation can be made units by subtracting a multiple of $\rho$. In both cases the line of $\alpha$ is ramified after restriction to $J^{\rm nr}$.

Here are the ramification details. A principal unit of first noncube depth i prime to three below $3v(\lambda)$ has cubic break $3v(\lambda)-i$. With depth and uniformizer normalized on the base, subtract one from a chosen cube root, obtaining valuation i on the cubic field, and use a prime-to-three power scaled by a base uniformizer to give valuation one. The relative change under multiplying the root by $\zeta$ has valuation $3v(\lambda)-i$; the prime-to-three power preserves this relative valuation. A nonzero valuation class similarly has break $3v(\lambda)$ by using the root of the element itself. Over K the unit breaks are at most two, whereas the nonunit break is three. For the indicated elementary abelian cubic extensions followed by the tame quadratic, the inverse Herbrand function through upper break two is $2u$ for $0\le u\le1$ and $2+6(u-1)$ for $1\le u\le2$. This follows from the two independent cubic characters with their indicated breaks and compatibility of upper numbering with quotients. For $h=0$ the continuation from two to three has slope 18. By restriction and the subgroup formula for the ramification filtration, a class pulled back from an unramified extension of K consequently has break at most eight, except possibly the valuation case $h=0$, where its break is exactly $26$. One may see exactness by taking the compositum with that class: a character of largest break, strictly above the two old breaks, contributes the entire last subgroup in the new degree-three kernel. Thus the possible first grades over $J^{\rm nr}$ are at least 46 or exactly 28. In particular neither **32 nor 34** is available.

### 8.2. A constant column before knowing its eigenvalue

At stage j suppose the good model, integral special S, and $D=d\lambda/\lambda$ integral have been proved. Work in the normalized source coordinates X of C13/deep.md §2. A basis of the numerical $\lambda$ characters is taken in the fixed residual Tate basis. The numerical map on first points is $X(Z_P)=\epsilon P/2$ for the signed representatives, with the convention there. The residue $\bar D$ in these coordinates has entries in $\mathbf F_3$, since the first characters are defined over K and the derivative change is a pullback through $[\lambda]$, as in C13/formal.md §3. Its entries modulo $\lambda$ are invariant under positive descent, by the same argument on the source derivatives. In particular the first deviations from constants below depth 18 have even depth by the tame involution. These claims use the good Lie integrality already established at stage j, and do not require all three-points to be rational over J.

Let P be a nonzero residual vector with an integral lift denoted by the same letter, such that $Y=\lambda^{-2}P$ is defined over $K^{\rm nr}$. The entries of its $\lambda$-Kummer are characters over $K^{\rm nr}$, so the restriction bound of §8.1 applies. We claim
$$
                   D P\equiv\bar D P\pmod{\lambda}              \tag{10}
$$
where the right hand side uses any signed integral lift w of the indicated residue vector. This assertion does **not** presuppose that P is an eigenvector.

Write $x=X(Y)$, and choose the scalar $x_0\in J$ with
$$
                  x_0^3-\lambda x_0=-\epsilon/2\bmod\theta^{27},
$$
for a uniformizer $\theta$ of J. Such a choice of depth three follows by applying C13/deep.md (3) to the Fermat elliptic three-point, changing its sign if necessary. Put $r=x-x_0 w$ and $E_P=DP-w$. By the same equation on the packet,
$$
       r^{(3)}-\lambda r=-\epsilon E_P/2\bmod\theta^{27}.
$$
Indeed the mixed terms have a factor three, and the replacement $w^{(3)}=w$ holds for signed representatives. If the least depth of $E_P$ is $a<18$, the least depth of r is $3+a/3<9$, necessarily integral since Y is over $K^{\rm nr}$. Thus a is 6 or 12 by tame invariance. Moreover
$$
                      D x=x_0 P+D(r-x_0 E_P)                  \tag{11}
$$
exactly, by $D^2=1$. The latter vector correction has least depth $3+a/3$ since the term $x_0 E_P$ has strictly higher depth and D is invertible integrally.

Evaluate the target torsor functions f at Y, as in C13/deep.md §2. The linear evaluation is $-\epsilon^3 D x$, and all nonlinear terms have depth at least 36. Subtract the scalar-model contribution $-\epsilon^3 x_0 P$ by dividing the respective units by powers of the actual matching Fermat torsor evaluations. The Fermat scalar three-point is rational over K, its normalization gives the same linear term after the chosen sign adjustment, and all its nonlinear terms are again of depth at least 36. Thus every resulting character is still restricted from $K^{\rm nr}$. By (11) at least one has exact noncube leading grade $27+3+a/3$, equal to 32 or 34. This contradicts §8.1 and proves (10).

If $DP$ is constant mod $\lambda$, with constant reduction w, so is $Dw$ with reduction P, by (11) or simply $Dw=P-D E_P$. The constancy of a column in turn has a ramification consequence: every residual v with $D v$ constant mod $\lambda$ has its inverse through the three-kernel fixed by inertia over J. In fact for any geometric three-point $Y_v$ above $Z_v$ subtract $x_0\,\overline{D v}$ from $X(Y_v)$. The same cubic equation forces depth at least nine for this vector difference. The subtraction is defined over $J^{\rm nr}$; inertia fixes the reduction of the difference divided by $\epsilon$. Thus the inertia difference on $Y_v$ has depth strictly greater than nine. Being a $\lambda$-point it must be zero. This uses only reduction of an integral vector, even if the three-point initially needed a ramified extension.

### 8.3. Identification of the majority and the complementary row

For $j\le b-2$ take $P=U_j$. At the last stage take
$$
                 P=U'=U+k f+l V
$$
with $k$ chosen so that $\beta+k\alpha$ is unramified over K, and l to make this vector isotropic on reduction. The choice of k is possible since the anti-invariant classes are spanned by $\alpha$ and the unramified line. Use $f'=f+nV$ perpendicular to $U'$ at this last stage. On $J^{\rm nr}$ the first digit of the action is supported on e and f, or e and $f'$ respectively. It exchanges these directions with nonzero coefficients on a generator of the remaining ramified $\alpha$ line. Its kernel on the four-dimensional space is exactly $\langle P,V_j\rangle$. This follows directly from the packet matrix after the indicated tilt, since the opposition is killed. In both cases $\lambda^{-2}P$ is defined over $K^{\rm nr}$.

By §8.2 both P and $w=\bar D P$ must be in this kernel. The true scalar vector $V_j$ lies in the majority for $\bar D$ by the genuine inclusion and the depth comparison of §5.3. The residual metric pairs $P,V_j$ to a unit. Thus the restriction of $\bar D$ to their span is self-adjoint and preserves the complement of this nondegenerate span. It remains to rule out a minority inside this span. For $j\ge1$ the vector $V_j$ is isotropic, so a minority perpendicular to it within the span is impossible. For $j=0$ the span is the ordinary g and true scalar plane. The initial g direction belongs to the majority by the isolated first-disk computation: over a sufficiently large field with a nonunit valuation twist, the pure g first image contains the entire scalar condition by the isolated-pair samples. For rotated G use its true scalar projection and remove it to obtain pure g. In the normalized logarithmic coordinates of C13/deep.md §5.1 the first nonzero graded terms of the scalar condition away from the coefficient line are on the majority, even when D is known only to be integral and not constant modulo $\lambda$. Indeed choose the integral eigenbases by the two projectors lifting residue eigenbases. The possible first grades for the two types are distinct modulo three, and the logarithm correction strictly raises depth. Apply this to a pure g sample with nonzero image over the twist extension. Its leading direction is g, so g belongs to the majority. This uses only the leading grades in that calculation.

Consequently $D P$ agrees with the majority sign times P modulo $\lambda$. We now also need the V-coordinate of $D v$ zero modulo $\lambda$ whenever v has V-coordinate zero, at stages $j\le b-2$. The same argument gives the assertion in the primed basis at the last stage. The following duality argument avoids assuming the full D matrix constant. Extend the local field to include all required constants and to trivialize first digits; take a valuation twist as in C13/deep.md §5.1. In the logarithmic description the constant column just proved gives the whole pure scalar first condition on P. Indeed the linear majority projector preserves that column modulo $\lambda$, and the coordinatewise cubic in the contraction formula also preserves it because the signed constant vector satisfies $P^{(3)}=P$. The coefficient line is supplied by kernel division. By local Kummer orthogonality the reading against P of every first Kummer then belongs to the scalar condition. This reading is a unit times the V coordinate since P is isotropic and orthogonal to the other two coordinates.

Let B be the integral rank-one exceptional projector of D. If the V row of B were nonzero modulo $\lambda$, take a column with V reading of depth $a<v(\lambda)$. We detail the logarithmic test for this assertion. Use the twist extension of ramification degree three after the preceding base change, and let $E_0$ be the integral depth of $\lambda$ before this degree-three step. In the notation of C13/deep.md §5.1 choose u to be this column of B times a parameter of the exceptional type of smallest allowed depth strictly above $6E_0$. The choice can be made with V term of depth at most $9E_0$: the extra V depth is a multiple of three strictly below $3E_0$, and the first allowed depth exceeds $6E_0$ by one or two. For the nonlinear correction one needs to know that its V term has strictly larger depth. In
$$
                   u=t-D(Dt)^{(3)}/9
$$
the V row of D is a scalar diagonal row plus a row divisible by the V-row ideal of B. Hence the V component of the correction has depth strictly above the smaller of $v(t_V)$ and $v(t)+3a$, in consistent integral valuations after base change. Choose a column attaining the minimal V-row depth a. This shows that $t_V$ has the leading term of $u_V$. That grade is of exceptional type and prime to three, while every nonzero leading scalar grade has majority type. The coefficient lines vanish on restriction to the twist extension. This contradicts the asserted scalar projection. Thus the V row of the exceptional projector is zero modulo $\lambda$. Equivalently D has V row equal to the majority diagonal modulo $\lambda$.

### 8.4. Consequences for the next stage and the donor

For $j\le b-2$ the columns $e,f,U_j$ now satisfy exactly the weaker condition needed for C13/deep.md §4. The V coordinate of the three-points above them has depth at least nine by (3) of that note and the V-row congruence just proved, even over a ramified extension for the e and f points. In particular the odd formal expansion gives the necessary depth estimates on the quotients. The subgroup calculation of §5.3 applies since $U_j$ belongs to the majority. It gives the integral S at the next stage, and the three high points and rank-one contradiction of C13/deep.md §4 give integral D there. Nothing in that rank-one argument requires the e and f inverse points already over J; they can be evaluated in a further finite extension with the indicated valuation normalization. This supplies the induction through the last step.

On the auxiliary field choose the nonunit coefficient after all fixed fields have been included, as in C28/short-donor.md. The proof in §8.3 gives pure $U_j\mathcal D$ and $V_j\mathcal D$ at every stage, using $U'$ at the last stage. Their orthogonal complement therefore carries a separate first condition on e,f (or e,$f'$). This condition stays the initial one on e,f throughout. In fact take a local Kummer with first e,f entries in that initial summand and zero long coordinates. Apply the neighbor isogeny of C13/deep.md §4 and divide by $\lambda$ by saturation, since the target first cocycle is zero. The new e,f entries are unchanged, its U entry is zero and the possible V entry is removable by the two pure long directions after taking the primed basis when appropriate. This proves inclusion of the old condition and equality follows by local dimension. The argument commutes with sign projection at the endpoints. Thus the exact first comparison of C28/short-donor.md applies to this auxiliary place also for $b>2$.

This covers the auxiliary calculation for ramified $\alpha$ under the good-model, torsor and signed normalization hypotheses of §§7–8. It makes no assertion yet about a prescribed coefficient at the original places. Those fields need not contain the good-reduction constants, and the twist there need not be of nonzero valuation.



## 9. Identifying the exceptional axis at short gap zero

Here is the promised placement detail for §§6–8. It also checks the auxiliary input for unramified $\alpha$ and short gap zero. The residual exceptional line is $f$ on the initial lattice at short gap zero and e at positive short gap in these cases. Its norm is preserved through the isogenies, giving $f'$ or e on the final lattice after the indicated tilt.

Indeed pass first to a sufficiently large field killing the first digits and all label constants, and take a valuation twist as in C28/short-donor.md. On the initial lattice the two isolated majority directions are g and the true scalar line by the first comparison used in §8.3. For the other two directions apply the first graded calculation of that section to the samples of C28/short-donor.md §§2–3. At gap zero the initial grades $j\equiv1\bmod3$ are along e, those with $j'\equiv2\bmod3$ along f. At positive gap they are along f and e respectively. The leakage there has strictly higher depth. The first list is of majority type, the second of minority type. Concretely the scalar majority condition with coefficient of valuation two has leading j from the simple-root sample, the inverse scalar condition has leading $j'$. Distinct leading grades persist on passing to the twist extension in the logarithmic description: the leading terms of the two types there have distinct residues modulo three, and the logarithm correction strictly raises depth. In making this identification one uses a sample in the *high* part on the base, with grade $2e<j<3e$ and $e$ arbitrarily divisible by three, avoiding the bottom and top boundaries. Its leading grade after restriction to the valuation cubic is $6e+j$ by the subgroup ramification formula for a second character of strictly smaller break. This gives the same residue modulo three. Alternatively all low samples can be omitted since the high ones have no leakage at all here. Thus e is a majority direction at zero gap and f at positive gap. The residual exceptional direction follows by perpendicularity.

The proof of C13/formal.md §5.2 preserves the exceptional norm regardless of its sign. Namely the special projectors of S split the exceptional direction as an elliptic-height summand. The subgroup at a step contains its λ-kernel because $U_j$ is majority, and is isotropic in the three-kernel, so the exceptional part of the isogeny is exactly λ followed by an isomorphism. Its multiplier is three, the same as the multiplier of λ, so the remaining identification preserves the polarized pairing. For ramified $\alpha$ the final exceptional line is in $\langle e,f'\rangle$ by §8.3. For unramified $\alpha$ it is perpendicular to V by true scalar inclusion. In each case the line is sign-stable by the leading-point calculation of §6. Thus it is e or a line $f+cV$, with respective norms negative and positive. This proves the assertion, with $f'=f+cV$ and the dual isotropic $U'$ chosen accordingly when the gap is zero and $\alpha$ unramified. In this last case $k$ is unconstrained by unramifiedness.

For clarity at $h=0$ and unramified $\alpha$ the initial field $H=K(\epsilon,\sqrt[3]4)$ has $v_H(\lambda)=6$ and furnishes $F^2=[-3]$ as in §7.1. The proof of §6 now applies literally through the test of the long movement: over $H^{\rm nr}$ both $\alpha$ and $\rho=[2]$ vanish, and $\lambda^{-2}U_j$ is already K-rational for $j\le b-2$. Hence $\beta$ is unramified and the final step applies. The exceptional line now lies in the plane, so the first inertia projector on e **still commutes** with the residual involution. This is the only change in the last congruence proof of §6. It gives D constant modulo λ also in this case. The auxiliary donor after killing all fixed data has majority $e,U',V$, minority $f'$. Thus the second row of packet.md §9.2 applies by C13/formal.md §§2–3. The original tangent comparison and the symmetric tests are additional inputs here.
