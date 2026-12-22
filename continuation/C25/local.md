# C25. A locally soluble simultaneous zero in the original sign choice

22 December 2026. We give a model where the simultaneous zero in [second.md](second.md) (72) persists with full rotations, a trivial Brauer obstruction, and **arbitrary** cyclic cubic parameter on the remaining rotation. It tests that specific choice of sign. As C12 observed, its imaginary quadratic field is different from $\mathbf Q(\zeta)$, so changing the preliminary field as in §4 bypasses this particular obstruction to the height-three step. No failure of solubility or of a height-three lift follows from this example.

## 1. Ordered inputs and the zero

In [C12/exceptions.md](../C12/exceptions.md) (80)–(81) take
$$
 s=-38/43,\qquad h=-35/43,\qquad n=56/129,\qquad
                  \Delta=-5300/5547 .
$$
The labels $x,y,u,v$ give
$$
 r_0=676264631/188648200,\qquad
 p=-4448517920405000/461838967679468421,\qquad
 d=-1/(27p)=17105146951091423/4448517920405000 .
$$
Here $x+y=r_0,u+v=r_0-1,xy=uv=d$. The imaginary quadratic field $F=\mathbf Q(\sqrt\Delta)$ differs from $\mathbf Q(\zeta)$. The two negative-case inputs of [descent.md](descent.md) (75) vanish already over $F(\zeta)$. In fact
$$
 R+R^{-1}=962940602/27270901
              =(1079/301)^3-3(1079/301),
 \qquad M\ \sim_{\mathbf Q^\times}\ 14977+4950\zeta=(25+3\zeta)^3 .
$$
Use (77) there for the first and the ratio $\overline M/M$ for the second. In particular no relation on $\psi$ is needed. At the two split primes 163 and 229 the residues of $(x,y,u,v)$ can be taken as $(134,57,20,7)$ and $(20,5,173,80)$ respectively. The first-digit readings $(b,\gamma)$ of (79) of C12/exceptions.md are $(2,0)$ and $(0,1)$ in the orientation of second.md §4. Thus they are independent. The broader search [trace_fast.py](trace_fast.py) and [log](trace_fast.txt) use the projective height bound 110 with $|h|<1$, away from the specified degenerate loci, and gave four parameter triples including this one. The search is not used for the verification.

## 2. An everywhere locally soluble surface

For a cyclic cubic field $D/\mathbf Q$ take the norm form of [C17/result.md](../C17/result.md) §4
$$
 X_D:\ N_D(U)+p z^3+z\ell^2+r_0\ell^3=0,\qquad
                        \ell=-\operatorname{Tr}_D(U)/3.
$$
Put $H(Y)=pY^3+Y+r_0$, $G=H-1$, and $J_0=H+\operatorname{disc}(H)/(27p^2)$. The discriminants of $H$ and $G$ are respectively $-27p^2(r_0^2-4d)$ and $-27p^2((r_0-1)^2-4d)$. They are nonzero, which proves smoothness by the split-coordinate calculation of [C17/picard.md](../C17/picard.md), Statement. In fact $p,d,r_0^2-4d,(r_0-1)^2-4d$ are units and $r_0$ integral outside
$$
                         S=\{2,3,5,7,13,23,37,43,53\}.
$$
The reduction is smooth outside $S$ whenever $D$ is unramified, by the same split-coordinate calculation over the algebraic closure of the residue field.

Take $D$ to be the unique cubic subfield of $\mathbf Q(\zeta_l)$ for $l=3170887$, a prime congruent to one mod three. Every $q\in S$ satisfies $q^{(l-1)/3}=1\bmod l$, so $D$ splits there by the cyclotomic Frobenius law. In the split algebra $U=(1,-1,0)$, $z=0$ gives a point. This works also over the real numbers since $D$ is totally real. At $l$, the residues of $p,r_0$ are $2435501,963621$. The polynomial $G$ has the residue root $1970660$ with derivative $1165044\ne0$. Hensel lifting gives a root $y$ in $\mathbf Q_l$, hence the point $U=1,z=-y$ regardless of ramification in $D$. At every remaining finite prime smooth reduction gives a point, by Chevalley–Warning for a cubic in four variables followed by Hensel. The extra independent rotation $\psi$ is ensured by the ramification of $D$ at $l$, away from the fixed data of the other two rotations. Equivalently see the field argument in §3.

This yields infinitely many cyclic cubic fields with the same conclusions. Choose any sufficiently large prime $l$ split completely in the compositum of $\mathbf Q(\zeta,\sqrt[3]q:q\in S)$, the splitting field of $G$, and the fixed fields for $H,J_0$. Then the same arguments apply. Such primes exist by Chebotarev. The specific prime above uses a direct check of the required conditions, without requiring all this additional splitting.

## 3. The Brauer group in this example

We give the lattice computation to distinguish local solubility from the Brauer–Manin input. Use the incidence marking of C17/result.md §§4,9 and the root model of paper/definitepair.tex, Lemma definitepair:model. The line action comes from the three triples of $D,H,J_0$. The last two have independent cubic rotations. At 163 the roots of $J_0$ are $73,110,143$ while $H$ has no residue root. At 229 the roots of $H$ are $34,211,213$ while $J_0$ has no residue root. Thus the joint finite permutation group contains a three-cycle in either factor acting trivially on the other. Both cubics have discriminant prime to $l$ because $\operatorname{disc}(J_0)=\operatorname{disc}(H)\operatorname{disc}(G)/(-27p^2)$ by substitution. The cyclic $D$ is disjoint from their joint splitting field since it is ramified at $l$. The full rotation subgroup $V=\mathbf F_3^3$ is therefore normal in the line group, whose action on the three individual rotation directions $d',h',j'$ of C17 is by the permutation signs $\delta_D,\delta_H,\delta_J$ respectively. In the standard rotation coordinates they are $(1,1,0),(1,-1,0),(0,0,1)$. The sign $\delta_D$ is trivial, while $\delta_H$ is nontrivial since $r_0^2-4d$ has squareclass $\Delta$ and $F\ne\mathbf Q(\zeta)$. Hence a Galois element interchanges the first two standard rotation axes and fixes the third as a line.

Let $R$ be the orthogonal complement of the anticanonical class in $\operatorname{Pic}\overline X$. In the root notation of paper/definitepair.tex,
$$
 R=\mathcal O_d^3+\mathbf Z(1,1,1)/\lambda_d,\qquad
 \Lambda=R^\vee=\{a\in\lambda_d^{-1}\mathcal O_d^3:
                                              \sum a_i\in\mathcal O_d\}.
$$
The rational representation on $R$ has zero invariants under $V$. Thus
$$
 H^1(V,R)=((R\otimes\mathbf Q)/R)^V=\lambda_d^{-1}\mathcal O_d^3/R .
$$
Indeed the three independent rotations force $(\zeta_d-1)a_i\in\mathcal O_d$ separately, since the individual coordinate line meets $R$ in $\mathcal O_d$. The degree sequence $0\to R\to\operatorname{Pic}\overline X\to\mathbf Z\to0$ sends one to the class of a line projection, generating $\Lambda/R$ in this group. Consequently
$$
                 H^1(V,\operatorname{Pic}\overline X)
                           =\lambda_d^{-1}\mathcal O_d^3/\Lambda
                           \simeq\mathbf F_3 .
$$
Its coordinate is the sum of the three numerator residues. A normalizer permutes the three rational coordinate planes, as they are the three distinct simple constituents of $R\otimes\mathbf Q$ for $V$. On each such plane it preserves the corresponding Eisenstein lattice, and hence acts on the quotient of the inverse-different lattice by the integral one with some sign. These three signs agree since the diagonal residue line defining $R$ is preserved. Call their common value $s_0$. On the sum-zero residue plane modulo the diagonal, the permutation has its ordinary permutation sign. The action on that quotient $\Lambda/R$ must be trivial because every line projection belongs to its same nonzero class. Thus $s_0$ equals the permutation sign. The interchange found above acts by $-1$ on $H^1(V,\operatorname{Pic}\overline X)$.

The $V$-invariants in the Picard lattice form a trivial rank-one module spanned by the anticanonical class. Inflation–restriction now gives zero first Galois cohomology of the Picard group. The geometric Brauer group vanishes by geometric rationality, so the Hochschild–Serre injection gives only constant Brauer classes. In particular the adelic points in §2 have no Brauer–Manin obstruction.

## 4. Scope of the sign change

The paired zero in §1 concerns the original sign obtained from actual complex conjugation. C12 observed that for $F\ne\mathbf Q(\zeta)$ we may instead work over the preliminary quadratic field $F$ with positive field $F(\zeta)$. The involution now fixes all four ordered roots and changes only the primitive cube root. Accordingly $b,\gamma$ are both negative and the cyclic $\psi$ remains positive. Thus $\epsilon=\delta=-1$, so at height three there is **no negative commuting test** by commutator.md §6. The preliminary extension has degree prime to three and the finite sign comparisons do not require real places. This example therefore explains why it matters to allow this freedom of field choice. It supplies no claim of a rational point or of the final primary radical bound.

The exact numerical checks in [local_family.py](local_family.py) are recorded in [local_family.txt](local_family.txt).
