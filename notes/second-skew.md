# A parity criterion with a second skew endomorphism

Research note. This is an algebraic lemma, independent of the existence of simultaneous twists with the required pairing ranks.

## Paired finite groups

Let $A=A_0\oplus A_1$ be an orthogonal sum of finite abelian $3$-groups with perfect alternating pairings into $\mathbf Q/\mathbf Z$. Suppose $\lambda$ and $D$ exchange the summands, commute with each other and are skew-adjoint. Assume $\lambda^2=-3$. Write
$$
K_r=\ker\lambda\cap\operatorname{im}\lambda^{r-1},\qquad E_r=K_r/K_{r+1}\quad(r\geq1).
$$
These graded spaces are killed by three. They are zero eventually, since $A$ is finite. The pairing
$$
B_r(x,y)=\langle\widetilde x,y\rangle,\qquad\lambda^{r-1}\widetilde x=x,
$$
induces a perfect pairing on $E_r$. Changes of lift pair trivially since $y\in\operatorname{im}\lambda^{r-1}$. The null space on $K_r$ is exactly $K_{r+1}$: indeed $K_r^\perp=\operatorname{im}\lambda+\ker\lambda^{r-1}$, by perfect duality. Skew-adjointness gives $B_r(y,x)=(-1)^rB_r(x,y)$. For odd $r$ it pairs each grade with itself and each grade dimension is even. For even $r$ it pairs opposite grades perfectly. The operator $D$ remains skew-adjoint for this pairing by commutation.

If the two grades of $K_2$ have dimension at most one, they have equal dimension, and $D K_2=0$. Indeed all $E_r$ of odd $r\ge3$ must vanish. If $K_2\ne0$, exactly one even $r\ge2$ survives, and $E_r=K_2$ is a hyperbolic plane with its two isotropic grade lines. A grade-exchanging skew-adjoint endomorphism of that plane is zero. Explicitly $B_r(x,Dx)=0$ and $Dx$ is in the opposite line for every homogeneous $x$.

## Arithmetic consequence

Let $B_0,B_1$ be principally polarized abelian varieties with isogenies $\lambda_i:B_i\to B_{1-i}$ giving a skew-adjoint pair and $\lambda_{1-i}\lambda_i=-3$. Let $D_i$ be a second skew pair commuting with $\lambda$. Assume finiteness of the $3$-primary Tate–Shafarevich groups $A_i$ and use their Cassels–Tate pairings from the polarizations. The hypotheses of the preceding calculation hold by functoriality.

Let $L_i$ denote the $\lambda_i$-Selmer groups with primary pairing the restriction of the Cassels–Tate pairing along $L_i\to A_i$. Assume a class $\theta\in L_0$ with $\theta$ and $D\theta$ both nonzero in cohomology, spanning the radicals on the two sides respectively. Then $\theta$ and $D\theta$ are both global Kummer classes. This applies in particular if $\dim L_0=\dim L_1=1$.


Indeed $L_i$ surjects onto $(K_1)_i$, so the radicals map onto $(K_2)_i$ since $(\ker\lambda)^\perp=\operatorname{im}\lambda$. The preceding argument shows $D$ kills $K_2$, so $D\theta$ dies in $A_1$. This forces $(K_2)_1=0$, whence $(K_2)_0=0$ too. Thus $\theta$ also dies.

This rules out an apparent even-parity problem if the two pairing hypotheses can be arranged. Vanishing of the primary pairing alone does not suffice. For example take paired groups $(\mathbf Z/9)^2,(\mathbf Z/3)^2$, with determinant pairings divided by 9 and by 3. Use reduction and negative multiplication by three for the two $\lambda$ maps. The first kernel is two-dimensional and has zero primary pairing although it consists of genuine group classes. This explains why an inference from that vanishing alone would be invalid.

## Source of the second operator

For the $A_2^3$ marking of $E_6$, suppose the simultaneous rotation $z$ through $120^\circ$ on all three factors is carried to $z^{\chi}$ by Galois, with $\chi$ cyclotomic mod three. Then $D=z-z^{-1}$ on the lattice carries the same sign as $\lambda$, preserves both roots and weights and is skew for the root pairing. It therefore gives a second skew pair on the principal intermediate lattice of prym-affine.md, commuting with the CM operator. It satisfies $D^2=-3$. No commutation with the entire Weyl group is asserted. On the smaller subgroup this operator is useful because $D\theta$ can be nonzero even though the graded pieces of the residual representation are small.

