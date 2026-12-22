# The affine coupled-slope extension of ordered-y.md

This note extends C14/single-active.md §§1–5, C14/mixed-four.md and C15/ordered-y.md. Use all their old geometric hypotheses and sign conventions, in particular the ordinary cubic norm-plane prime inputs and three-primary finiteness. Use a single active place at which the old $\alpha=\rho=\tau=y=0$, $\beta\ne0$ is unramified, and let $k=z_f/z_g=\pm1$. A second place with $\beta=0$ used for a $g$ correction or a missing-$g$ donor is allowed under the additional hypotheses in the cited notes.

## 1. First spaces and auxiliary hypotheses

Take constants $s=1$ or $-1$, $u\in\mathbf F_3$, and set
$$
 \delta=s\beta+u\alpha,\qquad
 \varepsilon=-sk\beta,\qquad
 H=(y,f\delta+g\varepsilon),\qquad
 V=y+u\sigma,\qquad \sigma=\tau+\rho .
$$
The letter $V$ here is a single odd character, not a length-two trial. In place of (1) of C14/single-active require
$$
                H\in B_P,\qquad
                C(f\beta)=s[V]+k C(g\beta).                   \tag{1}
$$
These are equivalent for the given pure middle $E$ and projected planes since $C(f\alpha)=-[\sigma]$ by torsion. In fact
$$
        H+u t_e=(V,\ s f\beta-sk g\beta),\qquad
                    t_e=(\sigma,-f\alpha).
$$
At a coupled place $\alpha(I)=A\ne0,\ \tau(I)=t=\pm A,\ b(I)=B,\ \beta=r\alpha,\ \rho=0$, condition (1) becomes
$$
                y=-(sr+u)\tau,\qquad B/t=(1+s)r+u.            \tag{2}
$$
At the active place (1) follows from the choice of $k$; the local $H$ is $-s$ times the old unramified row. At sites with $\alpha=\beta=0$ require $y\in E$. At every remaining summand require the indicated actual first rows and local pairings. At an original wild input with $\alpha$ ramified in the adjusted frame, $\beta$ unramified and $fy,f\beta$ pure but $f\alpha$ impure, (1) forces $u=0$. This restriction matters.

Use the same first graph as C14/single-active §5 when its rank, donor, degree and realization assumptions hold for these local data. Indeed modulo $E$ the excluded and surviving plane directions only change by (1). The span of $[\sigma],[y],C(g\beta),C(f\gamma)$ and the extra control, and the rank on the ordinary $f\tau,fy$ readings, are the required ones. In particular two distinct slopes give two distinct $y/\tau$ readings under (2). If using one wild input with $u=0$ use its zero slope as in paired-matching.tex §7. The other local roles of $y$, including the pivots, must also be met. On the first system so obtained the primary of $H,G_\gamma$ is $-sk$ times the scalar primary of $\beta,\gamma$, by the trial on $G_\gamma$ used in C14/single-active §1. It is nonzero.

Assume the initial fourth $G_\gamma$ test and its invariance under the final ordered-odd correction, as in that note. Require actual old length-two trials of the specified kinds. For the $gD$ comparison of C14/single-active §3 retain the vanishing of the second middle against $y$. If a weakened condition is used at $\alpha=y=0$, the required plane comparison against the new $f\delta+g\varepsilon$ is just $-s$ times the old one. At a place with $\alpha\ne0$ require the full trial. For the additional $G_\gamma$ variation require $k_\gamma$ to annihilate $V$, in the notation there. On coupled sites the ramified lines suffice. At direct sites with $b=0$ the cost is zero; for a dependence $b=t_0\rho$ the adjusted charge of positive.md §6 still suffices if $k_\gamma+t_0\gamma$ annihilates $E$ and $V$. Indeed $\sum\operatorname{inv}(\gamma\cup V)=0$ globally by reciprocity, the terminal readings of $\gamma$ being zero.

## 2. The variation by the unknown multiple of $f\beta$

Take $c\in\mathbf F_3$. In the threefold change the last plane letter by $cf\beta-gD$, where $D$ denotes the variation of $W$ at this summand, and change the middle by
$$
           \Delta m=scV+d_v,\qquad d_v\in\widetilde E_v.
$$
Here $\widetilde E_v=E_v$ except at the active place, where it is the unramified $\beta$ line. By (1) the active correction is fixed by $C(cf\beta-gD)$. Every global middle test kills $V$, since $y$ and $\sigma$ are global odd annihilators. Thus the coefficient $c$ still pays exactly the one omitted test $\theta$ once $D$ is known. The new last row is
$$
       X=sc(H+u t_e)+(d_v,0)+g(ck\beta-D).                       \tag{3}
$$
At the active place only the sum need be Kummer. All prescribed variations and their local continuations can be taken unramified there.

Use the formal scalar $\mathcal Y_c=y+\lambda(Z+c\beta)$ as in C14/single-active §3. The scalar correction in C14/mixed-four (7) now uses $\beta+\delta=(1+s)\beta+u\alpha$. Its sum is zero: the true $y$ tower is genuine, the $\beta$ self primary vanishes, and the scalar $\alpha,\beta$ primary is zero. The representative $cf\beta$ is still a residual bottom coboundary in the graph. For this calculation the threefold mark need not be represented using an actual scalar second letter containing $c\beta$.

Let $T_2$ be the global second letter on the genuine torsion $t_e$, so $dT_2=-N\cup t_e$, with $N$ the symmetric first digit
$$
                    N=\begin{pmatrix}
                      \sigma&-\alpha&0\\
                      -\alpha&\tau&0\\ 0&0&\tau
                     \end{pmatrix}.
$$
Use $H_2$ for a local second letter on $H$, $Y_\beta$ for a local scalar second on $\beta$, and $M=m-\kappa$ as in C14/mixed-four. The cochains $L,L_Y,L_Z$ satisfy (3) there with the current $\delta$. Prescribe $L$ by (10) there with $\widetilde E$. This removes all $d_v$ variations. Cross terms with $c\beta$ vanish since $\beta$ kills $\widetilde E$, and $\beta\cup V$ has zero invariant locally since $\beta$ kills $y,\sigma$.

Modulo terms of zero local invariant, the three variations in the fourth formula are
$$
\begin{split}
 \Delta\ell={}& sc\{H\cup H_2+uH\cup T_2-2\beta\cup Y_\beta\}
                                  -cu\alpha\cup Y_\beta,\\
 \Delta Q_*={}&c(sL\cup V+L_Z\cup\beta),\\
 \Delta\Psi={}&c\{-(\tau\beta)\cup\beta-\beta\cup M+
           Y_\beta\cup\beta+s((\tau y)-Z)\cup V\}
                                      -s c^2\beta\cup V .       \tag{4}
\end{split}
$$
Products in parentheses are pointwise. For the first equality use (3), taking $sc(H_2+uT_2)$ as the assigned second lift of its first term. On the plane the $g$ contribution after subtracting the scalar continuation is $ckY_\beta$, paired with $-sk\beta$. The $f$ contribution is $-cY_\beta$, paired with $s\beta+u\alpha$. These give the last two terms as stated. This argument uses the actual $g$ comparison, since any extra middle there is paired with $y$. At the active place unramifiedness suffices. The second equality follows directly from the $m,Z$ coefficients. The third follows from the scalar exchange, with increments $c\lambda\beta+c\lambda^2Y_\beta$ and $sc\lambda V$ in the two slots. As usual the coefficients of positive order are additive through the required degree.

For any first vector $h$ with first action $N$ use
$$
 S(h)=-(Nh)\cup h+\sum_{i,j}N_{ij}\cup(h_i h_j).
$$
For a scalar use $N=\tau$. The local length-two self identity of C14/single-active gives $h\cup h_2\equiv S(h)$ in the indicated invariant computations, and $Y_\beta\cup\beta\equiv\beta\cup Y_\beta+(\tau\beta)\cup\beta$. Also $dS(h)=h\cup N\cup h$ directly, since $d(N_{ij}h_j)=-N_{ij}\cup h_j-h_j\cup N_{ij}$ and the symmetry of $N$ gives cancellation in characteristic three.

Thus the net variation $\Delta Q_*-\Delta\Psi-\Delta\ell$ is $c$ times
$$
 \beta\cup(M-Y_\beta)+u\alpha\cup(Y_\beta-M)+\mathcal R ,
 \qquad
\begin{split}
 \mathcal R={}&s(L-(\tau y)+Z)\cup V+L_Z\cup\beta
               -s S(H)+2s S(\beta)\\
               &-su H\cup T_2+u\alpha\cup M .                   \tag{5}
\end{split}
$$
The actual global $M$ can be used here, since its difference from the original matched letters is $scV+d_v$ in the common frames. This pairs trivially with $\beta,\alpha$ by local scalar orthogonality and the first-space hypotheses. The first term in (5) sums to zero by scalar alternation, and the second by the zero scalar $\alpha,\beta$ primary.

Finally $\mathcal R$ is a global closed two-cochain. With adjacent products in the following display denoting cups, use $dM=-\tau\beta$, $dZ=-\tau y$ and $dL=y\rho-\delta\alpha$ to compute
$$
 d\mathcal R=s(y\sigma-\delta\alpha)V-y\alpha\beta
          -sH N(H+u t_e)+2s\beta\tau\beta+u\alpha\tau\beta .
$$
But
$$
 H N(H+u t_e)=(y\sigma-\delta\alpha)V
               -s y\alpha\beta+s\delta\tau\beta+\beta\tau\beta ,
$$
so this is zero. At new terminal places $\alpha,\beta,y$ vanish and $L=0$ by the prescriptions below; hence there is no extra terminal contribution even though $V=u\sigma$ may be nonzero. Reciprocity now proves zero net change. The $G_\gamma$ calculation is the one of C14/single-active §4 with $d_v-cy$ replaced by $d_v+scV$. This establishes the needed invariance of both tests.

## 3. Terminal controls and coverage

In ordered-y.md §§2–4 replace the two normalized primitives by
$$
 z=L+(y\rho)+u\alpha^2,\qquad
 z'=L_Y+s z_\beta-(yb)-u(\alpha\beta)+su z,\qquad
 b_* = b-su\rho .
$$
Then $dz=-s\beta\cup\alpha-\rho\cup y$, using $d\alpha^2=\alpha\cup\alpha$, and
$$
 dz'=b_*\cup y .
$$
Indeed $dL_Y=-y\cup b-(s\beta+u\alpha)\cup\beta$ and the term $-u(\alpha\beta)$ exchanges the two additive characters. At the terminal representatives $z=L,\ z'=L_Y+suL$. The gauges use $a=-s\beta,\ b'=-\rho$ for $z$ and $a=0,\ b'=b_*$ for $z'$. Thus the two direct-site variations of (2) there have rows $(-1,c_j-su)$. When $b=t_0\rho$ the linked total is $-s(t_0-su)\mathcal A$ using (2a) there. It is set to zero by the same $d=0$ switch. When $b_*=0$ the second normalized primitive is already an old additive character. The independent-$n$ control and the $Z$-control at disjoint places are unchanged, using C29/mixed-control.md with the modified $H$.

On the positive ordered kernel $dz=-s\beta\cup\alpha$. Thus opposite commutators still set both $L$ readings zero and the additive character $z'$ does the same for $L_Y$ by its abelian prescription and forced total. Its independence when needed follows from the positive commutator dual to $y,b_*$ exactly as in ordered-y.md. With $x,w$ dual to $\alpha,\beta$ and $h=[x,w]$ in that kernel,
$$
        L(h)=-s,\qquad L_Y(h)=u,\qquad
                     P_*([w,h])=-s .
$$
Indeed $dP_*(h,w)=L(h)$ and $dP_*(w,h)=0$. The scalar defect term involving $\beta+\delta$ causes no new terminal condition since the initial $Z$ is ordered and its eventual $c\beta$ change has zero scalar value as above. Thus the last triple still adjusts the mixed fourth invariant independently.

For clarity the case $s=-1,u=0$ recovers all $B=0$. The case $s=1,u=0$ covers $B=0$ precisely on the zero slopes, using $t$ chosen to make $B=-rt$ elsewhere. More generally $s=1$ works when $B=0$ precisely on a single slope $r=u$, and $s=-1,u\ne0$ works when no $B$ vanishes by taking $B/t=u$. These assertions concern the tame condition (2) alone and require the corresponding choices of sign to be available at all coupled inputs. They still require the two distinct slope readings and the remaining old first and higher hypotheses, including (1) at three. In particular in the ramified input just described no $u\ne0$ case is asserted. A coupled slope at which both zero and nonzero $B$'s occur is not covered by (2). The separate paired-matching.tex argument has no such slope restriction and uses its own additional prime-value hypothesis.
