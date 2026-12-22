# Local points suffice for the absolute affine equation

This strengthens Lemma `basejoint:absolute` of `paper/basejoint.tex`. It does **not** remove the Brauer–Manin condition from the subsequent line-residue and interpolation arguments. In fact the linear tests at the lines already realize every class of the three-torsion quotient of the Brauer group, as shown separately in [line-brauer.md](line-brauer.md).

**Theorem.** Let $X$ be a smooth cubic surface over a number field $k$. Write $D=V\otimes\mu_3$ and $C(g,h)=(0,f_g\rho_g\eta_h)$ with the cochain conventions of `basejoint:equation`. If $X(k_v)\ne\varnothing$ for every place, then $[C]=0\in H^2(k,D)$. Thus the absolute first equation $dB_0=C$ has a solution without a local Kummer or Brauer orthogonality requirement on that solution.

No Tate–Shafarevich finiteness assumption for abelian varieties enters this result. The proof below is independent of the finite computations in Section 5.

## 1. A small representation lemma

Let $G$ be a finite group acting on a free finite-rank integral lattice $A$, with the nontrivial part of $A\otimes\mathbb Q$ of dimension at most six. There is a cyclic three-subgroup of $G$ detecting $H^1(G,A)[3^\infty]$.

Indeed restrict first to a Sylow three-subgroup $S$, injectively on three-primary cohomology by transfer. Let $W$ be the nontrivial part over $\mathbb Q$ for $S$, still of dimension at most six. We claim some $g\in S$ has $W^g=0$. This is immediate if $W=0$. For irreducible $W\ne0$, choose a nonidentity central element of the image of $S$ on $W$. Its fixed space is a proper invariant subspace, hence zero.

If $W$ is reducible, each rational irreducible summand has dimension less than six and at least two. Each has cyclic image of order three. To see this, nonlinear complex irreducibles of a three-group have degree at least three, since their degrees divide the group order. A nontrivial complex irreducible cannot equal its conjugate: a central element of order three in its image acts by a nonreal scalar. Thus a nonlinear irreducible in a rational module would already contribute at least six dimensions with its conjugate. Only linear characters remain, hence the image on the summand is abelian. A rational irreducible of an abelian three-group is the Galois orbit of a character, with multiplicity one, equivalently the module of a field factor of the rational group algebra. A character of order $3^a$ contributes $2\cdot3^{a-1}$ dimensions. Therefore each summand has dimension two and is nontrivial on every element outside a proper index-three kernel. There are at most three such kernels. Their union misses some $g$, since each has cardinality $|S|/3$ and they all contain the identity.

Consequently $A^g=A^S$, also integrally. Restriction $H^1(S,A)\to H^1(\langle g\rangle,A)$ is injective. For a cocycle trivial on $\langle g\rangle$ after adjustment by a coboundary, write it as $s\mapsto s u-u$ over $A\otimes\mathbb Q$ by averaging. Then $g u=u$, so $u$ is $S$-fixed and the adjusted cocycle vanishes.

Apply this to $A=\operatorname{Pic}(\bar X)$, rank seven with $H=-K_X$ invariant, and the line-image group $G$. Inflation is an isomorphism on $H^1$, because a continuous homomorphism from the splitting kernel to the discrete free lattice has finite, hence zero, image. Chebotarev gives a place with the detecting cyclic decomposition group. Thus
$$
 \boxed{\qquad \mathrm{Sha}^1(k,\operatorname{Pic}(\bar X))[3^\infty]=0 .\qquad}
$$
The same proof works for any number-field Galois lattice with at most six nontrivial rational dimensions.

## 2. An origin for the unit torus

Write $\mathcal L$ for the 27 lines, $P=\mathbb Z^{\mathcal L}$, $s:P\to A$ for the line class map, $N=\ker s$, and $U=X\setminus\bigcup\mathcal L$. Since line classes generate the Picard group, the sequence is exact on the right as well. Write $T_M=\operatorname{Hom}(M,\mathbf G_m)$ for the torus with character lattice $M$, and $\mathcal T=T_N$. Then
$$
       1\longrightarrow T_A\longrightarrow T_P
                   \longrightarrow\mathcal T\longrightarrow 1 .
$$
The exact sequence $1\to\bar k^\times\to\bar k[U]^\times\to N\to0$ defines a $\mathcal T$-torsor $\mathcal Y$. Concretely its geometric points are homomorphisms $\bar k[U]^\times\to\bar k^\times$ equal to the identity on constants. After a basis of $N$ and lifts to units are chosen, this is a split torus with its resulting affine Galois action. Evaluation gives a canonical morphism $U\to\mathcal Y$. A rational point on $\mathcal Y$ equivalently permits a Galois-equivariant choice of multiplicative representatives $u_n$ of all unit classes, normalized to value one at that point of the torsor.

The class $[\mathcal Y]$ is killed by three. A general line section of the surface gives a degree-three zero-cycle in $U$, and evaluation and transfer give this assertion. Under the local point hypothesis, $U(k_v)$ is nonempty by smoothness and local density, so the class is everywhere locally trivial. The connecting map into $H^2(k,T_A)$ is injective by Hilbert 90 for the quasi-trivial $T_P$. Its value therefore lies in $\mathrm{Sha}^2(k,T_A)[3]$. The perfect duality of this group against the corresponding three-primary part of $\mathrm{Sha}^1(k,A)$ follows from [Milne, Arithmetic Duality Theorems, I.4.20(a), p. 73](https://www.jmilne.org/math/Books/ADTnot.pdf#page=73), applied to the finitely generated lattice $A$ and all places. Section 1 gives
$$
                   \mathcal Y(k)\ne\varnothing .
$$
This also implies that the unit extension splits equivariantly. No point of $X(k)$ has been used. If desired a splitting is effectively findable by search over algebraic numbers and finite Galois fields of definition, checking the finite list of basis representatives and their transformation rules.

## 3. The class of the absolute equation

The more precise identity, valid before assuming local points, is
$$
 \boxed{\quad 2[C]=p_*\,\partial_3[\mathcal Y]\quad\text{in }H^2(k,D).\quad}
$$
Here $\partial_3$ is the multiplication-by-three connecting map on $\mathcal T$, with $\mathcal Y$ taken in the evaluation convention in Section 2. The map $p:\mathcal T[3]\to D$ is the dual of
$$
 V^\vee\longrightarrow N/3,\qquad
                  y\longmapsto\sum_{L\in\mathcal L} y(r_L)[L].
$$
For clarity this lies in $N/3$ because the sum of intersection numbers times line classes sends a skew difference $A_1-A_2$ to $-6(A_1-A_2)$ in the Picard group, by summing the five pairs through each line. Skew differences generate $V^\vee$ under the intersection identification with $H^\perp$ modulo three. See [bracket-lift.md](bracket-lift.md), §5.

Put $K=k(X)$, $K'=k(Q)$. The latter has degree two over $K$, and both are geometrically integral function fields over $k$. Let $B_{\rm geom}\in C^1(K',D)$ be the geometric first solution from the moving direction, so $dB_{\rm geom}=C|_{K'}$. The only geometric residue of that cochain over a generic line $L$ comes from the divisor $D_L$ where the direction equals $L$, and is $r_L$ with residue degree one. This is exactly the local calculation of `basejoint:line`. Off the 27 such divisors the geometric cochain restricted to geometric Galois is unramified. For the geometric calculation $C$ is zero and the restricted cochain is an honest cocycle.

Since restriction to $K'$ kills $[C]|_K$, transfer gives $[C]|_K=0$ as two is invertible. Choose $B_K$ with $dB_K=C|_K$, with no local conditions. Form a cochain on $K$
$$
      B_\Sigma=2B_K+\operatorname{cor}_{K'/K}
                     (B_{\rm geom}-\operatorname{res}_{K'/K} B_K),
$$
taking any cocycle representative for the transferred class. Then $d B_\Sigma=2C|_K$. On the geometric subgroup its class is the transfer of the geometric restriction of $B_{\rm geom}$. Indeed restriction to geometric Galois commutes with this transfer because $K'/K$ remains quadratic over $\bar k$, and transfer after restriction is multiplication by two on cohomology. In particular the geometric residues of $B_\Sigma$ are exactly $r_L$ at $L$ and zero elsewhere.

Choose $y_*\in\mathcal Y(\bar k)$, write $a_g=g y_*-y_*$ in the torus, and choose $b_g\in\mathcal T(\bar k)$ with $3b_g=a_g$ continuously with $b_1=0$. Use additive notation for torus points. Let $y_{\rm gen}\in\mathcal Y(K)$ be evaluation at the generic point, and choose $s_0\in\mathcal T(\overline K)$ with $3s_0=y_{\rm gen}-y_*$. The cochain
$$
 u_g=g s_0-s_0+b_g\in\mathcal T[3]
$$
has differential $d b$, representing $\partial_3[\mathcal Y]$. On geometric Galois it is just the Kummer class of the unit evaluation with this origin. Consequently $p_*u$ has the same geometric residues as $B_\Sigma$.

The difference $B_\Sigma-p_*u$ on geometric Galois is now an unramified cocycle on the rational surface $\bar X$. Its class is zero, since Kummer theory and torsion-freeness of the Picard group give $H^1(\bar X,\mu_3)=0$. Geometric Galois acts trivially on $D$, so the restricted cocycle itself is zero. Its differential is inflated from the constants and normalized, hence the cochain is constant on cosets of geometric Galois and descends to a cochain over $k$. Its differential there is $2C-p_*d b$. This proves the boxed identity. Sections 1–2 give the theorem.

## 4. Use in the draft

One can choose the origin $y_*$ rational under the local hypothesis and put $b_g=0$. The descended cochain of §3 divided by two then gives a specific $B_0$, up to the indicated cocycle representatives. In practice one may also find an absolute primitive by finite search through finite quotients, as justified by existence. The argument has no dependence on later precisions, the quadratic working field or a cubic twist.

This does not force $B_0$ to have any prescribed local Kummer readings. Even with all local points, line-residue tests can have a nonzero global sum. See [line-brauer.md](line-brauer.md). In particular the new statement is consistent with known cubic surfaces having a Brauer–Manin obstruction.

## 5. Independent finite checks

[Strict check](strict_check.py) constructs a Sylow group of order 81 on the Fermat lines, acting by independent phase changes of three coordinates and a cyclic permutation. It represents $V^\vee$ by the six-dimensional span of differences of the 27 intersection rows. It enumerated the 50 subgroups and tested degree-one cocycles on generators, imposing every Cayley-edge relation and a coboundary restriction at every element. The cyclic-strict kernel was zero except at seven groups of order nine and exponent three, and two nonabelian groups of order 27 and exponent nine. In each of those exceptions it was one-dimensional.

[The Picard check](strict_pic.py) constructs a permutation primitive for each of the nine remaining cocycles by choosing the value zero at one representative of each line orbit. In all nine cases its immediate Picard image was zero modulo three. Thus the primitive already belongs to $N/3$. It follows also by this calculation and transfer that $p^\vee$ kills the cyclic-strict subgroup of $H^1(G,V^\vee)$ in $H^1(G,N/3)$ for any line image $G$. This gives a separate proof of the theorem from Section 3 by finite-module Poitou–Tate duality, since $\partial_3[\mathcal Y]$ is locally zero and any everywhere locally trivial dual class factors through the finite line image and is cyclic-strict there. The latter assertion follows by Chebotarev, first over the splitting field and then over the base.
