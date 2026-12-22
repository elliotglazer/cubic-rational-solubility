# C14. A fourth comparison against a mixed row with middle $y$

This note derives a conditional obstruction formula, in the signed graph and cochain conventions of aone.tex, middlefour.tex, middleprobe.tex. It addresses the scalar $\gamma$-ambiguity of ordered-graphs.md §2. The inputs on first spaces, lower comparison cochains, local sites and terminal prime prescriptions must be imposed separately. Work over the sign field in formulas, using the compatible sign components on the ground field and restriction divided by two when computing local invariants. The convention for the differential is $d x(g,h)=x(g)+g x(h)-x(gh)$. All cochains over the old ramification set are normalized. The residual metric on $e,f,g$ is the identity as in result.md §3.

## 1. The proposed two mixed rows

Order the additive scalar $\alpha$, and use $A_E=\langle\alpha,\beta,\gamma\rangle,\ B_E=\langle\tau,y\rangle$ and scalar primary $(\gamma,\beta)\ne0$ as in C15/ordered-alpha.md. On the threefold retain
$$
          H=(y,f\delta+g\varepsilon),\qquad
          F_\gamma=(h,f\gamma),\qquad
         \delta=\beta+\gamma,\quad\varepsilon=-k\gamma.
$$
Here $k=z_f/z_g$ at the chosen rank-one tame site with $\alpha=\tau=\rho=0,\ \beta\ne0$, in the notation of C29/exceptional.md. At every chosen identical copy use $y=-(z_e/z_f)\beta,\ Y=W=0$, and at two copies use $\gamma=\pm\beta$. Then $C(f\beta)=y$ because the reduced squares agree, and $C((f-kg)\gamma)=0$. On tame coupled copies set $\gamma=(r+b(I)/t)\alpha$ using result.md §4. Indeed $C(f\alpha)=-\tau,\ \beta=r\alpha,\ y(I)=rt-b(I)$ there and the prescribed $C(f\delta)=y$ follows. These requirements explain the choice of $H$. They are not assumptions needed for the formal identity below, which permits general $\delta,\varepsilon$ in $A_E$.

Use the ordered $\alpha$ for actual $Y,W$, and the scalar reality and gauges for $y$ as in C15/ordered-alpha.md. Let $Z_0$ be a **formal** second letter, obtained from the genuine one $Z$ by subtracting a scalar multiple $c\gamma$. We temporarily suppress the other additive ambiguities in that construction, see §4 below. Suppose that $Z_0$ matches the stipulated local letters up to the allowed common changes of frame. Use $Z_0$, $Y,W$ for the formal scalar side $H^{\rm sc}$ of aone:compare. Suppose that the corresponding middle $m$ has been solved, giving a formal threefold Selmer lift $P_0$ of length three. Then the actual scalar side with $Z$ gives the admissible lift
$$
                       P=P_0+c\lambda^2 F_\gamma.
$$
No threefold fourth test may simply drop the extra term. The aim is to make its change cancel a scalar exchange term, using $(F_\gamma,H)=(\gamma,\beta)$. The key formal issue is the unknown occurrence of the new twist twice in the fourth middle equation. The following derivation removes it.

## 2. Global trial comparison through four letters

Write $\tau$ here for the changing first digit, and $s$ for its scalar action including higher digits. The normalized action $N=s^{-1}R_P$ is fixed under the terminal twist. On the sign field, in a fixed system of lifts write
$$
 N=1+\lambda A+\lambda^2 B+\lambda^3 D'+\cdots,\quad
 A_{e,*}=(\rho,-\alpha,0),\qquad B_{eg}=b .
$$
Use $C_f,C_g$ for the two **bottom** coordinates of $C$ in middlefour:local. Put
$$
 C_0=-\rho\cup\beta+b\cup\alpha+\alpha\cup y,\qquad d\kappa=C_0.
$$
The primitive exists on the old set: $dm=C_0-\tau\cup\beta$ locally, and $\tau,\beta$ pair trivially by scalar duality. Use degree-two injection. Set $M=m-\kappa$, so $dM=-\tau\cup\beta$. Choose the scalar trial $U=\beta+\lambda M$ through two letters, with any coefficient lift at the third. It need not be Kummer. Choose a scalar fourth trial for $H^{\rm sc}$, using a lift as **cochains** of its two-letter $y+\lambda Z_0$. No third cocycle on that scalar is assumed. Alternatively, for the actual calculation one may start with the genuine scalar $Z$ and $P$, since the formulas hold for either choice. In what follows $Z_0$ denotes the chosen scalar second letter.

The fourth defects of the threefold trial are taken with the fourth middle and bottom corrections $n,d$ omitted as in middlefour:Pfour. Subtract the scalar fourth plane defects, and subtract the third scalar defect of $U$ on the middle. In the middle the scalar trial was multiplied by $\lambda$. For a fixed cochain $A_0$ on two inputs define
$$
    (\tau\star A_0)(g,h)=\tau(g)A_0(g,h).
$$
The difference of the two middle defects is
$$
  R_e=\tau\cup\kappa+\rho\cup m-\alpha\cup Z_0-b\cup Y
                            +E-\tau\star C_0.                    \tag{1}
$$
Here $E$ is fixed on the old set. In reduced unit coordinates with parallel coefficient lifts it is
$$
    E=\alpha\cup(\alpha\beta)+ B_{ee}\cup\beta+
                       B_{ef}\cup y-D'_{eg}\cup\alpha .
$$
Any carry when identifying a lower coefficient with its fixed chosen lift is included in $E$. More intrinsically, take the differential of the difference of the two middle cochains plus $s(N-1)$ applied to the threefold trial and extract its $\lambda^3$ coefficient. The difference of middle cochains is precisely $\lambda^2\kappa$ through that precision, using parallel lifts at the omitted digit. The second digit of $(N-1)$ on that trial is $\rho\cup\beta-\alpha\cup y-b\cup\alpha=-C_0$, which gives the last term in (1). The third digit of $(N-1)$ gives the remaining terms. In particular any carries involving the lift of the middle $\beta$ or of the scalar second action have cancelled in the subtraction.

For the plane use $X^0=(0,m,f y-gY)$ of middlefour:function. The two differences $R_f,R_g$ are the **negative** of the corresponding bottom coordinates of $d_M X^0-C+\tau\cup\eta$. Thus, with $\eta_f=\alpha\beta,\ \eta_g=\alpha$,
$$
\begin{split}
 -R_f&=\alpha\cup m+\alpha^2\cup y+\beta\cup Y
                 -C_f+\tau\cup\eta_f-\tau\star d\eta_f,\\
 -R_g&=\beta\cup y-C_g+\tau\cup\eta_g.
\end{split}                                                       \tag{2}
$$
The term $-\tau\star d\eta_f$ is necessary. Indeed in the module cup one applies the action to $\eta(h)$, adding $\alpha(g)\beta(h)+\beta(g)\alpha(h)$ on the first bottom coordinate. This is $-d\eta_f(g,h)$. No such term occurs on the second bottom coordinate. When the scalar fourth trial itself is not a cocycle these formulas concern the *difference* in defects, by exactly the graph calculation of middlefour:function.

## 3. A primitive for all the difference terms

For a $j$-cochain $A_0$, let $W_\tau A_0$ be its pointwise product with $\tau(g_1\cdots g_j)$ in positive coordinates. It is a derivation of the cup product and
$$
 d(W_\tau A_0)=W_\tau(dA_0)-\tau\cup A_0+(-1)^j A_0\cup\tau .
$$
For the sign conventions one can equivalently use the old and terminal additive and odd cochains on the ground group with the pointwise products at degree one, and $\tau(g_1\cdots g_j)$ interpreted as the crossed character at that product. The same displayed formula holds with the coefficient interchanges of aone:gauge.

Choose old primitives
$$
 dL=y\cup\rho-\delta\cup\alpha,\qquad
 dL_Y=-y\cup b-\delta\cup\beta,\qquad
 dL_Z=-y\cup\alpha .                                             \tag{3}
$$
The last exists by scalar duality. The first exists by the local lifts of $H$: subtract $Z_0$ from the second middle in each local lift to obtain the differential $-\rho\cup y+\alpha\cup\delta$, cohomologous to the displayed one. For the second use $y_v\cup b_v=0$ locally, which is an input here, and the isotropy of the two additive scalar rows. The first product vanishes on the specified coupled and exceptional sites and at sites with $y=0$ or $b=0$. At nonsplit places the degree-two group for this product is zero. Use degree-two injection throughout.

Write $L_i=(L,L_Y,L_Z)$, $t_i=(\beta,\alpha,y)$, $M_i=(m,Y,Z_0)$. Put
$$
\begin{split}
 B_*={}&-y\cup\kappa+\delta\cup\eta_f+\varepsilon\cup\eta_g+
                                               \sum_i L_i\cup t_i,\\
 E_*={}&y\cup E-\delta\cup(\alpha^2\cup y-C_f)
                        -\varepsilon\cup(\beta\cup y-C_g)+L\cup C_0,\\
 Q_*={}&\sum_i L_i\cup M_i-(W_\tau y)\cup\kappa+
        (W_\tau\delta)\cup\eta_f+(W_\tau\varepsilon)\cup\eta_g+
                                        \sum_i (W_\tau L_i)\cup t_i .
\end{split}
$$
Then the exact identity is
$$
              y\cup R_e+\delta\cup R_f+\varepsilon\cup R_g
                         =dQ_*+E_*+\tau\cup B_* .                \tag{4}
$$
To verify it, take $d(\sum L_i\cup M_i)$ first, using (3) and the three lower equations of aone:differentials. After removing the old terms, the terms left are
$$
 y\cup\tau\cup\kappa-y\cup(\tau\star C_0)
 -\delta\cup\tau\cup\eta_f+\delta\cup(\tau\star d\eta_f)
 -\varepsilon\cup\tau\cup\eta_g-\sum L_i\cup\tau\cup t_i .
$$
Commute the middle occurrences of $\tau$ to the front by the displayed differential of $W_\tau$. The remaining non-differential terms cancel because
$$
 \sum_i dL_i\cup t_i=-y\cup C_0+\delta\cup d\eta_f,
$$
including after weighting just the first two arguments by $\tau(g_1g_2)$. This also proves $d B_*=0$. The sign of the $L\cup C_0$ term in $E_*$ is positive.

One can choose the primitives $L_i$ so that $B_*$ is exact over the old set. At a split place with $\alpha=\beta=y=0$ the cochain itself vanishes. At each other split place its local invariant can be paid by one or more of the three character additions to the $L_i$. Poitou–Tate gives simultaneous solvability: a dual global obstruction would consist of two odd characters and an additive character whose local values are a common scalar multiple of $(\beta,\alpha,y)$ in split coordinates, and zero at every other place. Thus the odd characters belong to $B_E$, and the additive one to $A_E$. Two split places with $\alpha=\beta=0$ detecting $\tau,y$ kill the former, and the split $y=0$ detectors of $A_E$ kill the latter. A nonsplit completion has zero degree-two group for the additive $B_*$. Degree-two injection now gives a fixed $dP_*=B_*$. Finally choose an old $d\Theta_*=E_*$ by cohomological dimension. In unramified-set terminology, use the same dimension and enlargement choices as for aone:four. The explicit primitive for the left side of (4) is therefore
$$
                         Q_*+\Theta_*-\tau\cup P_* .             \tag{5}
$$
In particular no iterated product of the changing twist with itself is required in this primitive. All its free old cochains are chosen before the terminal operation.


## 4. Scalar exchange, the coefficient of $\gamma$, and the middle ambiguity

The preceding calculation uses the **formal** lower scalar letters. Let $D_U,D_Y$ be the third defects of $U$ and of $\mathcal Y=y+\lambda Z_0$ with arbitrary coefficient lifts through three letters. Use the scalar Hermitian pairing, conjugating the first slot. Its differential satisfies
$$
    d\Psi=D_Y\cup\beta-y\cup D_U,\qquad
    \Psi=(\overline{\mathcal Y}\cup U)_{\lambda^2}.            \tag{6}
$$
More precisely, the action in this cup includes the scalar $s$ on the second slot. The coefficient of $\lambda^2$ means the following operation: first subtract a lifted coboundary of an old $dD_0=y\cup\beta$, possible by scalar duality. The remainder lies in $\lambda\mathcal O/\lambda^3$, on which the coefficient is additive, as $3\lambda=-\lambda^3$. The scalar norm multiplier is the cyclotomic multiplier in the target. Its departure from one on positive elements starts only at $\lambda^2$, so it does not affect coefficient extraction on this remainder. This avoids treating $\mathcal O/\lambda^3$ itself as a vector space. Equivalently perform the calculation with coefficients in the Weil-pairing target and transport the subtracted coboundary there. The Hermitian rule gives (6), since $\overline{\lambda^2}=\lambda^2$.

Denote by $D_P$ the threefold fourth defect. Its contraction with $H$, minus the scalar third defect contracted with $\beta+\delta$, has a primitive given by (5) minus $\Psi$, with the elementary cup commutation added to interchange $D_Y\cup\beta$ and $\beta\cup D_Y$. Indeed
$$
 H\cdot D_P=d(Q_*+\Theta_*-\tau\cup P_*-\Psi)
                            +D_Y\cup\beta+\delta\cup D_Y.        \tag{7}
$$
There are **two** scalar terms: the contribution on the $f$ plane cannot be omitted. Local corrections in (7) use the same fourth continuation as in middlefour:Pfour, with the scalar $\mathcal Y$ continued by a local third digit. For clarity one may equivalently choose that actual local continuation in computing (6), obtaining $D_Y=0$ locally and no cup interchange. This rule agrees with the global primitive modulo local coboundaries: if the global third digit changes by $u$, the local change of (6) is $u\cup\beta$, and the scalar correction in the first slot uses the same order.

The resulting fixed comparison computes
$$
      \mathcal O_P(P_0,H)-\mathcal O_E(\mathcal Y,\beta+\delta).
$$
Here $\mathcal O$ denotes the first obstruction against the indicated test in the common signs and metric convention. Thus for the actual choice $Z=Z_0+c\gamma$, $P=P_0+c\lambda^2 F_\gamma$, the difference between the actual threefold test and the fixed comparison is
$$
             c\left(\mathcal C_P(F_\gamma,H)
                          -\mathcal C_E(\gamma,\beta+\delta)\right).   \tag{8}
$$
This uses genuineness of the actual scalar $y$-tower. The same formula holds with any further additive ambiguity and any corresponding first threefold correction. In particular a $\beta$ ambiguity, payable on the final scalar side by the residual coboundary of C14/scalar-audit.md §2, need not be dropped from (7) if $\delta$ contains $\gamma$. The scalar primary $\mathcal C_E(\beta,\delta)$ may then be nonzero. For $\delta=\beta$ it is zero.

We spell out a prescription on $L$ that is needed in addition to the existence of (5). Assume that the lower local data $m_v,Y_v,Z_{0,v}$ are matched, except for allowed common frame changes, a change in middle $d_v\in E_v$ and the ordered scalar third ambiguity on $g\tau_v$. For the moment consider the middle change only. Write the second middle of a local length-two Kummer over $H$ as $H_{2,e,v}$, with
$$
          dH_{2,e,v}=-(\tau+\rho)\cup y+\alpha\cup\delta .
$$
On replacing $m_v$ by $m_v+d_v$, let $(n_v,P_v)$ be the variations of the fourth threefold letters. Then $(d_v,0)+\lambda(n_v,P_v)$ is locally Kummer. The $\lambda$ coefficient of its local Hermitian pairing against a length-two lift of $H$, placed in the first slot, gives
$$
 \operatorname{inv}_v\left(
          y\cup n_v+(f\delta+g\varepsilon)^t\cup P_v\right)
    =\operatorname{inv}_v\left(
           (H_{2,e,v}-(\sigma y)+(\alpha\delta))\cup d_v\right).
$$
This is obtained by applying the first digit of the threefold to $d_v e$: the resulting entries are $\sigma d_v,-\alpha d_v,0$. The minus sign in front of $H_{2,e,v}$ on the left-hand pairing before rearranging is from conjugation. The change of $\Psi$ is $((\tau y)-Z_{0,v})\cup d_v$, because the second scalar slot has changed by $\lambda d_v$. Thus the variation of the local expression for (7), using primitive minus local correction, is up to a common overall sign
$$
             \operatorname{inv}_v\big(
      (L+(\rho y)-(\alpha\delta)+Z_{0,v}-H_{2,e,v})\cup d_v\big). \tag{9}
$$
The parenthesized cochain is closed by (3). At nonsplit places compute after restriction and division by two in the compatible signs.

To make (9) zero for all middle changes, impose
$$
 L\equiv H_{2,e,v}-Z_{0,v}-(\rho y)+(\alpha\delta)
                                                    \pmod{E_v^\perp}. \tag{10}
$$
Here it is the **difference** between any one primitive and the indicated local cochain whose cosets are prescribed. The dual Poitou–Tate test on (10) is $J\cap E$, which will be zero below. This prescription can be retained when requiring $dP_*=B_*$. Vary $L_Y,L_Z$ alone to obtain exactness at every split place where $\alpha$ or $y$ is nonzero. The only dual obstruction now consists of an odd class locally proportional to $\alpha$ and an additive class locally proportional to $y$ with the same multiplier, both zero elsewhere. The same two collections of detectors as in §3 exclude them. At a split place where $\alpha=y=0,\ \beta\ne0$, it remains to check $L\cup\beta$. For $\delta=\beta,\ \varepsilon=0$, assume there that $\beta e\in E_v$ and one can use an $H$ lift with $H_{2,e,v}\cup\beta=0$ in local cohomology. Since $Z_{0,v}$ is scalar Kummer, (10) gives the required vanishing. This hypothesis holds at a tame good unramified site and at a rank-one site with nonzero unramified $\tau$ and depth at least three by the unramified second-letter construction of C29/exceptional.md §3. At sites with all three characters zero $B_*$ itself vanishes.

### Scope of (8) and the allowed correction space

The initially proposed $H$ in §1 is **not** automatically a sufficient test. If the only forbidden projection is $f\gamma$, and the two available rows are $H=(y,f(\beta+\gamma))$, $F_\gamma=(h,f\gamma)$, the allowed addition is $H-F_\gamma$. In a nonsingular two-dimensional alternating space it is the test against **that same allowed row** that must vanish. The primitive here controls the test against $H$, which is insufficient for that purpose. A sufficient branch instead uses
$$
                         H=(y,f\beta).                           \tag{11}
$$
Now $H$ is allowed and the required nonzero primary value in (8) is $2\mathcal C_E(\gamma,\beta)$. C15/mixed-charge.md gives a way to tune the extra primary entry independently using a local $Z_{0,v}$ at a private direct site. The auxiliary scalar $\beta$-shift has zero coefficient for (11), and a $\lambda^2 H$ correction to the formal $P_0$ does not change its test against $H$ by alternation. The computation at this point is conditional on the other local changes, reading controls and first configuration. It does not by itself solve the cases where (11) is unavailable.


## 5. Common changes of frame and ordered third-letter ambiguity

Take (11), and measure the local fourth corrections relative to **actual local scalar continuations**, so that (6) uses the local third scalar coefficients. Write $n_v,d_v$ in the notation of middlefour:Pfour. Thus the local correction from the threefold fourth digit relative to its scalar continuation is $y\cup n_v-\beta\cup(d_v)_f$. In these conventions a common change by $1+c\lambda$ on both projections adds $c(\beta,\alpha,y)$ to $(m,Y,Z_0)$, $c m$ to $n_v$, and $c\eta_d$ to $d_v$. The latter changes are those of the *differences* of the fourth letters, so there is no extra contribution from the change of the local scalar continuations. Concretely the lower scalar $f$ letter contributes $c Z_0$ to the next scalar coefficient and the same to the corresponding threefold plane coefficient, leaving only $-c\eta_f$ in the difference. Carries do not enter these formulas if differences of the integral projections are used to define the new letters.

The local $\mathcal Y$ changes by $1+c\lambda$ through the third digit, while $U=\beta+\lambda(m-\kappa)$ with the omitted third digit changes by $c\lambda\beta$. Thus
$$
              \Delta\Psi=-c\, y\cup(m-\kappa)-c^2 y\cup\beta .
$$
Indeed the second input can be written $(1+c\lambda)U-c\lambda^2(m-\kappa)$ and the conjugate multiplier on the first is $1-c\lambda$. The change of (5) itself is $c\sum L_i\cup t_i$. Combining these with **minus** the change of the local correction gives
$$
                  c B_*+c^2 y\cup\beta,
$$
which has zero invariant by $dP_*=B_*$ and scalar duality. Equation (10) also persists, since the shift of $Z_0$ by $c y$ is the shift of $H_{2,e,v}$ when adding the multiple of the first class to the local lift. The same comparison is valid after restriction at a nonsplit place using simultaneous compatible identifications.

At a split place with $\alpha=0$, the extra freedom in the scalar $Z_0$ gauges is an arbitrary multiple of $y$. We use $Y=0$ when $y\ne0$ there, in particular at the chosen exceptional site. Consequently the common operation just described realizes this change without changing $Y$ or $W$. A further change of $W$ by a multiple of $\tau$ from the ordered first division can be made using the corresponding local scalar and threefold divided $g$-kernel points at the last two letters. The second middle and $f$ letters on the latter are $b,\beta$ up to the common signs of the torsion point by middleprobe:digits and aone:action. Thus the fourth correction against (11) has zero invariant because $y\cup b$ and $\beta\cup\beta$ vanish locally. There is no alteration of $m,Y,Z_0$. Arbitrary remaining changes of the fourth continuations pair trivially by local Kummer orthogonality because $H$ itself is in the first condition. This handles the local changes without asserting a lift of $\beta$ by genuine scalar points.


## 6. First graph for the aligned branch $H=(y,f\beta)$

Here is a simultaneous absolute first-space construction for the branch of §§4–5, including the modification that $y\in G$. Write $\mathscr H$ for the relaxed additive subspace, $J=\mathscr H^\perp$, and $\mathscr Y=\mathscr H\cap E^\perp$, to avoid confusing $H$ with the relaxed image or $Y$ with the middle tests. All local notation $D,E,P,T,G,\Xi,\Pi$ is as in result.md §§1–2,7. Use the sign, realization and private supports of that argument. Require $d_E=1,d_B=0$. Make the following assumptions.
* On all ordinary summands $FD\subset\Pi,\ \Xi\subset FD$, and $gD$ is pure except at the chosen split rank-one copies. At these copies $\alpha=\rho=\tau=0,\ \beta\ne0,\ C(f\beta)=y$ with $Y=W=0$ as in §1. At every place $H=(y,f\beta)$ and $u_*=(\beta,fy)$ are locally admissible in the designated grades. At tame coupled places both statements follow when $b(I)=-r t$ in the notation of result.md §4. At deep wild places with $\alpha$ ramified use $\beta,y$ in the unramified line in compatible coordinates. This puts both entries on the two inner axes. Require $\alpha,\beta$ to kill $G$, as follows from $t_f,u_*$.
* At one additional summand use a raw $g$-donor with $L=eE\oplus fD\oplus gD'$, $D'\subset D$ of codimension one, and zero $\alpha,\beta,y$. The line-split unit donor of C15/donor.md or C18/unit.md supplies this in the indicated external-$g$ case. At the donor use $\gamma\in D\setminus D'$. In particular $g\gamma$ is excluded before any middle test. Use zero comparison over the mark here. The ordered $\alpha$ controls the $g$-digit, and the formal $f\gamma$-shift is locally allowed.
* Use at least one active split exceptional copy, and paired coupled copies with opposite $\gamma=\pm\alpha$. Keep $\gamma=0$ at the exceptional copies. Use supplementary direct coordinates for an independent $E$-reading of $\gamma$. As in result.md §2, these can use two opposite entries at identical sites. Any other necessary annihilations of $\gamma$ by $\rho,b$ at the raw donor can equally be paid by fresh direct entries of $\gamma$ with independent values of $b_j/\rho_j$: their two coefficient rows on $D_j$ have rank two. The charges of the opposite pair are zero. On the direct coordinates used here $\tau$ kills all such entries and $y=0$, and the eventual $h$ has zero entry there. Choose $y$ also nonzero at a separate pivot with $\rho=b=0,\ \tau$ ramified, $y$ a multiple of $\tau$ and $\alpha=\beta=\gamma=0$; this is admissible because the middle line there is $\tau$. At further good sites use ordinary unramified comparisons as appropriate.
* The four vectors $[\sigma],[y],C(f\gamma),C(g\beta)$ in $G/E$ are independent. The first, second and fourth are independent by $C(f\beta)=[y]$ and C29/independence.md, with the fourth nonzero at the exceptional site. The difference on the opposite coupled copies detects only the third, since the $f\alpha$ cost is nonzero. The rank of $f\tau,fy,gy$ on $P$ is three. In fact the fourth reading $g\tau$ vanishes by torsion. At the ordinary places outside the exceptional ones $gy$ has zero reading. On those places the first two are independent whenever the split comparison places in C29/independence.md give the displayed rank of their costs. To see this, a vanishing $f$-combination on $P$ is a pure opposite plane row by duality, hence a pure local row in the split comparisons. Since $\tau=\sigma$ at the coupled places, and at the original wild comparison with $\rho=0$, the same contradiction as in C29/independence.md applies. More directly, at coupled places the ratios $y/\tau=-r$ show rank two if the slopes vary. For just one slope $r$, that proof gives $r\ne0$ and $\alpha$ ramified at three. There $y\in U$ gives a pure $fy$, while $f\tau$ impure in the opposite grade follows by subtracting $t_f$ and using the failure of pure $e\alpha$ on the two inner axes. Finally $gy$ reads nontrivially at the exceptional summand whereas $g\tau$ is zero there. The pure opposite row $u_*$ implies that $\beta$ kills the image of the joint kernel $P_0$ in $T/G$.
* Use enough supplementary direct sites, with $\tau$ ramified, $\rho\ne0$ unramified and $y=0$, as in result.md §2. In this branch $b$ is independent of $\rho$: the adjusted $\beta$ is unramified at three and must ramify at some tame place, where $b(I)=-rt\ne0$ but $\rho=0$. Reserve separate sites with $h=0,\sigma$ for C15/mixed-charge.md. Reserve also an opposite pair of normalized private additive coordinates $\mu$ as in result.md §2, killing $T$. Require the primitive difference there as in C15/mixed-charge.md §4.

Then the target groups, **without any additional private pairs**, are
$$
 \begin{split}
         A_E&=\langle\alpha,\beta,\gamma\rangle,\qquad
         B_E=\langle\tau,y\rangle,\\
         B_P&=\langle t_e,G_\alpha,H=(y,f\beta),F_\gamma=(h,f\gamma)\rangle,\\
         A_P&=\langle t_f,t_g,u_*=(\beta,fy),(\mu,0)\rangle .
 \end{split}                                                      \tag{12}
$$
Moreover $J\cap E=0$, as required in (10), and $\mathscr Y\cap A_E=\langle\alpha,\beta\rangle$.

**Proof.** The $h$-row is prescribed as a representative of $C(f\gamma)$, with coefficients on fresh supplementary sites as in ordered-graphs.md §4 independent modulo $\sigma,\rho,b,y$. On the coupled copies use the signed local multiple of $\sigma$ realizing the required cost, and at the donor take $h=0$. Thus $h$ annihilates $\gamma$. The corresponding annihilations by $\tau,\rho,b,y$ were arranged above. Let $w=\dim(U/D)$ and $p=\dim P$. The old dimension formula gives $\dim E=w-p$ since the raw defect is one. Hence $\dim\mathscr H=w+1,\ \dim\mathscr Y=p+1$ for the desired $J\cap E=0$.

The map $V=\Pi\cap F\mathscr H\to P_0$ is onto for every section with the indicated scalar groups. Indeed choose lifts in $F\mathscr H$ of the $P_0$ input, and add the unique multiple of $g\gamma$ clearing the one plane deficit at the donor. The kernel of this map has basis $f\alpha,g\alpha,f\beta,g\beta,f\gamma$. Since $\Xi\subset FD$, the map $P_0\to T/G$ is injective. Prescribe the following basis on $\mathscr Y$:
1. $\alpha,\beta$,
2. $p-3$ duals on $P_0$ killing $G$,
3. a test on $G/E$ killing $[\sigma],[y],C(f\gamma)$ and reading one on $C(g\beta)$,
4. the private $\mu$ killing $T$.

As in result.md §2 the new tests obtain distinct private input coordinates modulo $D$. Their restrictions kill $y$ because $y\in G$ and they were so prescribed. They kill $h,\sigma$ for the same reason. The remaining $\tau,b$ constraints are paid by the two direct-coordinate rows of that construction. This gives the required $p+1$ tests.

Complete the graph on $W^0=\ker(\tau,y\mid U/D)$ as in result.md §2 imposing the three independent supplementary constraints $\sigma,h,b$, besides $\tau,y$ imposed on its domain. The only place in that argument using $y\notin T$ was independence of the old readings modulo $y$. Here this follows from independence of $[\sigma],[y],[h]$ modulo $E$. Explicitly a relation of $E_o,\sigma_o,h_o$ on the old domain restricted by $y_o=0$ would say a combination of $E_o,\sigma_o,h_o$ is a multiple of $y_o$, hence is zero. Adding the $b$-constraint and the total $\tau$-constraint preserves surjectivity by the independent new rows $1,b_j/\rho_j$. Complete first the old $D$-entries on spare inputs to cover the outstanding image of $D_o$, then use supplementary $A_j=D_j$ entries to impose $\sigma,h,b$, and complete $\mathscr H/\mathscr Y\to E^*$ isomorphically with the unused entries exactly as there. The independent private $E$-reading of $\gamma$ permits this completion with its prescribed entries. In particular $J\cap E=0$.

The duals on $P_0$ exclude all nonzero projected inputs. On the kernel of $V\to P_0$, the only excluded direction is $g\beta$ by item 3. Each of the four remaining directions has its specified lift, unique since $J\cap E=0$. The four listed opposite rows belong to the opposite first condition and are independent, giving equality by $d_B=0$. Thus (12) follows. Realize the graph simultaneously by the Grassmann step as in result.md §2. The old $y,\gamma,h,\mu$ here refer initially to assigned local vectors, then to the resulting global characters. At the switching sites the direct three lines coincide, so their admissions are unaffected. The additional primitive condition over the private $\mu$ is that of C15/mixed-charge.md. The ordering and higher adjustments are separate from this subspace argument.

This branch requires the aligned local memberships in the first bullet, as well as a raw $g$-donor. In particular the tame condition $b(I)=-rt$ is not proved by the existence of the original marked comparison. The graph should not be used to infer it.
