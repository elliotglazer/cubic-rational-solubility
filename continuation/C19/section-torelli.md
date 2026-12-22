# An obstruction by polarized inertia and the curve automorphisms

Let $K/k$ be a quadratic extension of number fields, $F=K(\zeta)$ with $\zeta=\zeta_3$, and let $\tau$ extend the ordering involution to $F$ fixing $\zeta$. Given $T\in k(t)^\times$ with nonconstant cube class, let $n_+,n_-$ count the geometric branch points of orders $1,-1\bmod3$, respectively. This includes infinity when branched there. Put $E_a:y(y+a)=x^3$. The branch orbits may have **arbitrary degrees**.

* If $b\in K^\times$, $b/\bar b$ noncube, and $E_{bT}$ has a nontorsion section over $F(t)$, then $n_++n_-\ge6$.
* Suppose in addition that $E_{cT}$ has a nontorsion section over $F(t)$, where $c\in k^\times$. Suppose a place of $F$ has completion $\mathbf Q_p$ with $p>43$ and
$$
                       v(b)=v(c)\ne v(\bar b)\pmod3.              \tag{1}
$$
Then
$$
                            2n_++n_-\ge15.                       \tag{2}
$$
In particular at least eight geometric branches are needed.

For the rational denominator construction take $b=qP,\ c=1/q$. At a split active prime with $\psi=\alpha$, the three valuations in (1) are $-v(q),-v(q),0\bmod3$. Thus the second bound applies as soon as there is such a prime above the indicated size. [An independent proof](six-arbitrary.md) for six branches works already at $p>7$ and avoids Torelli.

## 1. The covering curve and Torelli

Put $n=n_++n_-$ and let $C$ be the smooth projective model of $w^3=T(t)$, with deck action $\delta:w\mapsto\zeta w$. The genus is $n-2$. We use the nonconstant maps $f_i:C\to E_{a_i}$ given by $(x/w^2,y/w^3)$ for the sections, with constants $a_1=b,a_2=\bar b$ and, when present, $a_3=c$. Choose the first two maps conjugate. Denote their number by $r=2$ or $3$. The constants have pairwise distinct cube classes, using (1) when $r=3$. As in [six-branches.md](six-branches.md) §§1 and 3, there are orthogonal symmetric rational projectors $e_i=f_i^* f_{i,*}/\deg f_i$ with elliptic images $L_i$ up to isogeny. They respect $\mathcal O=\mathbf Z[\zeta]$, acting via the deck transformation on divisors. Each elliptic image is isogenous over $F$, compatibly with this action, to $E_{a_i}$ with the forward action $(x,y)\mapsto(\zeta x,y)$. The complementary abelian subvariety $B$ is the image of an integral multiple of $1-\sum e_i$, of dimension $d=n-2-r$.

The dimension of the $\zeta$-differentials is
$$
                          m=(2n_++n_-)/3-1.                    \tag{3}
$$
Indeed use a polynomial model with simple and double roots, infinity unbranched, and the forms $f(t)\,dt/w^2$ as in [six-arbitrary.md](six-arbitrary.md) §1. The independent elliptic differentials give $m\ge r$. When equality holds, the deck action on $B$ has entirely inverse differential. Also a lift of $\tau$ preserves $B$ and, if present, $e_3$: the conjugate third elliptic image has zero projection to the first two by the distinct cubic twists and to $B$ by the differential action. It therefore equals the third image.

We will use [Serre's appendix to Lauter, theorems 1 and 2](https://arxiv.org/pdf/math/0104247#page=11) in the algebraically closed case. The automorphisms of the principally polarized Jacobian are induced by curve automorphisms up to a sign, and the sign is unnecessary in the hyperelliptic case. The action of the curve automorphism group on the Jacobian is faithful. Consequently a polarized automorphism of order three is induced by a unique curve automorphism of that order. In fact the quotient by the curve automorphism group has order at most two. The curve has genus at least two since $r\ge2$.

An automorphism commuting with $\delta$ descends to $\mathbf P^1$, with kernel exactly the deck group. Finite subgroups of $\mathrm{PGL}_2(\mathbf C)$ have cyclic Sylow three-subgroups. Indeed a nontrivial central element of order three in a three-subgroup fixes exactly two points. The subgroup preserves each, so is contained in a torus and is cyclic. In particular a subgroup of $\mathrm{PGL}_2(\mathbf C)$ of finite order cannot have a quotient $(\mathbf Z/3)^2$.

## 2. Two sections and five branches

Assume $n\le5$. Then (3) and $m\ge2$ force $n_+=4,n_-=1$, $m=2$, $d=1$. Choose $g\in G_F$ distinguishing the cubic twist characters on $L_1,L_2$. On each component of each rational Tate module the ratio of the two scalar actions is a fixed nontrivial cube root of unity, independent of the prime. This follows from the identifications after adjoining the cube roots of the constants, since the common reference curve has its endomorphisms over $F$.

For a lift $\widetilde\tau$ the commutator $\widetilde\tau g\widetilde\tau^{-1}g^{-1}$ acts on the three lines by $(\zeta,\zeta^{-1},1)$, after inversion if necessary. The lift exchanges the first two, preserves the last, and acts $\mathcal O$-linearly, so the last scalar cancels. Hence this diagonal rational endomorphism of the Jacobian is integral on every Tate lattice. It is an actual endomorphism: after clearing the denominator by $N$, the resulting integral endomorphism kills the full $N$-torsion, so descends through multiplication by $N$. The operator has order three and preserves the principal polarization by orthogonality and the norm-one scalars.

By §1 we obtain a nondeck automorphism of $C$ of order three commuting with $\delta$. Its induced order-three automorphism of $\mathbf P^1$ fixes no branch point. Indeed a fixed branch would have a unique preimage, and the multiplier on the base would be the cube of the multiplier on the cover, hence one. A nonidentity order-three projective transformation has nonidentity multiplier at either fixed point. Thus the branches occur in triples, contradicting $n=5$.

## 3. Three sections exhaust the forward space only if (2) fails

Suppose (2) fails, so $m=3$ and $d=n-5\le7$. Write $E_0$ for the reference curve with constant parameter one. There is an isomorphism of abelian varieties over $\bar F$
$$
                              B\simeq E_0^d
$$
with the **inverse** $\mathcal O$-action on the right. To see this first use the complex torus. The action on its vector space is by the inverse embedding, and the period lattice is free of rank $d$ over the Eisenstein integers. A basis of the period lattice over this ring is a complex basis of the vector space because the lattice spans it. The resulting complex analytic isomorphism is algebraic, and exists over $\bar F$ by invariance of homomorphisms of abelian varieties under algebraically closed field extension. Equivalently, descend the isomorphism and its inverse to a finitely generated $\bar F$-algebra and specialize to a closed point where their identities and equivariance still hold.

The descent matrices in this presentation define a finite representation $M:G_F\to\mathrm{GL}_d(\mathcal O)$, since the isomorphism is over a finite extension and all reference endomorphisms are defined over $F$. They preserve the polarization pulled back from the inclusion of $B$ in the Jacobian. Indeed that polarization on the reference power is represented, relative to the product polarization, by a matrix of reference endomorphisms, hence is defined over $F$. We use the convention in which the Tate action on this summand is the inverse-orientation reference character times $M(g)$ on each component. On the other three summands it is the forward reference character times the respective cubic character.

Let $t_p$ be an inertia element whose tame image is a topological generator. The reference curve has good reduction at $p$. At every $\ell\ne p$, the action of $t_p$ on the rational Tate module is therefore the same geometric rational endomorphism
$$
                      R=(r_1,r_2,r_3,M(t_p)),\qquad
                      r_1=r_3\ne r_2,\quad r_i\in\mu_3.         \tag{4}
$$
The equality and inequality come from (1) by tame Kummer theory. The operator is written in the rational product decomposition; on the complement the matrix is transported by the chosen isomorphism. It preserves the polarization and is integral at every $\ell\ne p$ since it is the actual inertia action there. Its order is finite.

## 4. Integrality at $p$

Here $p\equiv1\bmod3$, so the two $\mathcal O$-components are defined over $\mathbf Q_p$. The inertia characters on the reference curve are trivial and cyclotomic, in some order. Indeed one prime factor of $p$ in the Eisenstein integers acts with unit differential on the good model, giving étale power kernels. The determinant is cyclotomic. Thus on a single component the two reference characters $\rho_+,\rho_-$, in the forward and inverse orientations, have ratio at $t_p$ of residual order $p-1$.

The characteristic polynomials of the actual $p$-adic operator at $t_p$ on the forward and inverse summands are coprime modulo $p$. Otherwise an eigenvalue $\beta$ of the finite matrix $M(t_p)$ (or its conjugate in the chosen component) would have
$$
                  \beta/r_i\equiv\rho_+(t_p)/\rho_-(t_p)
                                               \pmod{\mathfrak P}
$$
for some prime above $p$. The left side is a root of unity of order $N$ with $\varphi(N)\le 2d\le14$, since the cubic factor belongs to $\mathbf Q(\zeta)$ and the matrix has size $d$ over that field. The order of its reduction divides $N$. But $\varphi(N)\ge\sqrt{N/2}$, by the elementary prime-power formula, so $N\le392$. Checking this finite range with the prime-power formula gives exactly $1,\ldots,16,18,20,21,22,24,26,28,30,36,42$ with $\varphi(N)\le14$. Thus $N\le42<p-1$, as required.

Coprimality gives an integral projection onto the combined forward summand by applying Bézout polynomials to the actual inertia operator on the Tate lattice. On the two resulting integral summands the operator $R$ differs from the actual inertia operator only by the respective reference unit scalars. Thus it is integral also at $p$.

## 5. Two independent characters on the group of the base

As in §2, $R$ is an integral automorphism, preserving the principal polarization. If needed replace $R$ by a power of order a power of three, raising to the prime-to-three part of its order. This retains (4), since the exponent is prime to three. By the Torelli assertion in §1 it acts on the curve. The same holds for its conjugate by $\widetilde\tau$. Both commute with $\delta$. Form the finite subgroup of the curve automorphism group generated by these two automorphisms and $\delta$.

On the first three rational elliptic lines all three generators act by cubic scalars. Dividing the first scalar and second scalar separately by the third defines a homomorphism of this group to $\mu_3^2$. It kills the deck group. It is onto: (4) gives $(1,r_2/r_3)$ and the conjugate gives $(r_2/r_3,1)$. Hence the finite group induced on $\mathbf P^1$ has a quotient $(\mathbf Z/3)^2$, contradicting §1. No commutativity of the two operators on $B$ was needed. This proves (2).
