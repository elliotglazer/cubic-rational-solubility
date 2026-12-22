# C09. Complete local projections at the wild place

Use the hypotheses of `result.md`. The following argument applies for every $n=v_3(a)\ge2$ and no hypothesis on the degree or sign of a finite extension $K/\mathbf Q_3$. Normalize the depth valuation by $v(3)=1$. Write $K_K(U)$ for the odd elliptic Kummer space measured by $Y$ on $Y(Y+U)=X^3$. Keep the rational-branch genus-two model and basis of `notes/fano-rational-genus-two.md` §1. Then
$$
 K_{F,K}^-(T)=K_K(1/T)\, t\ \oplus\ K_K(TD)\, e.
$$
In particular this gives both projections and both pure directions, including at the borderline $n=2$. It uses only the first layer.

Indeed $r,s$ are unit cubes with $h=r-s=D/27$ of depth at least two. A quantity of depth strictly greater than $3/2$ added to one gives a cube over every finite local extension, by the principal-unit logarithm. For a point on
$$
 T X^3=(z-r)(z-s)/z
$$
away from ramification points, first take $v(z-r)\le0$. Then $(z-s)/(z-r)$ is a cube, so $Tz(z-r)$ is a cube. If $v(z-r)>3/2$, the reading $z$ itself is a cube. In the remaining case put $w=z-r$ and
$$
 w'=w\sqrt{1+h/w},\qquad z'=r+w'.
$$
Use the square root congruent to $1$ on the residue field. Then $v(z'-z)=v(h)>3/2$ and $z,z'$ are units. As $(w')^2=(z-r)(z-s)$, we have $z'\sim z$ modulo cubes and $Tz'(z'-r)$ a cube. Taking $Y=-z'/(rT)$ gives an elliptic point with the required reading up to a torsion reading, since $Y(Y+1/T)=z'(z'-r)/(r^2T^2)$. In the first case use $z'=z$.

For the second coordinate $v'=(z-r)/(z-s)$ use
$$
 (T/h^2)X^3=v'/((1-v')(r-sv')).
$$
If $v(1-v')\le0$ replace $r-sv'$ by $s(1-v')$ modulo cubes. If $v(1-v')>3/2$ the reading is trivial. Otherwise take $w=1-v'$ and replace $v'$ by $v''=1-w\sqrt{1+h/(sw)}$. As before this does not change its class, and $s(1-v'')^2=(1-v')(r-sv')$. Consequently $v''(1-v'')\sim T/h^2$. Here take $Y=-(T/h^2)v''$, and $T/h^2\sim TD$ as desired. These calculations hold over the residue field of any point on the curve, with the same depth convention. Norm of an elliptic Kummer is again a Kummer by the trace of points. The divisor normalizations in the two charts are trivial or powers of the respective torsion readings. Moving off the finite branch locus gives both inclusions.

Over $K(\zeta)$ the two signs are the same. Each elliptic Kummer has half the dimension of the scalar cohomology, and the surface Kummer has twice that dimension, by local duality. Thus both inclusions together are equality there. Restriction and corestriction down the quadratic extension give equality on the indicated rational sign, since the same isogenies and readings descend and the degree is prime to three.

## A restriction on admissible profiles

Suppose now that $3\nmid [K:\mathbf Q_3]$, $n=2$ and the local mark $\eta$ is a first Kummer on $J$. Then
$$
                        T\sim D\text{ or }D^{-1}.
$$
Indeed the genuine adjoint and the map to the second neighbor give $d$ on $E_1^-$ and $dt$ on $F^-$ respectively. Thus $D$ belongs to $K_K(T)\cap K_K(1/T)$. Its normalized valuation is nonzero modulo three. The same must hold for $T$, since when $T$ is a unit all nonzero readings in $Y(Y+T)=X^3$ have valuation a multiple of three, including the regularized torsion values.

The intersection is then exactly $\langle T\rangle$. Pass to $K(\zeta)$, write $e_0,f_0$ for its absolute ramification index and residue degree, and write $j_0$ for the normalized integer valuation of $T$. Here $e_0$ is even. On $K(T)$, in addition to the valuation class $T$, every positive unit grade $j<3e_0/2$ with $j\equiv j_0\bmod3$ occurs with arbitrary leading residual coefficient. In fact use $Y=Tw$ and $T^2w(1+w)=X^3$, prescribing $X$ of valuation $(2j_0+j)/3$ and arbitrary leading coefficient. The simple root after rescaling gives the desired $w$, and $Y\sim T^2/(1+w)$. Each such grade contributes $f_0$ independent classes since the first nonzero grade of a cube below $3e_0/2$ is divisible by three. This gives $1+e_0 f_0/2$ independent vectors, already the whole elliptic dimension by local duality. For $1/T$ the grades are complementary, so together the two bases are independent apart from their common valuation class. Restriction to $K(\zeta)$ is injective on the cube classes over $K$. This proves the assertion.

Consequently changing to a larger wild completion of degree prime to three cannot create a third scalar profile for the two-layer lift. In the negative choice the local obstruction to the true complementary fourfold $A=\ker w_1^\dagger$ persists by restriction and corestriction as in `notes/fano-additive-vanishing.md` §6. In the positive choice $s=0$ is already impossible over $\mathbf Q_3$ by the $C$ projection. Indeed the desired first entry on $C$ would be $\theta e+d(b+b^*)$, while the torsion digit of $b^*$ is $d b^*+L b-\theta e$. All odd corrections on $b$ are available via $F^-$, and no nonzero additive pure $e$ is Kummer on $C$ by the projection refinement of rule 5 in that note. Subtracting would require $\theta e$ up to a unit. Again restriction–corestriction excludes the same possibility over $K$. Every field of degree prime to three has a prime-to-three local degree above three.

## Parity for a single mixed profile

For $n=2$, use $N$ rational copies above three where $N$ is a sufficiently large odd prime distinct from three. Choose six positive and the others negative as in `firstlift.md`. The dimensions of the odd spaces are
$$
\begin{array}{c|ccc}
 & E_1 & E_2 & F\\\hline
 - &2&1&1\\
 + &1&0&4
\end{array}
$$
Indeed $K_{\mathbf Q_3}(1)=0$, $K_{\mathbf Q_3}(1/D)$ is full by the torsion and grade one, and $K_{\mathbf Q_3}(D)=\langle D\rangle$ by its torsion together with either the explicit opposite point for $\theta$ or the grade argument over the cyclotomic extension. Use the formula above for $F$.

At each initially specified tame prime use an even number of rational default copies plus three identical copies of an odd three-power degree killing $d,\theta$, with uniformizer twist there. Take a common auxiliary degree by extending further if needed. The replacement in `firstlift.md` is repeated three times. At such a filler both elliptic odd dimensions are one and the surface dimension is two by the independent ramified torsion readings and local duality. At extra split toric places, use an even multiple of three identical copies compensating the degree with rational default copies. Make the field by separable polynomial approximation with Eisenstein at one additional prime, fixing in addition the real signature. This retains disjointness from fixed finite data of degree prime to $N$.

The Greenberg–Wiles formula gives the parity of the gauged elliptic total as
$$
 r_2(k)+\sum_{v\ {\rm finite}}\big(\dim K^-_v-\dim H^0(k_v,\chi)\big)
                      \pmod2.
$$
Indeed the global invariants difference is $-1$, each complex place gives $-1$ and real places contribute zero. Removing the one odd torsion reading cancels the constant modulo two. The surface has the same formula with the archimedean and invariant terms doubled and two torsion readings removed. Good unramified terms vanish. Each additional inert good prime of scalar ramification changes both elliptic parities equally and the surface parity by zero. Thus the surface total is odd and the elliptic totals opposite. Either signature parity is available. Alternatively a final triple of inert scalar sites with trivial line readings toggles both elliptics if admitted by the lift construction in use. This proves the requested total parities $E_1$ even, $E_2$ odd and $F$ odd for the first-lift profile with only further split ramification. Separate signed dimensions and later rank selection still require additional arguments.


## A marked nonsplit wild place replacing one toric sign

The local projection identity gives a way to exclude the last possible additive vector on $F$ without marking **both** toric signs. This is useful in the Grassmann construction of C24, where a marked toric site with $d=\theta=0$ and $s\ne0$ can cost a local term in C16's final comparison.

Let $D_{\rm loc}/\mathbf Q_3$ have odd three-power degree, kill $d,\theta$, and have ramification index $e_0\equiv3\bmod4$ and odd residue degree $f_0$. Such a field exists: adjoin a cube root of $D$ and the cyclic cubic of $\theta$, and then, if needed, make a totally ramified cubic extension to toggle $e_0\bmod4$. Write $K(U)$ for the odd elliptic condition over this field. Set $T$ equal to a uniformizer. Then the odd elliptic conditions are both $K(T)$, and
$$
 K_F^-=K(1/T)\,t\oplus K(T)\,e,\qquad
 K(T)+K(1/T)=H^1(D_{\rm loc},\chi).
$$
Indeed $D$ is a cube here. The complementary-grade argument above applies directly over this odd completion, whose nonvaluation unit classes have a basis of the grades prime to three below $3e_0/2$. There is no boundary grade since $e_0$ is odd. Equivalently use the calculation over the positive quadratic extension and then average. In fact
$$
 \dim K(T)=1+ f_0(e_0+1)/2,\quad
 \dim K(1/T)=1+ f_0(e_0-1)/2.
$$
The lower bounds from the indicated unit grades and common valuation line are equalities by their common intersection being exactly that line. Consequently
$$
 A=K(T)^\perp,\qquad \dim A=f_0(e_0-1)/2\text{ odd},\qquad
 A\cap K(1/T)^\perp=0.
$$

**Claim.** With $\eta=0$ in the local frame there is a two-layer Kummer $X_2=\lambda W$ on $J$ whose additive projection $s$ is a nonzero member of $A$ and whose lower $b^*$ coefficient is zero. Thus $s-\theta=s$ cannot occur as a nonzero scalar multiple on the $t$ projection of an additive $F$ Kummer.

To prove this use the two lattices $\Lambda=T_J$, $\Lambda'=T_Y$ with $\lambda\Lambda'\subset\Lambda$, $\lambda\Lambda\subset\Lambda'$. In $\Lambda'/\lambda$ put
$$
 H=\langle Q=e_1+e_2+e,\ R=t-\beta_1\rangle,\qquad \beta_1=B/\lambda .
$$
This is totally isotropic. The reduction of $\Lambda\cap\Lambda'$ in $\Lambda'/\lambda$ is $H^\perp$, by the two neighbor descriptions or by the basis $Q/\lambda,R/\lambda,e_2-e_1,\lambda e_1,\lambda\beta_1$ of $\Lambda$. In particular the image of $\lambda\Lambda$ modulo $\lambda^2\Lambda'$ has upper $H$ and lower $H^\perp$, using those exact lifts of $Q,R$. The first $Y$ action digit is scalar $\tau$ because $d=0$ locally. The additive $Y$ Kummers supported on $H$ are **exactly** $A Q$, since the $R$ coefficient would have to lie in $A\cap K(1/T)^\perp$.

Choose a two-layer local Kummer on $Y$ with upper $sQ$ for each $s\in A$, linearly, with lower cochain $\xi_s$. Modulo $H^\perp$ this lower cochain is an odd cocycle since the differential is $H$-valued. It can be shifted by the odd first Kummers of $Y$ by the successive Kummer sequences. Local duality shows that it can be made zero in that quotient precisely when
$$
             a(s,t_0)=\operatorname{inv}\langle \xi_s\cup t_0 Q\rangle=0
                         \quad\text{for all }t_0\in A .
$$
Indeed the annihilator of the available shifts is the additive first Kummer intersected with $H$. The form $a$ is independent of the lifts, and is alternating. Pair the two local two-layer Kummers by the alternating Weil pairing. The lower-upper minus upper-lower pairing gives $a(s,t_0)+a(t_0,s)=0$ by graded commutativity and local orthogonality. The action correction is zero by isotropy of $Q$, and one may take sign lifts with zero upper-upper term. Hence there is a nonzero $s$ in the radical since $\dim A$ is odd.

For this $s$ change the lower lift accordingly, using also a coboundary to make the projected cochain literally zero. Continue the chosen local Kummer through **three** layers on $Y$, keeping its first two representatives. Its numerator $U$ lies in $\lambda\Lambda$ since the first two coefficients meet the lattice conditions and $\lambda^2\Lambda'\subset\lambda\Lambda$. Under $\lambda:Y\to J^\chi$ this becomes $\lambda U=\lambda^2 W$, so one can shorten to a first local Kummer $W$ on $J^\chi$ using the same cobounding point. Indeed $\partial U\in\lambda^3\Lambda'$ gives $\partial(U/\lambda)\in\lambda\Lambda$. By construction $\lambda W$ read in $Y/\lambda$ is $sQ$, so $W$ has $h$ coefficient $s$ and $b^*$ coefficient zero. The lower injection gives the asserted $X_2$.

Insert six identical marked copies, compensating with any necessary unmarked copies for the dimension formulas. The extra first-lift tests are unchanged by multiplicity, and $H^2(D_{\rm loc},\mathbf F_3)=0$ since the sign is nonsplit. Thus there is no additional local term of type C16 (1).

## The one required toric direction

For $a=9A_0/B_0$ in lowest terms put $g=\gcd(B_0+3A_0,B_0-3A_0)\in\{1,2\}$. The two coprime integers $(B_0\pm3A_0)/g$ are congruent and nonzero modulo three but distinct modulo nine. Hence at least one has a prime factor $p\ne1\bmod9$. If every prime factor of both were $1\bmod9$, the signed integers would be $\pm1\bmod9$, and congruence modulo three would force the same sign. Such a prime $p$ is away from three and gives a genuine toric cusp, where $d=0$.

At a split such $p$, $a\equiv\pm3$ and the ratio $(a+3\lambda)/(a-3\lambda)$ reduces to $\zeta$ or $\zeta^{-1}$, so $\theta$ is a nonzero unramified character. Use the **rational** completion with $T=1$. Both elliptics are unramified. The surface condition is the full diagonal up to sign by the two valuation readings at the cusp, as in §6 of the rational-branch note. Take the true local $e_2-e_1$ lift from rule 4 of the additive-vanishing note and its two-layer continuation. Then $s=-\theta$, $s-\theta=\theta\ne0$, $s+\theta=0$, and the $B^\dagger$ projection is zero. Thus the additive pure $e$ direction with scalar $s-\theta$ is excluded by the diagonal. This also gives C16 (1) by the unramified $v+q$ reading there. The same choice may be made at every other split toric site with $\theta\ne0$. At split toric sites with $\theta=0$ take the zero mark. When changing a default two-layer local lift by $\lambda W$ at fixed scalar, the three linear tests in `firstlift.md` are unchanged in local invariant by duality against $d b,\eta$ and the scalar test. The mixed quadratic change is the pairing of $W$ with the shortened canonical $(P X_2-\partial c)/\lambda$ and half the self term for $P W,W$, up to the common sign from taking $U$ with the opposite lower displacement. Both vanish by the actual Kummer maps and local duality. This justifies using the true-axis choice also at default copies without changing the summed tests.

At a nonsplit such $p$ use six copies of an odd degree completion killing $\theta$ (an unramified cubic suffices), retaining nonsplit sign. There $d=\theta=0$. The two copies of the diagonal description over the sign extension descend by projection to each sign, giving dimension one for each and no pure direction. Take the unramified local $W$ with $h$ coefficient one of C24's toric argument and $X_2=\lambda W$. More explicitly, the saturated inertia image reduces on $F$ to $t+k e$ and on $J$ to $b+k z$ for $k=\pm1$. The latter follows by multiplying its primitive generator by $\lambda$ and reducing in the second lattice. The invariant lattice is the perpendicular of the saturated image, so it has an element reducing to $h+k b^*$, using the idempotent for the appropriate involution if necessary. Over the unramified sign extension this gives an unramified Kummer by inverting Frobenius minus one on the invariant rational Tate space and applying it to that lift divided by $\lambda$. There is no eigenvalue one by finiteness of rational local torsion. Project to the required rational sign and divide by the degree two. The desired unramified additive reading survives, as the opposite sign on $h$ is additive. Again $s-\theta\ne0$ excludes the pure $e$ direction, and C16 (1) is automatic at a nonsplit place.

Combining the marked wild copies and this one toric direction excludes every nonzero additive pair proportional to $s-\theta$ on $F$. In particular the second toric sign in C24's tame-unramified profile is unnecessary **for this exclusion**. Any other use of both signs in further dimension arguments needs its own check.
