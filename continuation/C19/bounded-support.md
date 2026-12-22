# Bounded prime support with prescribed local data

## The result

Let $F$ be a primitive integral cubic in four variables defining a smooth surface $X/\mathbb Q$, and let $S_t$ be the Fano surface of lines on $F=t z^3$. There are a computable finite set of rational primes $S$ depending on $F$ and an absolute computable integer $R$ with the following property.

If $X(\mathbb Q)\ne\varnothing$, take **any** finite set $W$ of primes outside $S$. For each $p\in W$ prescribe either the split or the unramified quadratic algebra $E_p/\mathbb Q_p$, and any unit class $c_p\in\mathcal O_{E_p}^\times/\mathcal O_{E_p}^{\times3}$. Then there exist a genuine quadratic field $H/\mathbb Q$ and a nonzero algebraic integer $t\in\mathcal O_H$ such that

* $S_t(H)\ne\varnothing$,
* some isomorphism $H\otimes\mathbb Q_p\simeq E_p$ carries $t$ to $c_p$ modulo cubes for each $p\in W$, and
* at most $R$ rational primes outside $S$ divide $\operatorname{disc}(H)N_{H/\mathbb Q}(t)$.

One can require that $H$ avoid any finite list of quadratic fields, by prescribing splitting opposite to those fields at distinct extra primes. The set of extra primes dividing the displayed product can avoid any given finite set outside $S$. The bound also works **with multiplicity** outside $S$ for $|\operatorname{disc}(H)N(t)|$. No claim is made about the height of the primes or the height of $t$.

Conversely $S_t(H)\ne\varnothing$ implies $X(\mathbb Q)\ne\varnothing$ by intersecting a line with $z=0$ and the quadratic secant argument. It is enough to replace $S_t(H)\ne\varnothing$ by $T_t(H)\ne\varnothing$, or $\alpha_t=0$ there, by `paper/mastergeo.tex`, `fano:point`. Thus the forward implication is independent of any finiteness input, and together with that geometric implication gives a bounded-support formulation of the decision problem. It applies without a condition on the endomorphism algebra.

The main uniformity point is that the integral parametrization below depends on an unknown rational point, while its degree and its good-reduction behavior do not. Merely parametrizing over $\mathbb Q$ with an unknown exceptional set of primes would not give the stated quantifiers.

## 1. An integral parametrization at every smooth reduction

Use $l_x(y)=\nabla F(x)\cdot y$, so
$$
 F(ax+by)=a^3F(x)+a^2b\,l_x(y)+ab^2l_y(x)+b^3F(y).
$$
The secant formula is $s(x,y)=l_x(y)y-l_y(x)x$ on affine representatives of points of $X$. When its value is nonzero this is the third point. The tangent formula for $d$ with $l_x(d)=0$ is $F(d)x-l_d(x)d$.

Fix any primitive integral representative $P$ of a rational point. We construct a polynomial vector $Z_P$ in sixteen integer parameters spanning the following data. Take a four-vector $V$ and two alternating four-by-four matrices $U_0,U_1$. Set
$$
 a=l_P(V),\quad b=l_V(P),\quad c=F(V),\quad
 r_j=P+jV,\quad d_j=(U_0+jU_1)\nabla F(r_j),\quad
 x_j=F(d_j)r_j-l_{d_j}(r_j)d_j .
$$
For formal $j,h$, the vector
$$
 \frac{s(x_j,x_h)}{j-h}
$$
is an integral symmetric polynomial in $j,h$, by antisymmetry and vanishing on the diagonal. Express it in $j+h,jh$, substitute $-b/c,a/c$ respectively, and multiply by $c^{40}$. This gives $Z_P$. Indeed $x_j$ has degree at most ten in $j$, and at most ten in the parameters treating $j$ as a scalar. The numerator has total degree at most forty in $j,h$, and at most forty in the parameters separately. Symmetric expression uses weighted degree at most forty in the elementary symmetric variables. Thus clearing by $c^{40}$ suffices and the degree in the sixteen parameters is at most $40+120=160$. When $j,h$ are the two distinct roots of $a+bu+cu^2$, $r_j,r_h$ lie on $X$, then $x_j,x_h$ lie on $X$, and $Z_P$ represents their third point.

Over an algebraically closed field of characteristic zero or $>3$, the same polynomial vector defines a dominant rational map to $X$ for **every** nonzero $P\in X$ whenever $X$ is smooth. To prove this, projection from $P$ is generically separable of degree two. On a vector complement to $P$, the quadratic $F(w+uP)$ has nonzero leading coefficient generically by smoothness at $P$, and is irreducible over the rational function field of $w$ by irreducibility of the cubic in these coordinates. The quadratic is separable. Thus on a general secant through $P$ the two other points $r_j,r_h$ are general points of $X$ individually. In particular both avoid all the finitely many lines on $X$.

For a point $r$ off the lines the tangent plane section $C_r$ is an irreducible plane cubic with a double point at $r$. A reducible cubic singular at $r$ would have a line through $r$, including the case of a singular conic component. Two distinct points off the lines cannot have the same tangent plane, since an irreducible plane cubic cannot have two singular points. The two matrices $U_0+jU_1,U_0+hU_1$ can be assigned independently over the algebraic closure. Applying an alternating matrix to a fixed nonzero gradient fills its entire perpendicular hyperplane, so the two tangent constructions range densely and independently on $C_{r_j},C_{r_h}$.

For completeness the third-point map on these two curves is dominant. Fix general $x$ on the first, off the lines and outside the plane of the second. The map from the second to $X$ taking $y$ to $s(x,y)$ is everywhere defined, since $x\ne y$ and no line on $X$ passes through $x$. It is birational onto an integral curve by the inverse third-point map with centre $x$, valid generically because the second curve is not contained in the tangent plane at $x$. On the normalization of the second curve the inverse image ideal of $x$ is generated locally by $l_x(y)$. Indeed the coordinates modulo the span of $x$ are $l_x(y)y\bmod x$ and $y$ never equals $x$. The fibre thus has length three. The image curve is singular at $x$, since its normalization is an isomorphism over a smooth point. These image curves cannot all coincide as $x$ varies, because an integral curve has finitely many singular points. This proves dominance.

For the local refinements take a final secant
$$
 Y_P=s\big(Z_P(\mathbf u),Z_P(\mathbf v)\big)
$$
in two independent sets of sixteen parameters, of degree at most $640$. Its map from the nonvanishing open in $\mathbb A^{32}$ has a **smooth geometric preimage of every geometric point** of $X$ in characteristic zero and in all characteristics above a fixed degree bound. Indeed $Z_P$ is generically separable in those characteristics. In an affine target chart take two independent coordinate ratios and specialize all but two source coordinates to a general two-plane on which the ratios are dominant. Such a plane can be obtained by intersecting with general affine hyperplanes cutting the generic fibre to a nonempty finite set. The induced generically finite map has degree at most $160^2$ by Bézout after clearing the common denominator and counting isolated solutions. Above that characteristic bound its extension degree is prime to the characteristic. The derivative on the original source therefore has rank two generically. Alternatively the explicit tangent curves and the generic secants give separability for large characteristic.

Let $U\subset X$ be an open over which some smooth preimage for $Z_P$ exists at each point. For any $z\in X$ the third-point involution $i_z$ is birational by the same projection argument, even when $z$ lies on a line. Take a general $x\in U$ off the lines with $y=i_z(x)\in U$ and $x,y,z$ distinct. The map $i_x$ is an isomorphism near $y$ onto a neighborhood of $z$, with inverse itself there. Taking smooth preimages of $x,y$ gives the asserted smooth preimage of $z$ for $Y_P$. This proof applies over algebraically closed extensions too, in particular at geometric generic points of divisors.

## 2. The two cubic classes and their independent valuations

Choose homogeneous tangent vectors of degree two on $X$. For example writing $F_i$ for partial derivatives, take $F_0 e_i-F_i e_0$ for $i=1,2$ on $F_0 Y_3\ne0$, for coordinates numbered $0,1,2,3$. These span the directions modulo the point $Y$. The open is nonempty in characteristic zero since $F$ is smooth. Use two independent integral linear combinations $U,V$ of these vectors so that
$$
 l_{uU+vV}(Y)=A(Y)u^2+B(Y)uv+C(Y)v^2,\qquad
 D=B^2-4AC
$$
has $A$ and $D$ nonzero generically, as justified below. Put
$$
 w_\pm=(-B\pm\sqrt D)U+2AV,\qquad
 t_\pm=F(w_\pm),\quad N=t_+t_-,\qquad
 G(Y)=F_0(Y)Y_3 A(Y)D(Y)N(Y).
$$
The degrees of $A,D,t_\pm,N$ are $5,10,21,42$ respectively, with $\sqrt D$ of weight five. Thus $G$ is an integral homogeneous form of degree $60$. On its nonvanishing locus either direction yields a line
$$
 [a:b]\longmapsto [aY+bw_\pm:b]
 \quad\text{on}\quad F=t_\pm z^3.
$$
For a general point neither direction gives a line already on $X$ since $X$ has finitely many lines. In particular $G|_X$ is not identically zero. Exclude the finitely many primes where this fails after reduction, as well as the bad primes and primes at most $160^2$. This exclusion is effective by polynomial division by $F$ and discriminant computation.

Here are the geometric details used to impose arbitrary local data. Work over an algebraically closed field of characteristic zero or a remaining characteristic $>3$. Write $Q$ for the surface of pairs $(Y,l)$ where $l$ is a direction of triple contact with $X$ at $Y$, including $l\subset X$. It is given by the binary quadratic of the second fundamental form on the projectivized tangent bundle.

* The quadratic is generically nonsingular. For instance along any geometric line $L\subset X$ the tangent-plane map to the pencil of planes containing $L$ is given by two binary quadratics without a common zero by smoothness of $X$. It is separable of degree two. The derivative in the line direction is thus generically nonzero. The line direction is isotropic for the quadratic, whose polarization with that direction is nonzero by this derivative, proving nondegeneracy there. A geometric line at every good reduction can also be obtained by specializing any one in characteristic zero using the proper Grassmannian. There are only finitely many lines since the normal bundle of a line in a smooth cubic surface is $\mathcal O(-1)$.
* $Q$ is smooth. Near a pair with $l=L\subset X$, the four coefficients of $F|_l$ in a local frame are étale coordinates on the Grassmannian. The tangent kernel is $H^0(L,N_{L/X})=0$. The equations $F|_l=c\,u_Y^3$, with $u_Y$ a linear form on $l$ cutting out $Y$, thus give local coordinates $Y$ along the line and $c$ transverse to it. Off the lines one gets an étale cover by adjoining a cube root of $c$, an open of the Fano surface of the smooth cubic threefold $F=z^3$ as in `mastergeo.tex`. Smoothness of the Fano surface here follows also from the differential on line charts. The three normal quadratic derivatives on a line in that threefold have no common zero by smoothness, so their span contains a base-point-free pencil. Products of that pencil with binary linear forms span the four cubics, since two relatively prime binary quadratics have no linear syzygy. This gives the full derivative rank.
* The discriminant has an odd valuation. The determinant of the second fundamental form is a section of $K_X^{\otimes2}\otimes\mathcal O_X(6)=\mathcal O_X(4)$, so its nonempty zero divisor has a component of rank one generically. Indeed rank zero requires the tangent plane section to be three lines through the point, a finite locus since the lines are finite and no plane section can contain a repeated line. For the latter observation, a plane tangent along a line contradicts the varying tangent-plane map above. Near a rank-one point the local equation of $Q$ is a square root of the local discriminant after a change of frame. Smoothness forces a simple zero there. The rational discriminant $D$ differs by a square from the discriminant in any local frame. In speaking of valuations of homogeneous forms on $X$, divide by the corresponding power of any nonzero rational linear coordinate. The even degree of $D$ and the degree divisible by three of each $t_\pm$ make the resulting classes independent of this normalization. In particular adjoining $\sqrt D$ gives a genuine quadratic function field.
* Over the generic point of a line $L$, the two directions are distinct. One gives $L$ and the other is not contained in $X$ since distinct lines only meet at finitely many points of $L$. On the first sheet $t_+$ has order one modulo three and $t_-$ has order zero modulo three. This follows from the coordinate $c$ above, since $F(w)$ for any representative of the specified direction changes by a cube upon rescaling or adding a multiple of $Y$. The opposite sheet gives the swapped pair. These valuations prove independence of the two cubic classes over the quadratic function field.

All these valuation statements persist after pullback by $Y_P$. At a generic point of an indicated divisor choose a smooth preimage as in Section 1. A local equation of the divisor then has order one at a component of the pullback dominating that divisor, by smoothness. This proves odd valuation after pullback of the discriminant. For the two cubic classes use the same argument after base change to $Q$, which preserves smoothness of the map. The quadratic base change is integral at its generic point by the discriminant argument. At the generic points of the lines $Q\to X$ is étale, so the components used there are on the closure of that generic quadratic pullback. Rescaling $Y_P$ changes $D$ by a square and $t_\pm$ by cubes. Thus on the open $G(Y_P)\ne0$ adjoining $\sqrt D$ and then the two cube roots gives a geometrically integral étale cover of degree $18$.

## 3. Arbitrary unramified local data

For a prime $p$ choose a quadratic étale algebra $E/\mathbb F_p$, a trace-zero basis element $\omega$ with $\omega^2=\delta\in\mathbb F_p^\times$, and a unit $c_0\in E^\times$ representing the desired class. The choice of basis means $1,\omega$ is a basis, including in the split case. Over $\mathbb F_p$ use the thirty-two parameters for $Y_P$ together with $r,\nu$ and the two scalar coordinates of $z\in E$. Impose
$$
 \delta r^2=D(Y_P),\qquad
 F\big((-B+r\omega)U+2A V\big)=c_0z^3\ \text{ in }E,\qquad
 \nu G(Y_P)=1 .
$$
The middle equation is two scalar equations and the coefficients are evaluated at $Y_P$. Over the algebraic closure these equations are precisely the preceding cover, after rescaling the two cube-root variables by constants. Hence this closed affine variety is geometrically integral of dimension $32$. Its equation count is four, its ambient dimension is $36$, all degrees are at most $b+1$ with $b=60\cdot640=38400$, and its degree is at most $(b+1)^4$ by Bézout.

By the explicit affine Lang–Weil bound of [Ghorpade–Lachaud, Remark 11.3](https://arxiv.org/pdf/0808.2169#page=36) it has an $\mathbb F_p$-point for every prime above a computable absolute threshold. For example one can use
$$
 p>\left((b+1)^8+6\cdot2^4(4(b+1)+3)^{37}+1\right)^2.
$$
Put all primes up to this threshold in $S$, along with the previous exclusions. This dictates only existence and computability, with no practical size claim. The local values lift as required for any integer parameters with these residues. Indeed $D$ and both $t_\pm$ are units there, the quadratic algebra lifts by Hensel's lemma, and a unit cube class is determined by its residue for $p\ne3$.

Choose such parameters modulo each prime in $W$, including if necessary one extra inert prime to ensure a genuine quadratic field. To avoid finitely many specified fields, choose for each an additional prime outside the exclusions and its ramification, and prescribe the opposite splitting. Use the Chinese remainder theorem to write the simultaneous residue conditions as $\mathbf u=\mathbf u_0+M\mathbf v$, where $M$ is the product of all prescribed primes. The polynomial
$$
 g(\mathbf v)=G\big(Y_P(\mathbf u_0+M\mathbf v)\big)
$$
has degree at most $b$. It never vanishes modulo the prescribed primes and is a nonzero polynomial modulo every other prime outside $S$ by dominance and the choice of $S$. In particular it has no fixed prime divisor there, by the elementary polynomial zero bound over finite fields and $p>2b$.

## 4. Elementary uniform sieve

For completeness, suppose $g$ is a nonzero integer polynomial of degree at most $b\ge1$ in a fixed number $m$ of variables, nonzero as a polynomial modulo every $p\notin S$, where all these primes exceed $2b$. Its bad fraction $\rho(p)=\#\{g=0\bmod p\}/p^m$ is at most $b/p$. Extend $\rho$ multiplicatively to squarefree products. The following argument gives a value with at most
$$
 R=4(120b+6)(b+1)
$$
prime factors outside $S$, counted with multiplicity, independent of the coefficients of $g$.

In a box $[1,T]^m$ let $z=T^\kappa$ with $\kappa$ fixed below. Split the primes at most $z$ outside $S$ into bands
$$
 z^{2^{-j-1}}<p\le z^{2^{-j}},\qquad j=0,1,\ldots .
$$
Only $O(\log\log T)$ bands are nonempty. In each band $\sum\rho(p)\le C=6b$. Indeed if the lower endpoint is $y\ge2$, put $r=\lfloor\log_2 y\rfloor$. The interval $(y,y^2]$ is covered by $(2^i,2^{i+1}]$ for $r\le i\le 2r+1$. The product of primes in a dyadic interval divides $\binom{2^{i+1}}{2^i}\le 4^{2^i}$, whence their reciprocal sum is at most $2/i$. Summing gives at most six. Smaller bands contain no relevant primes.

In band $j$ let $m_j$ be the number of primes dividing the value, and let $I_j$ indicate $m_j=0$. With $s=5C$, take $U_j,L_j$ the alternating sums $\sum_{a=0}^h(-1)^a\binom{m_j}{a}$ cut off at $h=2(s+j)$ and $h+1$, respectively. Then $0\le I_j\le U_j$ and $I_j\ge L_j$ by the binomial identity. Telescoping gives
$$
 \prod I_j\ge\prod U_j-\sum_j(U_j-L_j)\prod_{i\ne j}U_i.
$$
In the independent model in which each prime divides with probability $\rho(p)$,
$$
 \mathbb E U_j\ge \prod_{p\text{ in band }j}(1-\rho(p))\ge e^{-2C},
 \qquad
 \mathbb E(U_j-L_j)\le\frac{C^{2(s+j)+1}}{(2(s+j)+1)!}.
$$
The sum of the defect ratios is at most $e^{2C}\sum_{a\ge10C}C^a/a!<1/2$, using $a!\ge(a/e)^a$ and the geometric bound on the tail. Thus the right side has independent-model expectation at least $\tfrac12 e^{-2C\cdot \#\mathrm{bands}}$, bounded below by a fixed inverse power of $\log T$.

Every expanded monomial tests divisibility by a squarefree integer
$$
 d\le z^D,\qquad D=\sum_{j\ge0}(2(s+j)+1)2^{-j}=4s+6=120b+6 .
$$
Its probability in the integer box is $\rho(d)+O_m(d/T)$ by counting residue classes, for $d\le T$. Each $d$ occurs with absolute coefficient at most one plus the number of bands, since within each product of band sums a subset of primes is chosen at most once. Consequently the total expectation error is $O_m((1+\log\log T)z^{2D}/T)$. Take $\kappa=1/(4D)$. The error tends to zero faster than the preceding lower bound. For large $T$ there is an integer value with no prime divisor outside $S$ at most $z$. It is nonzero once there is at least one sieved prime. Its absolute value is at most $T^{b+1}$ when $T$ is large relative to the coefficients. Therefore at most $(b+1)/\kappa=R$ prime factors outside $S$ can occur, with multiplicity. Only the threshold on $T$ depends on those coefficients.

Apply this to the polynomial of Section 3. At the resulting integer parameters take $H=\mathbb Q(\sqrt D)$ and $t=t_+$. The point $Y_P$ and the direction $w_+$ give the displayed line. The integer $N$ is the norm of $t$, and the quadratic discriminant divides $4D$. Away from $S$ the total count of prime factors of the product of discriminant and norm is bounded by that of $g$. This proves the result.

## Scope and next test

The forward implication is a necessary condition on every soluble surface, including the exceptional decomposition cases. The upper bound concerns prime counts. The sieve threshold and hence the locations of these primes can depend on an unknown rational point. Even an algorithm deciding every individual $(H,t)$, as in [the fixed-twist note](effective.md), does not decide whether at least one such bounded-support pair exists. A further implication would need uniform control of those infinitely many prime choices, or an obstruction that rules out every such choice. The local prescription at arbitrarily many additional primes also shows that excluding finitely many unramified patterns cannot suffice unless all the other possibilities have been addressed.
