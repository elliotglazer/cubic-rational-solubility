# Brauer comparison for the Fano method

Research note, 21 December 2026. This proves an annihilation statement for the primary Cassels–Tate row, including certain classes which do **not** lift from the integral Picard lattice. It does not assert higher descent or that the marked row suffices.

## 1. The two maps of surfaces

Let $X:F=0$ be a smooth cubic surface over a number field $k$. Put
$$
  W_t:F(x)=t z^3,\qquad U_t=\mathrm{Fano}(W_t),\qquad J_t=\mathrm{Alb}(U_t).
$$
As usual $H=-K_X$, $R=H^\perp$ in $\mathrm{Pic}(\bar X)$, $\Lambda=R^\vee$, $M=R/3\Lambda$, with the positive form $b$ given by **negative** surface intersection. We use the geometric identification $M=J_t[\lambda]$ via differences of the 27 lines in $X$, where $\lambda=\sigma-\sigma^{-1}$ for the deck CM generator. The induced image of $\eta(g)=g\ell-\ell$ for a projected line $\ell$ in $H^1(k,J_t)$ is the Albanese torsor of $U_t$.

There is a smooth projective surface $Q$ independent of $t$, parametrizing $(x,\ell')$ for $x\in X$ and a line $\ell'$ in the ambient three-space on which $F$ has a triple zero at $x$, allowing the zero restriction. It comes with a generically double map $q:Q\to X$ (the two isotropic directions of the second fundamental form). We have a diagram
$$
       U_t \xleftarrow{b_t} \widehat U_t
           \xrightarrow{p_t} Q \xrightarrow{q} X .
$$
Here $b_t$ is the ordinary blowup of the 27 points of $U_t$ corresponding to lines on $X$, and $p_t$ is a cyclic triple cover geometrically. Its branch curves are the disjoint $D_L=\{(x,L):x\in L\}$, and
$$
                       p_t^*D_L=3E_L
$$
with $E_L$ the corresponding exceptional. The composite $\pi_t=q p_t$ sends $E_L$ isomorphically onto $L$.

To see this, project a line in $W_t$ to the first four coordinates. It becomes a line $\ell'$ with a linear functional $z$ on its vector plane such that $F|_{\ell'}=t z^3$. The projection is always a line since the center is not on $W_t$. Adjoining a point $x\in\ell'$ with $z(x)=0$ gives the incidence resolution. In a chart of the Grassmannian around a line $L\subset X$, the four coefficients of $F|_{\ell'}$ are étale parameters: the kernel of the differential is $H^0(L,N_{L/X})=0$, and both spaces have dimension four. Thus the two coordinates of $z$ give local parameters on $U_t$ and adjoining their projective kernel is the blowup. On $Q$, locally write $F|_{\ell'}=c\,u_x^3$ for a generator $u_x$ of the linear forms on the plane killing $x$. The parameters are $x$ on the framed line and $c$. The cover is $t w^3=c$. Away from these branch curves the cover is étale, which proves smoothness there too. No restriction on Eckardt points is necessary. The map $q$ is generically double since the Gauss map of a smooth cubic surface in characteristic zero is generically étale onto its image, so the second fundamental form on the tangent quotient has full rank at the generic point.

Pullback $p_t^*:\mathrm{Pic}(\bar Q)\to\mathrm{Pic}(\overline{\widehat U_t})$ is injective. The norm forces an element in its kernel to have order dividing three. A nonzero such class cuts out an étale cyclic triple cover which would split after pullback, impossible since $p_t$ is a branched cover of degree three.

## 2. A divisor formula and the lifted condition

For $D\in R$ let $I(D)\in\mathrm{Pic}^0(\bar U_t)$ denote the image of the line-difference class under the incidence principal polarization $J_t\to J_t^\vee$, up to a fixed overall convention on the sign. We claim
$$
 b_t^* I(D)=\pi_t^*D+\sum_{L}(D\cdot L)E_L .\tag{1}
$$
Indeed the incidence correspondence is the composition of the universal family of lines and its transpose as a divisor correspondence. See [Shen, after Definition 5.3 and Theorem 5.6(a), pp. 17–18](https://arxiv.org/pdf/1102.2550#page=17). The diagonal contribution pushes to zero as a divisor. Thus for a difference of line classes the image is obtained by pushing the divisor to $W_t$, pulling back in the universal line, and projecting to $U_t$. This uses the Chow correspondence, so special incidence configurations of the individual lines require no genericity hypothesis. Over the open omitting the 27 points, the pullback of $X$ on the universal line is the section given by the simple intersection point. Refined pullback for this Cartesian square (both immersions are divisors with no excess) identifies the resulting divisor with pullback by the intersection-point map. The classes of the lines generate $\mathrm{Pic}(\bar X)$, hence their differences generate $R$. The remaining coefficients are determined by intersection with each exceptional, using $E_L^2=-1$ and $\pi_t(E_L)=L$ isomorphically. This proves (1).

Let $G$ be the Galois image on the lines. For each line put $G_L=\mathrm{Stab}_G(L)$. Define
$$
 \mathcal C(G)=
 \operatorname{im}\left[
 \ker\left(H^1(G,R/3R)\longrightarrow
                  H^1(G,\mathbf F_3^{27})\right)
             \longrightarrow H^1(G,M)\right],                       \tag{2}
$$
where the first arrow is $D\mapsto(D\cdot L)_L$ modulo three and the second is natural projection. By Shapiro the inner kernel consists of classes $\widehat y$ with
$$
       \widehat y(g)\cdot L=0\pmod3\qquad(g\in G_L).
$$
If this criterion is formulated on the absolute Galois group, it automatically gives inflation from $G$. Indeed for elements fixing all lines, all evaluations are zero and the evaluation map on $R/3R$ is injective: the lines span the unimodular Picard lattice and $R$ is primitive. These arguments persist over any extension retaining the same line image.

The exact sequence
$$
 0\longrightarrow\mathbf F_3\longrightarrow R/3R
                              \longrightarrow M\longrightarrow 0
$$
is dual to $0\to M\to\Lambda/3\Lambda\to\mathbf F_3\to0$ via $b$, the latter having extension class $\eta$. Thus the obstruction to lifting is, up to normalization, $\eta\cup_b y$, and the further condition in (2) requires one common choice of lift annihilating all stabilizers. For example, split $R/3R$ as functionals on $\Lambda/3\Lambda$ normalized to vanish on $\ell_0$ and a scalar recording evaluation there. Writing an element as $(m,s)$ gives the rule
$$
      g(m,s)=(g m,s-b(gm,\eta(g))) .
$$
Consequently $\widehat y=(y,s)$ is a cocycle precisely for $ds(g,h)=b(\eta(g),g y(h))$, and its reading at a line $L$ is $s(g)+b(y(g),\ell_L-\ell_0)$, with projected class $\ell_L$. This spells out the line tests in terms of a cup primitive.

## 3. Descent to the same Brauer class for every twist

**Claim.** For every $y\in\mathcal C(G)$ there is $\mathcal B_y\in\mathrm{Br}_1 Q$ defined over $k$ such that for every $t$ (also over extensions retaining $G$) the pullback $p_t^*\mathcal B_y$ corresponds, modulo constants, to the image of $y$ under the incidence polarization and inclusion in $H^1(\mathrm{Pic}(\overline{\widehat U_t}))$.

Choose a representative $\widehat y$ and integral $D_g\in R$ lifting its values. By (2) there are integers $a_L$ with
$$
 (D_g\cdot L)\equiv (g a-a)_L\pmod3.
$$
On $\bar Q$ put
$$
 B_g=q^*D_g+\sum_L\frac{(D_g\cdot L)-(g a-a)_L}{3}D_L .
$$
By (1) the pullback is the cocycle $b_t^*I(D_g)$ minus the coboundary of $\sum a_LE_L$. The first term is a cocycle because it factors through $M$. Injectivity of $p_t^*$ proves that $B_g$ is itself a cocycle. Importantly, its displayed formula is independent of $t$. The Hochschild–Serre sequence over the number field gives the desired Brauer class modulo constants. There are only finitely many $y$ in (2), so all the classes can be chosen in advance.

One may see the resulting class on $X$ explicitly. Pushforward by $q$ gives
$$
 q_* B_g=2D_g+\sum_L\frac{(D_g\cdot L)-(g a-a)_L}{3}L
              =-\frac13\sum_L(g a-a)_L L .                          \tag{3}
$$
Here $\sum_L (D\cdot L)L=-6D$ for $D\in R$, by summing the projected line weights (or by Weyl equivariance and their total squared norm $27\cdot4/3=36$ in dimension six). Formula (3) is integral despite the displayed denominator. It is a 3-torsion cohomology class. For the vanishing below, only the existence of the unramified pushforward is needed, not this explicit simplification.

## 4. The Cassels–Tate value

Fix adelic points $x_v$ on $X$ orthogonal to $\mathrm{Br}\,X$. They may be moved in sufficiently small neighbourhoods off the 27 lines and the degeneracy locus of $q$, preserving the finitely many evaluations in use. Let $K/k$ be quadratic, disjoint from the line field, with local algebras at a finite set $S$ equal to the two-direction étale algebras $q^{-1}(x_v)$. Prescribe the parameter $t$ over $K$ there as in the tangent-pair construction: taking both directions, choose a generator of the quotient by $x_v$ on each projected line and take its cubic value, up to a local cube. This gives a point $\widehat u_w\in\widehat U_t(K_w)$ on each such branch with $p_t(\widehat u_w)$ the designated direction.

Take $S$ large enough for each chosen $\mathcal B_y$ and its pushforward to be integral outside $S$, and include the usual bad and small primes. Suppose $\widehat U_t$ has points at all remaining places of $K$. This holds if new ramification is at good primes fixing an actual line: use the exceptional curve of that line. At unramified good places of sufficiently large residue field use smooth reduction and Lang–Weil, uniformly over the family since geometrically it is a fixed smooth connected surface there. A local Fano point always lifts to the blowup since the exceptional over a rational center is a projective line.

Suppose $y\in\mathcal C(G)$ inflates to the primary Selmer group, or, more generally, that its image $y_J\in H^1(K,J_t^\vee)$ is everywhere locally trivial. Then
$$
            \langle[\operatorname{Alb}^1 U_t], y_J\rangle_{\rm CT}=0 .
$$
Indeed use the homogeneous-space definition of the Cassels–Tate pairing on the Albanese torsor, as recalled in [Harpaz, §3.2, Definition 3.11](https://arxiv.org/pdf/1703.04992#page=14). Pulling back via the Albanese morphism identifies the connected Picard groups, so by §3 the evaluation sum agrees, up to an immaterial sign, with
$$
       \sum_w\operatorname{inv}_w\mathcal B_y(p_t\widehat u_w).
$$
Constants do not affect the sum. Outside $S$ it vanishes by properness and the chosen integral models. Above each $v\in S$ this is evaluation of the pushforward $q_*\mathcal B_y$ at $x_v$, since we use the entire quadratic fibre, including both points at a split place. Concretely the pushforward is corestriction on function fields. It is unramified by compatibility of residues with corestriction and purity: every valuation above a codimension-one point of $X$ has center on the proper surface $Q$ where the Brauer class is defined. On the finite étale locus corestriction commutes with specialization. Thus $q_*\mathcal B_y\in\mathrm{Br}\,X$, and the sum vanishes by the original adelic assumption. This argument also works after further disjoint extensions if the protected local conditions are kept by base change: their contributions are multiplied by the extension degree. No assumption about the larger Brauer group on the base change of $X$ is required.

In particular the conclusion applies to every $y$ coming by reduction from $H^1(G,R)$. For such classes the stabilizer test is automatic since an integral homomorphism from a finite group to $\mathbf Z$ vanishes. This covers the contribution of $H^1(G,\mathrm{Pic}(\bar X))$ because $0\to R\to\mathrm{Pic}(\bar X)\xrightarrow{\deg}\mathbf Z\to0$ is exact and $H^1(G,\mathbf Z)=0$. But (2) can give further classes.

## 5. Exhaustive finite comparison

Let $U(G)\subset H^1(G,M)$ denote the classes trivial on those cyclic subgroups where $\eta$ is trivial. For an absolute Galois class, vanishing at all good unramified places split in the line field forces inflation from $G$, by Chebotarev on the finite extension cut out by the cocycle and the line field. Among the classes in this finite space the remaining good cyclic tests are exactly the restrictions in $U(G)$. For general $G$, triviality of $\eta$ on a cyclic subgroup is equivalent to the three-part having a fixed line. In particular an actual fixed line is sufficient. To see the converse it is enough to use the Sylow model below and restrict to the three-part, which is injective on degree-one cohomology by restriction and corestriction. A fixed line of the three-part gives an orbit of length prime to three for the whole cyclic subgroup. At a new prime such an orbit also supplies a local zero-cycle of degree prime to three on the blown-up Fano surface, sufficient for testing a 3-primary class by restriction and corestriction.

Use the notation of Weyl-prime-to-three.md with $P=\mathbf F_3^3\rtimes\langle p\rangle$ the full Sylow subgroup, $p$ the three-cycle, $A=\{(i,j,k):i+j+k=0\}$, $g=(1,0,0)p$. Here $I$ denotes the scalar subgroup, Rep the plane of rotations with two coordinates equal, $V$ all rotations, $H=\langle A,p\rangle$, $B=\langle A,g\rangle$. In the Sylow model the only elements with $\eta$ trivial are identity and pure rotations supported in one coordinate. Indeed a fixed point in the degree-one coset of $\Lambda/3\Lambda$ must be represented by $w/\lambda_d$ with $\sum_i w_i=0\bmod\lambda_d$ and $w_i$ not all equal modulo $\lambda_d$. A nontrivial permutation forces them all equal. A rotation forces $w_i=0\bmod\lambda_d$ in its support, impossible on two or more coordinates. A rotation supported in one coordinate fixes any line weight supported in the other two.

Here are the dimensions. The column $\widehat C$ is the kernel before projection in (2), and $R_{\rm int}$ the image of $H^1(G,R)$ in $H^1(G,M)$. The final column is $\dim H^1(G,\mathrm{Pic}(\bar X))$.

| Group | Order | Good elements | $H^1(G,M)$ | $U(G)$ | $\widehat C$ | $\mathcal C(G)$ | $R_{\rm int}$ | Pic |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $I$ | 3 | 1 | 3 | 3 | 3 | 3 | 3 | 2 |
| Rep | 9 | 3 | 4 | 2 | 2 | 2 | 2 | 1 |
| $A$ | 9 | 1 | 4 | 4 | 4 | 3 | 2 | 1 |
| $V$ | 27 | 7 | 5 | 2 | 2 | 2 | 2 | 1 |
| $C_9$ | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| $H$ | 27 | 1 | 4 | 4 | 4 | 4 | 1 | 0 |
| $B$ | 27 | 1 | 2 | 2 | 2 | 1 | 1 | 0 |
| $P$ | 81 | 7 | 3 | 2 | 2 | 2 | 1 | 0 |

The accompanying [fano-brauer.mjs](fano-brauer.mjs) is a self-contained finite check, using the integral basis $h=\mathbf1/\lambda_d,e_1,e_2,e_3,z_1,z_2$ over $\mathbf Z_3$, $z_j=\lambda_d e_j$, $z_3=-3h-z_1-z_2$. In $M$ identify all the $z_j$ modulo three. For $H^1$, assign unknown vectors to generators, propagate on the Cayley graph and impose all edge equations, then quotient by the simultaneous coboundaries. Over $R/3R$ add the fixed-line scalar equations in (2) before projection. For the integral comparison the rational lattice has no invariant vector in the eight cases: in the rotation-only cases every coordinate moves, and each of the remaining groups contains the scalar. Thus $H^1(G,R)$ is computed by elements of $(\frac1{|G|}R/R)^G$ via $w\mapsto(gw-w)_g$. Enumerate them by lifting denominators one power of three at a time. The comparison checks that their number is $3^{\dim R_{\rm int}}$, so the reduction map is injective on these groups. The connecting class for the degree sequence is the class of a projected line difference, generating the one-dimensional kernel of the map onto $H^1(G,\mathrm{Pic}(\bar X))$.

For any subgroup with one of the indicated Sylow groups, membership in $\mathcal C(G)$ can be checked after restriction to that Sylow. Indeed corestrict a lift satisfying (2) and divide by the index modulo three: corestriction commutes with the coefficient homomorphism to the line permutation module. The same principle applies to $R_{\rm int}$ and $U(G)$. In particular for scalar and Rep the whole cyclically invisible subspace is integral, while for $H$ and $P$ all cyclically invisible classes pass (2) but need not be integral. For $A$ and $B$ the cyclic tests can leave one further dimension. In those two cases the obstruction is exactly failure to lift to $R/3R$ over the finite group, since nonidentity elements fix no lines.

For the latter obstruction, suppose the cup primitive $s$ of §2 exists over the absolute group and $y$ is inflated but outside $\mathcal C(G)$ in the $A,B$ cases. Then $s$ restricts to a nonzero additive character on the kernel of the line field. More strongly its restriction to the intersection of that kernel with the kernel of **any finite abelian quotient of exponent three** is nonzero. Otherwise the additive character factors through the subgroup of the abelian quotient given by the image of the line kernel. For an abelian quotient of exponent three any such character extends to the whole quotient. Subtracting that global character would make the primitive descend to $G$, a contradiction. This last argument applies to exponent-three ray quotients (and their products with prime-to-three abelian quotients); for arbitrary higher three-power abelian quotients extension of a character need not hold, so we impose no such prescription. Chebotarev therefore supplies a split-line prime of trivial exponent-three ray class on which $s$ has nonzero value. This is a prescription for a potential switch, not a claim that the simultaneous Selmer constraints on a switch have been met.
