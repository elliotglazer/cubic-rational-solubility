# Two prime ideals in relative binary cubic norms

A proof for fixed number fields and fixed finite Galois test fields.
The only analytic prime-distribution input is the polylogarithmic-modulus
prime element theorem in the sense of Mitsui. We give the sieve and the
bilinear estimate. All constants may depend on the fixed fields and the
fixed local data. No effective estimate for the first solution is asserted.

## 1. Statement

Let $k$ be a number field of degree $d$, let $L/k$ be a cubic field,
and put $V=\ker\ell$ for a nonzero $k$-linear map $\ell:L\to k$.
Fix a finite Galois extension $M/L$. Let $J_1,J_2$ be nonzero
fractional ideals of $L$. At finitely many finite places $v$ of $k$
prescribe $a_v,b_v\in(L\otimes k_v)^\times$, local generators of
$J_1,J_2$, with $\ell(a_v b_v)=0$. At infinity prescribe
$a_\infty,b_\infty\in (L\otimes\mathbb R)^\times$ with the same
relation. Fix open neighborhoods of these data, as small as desired.
The finite set $S$ includes the primes over which $M/k$ ramifies
(i.e. the ramification of a normal closure), the support of both ideals,
and the finitely many bad primes of the trace lattice and coordinates
described below. At additional good places one can always choose local
units satisfying the relation, by enlarging the fixed exceptional set
to include small residue fields. At bad places local input is required.

For $i=1,2$ prescribe $g_i\in G=\operatorname{Gal}(M/L)$. The compatibility
condition is the following. Write $r_i$ for an element of $L^\times$
sufficiently close to the corresponding specified generator at all $S$
and with the prescribed real signs. Require
$$
 \operatorname{Art}_{M^{[G,G]}/L}((r_i)J_i^{-1})= g_i^{\rm ab}.
 \tag{1}
$$
The ideal is prime to all $S$, and weak approximation and the conductor
show this is well-defined. We use arithmetic Frobenius in both expressions.

**Theorem.** For all sufficiently large $B$ and a sufficiently large fixed
$M_0$ there are $a\in J_1,b\in J_2$ such that

* $\ell(ab)=0$, and all the finite conditions hold,
* $a/A,b/B$ satisfy the infinite conditions, where
  $T=(\log B)^{M_0}$ and $A=B^2/T$,
* $(a)=J_1\mathfrak P,\ (b)=J_2\mathfrak Q$ for primes of absolute
  degree one, with Frobenius conjugate to $g_1,g_2$ respectively.

The primes below $\mathfrak P,\mathfrak Q$ are distinct, even as
rational primes, since the norms have orders $A^{3d}$ and $B^{3d}$.
The proof gives $\gg A^{2d} B^{2d}/(\log B)^2$ pairs.

**Product form.** Suppose only $w_v\in V_v\cap L_v^\times$ is specified,
with $J$ the ideal of these local elements at $S$ and trivial elsewhere.
Here $L_v=L\otimes_k k_v$. At infinity also prescribe such a $w_\infty$.
Then one gets $w\in V$ with $(w)=J\mathfrak P\mathfrak Q$, the stated
Frobenius classes, and $w,w/(AB)$ close to the corresponding finite
and infinite data respectively. The only condition is that (1) for
$w,J$ holds with right hand side $g_1^{\rm ab}g_2^{\rm ab}$.
Indeed take $J_1$ a prime outside $S$ whose inverse has Artin symbol
$g_1^{\rm ab}$ and put $J_2=J/J_1$. At the original places take
$a_v=1,\ b_v=w_v$. At the newly added place take any local generator
of $J_1$ and divide a unit of the plane by it to obtain $b_v$.
These changes do not alter the stated Artin symbols, by unramifiedness
at this place. This proves the product form from the theorem.

Any separable irreducible homogeneous binary cubic over $k$ is
$c N_{L/k}(s-\gamma t)$ with $c\in k^\times$, $L=k(\gamma)$ cubic,
after a coordinate choice. Thus one can prescribe the bad-place factors,
leave exactly two new primes of valuation one, and prescribe their
Frobenius in any fixed extension of $k$ subject to the following rule.
Pass to a common Galois overfield $M/k$. Each prescribed conjugacy
class must admit a representative fixing the chosen root, hence in
$\operatorname{Gal}(M/L)$, and the two representatives must satisfy
the product condition **over $L$**. This is often stronger than the
condition over $k$. The result does not prescribe mutual residue symbols
of the two fresh primes.

## 2. Prime weights with auxiliary Frobenius

We record a convenient one-sided version. Use coordinates on the
lattice $J\subset L_\infty$ and normalize real volume by its covolume.
For one set of data satisfying (1), a scale $X$, and an archimedean
center $z_*$, there is a nonnegative weight $P_X(z)$ supported on
the desired prime elements with prescribed Frobenius and on an
arbitrarily small fixed neighborhood of $z_*$ for $z/X$. It is
$O(\log X)$. At $S$ it is supported on small additive balls $\mathcal C$
about the prescribed local generators. There is a compactly supported
smooth nonnegative function $w$ on the infinite space, positive near
$z_*$, with the following distribution. For any fixed $H,K$, in boxes
in the scaled coordinates, and any residue class of any
$\mathcal O_k$-modulus of norm $\le(\log X)^H$, we have
$$
 \sum P_X(z)= X^{3d} \int_{\rm box} w(u)\,du
       \cdot \mu_{\rm prime}(\text{residue class})
       +O_{H,K}(X^{3d}(\log X)^{-K}).
 \tag{2}
$$
Here $\mu_{\rm prime}$ is the product of normalized additive probability
on $\mathcal C$ at $S$ and normalized probability on the local generators
of $J$ at every other place. This means a unit in **each** $L$-factor.
Coordinate changes into a sublattice of $\mathcal O_k^3$ of fixed index
only affect a constant in $w$ if volume is renormalized.

Here are details to make explicit both the uniformity and the
nonabelian point. We use the following ordinary fractional-ideal form
of Mitsui's prime element theorem: for a fixed field $H_0$ of degree
$n$, fixed fractional ideal $I$, and $Y\to\infty$, the weighted number
of $z\in I$ with $(z)I^{-1}$ prime in a scaled archimedean box of
size $O(Y)$, in any generating residue class of $I/\mathfrak m I$,
is a positive fixed constant times the volume divided by
$\phi_{H_0}(\mathfrak m)$, up to $O_{C,K}(Y^n(\log Y)^{-K})$ when
$N\mathfrak m\le(\log Y)^C$. Weight by the log norm of the prime.
Boxes here can be taken in fixed coordinates and away from coordinate
hyperplanes in the embeddings. One can instead use radial and argument
boxes on this compact range and subdivide by inverse powers of $\log Y$.
See Mitsui, *Generalized prime number theorem*, Japan. J. Math. 26
(1956), 1–42, [doi](https://doi.org/10.4099/jjm1924.26.0_1), and
[Kai, §§1.2–1.3, 3.1](https://arxiv.org/pdf/2209.11816), in particular
the fractional-ideal formulation of Theorem 3.1.1 with the standard
Siegel bound in the polylogarithmic range. No claim of uniformity in
unbounded archimedean character frequency is needed here.

For clarity the Siegel bound needed to discard the potential secondary
term is elementary from the usual Hecke analytic continuation, functional
equation and convexity estimates in the fixed field. For real primitive
nontrivial characters of conductor norm $Q$, either no zeros approach
1, or fix one character $\psi_0$ with a zero $\beta_0$ as close to 1
as desired. For $\psi\ne\psi_0$ the product of the zeta function and
the three $L$-functions for $\psi_0,\psi,\psi_0\psi$ is the zeta
function of a biquadratic extension (take primitive characters).
Its coefficients are nonnegative. Evaluate its exponentially smoothed
Dirichlet series at $\beta_0$ with scale $X_0=(Q+2)^C$ by shifting
the Mellin integral to $\Re s=-1/4$. The pole at zero of $\Gamma(s)$
is canceled, the integral on the new line is
$O_{\psi_0}((Q+2)^{C'}X_0^{-1/4})$ by polynomial conductor bounds,
and the initial sum is at least $\exp(-1/X_0)$. Thus the residue at
1 is $\gg_{\psi_0}X_0^{\beta_0-1}$. Take fixed $C>4C'+4$ and apply
convexity to $L(1,\psi_0\psi)$ and to $L'(\sigma,\psi)$ in a
sufficiently thin strip at 1 to get $1-\beta\gg_\epsilon Q^{-\epsilon}$
for every $\epsilon>0$. Constants are ineffective. A fixed exceptional
character or bounded conductors are harmless.

Return to (2). By compatibility, Chebotarev in the compositum with
a sufficiently deep narrow ray field gives a prime $p_0$ of $L$ of
absolute degree one with Frobenius $g$ up to conjugacy and a generator
$z_0$ of $Jp_0$ in the required neighborhoods and signs. We may exclude
all fixed primes. Put $H_0=M^{\langle g\rangle}$ and choose a prime
$P_0$ of $H_0$ over $p_0$ of relative degree one with Frobenius $g$
in $M/H_0$. For $u$ in $I=P_0^{-1}$ with $(u)I^{-1}=P$ prime and
$P$ of absolute degree one, set
$$
 z=z_0 N_{H_0/L}(u).
$$
Then $(z)=J N_{H_0/L}(P)$. Impose signs $u>0$ at all real embeddings
and $u$ near 1 at all primes over $S$, sufficiently deep that $P$ has
Frobenius $g$ in the cyclic extension $M/H_0$. This forces the desired
class below. We may take the image of the principal unit groups under
norm to be a full small principal unit group at each component over $S$:
on sufficiently deep principal units logarithm identifies norm with
trace on fractional ideals. If necessary restrict further by taking the
preimage of a smaller ball. The pushforward of normalized measure is
normalized measure there. At every other prime, including $p_0$, after
local identification of $I$ with the free rank-one module, norm carries
the generator measure onto the generator measure, by unramifiedness
and surjectivity on local units. The fixed multiplier $z_0$ compensates
for $P_0^{-1}$.

In infinite coordinates choose a small smooth weight on
$u/Y$, $Y=X^{1/[H_0:L]}$, positive at one preimage of $z_*$ under
$u\mapsto z_0N(u)$. A preimage with all real coordinates positive
exists by the signs. This norm map is a submersion there. Its volume
pushforward has a smooth density positive near $z_*$. Define $P_X(z)$
by summing these weights times $\log NP$ over all such lifts $u$.
There are boundedly many lifts per $z$: boundedly many prime ideals
above the given prime and boundedly many units in a fixed compact
multiplicative region of the infinite space. The prime theorem above
applies to all required residue classes upstairs, their total number
polylogarithmic. Subdivide the scaled infinite coordinates by boxes
of mesh $(\log X)^{-C_1}$ to handle the smooth weight and the preimages
of target boxes. The boundary tubes have volume $O((\log X)^{-C_1})$
by submersivity on a fixed compact patch, uniformly in the box.
Increase $C_1$ and the log saving in Mitsui as needed.
Discarding prime ideals of higher absolute degree costs
$O(X^{3d/2}(\log X)^2)$, by the same bounded-unit observation.
This proves (2).

## 3. Lattices and the rough lower bound

Choose dual bases for the nondegenerate pairing $(a,b)\mapsto\ell(ab)$
and clear fixed denominators, so $J_1,J_2$ become full lattices
in $\mathcal O_k^3$, equal to it outside $S$, and the equation is
$a\cdot b=0$. At good primes the pairing on the integral lattices is
perfect up to a unit, of the form $\operatorname{Tr}_{L/k}(uab)$
with $u$ a local unit. Shrink the fixed neighborhoods as needed.
In all archimedean boxes the vector lengths at **each** embedding are
comparable to the corresponding scale $A$ or $B$. For an integral
vector $x$ put $c(x)=\sum_i x_i\mathcal O_k$ and
$H(x)=\prod_{v\mid\infty}\|x_v\|^{d_v}$ with $d_v=1,2$.
For both prime weights, $c(a),c(b)$ are fixed ideals $c_1,c_2$ supported
on $S$. This follows at $S$ by shrinking, and elsewhere since a single
absolute-degree-one prime of an unramified cubic algebra cannot divide
every coordinate over the base. Call vectors with those precise contents
primitive in what follows.

For any nonzero $x$ the lattice of $y\in\mathcal O_k^3$ with
$x\cdot y=0$ has real covolume
$$
 \asymp H(x)/Nc(x)
 \tag{3}
$$
in its $2d$-plane: the image is $c(x)$ and the product of nonzero
singular values of the real map is $H(x)$. Its last minimum is
$\ll \max_v\|x_v\|$ by the evident two-independent-coordinate
syzygies and a fixed integral basis of $k$. We use the elementary
fundamental-domain lattice estimate: for a ball of radius $Y$ when
the last minimum is $O(Y)$, the count in a translate is
$O(Y^{2d}/\mathrm{covol})$, with error from its volume approximation
$O((\mathrm{last\ minimum})Y^{2d-1}/\mathrm{covol})$.
Indeed a covering radius is bounded by a constant times the last
minimum, and one uses the boundary neighborhood of the ball.

We will use twice the bound
$$
 \sum_{0<\max_v\|x_v\|\le Y}
 \frac{Nc(x)}{H(x)}\,1_{Nc(x)>Z}\ll Y^{2d}/Z
 \quad (Z\ge1),
 \tag{4}
$$
also with $Z=1$ and weak inequality. For fixed ideal $I$ and embedding
lengths $\asymp U_v$, let $U=\prod U_v^{d_v}$. If a nonzero vector
in $I^3$ is present then $U\gg NI$. Each coordinate has $O(U/NI)$
choices by packing after scaling, since a nonzero difference has
absolute norm at least $NI$. Thus the contribution for $c(x)=I$
is $\ll U^2/(NI)^2$. Sum over ideals, using the ordinary $O(x)$
bound for the number of ideals of norm $\le x$, then over dyadic
lengths at all embeddings.

Take the weights of §2 on $a,b$, writing $F(a),P(b)$ for them.
We may shrink the support of $F$ around the specified center after
choosing $P$. Put $R=T^\delta$, with $\delta>0$ fixed sufficiently
small depending only on the fields and the fixed lattice data.
Let
$$
 V(R)=\prod_{\mathfrak l\nmid S,\ N\mathfrak l\le R}
                  (1-1/N\mathfrak l),
$$
with $\mathfrak l$ running over prime ideals of $L$.
By the prime ideal theorem or Mertens, $V(R)\asymp1/\log R$.
Define $Q(b)$ supported on the same fixed finite balls and archimedean
patch as the model in (2), with weight $w(b/B)$ times the fixed
normalization for those finite balls, multiplied by
$$
 \frac{1_{c(b)=c_2}}{V(R)}
 \prod_{\mathfrak l\nmid S,\ N\mathfrak l\le R}
                         1_{b\notin\mathfrak l J_2}.
 \tag{5}
$$
The fixed normalization is the reciprocal of the additive probability
of the balls in $J_2$ at $S$, in the lattice volume convention of (2).
Thus without the two sieving conditions, $Q(b)V(R)$ has the density
in (2) with unconditioned additive measure away from $S$.

We prove
$$
 \sum_{a\cdot b=0}F(a)Q(b)\gg A^{2d}B^{2d}.
 \tag{6}
$$
Temporarily omit the content condition in (5). Apart from
$O(A^{3d}(\log B)^{-4d})$ vectors $a$ in the support of $F$, the
first minimum of the plane lattice is at least
$A^{1/2}/(\log B)^2$. Indeed for every possible nonzero shorter $b$,
(3) bounds the count of orthogonal $a$ by $O(A^{2d}Nc(b)/H(b))$.
Apply (4). By Minkowski's second theorem and fixed content the
remaining plane lattices have last minimum
$\ll A^{1/2}(\log B)^{4d}$.
By (2), and $F\ll\log B$, the good $a$ have total weight $\gg A^{3d}$.

For each such $a$, the archimedean part of its plane contains a
ball of radius $cB$ where $w$ is bounded below by a fixed positive
constant, by continuity and our initial archimedean relation.
At the finitely many places of $S$ we may require fixed coordinate
residues on $b$, inside its balls, cutting out a coset of bounded
index in the plane lattice. This coset exists since the relation
has the specified solution for the initial $a_v$ and remains soluble
locally in these balls for all sufficiently close $a$, by solving
in one nonzero coordinate. Use the Chinese remainder theorem on the
plane lattice, which is projective of rank two over $\mathcal O_k$.
This gives a base count of order
$$
 B^{2d}/A^d=T^d
$$
before the roughness test.

For each good $k$-prime $\mathfrak p$ of norm $q\le R$, exclude
the residues on the plane that vanish in at least one factor over
$\mathfrak p$ of norm $\le R$. Write $g(\mathfrak p)$ for their
proportion. The prime $a$ is a unit at these places, so multiplication
by $ua$ identifies this with the trace-zero plane in the degree-three
étale algebra over $\mathbb F_q$. In the split case the excluded
subsets are up to three distinct lines through zero; in the
$(1,2)$ case the degree-one zero set is a line, the degree-two
one is the origin; and in the inert case the sole zero set is
the origin. Consequently
$$
 g(\mathfrak p)=\sum_{\mathfrak l\mid\mathfrak p,\ N\mathfrak l\le R}
                     1/N\mathfrak l + O(q^{-2}),\qquad
 \prod_{\mathfrak p}(1-g(\mathfrak p))\asymp V(R).
 \tag{7}
$$
All factors are positive after inclusion of the small primes in $S$.
For a squarefree modulus of norm $D_0$ the joint density of excluded
residues is the product of these $g$'s. The lattice error is relatively
$O(D_0(\log B)^{4d} T^{-1/2})$ for each residue class, and hence also
for the count of the union of the relevant classes. Indeed the
sublattice contains the original lattice multiplied by the integer
$D_0$ up to a fixed factor for $S$.

Here is a direct lower sieve to keep track of required uniformity.
Break the primes into blocks
$R^{2^{-j-1}}<q\le R^{2^{-j}}$, $j\ge0$. In a block the sum of
$g$'s is bounded absolutely and the product of the surviving densities
is bounded below, by Mertens over $k$. Use the even Bonferroni
upper polynomial $U_j$ through order $2K_0(j+1)$ in the excluded
indicators and the odd lower one $L_j$ one order further.
A lower bound for the complete surviving indicator is
$$
 \prod_j U_j - \sum_j (U_j-L_j)\prod_{i\ne j}U_i.
$$
This follows from $U_j\ge 1_{\rm survive}\ge0$ by telescoping.
Under independent densities, the mean of $U_j-L_j$ is bounded by
$C^{m_j}/m_j!$ with $m_j=2K_0(j+1)+1$, whereas the means of $U_j$
are bounded below. Choose $K_0$ fixed so the sum of relative
differences is at most $1/2$. The expected lower bound is then
$\gg V(R)$. Every occurring modulus has norm at most $R^{C_0}$
for a fixed $C_0$, since $\sum m_j2^{-j}$ converges. The sum of
absolute coefficients times multiplicative densities is
$\ll(1+\log\log R)\prod_{\mathfrak p}(1+g(\mathfrak p))
\ll(1+\log\log R)/V(R)$.
Choose $\delta C_0<1/8$ and then $M_0$ so large that the combined
lattice error is $o(V(R))$ relative to the initial volume.
This proves (6) without the content condition.

Any failure of the omitted content condition has
$Nc(b)>R^{1/3}$, since a common good base prime of smaller norm
would have been excluded. For all such $b$ in the patch sum (3)
for $a$, using $A\gg B$, then (4). The deleted weighted mass
is $\ll A^{2d}B^{2d}(\log B)(\log R)R^{-1/3}=o(A^{2d}B^{2d})$
for $\delta M_0$ sufficiently large. This proves (6).

## 4. Model comparison for small congruences

For $Q$ the analogue of (2) holds with the same $w$, replacing the
finite measure away from $S$ by the product of local densities
$$
 d\mu_{\rm rough,\mathfrak p}=
    1_{\mathrm{primitive\ at\ }\mathfrak p}
    \prod_{\mathfrak l\mid\mathfrak p,\ N\mathfrak l\le R}
       \frac{1_{b_{\mathfrak l}\ {\rm unit}}}{1-1/N\mathfrak l}
       \ d\mu_{\rm add,\mathfrak p}.
 \tag{8}
$$
These are subprobabilities. The primitive restriction is redundant if
any local component is required to be a unit. Otherwise it removes
mass $(N\mathfrak p)^{-3}$, possible only for $N\mathfrak p>R^{1/3}$.
The product is interpreted on a cylinder event by including the total
masses at the other places.

To prove this, in the roughness product truncate inclusion-exclusion
by Bonferroni after the two adjacent orders around $(\log\log B)^2$.
The sum of the unconditional additive densities of all terms at the
boundary order $j$ is at most
$(C+\log\log R)^j/j!$, smaller than every fixed negative power of
$\log B$. This also bounds the main terms of the error on any extra
residue restriction. For the primitive condition, only the base primes
with no component tested in the roughness product need to be used.
Expand by Möbius inversion on their ideals up to norm $(\log B)^{K_1}$.
The absolute tail, applied to the **actual** roughness indicator first,
is $O(B^{3d}(\log B)^{-2K_1})$ before the normalizing factor $1/V(R)$:
indeed the count for each all-coordinate divisor $I$ is
$O(B^{3d}/(NI)^3)$ by packing as in (4). The same holds in the additive
model. Now apply the roughness truncation separately in the finitely
many primitive sieve terms. There are only
$\exp(O((\log\log B)^3))=B^{o(1)}$ terms and all moduli, including
any fixed power of $\log B$ used in the test residue class, have
norm $B^{o(1)}$. In each term the box count with the smooth weight
differs from the volume times residue density by $O(B^{3d-1+o(1)})$,
by ordinary lattice counting (one may pass to a rational integer
modulus of size $B^{o(1)}$). Taking $K_1$ large enough proves
the analogue of (2), with arbitrary log saving.

For a $k$-ideal $\mathfrak n$ with $N\mathfrak n\le(\log B)^H$,
consider the event
$$
 b\times b'\equiv0\pmod{\mathfrak n}
 \tag{9}
$$
in two independent residue vectors. For either finite model in each
coordinate its mass is
$\ll(\log\log B)^C/(N\mathfrak n)^2$ for some fixed $C$.
Moreover, replacing one prime measure by the rough measure changes
this mass by at most
$$
 \ll \frac{(\log\log B)^C R^{-1/3}}{(N\mathfrak n)^2}.
 \tag{10}
$$
The same bound holds in total variation restricted to (9). Indeed,
at primes of $S$, both measures are equal and have bounded density,
and $b'$ has fixed content. A vector with a unit coordinate spans a
free direct summand of rank one, so (9), for fixed $b'$, requires
$b$ to be a multiple of $b'$ modulo the given prime power once
the fixed content of $b'$ is removed. This has additive probability
$O_S((N\mathfrak n_S)^{-2})$ at $S$. At good places both vectors
are primitive and $b$ must be a multiple by a unit. The density
cost for conditioning on any of the local units at primes dividing
$\mathfrak n$ is $\ll(\log\log B)^C$, by Mertens (each component
has norm at most $(\log B)^{3H}$). A difference can arise there
only at a component of norm $>R$. The sum of changes of normalization
is $O((\log\log B)/R)$, up to the same density cost. The probability
cost of allowing such a nonunit is bounded by the same quantity times
$(N\mathfrak n)^{-2}$ up to that density cost: dependence with a unit
multiplier forces $b'$ to have the same nonunit, so first restrict
$b'$ with probability $1/N\mathfrak l$, then use the multiple count.
Away from the modulus and $S$ the total lost mass is $O(R^{-2/3})$
by (8). This proves (10).

## 5. Bilinear comparison

Write $G(b)=P(b)-Q(b)$, bounded by $O(\log B)$. We claim
$$
 \sum_{a\cdot b=0} F(a)G(b)=o(A^{2d}B^{2d}).
 \tag{11}
$$
On the first vector choose a smooth nonnegative $\psi$ equal to
one on the scaled support of $F$ and compactly supported where
each embedding vector is nonzero. By Cauchy the square of the left
side is bounded by $O(A^{3d}(\log B)^2)$ times
$$
 \mathcal E=\sum_{c(a)=c_1}\psi(a/A)
                \left|\sum_{a\cdot b=0}G(b)\right|^2.
$$
It suffices to show $\mathcal E=o(B^{6d}T^{-d}(\log B)^{-2})$.
Expand in $b,b'$. For proportional pairs there are $O(1)$ choices
of $b'$ for each $b$, since both have fixed content and balanced
embedding lengths, so the multiplier is a unit in a fixed compact
region. By (3), orthogonal $a$ contribute $O(A^{2d}/B^d)$ for each
pair. The total here is $O(B^{6d}T^{-2d}(\log B)^2)$.

For independent pairs put $x=b\times b'$ and $I=c(x)$. Every $a$
in the sum is $t x$ for $t\in k^\times$ with $(t)I=c_1$.
There are $O(1)$ such $t$ in the support of $\psi$, by the same
unit argument. The following tail estimates are relative to all
$O(B^{6d})$ boxed pairs with the stipulated fixed contents, using
the trivial weight bound. Put $D=(\log B)^H$, choosing the fixed
$H$ much larger than $dM_0+100$.

* The pairs with some $\|x_v\|<B^2/D$ have proportion $O(1/D)$.
  At that embedding the second vector must lie within $O(B/D)$
  of a fixed real or complex line. Ordinary lattice boxes give
  this estimate uniformly, since $\|b_v\|\asymp B$.
* For independent pairs, $NI>D$ has proportion $O(D^{-1/2})$.
  For any ideal $J$ of norm at most $D^4$, the proportion with
  $J\mid I$ is $\ll(NJ)^{-2}$, by conditioning on the first
  vector and counting the allowed residues of the second as in
  (9), now just with additive counts. If all prime factors of $I$
  have norm $\le D^{1/2}$ one can multiply until obtaining a
  divisor of norm between $D^{1/2}$ and $D$, and sum this estimate.
  For a prime $\mathfrak p$ of norm $>D^{1/2}$ choose an index $i$
  with $b_i$ nonzero modulo $\mathfrak p$. By independence there
  is an index $j$ with $b_i b'_j-b_j b'_i$ nonzero in $k$.
  Fix $b,b'_i,b'_j$. There are $O(\log B)$ candidate primes
  by the norm of this minor, and for the last coordinate the
  congruence prescribes one residue class, with
  $O(1+B^d/N\mathfrak p)$ possibilities by packing.
  To obtain the stated bound without a log loss, sum the
  small-ideal estimate also for $D^{1/2}<N\mathfrak p\le D^2$;
  above $D^2$ the crude $O(\log B)$ suffices.
* Let $\tau_D(I)$ count ideal divisors of norm at most $D$.
  Its fourth moment on independent pairs is bounded absolutely.
  Indeed, group the four divisors by their least common multiple
  $J$, of norm at most $D^4$, and bound the total by
  $C\sum_J \tau(J)^4/(NJ)^2<\infty$.

We may smoothly cut away the range $\|x_v\|\le B^2/(2D)$, with
transition at $B^2/D$. In the remaining sum enumerate $\mathfrak h$
with $N\mathfrak h\le D$ as candidate contents and $t$ satisfying
$(t)\mathfrak h=c_1$. Replace the exact test $I=\mathfrak h$ by
$$
 \sum_{\substack{\mathfrak h\mathfrak j\mid I\\
                  N(\mathfrak h\mathfrak j)\le D}}
                  \mu(\mathfrak j).
 \tag{12}
$$
This replacement is exact for $NI\le D$. On the tail the absolute
sum over $\mathfrak h,\mathfrak j,t$ for any one pair is
$O(\tau_D(I)^2)$: for each $\mathfrak h$ at most boundedly many
$t$ can meet the archimedean test. Cauchy and the three bullet
bounds show all errors so far are
$O(B^{6d}(\log B)^2D^{-1/4})$, apart from the already counted
proportional pairs.

Partition the scaled cross lengths at the infinite places smoothly
into dyadic intervals with
$\|x_v\|/B^2\asymp u_v\gg D^{-1}$ and $u_v\ll1$. Write
$u=\prod u_v^{d_v}$. For a fixed such box and $\mathfrak h$, there
are $O(1)$ possible multipliers $t$, since
$$
 |t|_v\asymp(Tu_v)^{-1},\qquad N\mathfrak h\asymp T^d u.
 \tag{13}
$$
The archimedean volume in the normalized pair coordinates is
$O(u^2)$, using distance to the line at each embedding. All the
weight functions in these coordinates, including $\psi(t x/A)$,
have sup norm bounded and Lipschitz norm bounded by a fixed power
of $\log B$ by (13). No nonsmoothed boundary for $a$ remains.

For each term of (12) the finite event is exactly (9) with
$\mathfrak n=\mathfrak h\mathfrak j$. On the scaled archimedean
pair coordinates use boxes of a sufficiently fine fixed inverse
power of $\log B$. The distribution estimates (2) and (8) apply
independently to the two coordinates. All accumulated errors,
including smooth approximation, can be made
$O(B^{6d}(\log B)^{-K})$ for any fixed $K$: all moduli, choices
of residues, indices in (12), multipliers per dyadic cell and
numbers of boxes are bounded by fixed powers of $\log B$.
First choose the mesh sufficiently fine, then take the saving in
(2) and its rough counterpart sufficiently large for this fixed mesh.
The main finite factor from $G(b)G(b')$ is bounded by (10), expanding
the second difference and applying (10) to the first.
Consequently the remaining contribution in absolute value is
$$
 \ll B^{6d}(\log\log B)^C R^{-1/3}
    \sum_{(u_v)} u^2
       \sum_{N\mathfrak h\asymp T^du}\frac1{(N\mathfrak h)^2}
       \sum_{\mathfrak j}\frac1{(N\mathfrak j)^2}
 \ll B^{6d}T^{-d}(\log\log B)^C R^{-1/3}.
$$
Indeed the middle sum is $O(1/(T^du))$ and $\sum_{(u_v)}u$ is
bounded. This proves (11) upon choosing $\delta M_0>30$ as well
as the earlier conditions on $M_0$, and then $H$ sufficiently large.
Combining (6) and (11) proves the theorem.
