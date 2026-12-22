# Three middle tests with paired ordered points

This supplies the first-space construction and the correction of the second trial for the approach of C18/one-prime.md. Use the signed diagonal graph of §§102–103, the notation $U,U^*,D,E,\Pi,\Xi,P,G,T,H,J=H^\perp$ of C14/result.md §§1–2,7, and the first-space and comparison hypotheses below. In particular $\mathcal U=H\cap E^\perp$. The assertion about a terminal twist is conditional on the arithmetic assumptions of C18/one-prime.md, including ordinary Schinzel, finiteness and the global first-space realization. We separate the first graph, which does not use the terminal operation, from the sufficient condition on the second trial.

## 1. Old input and the donor count

Use one active split exceptional site $v_*$ of the unipotent type in C14/result.md §3, with $\alpha=\tau=\rho=0,\ \beta\ne0$ unramified, and $y=Z=0$. In this note $v_*$ as a place is distinguished from the first vector $(0,gy)$ by its context. The marked comparison at this place is given at the end of that section. Each of $C(f\beta),C(g\beta)$ there is a nonzero unramified middle class, the latter supplied globally below by $h$. There is one extra projected direction $x_*$ modulo $FD$, with a ramified middle term of nonzero pairing with $\beta$. For any other tame exceptional site with $\alpha=0,\beta\ne0$, use a nonzero unramified scalar digit with direct first plane and pure $g\beta,f\beta$. Indeed the divided first-kernel torsion gives the plane lines, the unramified middle follows from the middle torsion when $\rho=0$, and in this case the normalized inertia-fixed rational construction with a scalar of nonzero first digit gives the marked Kummer as in C29/exceptional.md. Require comparisons giving $y=0$ there and a pure second trial over zero, with $Z$ as chosen. More generally it suffices that every other input satisfies the conditions below. There is no claim here that a suitable exceptional prime exists.

Suppose on the initially retained summands $FD\subset\Pi,\ \Xi\subset FD$, and $P=\Pi/FD$ has the form
$$
                         P=P_f\oplus\langle x_*\rangle,
                      \qquad P_f\subset f(U/D),\quad \dim P_f=m.
                                                               \tag{1}
$$
For instance at the coupled primes the extra direction is on $f$ and the middle cost is nontrivial. Require that the $f$-evaluations of $\tau,y$ on $P_f$ have rank two. Require $g\tau,gy$ pure in the opposite condition. In particular there are no further evaluations on $P$ to impose. Assume $\alpha,\beta$ are scalar first classes killing $G$, and $C(f\alpha)=-[\sigma]$ with $\sigma=\tau+\rho$ in the common norm-one convention. Require
$$
         [\sigma],\quad C(f\beta),\quad C(g\beta)
                               \ \text{independent modulo }E.   \tag{2}
$$
The same argument applies if the first cost has another fixed nonzero normalization.

Here is the application at the original ramified-$\alpha$ wild sites of §103. In each case $\beta\in U_{\rm nr}$, the line of unramified characters, and the intersection of the two inner spaces is $U_{\rm nr}$, by C29/independence.md and C15/wild.md. The $g$-space agrees with the scalar space. For the split sign field $K$ the inner sum has dimension three, all units, and contains the two-dimensional scalar space $D=\langle\alpha,U_{\rm nr}\rangle$. The pure $f$ part is $U_{\rm nr}$. Thus one new projected $f$-direction occurs. Also $\tau$ is outside the inner intersection, so has nonzero $f$-evaluation on this new direction by duality. The marked $y$ belongs to $U_{\rm nr}$ by alocal:deepfull and subtraction of the pure middle $\beta$. It has zero $f$-evaluation. The inner middle over $fD$ belongs to $D$, since one inner space is $D$ itself. Thus $\alpha,\beta$ kill $G$.

For the nonsplit sign with sign field $K(i)$, the full scalar space has dimension three and decomposes into additive $\langle\alpha,U_{\rm nr}\rangle$ and odd $\langle\tau\rangle$ by the nonzero coefficient in alocal:deepfull. The inner spaces have dimension three and are exchanged by the negative involution. Each has zero pure invariant subspace, since their intersection $U_{\rm nr}$ is entirely anti-invariant. Thus the $f$-projection after descent has dimension three, all of the additive local cohomology, with pure part $U_{\rm nr}$. Again there is one extra $f$-direction, detected nontrivially by $\tau$. Here $y=0$. In both cases the pure inner $\beta$ kills the required middle costs and $t_f$ gives annihilation by $\alpha$.

Under the local data of C29/independence.md, (2) follows from those wild sites and the tame coupled sites, together with the exceptional component of $C(g\beta)$. In particular $C(f\beta)$ is zero at the original ramified-$\alpha$ wild sites and $[\sigma]$ is nonzero there. A tame place with $\beta(I)\ne0$ exists because $\beta$ over $\mathbf Q$ is nonzero and unramified at three. It is coupled by the inertia alternatives there. At any such place put $r=\beta(I)/\alpha(I)$, $t=\tau(I)$, $B=b(I)$. The marked comparison requires $y(I)=rt-B$. By C29/tame.md, when the local mark is possible for one choice $t=\pm\alpha(I)$, either sign can be used. One sign gives $y(I)\ne0$. Together with a wild direction as above this gives the rank two in (1). The sign choices to be used simultaneously for the trial correction are given below.

Use the donors of C18/absorption.md at three, with a total missing $f$-dimension of
$$
                                z=m-2 .
$$
For example take $m-2$ copies with $l=1$. A copy with $l=3$ may replace two such copies. They give no new inputs, have $\Delta=0$, retain both $f\alpha,f\beta$ locally, and admit the marked comparison and pure $gD$. Here the notation $f\alpha$ locally retained refers to the plane projection, which is pure on these donors. No contribution to the costs in (2) is added. The common degree schedule has to accommodate these copies. In the supplementary schedule of scalardonors:schedule one may choose a common odd supplementary degree divisible by the copy degrees and all odd parts of the filler degrees, arbitrarily large. At three, after the finitely many specified copies, choose one or two odd-degree zero-excess places of alocal:donors to obtain the required parity and sufficiently large positive elliptic adjustment. Use split copies to fill a remaining even degree. When the supplementary degree is chosen a multiple of the relevant odd degrees these operations may all be made in multiples of that common odd part, choosing the odd-degree filler among the arbitrarily large odd multiples in alocal:donors. As usual the original degrees are retained so the global degree is prime to three. Require the index and initial-scalar hypotheses of the schedule, including availability of the good negative equal decrements to make $d_E=d_B=0$, and reserve one such $r_0$ with zero $\alpha,\beta,y,h,\rho,b$ for C18/one-prime.md. It has $D=0$, middle the full odd local line, and no plane defect or input. This schedule paragraph describes how the new summands combine with those hypotheses.


## 2. One graph, two uses of the last test

The following are the two alternatives. They use exactly the same donor count and section map. At the old places take $h_o$ in $G$ representing $C(g\beta)$, with only the exceptional component nonzero. Add as many split direct supplementary places as in C14/result.md §2 with $\rho_j\ne0$ unramified, $\tau_j$ ramified, $\sigma_j=\tau_j+\rho_j$ middle, and both plane lines $D_j=\langle\tau_j\rangle$. In the supplementary coordinates use $h_j=d_j\sigma_j$ with the $d_j$ row independent of the constant row and the row $c_j=b_j/\rho_j$ if this latter is nonconstant. In the case $b=t_0\rho$ the latter is constant and imposes no new condition. The assumption $\rho\ne0$ is as in aone:mixed. All these supplementary choices use the same compatibility with the line kernel as C14/result.md §2.

* **Three rows on the threefold in each grade.** Use a distinguished direct site with $y=\tau,\ b=u\rho$, regarded as part of the old data, and take $y=0$ on the other supplementary direct sites. The scalar $u\in\mathbf F_3$ is arbitrary when $b,\rho$ are independent and equals $t_0$ if $b=t_0\rho$. Thus $y\notin T$ on the old set. Choose the third additive test $\theta$ to kill $E,\sigma,h,y$ and to detect $C(f\beta)$. If the annihilations at $\alpha=y=0$ and on $gD$ of aone:mixed are wanted, take the test on the coupled and original wild sites with the indicated supplementary extensions. Indeed the independence of $[\sigma],C(f\beta)$ already holds on those sites and $C(gD)$ there is zero.
* **Four rows on the threefold in each grade.** Suppose all $B=b(I)$ vanish at the tame coupled places, and both $r=1,-1$ occur there. Use $y=0$ on the supplementary direct sites. Take the old $y$ so that
  $$
                 C(f\beta)=[-y+c h]\pmod E                       \tag{3}
  $$
  for a fixed $c$. On the exceptional site this is achieved by $c=C(f\beta)/C(g\beta)$. On the coupled sites $y=r\tau$ and $C(f\beta)=-r\tau$. At the original ramified-$\alpha$ wild sites $C(f\beta)=0$ and $y\in E$ by §1. On the added donors these values are zero modulo $E$, and the other old unramified sites may use zero $y$ with first $f\beta$ pure. At the active exceptional site $y=0$ is essential here. Choose any split good $y$-detection pivot with $\rho=b=0$ and $y$ on the common line $E=D$, as permitted. The class $y$ is now in $G$, but $y,\sigma,h$ are independent modulo $E$ by (2) and (3). Let $k\in G$ denote the second middle correction for a trial on $gy$ as in C14/result.md §5. Its coupled values are $r^2\tau$ modulo $E$, and its original wild and active exceptional values are zero modulo $E$. Then
  $$
                 [k]\notin\langle [\sigma],[h],[y]\rangle
                               \quad\text{in }G/E .              \tag{4}
  $$
  Indeed an original wild site forces the $\sigma$-coefficient to be zero, and the two coupled slopes require different coefficients of $y$. Here $[\sigma]\ne0$ on the wild site since $f\alpha$ is not pure there. Choose $\theta$ to kill $E,\sigma,h,y$ and detect $k$. Again it may use only the original wild and coupled summands before supplementary extensions.

In either case extend the old $\theta$ on the supplementary $B_j$-coordinates of C14/result.md §2, killing $\tau$ and $b$ if independent of $\rho$. Its annihilation of $\sigma$ implies that of $\rho$. Use a fresh pair of opposite $B_j$ coordinates with equal $c_j$ for independence modulo $D$, imposing no further conditions. Put
$$
        R=\langle\alpha,\beta\rangle,\qquad
        Y=\langle\alpha,\beta,\theta\rangle .
$$
One has $Y\subset E^\perp$, $Y\cap D=R$. The old readings of $y,\sigma,h$ are independent modulo $E$ in both constructions. The only use of $y\notin T$ in the proof of C14/result.md §2 is to extend the specified test to kill $y$ and to obtain the surjectivity of the old readings subject to killing $y$. Both requirements hold here by the stated independence, (3) and (4).

For precision, let $W=U/D$, $w=\dim W$, $W^0=\ker(\tau,y\mid W)$ and $P_0$ the subspace of $P$ satisfying the two $f$-evaluations. By (1),
$$
                  P_0=(P_f\cap fW^0)\oplus\langle x_*\rangle,
                 \qquad \dim(P_f\cap fW^0)=m-2=z .
$$
Choose a section over $W^0$, with the value above $\theta\bmod D$ given by $\theta$ and with kernel $R$ in $D$. Its full additive image is called $H$. Let
$$
                Z_{\rm def}=FD/(\Pi\cap FD).
$$
All of $Z_{\rm def}$ is on $f$ at the added donors. Choose the section's donor components on the $m-2$ independent $f$-inputs to give an isomorphism to $Z_{\rm def}$, and zero there on the exceptional site's scalar input. Here the section map is $D_M$ of C14/result.md §7. Old inputs are disjoint from $\theta\bmod D$ by the private coordinate, so there is no conflict. The section then has
$$
                         \ker D_M=\langle x_*\rangle .           \tag{5}
$$
The lift of $x_*$ may be chosen with no other old nonsupplementary components. Its cost is detected by $\beta$, since only an extra $FD$-component can change that cost and $\beta$ kills $G$.

Complete the section by the argument of C14/result.md §2, requiring $H$ to annihilate $\sigma,h$, and $b$ if independent. To recall the surjectivity point, the old readings
$$
   E_o,\quad \sigma_o,\quad h_o,\quad
              b_o-\sum c_j B_j^*\ \text{if independent}
$$
are jointly onto on $U_o\oplus\bigoplus B_j$ subject to $y_o=0$, $\tau_o+\sum B_j^*=0$. This follows from the independence modulo $E_o$ above and independence of the two supplementary coefficient rows when used. On the quotient by the readings of the old $D_o$, surjectivity is automatic. Additional fresh $B_j$ directions in the kernel of the supplementary coefficient rows allow the free old $D_o$-values to supply that remaining image. They are disjoint from the inputs used in (5) and from $\theta$. On the supplementary $A_j=D_j$ coordinates use the independent rows $1,d_j,c_j$ as applicable to impose the required annihilations, and the remaining free coordinates to make $H/Y\to E^*$ an isomorphism. This last step is exactly dimensioned since the zero indices give
$$
                     \dim E=w-p+z=w-3,\qquad \dim H=w .
$$
In these formulas $p=m+1$ and $z=m-2$. Consequently
$$
                J\cap E=0,\quad H\cap E^\perp=Y,\quad
          A_E=R,\quad B_E=\langle\tau,y\rangle,\quad J=H^\perp.
                                                                    \tag{6}
$$
The supplementary coordinates also ensure the independence of $\tau,y,h$ modulo $\rho,b$ in the first construction. In the second the same conclusion follows by taking the two supplementary coefficient rows for $\sigma,h$ independent modulo the row of $b$, and using a further old good $y$-detection site with $\rho=b=0$. The Grassmann realization uses the actual unrestricted rows $\alpha,\beta$ and $\rho,b$ as in §2 there. On new graph-switch sites the scalar direct lines apply. In the second construction (3) persists because $y,h$ there both lie on the common middle line. The same direct-sum observation applies to any subsequently reserved detection pivots. At the removable negative site all designated special rows vanish, except $\tau,\sigma$.

## 3. Exact intersections

Write $V=\Pi\cap FH$. By (5) it is generated by $FR$ and a lift of $x_*$. An element $v\in V$ lifts to a $B_P$-row if and only if $C(v)$ is killed by $Y$, since $Y^\perp=J+E$. The lift is unique by (6). Thus $\beta\in Y$ excludes the exceptional input. In the three-row case $\theta$ excludes $f\beta$ and the exact surviving rows are
$$
 B_P=\langle t_e,(0,g\alpha),H_g\rangle,\quad
 H_g=(h,g\beta),\qquad
 A_P=\langle t_f,t_g,(0,gy)\rangle .                              \tag{7}
$$
The $A_P$ assertion follows by the local hypotheses, independence and zero index. This is aone:zerogroups with $j=0$.

In the four-row case (3) gives the additional row
$$
 H_f=(-y+c h,f\beta),\qquad
 B_P=\langle t_e,(0,g\alpha),H_g,H_f\rangle .
$$
Replace $\theta$ by $\mu=\theta+d\beta$ with $d$ chosen to kill the cost of the selected lift of $x_*$. This is possible by the nonzero $\beta$-reading. It preserves $\mu(k)\ne0$ since $\beta$ kills $G$. Now $\mu$ kills $E$ and every cost on $V$. Hence the linear functional on $\Pi$ obtained by pairing $\mu$ with the middle cost extends, with the required opposite sign and metric, to a functional on $FU$ zero on $FH$. Represent it by $\omega\in FJ$. This is exactly the condition for $(\mu,\omega)$ to lie in $A_P$. Therefore
$$
                  A_P=\langle t_f,t_g,(0,gy),(\mu,\omega)\rangle
                                                                    \tag{8}
$$
by independence and zero index. The middle cannot in general be used with $\omega=0$, since it detects $k\in G$.

One may make this graph choice simultaneously with (5) by first choosing $\theta$ zero on the exceptional summand. Then one may take $\mu=\theta$, as that lift has only direct supplementary coordinates beyond the exceptional site, and its middle terms there are in $E$. This is also convenient for the old unramified conditions at the active exceptional site.


## 4. Preferred construction with only two rows, using two copies

This variant supersedes the extra trial requirements of §§2–3 when a second active copy is available. Use the hypotheses of §1 on the ordinary places, including rank two on the ordinary $f$-evaluations of $\tau,y$, an original ramified-$\alpha$ wild place, and a tame coupled place with $\beta(I)\ne0$. The first spaces obtained are exactly (4) of C15/paired.md §5. In particular **no condition on $b(I)$** at coupled places is required. This argument does not use either of the threefold primary computations of §§2–3.

Keep two copies $v_1,v_2$ of the same split exceptional field with $\alpha=\tau=\rho=0,\ \beta\ne0$, identical normalized data and $\tau=0$ on both. The local first space on each, in the reduced norm-one coordinates, is
$$
          z^\perp\otimes{\rm unr}+\langle z\rangle\otimes{\rm ram},
              \qquad z_e z_f z_g\ne0 .
$$
Use the two different **actual** old comparisons of C29/exceptional.md §1. On $v_1$ use $y=-(z_e/z_f)\beta\ne0,\ Y=W=0$. On $v_2$ use $y=0,\ Y=(z_e/z_g)\beta$, with $Z=W=0$ if desired. The first comparisons differ only in choices of lifts of the same mark. There is no requirement that their odd scalar classes agree, since the two completions will be distinct places of the working field. Both lift through all required precisions, using the rational inverse of Frobenius minus one on inertia invariants. The class $gy$ is impure at the first copy and there is no trial above it.

The usual common-degree prescription can include the extra copy. For instance add three copies of the chosen split local extension in the supplementary degree, using only the first of them as the additional active site. On the other two take a nonzero unramified scalar digit. The middle torsion and the two split plane torsions give three pure unramified axes there. The same inertia-invariant graph vector as for $v_2$ gives an actual marked comparison on these sites, since the unramified twist does not change inertia invariants and Frobenius minus one remains invertible on their rational span. The remaining supplementary degree can be taken divisible by three, filled with split unramified extensions killing the unramified additive characters and the unramified $\rho$, using a nonzero unramified scalar digit again. Equivalently use further multiples of three copies when permitted by the degree schedule. This is a local choice at a split tame prime, where the first-index contributions are unchanged. The degree at this prime is coordinated with the other completions as in §1. The mixed character $h$ of the preceding sections is **not imposed** anywhere.

The old projected input space is now
$$
                P=P_f\oplus\langle x_1,x_2\rangle,\qquad p=m+2 .
$$
Here $x_i$ is the input at $v_i$ with ramified plane proportional to $(z_f,z_g)$. The two $f$-readings $\tau,y$ have rank two on $P_f$. The $g\tau$ reading vanishes, while $gy$ detects $x_1$ and kills $P_f,x_2$. The simultaneous kernel of all four plane readings is therefore
$$
                   P_0=(P_f\cap fW^0)\oplus\langle x_2\rangle .
$$
Use $z=m-2$ missing directions on $f$ from the pure-$gD$ donors of C18/absorption.md, exactly as in §1. Then $p-z=4$. The section prescription of §2 still applies, sending $P_f\cap fW^0$ isomorphically to the space of missing $f$-directions, and sending the single scalar input at $v_2$ to zero there. Consequently $\ker D_M=\langle x_2\rangle$, and as before $\beta$ detects its middle cost. The values on the remaining inputs of the section are unrestricted by this step.

For the odd readings the precise independence needed is
$$
                [\sigma],\quad [y],\quad C(f\beta),
                          \quad C(g\beta)
                       \text{ independent modulo }E.             \tag{9}
$$
To check this, at $v_1,v_2$ we have $E_v=0$ and
$$
         C(f\beta)=-(z_f/z_e)\beta,\qquad
         C(g\beta)=-(z_g/z_e)\beta
$$
on each. Furthermore $\sigma_v=0$. Subtraction between the two sites forces the coefficient of $y$ in any relation to vanish. The original ramified-$\alpha$ wild site forces the coefficient of $\sigma$ to vanish, since both $\beta$-costs are zero and $\sigma$ is nonzero modulo $E$ there. At the coupled site with $\beta(I)\ne0$ only $C(f\beta)$ remains and is nonzero. Finally either exceptional site detects $C(g\beta)$. This proves (9). On ordinary $f$-inputs only rank two of $\tau,y$ was used. In particular it is immaterial whether $y/\tau$ at the coupled places equals $\beta/\alpha$.

Choose old tests $\theta_f,\theta_g$ killing $E,\sigma,y$ and evaluating as the two coordinate functionals on $C(f\beta),C(g\beta)$. This is possible by (9). We do **not** insist that they kill $\beta$ at each site separately. At the copy $v_2$ such an extra requirement could make the construction impossible. The paired ordered points are what removes that requirement in the terminal calculation. On new supplementary direct sites with $\rho_j\ne0$ use $y=0$, and extend each test in the $B_j$-directions to kill $\tau$, and $b$ if independent of $\rho$. Annihilation of $\rho$ follows. Give them disjoint private coordinates so their images modulo $D$ are independent of one another and of every old section input. Put
$$
                     Y=\langle\alpha,\beta,\theta_f,\theta_g\rangle .
$$
Use the graph completion of §2 with the $h$-constraint deleted. The old readings are onto by the independence of $\sigma,y$ modulo $E$ in (9), with the separate supplementary rows handling $b$ and $\tau$. The constrained old section values still come only from $P_f\cap fW^0$, the input at $v_2$, and the prescribed two test lifts. They do not obstruct the supplementary completion. The dimension is now
$$
                     \dim E=w-p+z=w-4=\dim H/Y .
$$
The result is $J\cap E=0$, $H\cap E^\perp=Y$ and the same two scalar groups in (6). The odd class $y$ is independent of $\tau,\rho,b$ by subtraction between the two exceptional summands, where all other data agree. Independence of $\tau$ modulo $\rho,b$ is supplied by the direct supplementary sites.

As in §3 the only projected input surviving before the middle tests is $x_2$, and $\beta$ removes it. Both remaining costs $C(f\beta),C(g\beta)$ are independently detected. Thus the exact spaces are
$$
 \boxed{\quad
   A_E=\langle\alpha,\beta\rangle,\quad B_E=\langle\tau,y\rangle,
   \qquad B_P=\langle t_e,(0,g\alpha)\rangle,\quad
   A_P=\langle t_f,t_g\rangle,\quad
   \mathcal U=Y.\quad}                                            \tag{10}
$$
Indeed the last opposite threefold equality follows already by torsion and the zero index. At the auxiliary and terminal sites of C18/one-prime.md the two extra test readings remain independent since the special costs are zero on the new summands and the additive characters retain their old values. At the reserved good negative site take the zero comparisons and $y=0$, with $\tau$ ramified. There is no longer any $h,\nu$ or mixed input to preserve there. Auxiliary switches may arrange the $\beta$ test before the paired operation, preserving all this data by the frozen rule.

Now apply precisely the terminal argument of C15/paired.md §5. After the two ordered scalar points, $\beta$ is genuine by the one-dimensional scalar parity argument. Both remaining middle tests are paid independently by $\lambda^2 f\beta,\lambda^2g\beta$ on the two planes. There is no need for a second trial on $gy$, no odd-odd commutator at the unknown terminal prime, and no fourth-letter prescription. In particular this case avoids the earlier issue with the independent second middle correction.

**Scope.** This construction requires the existence of the exceptional tame prime, the prescribed ordinary summands, a global arithmetic schedule realizing these local choices, and the assumptions of C15/paired.md §5, notably the paired prime and finiteness assumptions. The presence of an exceptional prime is not deduced from $\alpha,\beta$ being independent. The local donors in this version are only the zero-input $f$-defect donors of C18/absorption.md. The lower-degree flexible inputs are unnecessary.
