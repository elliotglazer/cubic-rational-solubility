# A binary cubic twist lemma with prescribed Frobenius

Research draft, 21 December 2026. Independent audit requested. No claim of novelty is intended. The argument uses first isogeny Selmer groups and the square orders of finite elliptic Tate–Shafarevich groups. It requires no prescription of individual Cassels–Tate pairing values.

## Proposed lemma

Let $k$ be a number field, $\zeta_3\notin k$, and let $g(Y,Z)$ be a separable binary cubic with splitting field $L/k$ of group $S_3$, disjoint from $k(\zeta_3)$. Let $\epsilon$ be the sign on its roots and $\chi$ the mod-3 cyclotomic character. Set
$$
K=k(\zeta_3,\sqrt{\operatorname{disc}g}),\qquad M=L(\zeta_3).
$$
Fix a finite Galois extension $H/k$ containing $M$. Assume
$$
\operatorname{Hom}(\operatorname{Gal}(H/M),\mathbf F_3)=0. \tag{1}
$$
For $t\in k^\times$ set $C_t\colon tX^3+g(Y,Z)=0$ and $E_t=\operatorname{Jac}(C_t)$. Assume that the 3-primary Tate–Shafarevich groups of $E_t$ and its indicated 3-isogenous curve are finite over $k$.

Fix a set $S$ of finite primes containing the primes above $2,3$, of nonintegrality of $g$ or nonunit discriminant, and if necessary any further bad primes of $E_1$ and the isogeny. Prescribe $t_v\in k_v^\times/k_v^{\times3}$ at $v\in S$ such that $C_{t_v}$ has local points. At archimedean places solubility is automatic.

Then one can arrange $t$ having those local classes and $C_t(k)\ne\varnothing$. Its new prime support, meaning the places outside $S$ with valuation nonzero modulo 3, can have the following form. Every listed prime can avoid any fixed finite set and be unramified in $H$. Each may be assigned any specified conjugacy class in $\operatorname{Gal}(H/k)$ satisfying the indicated restrictions, and any nonzero valuation modulo 3.

| Type | $\chi$ | $\epsilon$ | permutation on the three roots | purpose |
| --- | --- | --- | --- | --- |
| A | $-1$ | $-1$ | transposition | remove a dual class |
| B | $-1$ | $+1$ | identity | remove a primary class |
| C | $+1$ | $-1$ | transposition | adjust the ray class without changing either Selmer structure |

First use one type A prime per dimension of the initial dual group. Then use one type B prime per excess dimension of the initial primary group above one. One type C prime suffices to finish. A specified finite list of type C primes can be incorporated as well. The type C prime is optional as described below, so one may use only $\chi=-1$ primes. One may add as many extra (A,B) pairs as desired before finishing.

The resulting isogeny Selmer dimensions are **one and zero**, and the soluble curve has rank one as a torsor with a rational point. Hence any fixed finite excluded subset of $C_t$ can be avoided.

## The constant module and distinguished class

Over $\bar k$, the deck transformation on $C_t$ scaling $X$ by $\zeta_3$ fixes the three simple branch points $R_i$ on $X=0$. Taking $R_1$ as origin gives an order-three origin-preserving automorphism. Its fixed subgroup is the group of differences of these three points, of order three, and the induced Galois action on that subgroup is the sign $\epsilon$ of the permutation. Indeed the permutations of an affine line over $\mathbf F_3$ are precisely the affine linear maps and the multiplier is their sign. The same map is obtained when a different branch origin is chosen.

Quotient by this subgroup to obtain the dual 3-isogenies
$$
E_t\xrightarrow{\phi_t} D_t \xrightarrow{\psi_t} E_t,\qquad
V=\ker\phi_t=\mathbf F_3(\epsilon),\quad
V^*=\ker\psi_t=\mathbf F_3(\epsilon\chi).
$$
Here $V^*$ denotes the Cartier dual. These modules are independent of $t$. The distinguished class
$$
c\in H^1(k,V),\qquad \sigma\mapsto R_{\sigma(1)}-R_1
$$
is also independent of $t$. Its restriction to $G_K$ cuts out $M/K$, since a three-cycle is a nonzero translation. It is nonzero. The image of $c$ in $H^1(k,E_t)$ is the class of $C_t$ up to sign, by the definition of the torsor cocycle using $R_1$. Thus $C_t$ is soluble over any completion or over $k$ exactly when $c$ belongs to the corresponding $\phi_t$-Kummer image. For another description of the isogeny attached to binary cubics see [Alpöge–Bhargava–Shnidman, §3.2](https://link.springer.com/article/10.1007/s00208-024-03054-w).

## Local images at the new primes

Let $\mathfrak q\notin S$ be unramified in $H$, with Frobenius $\rho$. Write $W_\phi,W_\psi$ for the local Kummer images in $H^1(k_{\mathfrak q},V)$ and $H^1(k_{\mathfrak q},V^*)$. For an unramified parameter (valuation divisible by 3), these are the unramified images by good reduction. For a ramified parameter their dimensions are
$$
\dim W_\phi=\dim(V^*)^\rho,\qquad
\dim W_\psi=\dim V^\rho.
$$

Indeed $C_t$ becomes $C_1$ by scaling $X$ with a cube root, and the resulting Jacobian twist is by the deck automorphism. At a ramified parameter the inertia invariants of $E_t[3^\infty]$ are exactly $V$ because inertia on the good untwisted Jacobian is trivial and the induced deck automorphism has exactly three fixed points. The corresponding invariants for $D_t$ are $V^*$. Over the algebraic closure the quotient is identified with the original curve by the endomorphism $1-\zeta_3$, whose dual differs by a unit in the CM ring, so the descended deck action has precisely this dual kernel as fixed subgroup. On local points the isogeny cokernel can be computed on the finite 3-primary subgroup, since multiplication by three is an automorphism on the complementary prime-to-three and pro-residue-characteristic parts. The rational 3-primary domain is killed by the isogeny. This gives the dimensions above, in agreement with [Koymans–Smith, §4.2](https://arxiv.org/pdf/2405.09311).

By local duality and the Euler characteristic formula, the local cohomology dimension on either side is $\dim V^\rho+\dim(V^*)^\rho$. Thus at type A primes the primary condition changes from zero to the whole one-dimensional space and the dual from the whole space to zero. At type B it is the reverse. At type C both spaces are zero. These descriptions are independent of the ramified unit and of which nonzero valuation is chosen. At each type the localization of $c$ is zero, since the root permutation has a fixed letter.

## Killing the two groups

Start with abstract dual Selmer structures on $V,V^*$, using the prescribed Kummer conditions at $S$ and unramified conditions elsewhere. Denote their finite global Selmer groups by $U,U^*$. The local conditions are orthogonal by local Tate duality for dual isogenies, with the unramified conditions dual away from $S$. The class $c$ belongs to $U$. At each new prime change the corresponding local structures to the ramified ones just calculated.

* If $U^*\ne0$, take $0\ne z\in U^*$. Choose a type A prime with the required external Frobenius and $z$ evaluating nontrivially in unramified local cohomology. The dual group drops one dimension. The primary group is unchanged, as the global difference of dimensions increases by one by Poitou–Tate (equivalently Greenberg–Wiles). Repeat until $U^*=0$.
* If $\dim U>1$, take $u\in U\setminus\langle c\rangle$. Choose a type B prime with the required external Frobenius and $u$ evaluating nontrivially. The primary group drops one dimension and retains $c$. The dual remains zero by the same dimension calculation. Repeat until $U=\langle c\rangle$.
* Starting with the dual group zero, any extra type A prime increases $\dim U$ by one. Another type B step removes that dimension. This gives the asserted optional pairs.

Here is the Frobenius justification. For either module, restriction to $G_K$ is injective in cohomology since $[K:k]=4$. On that subgroup a nonzero restriction is a homomorphism cutting out a cyclic cubic extension, normal over $k$, with conjugation given by the corresponding module character. In the first step the field for $z$ is independent of $M/K$ by the distinct characters $\epsilon\chi,\epsilon$. In the second step the field for $u$ is independent by $u\notin\langle c\rangle$. Hence in both cases it is disjoint from $H$ over $K$, since inclusion would produce a cyclic quotient over $M$ contrary to (1). Extend the prescribed external Frobenius to the compositum. Multiplying by elements over $H$ can set the relevant cocycle value arbitrarily. The selected Frobenius acts trivially on the appropriate module, so this is exactly the unramified evaluation. Nonvanishing does not depend on the choice of conjugate. Chebotarev supplies a suitable prime.

## Global realization

Choose a ray modulus supported in $S$ deep enough that elements congruent to one are local cubes there. Let $B$ be the ray class group modulo cubes and $R_B$ the corresponding elementary abelian 3-extension of $k$. It is disjoint from $H$ over $k$. Indeed, by (1) a cyclic cubic quotient would factor through $\operatorname{Gal}(M/k)=S_3\times C_2$, which has none.

Choose $f\in k^\times$ realizing the prescribed local classes by weak approximation. Write $Q$ for all auxiliary primes chosen except the final place $\mathfrak t$. Set the final ray class to satisfy
$$
e[\mathfrak t]=[(f)_{S^c}]-\sum_{\mathfrak q\in Q}e_{\mathfrak q}[\mathfrak q]
\quad\text{in }B,
$$
where the exponents are the prescribed nonzero valuations mod 3 and $(f)_{S^c}$ denotes the principal divisor away from $S$. For a type C final prime one can combine this condition with any allowed external class using disjointness and Chebotarev.

Alternatively the last type A or B prime can itself carry this ray condition. Insert an extra pair if needed to provide such a last prime. For an evaluation field over $K$ from the previous section, its compositum with $M$ has Galois group over $K$ a sum of copies of the nontrivial characters $\epsilon$ or $\epsilon\chi$. It is therefore disjoint over $K$ from $K R_B$, whose character is trivial. The resulting joint 3-extension over $K$ intersects $H$ in exactly $M$ by (1), as any nontrivial 3-group has a quotient of order 3. This allows simultaneous prescription of the evaluation, ray class and external Frobenius.

The ray equation gives a fractional ideal $\mathfrak J$ away from $S$ and an element $d\equiv1$ at the modulus with
$$
\mathfrak t^e\prod_{\mathfrak q\in Q}\mathfrak q^{e_{\mathfrak q}}
=(f)_{S^c}\mathfrak J^3(d).
$$
Taking $t=fd$ realizes precisely the desired support **modulo cubes**, even with arbitrary ideal class group. The abstract Selmer structures are now the actual structures for $E_t,D_t$.

## Passing from Selmer to a point

The dual group zero implies that $\psi_t$ is injective on the finite 3-primary Tate–Shafarevich groups, hence $\phi_t$ is surjective there by their perfect duality. Both orders are squares by the alternating pairing, so the kernel of $\phi_t$ on these groups has square order. Its order is at most three by the primary Selmer dimension one. It is therefore trivial. Thus $c$ gives a soluble torsor. Also $D_t(k)/\phi_t E_t(k)$ has order 3 while $E_t(k)/\psi_t D_t(k)$ is trivial. Since neither kernel has nonzero $k$-points, composition gives rank one. In particular the assertion includes a point off any prescribed finite set.

## Limits

This proof requires availability of the two indicated types of $\chi=-1$ primes and condition (1), or an equivalent independence verification for the fields actually used. It does not cover a binary cubic with sign equal to the cyclotomic character. The ordinary diagonal case has a different argument in [diagonal-single.md](diagonal-single.md). If a simultaneous construction modifies $t$ by later primes, it must keep the old local classes and the selected ramification types. Further silent primes of type C then leave both Selmer groups unchanged.
