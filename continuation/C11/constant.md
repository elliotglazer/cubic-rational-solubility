# C11 · Divisors for a nontrivial geometrically constant character

Provisional, 22 December 2026. Work on the signed model over a geometrically integral smooth projective $\Gamma/\mathbf Q$, with nonconstant $s$, $Z$ generically nonzero. Suppose the character given by $Y$ is a geometrically constant nontrivial character, thus comes from one cyclic cubic field $L/\mathbf Q$. No rational point on $\Gamma$ is needed. Normalize degrees over the algebraic closure.

On $\Gamma_L$ take the morphism to the double Fermat model of `notes/fano-signed-fano.md`, §1. Denote its projective coordinates by $x_1,x_2,x_3,x_4$, sections of a common degree $k$ line bundle, with no common zero. Then
$$
   \sum x_i^3=0,\quad b^2=x_1x_2x_3x_4,\qquad
       s^2=-x_4^3/(3x_1x_2x_3),\qquad t=-(x_1+x_2+x_3)/x_4 .
$$
Conjugation by a generator of $\operatorname{Gal}(L/\mathbf Q)$ cyclically permutes the first three coordinates. Conjugation of the independent quadratic field $\mathbf Q(\zeta)$ fixes the coordinates and interchanges the two primitive phases below.

**A degree-six restriction.** If $d=\deg s=6$, at every zero of $x_4$ there is also a zero of exactly one $x_j$ with $1\le j\le3$, and its order is at least that of $x_4$. At such a point the other two coordinates have ratio $-\zeta^l$. All poles of $t$ occur at $l=1,2$, with order exactly the order of $x_4$. Moreover all zeros of $s$ occur at vertices of **one** phase type, either the real phase $l=0$ or the primitive pair $l=1,2$. In particular the $s$-zero divisor consists of either two degree-three real-phase orbits counted with multiplicities, one degree-six real-phase orbit, or one simple degree-six primitive-phase orbit. Here a real-phase orbit refers to the ratio $-1$, and does not specify its field of real embeddings.

To prove this first note that $3\mid k$. The hyperplane $x_1+x_2+x_3+x_4=0$ cuts the cubic into three lines given by opposite pairs. They are permuted transitively by the cyclic Galois action, and their pullbacks have equal degree. The image cannot be in one line, since its Galois conjugate then forces a second line and their intersection is finite.

At $x_4=0$ write $a$ for its positive order and $b'$ for the order of the single other vanishing coordinate, taking $b'=0$ if there is none. No third coordinate can vanish. Define
$$
               M=\sum\min(a,b'),\qquad N=\sum\min(3a,b').
$$
By Galois symmetry $M$ is a multiple of three. By the square condition $k-M$ is even, since each summand $a-\min(a,b')$ is even. The degree of $s$ gives $2d=3k-N$ and $N\le3M$. Consequently $k-M$ is a multiple of six at most $2d/3$. For $d=6$ it must be zero, as claimed.

Writing the two remaining indices as $i,l'$ at such a zero, the order of $x_i^3+x_{l'}^3$ is at least $3a$, so if their phase is real the order of $x_i+x_{l'}$ is at least $3a$. The trace numerator then vanishes to order at least $a$. A primitive phase leaves it a unit. Finally at a vertex the contribution to the zero divisor of $s$ is $\max(0,(3a-b')/2)$. The real-phase vertices are one Galois orbit of three, and the primitive-phase vertices one orbit of six. The claimed possibilities follow since the total is six. In particular every closed zero of $s$ now has residue field containing $L$.

**Divisor parametrization for the rational case.** Take $\Gamma=\mathbf P^1$ with rational coordinate. Write $k=3a_0$. In homogeneous binary forms over $L$, factor $x_4$ as a scalar times $D_1D_2D_3$, assigning each factor to the unique $x_j$ sharing that zero. Then $\deg D_j=a_0$ and $x_j=D_j B_j$ up to scalar. The $D_j$ are pairwise coprime and conjugate up to scalars. The product of the $B_j$ is a square up to scalar, and they have no common zero. Let $F_{ij}=\gcd(B_i,B_j)$, of common degree $b_0$ for $i\ne j$. These are pairwise coprime and prime to $D_1D_2D_3$. The remaining factors of $B_j$ have even orders, so write
$$
 B_j\ \propto\ F_{ij}F_{jl}G_j^2,\qquad
 s\ \propto\ \frac{D_1D_2D_3}{F_{12}F_{23}F_{31} G_1G_2G_3}
$$
for distinct $i,j,l$. Only $D_j,G_j$ can cancel. Equality of the three cancellation degrees and $\deg s=6$ give
$$
 D_j=E_j P_j,\quad G_j=E_j Q_j,\qquad
 \deg E_j=a_0-2,\quad \deg P_j=2,\quad \deg Q_j=2-b_0 .
$$
Thus $b_0\in\{0,1,2\}$, and the three quadratic $P_j$ account for the zero divisor of $s$. The original coordinates have the form
$$
 x_j\ \propto\ E_j^3 P_j Q_j^2 F_{ij}F_{jl},\qquad
 x_4\ \propto\ E_1 E_2 E_3 P_1P_2P_3.
$$
Scalars are not arbitrary: the Fermat cubic identity, square condition, and descent still have to hold. This reduces the shape of a hypothetical degree-six rational curve, without ruling one out.
