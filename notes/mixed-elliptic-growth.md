# Explicit Kummer point and cyclic rank growth for one mixed orbit

Working note, 21 December 2026. This addresses one part of rotation-extension.md and grid-descent.md by producing the required nonzero rank directly. The other orbit conditions, the companion point and the higher comparison on the same twist are **not** consequences of this argument.

## 1. Statement

Let $k$ be a number field without $\mu_3$, $\chi$ the cyclotomic sign, $K=k(\zeta_3)$, $L/k$ cyclic cubic. Fix a nonzero class $a\in K^\times/K^{\times3}$ cutting out $KL/K$. It is anti-invariant under $\operatorname{Gal}(K/k)$, since the field $L$ is cyclic over $k$. Fix an equianharmonic elliptic curve $E/k$ with $\lambda$-kernel character $\epsilon$ and $\lambda=\zeta_3-\zeta_3^2$. Use subscripts for cubic twists and a superscript $\psi$ for a possible quadratic twist by $1$ or $\chi$. In particular $E^\psi$ has kernel character $\epsilon\psi$. Fix
$$
                     0\ne\gamma\in H^1(k,\epsilon\psi).
$$
Assume that over $K$, $\gamma$ lies locally everywhere in the Kummer image for the arrow with source $E_a$ at one initial scalar, taken to be $1$ by absorbing a scalar into $E$. The case relevant to the line lattice has $\gamma$ the common top projection. This local condition is on the residual torsor, with no assumption of a point on it over $K$.

Pass to $k'=k^{\ker(\epsilon\psi\chi)}$, of degree at most two. Write $K'=Kk'$ and $L'=Lk'$. If $K'$ is quadratic over $k'$ there are scalars $b\in k'^\times$ locally cubes on any prescribed finite set of places of $k'$ such that:

* $\gamma$ over $K'$ is a global Kummer on the twist $E_{ab}$ and on the conjugate twist $E_{a^{-1}b}$. It is represented by a point of infinite order.
* The rank of $E_b$ grows on passing from $k'$ to the fixed cyclic cubic $L'$.

The quadratic disjointness assumption holds whenever $\epsilon,\chi$ are independent. This choice of $k'$ loses their independence, a real issue for some subsequent arguments. No Tate–Shafarevich finiteness assumption or height theorem is used.

## 2. A pair of binary norms

Over $k'$ the character $\epsilon\psi$ is $\chi$. Thus $\gamma$ is represented by some $d\in k'^\times/k'^{\times3}$. The curve $E^\psi$ over $k'$ is a cubic twist of the Fermat elliptic curve, since both have kernel character $\chi$, quadratic automorphism acts nontrivially on the kernel and $\operatorname{Aut}_{\bar k}(E,0)=\mu_6$. In the convention that twisting by $a$ multiplies the Fermat coefficient by $a$, there is $T\in k'^\times$ such that the torsor under $E^\psi_{ab}$ arising from $\gamma$ has plane equation
$$
                ab(T/d) X^3+Y^3+d Z^3=0.                  \tag{1}
$$
We may invert $a$ or $b$ throughout if the opposite scalar convention is used. Indeed, over a field adjoining the two needed cube roots, the diagonal change of coordinates identifies (1) with the Fermat cubic. Scaling any one coordinate by the same primitive cube root induces the same scalar on its Jacobian, as can be checked on the differential by the residue formula. The induced scalar twist therefore depends on the product of the coefficients. The three flexes with $X=0$ differ by the kernel of $\lambda$, and one has discrepancy exactly the Kummer class of $d$ up to sign, by following its coordinate $-d^{1/3}$. The equation has a point precisely when this class is Kummer.

Write a bar for conjugation of $K'/k'$ and put
$$
 B(U)=\frac{a^{-1}U^3-\bar a^{-1}\bar U^3}{\zeta_3-\zeta_3^2},
 \qquad U\in K'.
$$
This is a binary cubic over $k'$ on the two-dimensional vector space $K'$. Its three roots over $K'$ as a splitting problem are the cube roots of $a/\bar a$ in the slope coordinate $U/\bar U$. They form one orbit, since $a/\bar a$ represents $a^2$. Their splitting field over $k'$ is $L'$. In fact the splitting field composed with $K'$ is $K'L'$ by the slope calculation. The latter is abelian over $k'$, so the transitive image on the three roots must be cyclic of order three and is cut out by $L'$.

Set $X=1$. To have a solution of (1) with $b$ in $k'$ it suffices and is necessary on this chart that
$$
          B(Y)+dB(Z)=0,\qquad
          b=-(d/T)a^{-1}(Y^3+dZ^3)\ne0.                  \tag{2}
$$
By factoring $B$ into a linear form over $L'$ and its conjugates, $B$ is a scalar multiple of the norm on a two-dimensional $k'$-plane $H\subset L'$. The same plane and same scalar work in both terms. The first equation of (2), considered projectively over $k'$, is consequently
$$
                  N(u)=-dN(v),\qquad u,v\in H .
$$
Here $N=N_{L'/k'}$. This cubic surface is smooth by separability of the binary cubic. At each completion where $L'$ splits, $-d$ is a norm automatically. At the remaining places $L'$ is a field locally, and a local point of (1) at $b=1$ at every place of $K'$ gives a point of (2). One may use the chart $X=1$ by smoothness and local density. At a split place of $K'$ use the two solutions in their two factors. Thus $v\ne0$ in the local cubic field and $-d=N(u/v)$.

The cyclic Hasse norm theorem now supplies $w\in L'^\times$ of norm $-d$. The norm fibre is rational, since multiplying a fixed $w$ by $x/\sigma x$ for a generator $\sigma$ identifies the open $N(x)\ne0$ in $\mathbf P(L')$ with it by Hilbert 90. The cubic surface above is birational to this fibre. In one direction use $w=u/v$. In the other direction take the unique projective $v$ in
$$
                          H\cap w^{-1}H
$$
and put $u=wv$. The intersection always has dimension at least one and generically has dimension one. Indeed $wH=H$ at a rational $w$ implies $w\in k'$, since otherwise the stable subspace $H$ would be a vector space over the cubic field. There are only finitely many such scalar $w$ in the fibre and the fibre has dense rational points. The resulting generic line has nonzero norm, for the same density argument. This proves the birational assertion.

It follows that the smooth cubic surface satisfies weak approximation by using the rational open and perturbing local points within that open. Near any chosen local solutions at $b=1$ the scalar in (2) has unchanged local cube class, well-defined on projective coordinates. Thus we can take $b$ as claimed. If the set of places is empty one can first include any one place. Equation (1) gives global Kummer membership. Conjugation gives the other orientation because $\gamma$ comes from $k'$.

## 3. Rank

The Kummer class of $d$ stays nonzero over $K'$ by restriction and corestriction. On $E^\psi_{ab}$ over $K'$ the torsion contributes just the line of $abT$ to the $\lambda$-Kummer image. Indeed the Fermat cubic has all nine flexes rational over $K'$, hence full rational three-torsion. On the cubic twist, $abT$ is nonzero modulo cubes since it has nontrivial anti-invariant part. The action on the two-layer torsion is the corresponding cubic scalar. Its invariant subspace is just the first layer. There is no rational three-primary point of greater order since that would supply a rational point of exact $\lambda$-length two. Dividing a first-layer generator into the second layer gives the stated Kummer line, as $(\zeta_3-1)/\lambda$ is a unit. Torsion of order prime to three contributes nothing. The invariant class of $d$ cannot lie on this line, proving that its Kummer point has infinite order.

Over $K'L'$ the cubic twist by $a$ disappears. Its points on the rational vector space $E_b(K'L')\otimes\mathbf Q$ lie in a nontrivial eigencharacter of $\operatorname{Gal}(K'L'/K')$, using the CM scalar action. The conjugate point lies in the distinct opposite eigenspace, since complex conjugation on the CM coefficients interchanges the eigenvalues while commuting with that cyclic Galois action. Summing the point with its conjugate under the involution of $K'L'/L'$ therefore gives a nonzero $L'$ point in the nontrivial part. This proves rank growth.

## 4. Limitation

There is no prescription here for the supporting primes of the resulting scalar outside the old set. In particular a further prime selected to control the companion can destroy the constructed point. Also the norm intersection used one mixed pair only. Several independent pairs do not automatically give the same scalar, and descent from a varying cubic stabilizer field of a coordinate to the original working field is a separate question.

## 5. Keeping the independent sign

There is an important improvement when $\epsilon,\chi$ are independent. One can replace the working field $k'$ in the conclusion by a **different quadratic extension** $k_1/k$ linearly disjoint from any prescribed finite Galois extension containing the original data. Thus the signs can be retained as independent. The scalar is locally a cube at all places of $k_1$ above any given finite set on $k$.

To see this, write a plane equation over the original data
$$
                         ab T_1 X^3+G(Y,Z)=0
$$
where $T_1\in k^\times$ and $G$ is a separable binary cubic over $k$ whose three roots realize the affine cocycle $\gamma$ with linear sign $\epsilon\psi$. Such a cubic exists by the primitive element theorem on the degree-three étale algebra of this action. The affine action on the three flexes in $X=0$ identifies the isogeny kernel with sign $\epsilon\psi$. The Jacobian at $ab=1$ is a cubic twist of $E^\psi$ by this kernel sign, so scaling $T_1$ matches the desired Jacobian as in §2. The discrepancy of one flex then gives $\gamma$ up to sign.

On $X=1$ the condition for $b$ to lie in the base is the smooth cubic surface
$$
     S:\quad a^{-1}G(Y,Z)-\bar a^{-1}G(\bar Y,\bar Z)=0
$$
with the equation divided by $\lambda$ for descent. Indeed geometrically this uses two disjoint binary forms, each with simple roots. Over $k'$ the root triple of $G$ is projectively equivalent to that of a diagonal binary cubic $Y^3+dZ^3$, by the character and cocycle calculation in §2. A Galois-equivariant bijection between the triples gives the unique projective isomorphism and it descends, with a matrix over $k'$. The preceding norm argument thus proves rationality of $S$ over $k'$.

Choose $k_1/k$ quadratic with the same local square class as $k'/k$ at the prescribed places and a new ramified place unramified in the fixed data. Weak approximation suffices. Then $k'_1=k'k_1$ splits over $k_1$ at all these prescribed places. The cubic $S$ over $k_1$ has local points giving $b=1$ there by the assumption on $\gamma$. At each place take a line through such a point $P$ cutting the cubic again at two other distinct local points. This is possible by taking a general second local point, avoiding the tangent plane at $P$ and the condition that $P$ lie in the tangent plane there. The latter polar quadric cannot contain the smooth cubic. The third point is local by the cubic equation.

Approximate the two further points at the two split places by one global point of $S(k'_1)$, using rationality. Its line with its conjugate cuts out a third point over $k_1$ arbitrarily close to $P$ at each place, by transversality and continuity of the residual construction. Hence it gives the required scalar over $k_1$. The nonzero Kummer class still implies positive rank by passing to $k'_1$ for the torsion computation. The conjugate-eigencharacter proof of growth in §3 then applies over $k_1$ itself. Neither the choice of this disjoint quadratic field nor this descent requires that $S$ satisfy unrestricted weak approximation over $k$.

## 6. General mixed character

Nothing requires the symmetric part of the original character to be zero. For $a_*\in K^\times/K^{\times3}$ with nonzero anti-invariant part, write $a_*=a_0a$ with $a_0$ invariant and $a$ anti-invariant. The invariant part descends to $k$ by restriction and corestriction since $[K:k]=2$. Replace $E$ by $E_{a_0}$. The same argument puts the prescribed class globally in the Kummer image of $E_{a_* b}$ and of its conjugate. The rank-growth assertion now concerns $E_{a_0 b}$. As before, there is no simultaneous assertion for different choices of $a_0$.
