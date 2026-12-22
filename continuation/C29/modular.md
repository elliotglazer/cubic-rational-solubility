# Two elliptic quotients of the label surface

C22 found the binary quartic invariant suggesting the Tate normal form with a point of order five. Below are the explicit birational changes, the order-four symmetry, and a congruence for the parabolic lattice of either individual quotient. The last assertion concerns that lattice. Passing to an integral summand of the original surface requires a separate index calculation.

## 1. The coordinates

Use the equation of mordell.md with $U=u^3,\ S=s^3$. Set
$$
 b=\frac{U-S}{1+S},\qquad c=\frac{US-1}{1+S}.
$$
Then
$$
       U=1+b+c,\qquad S=(1+c)/(1+b),\qquad w^3=bc/U.
$$
This gives the configuration of five projective points
$(p_0,p_1,p_2,p_3,p_4)=(0,b,1+b,U,\infty)$.
The six finite differences are precisely the cubes of the coordinates
$x,1,y,R,V,u$ of alpha-unit.md and fermat-obstruction.md on their combined cover, with $x^3=b,y^3=c,R^3=1+b,V^3=1+c$.
In particular permutations of the four finite points act on that cover, since signs are cubes. The extra boundary $U=\pm1,\ S=\pm1$ is exactly the three possible parallelogram equations $p_i+p_j=p_k+p_l$.

Put $A=sw,\ a=A^3,\ q=-1/a$. Forgetting $u$ but keeping $U$ and replacing $s,w$ by $S,A$ gives the quotient
$$
       a=\frac{S(U-S)(US-1)}{U(1+S)^2},
   \qquad
       a+S=\frac{S^2(U+1)^2}{U(1+S)^2}.                      \tag{1}
$$
The first is a ratio of products of differences with positive edges $01,13,32,24,40$ and negative edges their complement, with the usual limit at infinity. Equivalently $a=bc(1+c)/((1+b)U)$. The positive edges form a pentagon, explaining the order-five symmetry.

Over the generic $a$, the equation (1) is the elliptic curve
$$
       E_q:\quad Y^2+(1-q)XY-qY=X^3-qX^2.                     \tag{2}
$$
Explicitly, write $N=Y-qX,\ D=-Y-X+q$. The mutually inverse changes on dense opens are
$$
 \boxed{
 \begin{gathered}
   S=-a(X-q)/X=-a-1/X,\quad U=N/D,\\
   X=-1/(S+a),\qquad Y=\frac{U(q-X)+qX}{1+U}.
 \end{gathered}}                                               \tag{3}
$$
Indeed (2) is $ND=-X(X-q)^2$, and $N+D=X(1+S)/a$. These two identities turn (1) into $a+S=-1/X$, and conversely. Replacing $s$ by $1/s$ fixes $U,w$ and exchanges $b,c$. This gives the other quotient, with $A'=w/s,\ q'=-1/(A')^3,\ S'=1/S$.

The point $P=(0,0)$ has $2P=(q,q^2)$, $-P=(0,q)$, $-2P=(q,0)$. The line $Y=0$ cuts out $2(P)+(-2P)$, and $Y=qX$ cuts out $(P)+2(2P)$, giving $5P=O$ with coalescences excluded on the generic fibre. The divisors in (3) are
$$
  \operatorname{div}U=(P)+2(2P)-(-P)-2(-2P),\qquad
  \operatorname{div}S=(2P)+(-2P)-(P)-(-P).
$$
Thus after adjoining $A$, each of $u s,s/u$ gives a cyclic cubic cover of this elliptic fibre ramified at exactly two points, one pair $-P,-2P$ and the other $P,2P$. The pairs are disjoint. Over algebraically closed generic constants the individual covers have genus three and the degree-nine composite has genus thirteen by Riemann–Hurwitz. Their composite recovers $u,s,w$, since $u^3=U$ and $s^3=S$ are already available.

For the rational sign data, conjugation $U\mapsto1/U$ gives precisely $[-1]$ in (2) since it interchanges $N,D$. In particular a rational label gives anti-invariant points of both elliptic curves, with the stated cube conditions. The condition is stronger than the existence of an arbitrary point on either elliptic curve.

## 2. The order-four operation

A cyclic shift of the finite labels sends $(b,c)$ to $(1/c,-U/c)$. Hence
$$
                  U'=-b/c,\qquad s'=-1/s,\qquad w'=1/w
$$
acts already on the intermediate quotient retaining $U,s,w$. In (2) this is
$$
 J:\quad q'=-1/q,\qquad X'=(X-q)/q^2,\qquad Y'=(Y-qX)/q^3.        \tag{4}
$$
Substitution verifies the equation and applying (4) twice gives $[-1]$. To see the $U'$ formula directly, $N'/D'=(-Y-(1-q)X+q)/Y$ equals $-(U-S)/(US-1)$ by (3). On the second quotient (4) is followed by $[-1]$, since exchanging $b,c$ inverts this ratio. Both new values of $A$ are $-1/A$ in their respective charts. In particular $J$ reverses the cubic deck operation on $A$. Formula (4) need not lift to the surface retaining $u$, since a cube root of $-b/c$ is required.

## 3. Split-prime traces

The discriminant of (2) is $q^5(q^2-11q-1)$. Its singular fibres at $0,\infty$ are split multiplicative of type $I_5$, and the two simple zeros are of type $I_1$. The statement at infinity follows also from (4). The assertions hold in characteristics outside $2,3,5$, since the last quadratic has discriminant 125, and $c_4=q^4-12q^3+14q^2+12q+1$ reduces to $5q^2$ on its roots. We use the multiplicative resolution in [Schütt–Shioda, §4.3](https://arxiv.org/pdf/0907.0298#page=12).

For $p\equiv1\bmod3,\ p\ne 2,3,5$ let
$a_p(q)=p+1-\#E_q(\mathbf F_p)$, counting the singular projective cubics by their equations. This gives the usual trace $1$ or $-1$ at a nodal fibre. In particular
$$
             \sum_{q\in\mathbf F_p^\times}a_p(q)=-2.            \tag{5}
$$
Indeed (2) is $G=qL$ with $G=Y^2+XY-X^3,\ L=(X+1)Y-X^2$.
The equation $L=0$ gives $p-1$ affine pairs and on it $G=-X^5/(1+X)^2$, zero only for $X=0$. Thus every pair outside $L=0$ gives a unique $q$, and a single pair on $L=0$ gives all $p$ choices. The total affine count is $p^2+1$. Add $p$ points at infinity and remove the trace $1$ at $q=0$ to obtain (5).

For either primitive cubic multiplicative character $\chi_p$ the sums
$$
                  t_p=-\sum_{q\ne0}\chi_p(q)a_p(q)              \tag{6}
$$
are integers independent of the choice of character, because (4) pairs the nontrivial character values by inversion. In particular $t_p\equiv2\bmod3$. The program modular.py checks (3) at 261,426 finite affine points and the sums at the 21 split primes through 199. In fact $t_p\equiv2p\bmod9$, as proved next.

## 4. The individual parabolic lattice

Take $K=\mathbf Q(\zeta)$, ${\cal O}=\mathbf Z_3[\zeta]$, $\lambda=\zeta-\zeta^2$. On the $q$-line over $K$ let $j$ be the inclusion of the complement of the four singular values. Let $\mathcal V=R^1\pi_*\mathbf Z_3$ from the smooth fibres of (2) there, $\bar V=\mathcal V/3$, and $\mathcal V_\chi$ its scalar extension to ${\cal O}$ twisted by either nontrivial cubic character for the cover $q=-1/A^3$. Write
$$
                 L=H^1(\mathbf P^1_{\bar K},j_*\mathcal V_\chi).
$$
Use integral direct image with the invariant sublattice at a puncture. This is a free rank-two ${\cal O}$-module. I claim
$$
                       G_K\text{ acts trivially on }L/3L.        \tag{7}
$$
The same holds after Tate twist, over $K$.

### 4.1. First reduction

There are no nonzero geometric invariant vectors of $\bar V$. Otherwise, by the alternating pairing and the constant roots of unity over $\bar K$, there is a nonzero rational three-torsion point on the geometric generic fibre. Its first coordinate is a root of
$$
      3X^4+(q^2-6q+1)X^3+3(q^2-q)X^2+3q^2X-q^3 .
$$
Over $\bar K(q)$ any root is polynomial, divides $q^3$ and has degree at most two by the leading degrees. A nonzero constant is excluded by the $q^3$ term, a constant times $q$ by the $q^5$ term, and a constant times $q^2$ by the lowest $q^3$ term. This proves the assertion.

For the tame geometric inertia at $I_m$ the action is unipotent with off-diagonal entry $m$ up to a unit in a suitable basis, from the Tate uniformization (see [Silverman, Appendix C §14](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=456)). Indeed the Kummer class of a Tate parameter on inertia is its valuation $m$, since geometric units there are divisible. Thus at both $I_1$ fibres the invariant line commutes with reduction. At $0,\infty$ the twisted inertia has no invariant vector over ${\cal O}$, whereas the reduction has a one-dimensional invariant space since $3\nmid 5$. At the two split multiplicative fibres the arithmetic action on the invariant part of $H^1$ is trivial, also seen from the graph of the split nodal fibre. Consequently
$$
 0\longrightarrow (j_*\mathcal V_\chi)/\lambda
   \longrightarrow j_*\bar V
   \longrightarrow i_{0,*}\mathbf F_3\oplus i_{\infty,*}\mathbf F_3
   \longrightarrow0                                           \tag{8}
$$
is exact as a sequence of sheaves with $G_K$-action.

Over the geometric line the Euler characteristic of $j_*\bar V$ is
$2(2-4)+4=0$. The compactly supported Euler characteristic of the open part is obtained by a finite cell decomposition over $\mathbf C$, and the added terms are the four invariant lines. The same argument over the fraction field for $j_*\mathcal V_\chi$ gives $-2$. We use the comparison theorem and proper smooth base change as in [Milne, §§20–21](https://www.jmilne.org/math/CourseNotes/LEC.pdf#page=127). In each case $H^0=0$ by the preceding calculation and reduction of an invariant lattice vector. Also $H^2=0$ by compactly supported duality on the open curve, since adjoining the point stalks does not change $H^2$ and the dual has no invariants either. This gives $H^1(j_*\bar V)=0$ and rational rank two for $L$.

The first term of (8) has zero $H^0$, hence $L$ has no $\lambda$-torsion by the multiplication sequence. Its reduction injects into $H^1((j_*\mathcal V_\chi)/\lambda)$, which by (8) is the direct sum of the two trivial lines. The dimension gives equality.

### 4.2. The order-four symmetry and traces

The operation (4) covers $A\mapsto -1/A$; in particular it exchanges the two characters and its square acts by $-1$ on the fibre cohomology. Compose its induced map with the nontrivial automorphism of the coefficient ring over $\mathbf Z_3$. This gives a semilinear $J_0$ of $L$, commuting with $G_K$ and satisfying $J_0^2=-1$. The constructions are defined over $K$. On $L/\lambda$ we may use a basis in which $J_0$ has matrix $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, since $t^2+1$ is irreducible over $\mathbf F_3$.

The rational pairing between the two character spaces is perfect with values in $\mathbf Q_3(\zeta)(-2)$. Indeed the parabolic $H^1$ is the image of compactly supported $H^1$ in ordinary $H^1$ on the punctured curve, by the restriction sequence with local inertia groups. Duality makes the images for mutually dual local systems perfectly paired. Here the alternating fibre pairing and the alternating degree-one cup give a symmetric pairing before composing with (4). This operation preserves the pairing and squares to minus one. Therefore the pairing on a single character space obtained by applying (4) on one input is alternating and nondegenerate. In particular its determinant character is that of $\mathbf Q_3(-2)$.

The rational representation on $L$ is unramified outside $2,3,5$. To see this on the cubic base change, take the Weierstrass model of (2) with $q=-1/A^3$ and use the chart (4) at the other end. Over $\mathbf Z[1/30]$ the two end fibres have split multiplicative type $I_{15}$, and the remaining bad fibres are nodal, on the étale locus of the pulled-back quadratic. At the ends the completed equation at the split node is a product of two coordinates equal to a unit times the fifteenth power of the base parameter, by the split quadratic term and discriminant order. Consecutive blowups of the singular section reduce the exponent by two, giving a smooth proper model, with this resolution commuting with reduction away from $2,3,5$. The simple nodes need no resolution. In the Leray sequence the degree $(1,1)$ term of this smooth surface uses the direct image extended by the invariant lines of the polygons. Indeed the $H^1$ of each polygon is the single graph class, specializing to the invariant line. It is also immediate from the split Tate uniformization, where the graph class is the degree around the annulus. This term survives to the graded cohomology, as the base is a curve. Projection onto a nontrivial deck character in characteristic zero gives the rational space of $L$. The remaining Leray terms in degree two are deck-trivial: the base, section and fibre classes are fixed, and the split polygons are fixed componentwise by multiplication of the base parameter by a cube root of unity. The latter follows at each blowup because both tangent directions are fixed. Thus the same rational eigenspace is obtained before and after smooth proper specialization, proving the assertion by base change.

For $p$ split in $K$ outside this set, geometric Frobenius on $L$ has determinant $p^2$ and trace (6). This also follows by the curve trace formula on the reduced $q$-line. Both end stalks vanish on the nontrivial character, each remaining nodal fibre contributes its graph trace, and the smooth fibres contribute $a_p(q)$, with the chosen cubic multiplier or its inverse. The two sums agree. To avoid needing an integral base-change identification for the character lattice, one can equally apply the deck-equivariant trace formula to the smooth proper surface just described, projecting to a nontrivial character. The two fixed end polygons contribute only in the trivial character. The weighted sums of degree-zero and degree-two fibre traces on the other fibres vanish by character orthogonality. The traces of the graph and smooth $H^1$'s then give (6) with its minus sign.

### 4.3. Second reduction by four small primes

For $g\in G_K$ write
$$
                 g=1+\lambda M_g\bmod\lambda^2 .
$$
This is possible by §4.1. The map $g\mapsto M_g$ is additive, and $\bar\lambda=-\lambda$ gives $M_g J_0=-J_0 M_g$ modulo $\lambda$. Hence
$$
                M_g=\begin{pmatrix}d&e\\ e&-d\end{pmatrix}.
$$
Its determinant is zero only when both entries vanish. It follows for split Frobenius $F_p$ that
$$
            t_p\equiv 2p\pmod9\quad\Longrightarrow\quad M_{F_p}=0.
$$
Indeed $\det(F_p-p)=p(2p-t_p)$, and $p=1\bmod3$, so nonzero $M_{F_p}$ would give determinant of exact $\lambda$-valuation two.

Each entry of $M$ is an additive character unramified outside $2,3,5$. Over $K$, by Kummer theory and unique factorization in the Eisenstein integers, the corresponding classes are spanned by $\zeta,\ \delta=\zeta-\zeta^2,\ 5,\ 2$, since the last two primes are inert. For each prime in the following table fix the indicated image of $\zeta$. The last column lists the exponents modulo three of the $(p-1)/3$-powers of these four elements relative to this root. These are the arithmetic Frobenius readings; negating for geometric Frobenius does not affect rank.

| $p$ | $\zeta$ | $t_p$ | readings |
|---|---|---|---|
| 7 | 2 | 5 | $2,2,2,2$ |
| 13 | 3 | $-10$ | $1,2,0,1$ |
| 19 | 7 | $-16$ | $0,2,1,1$ |
| 43 | 6 | $50$ | $2,1,2,0$ |

The readings have rank four, and all four traces are $2p\bmod9$. The script modular.py computes them directly. Thus every entry of $M$ is zero, proving (7). Conversely (7) gives $t_p\equiv2p\bmod9$ at every such split prime by the same determinant identity.

The lattice statement persists on any $J_0$-stable ${\cal O}$-lattice in the same rational representation. Scale the second lattice by a power of $\lambda$ to lie in $L$ with nonzero image modulo $\lambda$. This rescaled lattice remains stable under $J_0$. Its image is the whole reduction by the irreducibility of $J_0$ there, and Nakayama gives equality. This does not identify the projections of a lattice glued from the two elliptic quotients on the original surface, since (4) was established on the $U$-quotient.
