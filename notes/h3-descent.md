# H3 at the split level (3,9), cyclic descent

Working calculation, 22 December. This is a conditional finite-module analysis, not a proof that the required rank can be forced. The input is the remaining parameter of cmaxesnine.tex, away from the cases already handled there and in cmaxesdeep.tex.

## 1. The simultaneous projection equations

Over $K=k(\zeta)$ use $q=(1+P)^2/P$, $\overline P=1/P$, where $k$ contains $\sqrt{1-4t^3}$ and $P=(1-D_1)/(1+D_1)$, $D_1^2=-3(1-4t^3)$. Put $\chi=\operatorname{Gal}(K/k)$ also for its quadratic character and choose $k$ retaining the two independent cube classes. Write $\alpha=[q]\in H^1(k,\mu_3)$ and $\psi=[P]\in H^1(k,\mathbf F_3)$, the latter by restriction to $K$ and identification using $\zeta$. Write $L/k$ for the cyclic cubic extension of $\psi$ and $\tau$ for its generator. The following conventions use the ordinary unit coordinates $y^2+a y=x^3$ for $\mathscr E_a$.

In the pure axes the shifts are $-\alpha,\alpha+\psi,\alpha-\psi$ up to exchange. To track the sign, $\mathscr E_a$ has representation $\rho_3\zeta^{-c_a}$, where $\rho_3$ is that of $\mathscr E_1$ and $\zeta^{c_a}$ the Kummer character. This follows by using $y/a,x/a^{2/3}$ on the untwisted curve and transporting the action. In cmaxesell.tex the triangle $a_1=3Y,a_3=1$ scales to $a_1=3,a_3=1/Y^3$, of cube class $q$.  The congruences on the discriminant therefore give the common rotation $\xi=\zeta^{-c_q}$, the inverse on the distinguished coordinate, and the two multiples by $\zeta^{\pm c_P}$ on the others, after interchanging them. The reductions of $w_1,w_2,w_3$ are $u,u+z,u-z$ with $z=(w_2-w_3)/2\bmod\lambda$. The displacement on $(w_1+w_2+w_3)/\lambda$ is $\alpha u-\psi z$. The upper of the projected line cocycle must annihilate this row on every element since the three-element line action has exponent three. Indeed $(g-1)^2\eta_g=0$, and $(g-1)^2$ factors through pairing against precisely this displacement followed by inclusion of its line. Thus in the nonzero upper case the three elliptic projections have labels proportional to $\psi,\psi+\alpha,\psi-\alpha$.

Put $b=qP=(1+P)^2$, $b'=q/P$. The three projected equations on twist $T$ over $K$ require $T$ represented by every pair of $1,b,b'$ times independent cubes. For instance the $\psi$-condition on $\mathscr E_{T/q}$ uses the tangent Kummer $[y]$ and $y(y+T/q)$ a cube, hence $T=q(Px^3+P^{-1}y_0^3)$. The two other conditions use $b,b'$ themselves as labels.

They have simultaneous solutions at
\[
T=\frac{P X^3+\overline X^3}{1+P},\qquad X^3-\overline X^3=Y^3.
\]
Indeed $T=X^3+b(-Y/(1+P))^3$ and
$T=b(\overline X/(1+P))^3+b'(P X/(1+P))^3$.

The Fermat condition on $X$ is a genus-one curve, with $X=1$ allowed. These solutions address the three projections only. In particular neither the mixed projection nor the finite gluing has been established.

## 2. A conditional cyclic descent

One only needs positive rank on the transposed pair $B$, not prescribed rational points, if the packet argument can be made to consume any positive rank on this even packet. Up to $3$-isogeny $\operatorname{Res}_{L/k}\mathscr E_{qT}$ is $\mathscr E_{qT}\times B$: over $k(\zeta)$ diagonalize the regular cubic representation, with the two nonconstant terms exchanged by the negative involution. Thus rank growth over $L$ suffices for this particular input.

Write $E'=\mathscr E_{qT}$, $E=(E')^\chi$, $f:E\to E'$, $g:E'\to E$ for the two versions of $\lambda$, so $fg=gf=-3$ and they are negative adjoints. Write $A_F,B_F$ for their isogeny Selmers over $F=k,L$, with coefficients $\chi,1$. The $A$ side contains the torsion class $\theta=[qT]$ of the rational point $Q\in E'[g]$. Here are simplifying assumptions for the following calculation. They are provisional even before asking for rank growth.

* $A_k=\langle\theta\rangle$, $B_k=0$. All the $3$-primary torsion over $L$ is given by $Q$ on $E'$ and is zero on $E$.
* There are $r\ge2$ places of $k$ ramified in $L$, all split for $\chi$, tame, good and with $\theta=0$ locally, so $E,E'$ have full local $3$-torsion. Call these the witnesses. At every other place assume $L/k$ split or unramified with good reduction away from three.

* Relax all witness conditions over $k$, giving $\widetilde A,\widetilde B$. Assume $\alpha\in\widetilde A$ and that the kernels of the restrictions to the sum of the local $L$-spaces at the witnesses are $\langle\alpha,\theta\rangle$ and $\langle\psi\rangle$ on the two relaxed spaces. In particular $\alpha,\theta$ are independent.

Relative Poitou--Tate gives $\dim\widetilde A=r+1$, $\dim\widetilde B=r$, since both old Selmer spaces vanish at the witnesses. On writing $G=\langle\tau\rangle,\ \pi=\tau-1$,
\[
 A_L^G=\widetilde A,\qquad B_L^G=\widetilde B/\langle\psi\rangle.
\]
For $\chi$ use inflation-restriction with no $G_L$-invariants. In the additive case a lift of $\tau$ in inertia at a witness has third power killed by every local unramified class, killing the only possible transgression. Local conditions pull back exactly to the relaxed ones by the hypotheses.

Over $L$ the Greenberg--Wiles ratio gives $\dim A_L-\dim B_L=3(1+1)-1=5$: the global torsion difference is $-1$ both times and the sum of local dimensions minus invariant dimensions triples, with zero terms at all inert or ramified good places off three. Since the local witness spaces over $L$ have trivial $G$-action, the $G$-fixed members in $\pi A_L,\pi B_L$ belong to the displayed kernels upon restriction to the witnesses. The norm image $\pi^2 A_L$ lies in $\langle\theta\rangle$ by corestriction.

Thus $B_L=B_L^G$ and $\dim A_L=r+4$. In notation $J_i(h)$ for a Jordan block of length $i$ with socle generated by $h$, the only possibility is
\[
 A_L=J_3(\theta)\oplus J_2(\alpha)\oplus\mathbf F_3^{r-1}.
\]
This specifies the generator of the second socle after adding a multiple of the first.

If there is no rank growth and the relevant Tate--Shafarevich groups are finite, write $D,D'$ for their $3$-primary parts on $E,E'$ over $L$. Their counterparts over $k$ vanish by the original two Selmer conditions. Thus the norm vanishes, and $D,D'$ are finite modules over $\mathcal O=\mathbf Z_3[\tau]/(1+\tau+\tau^2)$. The kernels of $f,g$ on them are respectively
\[
          J_2^2\oplus\mathbf F_3^{r-1},\qquad
          \mathbf F_3^{r-1}.
\]
In this situation $D^G$ is the direct sum of the relative local groups at the witnesses, each identified with the two-dimensional inertia reading in $E[3]$. Indeed inflation-restriction has no global ambiguity or obstruction for $E$ and global duality with vanishing $3$-Selmer realizes all readings. At good reduction away from three the local restriction kernel is zero for unramified extensions by Lang; at a witness it is $E[3]$ by reduction to the finite residue group with trivial relative action.

On $E'$ the global $H^2(G,E'(L))$ injects into its local counterpart at any witness where $Q$ is not a norm. Assume such a witness. Thus $D'^G$ is obtained from $2r$ local coordinates by imposing global reciprocity against $Q$ and then dividing by the common global ambiguity $\psi Q$, hence has dimension $2r-2$. The common ambiguity is nonzero on every witness. For use in converting these statements to linear constraints, if $Q$ is locally divisible by three the corresponding ambiguity in local Weil--Châtelet need not vanish: the reading is in $E'[3]$, not in $E'(k_v)/3$. The condition $Q$ not a local norm is needed for the reciprocity functional to be nonzero.

## 3. Why the dimensions and adjunction alone do not prove rank growth

Set $\varpi=\tau-\tau^{-1}$, so $\varpi^2=-3$. For even $n\ge 4$ put $\mathcal O_n=\mathcal O/(\varpi^n)$ with perfect alternating pairing
\[
             (x,y)\longmapsto
             \operatorname{Tr}(\bar x y/\varpi^{n+1})
                     \pmod{\mathbf Z_3}.
\]
This is well-defined and perfect by the different $(\varpi)$, alternating by the odd denominator exponent and $G$-invariant by $\tau\bar\tau=1$. Use the same notation for even $n=2$. For arbitrary even $n,m\ge4$ take orthogonal sums
\[
 \begin{split}
 D&=\mathcal O_n\,h\oplus\mathcal O_m\,a\oplus\mathbf F_3^{2r-2},\\
 D'&=\mathcal O_n\,h'\oplus\mathcal O_{m-2}\,a'\oplus\mathbf F_3^{2r-4}.
 \end{split}
\]

Negate the pairing on the $a'$ factor. Give each pair $b,c$ of short vectors the ordinary form with $\langle b,c\rangle=1/3$, trivial $G$-action. Denote the first such pair in $D$ by $b,c$, and the others by $s_i,t_i$, opposite $s_i',t_i'$ in $D'$. Take $\mathcal O$-linear maps specified by
\[
 \begin{array}{c|ccccc}
  &h&a&b&c&(s_i,t_i)\\ \hline
 f&\varpi h'&a'&\varpi^{n-1}h'&0&(s_i',0)
 \end{array}
\quad
 \begin{array}{c|ccc}
  &h'&a'&(s_i',t_i')\\ \hline
 g&\varpi h+c&\varpi^2 a&(0,-t_i).
 \end{array}
\]
The composites are $-3$. The adjunction $f^\dagger=-g$ holds by the pairings above, with the cross term
$\langle f b,h'\rangle=-\operatorname{Tr}(1/\varpi^2)=2/3=-1/3\bmod\mathbf Z_3$.
The fixed spaces have dimensions $2r,2r-2$. The first kernel is generated over $\mathcal O$ by
\[
        \varpi^{n-2} h-b,\quad \varpi^{m-2}a,\quad c,\quad t_i ;
\]
the second by $\varpi^{n-1}h',s_i'$. This realizes exactly the prescribed Jordan blocks. Moreover $g(D'^G)$ contains $\varpi^{m-1}a$ and excludes $\varpi^{n-1}h$ whereas $f(D^G)=\ker g$.

Thus even two arbitrarily long chains are consistent with these formal constraints. In particular a test that fixes only those dimensions cannot force growth. No assertion is made that this model arises from an actual elliptic curve. Further input, for example control of specific higher pairings, would be needed.
