# Audit notes on relative lifts and the last local congruence

21 December 2026, research draft. This supplements [jet.md](jet.md) §§1–8. The finite-precision argument is conditional on the stated monodromy, old marking, exceptional-map and exponent hypotheses. Its conclusion concerns a particular auxiliary lattice and a Prym quotient. It does not imply the full cubic-surface result in isolation.

## 1. Relative duality and mixed coefficients

The relative cochain convention is $D(X,c)=(dX,\mathrm{res}\,X-dc)$. For a residual module $V$ on $G_{k,S}$ one can use [Lim, Definition 4.2.1 and Theorem 4.2.6](https://arxiv.org/pdf/1104.1484#page=27) for the compact-support cone and its duality with ordinary cohomology on $V^*(1)$. At odd order Tate modification at infinity has no effect on this degree-two calculation. Adding a prime with $\chi(s)=1$ and $s=-1$ on $V$ contributes no residual local cohomology by Tate duality and Euler characteristic. The unramified local condition there is also zero, so restricted global cohomology in degrees one and two is unchanged. The relative pairing may include those primes. The same assertions for a finite filtered module follow when every graded piece is one of these acyclic modules.

Here is a local calculation justifying the nonempty-subset rule in §4. Use the squarefree ring in earlier directions and write $\Psi$ for the older action. At an old place let $P=\widetilde p+d_\Psi c$ for the transported prescribed local cocycle $\widetilde p$. Introduce a last square-zero variable $w$ with action factor $1+wB$, where $B=db$ locally. The new target is $(1-wb)\widetilde p$. Write the unknowns as $P+wR,c+wc'$. After removing the differential of $(R,c')$, the coefficient of $w$ has global and local components
$$
         B\cup P,\qquad b\widetilde p-B\cup c=bP-d_\Psi(bc).
$$
Thus the relative class uses the local primitive $bP$, including the possible nonzero old relative $0$-cochain. At an acyclic prime one can write $P=d_\Psi t$ and use $-B\cup t$. Cup with the formal lift $\overline Q$ of the residual dual cocycle and take the top coefficient. The lower equations ensure this gives the pairing against the desired test alone. The transport scalars cancel. With $dg_I=[\beta(P\cup\overline Q)]_I$, the global primitive is $-B\cup g_I$. At old places the difference is $d(bg_I)$. At an earlier prime one gets the cup of an unramified $B$ with a character made unramified by the simultaneous class-group modification in §4. At the new prime the other term is fixed by the chosen Frobenius on the $P,Q$ data. The commutators in §6 kill the cocycles and affect only the indicated primitives. The earlier Galois data, including any previous global lifts, are used for order-two lifting when needed. One should always take $G^0$ for the **original linear kernel** in the surjectivity and commutator argument, since the kernel of all the cocycle fields would kill $x$ as well.

For the nonlinear elimination, choose the actual residual comparison pair in the constraints of §3. One can arrange the local residual targets to be the literal restrictions of $x$ and the reference $0$-cochain to be zero modulo $\lambda$. In this convention the graded computation starts at the same representative as the original problem. Enlarging the ramification set preserves the residual splittings on old cochains by the cohomology isomorphism. Only projections preserving the integral filtration in both parities are used. In particular the Fourier step of §7 concerns actual mixed differences in finite abelian groups. In treating repeated terms one must not apply a degree estimate for ordinary digits of an integer sum before bounding the number of active directions per summand. The coefficient-of-$(1+z)$ argument in that section does exactly the required carry bookkeeping.

## 2. Why the first local cochain must be fixed

Let $r:P\to A$ be the fixed quotient onto the marked lattice, commuting with the cyclic action. Write $R=\ker r$, ignoring any prime-to-three component group for the purpose of this argument, or assume the kernel connected. We work with an actual cocycle $\tau\in Z^1(k,P[\lambda])$, and fix the residual representative $x=r\tau\in Z^1(k,F)$ with $F=A[\lambda]$. Suppose $\tau_v=dp_v$ for local points $p_v\in P(\bar k_v)$, so $Y_v=\lambda r p_v\in A^\chi(k_v)$. If $x=d\widetilde Y$ globally and $Y=\lambda\widetilde Y$, then
$$
     a_v=rp_v-\widetilde Y\in A(k_v),\qquad
     \lambda a_v=Y_v-Y .
$$
A congruence $Y_v-Y\in\lambda rP(k_v)$ need only put $a_v$ in $rP(k_v)+F(k_v)$. The extra summand cannot be discarded without a reason.

Prescribe the local length-$d$ target as follows. Divide $rp_v$ by $\lambda^{d-1}$ geometrically, use the differential of that division point, and require the comparing $0$-cochain $c_v$ to reduce to **zero** on the residual layer. At the first layer the local cocycle is exactly $x_v$. Fix these coherent representatives through the whole desired precision. Starting any later induction with relative comparisons satisfying the zero requirement, lift those comparisons one step; corrections of positive filtration preserve the requirement. Its preservation under the additional local freedoms is checked below.

Suppose a projection to length $d$ of the resulting global cocycle is actually Kummer. Use a global division point $Q$ whose differential is exactly that cocycle, by adjusting by a torsion point if necessary. Then $\widetilde Y=\lambda^{d-1}Q$ has $d\widetilde Y=x$. At $v$, writing $Q_v$ for the chosen local division point, we have $Q-Q_v-c_v$ rational. Since $\lambda^{d-1}c_v=0$, this gives
$$
              \widetilde Y-rp_v\in \lambda^{d-1}A_{\rm appropriate\ grade}(k_v).
$$
When $rI=[N]$ on $A$ for a map $I:A\to P$, take $d\ge1+2v_3(N)$ to obtain $a_v\in rP(k_v)$ on the 3-primary quotient. At places where $r$ has smooth good reduction with connected geometric kernel this holds directly by Lang and lifting. At the new silent primes the finite cokernel killed by $N$ has trivial 3-part because the local CM modules are acyclic. The argument only requires the 3-part of the local condition.

Consequently for $X\in P(\bar k)$ with $rX=\widetilde Y$ the cocycle
$$
                     Z=\tau-dX\in Z^1(k,R)
$$
is locally trivial, on the 3-primary part if necessary. Indeed the local primitive $p_v-X$ can be moved into $R$ by subtracting a rational $P$-point with image $a_v$. This is the reason to keep the first relative comparison rather than just the local cohomology classes of the higher targets.

## 3. Local freedoms that preserve the relative comparison

Suppose at the old marked twist there is a geometric point $p^0$ with $dp^0=\tau$. In the norm-fibre construction one takes the difference between the chosen ramification-point representative and the marked point of the original covering curve. At the original old places transport $p^0$ to the current twist by local cube roots. At the added places where the twist is ramified require $x$ locally a coboundary in $F$ and use any permitted local primitive $p_v$ of $\tau$. Include the finite class-group and other fixed auxiliary primes in the old set before twisting.

At the step $n=1$ use only the local scalar changes from [jet.md](jet.md) §5 and **no** changes by images of local connecting maps from $F(k_v)$. At a split place replacing $p_v$ by $\zeta^j p_v$ does not change its differential since $\tau_v$ has values killed by $\lambda$. Their difference is a rational $P$-point. Thus the relative residual comparison stays zero, and the required local condition $a_v\in rP(k_v)$ is unchanged. This local freedom tests all components of $\beta(x\cup y)$ at split places, as required for first-step primitives.

For clarity, every exceptional first-step test $y=Lx$ with symmetric form $\beta(-,L-)$ has zero relative obstruction already, **even for a map $L$ that does not lift**. Compare with the original Kummer lift using a division of $rp^0$. Write $A_0$ for the twisting character from that twist to the current one. The incremental global term is $A_0\cup\beta(x\cup y)$ up to a common factor, with primitive $-A_0\cup g$, where
$$
                g(s)=-\tfrac12\beta(x(s),Lx(s)).
$$
The original old local comparison uses the chosen transport. At a newly ramified place write $x=dv$ and use the old and new differentials of the same lift of $v$. This replacement does not alter the tested local value. Indeed the difference from either prescribed length-two representative is a cocycle in the final layer and $y=d(Lv)$ is locally exact. The difference between the two lift terms is the one calculated in [neighbor.md](neighbor.md) §3. It cancels the primitive since $\beta(v,Lx)=g$ by invariance and symmetry. At good unramified places use unramified cocycles. This proves the required first-step assertion. Any first-step scalar change contributes zero on these exceptional tests by symmetry and graded commutativity.

For $n\ge2$, at the protected mixing prime of [jet.md](jet.md) §8 where all local 3-primary torsion is killed by $\lambda$, every allowed lower invariant adjustment $w_v\in M_{n-1}[\lambda^n](k_v)$ satisfies
$$
                       \lambda^{n-1} w_v=0.
$$
Thus the full indicated local kernel adjustment at this prime preserves the residual comparison while excluding the unwanted exceptional tests. At other places do not make such adjustments unless the same residual assertion is verified, or restrict them to lower invariants with zero residual projection. The full residual obstruction argument in §§1–7 is available for all tests surviving this smaller freedom. The integrated exceptional tests at $n\ge2$ give zero against the genuine Kummer targets by the Cassels–Tate calculation of §8. These are the only needed modifications concerning the relative $0$-cochains.

## 4. Nonprincipal trace variant

The lifting method does not require that $F$ be self-dual. In §§1–7 use the evaluation $F\times F^*\to\mathbf F_3$ and take dual tests on $F^*\chi^{n+1}$. Include the corresponding residual modules for the simultaneous graded constructions of §3. They are also acyclic at every silent prime. The annihilator in §6 is obtained by exactly the same commutator computation. It consists of $y=Lx$ with equivariant $L:F\to F^*\chi^{n+1}$ for which the bilinear form $(u,v)\mapsto (Lv)(u)$ has symmetry sign $(-1)^{n+1}$.

For the full rotation trace lattice $A=N$ of [trace-elliptic.md](trace-elliptic.md), write $F$ as $(i,j,z)$ where $(i,j)$ form the augmentation plane with cyclic permutation acting by one size-two Jordan block, and $z$ is the remaining line. The signs are $\epsilon,\epsilon,\epsilon\chi$; rotations shear $z$ by all linear forms in $(i,j)$. An invariant symmetric form kills the $z$ line by these shears and factors through $i^2$ by the cyclic permutation. A skew form transforming by $\chi$ must pair $z$ against a linear form of $(i,j)$, impossible by the two independent shears. Thus the only possible exceptional nonzero test, in odd grade, is a multiple of the polarization $\alpha:N\to N^\vee$ from the standard product. Indeed the residual map $N/\lambda N\to N^\vee/\lambda N^\vee$ has rank one with image the quotient of the augmentation plane by the common diagonal. It lifts with the correct symmetry. Hence no mixing-prime exclusion is needed in this trace variant. The factorization through the elliptic product in [trace-elliptic.md](trace-elliptic.md) supplies the needed exponent bound, preserved at all silent primes. This substitutes for the primary-row argument of §5 there when finite local precision is required.

## 5. The final duality test

Suppose $C=R^\vee=Q/J(A^\vee)$ where $Q=P^\vee$, $r=J^\vee$, and $j:P\to Q$ is a polarization. If $\Sha(C)[3^\infty]$ is cyclic, then the homomorphism $R\to P\to Q\to C$ induces the zero map on the 3-primary Tate–Shafarevich group. In fact its pairing is alternating by pullback of $j$ and its source is cyclic by duality. Therefore if the image of $\tau$ in $\Sha(C)$ generates the 3-primary part, that group is zero once the lift $Z$ above is available. The lift itself vanishes by perfect duality, giving the marked point-class conclusion.

For example a sufficient condition is vanishing of the two quotient polarization Selmer groups and the opposite quotient CM Selmer group, while the remaining quotient CM Selmer group is generated modulo Kummer torsion by the image of $\tau$. More generally it suffices to show that the indicated generator spans the **whole** finite 3-primary group, not just the subgroup killed by the first isogeny. It suffices as well to have the corresponding rank-one minimal Selmer bound in both grades with residual torsion accounted for, if it gives this generation. The needed quotient Selmer bounds are separate from the argument here.

