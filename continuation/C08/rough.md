# C08 • Two cubic norm planes and a third cubic with boundedly many primes

This note is conditional on the prime-weight and comparison estimates in `paper/normprimes.tex` and their small local sieve refinement in `notes/reverse-twonorm.md` §2. The new step is a multiplicative character estimate on the **product of the two inputs**. It gives a positive-power sifting range for a third binary cubic, even when all three cubics are irreducible. No uniform prime theorem beyond the polylogarithmic congruences in the cited inputs is required.

## 1. Claim

Let $k$ have degree $n$ and $K/k$ be quadratic. Fix two binary cubic norm forms $P(v),H(t)$ over $k$ in coordinates $v,t\in K$, with the hypotheses, fixed local data, Frobenius conditions and product compatibilities of normprimes:product, separately for each. Fix an irreducible binary cubic $G(z)$ over $k$ on the same quadratic space. Use integral coordinates away from a fixed sufficiently large finite set $S$, including the bad primes of all three forms, their discriminants and the quadratic algebra. Prescribe the input neighborhoods inside the open where $P(v)H(t)G(vt)\ne0$. No compatibility of $G$ with Frobenius conditions is assumed. At small unprescribed places one can take units away from the finitely many forbidden directions. The set $S$ and the fixed local conditions need not vary with the height.

There is a constant $\epsilon>0$ such that at comparable archimedean heights $N$ one can have simultaneously

* the two prescribed new prime factors for each of $P,H$;
* every new prime of $G(vt)$ of absolute degree one, occurring to order one, distinct from all four norm primes and of norm at least $N^\epsilon$.

Consequently the number of new primes of $G$ is bounded, with an upper bound $6n/\epsilon+O(1)$. The constant $\epsilon$ is not required to be effective. More precisely the construction gives $\gg N^{4n}(\log N)^{-C}$ distinct pairs for a fixed $C$. It does **not** give an exact number of primes, their quadratic signs or their individual Frobenius classes. We use $vt$ rather than $v\bar t$ only for simplicity, since the coordinates of the second input can be conjugated initially.

## 2. Input weights and the small tests

Write $L=\log N$, $Z=L^J$ with $J$ sufficiently large and fixed before the scale exponents of normprimes. Use the notation $A,B,T,R$ there separately on each norm plane, with $AB\asymp N$ and fixed archimedean patches. The scales may differ by fixed factors. In particular choose the factors so that corresponding prime norms in the two planes have disjoint size ranges. The two ranges in each plane already have different power sizes.

For each input $v$ use the nonnegative weight $a(v)$ from pairs of the two prime weights $F(a)P(b)$ with $ab$ the element of its norm plane and with the first variable $a$ good in the first-minimum test of normprimes:eq6. Use $b(t)$ on the second plane in the same way. Here $P(b)$ in the source denotes a prime weight, distinct from the binary cubic $P(v)$ in our notation. Counting compact archimedean patches and the separate prime ideals of the two sizes gives
$$
            a(v),b(t)\ll L^2.
$$
Indeed the prime of the larger size fixes the ideal of the first factor and its archimedean patch then permits boundedly many unit associates. Include in each weight the condition of being a unit in the quadratic algebra at every good prime of norm $\le Z$. These are at most two forbidden lines in each plane modulo each such prime, with the origin alone in the inert case. In particular, by the small-test estimate, $\sum a(v)\gg N^{2n}(\log L)^{-C}$. All points are primitive in the quadratic coordinates off $S$, since a common prime divisor would give a cube divisor of the binary norm form.

For fixed $v$ in this support let $E_{\mathfrak p}$ be the event $G(vt)\equiv0\bmod\mathfrak p$ for good $\mathfrak p$ of norm $\le Z$. On $t$ these are at most three lines besides the origin. Let $U_0,L_0$ be the upper and lower Bonferroni polynomials of normprimes:eq6 for the survival of the $E$-tests. Thus the upper is the product over dyadic-log blocks of even upper truncations, and the lower subtracts the sum of one upper-minus-lower block times the other uppers. Every monomial is a test modulo a squarefree ideal of norm $\le Z^{C_1}$. The absolute coefficients are bounded by a fixed constant, as the upper-minus-lower monomial has exactly one block above the even cutoff. For these choices we need
$$
 A_-:=\sum_{v,t}a(v)b(t)L_0(v,t)
     \gg N^{4n}(\log L)^{-C},\qquad
 A_-\le A_+:=\sum_{v,t}a(v)b(t)U_0(v,t)\ll A_- .               \tag{1}
$$

Here are details for the comparable upper and lower bounds, in addition to the small-sieve argument of reverse-twonorm §2. Apply that argument on the $t$ plane for each fixed $v$. In the rough model $Q$ for the second factor of $t$, combine the intrinsic roughness tests with the unit tests on $t$, calling this set $F_0$. Work first on each good plane of its first factor, before the content test on the second. Each good first factor is a unit at the small sieve primes, so multiplication identifies its plane with the same binary plane there. The local counts of $F_0$, of the $E$-tests and of their unions are therefore independent of this first factor. They are $O(1/N\mathfrak p)$ with all survival densities positive. Overlap of two lines is counted only once.

Compare the products of upper and lower $E$ polynomials times exact $F_0$ survival to the product of the **combined** local survival densities. On each small block the pointwise error from $E$ truncation is bounded by $D_i=U_i-L_i$. Bound the product errors by
$$
                    \sum_i D_i\prod_{j\ne i} U_j.
$$
Retain $F_0$ survival on the other blocks, replacing $1_{F_0}U_j$ there by the upper for combined survival plus $D_j$. On the distinguished block discard $F_0$. Above $Z$ use upper blocks for $F_0$ alone. The independent residue means of the $D_i$ are bounded by $C^{m_i}/m_i!$ for the block truncation orders $m_i$. The combined survival means are bounded below by a constant on every block. The relative error is therefore as small as desired for a sufficiently large fixed initial order. The combined survival itself has upper and lower bounds of constant ratio by the same block argument. This proves comparability to one common product for the upper and lower on the good planes. The product, after the intrinsic normalization of $Q$, is at least a fixed power of $(\log Z)^{-1}$ by Mertens. The lattice errors cost fixed powers of $Z$ and $R$ times $(\log B)^{4n}T^{-1/2}$ as in normprimes:eq6. The content tail is harmless for the lower because $L_0\le1$, and may be omitted in the upper. The weights in the first factor have sufficient mass on good planes as in that proof.

The comparison $P-Q$ in normprimes:eq11 works on each monomial, also including the small tests for being a unit in the quadratic algebra by expanding them with the same block bounds. More explicitly for the latter tests sandwich their exact survival by upper and lower polynomials, controlling the extra error by the same sum of block differences with upper polynomials on the other blocks, including those for $E$. For the signed lower use $|L_0|\le U_0+\sum_i D_i\prod_{j\ne i}U_j$. Thus only polylogarithmic moduli occur. The test on a first factor being good can be dropped in the Cauchy upper bound, and each monomial test on the product remains a cylinder in the cross-product calculation. The restricted total variation bound normprimes:eq10 applies. As there, take the exponent in $R=T^\delta$ small and then the exponent in $T$ large compared to every fixed exponent of $Z$. This absorbs the losses of the finite polynomial expansions. These estimates give (1) conditionally on the stated inputs, uniformly in the angles of $v$.

## 3. Elementary character estimate

For a good squarefree ideal $q$ of $k$ define
$$
       U_q=(\mathcal O_K/q\mathcal O_K)^\times/
                          (\mathcal O_k/q)^\times .
$$
For each prime $\mathfrak p$ the order is $N\mathfrak p\pm1$. The group is the set of unit projective directions in the quadratic algebra. If $f$ is squarefree, a character of $U_f$ nontrivial at every component prime is primitive on the full unit group modulo $f\mathcal O_K$. At a split prime this follows from its form $\theta(x/y)$, nontrivial on both factors. At an inert prime it is immediate. Extend characters by zero on nonunits.

For arbitrary coefficients $c(v)$ supported in a fixed fractional lattice in a box of size $O(N)$,
$$
 \sum_{N f\le Q}\ \sum_{\theta\bmod U_f}^{*}
       \left|\sum_v c(v)\theta(v)\right|^2
                    \ll (N^{2n}+Q^4)\sum_v|c(v)|^2.                \tag{2}
$$
The outer sum here is on good squarefree ideals and the star is as above. For a proof embed the lattice using a fixed integral basis, clearing fixed denominators outside the good primes. In normalized additive Fourier coordinates modulo $f\mathcal O_K$ the multiplicative characters are orthogonal and have squared norms at most one. Their expansions are supported on additive characters of exact conductor $f\mathcal O_K$, by summing a nontrivial multiplicative character on a residue-field factor. Bessel at each $f$ bounds the inner sum by the sum of squared additive exponential sums on these frequencies. The sets for distinct $f$ are disjoint. Two distinct frequencies up to these moduli have torus separation $\gg Q^{-2/n}$, since their difference lies in the fixed dual ideal times $(f_1 f_2)^{-1}$ and a nonzero representative has absolute norm $\gg Q^{-4}$ in the field of degree $2n$. This separation applies in fixed real lattice coordinates. For completeness, majorize the original coefficient box in the dual additive inequality by a constant times a product of squared sinc functions at scale $C\max(N,Q^{2/n})$, positive on the box. Its Fourier transform is supported in a box of reciprocal scale. Poisson summation then removes every off-diagonal for sufficiently large fixed $C$, and the diagonal costs $O(N^{2n}+Q^4)$. Duality proves (2).

Let $\rho_{\mathfrak p}$ be the number of unit projective zeros of $G$ modulo $\mathfrak p$ and $d_{\mathfrak p}=\rho_{\mathfrak p}/|U_{\mathfrak p}|$, extended multiplicatively on squarefree ideals. All coefficients of the normalized character expansion of the unit root indicator modulo $q$ have absolute value at most $d_q$, with constant coefficient $d_q$. For $A_q(\theta)=\sum a(v)\theta(v)$ and the analogous $B_q(\theta)$ from $b(t)$, the number of weighted pairs of units modulo $q$ satisfying $q\mid G(vt)$ is consequently
$$
                         \sum_\theta c_q(\theta) A_q(\theta) B_q(\theta).
$$
The same formula works with conjugation on the second input after conjugating the argument there.

Fix $0<\delta_1<2/3$, and let $D=N^{\delta_1 n}$. The total absolute contribution for all $Nq\le D$ of characters with primitive conductor $Nf>Z$ is
$$
 \ll_\eta N^{4n}L^{C_2}
              \left(Z^{-1+\eta}+D^{3+\eta}/N^{2n}\right)           \tag{3}
$$
for any sufficiently small fixed $\eta>0$. In fact write $q=fh$ and first fix $h$, restricting both coefficient arrays to units modulo $h$. For $Nf\asymp Q$ the remaining factor of $d_q$ besides $d_h$ is $O_\eta(Q^{-1+\eta})$. Apply (2) and Cauchy to the two arrays, using $\sum a(v)^2,\sum b(t)^2\ll N^{2n}L^4$. Sum on dyadic $Q$ above $Z$ and on $h$ with weights $d_h$. The latter sum is $O(L^{C})$ by Mertens. This yields (3), with $C_2$ independent of $J$. This is the gain furnished by the two independent inputs.

## 4. Positive-power sifting

For $Z<N\mathfrak p\le z=N^\epsilon$, test whether $v,t$ are units modulo $\mathfrak p$ and $G(vt)$ vanishes. Use Bonferroni upper and lower polynomials $U_1,L_1$ for survival of these tests. Take their blocks as in §2, terminating at $Z$ with a truncated block if necessary. Under independent probabilities $d_{\mathfrak p}$ their means differ by an arbitrarily small fixed multiple of
$$
                           V_1=\prod_{Z<N\mathfrak p\le z}(1-d_{\mathfrak p}),
$$
and the upper mean is at least $V_1$. Choose the initial large-block order sufficiently large in terms of (1) and then $\epsilon$ sufficiently small so all joint moduli of the two polynomials are at most $D$. This is possible since the first polynomials cost only fixed powers of $L$. The product $V_1\gg L^{-C}$ by Mertens, independently of the large-block order.

For either small polynomial $P_0=U_0,L_0$ and large one $P_1=U_1,L_1$ we have
$$
 \sum_{v,t} a(v)b(t) P_0 P_1
    =\left(\sum_{v,t} a(v)b(t) P_0\right)\mathbb E_d P_1
       +O(N^{4n} L^{-C_3}),                                      \tag{4}
$$
with $C_3$ any required fixed constant by choosing $J$ sufficiently large. To verify this expand the joint monomials with moduli $q=m b_1$, where $m$ has only primes up to $Z$ and $b_1$ only larger ones. Use (3) for all characters nontrivial on any large-prime component. Each joint modulus occurs with a bounded coefficient. All remaining terms, summing the small characters back, give exactly $d_{b_1}$ times the small root tests on the original pair, subject to both inputs being units modulo $b_1$.

The error of dropping this last coprimality is bounded by
$$
  \ll N^{4n} L^4\sum_m d_m
       \sum_{N b_1\le D}d_{b_1}
          \sum_{\mathfrak p\mid b_1}(N\mathfrak p)^{-1}
       \ll N^{4n} L^{C_4}/Z .
$$
Indeed the small root tests on two units occupy at most fraction $d_m$ of all residues, and failure of either large unit test at one $\mathfrak p$ has density $O((N\mathfrak p)^{-1})$. The Chinese remainder count is an upper bound up to a fixed factor in the original boxes, since the entire modulus has norm at most $D$, with $D^{1/n}=o(N)$. Packing in a residue coset of an extended ideal gives this bound. The last summation uses Mertens and $\sum_{N\mathfrak p>Z}(N\mathfrak p)^{-2}\ll Z^{-1}$. This proves (4). In particular no factor equal to the number of small polynomial terms is paid in (3) or in the last error.

A lower bound for the actual joint survival is $L_0U_1-U_0(U_1-L_1)$, by telescoping. Equations (1) and (4) give weighted mass $\gg N^{4n}(\log L)^{-C}V_1$. All choices of exponents can be made in order. The required absolute log saving and $J$ use only the fixed exponent bounds from Mertens, the uniform coefficient bound, and the chosen $\delta_1,\eta$. Choose the small polynomial orders and the norm-plane exponents next, then the large polynomial orders and finally $\epsilon$. The exponent $\epsilon$ can be decreased thereafter.

## 5. Primitivity and large factors

For a good split $\mathfrak p$, a nonunit primitive $v$ has just one vanishing component. The cubic $G$ must be nonzero on each coordinate axis of the split algebra away from finitely many primes. In fact a zero on an axis in characteristic zero would give a projective root over $K$ of a cubic irreducible over $k$. Thus, unless $vt$ vanishes in both components, a nonunit product gives no zero of $G$ at a good prime. At an inert prime all primitive elements are units. The pairs for which $vt$ is nonprimitive at any $N\mathfrak p>Z$ have weighted mass $O(N^{4n}L^4/Z)$. Indeed at a specified split prime one factor must vanish in each of the two different components. The number of elements in either box divisible by the chosen prime of $K$ is $O(N^{2n}/N\mathfrak p)$ by the norm packing bound, and such primes have norm $O(N^{2n})$. This proves the required roughness on discarding those pairs.

A prime of $P(v)$ outside $S$ has norm larger than a fixed positive power of $N$. At a fixed $v$ there are only two such primes. For a primitive product to give a common zero with $G$ the other input $t$ must lie on one of at most three lines modulo that prime. Fixing one coordinate and using packing on the other gives $O(N^n(1+N^n/N\mathfrak p))$ possibilities, with a power saving. The same argument applies to $H(t)$.

Finally write $z_0=vt$, of size $O(N^2)$. Each $z_0$ arises from $O_\eta(N^\eta)$ pairs for every fixed $\eta>0$, by counting divisors in $K$ and unit associates in the fixed balanced boxes. Here the archimedean conditions can be shrunk initially to keep each component away from zero. The elementary ideal divisor bound follows by absorbing each large prime power's divisor count into its norm to an arbitrary small exponent and bounding the finitely many small primes separately. For $e=1,2$ the primitive congruence $G(z_0)=0\bmod \mathfrak p^e$ puts $z_0$ on at most three lifted lines by separability. Each line lattice has covolume comparable to $(N\mathfrak p)^e$ and shortest nonzero length $\gg(N\mathfrak p)^{e/(3n)}$ by the norm of the nonzero cubic value. Its count inside the box is
$$
          O\left(1+\frac{N^{2n}}{(N\mathfrak p)^{e/3}}
                     +\frac{N^{4n}}{(N\mathfrak p)^e}\right).
$$
If there are two $k$-independent columns in the box the lattice has covering radius $O(N^2)$ by their multiples by an integral basis, giving the last term. Otherwise the points lie in one $k$-line and the shortest-vector bound gives the first two terms.

For $e=2$, sum over $N^\epsilon\le N\mathfrak p\ll N^{3n}$. This costs $O(N^{3n}+N^{4n-\epsilon})$ before the divisor and log factors. For $e=1$ sum only over primes of absolute degree at least two up to norm $O(N^{6n})$, using their count $O(X^{1/2})$ up to $X$. The cost is $O(N^{3n}+N^{4n-\epsilon/2})$. Both are negligible for sufficiently small divisor exponent. Dividing the remaining positive mass by the weight bound proves §1.

## 6. Application and gap

In the fixed-character construction of result.md take $P(v)=\operatorname{Im}(C\bar D v^3)$, $H(t)=\operatorname{Im}(D t^3)$, $G(vt)=\operatorname{Im}(C(vt)^3)$, with $w,\gamma$ independent. The four prime prescriptions for $P,H$ can be retained. All remaining primes of $G$ split the fixed cubic field of $\gamma$, since a root of its cyclic cubic splits its root field. Their number is now uniformly bounded and their valuations are one. This is still insufficient to identify the two scalar Selmer groups or the unrestricted lower test space. In particular, no uniform distribution for each of these primes in further fields follows from (3). The estimate does not assert that several searches with one common norm-plane input give a simultaneous prescribed pattern of these third factors.
