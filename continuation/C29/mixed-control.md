# The mixed test under the final shift by the ordered odd point

This note gives a local and global control for the mixed branch proposed by C14. Use the signed graph of aone:action with unit reduced norms. The ordering is on the odd scalar point $y$, as in C15/g-defect.md. The result here controls the change in the fourth threefold test against the row $H$ when adding a multiple of the corrected $\lambda g y$ trial. It is conditional on the graph, simultaneous gauges, comparison at the unshifted letters, auxiliary prime operations of aone:mixed, and the terminal and finiteness hypotheses. It does not assert existence of the final scalar on its own.

## 1. Local rows, the exceptional place, and the hypotheses

Use independent additive characters $\alpha,\beta,\gamma$, odd $\tau,y$, and $\rho,b$ as in aone:differentials. Assume a first threefold row in grade $B$
$$
                      H=(y,-f\beta+k g\beta) ,
             \qquad k=z_f/z_g\in\mathbf F_3^\times .              \tag{1}
$$
Here $z$ is the reduced isotropic toric line at a single active split place of C29/toric-lifts.md: $\alpha=\rho=\tau=y=0,\ \beta\ne0$ unramified there. We require $b(I)=0$ at each tame place where $\alpha$ ramifies. There write $r=\beta(I)/\alpha(I)$ and $y=r\tau$, so the middle cost of $f\beta$ is $-y$. The first row (1) obeys the ramified relation since $(y,-\beta)$ does. The off-active $g\beta$ is pure. Require $y$ in the pure middle condition wherever $\alpha=\beta=0$; on new places below this follows from $E=D=\langle\tau\rangle$. Here and below local $E$ denotes the pure middle space, and $D$ the additive scalar first space.

At the active place $E=0$: neither $z^\perp$ on the unramified line nor the ramified $z$ line contains a pure $e$. Lift $k$ so that $-f+\widetilde k g\in z^\perp$ integrally, using $\ell(f)/\ell(g)$ for $\ell$ of toric-lifts.md. Thus $H$ has actual unramified Kummer lifts through all letters by (2) there, using $\kappa=0$. The mark can have $Y=(z_e/z_g)\beta$ and any unramified $Z,W$ by solving the middle in that same formula.

Write the corrected trial over the ordered odd scalar as
$$
 {\cal V}_2=(\lambda\nu,\ gy+\lambda(f\delta+gZ)),\qquad
 \delta=A\alpha+B\beta,\qquad \nu=n-hy,                         \tag{2}
$$
where $n$ is zero or an independent odd character, $h,A,B\in\mathbf F_3$. The symbol $n$ is reserved for this prescribed first character, not for an unknown higher middle letter. At the active place impose $n=0,\ Z=-kB\beta$. The entire trial there is $-\lambda B H$ through two letters, so has unramified continuations. At a tame coupled place with $b(I)=0$ the required middle in (2) is
$$
             \nu\equiv (r^2-A-Br)\tau\pmod E.
$$
Indeed the $g$-torsion trial multiplied by $r$ has second $f$-letter $r\beta=r^2\alpha$; changing it to $\delta$ costs $-(A+Br-r^2)\tau$. The corresponding lift with first $g\beta$ and zero off-axis second plane needs middle $r^2\alpha$, which annihilates $y$ locally. On split unramified places the analogous trial uses zero middle. On the ordinary wild places use the two-letter inputs of C14/ordinary.md, C29/border.md §§2–3,8 and alocal:deepfull. In the split internal case $e\beta$ has a lift with both second plane letters zero by C29/border.md §8. Pair this against any two-letter lift of $H$ at $\alpha=y=0$. Only the latter's second middle against $\beta$ survives at order one, so that pairing is zero. At an unramified tame completion it is zero by the unramified lifts.

Here is the cost criterion in the question. Off the active place assume $C(f\alpha)=-[\sigma]$, $C(f\beta)=-[y]$, where $\sigma=\tau+\rho$ and $C$ is the middle cost modulo $E$. If the required uncorrected $k_y$ equals $a[\sigma]+b_0[y]$, choose $A=a,\ B=b_0+h$. Then $n=0$ in (2) is possible, with the active choice of $Z$ just made. Equivalently the criterion can be used on $k_y+h y$ by adding $h$ to the stated $y$-coefficient. If this cost is independent, the other case below uses a global $n$ realizing it and having additional private components in $E$. The criterion presumes that changing a second $f$-letter by these plane rows is locally admissible precisely at its middle cost; this follows by division of the difference through two letters. In all cases require actual two-letter trials on the ordinary places and require $y\cup b,\ y\cup\rho$ to have zero local invariant wherever used. The last requirement holds in particular with $y=0$ at the wild places, $b=\rho=0$ on the coupled or supplementary $y$-support, and the unramified or common lines otherwise. The local requirements concern only the indicated classes and compatible signs.

One possible donor for the last $W$ obstruction is the raw missing $g$ coordinate of C15/g-defect.md. Another proposed donor is a second toric split place obtained by unramified degree nine at the active rational prime. There the old $\beta$ dies, and we use $\alpha=\beta=\gamma=\tau=y=n=0$, $Z$ a nonzero unramified class. The projection $gZ$ requires nonzero middle. On either donor (2) is a formal trial only, and $H$ and $G_\gamma$ are both zero there. In the formulas below omit the local third comparison there. This is valid for either donor provided the final actual matching at that donor has been established separately: the test pairs the fourth threefold letter there against zero. In particular we do not assume that the unadjusted ${\cal V}_2$ is itself a Selmer lift at that place.

## 2. The variation to be controlled

Use the final scalar first digit $\tau'$ in differential equations, with $\sigma'=\tau'+\rho$. Choose actual local three-letter extensions of (2) at the ordinary places. Call their third middle $M_v$, their third $f$-entry minus the second scalar entry above $\delta$ by $F_v$, and the third $g$-entry minus the scalar third above $y+\lambda Z$ by $c_v$. The first-order action on the $g$-axis is scalar, decoupled, and the normalized $g,g$ second digit is zero. In the notation of C15/positive.md §3 and aone:action we have
$$
 \begin{split}
 dM_v&=-b\cup y+\alpha\cup\delta-\sigma'\cup\nu,\\
 dF_v&=-\beta\cup y+\alpha\cup\nu,\qquad dc_v=0.
 \end{split}                                                     \tag{3}
$$
The scalar second above $\delta$ may be chosen locally Kummer. Its global comparison uses only an arbitrary second scalar cochain solving the corresponding differential equation. The induced sum of defects against $\beta$ is a fixed unit times the scalar primary $(\delta,\beta)$, hence zero if $(\alpha,\beta)=0$ by the terminal choice. In particular $\beta$ need not be genuine. On the $g$ axis use the genuine ordered scalar through its third letter. A change in its local continuation is immaterial against $\beta$ by scalar isotropy.

Choose global middle and $f$-difference trials $K_e,K_f$ with differentials (3). They exist by degree-two injection, since at the donor all relevant products are zero and elsewhere they are locally soluble. Up to a common convention unit the desired change per unit shift is
$$
 {\cal N}_H=\sum_v\operatorname{inv}_v
 \left\{
      y\cup(M_v-K_e)-\beta\cup(F_v-K_f)+k\beta\cup c_v
 \right\}.                                                       \tag{4}
$$
This is the subtraction calculation of aone:mixedcharge with the extra $f$-entry retained. In detail the global trial for the change of the length-three lift is $\lambda{\cal V}_2$. Its next plane coefficients are the genuine scalar continuation on $g$ and the chosen scalar cochain on $f$ plus $K_f$; put $K_e$ on the middle. All differentials hold by (3). Subtract the old and the adjusted fourth local continuations wherever both are available, obtaining the local coefficients above; where the test vanishes only the global comparison is needed. Subtracting the scalar-primary term gives (4). Changes of the local threefold continuations contribute first rows, killed by (1). Thus individual $g$- or middle terms need not have separate meanings at a toric place. The global primitives are likewise immaterial by reciprocity. Formula (4) refers specifically to a change of the middle by $\nu$ and of both plane letters as in (2); any independent $f\beta$ adjustment for the first active $W$ is a separate issue.

A common frame $1+c\lambda+\cdots$ changes the recorded third middle by $c\nu$, $Z$ by $cy$, and the third $f$-entry by $c\delta$, cancelled by parallel scalar transport. The $g$-difference is unchanged. The explicit formulas below include the compensating terms for the middle. Ordinary unramified primes outside the chosen sets give zero throughout.

## 3. Independent $n$: one private ordered second letter

Assume the independent $n$ was imposed with an old direct split place $w$ at which
$$
      \alpha=\beta=\gamma=y=0,\quad \rho\ne0\ \text{unramified},
       \quad\tau\ \text{ramified},\quad n=c\sigma,\quad c\ne0 .
$$
This is one of the supplementary coordinates of the independent row. On all terminal representatives kill $n$ in addition to the usual additive and old odd readings required to vanish. Put $b'=b-h\rho$. Then
$$
 d(K_e+hZ)=-b'\cup y+\alpha\cup\delta-\rho\cup n-\tau'\cup n,
 \qquad dK_f=-(\beta+h\alpha)\cup y+\alpha\cup n .
$$
In particular $K_f$ can be fixed on the old set. Let $Z^\flat=Z-(\tau' y)$ with pointwise product in parentheses; $dZ^\flat=y\cup\tau'$. We have
$$
 d\big(y\cup(K_e+hZ)-Z^\flat\cup n\big)
     =y\cup b'\cup y-y\cup\alpha\cup\delta+y\cup\rho\cup n.        \tag{5}
$$
The right side is old. Choose an old primitive $\Theta$ by the same cohomological dimension and ramification convention as in aone:four. Subtraction and reciprocity replace the first term of (4) in the invariant sum by
$$
             y\cup(M_v+hZ_v)-Z_v^\flat\cup n-\Theta .            \tag{6}
$$
The whole expression with the remaining terms is closed locally. The $c\nu$ and $cy$ changes just discussed cancel in (6) since $\nu+hy=n$. At the terminal primes the additive characters, $n,y$ vanish, and $\Theta$ is unramified. Thus the target is fixed before the terminal operation. At a donor where $y=n=0$, include the constant $-\Theta$ even though no local continuation was used in (4).

At $w$, order $Z_v=s\tau$ by a local scalar point divisible by $\lambda$, using the freedom of the ordered first division. The trial (2) is there just $\lambda(n,gZ_v)$, Kummer through two letters since $n\in E$ and $gD$ is pure. The unshifted mark can use a pure $fZ_v$ at its last plane letter. All local third terms in (4) are multiplied by zero there. In (6) the change is
$$
                         -sc\,\operatorname{inv}_w(\tau\cup\rho),
$$
which ranges freely. The accompanying $\beta$-gauge, the tests against $G_\gamma$ and the local first rows are unaffected since $\alpha=\beta=\gamma=y=0$. Use this prescription **after** the auxiliary $y$-changing switches and **before** making the primitive choices and terminal prescriptions for the mixed fourth calculation. In particular a congruence depending on $Z_v$, such as C14/mixed-four.md (10), must be imposed after the choice. This gives ${\cal N}_H=0$ without a commutator on the ordered character at the last prime.

## 4. $n=0$: two auxiliary switches

Here $\nu=-hy$, including the choice $h=0$. The following argument works for $b$ independent of $\rho$ as well as $b=t\rho$. On the old set take
$$
 dL=\alpha\cup\beta,\qquad dT=b'\cup y,\qquad b'=b-h\rho .
$$
Use local scalar duality for the first equation and the stated local invariant hypothesis for the second, with degree-two injection. Define
$$
 L_\delta=A\alpha^2+B L,\qquad
 P=\beta^2-h(L+\alpha\beta).
$$
Squares and $\alpha\beta$ here are pointwise. Then
$$
 dL_\delta=\alpha\cup\delta,\qquad dP=\beta\cup(\beta+h\alpha),\qquad
                   K_e+hZ=L_\delta-T .
$$
Two global closed cochains remove both the moving $K_f$ and the moving $T$:
$$
 \begin{split}
       &\beta\cup K_f-P\cup y,\\
       &y\cup T-(yb')\cup y+b'\cup y^2 .
 \end{split}
$$
For the second identity use $d(yb')=-y\cup b'-b'\cup y$ and $d(y^2)=y\cup y$. Thus (4) is exactly the sum of local invariants of
$$
 \begin{split}
  &y\cup(M_v+hZ_v-L_\delta)-\beta\cup F_v+k\beta\cup c_v\\
  &\hspace{25mm}{}+P\cup y+(yb')\cup y-b'\cup y^2 .              \tag{7}
 \end{split}
$$
This closed local expression uses no changing global primitive. Any common frame contribution to $M_v+hZ_v$ cancels since $\nu+hy=0$. In (7) all quantities are those on the current scalar and the current $y$. On an auxiliary change supported only at new split places all old terms are unchanged, using compatible identifications. At a nonsplit place restrict to the sign field and divide the invariant by two. A change of representative of the old $y$ by an odd coboundary can be made on the scalar and threefold $g$ axes by the corresponding first-kernel coboundary. The extra second scalar coefficient is a multiple of $\tau$, the third middle a multiple of $b$, and the third $f$-entry the same multiple of $\beta$, by division in the common action. The possible variation pairs $y$ with $b+h\tau$ and $\beta$ with itself. These pairings vanish, the first also by the two odd signs over a nonsplit field. At the final norm operation $y=\alpha=\beta=0$ on all newly ramified places, so (7) adds nothing there.

Use two successive auxiliary operations of aone:mixed, at lines 929–969, *before* the norm operation. For each let $\tau(p)=1$, $y(p)=d$ with $d=1$ at the first and $d=-1$ at the second. Kill all the old additive readings, $\rho,b$ and the remaining required independent odd readings at $p$. Split the relevant old primitives and characters at $q,o$ as in that construction. With $\xi$ the scalar switch,
$$
                      \tau'=\tau+\xi,\qquad y'=y+d\xi .
$$
On the three new sites $y'=d\tau'$, $\alpha=\beta=\gamma=\rho=b=0$. In particular the mixed first row is pure middle there. For (2) take $d$ times the threefold torsion trial using
$$
                  \omega=g-\lambda h e .
$$
On the scalar $g$-axis take the corresponding scalar torsion, fixing $Z$ locally by this choice. Write $R$ for the threefold action divided by the scalar and expand on the positive group
$$
        (R-1)\omega=\lambda^2(e b'+f(\beta+h\alpha))
                              +\lambda^3(e B_\omega+\text{plane})
                                                    \pmod{\lambda^4}.
$$
The coefficient $B_\omega$ has additive sign, and multiplication gives
$$
                dB_\omega=\alpha\cup(\beta+h\alpha)-\rho\cup b'.
$$
This is the calculation of C15/dependent.md §3 allowing nonzero $b'$. No carry from the order-two digit enters order three. On the new places the first two normalized coefficients above vanish. Consequently the chosen trial has $\nu=-hy'$ and
$$
                            M_v+hZ_v=d B_\omega .
$$
Here $d B_\omega$ on the right means the scalar $d=\pm1$ times the cochain, not its differential. The normalized third entry is unramified there. The statement follows by dividing the indicated torsion generator by $\lambda$ and noting that the scalar third contribution to the middle is $-hZ_v$.

Require $B_\omega(p)=L(p)$, and prescribe their common value $l$ freely. If $b$ is proportional to $\rho$, the difference $B_\omega-L$ is an additive character plus a combination of the pointwise squares $\alpha^2,\rho^2$, hence zero at $p$ by the additive prescriptions. If the two odd characters are independent, the commutators on $\alpha,\beta$ and on $\rho,b$ allow both prescriptions. On elements dual to the specified characters, chosen zero on the others, the alternating tensors read respectively $\alpha\wedge\beta$ for $L$ and $\alpha\wedge\beta-\rho\wedge b$ for $B_\omega$. Their evaluation matrix is nonsingular. In particular the added odd commutator does not require changing any additive primitive of a cup of two additive characters. Impose the usual zero readings on the primitives of $\beta\cup\gamma,\ \alpha\cup\gamma$ at each such auxiliary prime, and on the protected private $\mu_i\cup\alpha$ readings if those rows already exist. These have distinct alternating tensors in the stated independent inputs. The primitivity and independence assumptions for this simultaneous Chebotarev prescription are precisely those of the old graph and the indicated switches; no such prescription is requested at the ordered terminal Frobenius.

With $\varepsilon_p\ne0$ the invariant of $\xi$ cupped with the unit unramified character at $p$, the change of (7) is
$$
                   \Delta{\cal N}_H
                        =\varepsilon_p d(d-B+h)\,l .              \tag{8}
$$
Indeed only $y'\cup(d B_\omega-BL)$ and $-hL\cup y'$ remain, and the latter gives $+h y'\cup L$ numerically. The $q,o$ terms vanish by the splitting prescriptions. At the same time the change in the $\beta$-gauge is
$$
                   \Delta {\cal B}_\beta=\varepsilon_p d\,l .     \tag{9}
$$
For verification use $-(L+\alpha\beta)$ as primitive of $\beta\cup\alpha$. The change of the old $\Theta_\beta$ is then $-d(L+\alpha\beta)\cup\xi$, as in aone:mixed. The terms with $\beta$ or $\beta^2$ vanish on the new supports. The chosen normalization gives (9) up to a fixed overall sign in the gauge convention. The two slopes $1-B+h,-1-B+h$ are distinct. Equations (8)–(9) therefore set the two totals simultaneously to zero. At the second switch include every earlier place in the old set. This does not alter the first decomposition or its evaluation.

## 5. Frame choices and other controls

One can keep the initial signed deep frame throughout §§1–4. In particular for $b=t\rho$ one may take $h=t$, for which the effective primitive has $b'=0$. This is the $\omega$-calculation above and involves no shear of the global mark. At new switching places the $f$-correction is zero. At the last norm operation the terminal Frobenius conditions include $\alpha=\beta=y=0$; in particular a multiple of $\alpha$ in the chosen second additive coordinate does not create any extra reading there.

Alternatively use the signed shear of C15/paired-delta.md §6 first, with parameter $-t$, so $\widetilde b=0,\ \widetilde\beta=\beta+t\alpha$. On a comparison transported with its residual coboundary the scalar second $f$-letter becomes $\widetilde y=y+t\tau$. At a wild or coupled place where $\rho=0$ the corresponding mixed row in the new convention is
$$
       \widetilde H=H+t t_e+t k G_\alpha,\qquad
       t_e=(\sigma,-f\alpha),\quad G_\alpha=(0,g\alpha).
$$
Thus the original row is recovered by subtracting these two terms. No assertion of this identity with $\tau$ replaced by $\sigma$ at arbitrary $\rho\ne0$ places is intended. If shearing, choose or reset the supplementary local data in the new frame before making the global graph as in that reference. On the active toric place $\tau=\alpha=\rho=0$, so the recipe in §1 is unchanged. The arithmetic hypotheses of §1, including local consistency of (2), must be imposed in the resulting frame. The no-shear version avoids requiring a global cochain $y+t\sigma$ to be scalar Kummer.

If a separate $G_\gamma=(0,g\gamma)$ test is used, (4) gives simply the ordinary third $g$ test on $\gamma$ instead. The support of $\gamma$ is required to avoid the donor and active places. Both auxiliary switches have zero $\gamma$; the new first columns there are the prescribed torsion comparisons, so the separate third test has no new summand. The initial fourth formula on $\gamma$ is protected by the zero $\beta\cup\gamma$ primitive readings, as in C15/result.md §4. An additional auxiliary $d=0$ change for a dependent $\gamma$-control leaves (7) unchanged. In the independent-$n$ case carry this out before choosing $Z_v$ at $w$. These statements do not by themselves pay the mixed fourth test of the *unshifted* mark.

One useful dual detail for that remaining test is the following. In C14/mixed-four.md (10) additionally require $L_{\rm mix}\cup\beta=0$ at the unique active place. There $L_{\rm mix}$ is locally a character since $\alpha=y=0$, the chosen $H$ lift is unramified, and $E=0$. The dual global obstruction for that extra prescription and (10) lies in $J\cap(E+\langle\beta_{\rm active}\rangle)$. If the graph excludes a lift of $g\beta$ and $J\cap E=0$, this intersection is zero: the active unramified line modulo $E$ is exactly the span of $C(g\beta)$ since that cost vanishes everywhere else. The other split $\alpha=y=0,\beta\ne0$ places can use the second-middle orthogonality of §1 when $e\beta$ is pure. This is a separate application of Poitou–Tate to the initial primitive, after the choices of (2), not a further scalar adjustment.

## 6. The extension to both signs and an additive translation

Use $s=\pm1,\ u\in\mathbf F_3$ in the notation of C15/affine-slope.md. These two letters are now constants, unrelated to the ordered roots used in generic.md. Replace (1) and its off-active cost by
$$
   H=(y,f\delta_0-sk g\beta),\qquad
   \delta_0=s\beta+u\alpha,\qquad
   C(f\beta)=s[y+u\sigma]+kC(g\beta).
$$
Keep (2) with $\delta=\delta_1=A\alpha+B\beta$. At a coupled place $y=-(sr+u)\tau$ and $b(I)/t=(1+s)r+u$. If $y=d_y\tau$ there, the uncorrected middle cost on the divided $gy$ trial is
$$
 k_y=d_y(b+r\tau)=\big(r^2-(b(I)/t)^2\big)\tau .
$$
Indeed the divided torsion trial has middle $d_y b$, second $f$-letter $d_y\beta$, and changing that letter to zero costs $d_y r\tau$. If off the active and omitted donor inputs one has $k_y=a[\sigma]+b_0[y]$, take
$$
             B=-s(b_0+h),\qquad A=a+sBu,\qquad n=0 .
$$
The corrected cost is $-h[y]$ there, since the $f$-correction costs $-A[\sigma]+Bs[y+u\sigma]$. Set $Z=-kB\beta$ at the active place to obtain the unramified trial $\lambda sB H$ there. In particular $h=-b_0$ keeps $Z=0$ and uses just $\delta_1=a\alpha$, as preferred in C14/single-active §6. For independent $k_y$ the construction with $n$ is unchanged.

In (4) replace the last two terms by
$$
                 \delta_0\cup(F_v-K_f)-sk\beta\cup c_v .
$$
The omitted scalar primary now tests $\delta_1$ against $\delta_0$; its invariant sum is zero by the same $(\alpha,\beta)=0$ assumption. Equations (5)–(6) and their $Z$-choice at the private $n$ site are unchanged, since $H$ still has middle $y$ and $\alpha=\beta=0$ there. In particular for independent $n$, $K_f$ is an old primitive and both coefficients of the new contraction vanish at the terminal primes.

When $n=0$, use
$$
       P_0=s\{\beta^2-h(L+\alpha\beta)\}
                               +u(L+h\alpha^2),\qquad
             dP_0=\delta_0\cup(\beta+h\alpha).
$$
The closed expression is $\delta_0\cup K_f-P_0\cup y$ in place of the first closed expression of §4. In (7) replace
$$
   -\beta\cup F_v+k\beta\cup c_v+P\cup y
     \quad\text{by}\quad
     \delta_0\cup F_v-sk\beta\cup c_v-P_0\cup y.
$$
The possible new frame variation involving $u\alpha\cup\beta$ has invariant zero by local scalar isotropy. The remaining equations are unchanged. At a switch with $D=y(p)=\pm1$, $P_0(p)=(u-sh)L(p)$ since the old additive characters vanish there. Therefore (8)–(9) become
$$
     \Delta{\cal N}_H=\varepsilon_p D(D-B+u-sh)l,\qquad
     \Delta{\cal B}_\beta=\varepsilon_p D l .
$$
The difference of the two slopes is again $2\ne0$. All placements and the $d=0$ protection in §5 still apply. In particular these controls require no use of the final ordered commutator on $y$. This proves the indicated variation input of C15/affine-slope.md, conditional on that note's first graph, local memberships including the stated wild restriction on $u$, and the separate unshifted and terminal arguments.

## 7. A separately specified odd middle

Here $h$ is an **odd character**, in place of the constant of (2), and independent of $y$. Retain $H=(h,-f\beta+kg\beta)$ and
$$
             {\cal V}_2=(\lambda\nu,g(y+\lambda Z))
$$
with $\nu$ another old independent odd character. The first condition at the active place has $h=y=Z=\nu=0$ and $k=z_f/z_g$. Use $h=r\tau$, $\nu=k_y$ on coupled places. Where $\rho\ne0$ is unramified, $\tau$ ramified, $\alpha=\beta=\gamma=0$, take two types of direct places.

* When $y=0$, put $h,\nu$ independently on $\sigma=\tau+\rho$. In particular either can be nonzero with the other zero on private places with $b=0$.
* When $y=d\tau$ and $b=c\rho$, put $h=0$, $\nu\equiv dc\rho\bmod\langle\sigma\rangle$. This is the cost of the divided torsion trial.

The formula here is an application of C24/mixed-odd.md §§3–4 to this setting. It assumes that the local rows, the trial and all the graph hypotheses have been achieved. One may use an auxiliary scalar of digit $\tau'+\psi_0$ in a separate calculation, with $\psi_0$ old and fixed. Neither its action nor its second scalar lifts enter the calculation here. At the negative decrement used to shift the auxiliary index require $\alpha=\beta=h=y=\nu=0$. At the other old places require $h\cup\nu=0$ in local cohomology, in particular by the common line on the direct places just specified and on the common-line graph sites. The condition is automatic on the coupled places by the ramified line. At an omitted donor require $h=\beta=y=\nu=0$. Prescribe any other direct supports separately as needed. At the wild original places with $y=0$ and $f\beta$ pure one can take $\nu=h=0$ for this test subject to the old trial choices.

Put
$$
 \begin{split}
 dL&=h\cup\nu,&
 dK_f&=-\beta\cup y+\alpha\cup\nu,\\
 dK_e&=-b\cup y-\rho\cup\nu-\tau'\cup\nu,&
 d\Theta&=h\cup b\cup y+h\cup\rho\cup\nu .
 \end{split}
$$
Here only $K_e$ need use the final twist. The first primitive follows from the stated local condition, the next two from the local trial equations, all by degree-two injection. The last follows from the same old cohomological-dimension convention as in §3. Directly
$$
 d\{h\cup K_e-\tau'\cup L+(h\tau')\cup\nu\}
           =h\cup b\cup y+h\cup\rho\cup\nu ,
$$
using $d(h\tau')=-h\cup\tau'-\tau'\cup h$. Subtract $\Theta$ and apply reciprocity as in (5)–(6). The change per unit of the specified $\lambda{\cal V}_2$ against the specified $H$ is
$$
 \sum_v \operatorname{inv}_v\big(
       h\cup M_v-\tau'\cup L+(h\tau')\cup\nu-\Theta
       -\beta\cup(F_v-K_f)+k\beta\cup c_v\big).                \tag{10}
$$
At an omitted donor continue to include the old terms $-\tau'\cup L-\Theta$, even if the local trial is only formal there. The common frame change of $M_v$ by a multiple of $\nu$ costs zero since $h\cup\nu=0$. The $\beta$-coefficients do not change, as no $f$-term was inserted in the second trial. The required old local identifications can thus be fixed prior to the norm operation. At the terminal representatives kill $h,\nu,y,\alpha,\beta$ and the relevant other old elementary data except the stated $\tau$ reading. Every fixed primitive is unramified there, so only $-\tau'\cup L$ contributes. As in C24/mixed-odd this is the charge of a specified comparison, with no assertion that the same number would result from changing the trial by a forbidden global first row.

On the positive kernel of the ordered character $y$, choose two elements with dual readings on $h,\nu$ and zero readings on the other independent odd characters and on all the old additive characters. This is possible when $h,\nu$ are independent modulo the odd readings to be protected; prescribed values on extra rows must always respect relations. Their commutator changes $L$ by a unit, is in the commutator group over the ordered cubic field, and kills all elementary characters. It kills any other primitive of a sum of cups with no $h\wedge\nu$ component on these two elements. This follows by comparing the two orders of multiplication and taking the difference. The same argument applies to an elevated primitive with differential the inclusion of such a sum, since the positive scalar target of the primitive is trivial as in C22/ordered-scalar.md. Thus the additive and ordinary middle gauges, including the primary $\beta,\gamma$, and the primitive readings used only on the pure $G_\gamma$ comparison are unchanged. If the initial values already kill $h,\nu$, $L$ is conjugacy invariant on the positive representatives in the ordered field by its differential and sign. Multiplying a terminal representative with nonzero new residue by a suitable power of the commutator sets (10) to any target. Split the fixed enlarged field also at the ordinary third place. These statements concern finite prescriptions before the joint prime operation.

There is a necessary qualification. A demand for the full second letter on $h$ of a separate scalar, tested literally against $\nu$, can use this very same $h\wedge\nu$ reading. For the prescriptions in the question one can exclude $\nu$ from the auxiliary scalar first space on a direct place with $\psi_0=\rho,\ y=d\tau,\ b=c\rho,\ dc\ne0,\ h=0$: then $\nu$ is nonzero modulo the line $\tau+\psi_0=\sigma$. This excludes it from scalar-primary tests on that first space. It does not automatically exclude it from a literal matching gauge. Likewise the first-space calculation for the auxiliary scalar and the secondary test of $h$ against $\beta$ are separate issues. The commutator argument proves simultaneous control only with the other conditions just listed or additional conditions whose restriction has been checked to annihilate the designated commutator.
