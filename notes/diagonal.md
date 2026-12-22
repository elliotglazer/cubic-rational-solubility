# A candidate decision criterion for a locally paired family of diagonal cubics

Research draft, 21 December 2026. **Independent audit pending.** The argument below assumes finiteness of the relevant elliptic Tate–Shafarevich groups over $\mathbf Q$. The necessity direction does not need finiteness. I have not established novelty.

## Statement under investigation

Let $p,q,r$ be three distinct primes, each $8\bmod 9$. Consider

$$
X\colon x^3+pq\,y^3+qr\,z^3+rp\,w^3=0 .
$$

All three bad primes are inert in $K=\mathbf Q(\zeta_3)$, and their rational unit factors are local cubes. At 3 the coefficients are all cubes. The usual auxiliary insolubility conditions of Swinnerton-Dyer do not detect this locally paired family. Sato treats a different congruence range in [Theorem 2.8](https://arxiv.org/pdf/1409.8423).

Fix $M=\mu_3$ in additive notation, $M^{\otimes 2}=\mathbf F_3$ via $\zeta_3\otimes\zeta_3\mapsto1$. For a nonzero rational $u$ write $a_u\in Z^1(G_{\mathbf Q},M)$ for a Kummer cocycle. Choose a continuous cochain

$$
d g_{pq}=a_p\cup a_q,\qquad g_{pq}:G_{\mathbf Q}\longrightarrow\mathbf F_3
$$

unramified outside $3,p,q$, in the sense that its restriction to $G_K$ factors through the Galois group unramified outside those primes. Existence is shown below. At the unique prime of $K$ over $r$ both Kummer characters are zero, so $g_{pq}$ restricts to a genuine unramified character. The **candidate criterion** is

$$
X(\mathbf Q)\ne\varnothing
\quad\Longleftrightarrow\quad
g_{pq}(\operatorname{Frob}_{K,r})=0. \tag{1}
$$

Conjugations, compatible sign conventions and changes of cochain have no effect on the zero test. We will derive independence from the pairing formula and reciprocity. All finite extensions needed in (1) can be found by exhaustive enumeration of finite Galois number fields and finite cochains with the given properties. The Kummer fields, ramification, cochain equations, and Frobenius restrictions can be checked effectively. The search terminates by the existence argument. This is solely an algorithm for this family if the argument withstands review.

## Two torsors

Use the notation $E_{d,n}\colon Y^2=X^3+d n^2$ of [Koymans–Smith, §§1.1–1.3 and 4](https://arxiv.org/pdf/2405.09311) (KS). Put $D_n=E_{16,n}$ and $E_n=E_{-432,n}$, the latter also given by $X^3+Y^3=n Z^3$, with origin $(1:-1:0)$. The isogeny $\phi:E_n\to D_n$ has kernel $M$ and dual $\psi:D_n\to E_n$ with constant kernel $\mathbf F_3$. The identification of the codomain of $\phi$ uses $(-27)^2=3^6$. Write $S_n=\operatorname{Sel}_{\phi}(E_n)$, a subgroup of $\mathbf Q^\times/\mathbf Q^{\times3}$, and $C_n=\mathrm{CTP}_{16,n}$ on $S_n$, taking its values in $\frac13\mathbf Z/\mathbf Z$ identified with $\mathbf F_3$.

The torsor for $u$ is
$$
T(n,u)\colon u X^3+u^{-1}Y^3=nZ^3 .
$$
Indeed over the cube-root extension the coordinate change $(X,Y,Z)\mapsto(\sqrt[3]u X,Y/\sqrt[3]u,Z)$ identifies this curve with $E_n$. Its discrepancy is the free order-three translation $(X,Y,Z)\mapsto(\zeta_3X,\zeta_3^{-1}Y,Z)$, by a point in the kernel of $\phi$. For the last assertion, its image of the origin is another point with $Z=0$, fixed by the CM automorphism scaling $Z$. A common sign change in the identification of $M$ leaves the pairing unchanged. Thus $u\in S_n$ precisely when $T(n,u)$ is everywhere locally soluble and its image in $\Sha(E_n)$ is zero precisely when the torsor is soluble. In particular $n$ itself is soluble, and belongs to the radical of $C_n$.

Changing the signs of $z,w$, seek $x^3+pq y^3=qr z^3+rp w^3=B$. If there is a rational point, then $B\ne0$ since neither coefficient ratio is a cube. Conversely two such representations with $B\ne0$ give a rational point. Multiplication of each binary form by the product of its coefficients transforms this into solubility of
$$
T(n,\alpha),\quad T(n',\beta),\qquad
n=pq B,\quad n'=pqr^2 B,\quad
\alpha=pq,\quad\beta=p/q. \tag{2}
$$
For the first curve take $X=x,Y=pq y$ and for the second take $X=qr z,Y=pr w$. All equalities of parameters may be taken modulo rational cubes, and both $\alpha$ and $\beta$ are noncubes, so no point at $Z=0$ is possible. In particular $n/n'=r$ modulo cubes.

## Local conditions

At a finite prime $\ell$ with $v_\ell(n)=0\bmod 3$, any soluble class $u$ is a unit modulo cubes. Otherwise the three valuations on the two sides of $T(n,u)$ would be distinct modulo 3, impossible even if one coordinate is zero. If also $\ell\ne3$, all unit classes are soluble by smooth reduction of the diagonal cubic, the finite-field genus-one point theorem and Hensel lifting. At any $\ell\ne3$ with $3\nmid v_\ell(n)$ the local Kummer image is the line spanned by $n$. Indeed multiply $u$ by a suitable power of $n$ (which is in the image) so that $u$ is a unit. Then a solution forces the first two valuations to be tied and their unit factors to cancel upon reduction, so $u$ is a cube. The line at such an inert prime consists of every local class. At 3 a unit $n$ which is not a cube spans the entire one-dimensional group of unit classes, which is then the local image by the same valuation exclusion. These statements suffice without a general formula at 3.

For any simultaneous representation (2), $p,q$ belong to **both** $S_n,S_{n'}$. At $p,q$, local solubility of $\alpha,\beta$ forces both twist valuations nonzero modulo 3, so the claim follows by inertness. At $r,3$ both $p,q$ are local cubes. Elsewhere they are units, hence allowed at good primes and at any inert prime. At a split prime dividing $B$ to an exponent nonzero modulo 3, both $\alpha,\beta$ must be cubes because they are units and both twists have valuation nonzero modulo 3. Since $\alpha,\beta$ span the same space as $p,q$, the claim follows. This covers arbitrary $B$, including a factor at $2$ or $3$.

## Cochains and pairing formula

In what follows $t$ is an auxiliary prime $2\bmod 9$, distinct from $2,p,q,r$. For every distinct $u,v$ among $p,q,r,t$ a cochain $g_{uv}$ as above exists. Over $K$ the coefficient modules are constant. The cup product has zero local class everywhere. At primes over $u,v$ the other factor is a cube by inertness. At 3 one of the two is a cube. Away from $3uv$ it is unramified. The Brauer reciprocity sequence gives global vanishing over $K$, hence over $\mathbf Q$ by restriction and corestriction. Choose a cochain solving the equation over $\mathbf Q$.

To remove excess ramification, restrict to $G_K$. At an extra prime the characters $a_u,a_v$ are unramified and the restriction of $g$ to inertia is a homomorphism to $\mathbf F_3$. The tame 3-quotient contributing to such homomorphisms has dimension one, and it is detected by the Kummer character of a uniformizer. Since the Eisenstein integers are a PID we can subtract a character on $G_K$ eliminating all these finitely many inertia values simultaneously, without introducing any additional ramification outside 3. This correction can be taken invariant under conjugation and extended to $\mathbf Q$. Indeed if $\tau$ is complex conjugation and $i$ belongs to any such inertia group, then $g(\tau i\tau^{-1})=g(i)$ directly from the differential and the vanishing of both characters on $i$. Average the correction in $\operatorname{Hom}(G_K,\mathbf F_3)$ over $1,\tau$ and extend the invariant character by zero on $\tau$. Vanishing on inertia implies factoring through the indicated unramified quotient by the same differential. When $u,v$ are both local cubes over $K$ the restricted cochain is an ordinary character. Throughout the proof all cochains involving $p,q,r$ alone can be chosen before $t$ is chosen.

Here is the needed variation formula, with its cochain justification. Let $u,v\in S_n$ be such a pair. Suppose at every place of $K$ above $6nuv$ (including all numerator and denominator primes) at least one of $u,v$ is a cube in the completion. Then for a common nonzero $c\in\mathbf F_3$,
$$
2C_n(u,v)=c\sum_{w\mid 6nuv}\operatorname{inv}_w(a_n\cup g_{uv}). \tag{3}
$$
The symbols on the right are defined locally since $g_{uv}$ there is a cocycle. Place sets can be enlarged whenever at the additional places the same local cube condition holds. Each extra summand is zero if both factors are unramified.

For the cochain formula see [Morgan–Smith, Definition 3.2 and Proposition 3.3](https://arxiv.org/pdf/2103.08530#page=11). The restriction factor follows from their [Corollary 4.9(3)](https://arxiv.org/pdf/2206.13403#page=14), since the local Kummer images are stable under restriction and under corestriction by point norms.

To see this, use KS (4.2)–(4.4) with $d=16$. The sequence
$$
0\to\mathbf F_3\longrightarrow D_n[3]\longrightarrow M\to0
$$
has an additive splitting $s$ with extension cocycle a fixed nonzero multiple of $a_n$ under the prescribed identifications, because $dn^2/16=n^2$. The Weil pairing identification of the quotient with the dual of the submodule is independent of $n$ by (4.4). Over $K$, $d(s a_u)\cup\iota(a_v)=c\,a_n\cup a_u\cup a_v$, where $\iota$ here denotes the duality identification. In the cochain formula in the proof of KS Proposition 4.1 (pp. 30–31), take
$$
\epsilon=-c\,a_n\cup g_{uv},\qquad d\epsilon=c\,a_n\cup a_u\cup a_v .
$$
The local lift term $(s a_u-\Phi_w)\cup\iota(a_v)$ is zero if $a_v=0$, or if $a_u=0$ by choosing $\Phi_w=0$. This is literal vanishing of cochains over $K$, not merely of classes, as all $M$-coboundaries are zero there. Outside the displayed set one takes unramified lifts and the complete local cocycle is unramified, hence has zero invariant. Summing $-\epsilon$ gives (3). The factor 2 on the left is the degree of restriction of the Cassels–Tate pairing to $K$. Equivalently, restrict the original cochain construction to $K$ and use the local invariant formula for restriction, then use independence of cochain choices. Formula (3) uses the pairing definition, rather than the more restricted statement of KS Proposition 4.1.

For any $n,n'$ in (2) with $p,q$ in both Selmer groups, under the simultaneous local conditions above, (3) gives
$$
2(C_n-C_{n'})(p,q)=c\operatorname{inv}_{r}(a_r\cup g_{pq}).\tag{4}
$$
Indeed $r$ is a local cube at $3,p,q$ and at inert primes other than $r$. At any additional split prime where $B$ has valuation nonzero modulo 3, $p,q$ are local cubes and $a_r,g_{pq}$ are both unramified. Use cube-free representatives to omit all other primes. The right side is a nonzero scalar times $g_{pq}(\operatorname{Frob}_{K,r})$ by the unramified character formula for the local invariant paired with a uniformizer. This value is independent of the chosen cochain, since a difference is a global character and its cup product with $a_r$ has all local invariants zero away from $r$. If $X(\mathbf Q)\ne\varnothing$, then $\alpha,\beta$ in (2) are in the respective radicals and hence $C_n(p,q)=C_{n'}(p,q)=0$ by bilinearity and alternation. This proves the necessary direction of (1).

## Simultaneous twists

For the converse assume (1)'s vanishing condition. Choose $t$ as above and a prime $s\equiv1\bmod9$ with
$$
p,q,t\in\mathbf F_s^{\times3},\qquad r\notin\mathbf F_s^{\times3}.
\tag{5}
$$
We will refine these choices. Set $B=r^2ts$ so that
$$
n=pqr^2ts,\qquad n'=pqrts
$$
modulo cubes. For $m=n,n'$ we have
$$
S_m=U\oplus\langle m\rangle,\qquad U=\langle p,q,t\rangle .
\tag{6}
$$
Indeed every class is supported on $p,q,r,t,s$ by the valuation test, including exclusion of a factor 3. The elements of $U$ satisfy all local conditions by (5), inertness, and $m=t$ modulo cubes at 3. Subtract a multiple of $m$ from any Selmer vector to eliminate its $s$-valuation. At $s$ the remaining unit must be a cube, so by (5) its $r$-exponent vanishes as well.

The dual $\psi$-Selmer group is zero. Apply the Greenberg–Wiles ratio (KS (4.6)–(4.7)) to $\phi$ with kernel $M$. The global factor is $1/3$. The four inert bad primes $p,q,r,t$ each give $3/1$. The split prime $s$ gives $3/3$. At 3 the unit line gives $3/1$. Good primes, including 2, and the real place give 1. Thus the ratio is $3^4$, equal to the size of $S_m$.

In the ratio above the local image at 2 is trivial by the valuation exclusion and the fact that all 2-adic units are cubes.

Write $\Delta=C_n-C_{n'}$ on $U$. Formula (3) applies to all three pairs in its basis by (5) and inertness. We have $\Delta(p,q)=0$ by (4) and the assumption. For $u=p,q$, the same calculation gives
$$
2\Delta(u,t)=c\operatorname{inv}_r(a_r\cup g_{ut})
=c\sum_{w\mid3t}\operatorname{inv}_w(a_t\cup g_{ru}).
\tag{7}
$$
To prove the second equality, apply global reciprocity to the 2-cocycle
$$
g_{ru}\cup a_t + a_r\cup g_{ut}
$$
over $K$. Its differential is zero by the cochain product rule. Outside $3rut$ the cocycle is unramified. At every place above these primes at most one of the three Kummer characters is nonzero. In each potentially nonvanishing term the cochain paired with that character is then a local character. Interchange the two factors of the first cup product using anticommutativity in local cohomology wherever $a_t\ne0$. This yields (7).

## Two choices by Chebotarev

The term above 3 in (7) is fixed by $t\bmod9$ and the previously chosen $g_{rp},g_{rq}$. At the unique place over $t$ it is a fixed nonzero multiple of $g_{ru}(\operatorname{Frob}_{K,t})$. Those two Frobenius values are independently prescribable. Here are the finite-group details for both choices.

Take a finite Galois extension of $\mathbf Q$ through which the characters and cochains in question factor, including the ninth roots of unity. A common such field exists by continuity and compactness. For $h,k\in G_K$, in additive notation,
$$
g_{uv}(hk)=g_{uv}(h)+g_{uv}(k)-a_u(h)a_v(k).
$$
In particular on a commutator $[h,k]$ this value is the negative of the two-by-two determinant of the character values, and all Kummer characters in question vanish there. Independent rational primes give independent classes in $K^\times/K^{\times3}$, by valuations. Hence the simultaneous character map onto the corresponding direct product of copies of $\mathbf F_3$ is surjective. Taking $h,k$ with basis-vector images, a commutator changes an assigned $g_{uv}$ by a unit and all the other distinct unordered pair coordinates by zero. It fixes every abelian extension of $K$.

First take the primes $r,p,q$ and cochains $g_{rp},g_{rq}$. Pick $\sigma\in G_{\mathbf Q}$ acting by the exponent $2$ on ninth roots of unity. Its image acts as conjugation on $K$. For any product $b$ of the above commutators, $g_{ru}(\sigma b\sigma^{-1})=g_{ru}(b)$ since the target is trivial over $\mathbf Q$ and the Kummer cocycles vanish on $b$. Consequently
$$
g_{ru}((b\sigma)^2)=g_{ru}(\sigma^2)+2g_{ru}(b).
$$
By choosing $b$ and using Chebotarev for $b\sigma$ one obtains an inert prime $t\equiv 2\bmod9$ having arbitrary values in (7), with finitely many primes excluded. Its Frobenius over $K$ is the square in this formula. The value is independent of the choice within the conjugacy class because the relevant Kummer characters vanish on the square. Arrange
$$
\Delta(p,t)=0,\qquad \Delta(q,t)=-2 \quad\text{in }\mathbf F_3 .
\tag{8}
$$

Next include $t$ and cochains $g_{pq},g_{pt},g_{qt}$. In $G_K$ choose a Frobenius fixing $\zeta_9$ and the cube roots of $p,q,t$, but not the cube root of $r$. This is possible by independence of those four prime classes and the class of $\zeta_3$ in $K^\times/K^{\times3}$, since $\zeta_9\notin K$. With this abelian specification fixed, commutators independently prescribe all three cochain values just as above. Chebotarev gives a prime $s$ satisfying (5). For every $u,v\in\{p,q,t\}$ with $u\ne v$, the expression (3) for $C_n(u,v)$ outside the two places over $s$ is independent of $s$, since $s$ is a cube at $3,p,q,r,t,2$. At each place above $s$, the summand is a fixed nonzero scalar times $g_{uv}$ on the Frobenius element, since $v_s(n)=1$. The two invariants are equal. Indeed the two local characters $g_{uv}$ are exchanged by conjugation with no correction, because $a_u,a_v$ vanish there, while $a_n$ comes from $\mathbf Q$ and local invariants respect field isomorphisms. The sum gives twice a unit scalar, hence another unit. We may therefore prescribe
$$
C_n(p,q)=0,\qquad C_n(p,t)=1,\qquad C_n(q,t)=-1.
\tag{9}
$$
Equation (8) still holds. We have made no assertion of statistical independence of entire Selmer groups.

## Extracting points

The alternating form (9) on $U$ has radical exactly $\langle pq\rangle$. The corresponding form on $U$ for $n'$ has entries $0,1,1$ in the same order, so has radical $\langle p/q\rangle$. As $m$ is soluble for each $m=n,n'$, equation (6) gives full radicals $\langle n,\alpha\rangle$ and $\langle n',\beta\rangle$.

For $m=n,n'$, by KS (1.4) and §1.3, $\operatorname{Sel}_3(D_m)$ maps onto the radical of $C_m$, with zero kernel since the $\psi$-Selmer group is zero. Thus its dimension is two. Also $D_m(\mathbf Q)[3]$ has dimension exactly one since $D_m[\psi]$ is the constant kernel and the quotient $M$ has no invariants. Therefore
$$
2=1+\operatorname{rank}D_m(\mathbf Q)+\dim_{\mathbf F_3}\Sha(D_m)[3].
$$
Assuming finiteness of $\Sha(D_m)[3^\infty]$, its 3-torsion dimension is even by the perfect alternating Cassels–Tate pairing. It follows that the 3-Selmer group of $D_m$ comes entirely from rational points. Its image in $S_m$ is therefore represented by soluble torsors. In particular both curves in (2) have rational points, giving $X(\mathbf Q)\ne\varnothing$.

## Audit targets

1. Check the cochain realization of (3) against the exact isogeny sequence and pairing conventions in KS. This is the central new use of their argument. Any common nonzero scalar is harmless, but a twist-dependent identification would have to be excluded.
2. Check that the two Frobenius prescriptions remain independent with the required cyclotomic conditions, and that (7) includes the full correction above 3.
3. Check whether this family has already been handled in more recent work. No priority claim is intended.

This argument only addresses the displayed diagonal family. Even a full treatment of diagonal surfaces would leave the general smooth cubic surface problem.
