# Single diagonal torsor with auxiliary Frobenius prescriptions

Research draft for independent audit, 21 December 2026. This note uses the pairing construction in [diagonal.md](diagonal.md), but works over arbitrary number fields without a class number assumption.

## Proposed lemma

Let $k$ be a number field with $\zeta_3\notin k$. Put $K=k(\zeta_3)$ and $M=K(\sqrt[3]{c})$ for $c\in k^\times$. Let $F/k$ be a finite Galois extension and $H=FM$. Assume
$$
\operatorname{Hom}(\operatorname{Gal}(H/M),\mathbf F_3)=0. \tag{1}
$$
This suffices, for example, if the displayed Galois group is perfect or its abelianization has order prime to 3. Let $S$ contain all finite places above 2 and 3 and every prime supporting $c$ modulo cubes. At each $v\in S$ prescribe a class $m_v\in k_v^\times/k_v^{\times3}$ such that
$$
T(m_v,c)\colon c X^3+c^{-1}Y^3=m_v Z^3
$$
is locally soluble. Archimedean solubility is automatic. Assume finiteness of the 3-primary Tate–Shafarevich groups of the curves $D_m\colon y^2=x^3+16m^2$ used below over $k$.

There should then be a global parameter $m$ in the prescribed local classes for which $T(m,c)$ has a $k$-point, even one off the coordinate axes. Its new support outside $S$ **modulo cubes** can consist entirely of primes inert in $K/k$. At each such prime $c$ is a local cube. For any sufficiently large number of these primes of a specified parity below, each may independently have any prescribed Frobenius conjugacy class in $\operatorname{Gal}(H/k)$ mapping nontrivially to $\operatorname{Gal}(K/k)$, and any prescribed nonzero valuation modulo 3. They may avoid any finite list of primes. No assertion on the height of the resulting point is intended.

In addition, any fixed finite list of primes with prescribed Frobenius may be chosen first by Chebotarev, then included in $S$. Their classes must either map nontrivially to $\operatorname{Gal}(K/k)$ or act trivially on $M$ so that $c$ is a local cube there. One may prescribe arbitrary local classes of nonzero valuation at these primes. In particular the lemma permits finitely many specified split primes followed by a sufficiently long string of inert primes. A variant below allows a split prime as the last, adjustable prime as well.

If the old classes are given by an $A_0$ supported modulo cubes in $S$, then $m/A_0$ is an old local cube with the prescribed new valuations, but no factorization into generators of individual nonprincipal prime ideals is asserted.

## Descent data

Write $E_m\colon x^3+y^3=m z^3$, equivalently $y^2=x^3-432m^2$. The dual 3-isogenies $\phi:E_m\to D_m$ and $\psi:D_m\to E_m$ have kernels $\mu_3$ and $\mathbf F_3$, respectively. The $\phi$-Selmer group $S_m$ is the space of classes $u\in k^\times/k^{\times3}$ with locally soluble $T(m,u)$. The pairing $C_m$ on $S_m$ is alternating, with radical the image of $\operatorname{Sel}_3(D_m)$ in $S_m$. See [Morgan–Smith, Theorem 1.3, Definition 3.2 and §6.1](https://arxiv.org/pdf/2103.08530), [Morgan–Smith, Corollary 4.9(3)](https://arxiv.org/pdf/2206.13403#page=14) for restriction, and [Koymans–Smith, §§1.3 and 4](https://arxiv.org/pdf/2405.09311) for this sequence. Their torsion computations (4.1)–(4.4) are algebraic over $k$ with parameter $m$. The local Kummer images are stable under restriction and corestriction by point norms.

For $v\in S$ write $W_v$ for the $\phi$-Kummer image at $m_v$, $w_v=\dim W_v$, and $z_v=\dim\mu_3(k_v)$ over $\mathbf F_3$. Define
$$
\eta=-1-r_2(k)+\sum_{v\in S}(w_v-z_v),
$$
where $r_2(k)$ counts complex places. Take $N$ auxiliary inert primes in all, with $\eta+N$ even and at least four. We will need $N-1$ at least the sum of $\dim \operatorname{Cl}(k)/3$ and $\sum_{v\in S}\dim k_v^\times/k_v^{\times3}$.

At finite $v\nmid3$ the $\phi$-local image at any parameter is the unit subgroup for valuation divisible by three and the line of the parameter for valuation prime to three. This follows by comparing valuations of the three summands as in the first draft. In particular the local image at each new inert prime is the entire local group of dimension one. The Greenberg–Wiles formula gives
$$
\log_3\frac{|S_m|}{|\operatorname{Sel}_\psi(D_m)|}=\eta+N. \tag{2}
$$
Indeed the global torsion factor is $1/3$, the archimedean contribution is $3^{-r_2(k)}$, the old finite factors are $3^{w_v-z_v}$ and each new inert prime gives 3. All other factors are one.

## Arbitrary class groups

Use a ray modulus supported on $S$ with depth sufficient for principal generators congruent to 1 to be local cubes there. Let $B$ be the ray class group modulo cubes. This is an elementary abelian 3-group. At each inert prime we can prescribe its class in $B$ independently of any permitted external Frobenius. Indeed the ray extension for $B$ meets $M$ only in $k$, as $\operatorname{Gal}(M/k)$ is either $S_3$ or $C_2$. It meets $H$ only in $k$ by (1), since any cyclic quotient of order 3 of $\operatorname{Gal}(H/k)$ would restrict trivially to $\operatorname{Gal}(H/M)$. Use Chebotarev.

Choose the first $N-1$ primes $Q$ in this manner. First span $\operatorname{Cl}(k)/3$ by their ordinary classes, possible by surjectivity from $B$. Next make the space $P$ of cube classes supported in $S\cup Q$ surject onto the entire sum of the old local spaces. For each basis vector choose $f\in k^\times$ giving those local classes by weak approximation. Choose a new inert prime $\mathfrak q$ of the same class in $B$ as the outside-$S$ ideal $(f)_{S^c}$. Then
$$
\mathfrak q=(f)_{S^c}\mathfrak J^3(d),\qquad d\equiv1\text{ at the ray modulus},
$$
and $fd$ has the desired localization and support outside $S$ only at $\mathfrak q$ modulo cubes. Choose any remaining primes arbitrarily subject to their prescriptions.

The valuation map on $P$ has image the kernel of the map from the vector space on $S\cup Q$ to $\operatorname{Cl}(k)/3$. Its kernel is an extension of $\operatorname{Cl}(k)[3]$ by the units modulo cubes, as follows by taking the ideal cube root of a principal ideal with all valuations divisible by three. The class group contributions cancel because the prime classes span. Thus
$$
\dim P=|S|+N-1+r_1(k)+r_2(k)-1.
$$
Let $L\subset P$ be the inverse image of the product of the old $W_v$. Then
$$
\dim L=\eta+N-1, \tag{3}
$$
by subtracting $\sum_{v\in S}(\dim k_v^\times/k_v^{\times3}-w_v)$, using $\dim k_v^\times/k_v^{\times3}=1+z_v+[k_v:\mathbf Q_3]$ above 3 and $1+z_v$ elsewhere. By assumption $c\in L$.

## The final prime

Write $e_{\mathfrak q}\in\{1,2\}$ for each prescribed valuation and $e\in\{1,2\}$ for that at the last prime $\mathfrak t$. Choose an initial $f$ giving all the required local parameters.

Impose the ray class
$$
e[\mathfrak t]=[(f)_{S^c}]-\sum_{\mathfrak q\in Q}e_{\mathfrak q}[\mathfrak q]\quad\text{in }B .
$$
This suffices to realize $m=fd$ with the prescribed valuations outside $S$ modulo three by the same ray argument. For every such parameter,
$$
S_m=L\oplus\langle m\rangle .
$$
Indeed $m$ is soluble for $T(m,m)$, so subtract its multiple to eliminate the $\mathfrak t$-valuation from any Selmer vector. The old conditions then say exactly that the vector belongs to $L$, since each inert auxiliary place imposes no restriction. By (2) and (3) the dual Selmer group vanishes.

We next show that by varying $\mathfrak t$ we can prescribe $C_m|_L$ arbitrarily. For each pair of distinct basis elements $u,v$ of $L$ one has
$$
d g_{uv}=a_u\cup a_v
$$
for a finite continuous cochain $g_{uv}:G_k\to\mathbf F_3$, with $a_u,a_v$ Kummer cocycles and $\mu_3^{\otimes2}\cong\mathbf F_3$. To see this, at nonsplit local fields the target $H^2(k_v,\mathbf F_3)$ vanishes by local duality. At split places away from 3 both classes lie in the same local line. At split places above 3 the two dual isogeny local images are orthogonal and coincide under the CM identification of the curves and kernels. Indeed $\psi,\phi$ both become multiplication by $\sqrt{-3}$ up to isomorphism, and the resulting identification of the two kernels differs from any other by a unit. Thus the local cup again vanishes. Apply Brauer reciprocity over $K$ and corestrict.

The cochains may have arbitrary additional finite ramification. To accommodate it, enlarge the set of fixed places to $Z$ by adjoining to $S\cup Q$ every extra ramified place, excluding them all from the choice of $\mathfrak t$. Fix $m$ to be a unit cube locally at these extra places, and choose $f$ and the new ray class as above with old set $Z$. This leaves $P,L$ unchanged.
 Here at $Q$ fix any local classes of the prescribed valuations. In this enlarged ray calculation the equation is simply $e[\mathfrak t]=[(f)_{Z^c}]$ in the new ray quotient, as $Q$ is already in $Z$.

For two such final primes with twists $m,\widetilde m$, the pairing comparison gives
$$
2(C_m-C_{\widetilde m})(u,v)
=\kappa\sum_{w\mid\mathfrak t\widetilde{\mathfrak t}}
\operatorname{inv}_w(a_{m/\widetilde m}\cup g_{uv}),\qquad
\kappa\in\mathbf F_3^\times .\tag{4}
$$
Here the places are over $K$. For completeness, in the Morgan–Smith cochain formula choose the KS splitting $\sigma$ of the torsion sequence. Over $K$, $d(\sigma a_u)\cup\iota(a_v)=\kappa a_m\cup a_u\cup a_v$ by (4.3) of KS with $d=16$, for the Weil duality identification $\iota$. Take $\epsilon=-\kappa a_m\cup g_{uv}$ and likewise for $\widetilde m$. The scalar is the same by KS (4.4). At places over $Z$, the two torsion identifications compare by an actual local curve isomorphism since the ratio of the chosen cube roots is local, and the two Kummer characters are equal as cochains. Thus all local lift terms and $\epsilon$ terms cancel there. Over the two final primes both arguments vanish as local cochains over $K$ since units at an inert prime are already cubes over $k$. All other terms are unramified. Restriction gives the factor two.

The summands in (4) are given by a common nonzero scalar times $e$ times the difference of $g_{uv}$ at the two Frobenius elements over $K$. This follows from the invariant of an unramified character paired with a uniformizer. All these differences are independently prescribable even with the Frobenius in $H$ fixed.

Indeed, let $J/k$ be the field generated by $K$, the ray extension modulo cubes, the cube roots of a basis of $P$, and the finite representations given by the Kummer cocycles and the cochains $g_{uv}$. Each cochain together with its two characters gives a homomorphism to a Heisenberg group extended by the sign on the characters: the differential is exactly the multiplication law, with the sign acting on both character coordinates and trivially on the center. Thus $J/K$ is a 3-extension, $M\subset J$, and $J\cap H=M$ by (1), since a nontrivial finite 3-group has a cyclic quotient of order 3. Choose an initial compatible Frobenius over $k$ on $H$ and the ray extension, possible as above, and extend it to $\rho$ on $JH$. Its restriction to $K$ is nontrivial.

For any two elements of $\operatorname{Gal}(J/K)$ the value of $g_{uv}$ on their commutator is the negative determinant of their character values in the $u,v$ coordinates. This follows directly from the differential. The Kummer character map for the basis of $P$ is onto over $K$, so products $h$ of such commutators can realize arbitrary simultaneous values. They fix the ray extension and $M$ and can be extended by the identity on $H$. The differential, trivial target action and vanishing of the Kummer cocycles on $h$ imply
$$
g_{uv}((h\rho)^2)=g_{uv}(\rho^2)+2g_{uv}(h).
$$
Chebotarev for $h\rho$ supplies the prime, whose Frobenius over $K$ is represented by the square. The value on that square is conjugacy invariant, since all the relevant Kummer characters vanish on it. Formula (4) therefore realizes every alternating form on $L$.

## Extraction and split variant

By (3), $L$ is odd dimensional. Choose an alternating form on $L$ with radical exactly the line of $c$, or any line if $c$ is a cube. On $S_m$ the radical also contains the soluble parameter $m$, and thus has dimension two. The dual Selmer vanishing implies $\dim\operatorname{Sel}_3(D_m)=2$. As $\dim D_m(k)[3]=1$ and $\dim\Sha(D_m)[3]$ is even by finiteness, the rank is one and the 3-Selmer group comes entirely from points. Hence the class $c$ gives a soluble torsor. The isogenous curve $E_m$ has rank one as well, so one can avoid any prescribed finite subset.

If instead the last prime is required to split, use one more preliminary inert prime to make $\dim L$ even and at least four. Impose also a nonzero Kummer functional $\lambda$ on $L$ killing $c$ (extend to $P$). This is compatible with any external Frobenius fixing $M$ by (1) and trivial intersection over $K$ of the ray and Kummer extensions, since the involution acts by inversion on the latter. Now $S_m=\langle m\rangle\oplus(L\cap\ker\lambda)$ and the Greenberg–Wiles exponent is unchanged from the preliminary primes. The dual Selmer group vanishes as before. Take cochains for a basis of $L\cap\ker\lambda$. At the two split primes above the final place of $k$ the two arguments are local cubes. The two conjugate summands of (4) are equal, yielding an extra factor two. Commutators now shift the cochain values on the Frobenius element itself. This proves the same conclusion with a split last prime.

The proof needs genuinely free inert primes for the preliminary stage and the indicated parity. It makes no assertion when only split places are permitted or when the prescribed external extension has an extra cyclic 3-quotient over $M$.
