# C25. Prescribing the exact signed dimension difference

This gives the signed dimension targets in the first commuting row for the proposed split terminal switch of [C12/oneprime.md](../C12/oneprime.md). The preliminary field choice and dimension calculation do not use a prime-values conjecture. Bringing the calculation onto one scalar with *only* the prescribed new inert support by the last interpolation of that note uses its one-polynomial hypothesis. The dimensions of the individual spaces and their primary ranks still require separate arguments.

## 1. A quadratic extension at the end of the seed construction

Let $k$ carry the compatible seed, the two actual elliptic points and the tangent parameter, after all optional labelling and preliminary field choices in C12/oneprime.md §§1–2. Suppose $K=k(\zeta)$ is quadratic. Include in $S$ all places above three, the archimedean places, all old bad places of the mixed variety and its signed companion, the old scalar support, and any finite further list of protected places. Fix a finite extension $F/k$ containing $K$ and the Galois closures of all old root, torsion and cochain fields that must be retained.

Choose a quadratic extension $k'/k$ with the following properties.

* $k'$ is totally imaginary, and $K'=Kk'$ is still quadratic over $k'$.
* Every finite place above $S$ splits in $K'/k'$.
* The extension $k'/k$ is linearly disjoint from $F/k$. At any places in $S$ already split in $K/k$ one may keep two identical copies over $k'$.

Indeed write $k'=k(\sqrt a)$. At real places prescribe $a<0$. At each nonsplit finite place of $S$ prescribe $a$ in the square class of $-3$, and at each split one in the square class of $1$. At one further odd prime unramified in $F$ prescribe order one. These are open conditions, so weak approximation gives the desired element. Ramification at that last prime proves disjointness. In particular $K'/k'$ is unramified at all finite places since the original quadratic extension is unramified outside three.

Restriction retains the same actual points and compatible lifts, the root orbits and all finite quotient actions. The signed modules are unchanged since the sign involution is retained on the finite fields. Any fixed first class being Selmer on the original seed is equivalent to its restriction being Selmer: local restriction and norm compose to multiplication by the local degree, one or two, invertible at three. Thus even a local failure of $cw$ or $LX$ in (A7) of [inert-rank.md](inert-rank.md) persists. A split prime with an old nonzero axis reading still has that reading on both copies. One now computes the full scalar character spaces and chooses all subsequent probes **over $k'$**. The argument makes no claim that new Selmer classes descend to $k$.

## 2. Signed difference

Use $m=\dim M^{+}$ on the three-dimensional signed first module $M$ of the mixed threefold. Its local Kummer condition in this sign is $\mathcal L_v$, with dual signed condition from $M\chi$. The absolute Poitou–Tate difference of [result.md](result.md) §4 is
$$
 s_+-s_- = 2m-3+
      \sum_v\bigl(\dim\mathcal L_v-\dim H^0(k'_v,M)\bigr).           \tag{98}
$$
The formula applies to the terminal scalar whenever the local classes at $S$ are unchanged up to cubes and all additional scalar support outside $S$ is good. At every split finite place not above three the local contribution is zero, regardless of reduction. Indeed over that completion $\lambda$ is an endomorphism on the same abelian variety, with kernel of order $3^3$ and invertible differential on an open subgroup. The quotient by the image has the kernel's size. This applies also to all the split terminal probes, including a split residual prime of the polynomial.

At a place above three with local field $L$ containing $\zeta$, let $A/L$ be the mixed abelian variety. On the compact local group,
$$
   \frac{\#\operatorname{coker}(\lambda:A(L)\to A(L))}
        {\#\ker(\lambda:A(L)\to A(L))}
          =3^{3[L:\mathbf Q_3]/2}.
$$
One can compute this without choices of a model. The quotient index divided by the kernel size is multiplicative under composition of endomorphisms with finite kernel and cokernel. Its square here is the ratio for $-3$, which is $3^{3[L:\mathbf Q_3]}$ by using a finite-index free $\mathbf Z_3$ subgroup from the local logarithm. Thus the local contribution in (98) is $3[L:\mathbf Q_3]/2$. Summing gives $3[k':\mathbf Q]/2$. Each complex place contributes $-3$, so these two sums cancel exactly.

A good inert place without scalar ramification contributes zero by the unramified condition. At a good inert place newly ramified in the scalar, the local contribution is $3-2m$. Indeed on passage to the positive completion the first local Kummer is the torsion graph. The first derivative on inertia is a nonzero scalar for either order one or order two modulo three. Evaluation on inertia identifies the full local Kummer with the three-dimensional first kernel, and the tame inertia coordinate reverses sign because the residue cardinality is $-1\bmod3$. Its positive dimension is $3-m$, while the invariant dimension downstairs is $m$.

Consequently with $n$ **new inert places of scalar order prime to three**, counted once each irrespective of order one or two,
$$
   \boxed{\quad s_+-s_-=(3-2m)(n-1).\quad}                          \tag{99}
$$
Here $M$ is constant over $K'$ as in C12. No local index comparison of distinct bad models or explicit wild calculation at three is needed.

In the first commuting row $m=1$, $U^+,U^-$ have dimensions $2,1$, respectively, as soon as there is any primitive scalar inertia. Hence the difference **modulo torsion** is $n-2$. The proposed target is
$$
       (s_+,s_-)=(3+2\epsilon_w,\ 1+2\epsilon_L)
$$
where $\epsilon_w,\epsilon_L\in\{0,1\}$ indicate whether an extra symplectic pair in each sign is required. The exact raw difference is obtained with
$$
                         n=3+2\epsilon_w-2\epsilon_L
                                     \in\{1,3,5\}.                  \tag{100}
$$
These are difference equalities, without separating the two dimensions. In the other sign pattern $m=2$ formula (99) instead gives $1-n$.

## 3. Inert order-two insertions and the terminal prime

For the one-root polynomial $h$ of C12/oneprime.md the local approximation and rational prime-value argument of [C12/schinzel.md](../C12/schinzel.md) §1 permits **any** given $n$ of these new inert places while leaving the one unprescribed prime **split**. Take the $n$ inert places with the prescribed simple root and order **two** each. Also allow any prescribed split primes of positive order, including order one, and keep the old finite approximations. The $n$ inert Frobenii may be chosen to have zero readings on all fixed positive scalar characters and cochains under discussion, using the negative involution on the old finite data at a chosen root as in C12/oneprime.md §4. In particular for the degree-nine orbit its root field over $k'$ is fixed by a lift of the involution in the finite extension with three-group kernel. For the optional larger root field use the same order-two prescription on the finite three-primary data inside its stabilizer as there. More generally any inert Frobenius types compatible with that root and the desired tests may be substituted.

At such a simple root the condition $\operatorname{ord} h(u)=2$ is open and nonempty by the local inverse function theorem. The prime-value argument after clearing the fixed factors is unchanged by the order two: the cancelled constant valuation at the rational prime is merely larger. In the quadratic reciprocity calculation all old terms are norms, every inserted inert order two is a norm, and the split and complex places impose no condition. Since the remaining prime has order one, it is forced to split. The scalar differs from $h(u)$ times the input scalar by a cube, so the inert order is nonzero modulo three throughout. This realizes (99)–(100) in the local support part of the conditional construction.

The extra order-two insertions are compatible with retaining $X,cw,LX$ as first tests whenever the new ramified places kill the old character labels. At such a place all three classes are locally zero. Away from the changes there is the same old local comparison. The statement about preserving the *second* lift when the extra prime is split requires the separate split-switch calculation. The inert-only proof from C12/oneprime.md does not by itself handle a split residual prime.
