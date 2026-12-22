# A support restriction on producing the elliptic points together

This observation concerns a possible replacement for the parity step in [R](rank-input.tex), Sections 2–3. It rules out a direct construction on one variable with the support of the ordered cubic of V10. It does not obstruct the arithmetic specializations of A or prove ordinary rank parity.

Let $K$ be a number field containing $\zeta_3$. Let $D,\Theta\in K^\times$ have independent cube classes, and set $L=K(\sqrt[3]D,\sqrt[3]\Theta)$. Write $P=K(t_1,\ldots,t_m)$ and $E(U):Y(Y+U)=X^3$. Use additive notation for cube classes. A first reading on $E(U)$ is the class of $Y$ away from its zero and pole, with the usual three exceptional readings $0,[U],-[U]$ at the fixed points of the deck action. Readings up to reversing the point give the same conditions.

**Claim.** Suppose $T\in P^\times$. Over a finite extension $P'/P$ of degree prime to three, suppose there is a class $s$ such that

* $[D]$ and $s$ occur as first readings on $E(T)$,
* $s-[\Theta]$ occurs as a first reading on $E(T/D)$.

Then every prime divisor $v$ in affine or projective parameter space with $3\nmid v(T)$ has residue field containing $L$ over $K$. Every such irreducible divisor has degree divisible by nine. In particular for some $c\in K^\times$ and $H\in L(t_1,\ldots,t_m)^\times$ one has
$$
                T\equiv c\,N_{L(t_1,\ldots,t_m)/P}H
                          \pmod{P^{\times3}}.
$$
If $s=[S]$ for a constant $S\in K^\times$ independent of $D,\Theta$ modulo cubes, replace $L$ by $L(\sqrt[3]S)$ and nine by 27. These conclusions hold even when the readings are required only locally at these divisors upstairs, with the same $s$ on the two curves at each such place.

**Proof.** Choose $w$ over $v$ with both ramification and residue degrees prime to three. At least one such $w$ exists by the fundamental identity for valuations in the finite separable extension. Work in the completion at $w$, with residue characteristic zero. If $3\nmid w(U)$ all the first readings on $E(U)$ belong to $\langle[U]\rangle$. Indeed if $w(Y)<w(U)$ then $Y+U$ and $Y$ have the same class and $2[Y]=0$. If $w(Y)>w(U)$ then $[Y]=-[U]$. In case of equality, $w(Y+U)>w(U)$ since otherwise $3$ would divide $2w(U)$. Hence $[Y]=[U]$. In all cases a principal unit is a cube by Hensel's lemma. The three exceptional readings obey the assertion too.

For $U=T$, the constant $[D]$ lies in this line and has valuation zero. Valuation modulo three injects on the line, so $D$ is a cube locally. Consequently the two lines for $T$ and $T/D$ agree. The difference of the two other readings gives $[\Theta]$ in that same line. The constant argument gives $\Theta$ a cube, and also $S$ when applicable. Taking residues and then norms from the residue field of $w$ to that of $v$ preserves the cube conclusion because the residue degree is prime to three.

For the degree assertion let $f$ be a defining irreducible polynomial of a divisor on an affine chart. Its function field contains $L$. After extension of constants to $L$ the function field splits into $[L:K]$ copies, permuted transitively by the Galois group. Thus $f$ is a scalar times the product of a free orbit of $[L:K]$ conjugate irreducible polynomials of equal degree. The same argument on a projective chart gives the homogeneous degree assertion. In particular the hyperplane at infinity is excluded. Applying this factorization in the unique factorization domain $K[t_1,\ldots,t_m]$ to every relevant factor of $T$ proves the displayed norm congruence. The prime-to-three extension was only used to deduce local triviality in the original residue fields.

**Consequences in one variable.** For a nonconstant geometric cube class of $T$, the smooth cover $u^3=T$ of the projective line has $r\ge9$ geometric branch points and genus $r-2\ge7$ by Riemann–Hurwitz. The fixed independent $s$ version gives $r\ge27$ and genus at least 25. In particular even adding a second distinct irreducible cubic to the ordered construction cannot supply these three readings over a rational parameter field. A single irreducible factor of degree nine can only occur with its root field exactly $L$.

**Why this matters here.** On the non-elementary profiles of R3, after the sign extension the odd and additive readings are cube classes. The two fixed characters $d,\theta$ correspond to constants with opposite signs under the quadratic involution and are independent when both are nonzero. The ordered point supplies $d$. The other desired readings are $s$ and $s-\theta$, including $s=0$ for the fixed profiles. The argument applies directly to a proposed function-field construction of those readings. It leaves open forcing them on selected number-field fibers, or bypassing the individual elliptic points altogether. The restriction differs from [the earlier two-point observation](twonorm-obstruction.md), which asks for $d$ on both curves.
