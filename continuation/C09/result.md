# C09. A local calculation on both Hesse reference twists

**Further extension.** The [all-valuation paper](additive.tex) supersedes the scope below. For its finiteness hypothesis see [§1](additive.tex#L89).

**Revision, 22 December.** The complete conditional argument is now in [wild.tex](wild.tex). See [ROADMAP.md](ROADMAP.md) for dependencies and checks. The geometric marking and actual models assumed below are now proved there in §§3–4. The revised theorem includes every smooth parameter of valuation two, including all cases $D=9z^3$ and both signs of $9$. The remaining arithmetic inputs are the prime-ideal assertion on the trace-zero plane and finiteness on the final polarized fivefold over the quadratic extension. This earlier memo records the local part of the argument.

## Scope and conventions

This concerns the **additive** reflection of Part V, after the Hesse reduction, with $a\in\mathbf Q^\times$, $v_3(a)=2$. Keep the generic marked-lattice hypotheses of `notes/fano-additive-fourfold.md` §1, the rational-branch model of `notes/fano-rational-genus-two.md` §1 and local solubility of the surface. Use the actual elliptic axes of norm three, the compatible sign frames and the normalized first digits in those sources. These inputs omit finite geometric exceptions. The following fills the missing proof of the comparison announced in `notes/fano-old-lower.md`, extends its positive-twist formula, and gives an independent calculation of the wild invariant of `notes/fano-additive-vanishing.md` §§5–6. In particular there is no specialization comparison of a lower torsion digit. No finiteness of Sha enters this local calculation. The two twists below are separate **references**, never two choices on separate factors in a descent.

Put $D=2a(a^2+27)$, $h_0=(a^2-9)/(a^2+27)$, $d=\epsilon\kappa(D)$, $L=-\epsilon\kappa(h_0)$ in $H^1(\mathbf Q,\chi)$, where $\chi$ is the mod-three cyclotomic character and $\epsilon=\pm1$. The additive character $\theta$ has radical $(a+3\lambda)/(a-3\lambda)$ up to inversion over the positive field $\mathbf Q(\zeta)$. Define the additive cubic cyclotomic digit
$$
 \mu=\frac{1-\chi_{3^\infty}\omega^{-1}}6\pmod3,
$$
where $\omega$ is the Teichmüller lift of $\chi$. For a positive arithmetic Frobenius of cardinality $q$, $q=1+2\lambda^2\mu\bmod\lambda^3$ since $\lambda^2=-3$. The reference $\delta=\pm1$ has $\tau=\delta d$, $T\sim D^\delta$. The first elliptic and the true $B$ have common scalar digit $\tau$, the second has $\tau-d$. Write $f=2$ for $\delta=-1$ and $f=1$ for $\delta=1$, so $E_f$ has parameter $D$ modulo cubes.

The orientation used below is
$$
 Q=e_1+e_2+e,\quad y=e-e_2=e_1-e\pmod Q,\qquad
 t=\lambda b^*+B/\lambda,
$$
and $\lambda e_1,\lambda e_2,\lambda e$ reduce to $z$ in $J$. On $C$ in basis $B,b^*,e$ the first matrix digit on positive elements is
$$
 A_C=\tau I+\begin{pmatrix}0&L&-\theta\\0&0&0\\0&-\theta&d\end{pmatrix}.
$$
Use $B$ as the true lift of $b$, with $B\cdot b^*=1$, $B\cdot B=3$ and $e$ perpendicular to both. The first digit on $F$ in order $t,e$ is $\operatorname{diag}(\tau,\tau+d)$ and its residual Gram matrix is $\operatorname{diag}(-1,1)$. All cups below are in the written order with the usual left-module convention. We identify opposite-sign scalar cups with $H^2(\,\cdot\,,\mu_3)$.

## Result

With the global reference $X_2^0$ and local lifts of the old-lower note, it is possible simultaneously at all places to have
$$
 X_{2,v}-X_2^0=\lambda U_v,\quad (U_v)_h=(U_v)_{b^*}=0,\qquad
 P_v=(U_v)_b,\qquad P_v z\ \text{first Kummer on }J^\chi.
$$
The scalar sum $S_\delta=\sum_v\operatorname{inv}_v(d\cup P_v)$ satisfies
$$
 \boxed{S_- = \operatorname{inv}_3(L\cup\mu)\ne0,\qquad
 S_+ = \sum_{p\ne3,\ \theta\ {\rm ramified}}\operatorname{inv}_p(d\cup\mu).}
$$
The signs here use lower cochains as the coefficient of $+\lambda$ and $U_v$ as local minus global. The second sum vanishes if $\theta$ is tamely unramified. For general $\theta$, writing $a=9A/B_0$ in lowest terms, the zero test for $S_+$ is
$$
 \sum_{p\ne2,3}\ v_p(3A^2+B_0^2)\,(p-1)/3=0\pmod3
$$
where only split divisors of $3A^2+B_0^2$ are included. Indeed every odd prime divisor other than three is split and its exponent is the valuation of $D$ there. The constant converting this sum to $S_+$ is a fixed unit by the tame local invariant formula with arithmetic Frobenius. After restriction of these old data to any number field of degree prime to three, the sums multiply by that single degree.

## First and second digits on the actual lattices

On a positive element $g$ write the scalar of $B$ as $R_B=1+\lambda\tau+\lambda^2 H_B\bmod\lambda^3$. Write $g b^*=u B+v b^*+w e$. Unitarity paired against the true axis gives $v+3u=R_B$ exactly. Thus
$$
 g t=v t+\lambda w e,\qquad
 H_F(t)=H_B t-\theta e.
$$
Here $u=\lambda L+O(\lambda^2)$, $w=-\lambda\theta+O(\lambda^2)$ and $v-R_B=\lambda^2u$. One may check all matrix formulas after restriction to the positive local field, where restriction detects these invariants, multiplying each by the extension degree. Use sign-compatible lifts over the rational field for global cochains.

We give details of the tame cases used below. The elementary valuation tests of `paper/negativehesse.tex`, Lemma negative:threetame, imply that at a tame ramification of $d$, $\theta=c d$ and $L=c^2d$. For odd $p\mid a$ of positive valuation prime to three the ratio for $\theta$ reduces to $-1$ and $h_0$ reduces to $-1/3$. At $p\mid a^2+27$ of such valuation the ratio has valuation equal up to sign to that of $D$ in the split field, and $h_0\sim D^2$ using the local cube test for $3$. Proportionality of $\theta$ to $d$ also follows directly from $v(v+1)\sim D$ for the ratio $v$ over the positive field and Steinberg's identity. At two with $a$ a unit, $D$ has valuation three and is a cube. Otherwise $\theta=0$ and $h_0$ is a unit cube. If $L$ ramifies and $d$ does not, $d=0$ and $\theta$ is unramified, since these are the cusps $a=\pm3$ on reduction, with $D\equiv\pm216$ at odd primes or the dyadic unit case just treated.

**Ramified $d$.** At a split place take a Frobenius $f_p$ with $d(f_p)=0$. Then
$$
 H_C(f_p)=\mu(f_p)I.
$$
Indeed positive inertia on $C$ reduces to the identity, so its image is pro-three and tame. Its generator has eigenvalues roots of unity by Frobenius conjugation and congruent to one modulo $\lambda$, hence cube roots of unity. Its action is semisimple because of the true nondegenerate $B$ line and the two distinct first-digit eigenvalues on the characteristic-zero complement. The generator thus commutes with positive Frobenius, since $q\equiv1$ modulo three. The first Frobenius digit vanishes and $H_C(f_p)-\mu(f_p)I$ is skew for the residual form by unitarity. It kills $b$ by the elliptic scalar and preserves the nonisotropic simple eigenline $e-cb$ of the inertia digit, hence kills it too. A skew matrix in dimension three with kernel of dimension at least two vanishes. The same argument on either elliptic gives second digit $\mu(f_p)$.

**Unramified $d$.** Over the positive local field choose a pro-three tame inertia generator $I$. The action on $B$ is trivial there, since its parameter is a unit modulo cubes and $Y(Y+T)=X^3$ has good reduction away from three for unit $T$. Also $\theta(I)=0$. Write $w(I)=\lambda^2 m_I+O(\lambda^3)$ in the preceding formula. On $F$,
$$
 (I-1)t=\lambda^3\big(L(I)t+m_I e\big)\pmod{\lambda^4}.
$$
The action on $F$ is trivial modulo $\lambda^2$, hence unipotent by the tame eigenvalue argument. A nonzero rank-one image is isotropic, since $(I-1)^2=0$ and the multiplier is one. Its saturated line reduces to an isotropic line. Thus $L(I)=0$ implies $m_I=0$, and otherwise that line is $t+k e$ with $k^2=1$, $m_I=kL(I)$. In the latter case $d=0$ at the entire place. The positive Frobenius $f_p$ has first digit zero on $F$, and
$$
 H_F(f_p)=\mu I_2-\theta\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$
by the formula for $t$ and unitarity. Its eigenvalues on the saturated inertia line and the quotient have ratio exactly $q$, since $f_p(I-1)f_p^{-1}=q(I-1)$. Comparing modulo $\lambda^3$ gives
$$
 1-2\lambda^2 k\theta(f_p)=1+2\lambda^2\mu(f_p),
 \qquad k\theta=-\mu.
$$
The latter equality of unramified characters descends through the unramified quadratic extension at an inert prime. This calculation fixes the relative sign of the toric and ramified contributions without specializing torsion sections.

## The global and local cochains

On $C$ use the true torsion lift of $\delta b^*$ with upper $d b^*+\delta Lb-\delta\theta e$. On $E_f$ use the actual lift of $\delta\theta$. Indeed $X=-(a^2+27)$, $Y=-(a^2+27)(a+3\lambda)$ satisfy $Y(Y+D)=X^3$, $Y+\bar Y=-D$ and $Y/\bar Y=v$. This is the point in §5 of the fourfold note, with orientation adjusted by a unit. The two prescriptions are actual global Kummers taken through three layers. Write $x=d-\delta L$ and add $Bx$ with a global scalar lower lift $u_B^0$. Such a lift exists because $[d\cup L]=0$. Locally this follows by proportionality or one zero at each ramified tame place, by unramifiedness elsewhere off three and by $H^2(\mathbf Q_3,\mathbf F_3)=0$ at three. Restricting to $\mathbf Q(\zeta)$, using Brauer reciprocity and corestricting proves the assertion. The differential required is $-\tau\cup x$.

The sum of the upper entries belongs to $Q^\perp$ on the first neighbor. Consequently the three-layer sum on $C,E_f$ shortens on $J$ through the map $\lambda$ from the first neighbor. In lattice terms the numerator belongs to the intersection lattice, so the image of the three-layer class is already killed by $\lambda^2$. At length one the difference of the whole sum from $\eta$ is $r_0 z$, with $r_0$ a global odd character since their middle entries match. Subtract $w_1r_0$, $w_1=\lambda e_1$, with arbitrary lower cochain. This defines $X_2^0$ whose possible differential lies along $\lambda z$.

Two consequences for $r_0$ are essential. At a tame split ramification of $d$,
$$
 r_0(f_p)=\delta c\mu(f_p).
$$
All upper values vanish there, as do $\eta(f_p)$ and the first Frobenius digit. The lower $C$ torsion has no $e$ part by the scalar calculation. The $E_f$ lift has lower value $\delta c\mu(f_p)$, comparing it with the torsion lift of $\delta c$ since the first local Kummer line is generated by $d$. At an unramified $d$ site, $r_0(I)=\delta m_I$. Indeed the $B$ uppers cancel literally in this frame, the elliptic lift is unramified by good reduction, and the other contributions vanish. In particular this is $\delta k L(I)$ at a toric site of ramified $L$ and zero when $L$ is unramified.

For the local replacements use odd Kummer inputs $c_B,c_1,c_2$ on $B,E_1,E_2$ and $(\alpha,\beta)$ on $F$ subject to
$$
 c_B+\alpha=x,\qquad c_1+c_2+\beta=-r_0.
$$
Keep the two actual global prescriptions on $C,E_f$. Replace the remaining part of $X_2^0$ by the lifts of the local inputs through $B,w_1,w_2,\lambda F$, where $w_2=\lambda e_2$. These maps are integral at three with the appropriate signs and may be realized after clearing denominators prime to three. This gives a genuine two-layer local Kummer. Relative to $X_2^0$ the lower displacement satisfies
$$
 U_h=U_{b^*}=0,\quad U_y=c_2-\beta,\quad
 P=U_b=u_B+u_{F,t}-u_B^0.
$$
This uses $\lambda t=B+\lambda^2 b^*$, $e_2-e_1=y$, $e-e_1=-y$ modulo $Q$, and that the lower terms in $e_i,e$ only affect $z$. Here $u_B,u_{F,t}$ are the indicated lower scalar coordinates. Their twisted differentials cancel that of $u_B^0$, so $P$ is an additive character.

## Local realization and the extra $Pz$ condition

Use $r=(1+a/3)^3$, $s=(1-a/3)^3$ and $h=r-s=D/27$. The odd readings on $T X^3=(z-r)(z-s)/z$ are $z,v'=(z-r)/(z-s)$ up to fixed coordinate signs. At the base point above infinity the $z$ normalization is a power of $T$, allowed as a pure $t$ torsion reading, and the $v'$ normalization is one. The complementary chart is
$$
 T X^3=\frac{h^2 v'}{(1-v')(r-sv')}.
$$

* If $p\ne3$ and $d,L$ are unramified, take $\alpha=\beta=0$, $c_B=x$, $c_1=-r_0$, $c_2=0$. These are unramified and the elliptics have good reduction.
* For $d$ unramified and $L$ ramified, $d=0$ and $T$ can be made one. Up to interchange and common cube scaling, $s=1$ and $v_p(r)\ge3$. The odd $F$ space contains the whole graph $(\alpha,k\alpha)$. Indeed take $z$ of valuation one with arbitrary unit. Then $X^3=(1-r/z)(z-1)$ is a cube by reduction, and $v'\sim-z$. These readings span a graph. Its direction is the reduction of the saturated inertia image above. To see this, on the positive local field the Kummer value on inertia is $(I-1)$ of a divisible torsion point, since the residue characteristic differs from three. It is therefore in that reduced image, and here its first coordinate is nonzero. This also identifies the sign at two. Take $\alpha=x=-\delta L$, $\beta=k\alpha$, $c_B=c_2=0$, $c_1=-r_0-\beta$ unramified.
* For ramified tame $d$ and $\delta=+1$, take $c_B=x$, $\alpha=\beta=0$ and write $-r_0=c_1+c_2$ in $\langle d\rangle$ plus the unramified odd condition. These are the two elliptic conditions. For $\delta=-1$ take $c_B=x$, $\alpha=c_2=0$ and write $-r_0=c_1+\beta$ in the same decomposition. Now the pure unramified $e$ condition is available on $F$. Indeed $r,s$ are unit cubes congruent on reduction after common cube scaling, and $h^2/T$ is a cube. Over the positive local field take a nonzero unramified class on $Y(Y+1)=X^3$, available by good reduction. Such a class requires $Y,Y+1$ units, since otherwise the reading is trivial by the equation and Hensel. Put $v'=Y/(Y+1)$. The displayed inner equation is soluble since $r-sv'\sim1-v'$, and $z=(r-sv')/(1-v')$ is a cube. This gives the pure unramified line and commutes with sign projection. The elliptic assertion at a ramified parameter follows over the positive tame field from the nonzero torsion reading and dimension one by local duality, then by restriction and norm.
* At three write $a=9u$, $u$ a unit. Thus $v_3(D)=5$, $v_3(h)=2$ and $r,s$ are units. At $\delta=-1$, $K_1$ is the full odd space. The torsion reading has valuation one modulo three and a near-zero solution of $Y(Y+T)=X^3$ gives the remaining unit grade one. Take $c_B=x,c_1=-r_0$, other entries zero. At $\delta=1$ the odd space on $F$ is full and one takes $(\alpha,\beta)=(x,-r_0)$, all others zero. In detail, for $z$ of depth one, $v'$ is a cube and the corrected $z$ reading is $(1-z/r)(1-z/s)$ modulo cubes, of nonzero depth one. The valuation of the radicand divided by $T$ is divisible by three. Fix $X$ of that valuation divided by three and solve for $z$ by the simple root after clearing $z$ and rescaling. The same argument for $v'$ of depth one works in the inner chart since $2v_3(h)+1-v_3(T)$ is divisible by three. Then $z$ is a cube and the corrected $v'$ reading is $(1-v')(1-sv'/r)$, again of nonzero depth one. The pure torsions $\tau$ and $\tau+d$ supply the valuation classes. At the negative choice one also needs $Pz$ on the opposite sign. Here the entire odd $e$ projection is zero. To verify this use Riemann–Roch divisors of degree at most two after subtracting the rational base. If $v_3(1-v')\le0$, the inner equation reduces modulo cubes to $Y(Y+1)$ a cube, $Y=v'/(1-v')$, since $h^2/T$ is a cube. Its norm reading lies in $K(1)=0$ over $\mathbf Q_3$. Indeed a unit pair $Y,Y+1$ would have product $2\bmod9$, and the other valuations give cubes directly. At $0<v_3(1-v')<3/2$ the two possible depths $1/2,1$ give impossible valuations $-1,-2$ modulo cubes over fields of ramification index at most two. At depth at least $3/2$ the norm of $v'$ has rational depth at least two. Moving the divisors away from branches is permitted since the Kummer kernel is open. Thus every additive pure $e$ is available by local duality. At the positive choice the additive condition of $E_2$ is full by $K(1)=0$.

For completeness the $Pz$ requirement can be imposed without a new global obstruction. At a tame ramification of $d$, the two additive elliptic spaces in the positive choice, or the first additive elliptic space and the pure additive $e$ in the negative choice, span the whole additive space by the preceding calculations. The corresponding maps on the opposite sign give $z$ times that space. The three-adic assertions above give the same conclusion. At all other finite places $Pz$ suffices with $P$ unramified via the first elliptic. Change the global lower lift $u_B^0$ by a global additive character to kill all remaining tame inertia values of $P$. Only finitely many are nonzero, since all choices at good places can be unramified. At $p\equiv2\bmod3$ such inertia values are already zero by tameness. At $p\equiv1\bmod3$ the cubic quotient of $\mathbf Q(\zeta_p)$ supplies any prescribed inertia value and is unramified at all other finite places. This change preserves the sums by reciprocity and does not change $r_0$. No archimedean condition occurs.

## The cup computation

Use two-layer Weil forms $[(v,u),(v',u')]=\langle u,v'\rangle-\langle v,u'\rangle$ in compatible sign frames. On each of $B$ and $F$ the upper space has a single sign in the grading used here, so the upper-upper alternating term vanishes in sign frames. Normalize the $B$ form to unit coefficient and multiply the $F$ form by the sign making $t$ have coefficient $+1$ and $e$ coefficient $-1$. The two torsion lifts are $(\tau,H_B)$ and $(\tau t,H_Bt-\theta e)$. Subtract the global $B$ cup of its torsion with $(x,u_B^0)$ from the sum of the two local cups of the torsions with the lifts of $c_B,(\alpha,\beta)$. The $H_B$ terms cancel since $c_B+\alpha=x$, as do all terms from the action correction in the cup because the $t$ first digit equals the elliptic digit. The remaining cochain is
$$
 \theta\cup\beta-\tau\cup P.
$$
The actual local cups vanish by Kummer orthogonality and the global cup sums to zero. Hence
$$
 S_\delta=\delta\sum_v\operatorname{inv}_v(\theta\cup\beta_v)
          =-\delta\sum_v\operatorname{inv}_v(\theta\cup(c_{1,v}+c_{2,v})),
$$
where the second equality uses reciprocity for the single global $r_0$.

At $\delta=-1$ use the first expression. At three $\beta=0$. At ramified tame $d$ with $\theta=c d\ne0$ the value $\beta(f_p)=c\mu(f_p)$ gives $\theta\cup\beta=d\cup\mu=L\cup\mu$ in cohomology. At the toric sites $\beta=kL$ and $k\theta=-\mu$, giving $\theta\cup\beta=L\cup\mu$ again. All other tame terms vanish. Reciprocity gives the asserted $S_-$. It is nonzero since $3h_0=(9u^2-1)/(3u^2+1)\equiv2\bmod9$, and the cyclotomic digit detects this unit and vanishes on $3$. Equivalently evaluate the tame cyclotomic sum by multiplicativity on the rational prime factorization of $h_0$, avoiding local reciprocity at three.

At $\delta=1$ use the second expression. All terms are zero except possibly at the tame ramification of $\theta$. There $c_1+c_2=-r_0$, with $r_0(f_p)=c\mu(f_p)$ and $\theta=c d$. This gives the asserted $S_+$.

The same proof at $\delta=-1$ gives $S_-=-\operatorname{inv}_3(\theta\cup r_0)$, since $c_1=-r_0$ there and every other $c_i$ pairs trivially with $\theta$ away from three. This proves the nonzero local test in the notation of `notes/fano-additive-vanishing.md` without its §6 specialization argument. In particular on an unchanged reference a local extension of degree prime to three cannot remove it. This does not exclude changing the twist or using the full fivefold.

## Consequence for an arbitrary final correction on the fivefold

Let $k/\mathbf Q$ be a number field of degree prime to three. Let $S$ include all bad places and all ramification of the finite data and reference cochains, in particular three. Use one global twist whose scalar is locally $\tau=\delta d$ over $S$ (it suffices to require this where $d$ is nonzero), with further ramification only at places where $d$ restricts to zero. Suppose $X_2$ is a global two-layer cocycle, locally Kummer everywhere on this twist of $J$, with literal first representative $\eta$. Set
$$
 w_{\rm om}=\begin{cases}
 w_1 & (\delta=-1),\\
 w_2 & (\delta=+1),
 \end{cases}
 \qquad \ell_{\rm om}=w_{\rm om}^\dagger X_2/\lambda .
$$
The upper component is zero since $w_i$ reduces to $z$, so this is a first additive elliptic Selmer class. The lower additive module is trivial, and hence vanishing in cohomology means literal vanishing. Equivalently use the positive absolute group for the calculation, where all signs disappear. Then
$$
              \ell_{\rm om}=0\quad\Longrightarrow\quad S_\delta=0.
$$
In particular no correction by $\lambda W$ with $W$ an opposite first Selmer class can kill $\ell_1$ in the negative profile. Further, $\ell_1$ and $\theta$ are independent there. The positive profile also forces $\ell_2$ and $\theta$ independent whenever $S_+\ne0$.

**Proof.** The reference has $w_{\rm om}^\dagger X_2^0=0$ through two layers. The $C,B,E_f$ terms are perpendicular and $w_{\rm om}^\dagger w_1$ is zero or three. Identify the underlying two-layer modules in the scalar twist coordinates. If $\ell_{\rm om}=0$ then $U=(X_2-X_2^0)/\lambda$ has $U_h=0$. Its differential can differ from zero only by a $z$ cochain from the reference and a multiple of the scalar change cupped with $\eta$, since the first action digit varies by a scalar. On $z^\perp$ the functional $b-b^*$ in coefficient notation, $p\mapsto p_b-p_{b^*}$, kills $z$ and $\eta$ and is invariant in the lower sign. Therefore $P=U_b-U_{b^*}$ is a **global additive character**. It suffices to do this on the positive subgroup of $k$, since the total degree over $\mathbf Q$ is still prime to three.

At a prescribed place the local difference between $X_2$ and the chosen actual Kummer $X_{2,v}$, divided by $\lambda$, is a first opposite Kummer $W$ on $J^\chi$ by the successive Kummer sequences. It has $W_h=0$. We claim
$$
           \operatorname{inv}_v\big(d\cup(W_b-W_{b^*})\big)=0.
$$
The genuine $B$ image of $d$ is first Kummer because $d$ is a multiple of the first elliptic torsion reading. Pairing with this class gives zero on the $W_{b^*}$ term. A second local Kummer with middle $d(b+b^*)$ and $h$ zero suffices. Subtract from $\eta$ a local Kummer with middle $\theta y$ and $h$ zero. The following list constructs that subtrahend on the first neighbor with upper entries in $Q^\perp$. Lifting locally once and shortening via $\lambda$ gives the required class on $J$, with any resulting $z$ term irrelevant since $W_h=0$.

* Away from three in the negative profile use $\theta(e_2-e_1)$, which maps to $\theta y$ modulo $Q$. Both elliptic additive conditions contain $\theta$ by unramifiedness or by $\theta=c d$ and the ramified scalar lines. The same choice works in the positive profile at an unramified $d$ site.
* At tame ramified $d$ in the positive profile, if $\theta=c d\ne0$ the place is split. Use $\theta(e_1-e)$. The $e$ coordinate is supplied by the torsion digit $A_Ce=(\tau+d)e-\theta b$ and a correction by the true $B$ map. If $\theta=0$ nothing is required.
* At three in the positive profile use $\theta(e_2-e_1)$. The second additive elliptic space is full and the first contains $\theta$ by the explicit point on $E_f$.
* At three in the negative profile use $\theta(e-e_2)$. Here $\theta e$ is first Kummer on $C$. Indeed in every opposite Kummer on $C$ the $b^*$ coordinate maps by $B^\dagger$ into the additive first elliptic condition, which is zero since $K_1$ is full. The remaining $e$ coordinate belongs to the odd $e$ projection of $F$ by the second lattice change (rule 5 of `notes/fano-additive-vanishing.md` §1). Explicitly a class with first representative $u b+w e$ lies in the first inverse image of $b^\perp$ and can be lifted via the intersection lattice by lifting its cobounding point. In the second neighbor it has some upper $t$ entry and $e$ entry $w$. The preceding valuation calculation makes $w=0$, so local duality proves the claim. The $E_2$ entry is available by the explicit point.

Consequently pairing against the second class gives zero on $W_b+W_{b^*}$, proving the claim. These constructions use the rational local conditions followed by restriction, so enlarging a completion need not preserve its individual Kummer dimensions. A change of scalar frame on the positive subgroup adds only a multiple of $\eta$ to the lower difference, killed by the same functional.

Thus at each prescribed place $d\cup P$ has the same invariant as for the displayed local recipe. At places where $d=0$ there is no contribution. Elsewhere outside $S$ both representatives are unramified, since the modules are unramified and the actual Kummer condition is the unramified one at a good place of residue characteristic different from three. Summing over $k$ or its positive extension gives
$$
                    0=\sum_v\operatorname{inv}_v(d\cup P)
                      =[k:\mathbf Q]\ S_\delta
$$
with the extra factor of degree at most two if the positive extension was used. This proves the implication including all possible homogeneous corrections.

Finally the additive $E_1$ condition at the negative wild place is zero over $\mathbf Q_3$, whereas $\theta$ has radicand of depth $1/2$ after negation and is nonzero. Thus $\theta$ cannot be Selmer on this elliptic after restriction to $k$, since at least one local degree above three is prime to three and restriction-corestriction detects the obstruction there. In the positive profile, $S_+\ne0$ implies a tame ramification of $\theta$ where the additive $E_2$ condition is unramified. The same restriction-corestriction argument applies. These facts give independence as stated.

This consequence is conditional on existence of $X_2$ with the specified scalar data. It is an obstruction to one lower projection vanishing, not a proof that the upper class fails to be Kummer on $J$.

## Follow-up, dependencies and tests

The arithmetic test in the positive profile need not vanish for a soluble equation. For example $a=9/10$ gives
$$
 D=25029/500,\qquad h_0=-91/309,\qquad
 (x_0,y_0,U,V)=(206,20,-927,-927)
$$
on `paper/negativehesse.tex` (negative:form). The only odd tame ramification of $\theta$ is $103$, where $3$ is a cube but $(103-1)/3=34\not\equiv0\bmod3$. This is a check on the local residue formula. It does not assert that the example avoids all geometric exceptions.

The subsequent argument is distributed over the following files in this directory.

* `firstlift.md` proves a simultaneous affine first lift with mixed wild references. It relies on the split-column and edge machinery in `paper/basejoint.tex`. For the final scalar dimensions replace the illustrative counts there by C24's `grassmann.md` §2 and its terminal-compatible §6.
* `wild.md` proves the exact wild projection identity, the restriction to the two scalar profiles on prime-to-three completions, and the nonsplit mark permitting the terminal comparison with a single toric sign. The local alternating test uses an actual third Kummer lift before shortening on the second lattice.
* `terminal.md` transports the first lift under the odd norm construction while making the first elliptic mark a point on the one final scalar. The elementary Artin argument is from C16 §5 with the odd permutation action. The inputs include `paper/normprimes.tex` (normprimes:product) and `paper/frozensplit.tex` (frozen:split). Its §8 gives the local third-letter precision needed in the terminal pairing; a preliminary global third lift is not needed there.

The full order of the proposed argument is first lift and local marks, C16 `grassmann.md` and C24 `grassmann.md` for the same first spaces and $\theta$ witness, C16 `oneprime.md` for the projected scalar obstruction, this directory's odd norm change, and C16 `terminal.md` for the finite-group comparison. The order of these steps matters. The last implications assume the three-primary Sha finiteness used there. The generic geometric identifications, the prime theorem and the existing split-prime machinery remain inputs to this calculation. In particular it is not a standalone result on every cubic.

`checks.py` verifies the dimensions of the three dual and three alternating affine tests, the four-coordinate tensor restriction on all 18 group elements, the explicit point above, the parity grades and the modulo-nine assertion furnishing a usable toric direction. These are elementary checks only, with no evidence claimed for the analytic prime theorem or the global cohomological implications.
