# A cubic surface for the paired norm

Let $k$ be a number field without a primitive cube root $\zeta$ of
unity. Take $K=k(\zeta)$, $L=k(\theta)$ with $\theta^3=d$ a noncube,
and $J/k$ cyclic cubic. Write $M=LJ$ and $F=KM$. Use the paired
point construction of [two-points.md](two-points.md), with $d$ the
odd first character and $J$ the field of the nonzero additive
difference. In particular their cup is zero and we fix the initial
$q_*$ there. The group of $F/k$ is $S_3\times C_3$, and we use
generators $\sigma,\delta,\iota$ as follows.

* $\sigma$ carries $\theta$ to $\zeta\theta$ and fixes $KJ$.
* $\delta$ generates $\operatorname{Gal}(F/KL)$.
* $\iota$ fixes $M$ and inverts $\zeta$.

Put $E_\pm=F^{\langle\sigma\delta^{\pm1}\rangle}$. They are the
other two cyclic cubic subfields over $K$, besides $KL,KJ$, and
$\iota E_+=E_-$. Let
$$
 W=\ker(\operatorname{Tr}_{E_+/K}),\qquad
 X=\{[w]\in\mathbf P_k(W):N_{E_+/K}(w)\in k\}.
$$
The projectivization regards $W$ as a **four-dimensional $k$-space**.
The condition says that the coefficient outside $k$ in the
$K$-valued cubic norm vanishes. This is a single cubic surface.
Everywhere below “real” on a norm means fixed by $\iota$, with
no condition on archimedean embeddings.

## 1. A birational identification with an exact norm identity

Let $U\subset M$ be the three-dimensional $k$-space of linear
forms $z=z(u)$ at the end of two-points.md. There is a map
$$
 \begin{split}
   \mathbf P_k(U)&\dashrightarrow X,\\
               [z]&\longmapsto [N_{F/E_+}z],\\
   N_{E_+/K}(N_{F/E_+}z)&=N_{M/k}z.                         \tag{1}
 \end{split}
$$
It identifies $X$ with the blowup of the plane at two disjoint
closed points of degree three, one with residue field isomorphic to
$L$ and one with residue field isomorphic to $J$. In particular
(1) induces a bijection on $k$-points, preserving the scalar modulo
cubes. The fixed scalar multiplier relating $N_{M/k}z$ to the
elliptic twist is always the one of two-points.md.

For the calculation over $F$ recall the normalized expression
$$
 z=a(u_1-r u_2),\quad r^3=\frac{\sigma^2q_*}{\sigma q_*},\quad
 a=(1-r^{-3})r,\quad u_i=\sigma^i u.
$$
Take $\delta$ so that $\delta r=\zeta r$, and use the product
$\prod_i\sigma^i r=1$ proved in the construction there. Choose
$t_i$ with $t_{i+2}/t_{i+1}=\sigma^i r$ and put $v_i=t_i u_i$.
All indices are taken modulo three. Thus
$$
 z_{ij}=\sigma^i\delta^j z
       =A_i\zeta^j l_{ij},\qquad
 l_{ij}=v_{i+1}-\zeta^j v_{i+2},\qquad A_i=\sigma^i a/t_{i+1}.
                                                               \tag{2}
$$
The $v_i$ are independent coordinates. On the split surface the
two triples of conjugates of $w$ and $\iota w$ are, up to the
same fixed factor $\prod A_i$, the cubics
$$
   P_c^\epsilon=\prod_i l_{i,\epsilon i+c},
                   \qquad \epsilon\in\{1,-1\},\quad c\in\mathbf F_3 .
                                                               \tag{3}
$$
In fact the triples before removing the factor are the coset
products for the two norm maps. The norm equality in (1) follows
from the tower law and $F=M\otimes_k K$. To see the trace condition
and the rank of the system, expand
$$
 P_c^\epsilon
  =-\zeta^c\sum_i\zeta^{\epsilon i}v_i v_{i+2}^2
    +\zeta^{-c}\sum_i\zeta^{-\epsilon i}v_i v_{i+1}^2.          \tag{4}
$$
The two $v_0v_1v_2$ terms cancel. Thus $\sum_c P_c^\epsilon=0$,
and the two distinct Fourier characters on each of the disjoint
monomial triples in (4) give a span of dimension four. In the
split coordinates of $\mathbf P^3$ the surface is
$$
    \sum_c w_c^+=\sum_c w_c^-=0,\qquad
                  \prod_c w_c^+=\prod_c w_c^-.
$$
It is smooth since the two binary cubics on the two trace-zero
planes have three distinct roots. The gradient of each can vanish
only at the origin by Euler's identity. The surface is geometrically
integral since distinct positive-degree hypersurface components in
projective three-space would meet.

### The base locus

The points common to all six cubics are the three coordinate
points and the three points where a full column of (2) vanishes.
The latter points have coordinates
$[1:\zeta^{-j}:\zeta^j]$, $j\in\mathbf F_3$.
Indeed, with exactly one zero coordinate at most one $l_{ij}$
vanishes. For three nonzero coordinates at most one vanishes in
each row. All the products of either one sign in (3) can vanish
only if there is a zero in every row. The three zero indices
$j_i$ satisfy $\sum_i j_i=0$ by multiplying the ratios in (2).
They are either all equal or all distinct. In the distinct case
$j_i=\epsilon i+c$ for a sign $\epsilon$, and then the other two
products for that sign are nonzero. In the equal case a full
column vanishes, as required.

At a coordinate point the three products of positive sign have
linear parts proportional to the three distinct line equations
of the vanishing row. At a column point the three linear parts
likewise come from the three distinct lines of the column. In
particular each base point is simple and one blowup resolves
the map. The row points are permuted by the embeddings of $L$
and the column points by those of $J$, as seen before coordinate
scaling in (2). Explicitly $\sigma$ cycles rows, $\delta$ cycles
columns, and $\iota$ negates row indices and fixes column indices.
This proves the asserted descents.

### Why the resolved morphism is an isomorphism

No three of the six points are collinear. The three column points
are independent by the Fourier determinant. For two of them and
one coordinate point use their distinct ratios on the other two
coordinates. No column point is on a coordinate line. A conic
through the coordinate points uses only the three mixed quadratic
monomials, whose evaluations at the column points form another
invertible Fourier matrix. So there is no conic through all six.

On the blowup the base-free map has divisor $D=3H-\sum_{i=1}^6 E_i$
with $H$ the line pullback and $E_i$ the exceptional divisors.
Thus $D^2=3$. It has positive intersection with every irreducible
curve. For $E_i$ this intersection is one. For a strict transform
of degree $n$ and multiplicities $m_i$, use the six conics through
five of the points. They are irreducible because no three points
are collinear, and each excludes the sixth point. Each has
intersection one with $D$ after strict transform. For any other
curve, Bézout with each conic gives
$\sum_{j\ne i}m_j\le2n$. Summing gives
$\sum m_j\le12n/5$, hence $D$ has positive intersection as claimed.
No curve is contracted, so the proper map is finite onto the
surface. Its degree is $D^2/\deg X=1$. A finite birational map to
this smooth surface is an isomorphism. All of the constructions
descend by (1).

The exceptional curves form two triples of mutually disjoint
conjugates and therefore have no $k$-points. The degree-three
base points have none either. This proves the bijection, including
uniqueness of a projective $z$ above any projective $w$.
For affine representatives $N_{F/E_+}z=cw$ one has $c\in k^\times$.
Taking norms changes the reported scalar by $c^3$.

## 2. Consequence for the prime question

Suppose one wants a prescribed scalar cube class with specified
ordered data at finitely many places and with controlled new prime
support. Take the local regular $[z_v]$ supplied by two-points.md
and use their images $[w_v]$ by (1). As both maps are inverse
morphisms on these open neighborhoods, approximating $[w_v]$
there gives the required approximation to $[z_v]$. If one needs
representatives $z_v$ rather than projective points, a single
global scaling of the resulting $z$ suffices by weak approximation.
The represented scalar changes only by a cube. This recovers the
ordered choices, including the selection among the three possible
first divisions made **before** taking the local images. At a
completion where an exceptional curve has points, this uses
neighborhoods of the chosen regular points only.

Conversely, a solution in the paired parameter plane gives this
real-norm condition with exactly the same scalar up to cubes and
the fixed multiplier. Thus the two prime-selection problems are
equivalent for constraints on the scalar cube class and on the
indicated finite local neighborhoods. The assertion concerns
neither a preassigned affine value of $w$ nor a prescribed integral
ideal of $z$ with no extraneous cube powers.

At a finite prime $v$ unramified in $F/k$ at which the scalar
$t=N_{E_+/K}w$ has valuation prime to three, every $q\mid v$ of $K$
splits completely in $E_+/K$. Indeed an inert prime would have
norm valuation divisible by three. Applying the same to $\iota q$
shows that $q$ also splits in $E_-/K$, hence in $F/K$. Thus $v$
splits in $J$ and admits a degree-one prime in $L$, by the group
$S_3\times C_3$. This recovers the required splitting by a direct
norm argument. It also explains an obstruction to applying
$\texttt{normprimes:product}$ directly with base $K$. Outside a
fixed bad set, a prime of absolute degree one in $K$ lies above
a split $v$ and its distinct conjugate must have equal valuation
in $t$. Two fresh primes above **distinct rational primes**, each
of absolute degree one and valuation one, cannot achieve this.
The missing analytic input is now a trace-zero cubic norm with
this additional reality condition, or a different construction of
the required prime support.

## 3. Saturating the linear space

One might try to gain more independent linear variables by
allowing multiplication of $z$ by arbitrary elements of $L^\times$
and $J^\times$. Such factors have norms to $k$ in cubes when
viewed in $M$. The exact condition on $x\in M^\times$ for
$$
                             x\in L^\times J^\times U
$$
is
$$
          \operatorname{Tr}_{E_+/K}N_{F/E_+}x=0 .              \tag{5}
$$
Indeed the forward implication follows from (1), since both
extra factors have relative norm to $E_+$ in $k$. For the converse
let $Z=(x_{ij})=(\sigma^i\delta^j x)$, and write $B_{ij}=\zeta^{ij}$.
The two conjugate equations of (5) say that the sum of the three
even permutation products of $Z$ and the sum of its three odd
permutation products both vanish. This is equivalent to
$$
                    \det Z=\det(B\odot Z)=0,                  \tag{6}
$$
where $\odot$ is entrywise multiplication. Indeed the multiplicative
weights on the two classes of permutations are $\zeta^{-1},\zeta$
respectively, by summing $i(\pm i+c)$.

In the trace description at the end of two-points.md let $b$
be the multiplier for the trace to $J$. Its matrix of conjugates
differs from $B$ by row and column scalings. To check this, write
$b=e/a$ with $\sigma e=r e$. Then
$$
 \frac{\sigma^{i+1}\delta^j b}{\sigma^i\delta^j b}
   =\zeta^j(\sigma^i r)
                 \frac{\sigma^i a}{\sigma^{i+1}a}.
$$
It follows that the two determinants in (6) are, up to nonzero
fixed factors, the determinants of the $k$-linear maps
$$
   J\longrightarrow L,\quad s\longmapsto\operatorname{Tr}_{M/L}(xs),
   \qquad
   L\longrightarrow J,\quad h\longmapsto\operatorname{Tr}_{M/J}(bxh).
$$
Take nonzero elements $s,h$ in their respective kernels. They
belong to fields and hence are invertible. Now $hxs$ has both
required traces zero, proving the converse.

### No larger linear parameter space inside (5)

Every $k$-linear subspace $V\subseteq M$ satisfying (5) identically
has dimension at most three. In particular the preceding
enlargement, though nonlinear of codimension two, does not supply
even one further independent linear coordinate.

Regard $V$ as a space of $3$ by $3$ matrices over $k$ via the first
trace map. This identification $M\simeq\operatorname{Hom}_k(J,L)$
is an isomorphism by trace duality and $M=L\otimes_k J$. Every
nonzero matrix in $V$ has rank exactly two. Its determinant is
zero, and if it had rank one its matrix over the splitting field
would be $Z=(p_i q_j)$. All entries are nonzero since $x\in M^\times$.
Then $B\odot Z$ would be invertible by the Fourier determinant,
contradicting (6).

Here is a short constant-rank argument. Suppose $\dim V\ge4$ and
choose bases making one member $R=\operatorname{diag}(1,1,0)$.
For any other member write
$X=\left(\begin{smallmatrix}A&u\\v^t&c\end{smallmatrix}\right)$
in blocks of sizes two and one. The first two coefficients of
$\det(R+tX)$ give $c=0$ and $v^t u=0$. The image under projection
to $(u,v)$ is totally isotropic for this nondegenerate split
quadratic form, so has dimension at most two. Its kernel consists
of $2$ by $2$ matrices all of whose nonzero members are invertible,
and therefore has dimension at most two by taking the first column.
Equality is forced throughout. In particular the kernel contains
both $I_2$ and a nonscalar $A_0$ with no eigenvector over $k$,
since $A_0-sI_2$ is invertible for all $s\in k$. Varying $A$ by
$t A_0$ in $\det X=-v^t\operatorname{adj}(A)u$ yields
$v^t A_0 u=0$, using $v^t u=0$. If $u\ne0$ then $u,A_0u$ span,
so $v=0$. By linearity either all $u$ or all $v$ vanish. Thus
there is a common right or left kernel. In the former case evaluating
on any fixed vector outside the common kernel injects $V$ into
$k^3$ since every nonzero matrix has rank two. The transposed
argument applies in the latter case. This contradicts $\dim V\ge4$.

## 4. Checks and next question

[check_real_norm.py](check_real_norm.py) verifies (4), all six
base points and the corrected bijection obtained by replacing
each base point by its projective tangent directions. The checks
are exhaustive in the split reductions at $7,13,19,31,37$, with
$99,261,495,1179,1629$ points respectively on the surfaces.
They test the geometric formulas, without assumptions on the
distribution of global primes.

The next arithmetic question is whether one can produce a
trace-zero $w\in E_+$ with real norm, prescribed regular local
neighborhoods and just one fresh nonsplit prime in the scalar
cube class. The single polynomial hypothesis in [paired-family.tex](paired-family.tex)
is sufficient for that conclusion under its removal and local
conditions. The surface description and the bound in §3 leave
open an unconditional replacement.
