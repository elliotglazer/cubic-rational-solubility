# A fifth comparison with an ordered odd point

This is a research calculation. The compact pairing identity is separated from the additional global and local hypotheses needed to make it effective. In particular the no-defect negative index donor required by one proposed application need not exist. See C18/excess.md.

## 1. Setup and trial calculation

Use the signs, cochains and lifts of mixed-four.md. Let $s$ denote the scalar action and $N=s^{-1}R_P=1+\lambda A+\lambda^2 B+\lambda^3 C+\lambda^4 D+\cdots$ the normalized action. Take
$$
 A_{e,*}=(\rho,-\alpha,0),\quad A_{g,*}=0,\quad
 B_{g,*}=(-b,-\beta,0),\quad C_{gg}=\psi
$$
in the compatible reduced metric. The $B_{ge}$ sign follows by unitarity since $A_{g,*}=0$. Lift the scalar comparison genuinely through five letters, using
$\mathcal A=\alpha+\lambda Y+\lambda^2 W+\cdots,\ \mathcal Y=y+\lambda Z+\lambda^2 Z_3+\cdots$ and $H^{\rm sc}=-g\mathcal A+\lambda f\mathcal Y$. Write the global trial and the correcting two-letter class
$$
\begin{split}
 P&=(\lambda\beta+\lambda^2m,H^{\rm sc}-\lambda^2G^{-1}\eta_d),\\
 V&=(\lambda h y,gy+\lambda(f\delta+g(Z-a\beta))),\qquad
 \delta=A_0\alpha+B_0\beta .
\end{split}
$$
Here $h,a,A_0,B_0$ are constants. In the proposed application $a\ne0$. Use parallel coefficient lifts, $U=\beta+\lambda(m-\kappa)$ with $d\kappa=C_0$ as in mixed-four.md, and scalar third defect $D_U$. In the notation there the threefold defect is
$$
 d_P P=\lambda^3(D_U+R_e,R_f,R_g)+\lambda^4(*,*,T_g).
$$
The first two differences are mixed-four.md (1),(2), with $E=E_e$ in (1). Put
$$
 r=-b\cup\beta-\beta\cup y-\psi\cup\alpha,\qquad
 q=-b\cup m-\beta\cup Z-\psi\cup Y+Q_g .
$$
Then
$$
 R_g=r+dY,\qquad T_g=q+\tau\star r+dW+\tau\cup Y,
$$
where $(\tau\star r)(g,h)=\tau(g)r(g,h)$. Indeed $r$ is the third coefficient of the last row of $N-1$ on $P$, hence closed. The fixed residual fourth coefficient is
$Q_g=\beta\cup\eta_f+C_{ge}\cup\beta+C_{gf}\cup y-D_{gg}\cup\alpha$
with the same convention for fixed carries as in mixed-four.md. The residual term $-\lambda^2G_{gg}^{-1}\alpha$ contributes $dY$ in the third coefficient. At the next coefficient use the genuine scalar equation of $\mathcal A$ to express the action on this lifted $\alpha$ as $dW+\tau\cup Y$. The reduced metric lifts used for the residual diagonal must be congruent to one modulo $\lambda^2$, as holds for unit integral diagonal Hermitian lifts of residue one. Thus any extra digit from that metric is fixed and has vanishing differential here.

The coefficient of $\lambda$ in the Hermitian cup of $V$ against the defect divided by $\lambda^3$, conjugating the first slot, is
$$
 \Phi=y\cup T_g+((\tau y)-Z+a\beta)\cup R_g
                    -\delta\cup R_f-hy\cup(D_U+R_e).             \tag{1}
$$
All products in parentheses without a cup are pointwise on one argument.

## 2. Removing the second and third scalar letters

Use old primitives, assuming the indicated lower local vanishing,
$$
 dL=-y\cup b+\delta\cup\alpha-hy\cup\rho,\quad
 dI=-y\cup\psi+\delta\cup\beta+hy\cup b,\quad
 dJ=-y\cup\beta-r+hy\cup\alpha .
$$
The last right side is cohomologous to $-r$ by scalar isotropy and commutation, with local exactness furnished by a $P$ continuation. Existence of the first two should be checked separately. Write
$L_i=(L,I,J),\ t_i=(\beta,\alpha,y),\ M_i=(m,Y,Z)$.
Set $W_x r(g,h)=x(gh)r(g,h)$, also for the noncharacter $x=Z$. Use $\Psi=(\overline{\mathcal Y}\cup U)_{\lambda^2}$ with the subtracted lifted coboundary of mixed-four.md (6), so that $d\Psi=-y\cup D_U$. Define
$$
\begin{split}
 B_*={}&W_y r+\sum_i L_i\cup t_i+a\beta\cup\alpha
                    -\delta\cup\eta_f+hy\cup\kappa,\\
 Q_*={}&-y\cup W+(Z-(\tau y))\cup Y+W_Zr
          +\sum_i\{L_i\cup M_i+(\tau L_i)\cup t_i\}\\
       &+a(\tau\beta)\cup\alpha-(\tau\delta)\cup\eta_f
                                  +h(\tau y)\cup\kappa+h\Psi,\\
 E_*={}&y\cup Q_g+a\beta\cup r+\delta\cup(\alpha^2\cup y-C_f)
                          -hy\cup E_e+L\cup C_0 .
\end{split}
$$
Then the proposed exact identity is
$$
       \Phi=dQ_*+E_*+\tau\cup B_*,\qquad dB_*=0.                 \tag{2}
$$
For verification, first remove $y\cup dW$ and $-Z\cup dY$ by the first two terms of $Q_*$. The two terms $y\cup\tau\cup Y+\tau\cup y\cup Y$ equal $-d(\tau y)\cup Y$ and absorb $(\tau y)\cup dY$. The non-additive product rule is
$$
 -Z\cup r=d(W_Zr)-r\cup Z+\tau(g)y(hk)r(h,k)
                                          -\tau(gh)r(g,h)y(k).
$$
For each of the three remaining terms $dL_i\cup M_i$ remove $d(L_i\cup M_i)$, leaving $L_i\cup dM_i$. In each term
$$
 -L_i\cup\tau\cup t_i=d((\tau L_i)\cup t_i)
             -(W_\tau dL_i)\cup t_i+\tau\cup L_i\cup t_i .
$$
Apply the analogous rule to the terms containing $\delta,\beta,hy$ next to $\tau$. All residual weights cancel by the identity
$$
        \sum_i dL_i\cup t_i=y\cup r-r\cup y
                                    -\delta\cup d\eta_f+hy\cup C_0 .
$$
It also gives the second equality in (2). Thus, if $dP_*=B_*$ can be arranged, then $F=Q_*+\Theta-\tau\cup P_*$, with old $d\Theta=E_*$, is a primitive of (1). The selection of $L$ below must precede the normalization of $I,J$ to give this local and global exactness.


## 3. Local changes

This is a tentative formal verification subject to the indicated local memberships. Write the local continuation as $P+\lambda^3 u_0+\lambda^4 u_1$, $u_0=(n,u_f,u_g)$, relative to actual scalar continuations at the same place. The local correction for (1) is
$$
 \ell=y\cup u_{1g}+((\tau y)-Z+a\beta)\cup u_g
                                -\delta\cup u_f-hy\cup n .
$$
The expression used for the invariant is $F-\ell$, with a common overall sign convention. Under common $1+c\lambda$ changes of frame, $M_i$ changes by $ct_i,\ W$ by $cY$, $n$ by $cm$, $u_{f,g}$ by $-c\eta_{f,g}$, $u_{1g}$ by $cu_g$. The differences are
$$
\begin{split}
 \Delta F={}&c(Z-(\tau y))\cup\alpha+c^2y\cup\alpha
        +cW_y r+c\sum_i L_i\cup t_i-hc y\cup(m-\kappa)-hc^2y\cup\beta,\\
 \Delta\ell={}&-c((\tau y)-Z+a\beta)\cup\alpha+c^2y\cup\alpha
                                     +c\delta\cup\eta_f-chy\cup m .
\end{split}
$$
In particular the difference is $cB_*-hc^2y\cup\beta$, of zero invariant by local exactness and scalar duality.

For changes $\Delta m=d_v,\ \Delta W=D_v$, write $d,D$ for these local characters in the next two displays. Take
$X=(d,-gD)+\lambda X_2+\lambda^2X_3$
to be the actual length-three local difference after division by $\lambda^2$. Write $n_V$ for the third middle of a local continuation of $V$, and $Z_3-aY_\beta+c_g$ for its third $g$ digit relative to the indicated scalar continuations. The primitive changes by
$$
       -y\cup D+\big(L+h((\tau y)-Z)\big)\cup d .
$$
Using the second-degree coefficient of the local Hermitian pairing $\overline V\cup X+\overline{\mathcal Y}\cup\widehat D$, where $\widehat D=D+\lambda D_2+\cdots$ is the actual scalar continuation in the difference, gives the following candidate variation in invariants:
$$
 \Delta(F-\ell)=
 \big(L+n_V-(by)+(\alpha\delta)-h(\rho y)-hZ\big)\cup d
 -(y+c_g)\cup D
 +a\big((Y_\beta-(\tau\beta))\cup D-\beta\cup D_2\big).            \tag{3}
$$
The sum of Hermitian cups has zero lowest coefficient, so the coefficient extraction is additive. The last term has invariant zero by scalar two-letter duality. The factor paired with $d$ is closed since $dn_V=-b\cup y+\alpha\cup\delta-\sigma\cup h y$. Choose the old $L$ with that factor annihilating the allowed middle line $E$, enlarged at the single active place by its unramified line. The dual obstruction is $J_{\mathrm{rel}}\cap\widetilde E$, zero if the $C(g\beta)$ cost is separately detected. Also require $c_g$ to annihilate $D_v$, a stronger condition than vanishing against $\beta_v$ alone. At a tame coupled place the Frobenius argument of ordinary.md §1 suffices. At a new direct place where $y\ne0$ one can ask for the normalized third $g,g$ digit $\psi$ to vanish on Frobenius. On the original wild sites the condition on the full scalar space should be checked independently.

Having chosen $L$, vary $I,J$ to normalize $B_*$ as in mixed-four.md §§3–4. On a split place with $\alpha=y=0,\ \beta\ne0$ the remaining requirement is $\operatorname{inv}(L\cup\beta)=0$. At the active place the unramifiedness in (3) supplies it. At ordinary sites one needs the corresponding $n_V$-reading, obtained by pairing a local second over $e\beta$ with zero plane against $V$ when $y=0$. Both arguments require local choices consistent with (3).

## 4. Conditional application and its limitations

The proposed first groups are $A_E=\langle\alpha,\beta,\gamma\rangle,\ B_E=\langle\tau,y\rangle,\ A_P=\langle t_f,t_g,v=gy\rangle,\ B_P=\langle t_e,G_\alpha,G_\gamma\rangle$, with $d_E=1,d_B=0$ and no missing $g$-direction. On an active tame place of normalized toric depth at least five take $\tau=\alpha=y=0,\ Y=(z_e/z_g)\beta,\ Z=(a-k B_0)\beta,\ k=z_f/z_g$. Then $V_2$ is unramified on the line $\lambda B_0(f-k g)\beta$, with an unramified continuation. Elsewhere require that the middle cost $k_y$ of the second trial on $gy$ be represented by $hy$ after the $f\delta$ correction. At coupled sites this says
$$
 r^2-d^2=A_0+B_0 r+h(r-d),\qquad
       d=b(I)/\tau(I),\quad r=\beta(I)/\alpha(I).
$$
In particular the equation cannot accommodate three different slopes all with $b(I)=0$. For two slopes with $b(I)=0$, interpolation on those two determines $A_0,B_0+h$. At the remaining slope the residual is $-1$, while at the two displayed slopes it is zero. Thus $h=\pm1$ and choices of $d$ signs solve each condition on the $b(I)\ne0$ sites. This is only the coupled calculation.

For the tentative application omit the gauge detecting the active $C(g\beta)$. Pay it after $W$ is known via a multiple of
$\lambda(V_2+a\lambda g\beta)$, making the corresponding genuine scalar shift on $gy$ and the allowed $f$-adjustments. The additional $g\beta$ is essential in this expression. The class $V_2$ itself includes the opposite term, and shifting by $V_2$ alone does not settle the unknown $W$. The anticipated nonzero secondary against $G_\gamma$ is $-a\mathcal C_E(\beta,\gamma)$, assuming the third comparison without this term vanishes as in ordinary.md. The fourth test against $G_\gamma$ and this secondary leave the fifth test (1) against $V_2$. At the active place the normalized action is unramified through five and all the stipulated local representatives and continuations can be taken unramified. For the compact pairing computation one can use the unramified local condition there through this precision, so the formal shift by $\lambda^2g\beta$ also has an unramified continuation. Its proposed pairing against $V_2$ is zero by the ordinary $\beta$-third calculation and the scalar self-pairing. The $\lambda V_2$ shift itself gives zero by alternation. This argument concerns only that invariant, and does not assert the actual first Kummer membership of $g\beta$ at this place.

On the terminal ordered field the gauges for $L,I$ are
$$
 z=L-(y(b+h\rho)),\quad z'=I-(y(\psi-hb)),\qquad
 dz=\delta\cup\alpha+(b+h\rho)\cup y,\quad
 dz'=\delta\cup\beta+(\psi-hb)\cup y .
$$
Their two lower totals must be compatible before applying the terminal operation. When $b+h\rho,\psi-hb$ are independent on available direct sites, the choices $Z=c\tau$ at these sites can tune both totals. When dependent this needs a further compatibility argument. On $\ker y$, a triple commutator with inner pair dual to $\alpha,\beta$ reads $P_*$ by a unit when $\delta\ne0$, by the $L\cup\beta+I\cup\alpha$ terms. When $\delta=0$, an inner commutator $[y^*,w]$ with $(b+h\rho)(w)\ne0$ and an outer $\beta$-dual has the same purpose. These are candidate terminal controls, not a proof of simultaneous compatibility.

The important unsolved requirements of this approach include the no-missing-$g$ index, the representability of $k_y$ by $hy,\delta$, the two lower totals, and the full local orthogonality in (3). This file is not used for the conclusion of single-active.md.


## 5. Formal checks

Two independent scripts, [C18/check_fifth.py](../C18/check_fifth.py) and [C15/fifth_check.py](../C15/fifth_check.py), verify the formal polynomial cancellations in (2)–(3). A diagonal correction of order two in the metric multiplies $y\cup D$, of zero invariant by scalar duality. See [C15/fifth-terminal.md](../C15/fifth-terminal.md) for the proposed dependent lower gauges, the available triple commutator and the local orthogonality in the specified wild cases. Those calculations do not imply existence of a no-missing-$g$ negative index donor.


## 6. Simultaneous first graph in the no-missing-$g$ case

Here is the precise first-space implication of the non-affine sign choice in [C15/fifth-terminal.md](../C15/fifth-terminal.md) §4. Use the following hypotheses throughout this section.

* There is a single active $v_*$ as in single-active.md §1. At this place the choices in §4 above are admissible, and at any other exceptional site with $\beta\ne0$ use nonzero unramified $\tau$. Use $d_E=1,d_B=0$, the no-defect hypothesis of ordinary.md, or its supplemental missing-$f$ section. At every off-active place $gD$ is pure. This is applicable with the no-defect isolated or pole donors or the missing-$f$ donor of ordinary.md §3, assuming the ordinary comparisons, fixed characters and gauges, including any required wild replacements. It does not assert that such a donor exists for the external-$g$ orientation.
* At coupled places set $r=\beta(I)/\alpha(I),\ d=b(I)/\tau(I),\ s=y(I)/\tau(I)=r-d$. Count a fixed zero pair $(r,d)=(0,0)$ from an original wild ramified summand if it forces $A_0=0$ and has $[\sigma]\ne0,\ [y]=C(f\beta)=0$, with $f\tau$ impure and $fy$ pure in the opposite grade. Include at least two distinct $r$'s, as in ordinary.md §2. Assume that no choice of the available signs solves the affine conditions of C15/affine-slope.md, including the specified wild pair when present. Assume also that some $r_*$ has no zero-$d$ occurrence. The non-affine hypothesis entails at least one nonzero $b(I)$, so $b,\rho$ are independent since $\rho=0$ on the coupled sites and $\rho\ne0$ globally.
* Use $y=0$ on all direct places with $\rho,b$ or the normalized $\psi$ nonzero. At the $y$-detecting pivots use ramified $\tau$, zero $\rho,b,\psi$, $y$ on the common scalar line. Use $y=Z=0$ on the original wild places and require the local comparisons of C15/fifth-terminal.md there. Require $y\in G$ and $\alpha,\beta$ killing $G$, as for the coupled, zero, and common-line choices. In particular the no-defect projection argument applies. The auxiliary old odd character $\psi$ in this paragraph is $C_{gg}$ of §1, **not** the auxiliary scalar change of auxiliary.md.
* Take $h=\pm1$ and choose $d=h$ for nonzero $b(I)$ away from $r_*$, $d=-h$ at $r_*$. Then $A_0=1-r_*^2,\ B_0=-r_*-h$ meet the equation in §4 by C15’s calculation. At a counted wild zero pair $r_*\ne0$, so $A_0=0$. At the active input take $Z=(a-k B_0)\beta$ as there. At nonzero $y$ on a common line the required $hy$ is in the middle line. Thus the stipulated $V$ is globally admissible through two under the remaining local hypotheses. In particular $V$ is *not* the formal last adjustment in §4.

The three columns $1,r,s$ have rank three on the counted inputs. Indeed rank less than three would imply $s=u+v r$ since $1,r$ are independent. If $v\ne0$ this is the excluded affine case. If $v=0$, a zero of $d$ occurs precisely on the slope $r=u$, and one may choose the signs anew to give $d=u-r$, which is the affine case with $s=-r-u$ in characteristic three. With the counted wild pair this constant must be $u=0$, and the new choice preserves the required zero there as well. Consequently $f\tau,fy$ have rank two on the projected inputs, and $[\sigma],[y],C(f\beta)$ are independent modulo $E$. On a coupled input the latter rows read $1,s,-r$ in units of $\tau$; on the counted wild input they read $1,0,0$ relative to $[\sigma]$. The active $C(g\beta)$ adds a fourth independent cost, supported only there. Obtain a fifth independent $C(f\gamma)$ by opposite coupled copies with equal scalar choices and a private detection pair as in ordinary.md §4. Use hitherto fresh direct sites with $b=0$ at this pair. The opposite entries ensure annihilation of any elementary $\psi$ with equal values at the copies.

The simultaneous first groups are
$$
 \begin{array}{ll}
 A_E=\langle\alpha,\beta,\gamma\rangle,&B_E=\langle\tau,y\rangle,\\
 A_P=\langle t_f,t_g,v=gy\rangle,&
 B_P=\langle t_e,G_\alpha,G_\gamma\rangle .
 \end{array}                                                    \tag{4}
$$
Indeed put $p=\dim P,\ z=0$ without plane deficits, and $z=\dim Z_f$ for the separate missing-$f$ construction. Write $K_0=P_0$ in the first case and take the kernel of the $f$-section in the second, using the independent opposite coupled input(s) in ordinary.md §3. Keep the active projected input in $K_0$. Then $\dim K_0=p-z-2$, $\beta$ nonzero on its image in $T/G$ by the active ramified middle, and the pure-input kernel is zero on $K_0$. For $J\cap E=0$ the required dimension of $\mathscr Y$ is $p-z+2$. Use
1. $\alpha,\beta$;
2. $p-z-3$ duals of the $K_0$ inputs completing $\beta$, all killing $G$;
3. three readings on $G/E$ dual to $C(f\beta),C(g\beta),C(f\gamma)$, killing $[\sigma],[y]$.

On the ordinary supplementary coordinates use $b_j=c_j\rho_j,\ \psi_j=q_j\rho_j,\ \rho_j\ne0,\ y_j=0$, giving the independent rows $1,c_j,q_j$ on the scalar-complementary inputs, after any globally redundant row is omitted. These are available since the positive Frobenii can prescribe the actual independent odd characters, with the two additive line characters zero. Pay $\tau,b,\psi$ by those coordinates and give the new tests disjoint opposite-pair private inputs. The graph completion of single-active.md §5 applies to $E,\sigma,b,\psi$: modulo $E$, the only old constraints requiring independence are $[\sigma],[y]$. Equivalently use the one-rank version of auxiliary.md §1 with $Q_1=E^\perp$ and $J_0=\langle\tau,\sigma,y,b,\psi\rangle$. Its only prescribed nonzero $E$-test among the initial scalar rows is $\gamma$, detected by the private pair. If using the missing $f$-section, prescribe the donor-coordinate map as in ordinary.md, giving the chosen inputs additional independent $E$-readings on fresh opposite pairs, as in result.md §7. In particular the denominator in the $p-z$ count is the actual kernel of that section. Under these hypotheses the duals eliminate every projected input from $K_0$, and the last three cuts on $FR$ leave precisely the three stated $B$-rows. The indicated opposite rows follow by the index.

The temporary selection of $\gamma$, the graph switches and any later old places with nonzero $y$ are to retain $\psi$, as in C15/fifth-terminal.md. The direct profile rows for this were included from the start. At the active place all tests except the chosen $C(g\beta)$ dual pair trivially with the unramified middle line. Thus the enlargement of $E$ used in (3) has zero intersection with $J$ as asserted. The computation in §4 uses the formal $a\lambda^2g\beta$ to pay exactly that test, together with $\lambda V$. The $C(f\beta)$ dual is an ordinary available gauge, since it annihilates the active unramified line.

This proves the first-space and sign parts under the stated inputs. A full application still requires the common virtual pairing calculation, in particular the matched continuations for the formal shift at the active place, the scalar and $\gamma$ prescriptions and the final tests of §§3–4.


## 7. Conditional completion by the two different pairings

The following uses the no-missing-$g$ data of §6, including all local inputs of §§1–4, the signed old comparison and scalar gauges of aone:criterion, the cubic norm-plane prime theorem of the paper and finiteness of the relevant three-primary groups. It does not use the original fourth invariant on $\beta$. Here the only active place $v_*$ has normalized toric inertia of depth **at least five**, and the first local $G_\gamma$ vanishes there. We also need the ordinary pure local second trial on $G_\gamma$ with second middle $k_\gamma$ annihilating $E$. Its requirements are the ones in ordinary.md §§1,4 on the opposite coupled pairs and the direct $b=0$ detecting pairs. Require the active second $Z$ and $V$-comparison of §4, the scalar $W$ ambiguity on the local $D$ and the full $c_g$ orthogonality of §3, including the wild hypothesis of C15/fifth-terminal §4.

Let $T$ denote the particular $V$ in §1 and put
$$
                  S=T+a\lambda G_\beta .
$$
This $S$ is a **global cocycle** through two, locally Kummer except possibly at $v_*$. Its $g$-projection is the actual ordered $g(y+\lambda Z)$, its $f$-entry is $\lambda f\delta$, and its middle is $\lambda h y$. In particular $S$ is permissible in the final adjustment of the scalar and the threefold simultaneously, provided the actual threefold result is Kummer everywhere. Use the genuine $\lambda^2 f A_0\alpha$ portion on the scalar, omitting $\lambda^2 f B_0\beta$ there by scalar-audit.md §2.

### Ordering the choices

1. On the old set prescribe the comparisons through the required lengths, including $Z=(a-k B_0)\beta$ on the active summand. Select the temporary $\gamma$'s by the usual opposite-pair construction, retaining the independent old $\psi$. Keep a nonzero combination giving the initial fourth test zero on $G_\gamma$ as in ordinary.md §4 and C15/positive.md. One may keep the usual simultaneous third condition as well. The vanishing of $c_g$ against the entire scalar condition suffices for the third term used here. Complete (4) on the common graph. At all new direct common-line sites with $y\ne0$ require the indicated vanishing of the old $\psi$. Use the actual simultaneous comparisons there before imposing the fixed sums.
2. Arrange the ordinary $\beta$-gauge and the zero old $\alpha,\beta$ comparison by the two auxiliary operations in C15/fifth-terminal.md §§1–2 and C15/ordered-y.md. Protect the $\gamma$-tests by preserving their indicated readings. All switches use $\psi=0$ when $y$ becomes nonzero. Adjust the two lower totals by the direct $Z=c\tau$ choices in C15/fifth-terminal §2. These have $\alpha=\beta=\gamma=y=0$, so they have no effect on either the $G_\gamma$ test or the earlier $\beta$-gauge. They preserve $c_g$-orthogonality. Compute the residual fifth invariant only after these changes.
3. Impose $L$ by (3) with $\widetilde E$. The local solvability of its differential and that of $I$ follows from the vanishing of $y\cup(b+h\rho)$ and $y\cup(\psi-hb)$: the ordinary direct sites with $y\ne0$ have all three old characters zero, each nonzero coupled $y$ is on the ramified line and $\psi(Q)=0$ there by the normalized marked comparison, and the original wild sites here have $y=0$. At the active place all terms with $y$ vanish. The remaining products of two additive scalar first letters vanish by isotropy. The third primitive $J$ exists by the local equation of $R_g$ and scalar isotropy. Use the $I,J$ normalizations of §3. At $\alpha=y=0,\beta\ne0$ require either the unramified active calculation, the direct unramified one, or a second lift over $e\beta\in E$ with zero plane as in C29/border.md §8. In the latter calculation the first of $V$ vanishes and its second middle is zero there, so pairing the resulting first row of $V/\lambda$ with the second over $e\beta$ gives the required $n_V\cup\beta=0$. This is a condition at **all** such sites. Pay the remaining local $B_*$ values by $I,J$ as in mixed-four.md §4, with the usual scalar detectors. Thus the old primitive in (2) may now be fixed.
4. Use C15/fifth-terminal §3 for the prescribed terminal $L,I$ readings and the final free triple controlling (1). Arrange the scalar primary on $\beta,\gamma$ nonsingular and both entries involving $\alpha$ zero. Omit only the $C(g\beta)$ dual from the middle gauges. The tests on $Y$ include the active place, where $\alpha=y=0$ and the $Y$ test sees the full required quotient. At every other $\alpha=y=0$ site the remaining middle tests kill the prescribed $\beta$-line by the ordinary $e\beta$ membership. The actual $\alpha$ and ordered $y$ points follow from the single-radical argument of scalar-audit §1 and the norm plane. In particular these are controls before the terminal primes are selected. No later prescription of a Frobenius is being made.

### The actual last middle

After obtaining the genuine scalar lifts put $P_0=P_{\rm act}-c\lambda S$, where $P_0$ has the unshifted shape of §1 with a global $m_0$ still to be solved. For the unshifted $m_0$ permit the ordinary local middle ambiguity $E$ off $v_*$ and the unramified middle line at $v_*$. The common frame changes are as in §3. The off-active adjustment $c\lambda S$ is a local Kummer. At $v_*$, let $D_*=W_{\rm actual}-W_{\rm assigned}$ on the unramified scalar line. The necessary variation of the unshifted middle is
$$
                C(-gD_*+c a g\beta) .
$$
Indeed $\lambda T$ already gives a local Kummer, and $y=0$ there. The two-order correction $a\lambda^2G_\beta$ contributes this last unramified cost. Its coefficient on the omitted test is a unit and on every other test is zero. Therefore choose the single $c$ to clear this test, and solve the global middle by Poitou–Tate. The actual middle is $m_0+c h y$. All unshifted local differences entering (3) have exactly the indicated form.

### Compact pairings at the active place

Only in the following computation use the unramified cochains as a common comparison at $v_*$. Through $\lambda^5$ the module is unramified there since $\tau=0$ and the normalized action has this depth. The actual chosen $P_{\rm act},T,G_\gamma$ are represented by unramified cocycles there and admit actual unramified continuations. This follows from the integral $z^\perp$ construction for the $P_{\rm act}$ lift and the corresponding $T/\lambda$ lift. The formal $P_0,G_\beta,S$ also have unramified continuations through the precision needed for the compact cochain calculations, because an unramified cocycle on a procyclic residue group lifts through an unramified module by its Frobenius value. Products of these local unramified cochains used as *closed degree-two* differences have zero invariant. Equivalently the usual bilinearity and adjointness calculations by the compact Leibniz identity apply using the unramified local subcomplex, since the residue Galois group has three-cohomological dimension one. This allows the auxiliary decomposition in these calculations. It does not replace any local condition on the actual Selmer classes or assert that a bare $G_\beta$ is an actual local Kummer there.

Take the comparison convention of (1). For $u=\beta,\gamma$, the third test of $T$ against $G_u$ (formal at $v_*$ for $u=\beta$) is, up to the common primary sign,
$$
      \sum_v\operatorname{inv}_v(u_v\cup c_{g,v})
                              -a\,\mathcal C_E(\beta,u)
                         =-a\,\mathcal C_E(\beta,u).              \tag{5}
$$
For this, take any global scalar second over $\beta$, with local scalar Kummer seconds $Y_{\beta,v}$. The third $g$ differential of $T$ is the scalar one for $y+\lambda(Z-a\beta)$, since $A_{g,*}=B_{gg}=0$ and the first middle is zero. Its scalar continuations are the genuine $Z_3$ minus $a$ times those seconds. Only that coordinate pairs with $G_u$, giving exactly (5). The sum vanishes for $u=\beta$ by self-pairing after $c_g$-orthogonality, and is nonzero for $u=\gamma$. Thus the secondary pairing on the actual $T,G_\gamma$ is nonzero.

For the fourth comparison against $G_\gamma$, the change from $c\lambda S$ is zero. In fact (5) on $\gamma$ is cancelled by $a$ times the primary of $G_\beta,G_\gamma$, evaluated by the same scalar trial with its $g$-axis. The active local comparison here is unramified and $G_\gamma$ zero. Away from it the $g\beta$-second may have a middle correction, which pairs trivially with $G_\gamma$. On the initial comparison $P_0$, the usual change by $d_v,D_v$ has zero sum by the two-letter comparison on $G_\gamma$, with $k_\gamma$ killing $E$, as in single-active.md §4. Thus the actual fourth test on $G_\gamma$ is zero.

For the fifth comparison against $T$, the $\lambda T$ portion of the same adjustment is zero by alternation on the **actual** image of the two-letter class $T$. The other portion $\lambda^2 aG_\beta$ against $T$ gives up to sign $a$ times (5) on $\beta$, by the compact adjointness calculation just described. It too vanishes. Thus the actual fifth test equals that of $P_0$. The latter was set to zero by (1)–(3) and the terminal operation. The common frames and the whole unramified middle at $v_*$ were included in those formulas.

### Finite conclusion

Use the notation $D_i,K_i,R_i$ of the end of middleprobe.tex. Modulo known torsion there is at most one first direction on side $A$ and at most two on side $B$. The nonzero secondary entry on $T,G_\gamma$ forces both radicals nonzero and makes the right secondary kernel zero. The left kernel has dimension at most one and is even by the parity proof there, hence zero. In particular the marked first direction is genuine because of its actual three-letter lift. Both three-primary groups are killed by $\lambda^2$ by the description of the secondary kernels $K_i\cap\lambda^2D_i$. It follows that $D_B$ has dimension two, with first direction $G_\gamma$ and a complementary direction represented by the two-letter $T$. Indeed $\lambda T=v\ne0$ on the finite group, while $K_B$ is now one-dimensional. The two tests just evaluated thus kill the entire image of $P_{\rm act}$ by perfect duality. Recombine with the genuine scalar lifts and the last-letter $f\beta$ coboundary as in scalar-audit.md §2.

### Finite checks and scope

The script [check_fifth_graph.py](check_fifth_graph.py) verifies 48 simultaneous finite models. It uses all choices of $r_*,h,k$, a repeated slope with both values of the vanishing indicator of $b(I)$, a nonzero supplementary $\psi$ row, and both the no-defect and one-missing-$f$ models. Every model gives both threefold ranks three, the enlarged test condition at $v_*$ and the corrected slope identity. In the no-defect version a formal one-dimensional negative summand supplies the index contribution. As in the other graph tests these are checks of the finite linear algebra, not the arithmetic hypotheses. The expansion has the independent checks listed in §5. The no-missing-$g$ condition and the exclusion of simultaneous zero $b(I)$ over all three slopes remain material restrictions. These are additional conditional cases beyond single-active.md and C15/affine-slope.md, not a general removal of the paired prime-value hypothesis.


The compact interchange, including the explicit global lift of $T$ through three without local matching of its third digit and the precision-three and precision-five signs, is detailed independently in [C15/fifth-payment.md](../C15/fifth-payment.md) §§1–3. In particular zero contributions at $v_*$ refer to the changes of the local terms and products of unramified classes. A fixed global primitive evaluated at $v_*$ must still be included in the original compact total.
