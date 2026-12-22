# Scalar product conditions for wild internal permutations

21 December 2026. Proof supplement to wild-slicing.md and three-elliptic-balanced.md. Everything below is local. The elliptic marking is assumed free to vary. The proof does not establish global simultaneous approximation of different markings.

## 1. Statements and notation

Let $K/\mathbf Q_3$ be finite, containing $\zeta_3$, and write $v_K(3)=2d$. Suppose first that the local internal action is pure permutation, a three-cycle through $L=K(\sqrt[3]a)$, without rotations on the stabilizer. Then **one can obtain all three zero local defects over any such $K$**. In the ramified case with $a$ a unit of Kummer depth $\delta<3d$ one may use the nonsplit unramified sign when $\delta$ is odd and a ramified quadratic sign when $\delta$ is even. Section 6 supplies another choice, nonsplit unramified at $d=3,\delta=4$.

For a quadratic sign $\epsilon$ let $K'$ be the corresponding quadratic extension. Take $b\in K'$ anti-invariant. Denote by $\ell_b(K)$ the local $\lambda$-Kummer image for $E_b:Y^2=X^3+b^2$, in
$$
       V_K=(K'^\times/K'^{\times3})^- .
$$
Here $\lambda=\sqrt{-3}$ and the identification by $\zeta_3$ is fixed throughout. Either choice of inversion gives the same subspace. The class is represented by $Y+b$ since $(Y-b)(Y+b)=X^3$. No exceptional point with $X=0$ is rational for nontrivial $\epsilon$. Put $L'=LK'$.

In pure permutation both scalar preimages are
$$
         H=\operatorname{res}^{-1}_{L/K}\ell_b(L).
$$
For $i=0,1,-1$ the subspaces $\ell_{ba^i}(K)$ lie in $H$. It suffices to prove
$$
            H=\ell_b(K)+\ell_{ba}(K)+\ell_{b/a}(K).              \tag{1}
$$
Indeed the other projection of $W$ is the intersection of those three Kummer images, by the Fourier calculation of wild-slicing.md §7. Each image is self-annihilating by local Tate duality for $\lambda$ (its dual differs by a unit). The scalar pairing is common up to nonzero scalar. Thus (1) says the dimensions of the projections add to $\dim V_K$. Self-duality of $U\to J$ gives the same dimension for $W$, proving the product condition. Equivalently the three eigen-diagonals lift to $U$ with identical pole on $\lambda$-torsion, since their sums are zero or multiplication by three. The Kummer images therefore give pure-pole classes in $W$.

## 2. A scalar filtration calculation

Normalize valuations integrally on each field. Put $e=e(K'/K)\in\{1,2\}$, $D=ed$, $v=v_{K'}$. Use a uniformizer $s$ from $K$ if $e=1$, with $s^2\in K$ if $e=2$. The possible depths of nonzero classes of $V_K$ are
$$
   \mathcal J=\{j:0<j<3D,\quad 3\nmid j,\quad j\text{ odd if }e=2\}.
$$
Each graded space has dimension $f=[\kappa_K:\mathbf F_3]$. This follows by cubing units as in wild-slicing.md §§5–6. At the critical depth $3D$ the residual cokernel is invariant since $K$ contains $\zeta_3$. A representative $1+\theta$ with $v(\theta)=j\in\mathcal J$ has exactly that depth.

We use the following normalized forms. For $e=1$, let $u$ be an anti-invariant Teichmüller unit and $b=B=u(1+\theta)$, $\theta\in K$. For $e=2$ take $u=1$, $B=1+\theta$, $b=s^3 B$. In the second case divide $X,Y$ by $s^2,s^3$ respectively, still writing $X,Y$ for the new variables. The resulting equation is $Y^2=X^3+B^2$, with $X\in K$ in both cases. The normalized $Y$ is in $K$ for $e=1$, anti-invariant for $e=2$. The Kummer formula is $Y+B$ modulo cubes.

Suppose $0<c=v(\theta)<3D$ with $3\nmid c$. At even $c$ impose the condition that $2u^2\theta/s^c$ has nonsquare residue in $\kappa_K$. This condition is optional if $e=2$ and $c/2$ is even. Then the depths occurring in $\ell_b(K)$ are exactly
$$
  \mathcal J_c=\{j\in\mathcal J:c/2<j<3D-c/2,\ j\equiv c\pmod3\}
       \ \cup\ \{j\in\mathcal J:j\ge3D-c/2\}.                       \tag{2}
$$
Every indicated graded space is filled. If $\theta=0$ the depths are exactly $j>3D/2$ in $\mathcal J$, again with full graded spaces.

Here is the proof. Let $u_0^3=u$ with $u_0$ Teichmüller. If $v(Y)>0$, write $X=-u_0^2+Z$. The equation becomes
$$
   Y^2=Z^3-3u_0^2 Z^2+3u_0^4 Z+u^2(2\theta+\theta^2).
$$
For $v(Z)<D$ the first three terms have valuation $3v(Z)$, and otherwise they have valuation at least $3D$. The constant perturbation cannot dominate by parity, by the nonsquare condition or by anti-invariance of $Y$. Its valuation cannot tie below $3D$. Thus $v(Z)=2m<D$, $v(Y)=3m<c/2$, and $Z=s^{2m}w^2$ for a unit $w$ by Hensel. Choose its sign so $Y/(s^{3m}w^3)$ has residue one. Comparing $Y$ with $s^{3m}w^3$ gives
$$
 v(Y-s^{3m}w^3)\ \ge\ \min(c-3m,\,2D-m),
$$
with equality if the two bounds differ. Dividing $Y+B$ by $(u_0+s^m w)^3$ changes no leading digit in this comparison since the additional errors have valuations at least $c$ or $2D+m$. If $c-3m<2D-m$, the first value is strictly between $c/2$ and $3D-c/2$ and congruent to $c$ mod three. Otherwise the depth is at least $3D-c/2$.

If $v(Y)=-3m<0$ (divisibility by three follows from the equation), write $S=s^{2m}X$, $T=s^{3m}Y$. Choose $w$ with $w^2=S+s^{2m}u_0^2$ and $w^3\equiv T$ on reduction. This is possible since $T^2\equiv S^3$. Then
$$
    v(T-w^3)\ \ge\ \min(c+6m,\,2D+2m).
$$
Comparing $T+s^{3m}B$ with $(w+s^m u_0)^3$ thus gives valuation at least $\min(c+3m,2D+m)$ for their difference, exact if the two arguments differ. The same two alternatives of (2) follow.

If $Y$ is a unit, $e=1$ and $Y+u$ is a unit. Choose $w^2=X+u_0^2$, $w^3\equiv Y$ on reduction. Compare $Y+B$ with $(w+u_0)^3$. For $c<2D$ the relative discrepancy is $u\theta/Y$ to leading order, by $Y-w^3\sim u^2\theta/Y$. For $c\ge2D$ the discrepancy has valuation at least $2D$. This proves the claimed upper containment. If $\theta=0$, the positive-valuation case with $v(Z)\ge D$ directly gives depth at least $3D/2$ and the other calculations do too.

Finally each pair $j,3D-j$ in $\mathcal J$ contributes exactly one allowed depth by (2), as it also does for $\theta=0$. Since $\ell_b$ has half the dimension of $V_K$, every indicated graded space is filled.

## 3. Restriction in the unit filtration

For a ramified unit parameter take $a=1+\eta\in K$ of maximal depth $\delta<3d$ prime to three. Put $t=3d-\delta$, $A=e\delta$, $T=et$. Let $\beta=\sqrt[3]a-1$, so $v_{L'}(\beta)=A$ and $L'/K'$ is totally ramified of degree three. For any unit class in $K'$ represented by $1+z$ of depth $j=v(z)$ with $3\nmid j$ and $j\ne A$ the restricted depth is
$$
        j_L=
        \begin{cases}
        3j+2T & j<A,\\
        6D+j & j>A .
        \end{cases}                                                \tag{3}
$$
When $j>A$ is even the square class of the leading coefficient in the residue field agrees with that at $K'$, with compatible choices of residue field. For invariant classes from $K$ the same is true over the residue field of $K$ by doing the calculation over $L/K$ first.

To see this, expand $z$ successively over $K'$ in monomials $z_n=c_n^3 s^{n-i_n A}\eta^{i_n}$ for $n\ge j$, choosing $i_n\in\{0,1,2\}$ to make $3\mid n-i_n A$ and Teichmüller coefficients $c_n$. Put $w_n=c_n s^{(n-i_n A)/3}\beta^{i_n}$ and $w=\sum w_n$. Then $v_{L'}(w_n)\ge n$. The relation $\beta^3/\eta=1-3(\beta+\beta^2)/\eta$ gives
$$
 v_{L'}(z_n-w_n^3)\ge3n+2T,
$$
exact for $n=j$. Mixed terms of $w^3$ have valuation at least $6D+3j+1$. Comparing $1+z$ with $(1+w)^3$, the competing discrepancy is therefore $-3w$ of valuation $6D+j$. Taking the minimum gives (3), an actual Kummer depth since it is prime to three and below $9D$. In the latter case $-3$ is square and $w^3$ has the leading coefficient of $z$ in $L'$, proving the square-class assertion. In the ramified-sign case a coefficient of valuation $j$ in $K$ pulls back to a coefficient at depth $2j$ relative to a square-root uniformizer, with the same residue. One may choose this uniformizer over $L$ by dividing $s$ by a suitable integral power of a uniformizer of $L$. The possible change of scaling when comparing even depths in $L'$ is a square.

## 4. Choice for pure permutation

For $a$ as in §3 take $e=1$ for odd $\delta$, $e=2$ for even $\delta$. Let $\gamma$ be the first integer above $\delta$ congruent to $-\delta$ modulo three. If $\gamma<3d$, take $c_0=1+\theta_0\in K$ of depth $\gamma$, subject to the nonsquare condition of §2 with $c=e\gamma$ whenever that is even. This is one free choice of the leading unit digit. Take $B=u c_0/a$ and normalize $b$ as in §2. If $\gamma>3d$, so $t=1$, instead take $c_0=1$. The case $\gamma=3d$ never occurs.

I claim $H$ is precisely the subspace with depths greater than $A/2$. First, in $L'$ remove $a$ as a cube. When $c_0\ne1$, its new depth is $\alpha=6D+e\gamma$ by (3), and (3) preserves the nonsquare condition whenever needed. The value of $e$ is unchanged over $L$. For any $j<A/2$ in $\mathcal J$, the restricted depth is $3j+2T\equiv A\pmod3$. This is the wrong middle residue for $\ell_b(L)$ since $\alpha\equiv-A$. It is below the upper tail because
$$
    3j+2T < 9D-\alpha/2
       \quad\Longleftrightarrow\quad
       A/2-j>e(\gamma-\delta)/6 .
$$
For $e=1$ the left difference is at least $1/2$, and for $e=2$ it is at least one by oddness of $j$. If $c_0=1$, the same comparison holds with tail threshold $9D/2$, since $t=1$. This excludes every class with $j<A/2$, and equality is absent by parity.

Conversely the scalar space $\ell_b(K)$ with depth parameter $A$ supplies all graded spaces of residue $A$ above $A/2$, as well as the full upper tail. There is no issue at the lower endpoint by the chosen parity. For the missing residue $-A$, the space $\ell_{ba}(K)$ supplies every needed graded space since no $j\equiv-A$ lies in
$$
                A/2<j\le e\gamma/2 .
$$
Indeed $2j-A$ would be positive, a multiple of three, and at most $e(\gamma-\delta)$. For $e=1$ this is impossible, and for $e=2$ the multiple would have to be even and at most four. For $c_0=1$, no admissible $j$ lies in $A/2<j\le3D/2$ by the same parity and $t=1$. Using the depth filtration, these two spaces span the entire claimed subspace. This proves (1).

If $v_K(a)\not\equiv0\bmod3$, take $e=1$ and $v_K(b)=0$. The two twists by $a$ and $a^{-1}$ have complementary nonzero valuations modulo three. As in wild-slicing.md §5 every nonzero scalar class has depth of the corresponding residue, so their sum is full by dimensions. Finally an unramified permutation can be handled by the good curve and flat comparison of three-elliptic-balanced.md §6, or by the ordinary norm argument. This completes the proof for pure permutations.

## 5. A warning about non-pure permutations

Now suppose $L/K$ is a cyclic totally ramified cubic extension, its lower break is at least two, and the rotation on the stabilizer is represented by $A_0\in L^\times$ with $3\nmid v_L(A_0)$. For any $b$ with $b^2\in K^\times$, the scalar preimages of $\ell_{b A_0}$ and $\ell_{b/A_0}$ cannot coincide. This applies even if the sign is trivial. In particular the zero-defect test here cannot be obtained by a general permutation argument that ignores rotations.

For the proof allow $K'=K$ for a trivial sign. Take a nonzero class of depth $3D-1$, in the minus component if appropriate. It restricts to a nonzero class of depth $9D-1$. Formula (3) gives this for a unit defining the extension since the break is $3d-\delta$. To verify that break directly, a uniformizer of $L$ is $\beta^i$ times a power of the base uniformizer with $i=1$ or $2$, and $\sigma(\beta)-\beta=(\zeta-1)(1+\beta)$ for a suitable generator. For a nonunit extension generator of valuation prime to three, choose an $L'$-uniformizer whose cube is a $K'$-uniformizer. Dividing out the cube of a digit at depth $3D-1$ in $L'$ then leaves the nonzero $-3w$ term of depth $9D-1$, exactly as above.

The valuations of $b A_0$ and $b/A_0$ in $L'$ are opposite nonzero residues modulo three. For either parameter $B$, every nonzero unit Kummer class has depth congruent to $v_{L'}(B)$ modulo three, allowing also the possible top depth $9D$ in the trivial-sign case. Indeed a unit class must come from $v(Y)<v(B)$, with $3\mid v(Y)$, using the ratio $(Y-B)/(Y+B)$. Equality of valuations for a split sign forces one of $Y\pm B$ to have larger valuation, giving a nonunit class modulo cubes, as do the exceptional points. For a nonsplit sign the leading digits could not cancel. Conversely when the residue matches, every leading digit at depth $9D-1$ is attained. Choose $Y_0=X_0^3\in L^\times$ with $v(Y_0)=v(B)-(9D-1)$ and vary its leading coefficient. The parity is compatible when the sign is ramified, since both $v(B)$ and $9D-1$ are odd. Then take
$$
          X=X_0^2,\qquad Y=Y_0\sqrt{1+(B/Y_0)^2}.
$$
This prescribes every leading digit at $9D-1$, the last available depth for nonsplit sign. In the trivial-sign case one must also prescribe the $9D$ digit. The chosen $Y_0$ is a cube and hence does not vary at the next digit. Instead, for this case the class of depth $3D-1$ on $K$ is allowed to vary by its top unramified class. Restriction on the unramified line is bijective because $L/K$ is totally ramified. Thus at least one restricted class of that depth lies in the matching space, and none lies in the other. This proves the warning.

## 6. Nonsplit unramified sign at $d=3,\delta=4$

Use a $K$-uniformizer $p$ and write $a=1+\eta$, $v_K(\eta)=4$. Then
$$
          s=(\sqrt[3]a-1)/p,\qquad q=\eta/p^3
$$
are uniformizers of $L$ and $K$, respectively. Take a nonsplit unramified sign, anti-invariant Teichmüller $u=u_0^3$, and
$$
       b=u(1+\theta),\qquad v_K(\theta)=2,
       \qquad 2\bar u^2\,\overline{\theta/q^2}\text{ nonsquare in }\kappa_K.
$$
The available $K$ depths are $1,2,4,5,7,8$. By (2), $\ell_b(K)$ fills $2,5,8$. It and $\ell_{ba}(K)$ together fill $4,7$ too. Indeed take a representative of depth $2$ or $5$ with $v_K(Y)=0$ or $-3$ respectively (these follow from the proof of (2)). Keep $X$ and choose $Y'$ close to $Y$ on the curve with twist $ba$. The leading relative change in $Y+b$ is $b\eta/Y$, at depths $4,7$ respectively and with every leading coefficient available, by varying the unit part of $Y$. Concretely $X$ may be chosen with any residue giving $Y^2=X^3+\bar u^2$ for a prescribed nonzero residue of $Y$, or with the corresponding leading terms at $v_K(Y)=-3$.

It remains to rule out depth one in $H$. Use Teichmüller digits relative to $s$. The equation
$$
        q=s^3+3s/p^2+3s^2/p
$$
gives $q=s^3(1+z_{10}s^{10}+z_{13}s^{13}+z_{14}s^{14}+O(s^{16}))$ for some digits $z_i$, $z_{10}\ne0$. Indeed $p/q$ and $3/q^6$ are base units, so their expansions up to order five have only exponents zero and three. For any $K'$ unit with initial expansion $1+\sum_{i\ge1} h_i q^i$, divide by the cube of $1+\sum_{i\ge1}h_i^{1/3}s^i$. All mixed cube corrections have depth at least $19$. The resulting expansion through depth $17$ contains only exponents $13,16,17$ aside from the constant. Its depth-$17$ coefficient equals $\kappa=\bar z_{14}/\bar z_{10}$ times its depth-$13$ coefficient. These digits are unique for the class: a cube congruent to one at depth $13$ can first differ only at a multiple of three here, hence cannot change either digit without also changing the digit at depth $15$.

The same division applied to $1+\theta$, now through depth $20$, lets us replace $b$ over $L$ by
$$
     B=u(1+\xi),\qquad
     \xi=z_{16}'s^{16}+z_{19}'s^{19}+z_{20}'s^{20}+O(s^{21}),
     \quad z_{16}'\ne0,
     \quad \bar z_{20}'=\kappa\bar z_{16}'-\overline{3/s^{18}}\,\omega ,
$$
where $\omega^3=\overline{\theta/q^2}$. The term at depth $20$ in excess of $\kappa$ times the depth-$16$ coefficient comes exclusively from the mixed cube term $3\omega s^2$ in the denominator.

By (3) the restriction of a depth-one class has depth $13$. Any class of $\ell_B(L)$ of this depth must have $v_L(Y)=3$ and $X=-u_0^2+s^2 w^2$ as in §2, with $w$ a unit in $L$. In fact $D_L=9$, $c_L=16$, and $13=16-3$. The nonsquare condition at this new $c_L$ need not hold. Even if $v_L(Y)=8$ occurs it gives depth $8$, not $13$, by comparing $Y+B$ with $u$ directly.

Expand the equation and take the square root with $Y\sim s^3w^3$. Modulo $s^{18}$ one obtains
$$
    \frac{Y+B}{(u_0+s w)^3}
       \equiv 1+\frac{u\xi}{s^3w^3}+\frac{3u_0^4}{2u s w}.
$$
Indeed $Y-s^3w^3$ has depth $13$ with contributions from $2u^2\xi$ and $3u_0^4s^2w^2$ after division by $2s^3w^3$. The numerator term $u\xi$ combines with the first to cancel the denominator correction at depth $16$. All cube cross terms in the denominator have depth at least $19$. Since $w^{-3}$ has only exponents divisible by three to the needed precision, the resulting expansion has no digits at depths $14,15$, and the digit at $17$ is $\kappa$ times the digit at $13$ exactly if
$$
           \bar w^2=2\bar u_0^2\,\omega .
$$
This is impossible by the chosen nonsquare condition, after cubing. The expansion therefore cannot represent a restricted class: two representatives starting at depth $13$ and having zero digit at depth $15$ cannot differ by a cube changing the digit at depth $17$. Thus $H$ contains no class of depth one, completing (1).

## 7. Split rotations supported on a cyclic character

Suppose the local action is by rotations $(a^{e_1},a^{e_2},a^{e_3})$, $e_i=0,1,-1$. If the exponents are not all equal, the local scalar defects can all be made zero for any base $K$ as above. In fact, when $a$ is a ramified unit, the choices can be the same for every nonconstant such triple and for the pure permutation cut out by $a$.

To see the product assertion, multiply the three minus slots by $-1$. On the six slots the lattice of $U$ now has a single condition of vanishing total residue, and the pole of $M$ is $\lambda^{-1}{\bf1}$. We may reorder all six slots for this lattice calculation. Partition them into two triples, each constant or containing the three rotations $0,1,-1$ once each. This is always possible. If exactly one exponent is nonzero, take a constant zero triple and a mixed one. With two nonzero exponents take two mixed triples. With three take the two constant triples. For each part use the corresponding three-coordinate lattice with zero total residue and its own pole. If the Kummer image has the product property for each part, it has it on all six coordinates. Indeed a class lying in all six scalar spaces lies in the pole projection for each part. The two pure-pole lifts map under addition to a pure-pole lift for all six, as the coefficients of the two separate poles add to the global pole with no residual term. The map exists on the lattices since a pair of sum-zero triples has sum zero. One may equally use the resulting map on $H^1(U)$.

A constant triple has the product property by the diagonal lift of wild-slicing.md §7. A mixed triple has it by applying the same section's Fourier involution on three coordinates to the pure permutation case. The involution interchanges the standard and neighbor lattices and preserves sum and intersection. It exchanges pole and residue in their quotient. Consequently the product property is unaffected.

It remains to identify the two scalar preimages. If all three exponents are nonzero but not all equal they coincide by inspection. If zero and both signs occur they coincide as well. Otherwise one needs
$$
          \ell_b\cap\ell_{ba}=\ell_b\cap\ell_{b/a}.               \tag{4}
$$
For a nonunit $a$, invert it if necessary so that $v_K(a)\equiv1$. Use the unramified nonsplit sign, and take $b/a=u(1+\theta)$ with $\theta$ of depth two satisfying the nonsquare condition of §2. Then $\ell_b$ has depths congruent to one, while both other spaces have only depths congruent to two. Thus (4) holds and (1) still holds. Unramified characters are covered by good reduction.

In the ramified unit case replace the choice of $b$ in §4 by $ba$, so its normalized unit is $u c_0$. This permutes the three summands of (1) and leaves $H$ unchanged. The spaces $\ell_{ba}$ and $\ell_{b/a}$ now have depth parameter $A$ and complementary middle residues to that of $\ell_b$. Each intersection in (4) is exactly the full subspace of classes of depth $>3D-A/2$. For clarity, in the middle of $\ell_b$ this is immediate from the residues. At its upper endpoint and above, the possibly indeterminate strip is
$$
    3D-e\gamma/2 \ \le j < 3D-A/2,\qquad j\equiv A\pmod3 .
$$
It is empty by applying the interval calculation of §4 to $3D-j$. For $c_0=1$ use the same parity check there. Finally both spaces fill their entire upper tails by (2), which proves (4). This proves the claim. It does not assert the constant nonzero case for arbitrary $K$, which separately requires $\ell_{ba}=\ell_{b/a}$.

## 8. Two split rotations and one zero slot

A useful simultaneous consequence is that every split triple $(a_1,a_2,1)$ (multiplicative notation) works if $d\le3$. The argument also works for larger $d$ with the break inequality below. Treat trivial or unramified actions by the good model. If either valuation is nonzero use the nonunit choice in §7 for that direction, making both scalar preimages zero. If the least unit depth $\delta$ is one or two, apply wild-slicing.md §§5–6 to the corresponding direction and the trivial slot, again giving both scalar preimages zero.

Thus let $\delta\ge4$ be the least ramified unit depth. Use §7's choice with this $\delta$. All twists by either direction or inverse lie at depths at least $A=e\delta$ after normalization. Since $A/2$ is not an admissible depth, the upper tail
$$
                      I=\{h:\operatorname{depth}(h)>3D-A/2\}
$$
lies in every scalar space, with zero included. This follows from (2), or directly by self-annihilation and the lower depth bound of §2. In applying that bound at a larger depth $c>A$, the exceptional equality $v(Y)=c/2$ is harmless since it is still above $A/2$. The elementary unit pairing used here is that units whose depths add to more than $3D$ pair trivially for the cubic Hilbert symbol. For the minimal direction the two intersections with the zero slot are exactly $I$ by §7, so the two full scalar preimages agree and equal $I$.

Partition the six slots as $(1,a_i,a_i^{-1})$ for $i=1,2$. For one of these triples the space of classes lifting as pure poles is the annihilator of
$$
         H_i=\operatorname{res}_{L_i/K}^{-1}\ell_b(L_i),\qquad
             L_i=K(\sqrt[3]{a_i}).
$$
Indeed under Fourier it is the space of pure residues on the permutation side. It annihilates the pole projection by the perfect cross pairing of pole and residue for the self-dual kernel $J/U$ and has the required dimension. Equivalently it is the norm of $\ell_b(L_i)$ by the restriction-corestriction adjunction. For a trivial direction use the constant triple directly. Thus it suffices to show $H_i$ has no class of depth $j<A/2$, since the pure-pole lifts then add as in §7.

For the minimal depth this is §4 applied to that direction, with the same choice of $c_0$. An unramified cubic extension preserves the lower depth calculation of §2. For a deeper ramified unit of depth $\eta>\delta$, we have $\eta\ge\gamma$. Put $T_i=e(3d-\eta)$. Formula (3) gives restricted depth $3j+2T_i$. The normalized twist has depth at least $3e\gamma+2T_i$ up to cubes, including at equality $\eta=\gamma$ where the two leading terms in the proof of (3) may cancel. It follows that such a class is excluded if
$$
              T_i<\frac32(e\gamma-2j).                              \tag{5}
$$
In fact this puts its restricted depth strictly below half the depth of the twist. This argument needs only the lower bound of §2. If the twist is a cube or unramified, use the lower bound $9D/2$ instead, as follows from the same comparison for a perturbation at depth at least $9D$.

To check (5), if $\delta\equiv1\bmod3$, then $A/2-j\ge3e/2$ by the parity and absence of multiples of three in $\mathcal J$. If $\delta\equiv2\bmod3$ use $A/2-j\ge e/2$. Thus (5) holds if $3d-\eta<6$ or $3d-\eta<9/2$, respectively. Both bounds hold at $d\le3$ since $\delta\ge4$ and $\eta\ge\gamma$. This completes the proof.

## 9. All pure permutations with a nonsplit unramified sign

The choice of sign for pure permutation can be made uniform on ramified actions. The only additional case is a unit $a=1+\eta$ of even depth $\delta$, since §4 already uses the desired sign for odd depth. The proof generalizes §6, including the secondary terms needed at small breaks. 

Take $t=3d-\delta$, and let $h=1$ for $\delta\equiv2\bmod3$ and $h=2$ for $\delta\equiv1\bmod3$. Let
$$
     c=\delta-h,\quad r=2h,\quad C=3c+2t=6d+c-r.
$$
We assume $\delta$ even, so $c>0$, $c\equiv-\delta$, and $c$ has parity opposite to $\delta$ for $h=1$ and is even for $h=2$. Choose $b=u(1+\theta)$ with $v_K(\theta)=c$, imposing the nonsquare condition of §2 for even $c$.

The sum of $\ell_b$ and $\ell_{ba}$ contains all classes of depth $>c/2$. Indeed (2) leaves only the middle depths $j'\equiv\delta\bmod3$. Every such $j'$ has $j=j'-h>c/2$, since $2j'-c$ would otherwise be a positive multiple of three at most $2h$, and when $h=2$ it must also be even. Take the representative at depth $j$ in §2 with $v_K(Y)=c-j$. Keeping $X$ and changing $b$ to $ba$ again gives relative leading change $b\eta/Y$, of depth $j'$ and with every leading digit, since the unit part of $Y$ is arbitrary in the middle-depth construction. This proves the assertion by filtration.

Suppose for contradiction a class of depth $j\le c/2$ were in $H$. Write
$$
          J=3j+2t,\qquad m=c-j .
$$
By (3) the restricted depth is $J$ and the twist over $L$ has normalized depth $C$. Since $J<9d-C/2$, $J\equiv C$ and the endpoint $C/2$ cannot have that residue, §2 forces $J>C/2$ and
$$
           J=C-3m,\quad v_L(Y)=3m,\quad m\ge c/2.
$$
The optional exceptional case $v_L(Y)=C/2$ gives that same depth, hence is irrelevant. Set $R=C-6m>0$. It satisfies $R\equiv C\equiv\delta$ modulo three. For $h=1$ it is odd and at least five. For $h=2$ it is even and at least four. Also $R\le2t$. In particular $h=1,t=1$ leaves no candidate.

Choose an $L$-uniformizer $s$ and a $K$-uniformizer $q$ with
$$
              q=s^3(1+z s^{2t}+\text{higher terms}),\qquad
              \bar z\ne0 .
$$
Indeed take $s=p^u\beta^v$, $q=p^{3u}\eta^v$ with $p$ a base uniformizer, $v=1$ or $2$ and $3u+v\delta=1$, and use §3. In addition, through relative depth $r$ after $2t$, only the offsets $0,3,r$ can occur, with $3$ omitted if $r=2$. To see this, expand $(1-3(\beta+\beta^2)/\eta)^{-v}$. A base unit expanded in $s$ has only offsets divisible by three up to four, since $2t\ge4$ here. The normalized leading factor $\beta/s^\delta$ is $(\eta/p^\delta)^u(\beta^3/\eta)^u$. The extra factor $1+\beta$ enters only if $\delta\le r$, which for the candidates here means $\delta=r=4$. The quadratic term can enter only for $2t=r=4$.

Use Teichmüller digits. Let $\kappa$ be the ratio of the digit of $q/s^3$ at $2t+r$ to its digit at $2t$, and work now in the residue field for all such coefficients. For a class of depth $n=j$ or $c$ in $K$ or $K'$, write its representative as $1+\sum_{i\ge n}x_i q^i$ and divide by the cube of $1+\sum_{i\ge n}x_i^{1/3}s^i$. The leading digit at $3n+2t$ is $n x_n z$. The only other offsets through $r$ are $3$ when $r=4$, and $r$ itself. At offset $r$ the digit is
$$
  n x_n z\left(\kappa+[2t=r]\frac{n-1}{2}z\right)
       -[n=c]\,P x_n^{1/3},
       \qquad P=\overline{3/s^{6d}}.                               \tag{6}
$$
This is the binomial expansion. Terms involving other $x_i$ can affect only offset $3$, and multiplication by an inverse series supported at multiples of three cannot affect offset $r$. The lowest mixed cube correction occurs at $6d+n$, an offset $2(\delta-n)$ reaching $r$ only for $n=c$. The residue notation is legitimate since carries cost at least $6d$ in $s$-valuation.

Apply this to the twist to write $B=u(1+\xi)$ over $L$ after removing a cube. Denote its normalized digit at $C$ by $Z_0=c\omega^3 z$, where $\omega^3$ is the leading digit of $\theta$ over $K$. Put $X=-u_0^2+S^2$, $S=s^m w$, $w$ a unit chosen as in §2. Through depth $J+r$ the Kummer representative is
$$
 \frac{Y+B}{(u_0+S)^3}
 \equiv
 1+\frac{u\xi}{S^3}
 +[2m=c]\frac{3u_0^4}{2u S}
 -[R=r]\frac{u^3\xi^2}{2S^9}
       \pmod{s^{J+r+1}} .                                         \tag{7}
$$
Here the terms in $Y^2-S^6$ are $2u^2\xi$, $3u_0^4S^2$, $-3u_0^2 S^4$ and $u^2\xi^2$. The second contributes at offset $6d-m-J=r+2m-c$, and the quadratic square-root correction from the first contributes at offset $R$. The remaining terms occur later. As in §6 the numerator term $u\xi$ combines with the linear square-root term to divide exactly by $u+S^3$. Corrections caused by cube cross terms in the denominator start at $6d+m>J+r$.

For any restricted class of depth $J$, (6) requires the offset-$r$ digit to equal its leading digit times $\kappa+[2t=r](j-1)z/2$. This constraint is unchanged when comparing two representatives of these shapes modulo cubes. Indeed $J+r<9d$, $J+r$ is prime to three, and any possible first different digit through that depth would occur at an exponent prime to three, since $J,J+3,J+r$ are all prime to three. Also $w^{-3}$ has only offsets divisible by three to this precision.

Substitute (6) into (7) and divide the offset-$r$ discrepancy by $u/w^3$. Its vanishing would say in the residue field that
$$
    -P\omega+[2m=c]\frac{P w^2}{2u_0^2}
       -[R=r]\frac{u^2 Z_0^2}{2w^6}
       +[2t=r]\,Z_0\,\frac{c-j}{2}z=0 .                            \tag{8}
$$
If $h=1$ only the nonzero first term remains. For $h=2$, $\omega$ has been chosen so that $2u_0^2\omega$ is nonsquare. Put $B_0=w^2/(2u_0^2\omega)$, a nonsquare. If $2m=c$ and $R>r$ then (8) would give $B_0=1$. If $2m>c$ and $R=r$ it would give $w^6=-u^2 Z_0^2/(2P\omega)$, impossible since $-P$ is square and the right side is nonsquare. If neither term is present there is again only the first term. Finally, having $2m=c$ and $R=r$ gives $2t=r=4$, $j=c/2\equiv1$ modulo three and $Z_0=-\omega^3 z$. Equation (8), divided by $\omega$, becomes
$$
             P(B_0-1)+\omega^2 z^2(1-B_0^{-3})=0 .
$$
In characteristic three this forces $B_0=1$ or $-P=\omega^2 z^2(B_0-1)^2/B_0^3$, both impossible. This contradiction proves (1) in all remaining ramified cases.

## 10. Split rotations after tame enlargement

Here is a uniform nonsplit unramified choice for the tame extensions relevant to a six-point action at three. Take a split rotation triple $(a_1,a_2,1)$. It works if either valuation is nonzero, if there is at most one depth among the ramified unit directions, or if $d=m$ is prime to three and the two depths are $m,2m$. Thus the cases of equal depths or the pair $1,2$ over an initial field with $d=1$ survive every tame enlargement. Depths below $3d$ multiply by the ramification index, directly by retaining the given nonmultiple-of-three digit. Unramified directions may be present.

Use the nonunit and unramified arguments already given. Otherwise let $\delta$ be the smallest ramified depth. If $\delta$ is odd, choose the **recentered** twist of §7 with $e=1$, normalized parameter $B=u(1+\theta)$ where $c=v(\theta)=\gamma$, or $\theta=0$ if $t=1$. If $\delta$ is even choose §9, with $c=\delta-h$. In the odd case put $l=\delta/2$ and in the even case $l=c/2$.

For each minimal direction the pole condition on the three slots $(1,a_i,a_i^{-1})$ is exactly
$$
      I=\{x:\operatorname{depth}(x)\ge 3d-\lfloor l\rfloor\},
$$
with zero included. More precisely $I$ is the annihilator of the space with all depths $j>l$. For odd $\delta$ use §7. For even $\delta$ observe that $H$ from §9 is unchanged when replacing $a_i$ by its inverse, and already equals the sum of $\ell_b$ and either individual twist. Taking annihilators shows both pairwise intersections equal $I$. The Kummer product condition for each corresponding triple follows by Fourier from (1).

All deeper directions give pairwise intersections containing $I$. For even $\delta$ the parameter $c$ and the nonsquare condition at even $c$ are unchanged by a deeper twist. For odd $\delta$ the deeper twists have depth strictly larger than $\delta$ and the lower endpoint $\delta/2$ is already excluded. The lower bound in §2 therefore suffices. As in §8 it remains to exclude every depth $j\le l$ from the second direction's preimage $H_2$. For an unramified direction this follows immediately from §2, as a nonsquare stays nonsquare under an odd residue extension.

Consider then $\delta=d=m$ and the deeper depth $2m$. For $m=1,2$ no positive $j\le l$ occurs. Otherwise $0<c<2m$. Let $K$ denote the current local field and $L=K(\sqrt[3]{a_2})$. Use the notation of §9 **only for the deeper extension**, with
$$
       T=m,\quad J=3j+2m,\quad C=3c+2m,\quad n=c-j .
$$
The restricted class and normalized twist have depths $J,C$ by (3). We have $j\le c/2$ and $J<9m-C/2$. As before $J\equiv C$ excludes the endpoint $C/2$, so $J>C/2$ is necessary. Hence $v_L(Y)=3n$ and
$$
        0<R=C-6n=2m-3(c-2j)\le2m,\qquad R<2(2m-c).                \tag{9}
$$
The strict inequality is immediate for $c<m$; for $c>m$ use $2j<m$.

Choose $q=s^3(1+\chi)$ as in §9 with $v_L(\chi)=2m$, $\chi/s^{2m}$ of residue $z$. Expand a restricted representative of depth $k=j$ or $c$ as there and divide by the same digit cube. Writing the result as $1+\xi_k$, one has, through offset $R$ relative to depth $3k+2m$,
$$
   \frac{\xi_k}{s^{3k}\chi}
        =D_k(s^3)+[R=2m]\chi\,\frac{k-1}{2}D_k(0)
                      \pmod{s^{R+1}},
        \qquad D_k(0)\ne0.                                       \tag{10}
$$
The coefficients of $D_k$ are Teichmüller lifts to this precision. Indeed the numerator expansion to first order in $\chi$ has only powers of $s^3$ times $\chi$. The second binomial term appears only when $R=2m$, with the indicated ratio of leading coefficients. Mixed cube corrections have offset at least $2(2m-k)>R$ by (9). The inverse denominator contributes only powers of $s^3$ at this precision. Formula (10) deliberately keeps $\chi$ unexpanded.

Write $B=u(1+\xi_c)$ for the normalized twist over $L$, $X=-u_0^2+S^2$, $S=s^n w$. The Kummer expansion (7) takes the form
$$
 \frac{Y+B}{(u_0+S)^3}
    =1+\frac{u\xi_c}{S^3}-\frac{u^3\xi_c^2}{2S^9}
                    \pmod{s^{J+R+1}} .
$$
The omitted term of order $6m-n$ has offset $2(2m-c)+2n-c>R$. After subtracting one and dividing by $s^{3j}\chi$, compare with (10) for $k=j$. Before offset $R$ the only possible mismatches are at offsets divisible by three, as $w^{-3}$ too has this form. These represent actual mismatches of cube classes since $J$ is prime to three. At offset $R$, also prime to three, the exponent $J+R$ remains prime to three and is below $9m$. Consequently equality of classes forces equality of that coefficient as well.

If $R<2m$, the quadratic square-root term is the only nonzero discrepancy at offset $R$, impossible. If $R=2m$ we have $2j=c$ and $c$ even. Put $Z_0=zD_c(0)=zc\,\overline{\theta/q^c}$ in the residue field. As in (8), equality would require
$$
                (c-j) z Z_0 = u^2 Z_0^2/w^6 .
$$
Thus $w^6=2u^2\overline{\theta/q^c}$, impossible by the nonsquare condition (which is independent of the uniformizer since $c$ is even). This proves the exclusion and hence the stated simultaneous result.

When all directions are unramified one may insist on the nonsplit unramified sign as well. Take $b=u$ Teichmüller. Every unramified twist has a representative with $\theta=0$ or $v(\theta)\ge3d$. The proof of §2 gives only depths $>3d/2$ in either case, hence all of them by dimensions. This also applies over an unramified cubic extension. Restriction preserves these depths, so $H=\ell_b$ and both the split and permutation product criteria hold. This argument does not require a good model with the prescribed sign.
