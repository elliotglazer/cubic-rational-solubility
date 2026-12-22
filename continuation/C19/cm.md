# A fixed-support converse in CM line fields

This addresses the gap between arbitrary slow growth and boundedness in [slow.md](slow.md). The base field here is $\mathbf Q$. Let $X$ be a smooth cubic surface, $B$ its Galois line field, $U$ the complement of the lines and $z:U\to T$ the normalized rank-twenty unit evaluation.

**Theorem.** Suppose $B$ is CM, equivalently its complex conjugation $c\ne1$ is central. Let $P_v\in U(\mathbf Q_v)$ be one tuple. Suppose for every $m$ in a cofinal divisibility sequence there is a $t_m\in T(\mathbf Q)$ with
$$
                   z(P_v)/t_m\in T(\mathbf Q_v)^m\quad\text{for all }v .
$$
Assume the counts $s_m$ in [slow.md](slow.md), §1, stay bounded. Then $X(\mathbf Q)\ne\varnothing$. No prior compatibility of the $t_m$ is needed. Neither the finite result with varying tuples nor arbitrarily slow divergence for a single tuple implies this boundedness. The theorem also holds for split lines over $\mathbf Q$, where the surface already has rational points.

The geometric ingredient is that the ratios of conjugate tritangent planes cut a finite fibre, unless a rational Eckardt point is already present. Separately §5 gives a local measure-zero obstruction to boundedness for every non-totally-real line field and for many totally real ones.

## 1. Rigid ratios

The raw valuations of the tuple have finite support. In fact any finite set of places with nonzero valuations is detected simultaneously by a sufficiently divisible modulus, so its size outside the fixed bad set is at most the uniform bound. Fix $H=[B:\mathbf Q]h(B)$. For each positive integer $d$ choose a sequence member divisible by $dH$. The differences of the global and local valuations divided by $dH$ lie in the actual local valuation images and have finite support. By [twenty.md](twenty.md), §6, $H$ times that tuple is the valuation of a global torus point. Dividing the chosen $t_m$ by its $d$-th power gives $u_d\in T(\mathbf Q)$ agreeing with $z(P_v)$ modulo $d$-th powers at every place, with **exact** valuations at every finite place.

For a tritangent plane $P$, write $d_P$ for the sum of its three line divisors. For each moved plane choose a defining form $\ell_P$ over $B$, with $\ell_{cP}=c(\ell_P)$. Put $n_P=d_P-d_{cP}\in N=X^*(T)$. The ratio
$$
                  \ell_P/\ell_{cP}=a_P z(n_P)
$$
on $U$ has constant $a_P\in B^\times$, by the definition of normalized units. The numbers $(u_d/u_1)(n_P)$ are ordinary units of $B$, with complex conjugates their inverses since $c n_P=-n_P$. Centrality makes this true under every embedding. They are roots of unity. Indeed their powers have bounded integral characteristic polynomial coefficients, hence take only finitely many values.

Taking $d=j!$ and a subsequence, all the finitely many $u_d(n_P)$ are fixed simultaneously, equal to $u(n_P)$ for a single $u\in T(\mathbf Q)$ from this subsequence. In every finite completion $B_w$, the intersection of the $j!$-power subgroups along this subsequence is trivial. This follows first on valuations, then on every finite unit quotient. Consequently the following equations hold at every finite local point, in every embedding:
$$
                     \ell_P-a_P u(n_P)\ell_{cP}=0
                                  \qquad(P\ne cP).                       \tag{1}
$$
Their common linear subspace $Y\subset\mathbf P^3$ is defined over $\mathbf Q$. Indeed the ratios and their target values transform by the same plane scalars under the Galois action and $c$ is central. Equivalently one can intersect all the conjugate linear systems, since every $\mathbf Q_v$-point above satisfies them all.

## 2. The finite geometric verification

For a fixed line call it active if some tritangent plane through it is moved by $c$. [cm_check.py](cm_check.py), using the order-128 Sylow certificate of [twenty.md](twenty.md), §4, checks every nonidentity involution in that subgroup. Every involution can be relabelled into it. The counts are
$$
\begin{array}{c|c|c|c|c}
 \text{fixed lines}&\text{fixed planes}&\text{active lines}&
 \text{skew active pairs}&\text{count}\\ \hline
 15&15&15&60&4\\
 7&5&6&12&22\\
 3&7&3&0&12\\
 3&13&0&0&5
\end{array}
$$
In the last two rows the fixed lines form a tritangent plane $\Pi$. Since $c$ is central, their set is Galois-stable. If concurrent, their common point is a rational Eckardt point and the theorem follows. Otherwise they form a triangle.

Every equation in (1) is a plane containing the axis $P\cap cP$. For every active line this gives a plane containing that line. In the first two rows no single plane contains two skew active lines. In the third row the only plane containing all three is $\Pi$, impossible because $Y$ contains local points of $U$ and $X\cap\Pi$ consists of the three removed lines. Thus the linear system has rank at least two in all these cases.

In the fourth row every moving line $L$ meets $cL$. Its tritangent plane with $cL$ contains one of the fixed lines. The four other planes through $L$ are all moved. These assertions and the pairing of the two moving lines in each of the twelve planes are checked in [cm_check.py](cm_check.py). If (1) had rank one, let $J$ be the common plane defined by those equations. For every moved tritangent $P$, the restrictions of $\ell_P$ and $\ell_{cP}$ to $J$ are nonzero and proportional. For two different moved planes through $L$, intersecting their restrictions gives
$$
                               J\cap L=J\cap cL .
$$
Neither line is contained in $J$, as otherwise they would coincide. Thus $J$ contains $L\cap cL$ for every moving pair. These twelve points are the nodes of the residual conics in the twelve planes through the fixed triangle other than $\Pi$.

## 3. Twelve nodes cannot lie in a plane

Work over the algebraic closure. Write $\Pi=\{w=0\}$ and make the triangle the three coordinate lines in this plane. Translating $x,y,z$ by multiples of $w$ removes the mixed $wxy,wyz,wzx$ terms. The equation becomes
$$
       xyz+w(Ax^2+By^2+Cz^2)+w^2(Dx+Ey+Fz)+Gw^3=0
$$
with $ABC\ne0$ by smoothness at the triangle's vertices. Here $B$ in the equation denotes a scalar. In $x=\lambda w$ the residual conic has equation
$$
       B y^2+\lambda yz+C z^2+Eyw+Fzw+(A\lambda^2+D\lambda+G)w^2=0.
$$
There are four distinct finite parameters at which this is the indicated pair of lines. At each node the first two partial derivatives vanish. If $J$ has equation $r x+s y+t z+u w=0$, it follows that
$$
        (r\lambda+u)(4BC-\lambda^2)
            +s(\lambda F-2CE)+t(\lambda E-2BF)=0 .                    \tag{2}
$$
To include nodes at infinity, let $M$ be the symmetric three-by-three derivative matrix of this conic in $y,z,w$. It has rank two, with kernel the node. The last column of $\operatorname{adj} M$ is
$(\lambda F-2CE,\lambda E-2BF,4BC-\lambda^2)^t$.
It is either zero or a multiple of the kernel vector, so (2) always holds. This avoids dividing by $4BC-\lambda^2$.

The polynomial in (2) has degree at most three and four distinct roots. Its cubic and quadratic coefficients give $r=u=0$. Applying the same argument to the two other pencils gives $s=t=0$, a contradiction. This proves rank at least two also in the fourth row.

## 4. Recovering a rational point

The rational linear subspace $Y$ is thus a point or a line, since it contains local points. A rational point subspace is itself a point of $X$. A line contained in $X$ would be one of the excluded lines, so in the remaining case $X\cap Y$ has degree three and points over every finite completion. If it lacked a rational point it would be a single irreducible cubic orbit. Its Galois group contains a three-cycle, and Chebotarev gives a finite place with no local point. This contradiction proves the assertion.

The proof produces a rational point from the rigid linear system. It gives no uniform bound on which primes can occur in the initial finite support, and hence no general decision procedure.

## 5. A measure-zero obstruction without the CM assumption

Let $G=\operatorname{Gal}(B/\mathbf Q)$ and let $c$ be any complex conjugation, possibly trivial. Define
$$
       r=\dim_{\mathbf Q}\Lambda_{\mathbf Q}^{c}
              -\dim_{\mathbf Q}\Lambda_{\mathbf Q}^{G}.
$$
If $r<20$, at every rational prime $p$ the $P_p\in U(\mathbf Q_p)$ occurring in fixed-support tuples as in the theorem form a subset of measure zero in local surface coordinates. This includes every non-totally-real line field and every field with a nonzero fixed vector in $\Lambda_{\mathbf Q}$.

Indeed after the exact valuation adjustment of §1 all quotients $u_d/u_1$ lie in the subgroup $\Gamma\subset T(\mathbf Q)$ of points integral at all finite places. Its rank is $r$. To see this, it is $(\mathcal O_B^\times\otimes\Lambda)^G$, and the logarithmic unit theorem identifies its real representation before taking invariants with the tensor of $\Lambda_{\mathbf R}$ and the augmentation subspace of the permutation module on the archimedean places, whose stabilizer is $\langle c\rangle$. Taking invariants gives the formula. Nonidentity $c$ acts nontrivially on $\Lambda$, for its minus part on the line permutation module has dimension at least six by §2, whereas its minus part on the Picard lattice has dimension at most six. In the borderline fixed-fifteen case one can see strictness without classifying the Picard involution. Two fixed skew lines and the canonical class are independent, so that the Picard minus part has dimension at most four.

The $j!$-power agreements and fixed valuations imply that $z(P_p)$ lies in a translate by $u_1\in T(\mathbf Q)$ of the compact local closure of $\Gamma$. Indeed the unit errors tend to one in every finite quotient. On a sufficiently small $p$-adic logarithm chart that closure is contained in a translate of a linear subspace of dimension at most $r$, by finite generation. A nonzero invariant differential annihilating the subspace pulls back to a **nonzero** rational differential on $X_{\mathbf Q_p}$. Over a splitting field the pullback is a linear combination of $du_n/u_n$, with residue vector given by the inclusion $N\hookrightarrow\mathbf Z^{\mathcal L}$, which remains injective after extending scalars. Thus the corresponding analytic linear logarithm cannot be constant on any open surface disc. Its zero level on each disc has measure zero, by the one-variable isolated-zero property and induction using Fubini. Countably many chart translates and rational $u_1$ suffice.

In particular, on these surfaces one can prescribe a local point in any given Brauer-compatible neighbourhood so that **every** compatible unit system extending it has $s_m$ unbounded on a cofinal divisibility tower, while [slow.md](slow.md) still gives growth below any specified divergent function. This is a statement about prescribed local data and does not rule out rational points elsewhere.
