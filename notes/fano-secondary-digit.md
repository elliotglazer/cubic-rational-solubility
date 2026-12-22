
# Varying the exceptional secondary row by the next Tate digit

Research calculation, 21 December 2026. Read after fano-secondary and fano-secondary-brauer. This handles the exceptional maps $P$ for which that Brauer argument does not apply directly. It is a secondary-lift argument, not a bound on the exponent of the final $\Sha$.

## 1. Statement for the independent $C_9$

Assume the positive marked class has been prepared as in fano-secondary-brauer §4, with the actual positive Selmer $\langle\eta\rangle$. Use the notation of fano-secondary. We show how to make every exceptional entry of $\mathcal W$ vanish while keeping the old pointed condition and a chosen linear parametrization of the ordinary Selmers. The remaining entries can then be dealt with by fano-secondary §§5–6 provided its linear outputs on the exceptional tests vanish at the origin, which is exactly what is achieved here.

Choose a self-adjoint endomorphism $P$ of $T/\lambda^2$ commuting with the twisted action. One should use the specific lift of its residual endomorphism in fano-secondary §7, when the latter used a first-digit gauge. Let $\Pi$ be any self-adjoint CM-linear lift through $\lambda^4$. Define
$$
 C(g)=R(g)\Pi R(g)^{-1}-\Pi,\qquad D(g)=C(g)/\lambda^2\bmod\lambda.
$$
Now $C$ has order at least two in $\lambda$. Thus $D$ is a residual 1-cocycle in the self-adjoint endomorphisms, with the conjugation action of the lines and independent of scalar twisting. Over $G_L$ its restriction is a homomorphism.

If $D|_{G_L}=0$, then $P$ has the equivariant lift through $\lambda^3$ required in fano-secondary-brauer. Indeed $D$ is inflated from the line and sign group. Lift its positive cyclic generator to the Galois group and let $R_s$ be its linear action modulo $\lambda^3$. As $\rho(s)$ is a single Jordan block, $R_s$ acting on the free module over $\mathcal O/\lambda^3$ has a cyclic vector, by Nakayama. Its centralizer therefore consists of polynomials in $R_s$. Over the quotient ring modulo $\lambda^2$ the same holds. Write $P$ as such a polynomial there and lift its coefficients. This changes $\Pi$ by a multiple of $\lambda^2$ and kills the discrepancy on the generator. The discrepancy remains zero on $G_L$, and hence on the full preimage of the positive cyclic subgroup. Average over the remaining index-two action and take the self-adjoint part. These operations preserve $P$ and equivariance. This proves the assertion, which does not require lifting $R_s$ to an operator of order nine.

Thus it suffices to vary the exceptional entries by functionals
$$
                    P\longmapsto \beta(m,D(c)m),                 \tag{1}
$$
for arbitrary $m\in M$, $c\in G_L$. Their common kernel has $D|_{G_L}=0$ by symmetric polarization in odd characteristic. Use linear choices of $\Pi$ modulo any ambiguities: only $P$ on the two-layer torsion is relevant, and $D|_{G_L}$ is independent of the lift. The latter is linear over the prime field since $D$ comes by the additive connecting differential. If a different $P$ representing the same test is needed, one can take the whole space of maps for which $PX$ is Selmer and whose residual cocycle is a coboundary. This space is an $\mathbf F_3$-space, and $[PX]=[\lambda y]$ for the corresponding class in the opposite primary Selmer, by the preimage property.

## 2. Markers and support types

In the setup for the pointed lift, after the relaxed positive group has been cut to $\langle\eta\rangle$, add a finite list of extra scalar support primes of trivial line action and inert cyclotomic sign. Use negative-sign involutions with trivial ray image as in fano-independent §3. At these primes prescribe
$$
                   x(\tau_m)=m\in M
$$
for normalized inertia, using one prime per desired vector, including zero. Indeed the opposite primary local condition there is full, and its identification with the tame residue is an isomorphism. The kernel-layer local class with any such residue is Kummer as a class of $T/\lambda^2$ because the connecting map from residual invariant vectors onto $H^1(M\chi)$ is surjective by scalar inertia. To impose all these prescriptions, the dual positive tests at the new sites are unrestricted. This is exactly their original good unramified condition there: $H^1(M)$ consists entirely of unramified classes at those inert sites. Hence the relaxed group is still $\langle\eta\rangle$, whose restriction there is zero. This proves simultaneous existence in the relative lifting argument.

Let $\iota=\tau_m\tau_0^{-1}$. Then on the actual Tate module $R(\iota)=1$ by the equality of scalar inertias, $x(\iota)=m$, $D(\iota)=0$. Use $\delta=\tau_0$ for simplicity; one can instead use a separate split scalar base inertia with $x(\delta)=w$ arbitrary. In either case write $w=x(\delta)$, $f_\delta=1$, $D(\delta)=0$. Keep the original split scalar base place as well. For the element $c$ in (1), we can assume without loss of generality
$$
         f_c=0,\quad x(c)=0,\quad y(c)=0
                      \quad\text{for all }y\in B.                  \tag{2}
$$
Indeed conjugate $c$ by an element with negative sign and trivial action on the lines, multiply it by that conjugate and square the product. On $G_L$ the listed maps are homomorphisms negated by this involution, using $X$ with residual $\eta$ zero on that involution. The homomorphism $D$ is fixed, and four is one in the residue field.

Use split primes of Frobenius type
$$
             g_{st}=\delta\iota^s c^t,\qquad s,t\in\mathbf F_3,
             \quad\text{with count }n_{st}\equiv t\pmod3.        \tag{3}
$$
Powers use representatives $0,1,2$. Prescribe Frobenius in the finitely many old fields needed below, enlarging the auxiliary unramified set prior to the scalar-source construction. Use translated old columns $h_{st}=h_\delta+s h_\iota+t h_c$ upstairs, giving these evaluations on all old scalar characters. This is possible by the same localization injection as in fano-interpolation. They need not be unramified columns at the old places. We have
$$
  f_{g_{st}}=1,\quad x(g_{st})=w_s=w+s m,\quad
  y(g_{st})=v_{ys}=y(\delta)+s y(\iota),\quad D(g_{st})=tD(c).
$$
The counts in (3) sum every polynomial in $s,t$ of total degree at most two to zero modulo three, but sum $s^2t$ to one. In particular $\sum n_{st} h_{st}=0$, $\sum n_{st} h_{st}\otimes w_s=0$, and $\sum n_{st} h_{st}\otimes v_{ys}=0$. Counts can also be multiplied by a common nonzero scalar when (1) is to be so scaled.

## 3. Selmers and the affine lift after the switch

Use $V=\mathbf F_3[G]$ with basis $e_g$ and $e=e_1$ as in fano-secondary §2. Let $b_{st}$ be the Shapiro cocycle obtained from the sum of all distinguished scalar sources of type $(s,t)$. Use the construction there with $P^0=0$ on the diagonal subspaces, equal pairs of vertices and antidiagonals made invertible by the irreducible-polynomial trick separately per type. There is no need that $RZ=0$ for the entire array: it vanishes on any diagonal input whose prescribed residues have total old column zero. In particular, writing
$$
        b=\sum b_{st},\qquad b'=\sum s b_{st},                  \tag{4}
$$
we have both classes zero at the old places, and at a private prime of type $(s,t)$ the literal equalities
$$
      b=e\,l,\qquad b'=s e\,l
$$
for the same scalar 1-cocycle $l$ of inertia one. Indeed the omitted $RZ/2$ term in the Frobenius matrix acts trivially on each of the two residue lists, by the first moments above. The total scalar twist is the corestriction $\epsilon b$ as in fano-secondary. In the Selmer calculation all $P$ matrices are invertible and the primary effective correction $ZP^{-1}R$ is zero on the entire old local space, since the second moments of the $h_{st}$ sum to zero. Thus the primary spaces are parametrized exactly by the old ones, with residues $v_{ys}$ for continued $y$. This argument includes any previous construction using the same residual modules and the same scalar inertia.

Use the affine formula of fano-secondary §3 with matrix
$$
 L(u,u')=\begin{pmatrix}
       \epsilon(u)I&p_w(u)+q_m(u')\\0&0
         \end{pmatrix},\quad
 p_w(e_g)=\chi(g)(\rho(g)w-\eta(g)),\quad
 q_m(e_g)=\chi(g)\rho(g)m .
$$
Namely multiply the old affine action by $1+\lambda L(b,b')$ on the left. Its upper right gives the new $X_b$. At every new prime it is a coboundary with primitive of reduction $w_s$, since the Frobenius first digit before twisting was one and the earlier $x$ on it was $w_s$. At old places it is the transported old class by affine conjugation with the local primitives in (4), preserving the pointed conditions. For $PX-dr=\lambda y$ with $r$ chosen in the two-layer module, one has
$$
                  P X_b-d_b r=\lambda y_b,                     \tag{5}
$$
where $y_b$ is the actual continuation of $y$. Here $d_b$ denotes differential for the new action. To check (5), apply $P$ to the new affine upper right. On a basis vector $e_g$ the identity $P_0\eta(g)=(\rho(g)-1)\bar r$, for $P_0,\bar r$ the reductions, gives
$$
 P_0p_{w_s}(e_g)=\chi(g)\{\bar r+\rho(g)(P_0 w_s-\bar r)\}.
$$
The $\bar r$ term together with the pointwise scalar change in the affine upper right gives exactly the change in $d_b r$. The remaining term is the corestricted addition with residue $P_0w_s-\bar r=v_{ys}$. Thus these tests remain legitimate and are tracked by the same maps $P$. Conversely the exceptional tests after this operation are no larger as a space of $P$ and corresponding old $y$: the inverse comparison in (5) uses the old cocycles obtained by subtracting their continued sources, and all values on the old inertia $\delta,\iota$ are unchanged. Equivariance of $P$ modulo $\lambda^2$ is unchanged since the twists are scalar.


## 4. The primitive when $\Pi$ only commutes modulo $\lambda^2$

We give details to avoid an apparent ambiguity in the local changes of primitive. Set
$$
             D_X=-\tfrac12 E_9(X\cup C\cup X).
$$
Here $X$ can be lifted arbitrarily from the two-layer module because $C$ has order at least two in $\lambda$. This is a 3-cocycle with values in $\mu_3$, equivalently the expression formed with $E_3$ and $C/3$ on the two-layer module. Choose a global primitive $a_X$. Then fano-secondary-brauer §2, equations (3), continue to apply with this primitive in place of $b_0$. No claims about a geometric Brauer class are made in this case. The invariant sum for $\operatorname{CT}(X,PX)$ is
$$
        \sum_v\operatorname{inv}_v\left\{
                     \tfrac12 E_9(W_v\cup\Pi W_v)-a_X\right\},     \tag{6}
$$
up to one fixed sign, with $W_v$ local Kummer lifts of $X$ to $T/\lambda^4$.

Write $\mathcal V=V\oplus V$ and $B=(b,b')$. There is a 2-cochain $\mathcal L(B)$ with
$$
             d\mathcal L(B)=D_{X_b}-D_X                         \tag{7}
$$
such that

* at the old places the term $\mathcal L(B)$ agrees, modulo coboundaries, with the change in the local quadratic term in (6) for the transported lifts;
* at any new split prime the term $\mathcal L(B)$ is the negative of a cup of $B$ with a **fixed** 1-cochain $A$ in $\mathcal V^\vee(\chi)$, which is a character on $G_L$. It is fixed before the selection of primes.

Use homogeneous cochains on vertices $(g,r)$ with $g$ an absolute Galois element and $r\in\mathcal V$. The coefficient $\mu_3$ has its usual action. Simultaneous left multiplication by $x$ sends $(g,r)$ to $(xg,xr)$. Write each edge action in the local frame of its first vertex: on the edge from $(g,r)$ to $(h,s)$ use
$$
          (1+\lambda L(g^{-1}(s-r))) R_X(g^{-1}h).               \tag{8}
$$
It is the old affine action conjugated at the two ends by $1+\lambda L(g^{-1}r)$ and $1+\lambda L(h^{-1}s)$ respectively, with inverse on the left. Thus it satisfies the groupoid action identities. The upper right gives $X$ in this groupoid, with the same residual $\eta$. Evaluating $D_X$ for (8), then subtracting its value at all $r=0$, defines a homogeneous 3-cocycle $F$ on these vertices. As usual the result in the frame of the first vertex is transported by $g$ to the homogeneous output. The linear part of (8) is the original action times a scalar, so the commutator cochain $C$ does not change. The cocycle $F$ depends linearly on the full tuple of $r$'s, since two changes each introduce a factor $\lambda$ and $C$ already introduces $\lambda^2$. It is invariant under simultaneous translation $r\mapsto r+t$ at every vertex. On the vertices $g\in G_L$ it vanishes identically, since both occurrences of $X$ have zero residual there. For the section $r=B(g)$ its evaluation gives exactly the right side of (7).

Use the ordinary prism homotopy $H$ from $(g,r)\mapsto(g,0)$ to the identity: on a list of vertices replace the initial vertices through one selected vertex by their zero versions, repeat that selected vertex with its original input and keep the remaining vertices, summing over the selected position $i$ with sign $(-1)^i$. Thus $dH+Hd=1-\mathrm{pr}_0^*$. The cochain $HF$ is homogeneous and linear in the $r$'s and satisfies $dHF=F$, but need not be invariant under their translation. Let $\Sigma$ send such a cochain to its evaluation with all $r$'s equal to a variable $t\in\mathcal V$, an ordinary cochain with values in $\mathcal V^\vee(\chi)$. This operation commutes with $d$. The cocycle $\Sigma HF$ vanishes on $G_L$; hence its class is zero by Shapiro, since $\mathcal V$ is a direct sum of regular modules on $G$. Choose a continuous $A$ with $dA=\Sigma HF$, before choosing the split primes, adding its ramification to the finite auxiliary set. Then $A|_{G_L}$ is a character. Lift $A$ to a homogeneous linear cochain $\widetilde A$ by evaluating on the first vertex's $r$. Consequently
$$
                   HF-d\widetilde A
$$
has vanishing $\Sigma$, so is translation invariant by linearity. Evaluating it on $r=B(g)$ is a homogeneous Galois cochain, since $B$ is a cocycle. This gives $\mathcal L(B)$ and proves (7).

For the local assertions, at a new prime $g\in G_L$, $HF$ vanishes and evaluating $d\widetilde A$ on the section gives exactly the cup $B\cup A$ with the canonical evaluation. At an old place $B=dr_*$ so by translation invariance evaluate instead on $r(g)=g r_*$. There $d\widetilde A$ evaluates to a coboundary, since this new section is equivariant. For $HF$ restrict to the prism between the zero and this equivariant section. In the local action use the given higher lift $W_v$ and lift the changes of frames at its two ends to the affine maps modulo $\lambda^4$ with actual scalar upper-left (the cube root with prescribed first digit), and any lift of the translation term in $\lambda T$. Acting at the ends by these frames defines a genuine affine groupoid action: the upper right is a 1-cocycle lifting the one in (8). On this prism the 3-cocycle $F$ is exactly the differential of the difference of the two quadratic expressions $\frac12 E_9(W\cup\Pi W)$, by (1) of fano-secondary-brauer and the fact that scalar changes commute with $\Pi$. The prism identity therefore identifies $HF$ modulo a coboundary with the claimed change of quadratic expression. Its new end is a local Kummer lift, since it is the transported old one plus a coboundary. All cochains in this homotopy are equivariant for the local group. In particular there is no tacit assertion that an old restriction of $B$ is literally zero.

## 5. Local evaluation and consequence

Use $a_{X_b}=a_X+\mathcal L(B)$ in (6). The old terms have just been shown to cancel in the difference. Outside the old and new primes all terms are unramified. At the new primes the total of $\mathcal L(B)$ vanishes: the valuations of $B$ are $(e,s e)$ and the evaluations of $A$ are linear combinations of the three values at $\delta,\iota,c$ with coefficients $1,s,t$. These terms have degree at most two and so sum to zero under (3). The original primitive $a_X$ and old quadratic expression are unramified there.

At a new prime $X_b$ is locally a coboundary with a primitive $u$ reducing to $w_s$. Take $W_v=d_b\widetilde u$ as its Kummer lift. As in fano-secondary-brauer §1 the quadratic term is, modulo a local coboundary,
$$
             -\tfrac12 E_9(\widetilde u\cup C\cup W_v).
$$
In this expression $W_v$ has order at least one in $\lambda$ and $C$ has order at least two. Thus it uses just the residual $w_s$, the reduction $D$, and the first layer of $W_v/\lambda$. The latter has inertia value $w_s$ by the normalized scalar ramification. The character $D$ is unramified at this prime, with Frobenius value $tD(c)$, since scalar twisting does not change it. The invariant is therefore a fixed nonzero factor times
$$
                    t\,\beta(w+s m,D(c)(w+s m)).
$$
Here the coefficient pairing between the first and fourth layers is $\beta$ in the chosen normalization, and local duality pairs unramified with tame inertia with a fixed sign using the transported generators of fano-interpolation. Summing with (3) leaves the same fixed factor times (1).

This shows that arbitrary linear combinations of (1) are realizable, one at a time or with a distinct block per requested pair $(m,c)$. When blocks are combined, take independent pairs (4), so the prism argument uses a larger direct sum of regular modules. Every old basis test is transported as in (5). At the new sites of one block all other blocks are zero by the same diagonal-matrix calculation, since the corresponding residue lists separately have zero column sums. The tests annihilated by every (1) have an equivariant lift through $\lambda^3$ by §1 and hence vanish already by fano-secondary-brauer. Linear algebra now gives the desired complete vanishing on the exceptional space at the origin of the subsequent construction in fano-secondary §§5–6.

Conditional conclusion: with the geometric identification and the ordinary initial preparation of fano-ambient and fano-brauer, the independent $C_9$ case permits a twist with the prescribed positive mark lifting through $\lambda^3$ and ordinary positive Selmer exactly its span. In particular the image of the mark in the positive Tate–Shafarevich group lies in $3\Sha(J)$. This is not by itself proof of its vanishing.

