# A principal theta relation on the elementary three-cover

Research note, 21 December 2026. This uses Sections 1–10 of [vertex-slice.md](vertex-slice.md) and the cohomological input in [vertex-pro3.md](vertex-pro3.md). It addresses one of the two quadratic inflations. The final local problem is distinct.

## 1. Statement

Use the general binary construction in Section 8 of the vertex-slice note, with $A=S_g$ and the connected elementary three-cover $A^\sharp\to A$ trivialized at the marked point. Over an algebraic closure the deck module $V$ has dimension five, and the branch curves $R_{i,v}$ are indexed by $i\in\mathbf F_3$ and $v\in V$. Choose the lift of $\Gamma_1$ for $v=0$ compatibly on the three sheets, using the common cover of $B'$. Use the $D_5$ signed coordinates of the other notes, in which the positive root norm on the radical quotient is $\sum x_j^2$. Set
$$
Q(v)=\sum_{j=1}^5 v_j^2 .
$$
Changing origins changes the quadratic functions below by affine functions only. The affine combinations of the branch components are zero modulo three in the geometric Picard group.

**Claim.** Up to a common nonzero scalar, the class
$$
\sum_{i,v}\big(i^2+Q(v)\big)[R_{i,v}]
\quad\in\operatorname{Pic}(A^\sharp_{\bar k})/3
$$
is the reduction of a Galois-invariant integral divisor class. In particular on a smooth marked slice with the same number of points in each block, divisible by three, its Kummer inflation is induced by $J_D(k)/3$. This is enough to discard the indicated combination for the polarization step of [prym.md](prym.md). No vanishing of either summand separately follows.

## 2. The incidence map to a principally polarized sixfold

Work first over $\bar k$. Let $M=H_X^\perp\subset\operatorname{Pic}X$ with its positive form $b$ equal to minus intersection, and put $\Lambda=M^\vee=\operatorname{Pic}X/\mathbf Z H_X$. The last identification is by orthogonal projection. The quotient $\Lambda/M$ is the degree character modulo three. Write $\mathcal O=\mathbf Z[\zeta_3]$, $\lambda=\zeta_3-\zeta_3^2$ and extend all lattices to $\mathcal O$ when appropriate. Define
$$
J=\Lambda_{\mathcal O}+\lambda^{-1}M_{\mathcal O},
\qquad h=3b
$$
with the Hermitian extension of $b$. The lattice $J$ is self-dual for $h$. Pairings are integral on all generators since $3\Lambda\subset M$ and $3/\lambda=-\lambda$. Its determinant is $3^6\cdot3/(3^2\cdot3^5)=1$: the determinant of $M$ is three, $[\Lambda_{\mathcal O}:M_{\mathcal O}]=9$, and $[J:\Lambda_{\mathcal O}]=3^5$. The latter follows by putting $M\subset\Lambda$ in elementary divisor form $(3,1,1,1,1,1)$. The integral CM Hermitian form on the dual lattice defines a principal polarization of
$$
B_*=\operatorname{Hom}_{\mathcal O}(J,E)
$$
where $E$ is a fixed Fermat elliptic curve. Concretely, choose an $\mathcal O$-basis of $J$. Then $B_*=E^6$ and the polarization is the positive definite unimodular Hermitian matrix of the dual form, relative to the product principal polarization. Integrality is also sufficient for this matrix to be a line bundle class: diagonal entries are multiples of coordinate polarizations, and off-diagonal terms are obtained by pulling back along sums of two coordinates with CM coefficients and subtracting diagonal entries.

For a fixed nonzero twist $t$ write $Z\to A^\sharp$ for the normalization in $u^3=\alpha_g/t$. Its branch curves are disjoint with common valuation $1\bmod3$. Thus $Z$ is smooth projective and the cyclic deck generator acts on the normal line at every ramification curve by the same primitive cube root. This is a geometric argument, so the different twists may be identified. Choose one binary flex of the fixed cubic $t x^3+g(y,z)=0$ as zero and identify its underlying elliptic curve with $E$.

Each geometric line $L$ supplies the section point $H\cap L$. Transport to the fixed cubic by the coordinate change in the vertex-slice note. This gives a morphism $\phi_L:Z\to E$ since maps from a smooth variety to an abelian variety extend over indeterminacies. It is additive on divisor classes using the chosen flex origin, and the hyperplane class of a plane cubic is three times this origin. More explicitly, restriction to the generic plane section gives a homomorphism from $\operatorname{Pic}X$ to $\operatorname{Pic}^0$ by subtracting degree times the flex. Hence we have maps $\phi_a$ for $a\in\Lambda_{\mathcal O}$. At $R_{i,v}$ every $\phi_L$ specializes to the same binary flex indexed by $i$. This follows from the simple poles of the coalescing vertex coefficients in Section 7 of the vertex-slice note. After pulling to $Z$ the first coordinate has order $-2$ and the binary coordinates order $-3$, with one fixed binary combination cancelling, independently of the line. Thus $\phi_a$ vanishes along the distinguished component $R_{0,0}$, and for $a\in M$ it vanishes along every such component.

For $r\in M$, the morphism $\phi_r$ has a $\lambda$-division over $Z$. Indeed the associated Kummer character is pulled back from $B$ by Sections 7 and 10 of the vertex-slice note. It vanishes upon passage to $A^\sharp$ by construction. Here the twist has not altered the cyclic kernel, as its degree-three automorphism fixes $E[\lambda]$ pointwise. A division is unique if it vanishes along $R_{0,0}$, since the ambiguity is translation by a constant point of $E[\lambda]$. Call it $\psi_{r/\lambda}$. The normalization gives additivity and compatibility with all relations in $J$, by multiplying a proposed relation by $\lambda$ and then checking its value on $R_{0,0}$. We obtain a morphism
$$
\Psi:Z\longrightarrow B_* .
$$
It intertwines the cyclic deck action with a primitive CM scalar, by uniqueness of the normalized divisions. In particular each ramification component maps to one point of $B_*[\lambda]$.

### The fixed point labels

There is an orthogonal decomposition of the Hermitian lattice modulo $\lambda$
$$
J/\lambda J = \mathbf F_3[\ell]\oplus (M/3M)/\operatorname{rad},
$$
where $\ell$ is a projected line and the second summand uses $r/\lambda$. Indeed $\lambda J=\lambda\Lambda_{\mathcal O}+M_{\mathcal O}$. The norm of the projected line is $3(4/3)=4\equiv1$, the cross terms are multiples of $\lambda$, and $h(r/\lambda,r/\lambda)=b(r,r)$. The values of $\Psi$ at the $R_{i,v}$ on the first summand are the three flexes with labels $i$. For a fixed $i$, displacement by $v$ on the second summand is the Kummer character of the corresponding root evaluated on $v$, by the construction of the divisions. This identifies all $3^5$ labels via the nondegenerate pairing on the radical quotient. Its normalization relative to signed coordinates differs by only a scalar since both identifications commute with geometric Weyl monodromy, whose endomorphism ring on the module is scalar.

For clarity, there is no extra term varying with $i$ in the second summand. Work in the split chart over $\bar k$ with $s^3=\beta$, so rotation $s\mapsto\zeta_3 s$ preserves $v$ because the elementary cover is pulled back from $B'$. On the elliptic cubic it rotates the third coordinate, an affine CM map whose linear part is the same as rotation of the first coordinate (both have determinant $\zeta_3$ and preserve the Fermat polynomial, hence induce this scalar on the differential). For each $r\in M$ the difference of the rotated division $\psi_{r/\lambda}$ and its scalar multiple is a constant in $E[\lambda]$, independent of the choice of division since this scalar acts trivially there. The constants give a homomorphism on $M$. It is zero on every root: these constants are locally constant in the geometric family, and every root is conjugate to its negative. More precisely the ordered-vertex construction, the two rotations, and the choice of a fixed split Fermat equation use no marking of the lines. The constant can be computed on a geometric fibre by taking any $\lambda$-division after the elementary base change. Locally these choices vary continuously by lifting on a small simply connected parameter neighborhood. Changing the lift of the elementary cover has no effect, since rotation is pulled back as the identity on that cover of $B'$. Nor does changing vertex frames affect the constant: the corresponding diagonal coordinate scalings give the same isotrivialization up to rotations and translations of the flex origin, both inducing the identity on $E[\lambda]$. Thus the homomorphism is invariant under line monodromy. Since the roots generate $M$ it vanishes. This proves the stated labeling of the fixed points. It also gives a geometric way to see that the two sets of labels are independent.

Galois transport of $\Psi$ changes its linear part by the Weyl action on $J$ and the standard transport of the CM elliptic curve, with a possible translation by a point of $B_*[\lambda]$. Indeed on $\Lambda$ the change of flex origin contributes degree times a fixed flex difference. On $M$ this contribution vanishes and the chosen divisions can only differ by constant $\lambda$-torsion. The linear part preserves the polarization, with CM conjugation included when appropriate.

## 3. The norm and its quadratic weights

Choose the unique symmetric line bundle $\Theta$ for this polarization invariant under the order-three scalar. Existence and uniqueness follow because the symmetric representatives form a torsor under $B_*^\vee[2]$, on which that scalar minus identity is invertible. Linearize by making the action on the origin fibre trivial. On $B_*[\lambda]$ the fibre characters are the values of a quadratic form, which we can identify without invoking theta transformation formulas.

Indeed, write $B_*$ in a CM basis as $E^6$. For the symmetric divisor $[0]$ on $E$ with normalized linearization the weight is zero at zero and the same nonzero weight at both other fixed points. To check this, the canonical divisor linearization has trivial weight away from zero and primitive weight on the fibre at zero by the tangent action. Normalization subtracts that primitive weight. Thus its normalized weight is $\kappa z^2$ for a common $\kappa\in\mathbf F_3^\times$ on the cyclic kernel. Pullback along an $\mathcal O$-linear functional gives the square of that functional modulo $\lambda$, times $\kappa$. Tensor product gives sums and inversion gives negatives. The elementary matrix construction of the polarization above expresses $\Theta$ exactly this way by uniqueness. The resulting quadratic form is therefore the reduction of the dual Hermitian form times $\kappa$. In the coordinates of Section 2 this is $\kappa(i^2+Q(v))$.

Let $p:Z\to A^\sharp$ and put $\mathcal L=\Psi^*\Theta$, $\mathcal N=\operatorname{Nm}_p\mathcal L$. Then $p^*\mathcal N=3\mathcal L$ in additive Picard notation. Under Galois transport $3\mathcal L$ is unchanged since the polarization is respected and the changes by translation are 3-torsion. Pullback under $p$ is injective, by the norm identity and $\operatorname{Pic}(A^\sharp_{\bar k})[3]=0$. Consequently $\mathcal N$ is Galois-invariant.

On each ramification component, the fibre character can be cancelled by twisting $\mathcal L$ by the corresponding integer multiple of that ramification curve. The multiple modulo three is the fibre character up to a common nonzero scalar, because all normal weights agree. These components are disjoint. The adjusted bundle descends: away from the fixed curves this is free descent, and at the curves the action on a local frame can be made trivial by averaging since its fibre character vanishes. Taking norms gives
$$
[\mathcal N]=\kappa'\sum_{i,v}(i^2+Q(v))[R_{i,v}]
   \quad\text{in }\operatorname{Pic}(A^\sharp_{\bar k})/3,\quad \kappa'\ne0 .
$$
This proves the claim for the ambient surface. On a marked slice the restriction of an invariant class is an actual line bundle over $k$ by rigidification at the rational point. Its degree is divisible by three by the intersection count, so it may be made degree zero by subtracting a multiple of three times that point.

For the connection to the inflation calculation, let $Z_q$ be an integral weighted sum of the branch divisors on the slice representing the indicated combination, made degree zero. We have $\kappa' Z_q=N_D+3M_D$ in the geometric Picard group with $N_D$ rational of degree zero. For any $\sigma$ the divisor $\sigma Z_q-Z_q$ comes from the branch relations, and $\sigma M_D-M_D$ gives a coherent choice of its division after multiplying by $\kappa'$. These divisions agree with the ambient ones since $\operatorname{Pic}(A^\sharp)[3]=0$. Equivalently, in constructing the kernel lift of $\kappa' q$ subtract the pullback of $M_D+x$ where $3x=N_D$. Its discrepancy after cancelling the ambient branch terms is the Kummer cocycle of $x$, with a possible overall sign. This is induced from $J_D(k)/3$, as claimed.


## 4. A local test excluding the other quadratic inflation

This section gives a criterion at one auxiliary place. The construction of a marked slice realizing its hypotheses is separate. Assume the residue characteristic differs from 2 and 3 and is large enough for the fixed geometric data to have good models. Assume the local number field $K$ contains $\zeta_3$. In local coordinates write the fixed cubic as
$$
E_{t,c}:\quad t x^3+y^3+c z^3=0,\qquad
v_K(t)=v_K(c)=2,\quad t/c\in K^{\times3}.
$$
It suffices that the two valuations agree and are prime to three, up to changing by local cubes. The general binary version permits this chart whenever the discriminant of the binary triple is locally square and the corresponding Hessian directions are split. The Frobenius $F$ on the lines is assumed unramified with
$$
a_F=[FL-L]\ne0\quad\text{in }\mathcal R_F
$$
where the subscript denotes coinvariants. This is independent of the chosen line.

For the local argument assume that after the cyclic extension $K'=K(\sqrt[3]c)$ the full moving cyclic cover curve $C$ on $A^\sharp$ has smooth proper good reduction $C_0$. In the split coordinates $u'=\sqrt[3]t\,u$, $s'=\sqrt[3]c\,s$, the inertia generator acts by simultaneous rotation on $u',s'$, up to inverse depending on the convention for descent. Denote the resulting automorphism of $C_0$ by $\delta$. Choose a Frobenius lift fixing $K'$; it commutes with $\delta$. Require two $\delta$-fixed geometric points $x,x'$ of $C_0$ fixed by this Frobenius and mapping to the same point in the split ambient cover with just the elementary abelian labels forgotten. Their images in the full ambient reduction must differ by a deck element $y\in V^F$ pairing nontrivially with $a_F$ in the Kummer identification. No action by this deck element on the entire curve $C_0$ is required.

The geometric Kummer calculations are used on a good model of the **ambient** simultaneous split cover and its line morphisms. This model and the maps can be spread out, with the normalizations of the divisions made over a finite extension, before selecting the prime. All geometric assertions below hold after excluding finitely many primes. The descent is tame. In particular the two fixed points can come from the fixed locus above $\Gamma_2$ at which the first and third axes coalesce. The binary rotation and the first-coordinate rotation together then scale coordinates one and three equally.

### 4.1. From the quadratic to a cocycle on the Jacobian

Let $Q_i$ be the three binary flexes $x=0$, and let $P$ be a $K$-rational flex on $y=0$ from the condition on $t/c$. Write $J=J(E_{t,c})$, $D_0=[Q_0-P]\in J[3]$. The binary shifts $[\sigma Q_0-Q_0]$ lie in $J[\lambda]$. The vector $i$ itself in the branch-relation quotient is precisely, up to a nonzero scalar, the pullback of a generator of $J[\lambda]$ by any geometric line map $\phi_L:C\to E_{t,c}$. Indeed the tangent ratio at two binary flexes gives the ambient division of the corresponding branch differences from Sections 7 and 10 of the vertex-slice note, now pulled to the elementary cover. Explicitly, if $3D_{ij,L}=R_i-R_j-\operatorname{div}(g_i/g_j)(P_L)$, then on $C$ the equality of the tangency divisors gives
$$
\phi_L^*(Q_i-Q_j)=\widehat R_i-\widehat R_j-\pi^*D_{ij,L}|_D
$$
in the Jacobian, where hats denote the reduced ramification divisors. Here $R_i$ and its lift denote the sums over all $v$. This expression is independent of $L$ by uniqueness of the ambient divisions on $A^\sharp$. Equivalently the difference of any two line maps is $\lambda$-divisible there, so their pullbacks agree on $J[\lambda]$.

On the three labels the local Galois action is translation by the flex cocycle. The difference of the vector $i^2$ under a translation by $a$ is a nonzero fixed multiple of $ai$ modulo constants. In the usual degree-zero branch module modulo the total vector, constants are zero. Consequently the image of the quadratic inflation in $H^1(K,J_C)$ is, up to nonzero scalar, represented by
$$
z_\sigma=\phi_L^*(\sigma D_0-D_0).
$$
To see the sign-independent assertion, lift $i^2$ once to the full branch kernel. The discrepancy of this lift is a coboundary in the Jacobian. The only remaining term is the canonical lift of its linear changes using the ambient branch divisions. The preceding computation identifies precisely those lifts.

Subtracting the coboundary of $\phi_L^*D_0$ gives the equivalent cocycle
$$
z'_\sigma=-\phi_{\sigma L-L}^*D_0.
$$
Here $\phi_{\sigma L-L}$ is the pointwise difference of the two line maps to the Jacobian; by additivity its pullback equals the difference of the pullbacks. In deriving the identity use the equality of those pullbacks on $J[\lambda]$. This cocycle vanishes on inertia. The class $D_0$ is not killed by $\lambda$, since the three $\lambda$-kernel flexes relative to $P$ are on $y=0$, and $Q_0$ is not on this line. Thus $q=\bar\lambda D_0$ is nonzero in $J[\lambda]$. For $r=FL-L$, take a geometric division $\phi_r=\lambda\psi_r$ as in Section 2. The Frobenius value of the cocycle becomes
$$
z'_F=-\psi_r^*q .
$$

### 4.2. An inertia-linearization obstruction

Let $\delta_E$ be the inertia action on the split special cubic. It preserves the reduction of $P$, and with that origin it acts as a primitive CM scalar on $J_0=J(E_0)$. On the geometric special fibre this is immediate from the simultaneous rotation of coordinates one and three. It fixes precisely the three points on $y=0$ and acts on their differences trivially. Both actions, and all specializations in this paragraph, may use a common larger finite extension without changing the geometric special fibre. In using a division chosen only over the algebraic closure we do not assume it is itself defined over $K'$.

The reduction of $\phi_r$ is equivariant for $\delta,\delta_E$. Indeed the lines are unramified and this follows directly from the equations on the simultaneous split cover. Choose any geometric $\lambda$-division $\psi_r$, reduce it, and subtract its value at $x$ to obtain a morphism $h$ with $h(x)=0$. Then
$$
h\circ\delta=\delta_E\circ h.
$$
To see this multiply the difference by $\lambda$: it is zero by equivariance of $\phi_r$ and the fixed point property of $x$. A map from the connected special curve to the finite kernel is constant, and the difference is zero at $x$. Translation on the target does not change the pullback on $\operatorname{Pic}^0$.

By the Kummer description of the elementary cover,
$$
h(x')=\langle [FL-L], y\rangle\in J_0[\lambda]\setminus\{0\}.
$$
This equality is up to an overall generator convention. More explicitly, on the geometric simultaneous cover the $\lambda$-division of $\phi_r$ changes under the deck translation $y$ by the Kummer character of $r$ evaluated at $y$. This character is constant on the ambient cover and specializes unchanged at the permitted primes. Evaluation at the two given points therefore has the claimed difference, whether or not the original generic slice is preserved by the deck translation.

For a $\delta$-invariant degree-zero line bundle on $C_{0,\bar{\mathbf F}_p}$ choose a $\delta$-linearization. This is always possible since one can rescale a lift to have cube the identity. Any two choices differ by a character. The difference of fibre characters at $x,x'$ is consequently well defined and additive, giving
$$
\omega:J(C_0)^\delta\longrightarrow \mathbf Z/3.
$$
Here we use geometric points on the Jacobian. Since $F$ fixes $x,x'$, fixes the primitive cube root and commutes with $\delta$, this functional is $F$-invariant. In particular it vanishes on $(F-1)J(C_0)^\delta$.

The reduction $\bar q$ is a nonzero point of $J_0[\lambda]$. On $J_0$ the line bundle $\mathcal O([\bar q]-[0])$ has three distinct $\delta_E$-weights on the three fixed points for its canonical divisor linearization. The two support points have opposite nonzero weights, because the tangent action is primitive and the same at every fixed point. The third point has weight zero. Therefore
$$
\omega(\overline{z'_F})=-\omega\big(h^*\mathcal O([\bar q]-[0])\big)\ne0 .
$$
This proves that $z'$ is not a coboundary. Indeed a putative cobounding point $b$ would be inertia invariant since $z'$ vanishes on inertia. By good reduction over $K'$ its specialization would lie in $J(C_0)^\delta$ and satisfy $\overline{z'_F}=(F-1)\bar b$, contradicting the weight calculation. The local square class $i^2$ is therefore not Kummer even after mapping to the whole Jacobian. In particular it cannot satisfy the local $j$-condition.

The companion construction [vertex-bad-prime.md](vertex-bad-prime.md) explains how to impose these hypotheses at a sufficiently large good prime of $X$ for full Weyl image, and how to retain them by requiring $t/t_0$ a local cube. The witness $y$ there uses an elliptic order-three Frobenius. The present proof requires only its stated nonzero pairing and does not rely on a choice of matrices for that element.

## 5. Consequence and scope

The theta relation means that the two quadratic inflations span at most one dimension after passage to $H^1(k,J_C)$. The local test excludes a generator of that dimension. Thus among **these two inflation classes alone**, their linear combinations satisfying the $j$-Selmer conditions have zero image in $H^1(k,J_C)$. This does not independently eliminate classes that are not inflated, or prove the remaining branch and companion Selmer bounds. The construction is a proposed part of a descent argument, not a decision procedure for general cubic surfaces.
