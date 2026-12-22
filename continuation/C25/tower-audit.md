# C25. Stronger conditional tower growth and audit

**Revision note.** This review concerns an earlier proof. The [current paper](../C17/towerparity.tex) removes the finiteness assumption for the doubled corank bound by self-duality over the base field. The finite-pairing checks below apply to both proofs.

The versions of [C17/towerparity.tex](../C17/towerparity.tex) and [C17/cubetower.tex](../C17/cubetower.tex) checked here had 314 and 199 lines respectively. I find no gap in either. Their hypotheses and notation are used throughout.

## 1. Doubling the conditional rank gain

Fix the curve and first take even dyadic valuation of the twisting parameter, replacing the parameter by twice itself in the odd case. If $\mathrm{Sha}(E/F_n)[3^\infty]$ is finite, the entire negative rational Tate space of divisible Sha over $K$ vanishes. Indeed its $b=1$ part descends to $\mathbf Q(v_0)$ by restriction and corestriction and injects by restriction into the rational Tate space over $F_n$. Thus this part vanishes. The operator $u$ interchanges the two $b$ signs in the negative part, so the $b=-1$ part vanishes too. This argument does not assume finiteness over the nonreal field $K$.

Consequently $h_K$ is the dimension of a rational Mordell--Weil space after extending scalars. On the negative rational space $t^4=-1$, and $X^4+1=\Phi_8(X)$ is irreducible over $\mathbf Q$. Thus $4\mid h_K$, making $h_K/2$ even. The parity theorem now applies with the favorable sign to **every** projective direction with $c_1\ne0$. For each step $j=2,\ldots,n$ there are $2\cdot3^{j-2}$ such new directions. There is also one at $j=1$. The independent starred summands of cubetower.tex contribute dimension at least two apiece. Finiteness at the top suffices for all rank conclusions by restriction. We get
$$
 \begin{aligned}
  \operatorname{rank}E(F_1)-\operatorname{rank}E(F_0)&\ge2,\\
  \operatorname{rank}E(F_j)-\operatorname{rank}E(F_{j-1})
                       &\ge4\cdot3^{j-2} &&(2\le j\le n),\\
  \operatorname{rank}E(F_n)-\operatorname{rank}E(F_0)
                       &\ge 2\cdot3^{n-1} &&(n\ge1).
 \end{aligned}
$$
The same holds on omitting $\sqrt2$ in the even-valuation case with the corresponding finiteness assumption.

Without finiteness one still gets $s(E/F_n)\ge3^{n-1}$ for $n\ge1$. If $h_K/2$ is even, the same doubled count applies to coranks. If it is odd, the starred base dimension is at least one, and the $c_1=0$ directions add at least $3^{n-1}-1$. Irreducibility of $\Phi_8$ over $\mathbf Q$ by itself gives no extra divisibility for a rational **three-adic** Tate module. The distinction is necessary in the unconditional assertion.

## 2. Projected parity and the finite quotient

[Mazur and Rubin, Remark 4.2 and Propositions 4.4 and 5.2](https://arxiv.org/pdf/math/0512085#page=9) apply to the actual norm kernel. The diagonal identification of the two kernels commutes with the semilinear actions. For a cubic extension the intermediate field in Proposition 5.2 is $K$, and the quotient identification uses the ordinary elliptic Kummer map. It respects both involutions. The local Tate pairing is symmetric and invariant, including when places are permuted. Thus taking simultaneous eigenspaces preserves complementary local Lagrangians and the self-annihilating global image of [Mazur and Rubin, Proposition 1.3](https://arxiv.org/pdf/math/0512085#page=4). On the starred global image the alternating projection pairing has exactly the stated kernel, by taking projections and using self-annihilation. This proves the projected formula.

The matrix $g-g^{-1}$ on the three copies has diagonal kernel and maps onto the sum-zero triples by successive differences. Its transpose is negative, so it induces the asserted skew-dual isomorphism $T:A^\vee\to A$. For a precise direct justification of the symmetry of $C$, apply [Poonen and Stoll, Corollary 6](https://math.mit.edu/~poonen/papers/sha.pdf#page=11) to $A\times A$ and the Poincaré bundle pulled back by $(1,T^{-1})$. Its associated symmetric map, up to a common sign, is
$$
               (x,y)\longmapsto(T^{-1}y,-T^{-1}x).
$$
The resulting pairing on the odd-primary part is alternating, so $C(x,y)-C(y,x)=0$. The computed signs on $C$ are correct. Hence $D=C(u\,\cdot,\cdot)$ is alternating on the negative part and invariant under $b$, giving a perfect alternating starred pairing. On the starred part $u\lambda$ is self-adjoint because each factor is skew-adjoint on the negative space, both commute, and conjugation by $b$ negates both. The resulting alternating form has radical $X[\lambda]^*$, so its order is a square as the ratio of two squares. This gives the even finite term without any full Sha finiteness hypothesis.

Conjugation sends $\lambda$ to $-\lambda$, hence twists the Kummer map on $A(K)/\lambda A(K)$ by the sign. Its image in the natural action on $H^1(K,A[\lambda])$ has the same starred dimension by $u$. The torsion kernel and cokernel have equal negative orders, and each contributes equally to the two starred halves. This cancels the $e$ term of the ordinary elliptic calculation. The free negative lattice and negative Tate module over $\mathbf Z_3[\sqrt{-3}]$ have no torsion since the square of the uniformizer is $-3$. Reduction by the uniformizer halves the $\mathbf Z_3$ rank and taking either $b$ eigenspace halves it again. The divisible group is $\lambda$-divisible, so reduction to the finite quotient is surjective on $\lambda$ kernels. Finally Shapiro on restriction of scalars and its local version respect the displayed $P$ action. These checks give precisely $(h_L-h_K)/4\equiv h_K/2+\delta\bmod2$.

## 3. Dyadic open and projective independence

At each original abscissa the unperturbed division-polynomial derivative has valuation three. The perturbation at the abscissa has valuation at least seven because the three terms changed have valuations at least seven, eight, seven. The Hensel displacement therefore has valuation at least four. The ordinate equation has error of valuation at least four and derivative valuation $3/2$, giving a unique lift of displacement valuation greater than $3/2$. Thus the equivariant bijection on all eight nonzero torsion points is valid, with negation respected. It suffices for irreducibility and the action of $a$. The remaining local count is the one checked in [c17-audit.md](c17-audit.md), and when $c_1=0$ the dyadic local algebra splits, so its norm quotient vanishes.

In the elementary cubic group the projection for a chosen index-three subgroup is its average minus the whole-group average on rational spaces. Distinct index-three subgroups generate the full group. The selected subgroup also projects onto the Galois group of the entire preceding layer since its defining linear form has last coefficient one. The claimed direct sum and separation from the preceding layer follow, including after adjoining $\sqrt2$ by disjointness. All these projectors commute with $b$ because its conjugation on the elementary group is inversion.
