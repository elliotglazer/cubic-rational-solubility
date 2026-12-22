# Effective recognition of the Fano fivefold and descent on a chosen twist

Here $X$ is a smooth cubic surface over a number field $k$ and $t\in k^\times$. Assume the geometric facts in `paper/mastergeo.tex` about its cyclic cubic threefold $Y_t$, Fano surface $S_t$, abelian fivefold $A=J_t$, principal theta divisor and Albanese torsor $T_t$. The arguments below require no model of $J_t$ to be supplied. They concern effectivity in principle.

## Recognizing the right Albanese

Compute $S_t$ in Grassmannian charts and a finite Galois field $L$ over which the lines on $X$ are split. Fix one of these lines $o$, also a point of $S_t(L)$. Enumerate projective abelian fivefolds $B/k$ and morphisms
$$
 f:(S_t)_L\longrightarrow B_L,\qquad f(o)=0.
$$
Require $f(x)-f(y)$ to be Galois invariant as a map. Require its reduced image $D$ to have dimension four. As an additional finite witness, enumerate five geometric translates of $D$ whose common scheme-theoretic intersection is zero-dimensional of length $5!=120$.

These are algebraic tests. One can enumerate projective equations, finite open covers and polynomials giving the operations and maps locally, verifying that the charts cover and glue and that all the group identities hold. Smoothness, geometric integrality and dimensions are decidable by elimination and factorization. The difference map is proper, so its reduced image is obtained by elimination. The geometric points specifying the translates can be enumerated over finite extensions. On the smooth fivefold a zero-dimensional intersection of five Cartier divisors is proper and its length computes the intersection number. Translates are algebraically equivalent. For the actual Albanese with its normalized map based at $o$, the reduced image is the theta divisor $\Theta$ and $\Theta^5=120$. General translates give a zero-dimensional intersection by successively avoiding the components of the preceding intersections. Thus the search terminates.

For soundness let $h:J_{t,\bar k}\to B_{\bar k}$ be the homomorphism induced by $f$. Its image contains $D$, since the difference map factors through $h$. If that image had dimension four it would equal $D$, and a translate disjoint from that abelian subvariety would force $D^5=0$. Therefore $h$ is an isogeny. If its degree is $m$, then
$$
 h^*D=\sum_{a\in\ker h}(\Theta+a).
$$
Indeed $h$ is étale in characteristic zero, its inverse image of the reduced divisor is reduced, and the translates of the irreducible theta divisor are distinct since its translation stabilizer is contained in the kernel of its principal polarization. The projection formula gives
$$
 m\cdot120=m D^5=(h^*D)^5=m^5\cdot120.
$$
Thus $m=1$. Invariance of the difference map gives invariance of $h$, because the differences generate the Albanese. The isomorphism descends to $k$. In particular the computable cocycle
$$
 \eta_g=f(go)\in B[3](L)
$$
has image $\alpha_t=[T_t]\in H^1(k,B)$, with the convention of `mastersetup.tex`. In fact it belongs to $B[1-\sigma]$ since the two lines are deck-fixed. The deck action on $B$ is also computable by enumerating a homomorphism over $k(\mu_3)$ intertwining the difference map with the geometric deck action on $S_t$. Existence and uniqueness follow from functoriality and generation. If desired, the quadratic sign twist and its isomorphism over $k(\mu_3)$ can likewise be enumerated with the descent equation.

## Exactly which negative searches terminate

For the fixed $B$ one may use ordinary multiplication by three alone. Write $\xi$ for the class of $\eta$ in $H^1(k,B[3])$. Compute
$$
 I_r=\operatorname{im}\left(\operatorname{Sel}_{3^r}(B/k)
       \xrightarrow{[3^{r-1}]}\operatorname{Sel}_3(B/k)\right),\qquad
 C=B(k)/3B(k)\subset\operatorname{Sel}_3(B/k)
$$
where the displayed $C$ denotes its Kummer image. Computing $I_r$ does not require computing $C$. The exact sequence and naturality give
$$
 I_r/C=3^{r-1}\mathrm{Sha}(B/k)[3^r]\subseteq\mathrm{Sha}(B/k)[3].
$$
If $\xi\notin I_1$ some local Kummer test already fails. Otherwise membership in every $I_r$ is equivalent to $\alpha_t$ belonging to the maximal divisible subgroup of $\mathrm{Sha}(B/k)[3^\infty]$. Indeed this torsion group has finite three-torsion by Selmer finiteness, so its Pontryagin dual is finitely generated over $\mathbb Z_3$ by compact Nakayama. The torsion group is therefore a sum of finitely many copies of $\mathbb Q_3/\mathbb Z_3$ and a finite group. For an element of order dividing three, any $3^{r-1}$-preimage is automatically killed by $3^r$.

The signed analogue uses the image through length $2r-1$ in $\operatorname{Sel}_{\lambda_0}$, whose image in $\mathrm{Sha}(B/k)[\lambda_0]$ is $(-3)^{r-1}\mathrm{Sha}(B/k)[\lambda^{2r-1}]$. Again every preimage of a class killed by $\lambda_0$ is automatically killed by the composite. The entire target Kummer image lifts using the same target point.

Run the following searches in parallel.

1. Enumerate $P\in B(L)$ with $gP-P=\eta_g$ for $\operatorname{Gal}(L/k)$. Such a $P$ exists exactly when $\alpha_t=0$. A solution over $\bar k$ is automatically fixed by $\Gamma_L$.
2. Compute successive $I_r$ and stop negatively as soon as $\xi\notin I_r$.

Each terminating answer is sound. The only possible nontermination is $\alpha_t$ nonzero and divisible. On a twist already satisfying the finite condition of [C02](../C02/fixed-twist.tex), the negative search **never** succeeds, in either rank case. That finite condition proves divisibility itself. The sharp remaining test for that twist is a positive rank witness, equivalently $\alpha_t=0$ or $\operatorname{corank}_3\mathrm{Sha}(B/k)=0$ by (1) of [amplification](amplification.md). Thus excluding the nonzero divisible value on an arbitrary twist is formally weaker than finiteness, but on this particular certified twist its effect is equivalent to three-primary finiteness. The genuinely weaker group assumption can instead range over the family as in the amplification result.

With finite three-primary $\mathrm{Sha}$, the two searches always decide the chosen twist. There is also a terminating certificate for the entire residual Kummer subspace. Enumerate $B(k)$ in parallel with the $I_r$ and compare the span of the enumerated Kummer classes with $I_r$. Equality sandwiches $C$ exactly, and it eventually occurs because $C$ is finite and the finite three-primary group has bounded exponent. At equality that group is killed by $3^{r-1}$, since a nonzero element of order at least $3^r$ would yield a nonzero element of $I_r/C$. Rank follows by subtracting $\dim B(k)[3]$ from $\dim C$. These procedures require no advance bound on the exponent, on $r$, or on the height of a point.

## Finite effectivity details

Here is one brute force account of the finite descent input, paralleling the elliptic case of `paper/decision.tex`. It works also with any specified isogeny of abelian varieties in characteristic zero.

* Compute the finite geometric kernel $N$ and its action over a finite splitting field by elimination. Choose a computable finite set $S$ containing infinity, the primes dividing the degree, and all bad places for the varieties and isogeny. An oversized set is sufficient, obtainable by spreading the finite equations, group laws, smoothness and kernel data over a localization of the integers. The Kummer condition off $S$ equals the unramified condition, by good reduction and the finite-field Lang theorem. A global cocycle to $N$ unramified off $S$ factors together with the action through a finite Galois extension unramified there of degree at most $|N||\operatorname{Aut}N|$, by the homomorphism to the affine semidirect product. Inertia acts trivially on $N$ off $S$, so unramifiedness of the class gives literal vanishing on inertia.
* Such fields can be enumerated with a stopping bound. In local degree with ramification index $a$ the different exponent is at most $a-1+a v_v(a)$ in the normalized extension valuation. Over the maximal unramified subextension take an Eisenstein uniformizer and use its polynomial derivative. The valuations of its nonzero terms have distinct residues modulo $a$, with the leading term giving the upper bound. The discriminant formula now bounds the absolute discriminant in terms of $k,S$ and the degree bound. For completeness, for degree $b$ and discriminant at most $\Delta$, Minkowski's second theorem on the product of real intervals and complex unit disks gives product of successive minima at most $\sqrt\Delta$. Every minimum is at least one by the norm of a nonzero integer. Obtain $b$ independent algebraic integers $z_i$ with all conjugates bounded by $\sqrt\Delta$. Among $\sum_{i=0}^{b-1} m^i z_i$ for nonnegative integers $m\le\binom b2(b-1)$ some element is primitive, since each pair of embeddings agrees at at most $b-1$ values. This bounds the monic integral polynomial coefficients, so finite enumeration with tests for embeddings of $k$, ramification and normality suffices. Enumerate the finite-group cocycles and compare them on common finite quotients.
* At $v\in S$, with $U/k$ a Galois field splitting the action and the cocycle $z$, the local Kummer test is existence of $P\in B(U_w)$ satisfying $gP-P=z_g$ on the decomposition group, for the **source** variety $B$ of the isogeny. This follows from the defining cohomology sequence and vanishing of $z$ on $\Gamma_{U_w}$. The equations descend to the local torsor under $B$ by finite Galois descent, or one can write them in restriction-of-scalars coordinates with the finite multiplication table of $U_w/k_v$. The resulting variety is smooth and proper because it becomes $B$ over $U_w$. This is decidable by real closed field elimination or the decision procedure for a fixed finite extension of $\mathbb Q_p$. An alternative at finite places is to search simultaneously for solvable nonsingular Hensel neighborhoods in local charts and for failure of a primitive solution modulo a prime power in projective equations. The projective model can use the restriction of scalars of the projective ambient space via the product of all conjugate factors and the Segre embedding, where permutation of tensor factors supplies descent. The closed equations descend by linear algebra. Compactness gives the finite negative witness, and smoothness and density give the positive witness, allowing arbitrary precision to handle denominators. All local constants here are algebraic with computable embeddings.

This establishes effectivity of every fixed-length Selmer image and of the finite condition in the amplification. The tower itself can therefore be selected recursively without implementing the auxiliary cochain choices. At each step enumerate cube classes satisfying the stated finite support, splitting and old local constraints and check all $3^i$ conditions at the fixed length. A qualifying step exists by the proof. If orientations or extra Frobenius conditions are desired, include them as finite conditions in the construction. Both the enumeration of cube classes and the finite verification are in principle effective.

## What this gives for $X$

There is an exact equivalence
$$
 X(k)\ne\varnothing
 \quad\Longleftrightarrow\quad
 \exists\, [H:k]\le2,\ t\in H^\times/H^{\times3}
       \text{ with }\alpha_t=0\text{ over }H .
$$
For the forward implication take a rational point $P$. The tangent directions solve a binary quadratic over $k$, hence one is defined over a field $H$ of degree at most two, including the case of an identically zero quadratic. For a representative $v$ of the direction the restriction is $F(aP+bv)=b^3F(v)$. If $F(v)=0$ the line is contained in $X$ and works on any $Y_t$. Otherwise $t=F(v)$ and $z=b$ give the required line on $Y_t$. This gives an $H$-point on $S_t$ and then on $T_t$. The reverse implication uses `fano:point` and the quadratic secant argument. There is no assumption of positive rank in this equivalence.

For a given finite set of fields and finite sets of places in each, restricting $t$ to be unramified elsewhere leaves only finitely many cube classes. They are computable by the unit and ideal-class sequences or by the same finite extension enumeration for $\mu_3$. Hence under the external number-field finiteness theorem one can decide that restricted question, uniformly in the finite input. The full displayed existential ranges over infinitely many fields and twists. Checking each separately does not give a terminating negative search. In the promised cases of `masterend.tex` the missing ingredient is supplied by the proposed theorem making the Brauer–Manin obstruction complete. For arbitrary cubics the separate geometric and arithmetic exceptional cases of `OPEN.md` still matter.
