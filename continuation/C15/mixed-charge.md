# A primary entry fixed by a local second letter

This is a supplement to C14/mixed-four.md and C15/ordered-alpha.md. It is a conditional identity and a means of choosing one numerical input. It does not yet give a completion of the exceptional graph.

## 1. Comparison to the scalar primary

Use the conventions of aone:action, with equal reduced norms and diagonal metric. Evaluate signs over the positive field and divide by two in transfer. Before the terminal operation suppose the following global first rows are available:
$$
 H=(y,f\delta+g\varepsilon),\qquad
 F_\gamma=(h,f\gamma),\qquad
 \delta,\varepsilon,\gamma\in A_E,\quad y\in B_E.
$$
The odd $h$ need not be scalar Kummer. At every new terminal site require that $h,y,\alpha,\beta,\gamma,\delta,\varepsilon$ be zero, as in the ordinary application of frozen:split. Use the prescribed old letters $Z_v$ with $dZ_v=-\tau\cup y$. Assume **a formal global second letter** $Z_0$ satisfying $dZ_0=-\tau'\cup y$ on the final twist and realizing those local letters up to the permitted parallel frame changes, as in ordered-alpha.md §2 after subtracting the additive ambiguity. No genuine lift of this $Z_0$ is assumed. The primed digit is the changing scalar, and $\sigma'=\tau'+\rho$.

For the primary pairing write $\mathcal C(U,V)$ in the convention giving first test $V$ against the defect, with a global second trial minus its local continuation. Put
$$
                  J=\mathcal C_P(F_\gamma,H)
                                 -\mathcal C_E(\gamma,\delta).
$$
There is one possible overall sign depending on the orientation of the common pairing, used consistently on both sides. Choose global trials on $F_\gamma$ and the scalar $\gamma$ through two letters as
$$
 F_{\gamma,2}=(h+\lambda k,\ f(\gamma+\lambda(G+P))),\qquad
                 \gamma+\lambda G .
$$
Their equations are
$$
 dG=-\tau'\cup\gamma,\quad dP=\alpha\cup h,\qquad
 dk=-\tau'\cup h+C,\quad C=-\rho\cup h+\alpha\cup\gamma.
$$
These follow from middleprobe:digits and the coefficient $-G_{ff}^{-1}\alpha=-\alpha$ from the middle to $f$. The three global trials exist by local liftability and degree-two injection. In particular $P$ can be chosen on the old set, since it has the same equation before the terminal operation. The trials need not be locally Kummer. Take actual local ones with coefficients $k_v,G_v,G_v+P_v,Q_v$, the last on $g$ at the second letter. The differences $k-k_v,P-P_v,Q_v$ are cocycles. Ordinary subtraction gives
$$
 J=\sum_v\operatorname{inv}_v\{(k_v-k)\cup y+
              \delta\cup(P-P_v)-\varepsilon\cup Q_v\}.
$$
The first term uses anticommutativity on cocycles. For an old $dD=C\cup y$, which exists by cohomological dimension, one has
$$
 d\big((k-(\tau'h))\cup y-h\cup Z_0\big)=C\cup y.
$$
Indeed the first differential is $h\cup\tau'+C$, and the term $h\cup\tau'\cup y$ cancels. Parentheses on $\tau'h$ denote pointwise product. Reciprocity therefore gives the fixed formula
$$
 \boxed{\quad
 J=\sum_{\rm old}\operatorname{inv}_v
 \big((k_v-(\tau h))\cup y-h\cup Z_v-D
                   +\delta\cup(P-P_v)-\varepsilon\cup Q_v\big).
 \quad}                                                        \tag{1}
$$
At terminal sites all character inputs vanish except possibly $\tau'$, and $D$ is unramified. At the old sites a parallel frame change adds $c h,c\gamma,c y$ to $k_v,G_v,Z_v$ respectively, adding $c\gamma$ also to the threefold $f$ coefficient. Thus $P_v,Q_v$ are fixed and the two $c h\cup y$ terms cancel. If only the $Z_v$ representative is modified by $c y$ on a split group, its contribution is again zero: $h\cup y$ has invariant zero by local isotropy of $F_\gamma,H$ and scalar isotropy of $\gamma,\delta$. Thus (1) also handles a residual $y$ shift at a split $\alpha=0$ site.

## 2. A free local coordinate

In the supplementary direct-sum list used to make $h$ independent, include a split site with
$$
     \alpha=\beta=\gamma=\delta=\varepsilon=y=0,\qquad
     \tau\ \text{ramified},\qquad
     \rho\ \text{unramified nonzero},\qquad
     h=\sigma=\tau+\rho.
$$
All first rows are locally admissible since the threefold direct lines are $\sigma,\tau,\tau$. Take $Y=W=m=0$ there, with ordered $\alpha$ above zero, and choose
$$
                           Z_v=c\tau,\qquad c\in\mathbb F_3 .
$$
This is the scalar second letter obtained by multiplication by $\lambda$ from the local first scalar class $c\tau$ in split coordinates. The threefold comparison at length three has only $\lambda^2 f c\tau$, locally Kummer by the direct lines. If the ordered $\alpha$ produces a final ambiguity by a multiple of $\tau$ on $W$, this is harmless by $g\tau$ purity. The old first data and middle target are unchanged.

Formula (1) changes by $-c\operatorname{inv}_v(h\cup\tau)$, a nonzero unit times $c$. This is because the independent unramified and ramified characters on a split tame group pair perfectly. There is no need for a new commutator on $h\wedge y$, which might have been consumed by the $Z$ gauges. The choice is made *after* the last auxiliary switch and *before* the ordered terminal operation and its $Z$ prescriptions. It has to be carried along in any further test using the old $Z_v$, in particular the $L_Z$ term of C14/mixed-four.md (5). Adding to $L_Z$ a global character with an appropriate local value, if that is needed, must be checked against the remaining tests. A second supplementary site can be used for rank separation.

## 3. Sign and numerical target

In C14/mixed-four.md let $Y_0=y+\lambda Z_0$ be the formal scalar lift, $Y=Y_0+c\lambda\gamma$ genuine, with other ambiguities treated separately. Let $P_0$ be the formal threefold length-three Selmer lift and $P=P_0+c\lambda^2 F_\gamma$ the actual correction. The cochain exchange for $U=\beta+\lambda(m-\kappa)$ has sign
$$
       d(\bar Y_0\cup U)_{\lambda^2}
                  =D_{Y_0}\cup\beta-y\cup D_U
$$
after subtracting the fixed lower primitive and identifying the last defects. The sign can also be read from skew adjointness
$\langle U,\lambda Y_0\rangle=-\langle\lambda U,Y_0\rangle
=\langle Y_0,\lambda U\rangle$ for actual classes. There is a **second** contribution from the $f$-plane scalar fourth defect, $\delta\cup D_{Y_0}$. Thus the total scalar test of $Y_0$ is against $\beta+\delta$, as in C14's calculation. Since $Y$ is genuine, the sum of the terms involving $c$ in the corrected $P$ test against $H$ is
$$
         c\big(\mathcal C_P(F_\gamma,H)
                           -\mathcal C_E(\gamma,\beta+\delta)\big)
                 = c\big(J-\mathcal C_E(\gamma,\beta)\big).
$$
Hence prescribe $J=\mathcal C_E(\gamma,\beta)$ by §2, choosing the latter nonzero as a scalar terminal primary. If $\delta=\beta+\gamma$, this gives the desired nonzero $\mathcal C_P(F_\gamma,H)=2\mathcal C_E(\gamma,\beta)$. If $\delta=-\beta$ it gives zero, so that choice alone cannot supply a nonsingular pair. This calculation is for normalization of $H$'s middle as $+y$.

Equation (1) fixes the primary and this variation term. It does not remove the separate test of $P$ against $F_\gamma$ when $\varepsilon$ contains $\beta$ or $\gamma$, because adding $H$ at the last letter would then change a prohibited $g$-component. When $\varepsilon=0,\ \delta=\beta+\gamma$, the first row $H-F_\gamma$ has allowed plane $f\beta$. The test that must vanish is then the one against $H-F_\gamma$, an additional point requiring care: knowing the test against $H$ alone is insufficient in that basis.

## 4. The allowed row $H=(y,f\beta)$

A sufficient branch avoids the last obstruction of §3. Take precisely
$$
     H=(y,f\beta),\qquad F_\gamma=(h,f\gamma),\qquad
     u_*=(\beta,fy),\qquad w=(\mu,0).
$$
Assume $B_P$ modulo torsion consists of the mark and $H,F_\gamma$, and $A_P$ modulo torsion of $u_*,w$. Take the first-space and local hypotheses in C14, in particular $h$ independent of the two scalar odd rows and of $\rho,b$ and with the required supplementary readings. This is a genuine additional condition. At tame ramified $\alpha$ places the local membership of both $H,u_*$ requires $b(I)=-r\tau(I)$ for $r=\beta(I)/\alpha(I)$. In C29/tame.md and C29/result.md this can be arranged by the choice of scalar sign if, in the working frame, $j+c_0=0$ exactly where $k=0$. At a chosen exceptional rank-one place use $\tau=\alpha=0$, $y=-(z_e/z_f)\beta,\ Y=W=0$ as in C29/exceptional.md. The two local costs agree because $z_e^2=z_f^2=1$. At any direct supplementary site with $\rho\ne0$ and ramified $\tau$ use $y=0$ to make the $H$ row admissible.

In this branch the change of scalar $Z_0$ to $Z$ may also include an unknown $\beta$ term, in addition to the $\gamma$ term of §3. It has zero scalar obstruction against $2\beta$ by alternation. Do not add the $\beta$ term on the threefold side. The difference is a permitted $f\beta$ bottom coboundary. The $\alpha$ term may be removed by a genuine change of scalar lift. By §§1–3, impose
$$
     J=\mathcal C_E(\gamma,\beta)\ne0,\qquad
     \mathcal C_P(F_\gamma,H)=2\mathcal C_E(\gamma,\beta)\ne0 .
$$
The single required obstruction against the allowed row $H$ then has no dependence on either unknown scalar coefficient. If it vanishes, and the two primary ranks are as asserted, parity forces the mark genuine and the full threefold groups killed by $\lambda$, as in g-defect.md §4. The image of the corrected threefold class must therefore be a multiple of the image of $H$. Subtracting this multiple at the last letter costs just a free middle and the $f\beta$ coboundary. In this branch no test against the forbidden $F_\gamma$ remains.

### The primary $u_*,w$ entry

Choose the old primitive $dR=-b\cup\alpha$. Its existence follows from local membership of $u_*$: subtract $m_v$ from the second-middle letter of a local two-letter continuation, obtaining exactly this differential. At supplementary split sites with zero $\alpha$ there is no local obstruction. One can therefore take $R$ before selecting the private sites, including its finitely many supporting primes in the preliminary set. Assume $b,\rho$ independent and $\alpha\ne0$; in the original frame with $\beta$ unramified at three this independence follows from the pure coupled condition if $\beta$ ramifies at a tame $\alpha$ site, since $b(I)\ne0$ and $\rho(I)=0$ there. Use $\rho\ne0$ globally as in the supplementary-site construction.

Arrange that $\mu$ on the original recorded set is supported on two private split sites with $\rho$ unramified nonzero, $b=0,\ \alpha=\beta=\gamma=y=0$, $\tau$ ramified, and $\mu$ on their two $\sigma=\tau+\rho$ lines with opposite nonzero residues in the tame normalizations. Require $Y=0$ on them. At the two sites choose a nonzero normalized difference of $R$ readings by a positive commutator dual to $b,\alpha$. On elements killing these two characters the primitive has additive readings on the positive subgroup, and its change on the commutator is a nonzero unit by the differential. This operation leaves every elementary reading unchanged, including all line data since the line action is abelian.

For **each** new Grassmann switch on which $\mu$ might acquire a nonzero entry, prescribe $R=0$ on the two representatives by this same commutator, preserving all elementary readings, including the private additive character at the second site used to select the first. This can be done during every temporary and final graph step, since $b,\alpha$ are retained and hence vanish at these switch primes. On all such sites $\alpha=\beta=0$, and use $Y=0$, with the ordinary $f$-torsion prescription for a possible nonzero $y$. At subsequent frozen switches keep $\mu$ literally zero on the new support. Good detecting primes added later can be chosen with $\mu=0$ by its independence from the scalar additive characters.

On the final twist take the trial second middle on $u_*$ to be $m+R$. Indeed
$$
    d(m+R)=-(\tau'+\rho)\cup\beta+\alpha\cup y .
$$
The remaining second equations are soluble by local membership and degree-two injection. At every place of possible support of $\mu$, the formal $P_0$ is divisible by $\lambda$ with quotient a local Kummer continuation of $u_*$, with second middle exactly $m$, since $\alpha=\beta=Y=0$. This includes Grassmann sites with nonzero $y$; no claim that their local $m$ vanishes is necessary. Thus the primary entry is a nonzero unit times the chosen private difference of $R$. This proves nonsingularity on grade $A$ modulo torsion.

## 5. The two local controls and the final commutator

Use $L,L_Y,L_Z,\kappa,P_*$ of C14/mixed-four.md (3)–(5), with $\delta=\beta,\varepsilon=0$, after all preliminary changes, and the actual matching hypotheses of that calculation. This paragraph handles the *terminal* readings. It is conditional on control of the old local fourth terms under allowed changes of $m,Y,Z_0$, and on the primitivity and localization choices before (5).

For the $Z$ gauge take $a=-\delta,\ b'=-\rho,\ \mu=0$. Then
$$
              z=L+(y\rho),\qquad dz=-\delta\cup\alpha-\rho\cup y.
$$
The product in parentheses is pointwise. At a split site with $\alpha=0$ the required annihilation of $y$ by $\rho$ holds by this identity and local exactness of $dL$. Thus this is a valid gauge. The class of $-\rho$ is nonzero modulo $B_E$. Take it as a basis vector among the $b'$'s of ordered-alpha.md §2; its cosets away from the three good pivots do not all vanish since $\rho$ is nonzero modulo the local scalar line on the direct sites. The pivot readings give exactly its forced cosets there. It already vanishes at the chosen terminal representatives. The element $a=-\delta$ needs no other designated cosets.

Use two additional direct sites as in §2, disjoint from the private $\mu$ support, with $h=0$ on one and $h=\sigma$ on the other. At both vary the prescribed $Z_v$ independently by $c_v\tau$. Their effect on the old total of this gauge is $-\sum c_v\operatorname{inv}_v(\rho\cup\tau)$, with both coefficients nonzero. Their effect on (1) is $-\sum c_v\operatorname{inv}_v(h\cup\tau)$, with only the second coefficient nonzero. Thus one can arrange (1) at its designated scalar primary value and the old total of the $L$ gauge equal to zero simultaneously. This leaves the other old $Z$ targets whatever these choices require. Use the ordinary mixed $b'\wedge y$ gauges to impose them. In particular the remaining Frobenius target for $L$ is $L(p)+L(q)=0$ in the equal-residue orientation. The special values on the two new direct sites must be included in the fixed fourth invariant, including its $L_Z\cup Z_v$ term; the last free commutator below does not depend on that starting value.

Take the terminal field $L_{\rm ord}$ cut out by $\alpha$, and write $G^+=\ker\chi\cap\ker\alpha$. Choose $p,q$ positive on $G^+$ and with abelian readings as in ordered-alpha.md §1. Require $y,\rho,b,\beta,\gamma,h,\mu$ zero there, $\tau(p)\ne0$, and the usual private evaluations. At $o$ split the old data. In addition take the following normalizations.

* $L_Z$ is an **odd character over the ordered field**. Its differential is $-y\cup\alpha$; its reading on an absolute positive commutator dual to $y,\alpha$ is nonzero, whereas all the old elementary characters vanish there. This proves independence on $G^+$, also after including the two private characters by their disjoint ramification. Thus $L_Z(p)=0$ can be included in the initial abelian specification, and $L_Z(q)=0$ imposed by a commutator with a negative element fixing the ordered field as for all other odd characters in ordered-alpha.md. Explicitly, a negative element acts by inversion on this character on $G^+$ since both inputs are in the kernel of $\alpha$. The correction preserves the required Artin class over $L_{\rm ord}$.
* On $G^+$ the two remaining differentials are $d\kappa=-\rho\cup\beta$ and $dL=y\cup\rho$. Positive commutators on the indicated dual pairs set $\kappa(p)=\kappa(q)=0$ individually, independently of the scalar primary and gauge readings, whose differentials use same-sign pairs. Set $L(p)=L(q)=0$ individually by the $y,\rho$ commutator. Its sum is already zero by the designated $Z$ gauge. The opposite changes at the two representatives preserve all other required sums, even before choosing duals to the remaining $b'$'s. In these operations all elementary readings, the Artin class and $L_Z$ remain fixed.
* At $p,q$ the oriented scalar $Y$ above $\alpha=0$ is zero: the ordered ratio $w_1/w_2$ is a unit there and its second Kummer lies on a ramified scalar line, as in the proof of aone:criterion (with the cyclic ordering). Thus no vanishing of $L_Y$ is required on those representatives. With $L=L_Z=0$, the remaining terms of $Q_*$ involving $m,Z_0$ vanish there as well. In the scalar exchange of §3 the unknown product of second letters is multiplied by $m-\kappa$ and $Z_0$. These are both on the same ramified line at a terminal site with $\kappa=0$: the local first-zero division in the direct conditions gives this for $m$, and the scalar first-zero division gives it for $Z_0$. Their cup invariant is zero. Every fixed unramified two-cochain term that is closed locally has invariant zero.

On $G^+$ the remaining primitive has differential
$$
                dP_*=-y\cup\kappa +L\cup\beta+L_Z\cup y.
$$
At the chosen representatives every displayed factor vanishes. The readings of $P_*$ there are invariant under conjugation over $L_{\rm ord}$ by this differential and the sign: $P_*$ has additive sign, and $L,\kappa,L_Z$ remain zero after conjugation by the preceding equations. The only varying fresh term in (5) is the $-\tau'\cup P_*$ reading.

Choose three elements $u,v,w\in G^+$ with elementary readings dual to $y,\rho,\beta$, respectively, among those three, using independence of $\rho,y$ and of $\beta$ modulo $\alpha$. Put $c=[v,w]$. All elementary readings on $c$ vanish, $\kappa(c)\ne0$, $L(c)=L_Z(c)=0$. Consequently $dP_*(u,c)=-y(u)\kappa(c)$ and $dP_*(c,u)=0$. The triple commutator $[u,c]$ has nonzero $P_*$ reading, since $uc$ and $cu$ have identical $y,\rho,\beta,\kappa,L,L_Z$ values. It has zero reading on all first characters and on every primitive of a product of first characters. It is a commutator over the ordered field, hence fixes the total Artin condition. Multiplying just the $p$ representative by its powers gives all three possible last readings and preserves the preceding requirements. This is in the same finite prescription before the terminal norm theorem.

These computations give a conditional terminal completion when the local mixed matching and old fourth-term controls hold for the stated allowed $H$ and $F_\gamma$ graph. They do not show that the tame compatibility $b(I)=-r\tau(I)$ holds in every arithmetic family.
