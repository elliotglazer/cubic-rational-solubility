# A larger fixed block and an unlimited source of rank from the second digit

Note, 21 December 2026. This refines §§2–3 of fano-neighbor.md. The reduction in fano-neighbour.md uses the same convention. It concerns a line action which is a 3-group with independent nontrivial cyclotomic sign. Neither primary-pairing control outside the block nor the final Kummer conclusion is asserted here.

## 1. Coefficients and the filtered primary entry

Let $G=S\times\langle\chi\rangle$ be the joint quotient of the line and sign actions, $L_0$ its splitting field. Write $M=J[\lambda]$, $T=\chi T_3(J)$, $T/\lambda T=M$. Let $U\subset M$ be a totally isotropic subspace stable under $S$ and all first digits over $L_0$. In this note
$$
      L=U^\perp,\qquad R=M/U,\qquad Q=M/L .
$$
Use the gauge of fano-neighbor §1, so every semilinear matrix sends the chosen free summand $\widetilde U$ lifting $U$ into $\widetilde U+\lambda^2 T$. We have a Galois-stable subgroup
$$
 W=\lambda^{-2}\widetilde U/\widetilde U
       \ \subset\ J[\lambda^2]
$$
where the displayed Tate lattice is untwisted by $\chi$ when passing to actual torsion, and the expression means its image in the ambient torsion. Thus $0\to U\to W\to U\chi\to0$ is the restriction of
$$
       0\to M\to J[\lambda^2]\xrightarrow{\lambda}M\chi\to0 .
$$
Importantly it is $J[\lambda^2]$ on the unmodified side here. Write $u:J\to D=J/U$, $v':D\to C=J/W$ for the two successive quotients. Thus $\ker v'=U\chi$.

Let $B$ be the negative Selmer in $H^1(k,M\chi)$ for $J^\chi\to J$. Write $B_U,B_L$ for its pulled-back conditions on $U\chi,L\chi$ respectively. They inject into $B$ by the independent sign, since the corresponding quotient modules after twisting have no global invariants. Use the normalized symmetric pairing $\beta$ on $M$ and the primary Cassels–Tate form $C_B$. The following formula is valid up to one common nonzero factor fixed by the normalizations.

For $x\in B_U$, $y\in B_L$, lift $x$ globally by any normalized continuous cochain $X$ with values in $W$. Then $dX$ has values in $U$, so $\beta(dX\cup y)$ is **identically zero**. At every place $w$ choose a local Kummer lift $X_w$ of $x_w$ in $J[\lambda^2]$, correcting by a coboundary to project to the chosen representative in $M\chi$. This is possible by choosing a local point on $J$ and dividing it by $\lambda^2$. Modulo $U$, the difference $X_w-X$ gives a well-defined cohomology class
$$
        s_w(x)\ \in\ H^1(k_w,R) \pmod{\operatorname{im}\mathcal L_M(w)},
$$
where $\mathcal L_M$ is the positive local isogeny condition. In fact the local choice of the lift with fixed projection changes the difference by that local condition. To see this directly, the kernel on Kummer images of the map for the two-layer sequence is induced by the Kummer image of $J^\chi(k_w)$ under the first isogeny. Corrections lifting a coboundary differ by a local torsion Kummer and give the same coset. The image of the arbitrary global lift in $J[\lambda^2]/U$ is uniquely determined by $x$, equivariantly. Replacing $x$ locally by a cohomologous $U\chi$-valued representative makes no change to the coset.

The isogeny Cassels–Tate formula therefore reads
$$
 C_B(x,y)=\pm\sum_w\operatorname{inv}_w
               \big\langle s_w(x),y_w\big\rangle,                    \tag{1}
$$
with the natural local cup pairing of $R$ against $L\chi$. There is no global term, by the vanishing of the differential paired with $y$. This is the ordinary cochain formula for the above length-two exact sequence with Kummer structures, cf. [Morgan–Smith, Definition 3.2 and Proposition 3.3](https://arxiv.org/pdf/2103.08530#page=11), using the principal polarization to identify the second variable. The image of $\mathcal L_M$ annihilates the pulled-back condition on $L\chi$, and is *exactly* its annihilator by local duality.

At each place the left kernel of the resulting local form on the pulled-back conditions is therefore
$$
           \{x_w:s_w(x)=0\}=\mathcal L_{v'}(w).                       \tag{2}
$$
Indeed vanishing of the coset allows the lift to be corrected by a local Kummer in $M$ so that it lies in $W$ modulo a coboundary, hence in $W$ after correcting a representative. Equivalently $x_w$ has a lift in $H^1(k_w,W)$ which maps to zero in $H^1(k_w,J)$. The condition is precisely that $x_w$ come from $C(k_w)$ under $v'$: these are the projections of the Kummers for $v'u$. Conversely such a lift gives zero. In particular at old sign-split places the local rank is $\ell_U(w)-\ell_{v'}(w)$ in the notation of fano-neighbor, and the sum of these local ranks is $\Delta_u-\Delta_{v'}$. Passage to global classes still needs a localization argument. At good unramified places outside the residue characteristic three the local form is zero by unramifiedness.

## 2. A computable second digit

Write the linear blocks of the semilinear action in a splitting of $T$ starting with the lifted $U$. Its block from $\widetilde U$ to the complement is divisible by $\lambda^2$. Denote that block divided by $\lambda^2$, reduced modulo $\lambda$, by $d_g:U\to R$. Put
$$
                   b_g=d_g\rho_U(g)^{-1}\in\operatorname{Hom}(U,R).
$$
Then $b$ is a cocycle: multiply the semilinear matrices and note that $\lambda^2=-3$ is fixed. The action on the coefficient space factors through $S$ with trivial cyclotomic sign. The restriction to $G_{L_0}$ is an additive character with values in this space. The block there is independent of the scalar twist because the twisting scalar is 1 modulo $\lambda$ and acts on every coordinate equally. For the argument it suffices to fix the gauge. For the bottom line $U=Z$ of the rotations, this is exactly $b$ of (8) in fano-neighbour; the top component vanishes by the norm.

At a good auxiliary prime $q$ away from three, having trivial line Frobenius and negative sign, ramify the scalar cubic twist with exponent one. All statements about $b$ use the pre-twist action or equivalently the post-twist action. The resulting negative local image is full and is identified by evaluation at a tame inertia generator with $M$. For $x_w$ with inertia $m\in U$ and $y_w$ with inertia $e\in L$, (1) at this prime is
$$
                    \epsilon_q\,\beta(b_{\operatorname{Fr}_q} m,e),
                         \qquad \epsilon_q\in\mathbf F_3^\times .     \tag{3}
$$

Here is a direct check. Use $P=\lambda^{-1}\widetilde m$ on the actual torus, with the sign convention above. The point is fixed locally. Lifting its Kummer by $Q_0=\lambda^{-3}\widetilde m$ gives
$$
          gQ_0-Q_0=\lambda^{-3}(g\widetilde m-\widetilde m)
                         \quad\text{in the torus},
$$
where inside the parentheses one uses $T$, since the sign of $\lambda^{-3}$ cancels the sign change of the lattice. The projection of this cocycle to $M\chi$ lies in $U\chi$ and has inertia a fixed nonzero scalar times $m$, coming from the scalar twist. All $x_w$ arise thus, since $H^1(k_q,U\chi)$ is identified with its inertia readings. Upon subtracting the lift in $W$ and reducing modulo $U$, the remaining $R$-class is unramified (inertia acts by a scalar) with Frobenius value $b_{\operatorname{Fr}_q}m$. Local cup product against $y_w$ gives (3). This computation uses all of $L$, not merely $U$: for a bottom line, testing only $U$ would miss this entire rank.

## 3. Simultaneous global rank gain

**Proposition.** If $b|_{G_{L_0}}\ne0$, the rank of $C_B$ restricted to $B_U\times B_L$ can be made arbitrarily large by scalar twists supported at fresh negative-sign primes with trivial action on all lines and locally cubic at any previously protected finite set. In fact one can do this simultaneously for any finite number of such $U$.

The finite quotient recording the line action and the values of one or several $b$ is a 3-group: use the semidirect product of $S$ and the corresponding additive coefficient spaces. Adjoin the independent sign to this quotient, calling the resulting direct product $\mathcal G_b$. Let its fixed splitting field be $L_b$. At an element over the line identity and negative sign, one can prescribe the nonzero reading of $b$ occurring in the hypothesis. Indeed take an element of $G_{L_0}$ giving that reading and multiply its image by the pure negative involution in $\mathcal G_b$.

For each required $U$ choose as many negative-sign, line-identity primes with nonzero $b_U$ as desired by Chebotarev, outside the protected set. Choose them in inverse pairs including the old ray quotient modulo cubes in the specification, using actual inverse elements in the compositum. Both members still have nonzero $b_U$. This achieves trivial total old ray reading. Let $\mathcal Q$ be the union of these primes. Enlarge the original protected set $\Sigma$ *beforehand* to include all old bad and ramified places, the archimedean places and all above three.

We claim that arbitrary inertia values on $\mathcal Q$ in $U\chi$ and $L\chi$ respectively are realizable in $B_U,B_L$, with zero classes at $\Sigma$, subject to at most
$$
             c_U=\dim H^1(\mathcal G_b,Q),\qquad
             c_L=\dim H^1(\mathcal G_b,R)                              \tag{4}
$$
linear conditions, upon allowing extra negative-sign, line-identity primes where **all** $b$ vanish. The two bounds are independent of the number of primes already selected.

To see this, take the finite spaces of global classes in $Q$ and $R$ unramified outside $\Sigma\cup\mathcal Q$. A class not inflated from $\mathcal G_b$ restricts nontrivially to $G_{L_b}$. In a finite quotient carrying its cocycle, enlarge the pure negative involution to an involution with zero reading, which is possible since the extra kernel is a 3-group and the involution acts trivially on the coefficient module. Multiplying by a detecting element of $G_{L_b}$ gives a negative-sign, line-identity Frobenius with every $b$ zero and nonzero class. Use inverse pairs again with the old ray condition, and choose enough such auxiliary primes $\mathcal T$ to detect every noninflated class, for all modules in the finite list.

For clarity, apply global duality with prescribed local conditions at $\Sigma\cup\mathcal Q$, full at $\mathcal T$, unramified elsewhere. Equivalently compare the structures with zero and full conditions at $\Sigma\cup\mathcal Q$. The annihilator of the attainable local values there consists of restrictions of dual classes with zero condition at $\mathcal T$ and unramified outside $\Sigma\cup\mathcal Q\cup\mathcal T$. Zero at $\mathcal T$ implies unramified there too. The preceding choice of $\mathcal T$ thus reduces the annihilator to inflations, proving (4). The duality modules are exactly $Q$ and $R$ since the target modules were $U\chi$ and $L\chi$.

Take the scalar twist of valuation one modulo cubes on $\mathcal Q\cup\mathcal T$, locally cubic at $\Sigma$ and everywhere else of valuation zero modulo cubes. This exists by the inverse-pair ray prescription. At the new sites the negative local structure is full, including on both submodules. At the extra sites $\mathcal T$, formula (3) gives zero. At the old sites the chosen classes are zero. Hence (1) on these subspaces is the sum of (3) over $\mathcal Q$. Its rank is at least
$$
       \sum_{q\in\mathcal Q}\operatorname{rank} b_{\operatorname{Fr}_q}
                            -c_U-c_L .                                \tag{5}
$$
Indeed on the unrestricted direct sums the rank is the indicated sum, and restricting either input costs at most its codimension. This proves the proposition. The argument permits additional line-identity negative-sign primes with vanishing $b$ if more PT requirements must be imposed.

## 4. Relevance to the deficiency

Each of these fresh inert primes adds zero to the local height-and-invariant term for $\mathcal D_U$ in fano-neighbor (1)–(2): there is trivial line action, the positive local image on $M,Q,R$ is zero, and the fixed dimensions add. The positive Selmer spaces on $M,Q,R$ can only shrink, so their net contribution to the defect stays bounded above by a constant independent of the number of new primes. The adjusted-reading corrections are also bounded by fixed module dimensions. Thus (5) overcomes an arbitrarily large finite deficit for every isotropic $U$ admitting this test. This is a rank statement only. It does not claim that simultaneously available perturbations outside these blocks meet all required alternating conditions.

For a stable $U$ failing this second test, $b$ inflates from $S$. In the rotation bottom-line case, $b$ is a linear function of the rotation exponents. The same calculation at a support-one inert prime uses $e\in L^g$, and reads $b_g$ modulo $(g-1)R$. In particular for rotations it is the projection of $b(e_i)$ modulo the axis $e_i$ itself after identifying the middle quotient. A support-one prime has a positive dimension cost in fano-neighbor (2), so that observation alone does not provide unlimited net gain. No assertion about arbitrary two-layer reducibility of the Fano family is made here.
