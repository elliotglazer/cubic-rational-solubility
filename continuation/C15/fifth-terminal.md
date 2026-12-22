# The two terminal totals for a fifth comparison

Use the notation and the still conditional fifth coefficient identity in C14/fifth.md. This note verifies compatibility of the terminal Frobenius prescriptions, including the case of linearly dependent odd directions. It also records sufficient local tests for the orthogonality in (3) there. It does not remove the index obstruction of C18/excess.md.

## 1. Before the ordered point

Write
$$
   \delta=A\alpha+B\beta,\qquad
   w_1=b+h\rho,\qquad w_2=\psi-hb,\qquad
   \mathcal W=\langle w_1,w_2\rangle .
$$
Here $\psi=C_{gg}$ is the normalized third digit. It is an odd character since both the first row and column linking $g$ are zero and the normalized second $g,g$ digit is zero. The sign field is the original quadratic extension. We work with the ordinary first-group and detection hypotheses for the ordered $y$ argument. In particular $\tau$ is independent of the fixed terminal zeros, and all elementary data of either sign are available on the positive group with the usual line restrictions.

Choose a basis of $\mathcal W$, omitting redundant members. Reserve as many fresh direct split places as its dimension, with
$$
    \alpha=\beta=\gamma=y=0,\qquad
    \tau\text{ ramified},\qquad \rho,b,\psi\text{ unramified}.
$$
Take the Frobenius readings of the chosen basis on the new sites to form an invertible matrix. There is no restriction that $\rho\ne0$ on these particular sites. These choices are possible by elementary positive Chebotarev before constructing the scalar, with $\gamma$ assigned zero, since the line characters are additive and $\mathcal W$ is odd. Use separate direct sites for the other graph prescriptions and a $y$-pivot with $\rho=b=\psi=0,\ y=\tau$. This ensures that $y$ is independent of $\mathcal W$. If $\psi$ has to be kept fixed as a graph character, the same elementary prescriptions include its Frobenius readings.

At each reserved site use
$$
            m_v=Y_v=W_v=0,\qquad Z_v=c_v\tau_v .
$$
The scalar point with first letter zero and this second letter is obtained by multiplication by $\lambda$. Its only effect on the unshifted comparison is a pure last-plane $fZ_v$. The correcting trial $V$ at the site is $\lambda g Z_v$. Thus it has a local continuation using $\lambda$ times the $g$ torsion comparison multiplied by $c_v$, and $c_g=0$ in C14/fifth (3) since the normalized second $g,g$ digit vanishes. The middle of that continuation can change with $c_v$. The local congruence for $L$ must therefore be imposed after this choice. The same requirements apply when $\psi$ is nonzero there. The scalar and middle terms at $\alpha=\beta=0$ and the $G_\gamma$ fourth test are unchanged. Compute the other ordinary $Y,m$ gauge targets only after the $Z_v$'s have been selected.

Choose $dR=\beta\cup\alpha$ over the old ramification set. This is possible by split scalar isotropy, nonsplit degree-two vanishing and degree-two injection. Prepay the old scalar test
$$
   \mathcal A=\sum_{\rm old}\operatorname{inv}_v
      \{R\cup\tau+\beta\cup(Y_v-(\tau\alpha))\}=0               \tag{1}
$$
by the $d=0$ auxiliary operation of ordered-y.md (2a), using the $\alpha,\beta$ commutator at the first prime. In this sentence $d=y(p)$, not the differential. This switch has $y=0$ on the new sites, so the local $V$ and all old third variations are zero there. The $\beta$ gauge is unchanged. Preserve the $\alpha,\gamma$ and $\beta,\gamma$ readings whenever required. Use $\psi=0$ on the new sites if needed. As in ordered-y.md, (1) is a calculation with old selected letters before obtaining a genuine point over $\alpha$.

## 2. Normalization with no dimension assumptions on the two odd rows

For $L,I$ in C14/fifth §2 put
$$
 \begin{split}
 z_1&=L-(y w_1)-A\alpha^2-B R,\\
 z_2&=I-(y w_2)-B\beta^2+A(\alpha\beta)+A R .
 \end{split}
$$
Products in parentheses are pointwise. Directly from
$dL=-y\cup w_1+\delta\cup\alpha,\ dI=-y\cup w_2+\delta\cup\beta$
one obtains
$$
                         dz_i=w_i\cup y .                        \tag{2}
$$
In particular the old tests
$$
       S_i=\sum_{\rm old}\operatorname{inv}_v
          \{z_i\cup\tau+w_i\cup(Z_v-(\tau y))\}                  \tag{3}
$$
are locally closed and invariant under a common frame change, by (2). They are unchanged on adding an old additive character to $L$ or $I$, by reciprocity. A relation among the $w_i$'s gives the identical relation among the $S_i$'s: the same combination of the $z_i$'s is an old additive character. Vary the direct $c_v$'s of §1. Their variation on (3) is the matrix of the pairings $\operatorname{inv}_v(w_i\cup\tau_v)$, of rank $\dim\mathcal W$ by construction. Set both (3) to zero. This works in all three dimensions $0,1,2$ of $\mathcal W$.

Now impose the required $L$ cosets in C14/fifth (3), then the normalization of $I,J$ for $B_*=dP_*$. This uses precisely the old hypotheses of C14/fifth §3 on Poitou–Tate, the local zeros and the two systems of detectors. These choices preserve (1) and (3). The old contribution to the fifth invariant itself may change. It is evaluated with these final choices and will be adjusted by the last commutator.

## 3. Terminal representatives and the last commutator

As in ordered-y.md let $L_y$ be the stabilizer field of sheet zero of the ordered cubic and $G^+=G_{L_y}\cap\ker\chi$. The $z_i$'s are additive characters on $G_{L_y}$, since the cocycle $y$ is zero on this subgroup. For each independent $w_i$ use an absolute positive commutator dual to $w_i,y$ to see that the corresponding $z_i$ is independent of all elementary readings on $G^+$. These commutators lie in $G^+$ though their factors need not. Dependent combinations of the $z_i$'s are old additive characters. Thus impose $z_i(p)=0$ in the initial abelian prescription at $p$. The required product in $G_{L_y}^{\rm ab}$ determines $q$ up to commutators as in aone:criterion.

Prescribe the usual scalar primaries and all the available $Y,m$ gauges, omitting the one test reserved for the active $W$ correction. Use the terminal vanishing of $\alpha,\beta,\gamma,\rho,b,\psi,y$ on the representatives, with the same nonzero twist residues at $p,q$. The ordered $Z$ is zero at $p,q$, and use zero ordered targets at the detecting prime $o$. The ordinary scalar argument gives a genuine $\alpha$ with matched $Y$ and the true ordered $y,Z$. The reciprocity calculation of ordered-y.md §3 now gives
$$
       R(p)+R(q)=0,\qquad z_i(p)+z_i(q)=0 ,
$$
from (1) and (3) respectively. As before these are forced compatibility statements on any realization of the lower data by the norm-plane theorem, so may be used in choosing the final representatives. Apply opposite powers of an $\alpha,\beta$ commutator inside $G^+$ to set $R(p)=R(q)=0$ individually, preserving every lower total and the abelian product. It follows that $L=I=0$ on both representatives. The terminal $Q_*$ terms of C14/fifth vanish since $y=\alpha=\beta=Z=0$, $L=I=0$, and the scalar exchange has zero invariant there as in ordered-y.md §4. The $W_Zr$ term uses $Z=0$. The local pairing on the left side is zero since $V$ is zero through both letters. At $o$ all old data split.

On $G^+$,
$$
       dP_*=L\cup\beta+I\cup\alpha+a\beta\cup\alpha
                                      -\delta\cup(\alpha\beta).
$$
Let $x,s$ be positive elements in $G^+$ dual to $\alpha,\beta$. For $c=[x,s]$, using $[g,h]=gh(hg)^{-1}$, one has
$$
                L(c)=B,\qquad I(c)=-A .
$$
Thus $P_*([s,c])=B$, $P_*([x,c])=-A$. Either suffices if $\delta\ne0$. If $\delta=0$ and $\mathcal W\ne0$, take instead $c=[u,v]$ for absolute positive elements with $y(u)=1,\ y(v)=0$, vanishing additive readings, and $w_i(v)\ne0$ for one $i$. Then $c\in G^+$, $L(c)=w_1(v), I(c)=w_2(v)$. Bracket with $s$ or $x$ as appropriate. In the case of a nonzero coupled $b(I)$ and $\rho=0$ there, $w_1\ne0$ is automatic. The resulting triple kills every elementary character and every primitive of a product of elementary characters. It is a commutator over $L_y$, so multiply just the $p$ representative by its powers. As before $P_*$ has conjugacy-invariant readings on the representatives because $L,I,\alpha,\beta$ all vanish there and $P_*$ is additive in sign. Thus the final $-\tau'\cup P_*$ term can be set freely while preserving every listed earlier prescription.

## 4. Coupled signs and local two-letter reductions

Here are useful sufficient tests for the stronger $c_g$-orthogonality in C14/fifth (3).

* At the active place of that note, the unramified choices permit an unramified continuation, so the difference pairs trivially with the unramified scalar line. At another split rank-one place with $\tau\ne0$ unramified take $y=Z=0$. The trial there starts at order one. Every threefold first vector over the unramified line has a lift unramified through two letters by C29/toric-lifts.md (2): $n\ge3$ and $\pi-1$ has valuation one, so the forced inertia coefficient is divisible by $\lambda^2$. This suffices after multiplying by $\lambda$.
* On a direct site with $\alpha=\beta=y=0$ the $Z=c\tau$ argument of §1 applies, with no condition on $\psi$. On a direct site with nonzero $y=c\tau$ and $\rho=b=\alpha=\beta=0$, arrange $\psi=0$. The $g$-torsion trial multiplied by $c$ has third $g$-difference $c\psi$; adding $\lambda$ times a suitable $e$-torsion to realize $hy$ has no third $g$ effect since $b=0$. For an additional scalar second-letter change on this ramified line use $\lambda$ times $g$ torsion. New sites with $y\ne0$ should meet this $\psi$ requirement, or supply the analogous local vanishing independently. If retaining the extra odd character $\psi$ in a graph operation, the $D$-values on supplementary direct places can impose the additional linear constraint by taking unramified readings of $\rho,b,\psi$ spanning their actual independent rows. The first dual tests use separate private pairs of identical type. Any projected scalar rows prescribed before realizing the graph must already annihilate $\psi$, as holds for opposite copies with equal old readings.
* At a split site over three with $y=Z=0$, suppose $f\delta,g\beta$ are pure first Kummers and **every** $g x$, $x\in D$, has a two-letter lift with scalar $g$ entries and zero $f$ entry, allowing a middle. Then the required $c_g$ annihilates $D$. Indeed divide $V$ by $\lambda$ here. Its first row is $f\delta-a g\beta$. Pair a two-letter continuation with the specified two-letter lift over $g x$. At order one, subtract the corresponding scalar two-letter pairing of $x$ with $-a\beta$. The first digit acts on the $g$-axis exactly as on the scalar, and the off-axis second entries on the testing lift pair only with the zero first middle. The remaining invariant is $\operatorname{inv}(x\cup c_g)$, up to a common nonzero unit. This proves the assertion without prescribing any particular second $f$- or middle entry. Over a sign extension the same full test there suffices, by restriction and transfer. On split original ramified places use the full $g$ assertion of alocal:deepfull, under its hypotheses, with $y=Z=0,\ \beta$ unramified and $A=0$, so $f\delta$ is pure. For $\alpha=\beta=y=Z=0$ the zero trial suffices. For nonzero unramified $\alpha$ at the border one can use the full assertion of alocal:sym under the hypotheses of C18/paired-delta §5. For an unramified $\beta$ at $\alpha=0$ and two deep gaps, the split $K=\mathbf Q_3(\zeta)$ case with coefficient $C=[\zeta]$ and external $g$ has equal spaces of dimension two with nonzero $\tau$. The inner-disk and alternating-discrepancy argument of wild.md, §2, then gives the required full $g$ assertion. This last option supplies the local comparison only; the external-axis index restriction in C18/excess.md continues to apply.

For the coupled inputs put $d=b(I)/\tau(I)$, $r=\beta(I)/\alpha(I)$ and $s=y(I)/\tau(I)=r-d$. Suppose some slope $r_*\in\mathbf F_3$ has no occurrence with $d=0$, counting a required original wild zero reading as $r=0,d=0$. Choose $h=\pm1$. At each nonzero $b(I)$ use the scalar sign giving $d=h$ if $r\ne r_*$, $d=-h$ if $r=r_*$. Then $d^2-hd$ is zero away from $r_*$ and $-1$ there. Hence
$$
       d^2-hd=(r-r_*)^2-1,\qquad
       r^2-d^2=(1-r_*^2)+(-r_*-h)r+h s.
$$
Take $A=1-r_*^2,\ B=-r_*-h$. This handles even two sites at a common slope with one zero and one nonzero $b(I)$, provided the sign choices and rank conditions are otherwise available. If the wild zero reading is counted, then $r_*\ne0$ and $A=0$ as needed above. The argument fails when all three zero-$b(I)$ slopes occur, since no affine function of $r$ equals $r^2$ on all three. It does not assert that the selected signs preserve the independent $f$-readings or exclude the unwanted plane rows; these must be checked separately.

This establishes the terminal controls conditionally. The full fifth pairing, the index schedule, all wild comparisons and the matching of the required first groups must be verified for any intended application.
