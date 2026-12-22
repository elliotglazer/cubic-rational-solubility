
# Parity adjustment for the pure-cubic marking

Research note, 22 December 2026. Here is a parity result only. The existence of the rest of the simultaneous construction is separate.

## 1. Conventions

Use the notation of cyclic-induced.md §1. Let $F$ be a number field without $\zeta=\zeta_3$, $\chi$ the sign of $F(\zeta)/F$, and assume
\[
 \phi:J\longrightarrow J',\qquad \nu:J'\longrightarrow J,\qquad \nu\phi=[3]
\]
are dual isogenies with $\ker\phi=\langle Q\rangle$ constant of order 3 and $\ker\nu=\langle R\rangle$ of character $\chi$. Take $c\in F^\times/F^{\times3}$, $M=F[t]/(t^3-c)$ where a representative has been chosen. Put
\[
 B=(\operatorname{Res}^1_{M/F}J')/\Delta\langle R\rangle,\qquad
 \lambda=\sigma-\sigma^2:B\longrightarrow B^\chi .
\]
Here $\operatorname{Res}^1$ is the kernel of summation, $\sigma$ cycles the three entries over $\bar F$ and is inverted by $\chi=-1$, and $\Delta$ denotes the diagonal. The polarization induced from the product before quotient is principal after quotient. Indeed the original radical is the diagonal $J'[3]$ and $\Delta\langle R\rangle$ is a maximal isotropic subgroup. Thus the dual isogeny is $\mu=-\lambda^\chi$. Since $\lambda^\chi\lambda=-3$, $\deg\lambda=9$. The kernel of $\lambda$ is constant of rank two over $\mathbf F_3$, with basis represented by $\Delta\widetilde Q$ ($\nu\widetilde Q=Q$) and $(iR)_{i\in\mathbf F_3}$. Here $\widetilde Q\in J'[3]$ and shifting the index on the latter vector adds only a diagonal multiple of $R$.

Write $d_v=\dim_{\mathbf F_3} B^\chi(F_v)/\lambda B(F_v)$. Local Kummer conditions for $\lambda,\mu$ are mutual annihilators by local Tate duality. Greenberg–Wiles gives
\[
 s_\lambda-s_\mu=2+\sum_v(d_v-2).
\]
Only parity will matter. Archimedean $d_v=0$. At $\chi_v=1$ the differential determinant of $\lambda$ on the Lie algebra has absolute value $|3|_v$, and the ratio of local cokernel to kernel is $|3|_v^{-1}$ by Haar measure. Hence $d_v=2$ off 3, $d_v=2+[F_v:\mathbf Q_3]$ at 3, always even. At a good place off 3 with $\chi_v\ne1$, an unramified $c$ gives $d_v=2$ by good reduction. A ramified $c$ gives $d_v=0$: the inertia-fixed 3-power torsion of the twist is exactly its $\lambda$-kernel since inertia acts via $\sigma$ or its inverse. On $B^\chi$ this torsion is negated by Frobenius. Over a local field off 3 one computes the cokernel on 3-primary torsion, since the pro-residue-characteristic part and the prime-to-3 part cause no obstruction.

When $c_v=0$ and $\chi_v\ne1$, split off the eigenvectors $(2,-1,-1)$ and $(0,1,-1)$ of the transposition. They form an integral basis up to 2 in the augmentation lattice. The diagonal subgroup is in the first direction. This gives, up to prime-to-3 isogeny,
\[
 B=J\times J'^\chi,\qquad
 \lambda=\phi\times\nu^\chi
\]
with output factors re-ordered and units of $\mathbf Z_3$ suppressed. Indeed $\sigma-\sigma^2$ takes the first vector to three times the second and the second to minus the first, up to overall sign.

## 2. A bad finite place away from three with nonsplit sign

Let $q$ be such a place. After a finite **odd** local extension we may assume $w=0$, where $w$ is the cyclic cubic character in the marking.

If $J$ is multiplicative, we can also kill both $J[3]$ and $J'[3]$ extension classes (retain the sign). This uses only a tower of cube roots and the cyclic cubic for $w$. At $c_q=0$, the local index is $d_q=1$. In the split case $Q$ is a component point since $\mu_3$ is nonsplit. The Tate-parameter valuation on quotient falls by a factor of three, so the three-primary component groups of $J,J'$ give $\dim\operatorname{coker}\phi=0$. The nonsplit twists have component groups of order prime to three and good special-identity-part sizes equal under isogeny, hence $\dim\operatorname{coker}\nu^\chi=1$. In the nonsplit case the same argument exchanges the two maps. Indeed $R^\chi$ is then a component point on the split twist. The two dimensions also follow by comparing the orders of the three-primary rational torsion groups.

For ramified $c_q$ one has $d_q=0$. The product $B_0\sim J\times J'^\chi$ has unramified 3-torsion by construction. On $B[3]$ the new inertia acts via the cycle, whose fixed subgroup is precisely $B[\lambda]$ since $1-\sigma$ and $\sigma-\sigma^2$ differ by a unit. On $B^\chi$ this kernel has no rational fixed vector, proving the assertion.

Potentially multiplicative reduction here is already multiplicative. Indeed a nontrivial inertia sign on a Tate curve has only eigenvalue $-1$ on the residual representation, impossible since $Q$ is fixed.

Suppose instead that $J$ has additive potentially good reduction. The inertia action on $T_3 J$ is finite and its reduction is injective on that finite group since $1+3M_2(\mathbf Z_3)$ is torsion-free. It is a nontrivial subgroup of the order-three upper unipotent group, hence exactly cyclic of order three. The same holds on $J'$. The extension killing $w$ here can be taken unramified, since the cyclical cubic character at $q$ is unramified by local class field theory ($\#\kappa(q)=-1\bmod 3$). Thus the inertia image remains of order three.

At $c_q=0$, one has $d_q=0$ because $J'[3]$ and $J^\chi[3]$ both have inertia-fixed line of nontrivial unramified sign. At ramified $c_q$ one has $d_q=1$. We supply the calculation. Let $\mathcal O=\mathbf Z_3[\zeta]$ and $\pi=\zeta-\zeta^2$. Identify $T_3J'$ with $\mathcal O$, with a generator of inertia acting by $\zeta$; this rank-one lattice is free since $\mathcal O$ is a discrete valuation ring. Modulo three the line $R$ is $\pi\mathcal O/3$. The augmentation lattice is also $\mathcal O$ with cycle acting by $\zeta$, and its constant-vector line modulo three is $\pi\mathcal O/3$.

The lattice after quotient is therefore
\[
 T_3B=\mathcal O\otimes_{\mathbf Z_3}\mathcal O+
 \mathbf Z_3\frac{\pi\otimes\pi}{3}.
\]
Under $x\otimes y\mapsto(xy,x\bar y)$ this is exactly $\mathcal O\oplus\mathcal O$, since the original lattice has the single congruence of its two coordinates modulo $\pi$ and the added vector maps to $(-1,1)$. Inertia on the twist acts by $\zeta^{\pm1}\otimes\zeta$ as tame inertia has a unique order-three quotient. It fixes one summand and acts as a primitive cube root on the other. Frobenius preserves each summand. On the fixed summand its trace is zero since it anticommutes with $\sigma-\sigma^2$. The Frobenius-fixed 3-power torsion on this summand consequently has equal order after sign twist, by the determinants of $1\pm\operatorname{Frob}$. These are nonzero by finiteness of local torsion. The rotating summand contributes a single inertia-fixed line of order three, Frobenius-fixed on exactly one side of the twist. Therefore $d_q=2\pm1$, and $H^1(F_q,\mathbf F_3)$ has dimension one, so $d_q\le2$ and $d_q=1$.

## 3. The place above three

Let $F_v$ be of odd degree $n$ over $\mathbf Q_3$ and $E=F_v(\zeta)$, necessarily ramified quadratic. Suppose $c_v=0$. Further arrange by an odd local extension that $w=0$ and that $J[3],J'[3]$ are rational over $E$. This is possible as in §2, using Kummer classes with coefficient $\mu_3$. **Suppose in addition** that $J$ and $J'$ are good or multiplicative over $E$. This additional condition is automatic for good or multiplicative reduction over the original field, and is not claimed in general.

Let $\ell(f,F)$ denote the local cokernel dimension of an isogeny $f$. Tate duality between the $\nu^\chi$ and $\phi^\chi$ local conditions and the Euler dimension formula give
\[
 d_v=\ell(\phi,F_v)+n+1-\ell(\phi^\chi,F_v)
 \equiv n+1+\ell(\phi,E)\pmod 2.
\]
The last equality is the prime-to-three eigenspace decomposition for $E/F_v$. Writing $a$ for the multiplier on minimal differentials over $E$ and $c_J,c_{J'}$ for Tamagawa numbers, Haar measure gives
\[
 \ell(\phi,E)=1+\log_3(|a|_E^{-1})+v_3(c_{J'}/c_J).
\]
As $Q$ is rational the differential contribution is even for good reduction: either the special differential is nonzero or the special kernel is connected of length three. In the second case the formal power series is a unit times a monic cubic by Weierstrass preparation, with zeros at $0$ and the parameters of $\pm Q$, of equal valuation. In the multiplicative case differential valuations are zero or the valuation of three (check after unramified splitting on the Tate curves), both even. For split multiplicative curves Tate uniformization changes the component size by a factor three or its inverse, and for nonsplit multiplicative curves both sizes are prime to three. Hence
\[
                    d_v\equiv 1+[J/E\text{ split multiplicative}]\pmod2.
\]
No implication from full 3-torsion to semistability in residue characteristic three is used here.

## 4. Consequences for auxiliary fields

Take initial field $\mathbf Q$. A chosen local extension $F_q/\mathbf Q_q$ with $\chi_q$ nonsplit and odd degree a power of three can be inserted twice at a given $q\ne3$ by passing to a global extension of degree $2[F_q:\mathbf Q_q]+2$, adding one completion containing $\zeta$. All other specified finite places can then have completions containing $\zeta$. Such a field exists by weak approximation on defining polynomials and Krasner, adding an Eisenstein condition at another prime for irreducibility. The two equal completions use distinct generators to keep the polynomial separable. Its normal closure may be taken symmetric and disjoint from any prescribed finite Galois extension by further local cycle conditions, including a single transposition of inertia at a new unramified prime. The degree is prime to three. Thus:

1. Any bad $q\ne3$ with nonsplit cyclotomic sign permits either parity of $s_\lambda-s_\mu$, by taking $c_q=0$ at both copies or changing it to nonzero at just one, provided the remaining local desiderata allow this. At a multiplicative place the new field can first be chosen to kill the two residual extension classes. At an additive place take the unramified cubic extension, retaining the additive inertia action.
2. If all bad $q\ne 3$ have split sign and §3 gives odd parity at an odd local extension above 3, use odd global degree $[F_3:\mathbf Q_3]+2$ with the one odd completion above 3 and one containing $\zeta$. Then $s_\lambda-s_\mu$ is odd. For further specified good places with nonsplit sign one can similarly insert one odd completion of sufficiently large degree a power of three, raising the common global degree by a multiple of six as needed. There is no contribution to parity there by §1.

The parity calculation is independent of ramification of $c$ at any additional good places outside 3, including primes of new ramification of the ground field.

For the proposed cone calculation take $A=a+b\sqrt{-3}$ of cube class $u+w$ after adjoining $\zeta$, with $a,b$ nonzero, and
\[
 h_1=\frac{2Axy}{(x-y)(ax-b\sqrt{-3}\,y)},\quad
 T=-xy(x-y)(x+y)(a^2x^2+3b^2y^2)/4,
 \quad c=\tfrac12[h_1\bar h_1],\quad\gamma=\tfrac12[h_1/\bar h_1].
\]
At each of the odd completions with $w=0$, put $y=1$ and take $x$ sufficiently small and nonzero. Then $\gamma=0$, since $h_1/\bar h_1$ approaches $-A/\bar A$, a cube. Also $c=T+u$ in additive cube notation: $h_1/(A T)$ tends to a cube of the form $\pm(2/(b\sqrt{-3}))^3$. Thus $c$ can take any desired class and the marking $(-w,\gamma)$ is zero. At the off-three nonsplit sign places a request that the additional coefficient $T+u+U$ be nonzero when $c\ne0$ leaves at least one choice of nonzero $c$.

This settles the parity adjustment solely for the primary $B$ pair under the stated local freedoms. It does not settle compatibility with separate bottom obstructions, a possible first pairing, or the residual situation with no bad nonsplit sign primes away from three and even parity at the place above three.