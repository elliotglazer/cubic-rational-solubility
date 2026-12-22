# Choosing the binary splitting extension from the line field

Research note, 21 December 2026. This is an alternative to [grid-descent.md](grid-descent.md) at the **original** incidence surface, before the elementary degree-$243$ cover. There is a genuine simplification of the necessary fixed-factor condition. The existence of a suitable marking with that prescribed splitting field is unresolved, as are the resulting Prym switches. No assertion of rational solubility of the cubic surface follows from the calculation alone.

## 1. Two possible characters

Use the scalar plus cyclic permutation line group of [grid-descent.md](grid-descent.md). Let $z$ be the internal scalar $\zeta_d$, $p=(123)$ the cyclic permutation and $\tau$ simultaneous internal negative conjugation coupled to the cyclotomic sign $\chi$. Write $a$ for the scalar exponent cocycle in $H^1(k,\mathbf F_3(\chi))$ and $q$ for the permutation exponent in $H^1(k,\mathbf F_3)$. In this notation the arithmetic line action is
$$
                         z^{a_\sigma}p^{q_\sigma}\tau^{(1-\chi_\sigma)/2}.
$$
Choose origins and generators of each affine triple to agree with this presentation. We assume the indicated order-nine group over $k(\zeta)$ is full.

Let $g$ be the binary cubic of the incidence construction, with binary roots of sign $\epsilon$ and translation $c\in H^1(k,\mathbf F_3(\epsilon))$. Set $E=E_{t,g}=\operatorname{Jac}(tX^3+g)$, with $\lambda=\zeta-\zeta^2$ and $E[\lambda]=\mathbf F_3(\epsilon)$, using the difference of two binary flexes as generator. The choices below sacrifice the independent sign. They are available as binary polynomials over $k$ simply by taking defining cubics of the corresponding fields. They have **not** thereby been realized by the restriction of a plane section.

* For $c=q$, take $\epsilon=1$ and the cyclic permutation cubic field.
* For $c=a$, take $\epsilon=\chi$ and the scalar pure cubic field.

## 2. The original Albanese obstruction

Set
$$
 D=\zeta_d-\zeta_d^2,\qquad r=e_1+e_2+e_3,\qquad h=r/D,
 \qquad R=\mathcal O_d^3+\mathbf Z_3 h,\qquad \Lambda=R^\vee .
$$
Use the positive trace form as in [neighbor.md](neighbor.md), and let $\ell=(e_1-e_2)/D$ be a line weight. Put $v=3\ell=-D(e_1-e_2)$. The class of $v$ in $R/3R$ is invariant, since $(\sigma-1)\ell\in R$ for every line action. Pairing against $v$ on $\Lambda$ gives the degree character modulo three, since it kills $R$ modulo three and its value on $\ell$ is $4$.

Over the original incidence surface with a fixed twist $t$, the line-section map takes values in a torsor under
$$
                              U=\operatorname{Hom}(\Lambda,E)=R\otimes E
$$
at three. Indeed choose a geometric binary flex $O$ on the companion. The evaluation of a line is the intersection point with the plane, transported to the companion and subtracted from or by $O$. Additivity on $\operatorname{Pic}(X)$ and the fact that three times a flex gives a plane polarization show that the map factors through $\Lambda$. Changing the flex by a kernel point changes a value by its degree times that point. Thus the torsor class is, up to a common sign, the image of
$$
                     c\,v\in H^1(k,\mathbf F_3(\epsilon)\otimes R/3R)
                         \longrightarrow H^1(k,U).
$$
This is the restriction map on $\Lambda$ alone. Extending evaluations to the larger lattice of [vertex-theta.md](vertex-theta.md) adds extra conditions, and is not done here. A prime-to-three cycle in the domain of the map is possible only if this torsor class vanishes. This follows by restriction and corestriction for the displayed three-torsion class.

## 3. Explicit coboundaries

For $c=q$ the class already vanishes before passage to $H^1(k,U)$. Take $w=D e_1$ modulo $3R$. Then
$$
    (p-1)w=v,\qquad (z-1)w=0,\qquad \tau w=w
$$
in that quotient. Here $(z-1)D=3\zeta_d^2$, and the negative internal conjugation fixes $D e_1$. Since $\epsilon=1$, the coboundary of $w$ is exactly $qv$.

For $c=a$ use instead $w=\zeta_d(e_1-e_2)+v/2$ modulo $3R$. Direct multiplication gives
$$
    (z-1)w=v,\qquad (p-1)w=-r,\qquad \tau w=-w .
$$
For the middle equality, $\zeta_d r=r\bmod3R$ because $Dr=-3h$. For the last equality the sum of $\zeta_d(e_1-e_2)$ and its negative conjugate is $-v$. The twist by $\epsilon=\chi$ now makes $w$ fixed by the sign element, so
$$
                               [a v]=[q r].
$$
In particular the class on the right uses only the connected $p$-fixed piece $U_0=(\mathcal O_d h)\otimes E$. This removes the necessity of producing a positive rank on a nonfixed elliptic factor by the argument of [grid-elliptic.md](grid-elliptic.md) §8. That argument used the independent binary sign and translation and the enlarged lattice.

The residual test within $U_0$ itself is explicit. Write $E_+,E_-$ for the two twists of $E$ with scalar cocycles $\zeta^{a_\sigma},\zeta^{-a_\sigma}$. In coordinates $hX+rY$ the homomorphism
$$
                 U_0\longrightarrow E_+\times E_-,
                 \qquad (X,Y)\longmapsto (X+\lambda Y,X-\lambda Y)
$$
is defined over $k$, up to factors prime to three. The internal $z$ acts by $(D-1)/2$, where $Dh=r$ and $Dr=-3h$, and the sign negates $r$ and $\lambda$ together. Its three-primary kernel is the constant line $rE[\lambda]$. Each of $E_\pm^\chi$ maps back by $Z\mapsto (\pm\lambda Z,Z)$, with composite $\pm 2\lambda$ on the chosen factor and zero on the other. The restrictions to the uniformizer kernels are the inclusion of the same line. Consequently $[q r]$ vanishes in $H^1(k,U_0)$ exactly when
$$
                q\in\partial_{\lambda} E_+(k)+\partial_{\lambda} E_-(k),
$$
where both arrows are the connecting maps for $\lambda:E_\pm^\chi\to E_\pm$ to $H^1(k,\mathbf F_3)$, using the indicated twist and kernel identification. This follows by the connecting sequence, with the factor $2$ invertible. Vanishing in $U_0$ is sufficient for vanishing in $U$. Injectivity on these cohomology groups is not presumed.

For either choice of $c$, the companion cubic still has to be soluble. Also the fixed-part Tate–Shafarevich groups, if a proof needs their exponents, are not bounded merely by the vanishing of this particular class.

## 4. The degree of each evaluation of a binary root

For the general geometric hypotheses of [vertex-slice.md](vertex-slice.md), on its **ordered** binary cubic surface $S_g$ there is a rational map $Q_i:S_g\dashrightarrow X$ over the field of definition of a binary root, evaluating it on the anti-vertex line. Geometrically its degree is $16$.

Here is a direct calculation. Let $x\in X$ be general, and use $T$ for the polarization of its defining cubic $F$. A possible distinguished vertex $v$ satisfies
$$
        \det T(v,-,-)=0,\qquad T(v,x,x)=0,\qquad T(v,v,x)=0 .
$$
The first equation defines the Hessian quartic. The last two follow by writing the plane section as a sum of the cube in the $v$ direction and a binary form vanishing at $x$.

For a general $x$ the solutions cannot have $F(v)=0$. Otherwise the cubic restricts identically to the line $vx$, with $v\ne x$ since $x$ is off the Hessian, contrary to generality. The rank-at-most-two Hessian points are finite and also avoided, because $T(v,x,x)$ is a nonzero quadratic for each such $v$ on the smooth cubic. Put $q_v=T(v,-,-)$. The vector $x$ is not in the radical of $q_v$, since $q_x$ is invertible. Thus modulo the radical the two-plane spanned by $v,x$ has restricted rank one. There is a unique plane through $v,x$ on which $q_v$ has rank one, obtained by adjoining that radical. Uniqueness follows because a three-space missing the radical would have nondegenerate restriction. On this plane $F$ is a cube plus a binary cubic with $x$ on the binary zero locus.

The singular sections cannot occur for general $x$ either. At an ordinary cusp the nonsingular vertex is unique and the binary roots give at most two points, which over the curve of cusps sweep at most a curve. At a tacnode or a binary triple root there is no such section of cube-plus-binary shape with a nonsingular vertex on a smooth cubic surface without Eckardt points.

It follows that the incidence cut by the three equations over the open set of such $x$ is, locally on the ordinary vertex locus, precisely the two-dimensional variety of planes with a marked vertex and a chosen binary root. This is an equality on schemes: adjoining the radical is a regular inverse on the constant-rank locus with the stated linear independence, and the vertices and binary roots on a smooth Fermat section are reduced finite choices. In particular the projection is generically finite, since a complete intersection of the three positive-degree forms in $\mathbf P^3$ is nonempty. Bézout and generic separability give eight distinct $v$ for a general $x$. Each has two orderings of the other two vertices. For each ordering exactly one of the three geometric choices in $S_g$ sends the specified root to $x$. This gives degree $16$.

In particular, the arithmetic obstruction to the initially prescribed marking is not removed by counting over the cubic root field. An index prime to three on $S_g$ would give one on $X$ over that field by the map $Q_i$. Conversely a point on $X$ over that field supplies a cycle prime to three after that same extension, by moving into the finite flat locus and pulling back (or by the usual moving lemma for zero-cycles on a smooth variety). Tracing such cycles back multiplies their degree by three. The distinction is substantial in case $c=q$: the remaining line action over the cyclic cubic field is scalar, still of Picard rank one.

## 5. Further missing conditions

The original marked-slice specialization first chooses the section and then obtains its binary roots. Here prescribing the root field first demands a different index argument on $S_g$. Even an index proof there would leave the simultaneous local conditions and the companion and Prym arguments. Taking $\epsilon=1$ or $\epsilon=\chi$ removes the ability to choose the two signs independently at auxiliary primes. Thus these identities isolate a way to remove a particular nonfixed rank requirement, not a replacement for the independent-sign switching arguments.

## 6. There is no algebraic Brauer obstruction for this sign coupling

Write $P=\operatorname{Pic}(\bar X)$. For the full group of §1, one has $H^1(G,P)=0$. This is a useful check on proposed local restrictions.

First restrict to the normal cyclic scalar subgroup. The fixed lattice there is exactly $\mathbf Z H$, where $H$ is the plane class. The kernel of its norm is $R$ and the image of $z-1$ on $P$ is $(z-1)\Lambda=D\Lambda$. Thus
$$
                     H^1(\langle z\rangle,P)=R/D\Lambda
$$
has basis $e_1,h$ modulo three. Indeed $D\Lambda$ consists of integral triples whose sum is divisible by $D$. In this quotient $p$ fixes both basis classes. The action of $\tau$ on $1$-cocycles evaluated at $z$ is the negative of its action on the lattice, since $\tau z\tau=z^{-1}$. Its invariants are the line of $e_1$.

By inflation and restriction, the restriction map from $G$ is injective, since the quotient group has no nonzero homomorphism to $\mathbf Z H$. If the class of $e_1$ extended, normalize a cocycle so its value at $z$ is exactly $e_1$. Its value $u$ at $p$ must have degree zero, since degree composed with any cocycle is a homomorphism to $\mathbf Z$. But commuting the two generators would imply
$$
                            (z-1)u=e_2-e_1 .
$$
Its unique solution in the rational root space has two poles and one zero modulo the internal integral lattice. It is not in $R$, whose pole residues must all agree. This proves the vanishing. Inflation to the absolute group introduces nothing since a profinite group has no continuous homomorphism to the free discrete lattice $P$.

For comparison, without the sign element, the remaining class of $h$ really does extend over the elementary order-nine subgroup: take value $h$ at $z$ and zero at $p$. This shows precisely why retaining the sign matters if one attempts a Brauer–Manin argument over the smaller field.
