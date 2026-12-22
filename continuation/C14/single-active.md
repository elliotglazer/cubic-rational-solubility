# One active place and a mixed fourth comparison with ordered odd point

This supplements [mixed-four.md](mixed-four.md) and [ordinary.md](ordinary.md). Use the compatible signed conventions there and the global cochain conventions of paper/aone.tex. The hypothesis on the prime theorem here is the paper's theorem for a cubic norm plane, with its hypotheses on the ordered point and the two terminal Frobenii. The paired degree-nine prime-value hypothesis is not used here. The three-primary finiteness and other local inputs are still separate assumptions.

## 1. A proposed first system

Write $D,E,\Pi,\Xi,P,T,G,C$ as in result.md §2. Use the ordered rational model with adjusted frame in which $\beta$ is unramified at three. Assume that at **every** split tame coupled summand,
$$
                    b(I)=0,\qquad y=r\tau,\quad \beta=r\alpha.
$$
Here $\rho=0$. Use the ordinary choices away from one active place, with $gD$ pure and with
$$
                 (y,-f\beta)\in L_B,\qquad gy\in L_A.
$$
In particular $C(f\beta)=-[y]$ on the ordinary summands. This means taking $y=0$ on direct supplementary sites where $\rho\ne0$ and using extra sites with $\rho=b=0$ and ramified $\tau$ for $y=\tau$. At a split place with $\alpha=0,\beta\ne0$ and normalized rank-one unipotent inertia, other than the designated one, one can take $\tau$ nonzero unramified and $y=0$, as in C29/toric-lifts.md. Pure scalar first rows suffice there. Assume the ordinary local compatibility conditions at three, including the asserted $H$ membership below. On the original ramified wild summands one can use $y=0$ when supplied by the local comparison and $\beta\in U_{\rm nr}$. The required $f\beta$ is then pure on the inner axes. All these are first and marked-comparison hypotheses. The old fourth invariant for $\beta$ is unnecessary.

At a **single** active split tame rank-one place use $\alpha=\rho=\tau=y=0$, $\beta\ne0$ unramified and the unramified lift of C29/toric-lifts.md, with $Y$ determined there, $Z=W=0$ at first. Write $k=z_f/z_g$ for the ratio in the reduced isotropic line, so $k=\pm1$. Its first space has the two unramified rows in $z^\perp$ and ramified row $z$, all three entries of $z$ nonzero. Thus $E=0$ and
$$
 C(f\beta)=k C(g\beta)\ne0,\qquad
 H=(y,-f\beta+k g\beta)
$$
is unramified and admits an unramified lift in every length there. Indeed one lifts $-f+k g$ integrally to the inertia-fixed plane, with the $g$-coefficient adjusted by the unit ratio of the two metric coefficients and of the conjugate $z$-entries. The other sites give the same $H$ by the preceding assumptions. Everywhere
$$
                C(f\beta)=-[y]+k C(g\beta).                    \tag{1}
$$
The single nonzero $C(g\beta)$ costs precisely one middle reading, and the local $W$ ambiguity will only enter this reading.

Use the global groups
$$
\begin{array}{ll}
 A_E=\langle\alpha,\beta,\gamma\rangle,& B_E=\langle\tau,y\rangle,\\
 B_P=\langle t_e,G_\alpha,H,G_\gamma\rangle,&
 A_P=\langle t_f,t_g,v=(0,gy),M\rangle,\qquad G_a=(0,ga).
\end{array}                                                     \tag{2}
$$
Here $\gamma$ is chosen as in ordinary.md on the opposite paired coupled sites and the separate direct pairs, zero at the active site. The group $\mathcal U$ of additive middle tests intersects $A_E$ in $\langle\alpha,\beta\rangle$. Use the usual local conditions for $G_\gamma$, with a second lift of the form
$$
           (\lambda k_\gamma,g(\gamma+\lambda Y_\gamma)).
$$
For the calculation in §§2–4 suppose $k_\gamma\in E^\perp$ and $k_\gamma\cup y$ locally trivial. They hold at coupled sites by cyclicity, at the direct detection sites if $b=0$ there, and at the graph switches by the ordinary divided torsion trial. For $b=t\rho\ne0$ on the direct sites one needs the additional middle readings of C15/positive.md §6. See the separate qualifications below.

The use of $H$ here differs from the earlier ordered-$\alpha$ attempt with $F_\gamma$. The scalar point over the **odd** character $y$ is ordered. Choose scalar primaries $(\alpha,\beta)=(\alpha,\gamma)=0$, $(\beta,\gamma)\ne0$. Then $\alpha$ is genuine by scalar-audit.md §1, and $Z$ is the actual second letter above $y$. The primary of $H,G_\gamma$ is $k$ times the scalar primary of $\beta,\gamma$ in compatible orientations. Indeed use the scalar second trial on $g\gamma$, zero global middle, and the indicated local trials. The extra middle cost pairs only with $y$, and has zero total. Thus **both** required final tests are to vanish. There will be no further allowance for either forbidden plane shift.

## 2. Solving the last middle after the actual $W$ is known

Use the aone:gauge choices for $Y$ at all old places as in aone:criterion, including the active place. At that place $\alpha=0$ so when $y=0$ that proof tests every required coset. It fixes $Y$ and leaves the unramified scalar first difference $D_v=W_{\rm actual}-W_{\rm target}$. Elsewhere the same difference lies in the scalar first condition $D$.

Take the middle gauges of aone:criterion except for one test $\theta$ detecting $C(g\beta)$. Choose all other tests annihilating $C(g\beta)$. In particular each of them pairs trivially with the active $\beta$ since the active $C(g\beta)$ is a unit multiple of that unramified line. The required local vanishing at the other places with $\alpha=y=0$ is the ordinary one. Thus all the gauges except $\theta$ are available, using the auxiliary control for the $\beta$ gauge. The $\alpha$ test is automatic by torsion. The global middle equation is unchanged.

On the threefold alone add $c\lambda^2 f\beta$ for an as yet unspecified $c$. At the old sites the required change of last middle is then
$$
             \Delta m_v=-c y_v+d_v,\qquad
       d_v\in \widetilde E_v:=
       \begin{cases}
          E_v,&v\ne v_*,\\
          \langle\beta_{v_*}\rangle,&v=v_* .
       \end{cases}                                               \tag{3}
$$
At $v_*$ the exact value is $C(fc\beta-gD_v)$. This is the active place. Equation (1) shows that the effect of $c$ on the omitted test is a unit, and all other tests see zero since $y$ is global and in the odd annihilator. The unknown $D_v$ only affects that same test. Therefore choose **one** value of $c$ after the scalar points have been supplied. This solves all last middle tests by Poitou–Tate, without using a value of the $\theta\cup\beta$ primitive at a terminal Frobenius. The change of plane on recombination is precisely the residual bottom coboundary from scalar-audit.md §2. This is a statement about the specified cohomology class, and does not require a genuine point over $\beta$.

The extra $c$ poses a separate problem for the fourth tests. The following calculation proves that it costs zero. We distinguish lower scalar letters, where only the ordered $Z$ is genuine, from the auxiliary formal scalar $\mathcal Y_c$ used to evaluate the test.

## 3. The local variation in the mixed test

Use [mixed-four.md](mixed-four.md), equations (1)–(10), with
$$
              \delta=-\beta,\qquad \varepsilon=k\beta.
$$
Thus the scalar term in (7) is zero even for a formal $Z_0$. Choose $L$ according to (10) with $\widetilde E$ in place of $E$, with the original assigned $Z$. This is possible whenever the first groups (2) hold, since $J\cap E=0$ and $C(g\beta)$ is detected by $\theta$. At the active place it says simply that $L$ is unramified. The remaining choices of $L_Y,L_Z$ impose local exactness of $B_*$ as in that note. At the active place $L\cup\beta$ has zero invariant. At a split site with $\alpha=y=0$, $\beta\ne0$ away from it, require $e\beta\in E$ and the existence of a length-two lift over $e\beta$ with zero second plane. Pairing with a lift of $H$ gives the required zero of $H_{2,e}\cup\beta$ since $y=0$. This holds at ordinary good unramified sites and in the internal-$g$ wild comparison of C29/border.md §8.

We use local Kummers through two letters and evaluate after restriction to the sign field. Denote the common first action digit of the threefold by
$$
 N_1=\begin{pmatrix}\sigma&-\alpha&0\\-\alpha&\tau&0\\0&0&\tau\end{pmatrix},
                       \qquad \sigma=\tau+\rho.
$$
Let $H_2$ be the coefficient in a local continuation $H+\lambda H_2$. In addition to the ordinary local inputs assume the following property. For the actual allowed changes $u\in D$ off the active place one has a continuation over $gu$ whose plane is $g(u+\lambda Y_u)$, for $Y_u$ a scalar second letter, with middle cost pairing trivially with $y$. This is needed only for the fourth comparison. At $y=0$ it suffices instead that the second plane difference from scalar pairs trivially with $-f\beta+kg\beta$. On a coupled place the property follows from the divided $g$ torsion corrected by the $f$ first row, the remaining middle cost being ramified as is $y$. At direct new sites with nonzero $y$, $b=\alpha=\beta=\rho=0$, the same torsion calculation applies. At sites with $H=0$ the condition is empty. At the active place use unramified continuations over the entire unramified row $z^\perp$.

First compare the local paired choices using
$$
             \mathcal Y_c=y+\lambda(Z+c\beta)
$$
as a formal scalar. This is permitted globally since $\beta$ is a character in the scalar first group. For evaluating local fourth terms use its actual local continuation obtained by adding $c\lambda(\beta+\lambda Y_{\beta,v})$ to the assigned scalar order, where $Y_{\beta,v}$ is a local scalar second letter. The scalar through three above $\alpha$ changes only at its third letter by $D_v$; take any scalar continuation there. Drop the local subscript in the next formulas.

The new threefold through three differs by the last row
$$
 X=(d-c y,fc\beta-gD)=-c H+(d,0)+g(ck\beta-D).
$$
Away from the active place the right-hand terms are separate local first Kummers by (3). At the active place only their sum need be Kummer. It is unramified in $z^\perp$. The $d$-variation away from that place costs zero by (9)–(10) of mixed-four.md. Cross terms $c\beta\cup d$ have zero invariant by $\beta\in E^\perp$ and by the enlarged condition at the active site. There, $H,\beta,d,D,L,Y_\beta$ and the changes of the actual fourth continuations can all be taken unramified. The contribution of $d$ has invariant zero. For $ck\beta-D$ use the two-letter comparison just specified with scalar second $ckY_\beta-Y_D$; changing that second by another scalar first class does not affect the pairings with $\beta$. At the active place the same calculation of invariants is valid by unramifiedness even though the terms of the decomposition are not separately local Kummers.

Write $\ell$ for the local fourth correction in mixed-four.md §5, with the scalar fourth plane subtracted. Modulo local coboundaries and terms of zero invariant, after dropping the $d$-variation the change is
$$
           \Delta\ell=-c H^t\cup H_2+2c\beta\cup Y_\beta .          \tag{4}
$$
Indeed the $g$ scalar correction from the $D$ shift cancels $Y_D$ and leaves $ckY_\beta$. The $f$ scalar correction from the formal $\mathcal Y_c$ is $-cY_\beta$, paired against $-\beta$. The first term is the actual continuation of $-cH$. This derivation can equivalently use a single lift of $X$ and the length-two local Hermitian identity for its pairing with $H$.

For clarity, the latter identity gives exactly the same variation without invoking a separate continuation of the displayed $g$ term. Write $X_2$ for its full second coefficient. In invariants
$$
 H\cup X_2=(H_2-N_1 H)\cup X .
$$
Here $(N_1H)(s)=N_1(s)H(s)$. Applying the self version to $-cH$ gives the first term of (4). On $d e$ it gives (9). On $g(ck\beta-D)$ it suffices that $H_{2,g}-kY_\beta$ pair trivially with $D$. This latter cochain is a character since the $g$ row of $N_1$ is scalar. Its orthogonality also follows by pairing the $g$ comparison in the previous paragraph with $H$. At the active site, $H_{2,g}$ and $Y_\beta$ can both be chosen unramified and $D$ is unramified. This gives a weaker sufficient hypothesis for the same computation.

Use $M=m-\kappa$ as in mixed-four.md. The variation of $Q_*$ of (4) there is $c(-L\cup y+L_Z\cup\beta)$, still dropping $d$. The variation of its scalar exchange term $\Psi$ is
$$
  c\{- (\tau\beta)\cup\beta-\beta\cup M+Y_\beta\cup\beta
                      -(\tau y)\cup y+ Z\cup y\}
                   +c^2\beta\cup y .
$$
Indeed the two inputs of the Hermitian cup change by $c\lambda\beta+c\lambda^2Y_\beta$ and $-c\lambda y$. The last cup has zero invariant by scalar isotropy. At a place with nonzero $d$, include the extra terms from (9), and the cross term just noted.

For a local two-letter lift $h+\lambda h_2$ with symmetric first action $N$, the coefficient of the self-pairing gives
$$
 h\cup h_2\equiv -(N h)\cup h+\sum_{ij} N_{ij}\cup(h_i h_j)
$$
in the expressions for local invariants. This follows on adding the coboundary of the pointwise product $h^t h_2$, since $d h_2=-N\cup h$ and $2^{-1}=-1$. More explicitly the discarded expression is a multiple of the closed local self-pairing of zero invariant plus a coboundary. Use this rule on $H$ and on $\beta$ with scalar digit $\tau$. In the difference $H\cup H_2-2\beta\cup Y_\beta$ this leaves
$$
           -(\sigma y+\alpha\beta)\cup y-(\alpha y)\cup\beta
                      +\sigma\cup y^2+2\alpha\cup(\beta y).
$$
Use also $Y_\beta\cup\beta\equiv\beta\cup Y_\beta+(\tau\beta)\cup\beta$ from the scalar self-pairing. Combining these identities, the variation of the primitive minus local correction is $c$ times
$$
\begin{split}
 &\beta\cup(M-Y_\beta)+R,\\
 R={}&(-L-\rho y-\alpha\beta-Z)\cup y+
              (L_Z-\alpha y)\cup\beta+\sigma\cup y^2+2\alpha\cup(\beta y).
\end{split}                                                      \tag{5}
$$
The second line is a **global closed two-cochain** on the terminal twist, using the genuine ordered $Z$. In fact the differentials of its first two factors in parentheses are $\sigma\cup y+\alpha\cup\beta$ and $\alpha\cup y$. The last two terms cancel their contributions since $1+2=0$. All elementary factors there vanish at the new terminal places except possibly $\sigma$. Thus its sum is zero by reciprocity. The first term of (5) also has zero sum: use the final global second trial $m_{\rm actual}-\kappa$ over $\beta$, whose primary against $\beta$ is zero by alternation. It differs from $M$ by $-c y+d$ up to the matched frames, both orthogonal to $\beta$. At the new places $\beta=0$. This argument does not assume an earlier prescribed global $m$.

The common changes of frame used before (3) are those of mixed-four.md §5. The calculation there leaves $c' B_*+(c')^2 y\cup\beta$ also with $\delta=-\beta,\varepsilon=k\beta$, since the extra contributions are exactly $c'(\delta\cup\eta_f+\varepsilon\cup\eta_g)$ from the two plane corrections. Condition (10) persists. Thus (5) proves that **the unknown correcting coefficient has zero effect on this fourth test**.

## 4. The $G_\gamma$ test

The global fourth difference on $g$ is unchanged by the formal $f$-adjustment, since the first $g$ row is scalar. The local change is obtained by pairing the second letter of $X$ with $g\gamma$, adding back the scalar shift $Y_D$. The two-letter isotropy rule used above gives
$$
 \operatorname{inv}\{\gamma\cup(X_{2,g}+Y_D)\}
   =\operatorname{inv}\{ k_\gamma\cup(d-c y)
        -(Y_\gamma-(\tau\gamma))\cup D+\gamma\cup Y_D\}.
$$
The last two terms cancel by scalar two-letter isotropy. The remaining terms vanish by the stated $k_\gamma$ hypothesis and the active $\gamma=0$. In the weakened dependent case $k_\gamma+t\gamma\in E^\perp$ the only remaining change is a unit times $t\sum\operatorname{inv}(\gamma\cup\Delta m)$, as in C15/positive.md §6. The correction by $-c y$ does not affect this total. Thus the auxiliary $\gamma$ control there, whenever available, works unchanged.

The argument so far is conditional on (2), the local membership and second-letter conditions, realizability of the old mixed fourth sum at zero using terminal readings, and a nonsingular primary on $v,M$. With these assumptions and the appropriate $\gamma$ test the finite argument of C15/g-defect.md §4 or C18/ordinary.md §5 gives genuine $P_3$. In detail the opposite first radical vanishes modulo torsion, hence $D_B[3]=K_B$ is even dimensional. Its rank-two primary and at most three first directions make it exactly two dimensional and nonsingular. This kills both full three-primary groups under $\lambda$ and leaves no component of $P_3$ after the two vanishing tests. Its actual scalar lifts and the residual coboundary of §2 then suffice.


## 5. The simultaneous graph for (2)

Here are details with a spare rank-one place when the ordinary $g$-axis is everywhere pure, and a variant with one raw missing $g$-dimension. They use the following additional inputs.

* The global indices are $d_E=1,d_B=0$. Besides the torsion conditions, assume the full scalar plane $FD\subset\Pi$, $\Xi\subset FD$, and no plane defect, except for the separate variant below. The $gD$ directions are pure except at the single active place, denoted $v_*$, and the adjustment sites explicitly indicated. The two readings of $f\tau,fy$ on $P$ have rank two. The readings $g\tau,gy$ vanish by purity. We have $\alpha,\beta$ annihilating $G$, and $\sigma,y$ independent modulo $E$. Over the adjusted frame and with $y=r\tau$ these ranks follow as in ordinary.md §2 and C29/independence.md. In detail two slopes suffice on the tame coupled inputs. With one slope $r\ne0$ the wild input requires nonzero $f\tau$ and $\sigma$ readings with $fy,[y]$ zero. This follows from the impurity on the two inner axes in the ramified-$\alpha$ comparison used there.
* The usual private supplementary coordinates of result.md §2 are available with $\rho\ne0$ unramified and $\tau$ ramified. Set $y=0$ there. When $b,\rho$ are independent, use the two independent coefficient types for completing the graph. In the opposite case keep the single constraint. Use good $y$-detection pivots with $b=\rho=0$. Globalize $\gamma$ by the opposite coupled copies and direct pair of ordinary.md §4, using sufficiently many candidates for the finitely many linear tests. In particular $C(f\gamma)$ is independent modulo $[\sigma],[y],C(g\beta)$ and any fixed costs with equal values on identical copies. For $G_\gamma$ require the local $g\gamma$ membership. The chosen $\gamma$ vanishes at $v_*$ and all extra donor sites.
* In the first variant take **one further** split rank-one site $v_0$ with $\alpha=\beta=\tau=\rho=0$. One may take an unramified extension of degree nine at the same original tame rational prime to kill $\beta$ while preserving the isotropic direction and the rank-one inertia. Use $y=Y=W=0$, a nonzero unramified $Z$ and $m=C(f Z)$ in the unramified middle. Indeed $e m+fZ\in z^\perp$, so the required third comparison over zero is $\lambda^2$ times an unramified first Kummer. This uses the ordered point on $y$ to prescribe $Z$ at this site. The second middle cost of the $v$ trial there is $h_0=C(gZ)\ne0$, supported just at this site, in $G/E$. Off $v_0$ take $h_0=0$.
* On the remaining sites take a matched second trial on $gy$ with plane $g(y+\lambda Z)$, and let $k_y$ be the required odd middle modulo $E$, using zero at $v_*,v_0$ for this notation. At $v_*$, $Z=0$ so this is valid. Assume $k_y\in G/E$, with identical values on the opposed pairs supporting $\gamma$ and zero on the direct $\gamma$-detection sites. On the coupled sites $k_y=r^2\tau$, and on the zero or divided torsion inputs elsewhere it can be zero. The effective total cost of this trial is $k_y+h_0$. If $k_y$ is independent modulo $[\sigma],[y]$, include a global odd row $\nu$ lifting it as in scalar-audit.md §4, with independent private entries $c_j\sigma_j$ on fresh sites disjoint from $\gamma$. Otherwise its representative is already in the span of $\sigma,y$, or one may arrange a correction by $f\delta_1$, $\delta_1\in\langle\alpha,\beta\rangle$, when its use in the higher comparison is separately justified. The new row $\nu$, if present, is fixed **before** selecting $\gamma$ as in ordinary.md. At graph switch sites new $y,\nu$ entries can be on the common scalar line and their costs vanish modulo $E$.

Write $p=\dim P,\ w=\dim(U/D),\ \mathscr H$ for the additive image and $J=\mathscr H^\perp$, $\mathscr Y=\mathscr H\cap E^\perp$. As in result.md §2, the image of $\mathscr H$ in $U/D$ is $W^0=\ker(\tau,y)$, and $\mathscr H\cap D=R=\langle\alpha,\beta,\gamma\rangle$. Thus $\dim\mathscr H=w+1$, and the threefold count gives $\dim E=w-1-p$. Take $J\cap E=0$, requiring $\dim\mathscr Y=p+2$. The common kernel $P_0$ of the two nontrivial plane readings has dimension $p-2$ and maps injectively to $T/G$. The additive $\beta$ is nonzero on its image because the input supported at $v_*$ is in $P_0$ and its ramified middle pairs nontrivially with the unramified $\beta$. The same argument uses $\beta$ alone and does not require a non-affine slope assumption.

Take the following basis of $\mathscr Y$.
1. The two rows $\alpha,\beta$.
2. Further $p-3$ duals of the $P_0$ input on $T/G$, completing $\beta$ and all killing $G$.
3. On $G/E$, three tests $\theta,\theta_\gamma,\mu$ dual to $C(g\beta),C(f\gamma),h_0$, killing $[\sigma],[y]$ and the ordinary $k_y$.

This is possible by the independent active readings at $v_*,v_0$, the opposite coupled pair, and the preceding hypotheses. The sum of the counts is $p+2$. Give the new tests separate private coordinates modulo $D$, paying the constraints $\tau,b$ by the two supplementary types if necessary. The tests already kill $\sigma,y,\nu$ because the supplementary components kill $E$. Complete the section as in result.md §2 and mixed-four.md §6, imposing $\sigma,\nu,b$ where independent. To spell out the modification for $y\in G$, surjectivity of the old $E_o,\sigma_o,\nu_o$ readings modulo $y_o=0$ follows from independence of $[\sigma_o],[y_o],[\nu_o]$ modulo $E_o$, dropping $\nu_o$ if dependent. The total $\tau$-constraint and $b$-constraint use the independent supplementary coefficient rows $1,b_j/\rho_j$. The specified $\gamma$ has its own independent $E$-reading by opposite private entries. As in scalar-audit.md §4 the later globalization sites do not increase the rank of the old $D$ image on this list of readings. Thus the coordinate completion and Grassmann step apply on the one common twist.

The $\beta$ and further duals rule out every nonzero $P_0$-input of a $B_P$ row. Among $FR$ only $f\gamma$ and one direction from $f\beta,g\beta$ are excluded, by (1). Hence the exact $B_P$ is (2). For $\mu$, initially the functional on actual costs of $\Pi\cap F\mathscr H$ need not vanish. It is zero on $FR$, so is a functional on $P_0$, by the full projection of the chosen section. Subtract the required combination of $\beta$ and the $p-3$ further duals. The resulting $\mu$ has unchanged $G$-readings and now gives a row $M=(\mu,\omega)$ of $A_P$. Indeed $-\mu C$ vanishes on $\Pi\cap F\mathscr H$ and therefore extends to a functional represented by $\omega\in FJ$ on $\Pi$. This is the argument of C18/ordinary.md §2. The dimension count gives exactly the four listed $A_P$ rows. The primary of $v,M$ is a unit because the global scalar two-letter trial over $y$ on $g$, with zero middle, differs from a local Kummer by precisely the middle cost $k_y+h_0$, and $\mu$ has value one on it. This uses the ordered $Z$.

### Variant with missing $f$-coordinates

One may use the full $f$-axis correction in ordinary.md §§3,5. Take disjoint coupled differences to hit the missing dimensions in addition to any injections on original pure defects. Keep the donor section value zero on the two active inputs. In the preceding count replace $P_0$ by $K_0=\ker D_M$, $p$ by $p-z$ in the numbers of further duals and middle tests. Indeed $\dim E=w-1-p+z$, and the kernel still contains the $\beta$-witness. The same factorization of the $\mu$-test now uses $K_0$. At the donor require zero $\alpha,\beta,\gamma$; all $f$ adjustments used in §2 are then zero. Where an original $f$-plane discrepancy is retained require the local comparison and membership hypotheses above.

### Variant with a single missing $g$-coordinate

Use the single raw donor of ordered-graphs.md §1 with $gD'_v\subset gD_v$ of codimension one, $fD_v$ full, $\alpha=\beta=\gamma=y=Y=W=0$ and $Z=z_*$ detecting the missing direction. **Omit** $v_0$, so the only projecting input with nonzero $g$-component is the active $v_*$. The donor $D_v$-section of that input is prescribed zero. Then $D_M=0$ on all $P_0$. The dimension $\dim E=w-p$ requires $p+1$ middle tests. Use exactly the same list except omit $\mu$. The row $M$ is instead $g\xi$ as in ordered-graphs.md §1. Here choose the extension $\xi$ also zero on the active scalar complement. Indeed that complement itself is in $W^0$, and its section has donor value zero, so the extension by zero over $\mathscr H$ gives this. Thus $g\xi$ annihilates the full threefold projection, including $v_*$. Its independent auxiliary value can be ensured by one further fresh prescribed section as there. The new opposite row gives the same primary against $v$ by the nonzero $\xi(z_*)$, since middle costs have no contribution. This proves the required first ranks also with the raw $g$-donor.

### Remaining work for either adjustment

At the second active site the unknown $W$ pairs only with the $h_0$-test on the old $G$-coordinates. At the raw donor it must be fitted into $D'_v$. Both are paid after the scalar letters are known by a multiple of the genuine shift $\lambda g(y+\lambda Z)$. This uses $Z\ne0$ modulo the indicated missing line, $y=0$ there, and the vanishing of all other middle-test readings of $k_y$ ensured above. In the second active case omit the $\mu$ gauge also, since this shift pays that test. Its cost is zero on all other tests. In the raw donor case replace $W$ modulo $D'_v$ and allow its remaining undetermined component in $D'_v$. At all ordinary places the $k_y$ term is paid by the representative $\nu$ or the indicated correction. The graph alone does not guarantee preservation of the $H$ and $G_\gamma$ fourth targets under this later shift. A zero contribution $N_H$ and the ordinary $N_\gamma$ are needed, using the same effective $\nu$ before and after the terminal switch. The candidate selection in ordinary.md covers the linear $N_\gamma$. The control of $N_H$ and the final terminal controls are separate.


## 6. Joint order and the conditional rank-two conclusion

The two complementary inputs are now [C29/mixed-control.md](../C29/mixed-control.md) for the change $\mathcal N_H$ under the deliberate $\lambda gy$ adjustment, and [C15/ordered-y.md](../C15/ordered-y.md) for the two lower terminal totals and the free triple commutator. The following order uses those arguments without identifying their differently named primitives.

1. In the adjusted coordinates assume $b(I)=0$ at every coupled site. If $b=t\rho\ne0$, make the signed shear of C15/paired-delta.md §§6–7 first, before choosing the initial scalar and supplementary sites. On coupled or original ramified wild places $\rho=0$, this translates $H$ by a sum of torsion and the marked $G_\alpha$ row. The new $y$ and new $\beta$ differ by the same multiple of $\tau,\alpha$, respectively, preserving the two ranks. The pure two-letter $gD$ comparison in the old frame at three acquires middle proportional to the scalar input, annihilated by the new $y$ by duality. The $y$ trial there may acquire an odd middle proportional to the new $y$, still in $G$. At the active site the first choices are unchanged. At supplementary zero-line sites take the comparisons from scratch in the new frame. Require the local marked and higher hypotheses of §§1–5 in the resulting frame, where now $b=0$ or $b,\rho$ are independent.
2. For the first graph use §5 with the appropriate adjustment according to the degree schedule. For an external-$g$ unit place use the one raw missing dimension. In the other cases of ordinary.md §3 use $v_0$, retaining the $f$-plane section when indicated. The additional $v_0$ consumes one degree-nine summand above a split tame prime. In the supplementary degree schedule take also a degree-nine unramified copy with nonzero ramified scalar and split lines; the two split copies contribute zero adjusted excess. They can replace an even multiple of the odd local filler degree by taking enough copies with split lines, keeping just one $v_0$. More explicitly, if the designated supplementary degree there is an odd multiple of nine, use just $v_0$ and then an even number of the line-split degree-nine copies with direct lines. At this rational prime the line field has degree three and unramified generator $\beta$. In all cases the index adjustment at three is the one of ordinary.md §3, giving $d_E=1,d_B=0$. Use all other usual field, local and index hypotheses of that schedule. Only one retained place at the active rational prime has nonzero $\beta$ and zero $\tau$. At the others with nonzero $\beta$, choose nonzero unramified $\tau$. The original global tangent sum against $\beta$ is not being used.
3. For the corrected trial of C29/mixed-control set $\mathcal V_2=(\lambda\nu,gy+\lambda(f\delta_1+gZ))$ and keep $Z=0$ at $v_*$. When $k_y=a[\sigma]+b_0[y]$ off the two special places, take $\delta_1=a\alpha,\ \nu=b_0y$, thus $n=0,\ h=-b_0,\ A=a,\ B=0$ in C29. This is important because it needs no additional $f\beta$ or $g\beta$ term at $v_*$. In the independent case use $\nu=n$ prescribed in §5 with $h=A=B=0$. In both cases the second correction on the $f$-axis is a multiple of the genuine $\alpha$. The ordinary corrected trials are fixed before the temporary $\gamma$-selection as in ordinary.md §4. Use the three $\gamma$ candidates to impose their fourth and third tests on the whole temporary set. The extra supplementary supports for $n$ and the two $Z$-variations below have zero $\gamma$ on them by construction. At graph-switch sites use the divided torsion comparisons as in ordinary.md §4. The auxiliary choices at places where $n,y$ may both be nonzero on a direct common line are permitted: the $n$ adjustment itself is in the middle line there. Include every resulting old third and fourth contribution before the later auxiliary operations.
4. When $n=0$, use the two distinct auxiliary slopes of C29/mixed-control.md §4 to set the $\beta$-gauge and $\mathcal N_H$ jointly before the terminal operation. Protect the $\gamma$-tests by killing the two primitive readings involving $\gamma$, and split the other indicated old data. When $n$ is independent, use the ordinary $\beta$-switch first, and then vary $Z$ at its own private direct $n\ne0$ place to set $\mathcal N_H=0$ using C29 §3. The two $Z$ choices in C15/ordered-y.md §2 are on separate direct places where $n=y=\alpha=\beta=\gamma=0$. Those choices do not change $\mathcal N_H$, by C29 (6) or (7). All three variations of $Z$ leave the two $\gamma$-tests unchanged. They leave $k_y$ and the $v,M$ primary unaffected since the local $g\tau$ is pure. The old $\beta$-gauge is unaffected since $\beta=0$ there.
5. **After** choosing those letters impose (10) of mixed-four.md on $L$ using $\widetilde E$, then impose exactness of $B_*$ with the other primitives. The old lower totals of C15 (2) are invariant under these changes of primitives. Use the terminal prescriptions of C15/ordered-y.md §§3–4, omitting $\theta$ as in §2 and also the single revised $\mu$ of the spare-toric variant. The indicated triple on $\alpha,\beta$ preserves the protected lower terms, regardless of the chosen old value of the mixed fourth test. This uses the paper's prime theorem on the ordered cubic norm plane. The primary choices force $\alpha$ genuine and the ordered $Z$ is the genuine scalar one. The new terminal places have $\beta,\gamma,y,n=0$, so there is no extra term in the $\mathcal N_H$ or $\gamma$-tests. No $\mathcal N_H$ commutator over the ordered field is required.
6. With the actual scalar $W$ known, first pay the raw missing $g$ direction or the $\mu$ reading using a multiple $a_0\lambda\mathcal V_2$ and the genuine scalar change, as at the end of §5. Independently pay the active $\theta$-test by $c\lambda^2 f\beta$, using (3). Poitou–Tate supplies the final middle. When comparing the two fourth values first subtract $a_0\lambda\mathcal V_2$ formally, including on the scalar plane. Its exact variation is C29 (4) or the corresponding sum with $G_\gamma$ in place of $H$; both are zero. These are computations of the variation of the compact pairings, not a claim that $\mathcal V_2$ is locally Kummer at the donor. At the omitted donor the test is zero on the local group, so a formal local continuation suffices there. Equivalently use the difference of global primitives and local corrections away from that site. Every fixed primitive contribution from the omitted site must still be included as in C29 §3. In the remaining calculation (5) use the global trial $m_{\rm actual}-a_0\nu-\kappa$. Relative to the initial comparison its middle at the two special sites can differ by an unramified line, including $C(gZ)$ at the spare site. There the two testers vanish, $y=\alpha=\beta=0$, and $L\cup d$ from the variation of $Q_*$ requires a small extra precaution, below.

**The extra precaution at $v_0$.** For the spare toric variant enlarge $\widetilde E$ of (3) also by the unramified middle line at $v_0$ when imposing (10). This is permitted since the $\mu$ and $\theta$ tests on $C(gZ)$ there and $C(g\beta)$ at $v_*$ form an invertible matrix, so $J\cap\widetilde E=0$ still. At $v_0$, $L$ is then unramified and $Z$ likewise. The formal residual $d$ is unramified even if the donor comparison is not itself Kummer before adding back $\lambda\mathcal V_2$. Thus (9) there still has zero invariant and $B_*=0$ locally. For a raw donor $H=0$, and no such additional condition is needed. The formal $W$ change there need not be on a pure $g$ direction. It has no contraction since the two first tests vanish, and the middle difference still belongs to $E$. This completes the simultaneous order subject to the stated inputs. In particular neither making three separate twists nor prescribing an unspecified Frobenius after the terminal operation is used.

### Finite tests

The script [check_single.py](check_single.py) checks 32 finite examples of §5. It uses both signs of $k$, two or three coupled slopes, both supplementary independence patterns for $b$, and two random section completions for each of the two adjustment sites. The answer is $\dim A_P=\dim B_P=4$ in every case, with $J\cap\widetilde E=0$ at the original active line and the primary functional of $v$ nonzero on the full opposite kernel. For the toric site the same independence with the additional $\widetilde E$-line follows from the explicit rank of the three cuts. A formal one-dimensional negative local summand supplies the index difference in this model only. It does not test the arithmetic degree schedule. The script uses $\dim\mathscr Y=p+2$ in the spare-toric case and $p+1$ in the raw-donor case. No assertion of the prime theorem or the local Kummer formulas follows from these finite tests.
