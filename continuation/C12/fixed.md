# C12. A rational variation over one fixed field with uniformly bounded extra support

This is independent of the second-digit calculations. It starts with any one admissible seed, for example [support.md](support.md), and allows one further field choice of degree prime to three **before** commencing a family of variations. The field can have prime degree and split every previously specified place. All subsequent parameters and probe sets use that same field. The size of the field, the fixed exceptional set and the bound below may depend on the seed and the prescribed finite splitting data. The bound does not depend on the number, locations, orders or precisions of subsequent probes.

## 1. A pullback that splits all future support

Let $k$ be a number field, $A$ a finite Galois-stable set of nonzero finite points of $\mathbf P^1$, and $C/k$ a finite Galois field containing their coordinates. Additional finite splitting data may be included in $C$. Let $\Sigma$ be any finite set of places of $k$. There exist

* a field $k_*/k$ of arbitrarily large prime degree, disjoint from $C$ and split completely at all places of $\Sigma$,
* a rational function $z=P(u)/Q(u)$ over $k_*$ of degree $n=[C:k]$, with $z(0)=0$,

such that every geometric point over $A$ is simple, finite and has field of definition **exactly** $Ck_*$ over $k_*$.

To construct it put $G=\operatorname{Gal}(C/k)$, choose a nonzero primitive element $\alpha\in C$, and let $q$ be its monic minimal polynomial of degree $n$. Take pairs of polynomials $P,Q$ of degree at most $n$ in $u$, with $Q$ monic of degree $n$, $P(0)=0,\ Q(0)\ne0$. Require each $P-aQ$, $a\in A$, to have degree $n$ and simple roots. These are open conditions, containing the degenerate **constant** choice $P=0,Q=q$. Mark the roots of $P-aQ$ by $x_{a,g}$, $g\in G$, with distinct markings for a fixed $a$. Use the descent action
$$
                   h:(a,g)\longmapsto(ha,hg).
$$
This defines a finite étale cover of the parameter open. Over $C$ it is the product of the ordered-root covers for the different $a$, with the indicated permutation descent. For a literal equation over $k$, take one $C$-variable $x_a$ for each $a\in A$ in a fixed $k$-basis of $C$, impose $P(x_a)-aQ(x_a)=0$ coefficientwise, and require the $n$ numbers $g(x_{g^{-1}a})$, $g\in G$, to be distinct for each $a$. Base change to $C$ gives the independent root coordinates with the displayed labeling. No disjointness of roots for **different** $a$ is required at this point.

There is a $k$-rational point on this smooth cover at $P=0,Q=q,\ x_{a,g}=g\alpha$. On the component through this point the further condition $\operatorname{Res}(P,Q)\ne0$ is dense open: the étale projection is open and coprime pairs are dense in the underlying affine parameter space. A smooth rational point lies on a unique geometric component there, defined over $k$. By §2 move from this point into that open after the stated field extension. For the resulting map, distinct $a$ have disjoint fibres. An element of $G=\operatorname{Gal}(Ck_*/k_*)$ fixing any marked preimage must then fix its $a$, and by the distinctness within that fibre it must fix its free index $g$. Thus it is the identity, as asserted. This step is why a complete common splitting field, not just the original field of the branch value, can be forced.

## 2. Moving the marked point with split local fields

Here are details of the elementary moving argument used above. On a smooth variety over a number field with a rational point $O$, and a dense open on its component, choose an integral curve through $O$, smooth there, meeting that open. For example use étale coordinates at $O$ and a general line through the image: a nonzero function vanishing on the unwanted closed set has a first nonzero homogeneous term in the completed local ring, and one chooses a direction where that term does not vanish. Take the component through $O$, normalize and complete to a smooth projective curve $D$ of genus $g$ with the rational point $O$. Only finitely many points of $D$ need be excluded.

For each prescribed completion $k_v$, the complete linear system $|mO|$ has a divisor of $m$ distinct $k_v$-points avoiding these exclusions for all sufficiently large $m$. When $g=0$ this is immediate. Otherwise, for the sum of $g$ Abel images $P_i\mapsto [P_i-O]$, choose $g$ points in an arbitrarily small neighborhood of $O$ giving invertible differential. Indeed the tangent lines of the Abel images there span, since otherwise a nonzero regular differential vanishes on the whole neighborhood. Use the inverse function theorem to obtain an open set $V$ of sums from such tuples in the compact local Jacobian group. For $h\in V$ there are arbitrarily large $N\ge3$ with $-(N-1)h\in V$, by recurrence of integer multiples to zero in a compact group. Use $N-1$ sums equal to $h$ and one equal to $-(N-1)h$, and append copies of $O$ up to $m\ge Ng$. The total sum is zero. It can be maintained while perturbing off all diagonals and forbidden coordinates: for any one or two coordinates there is a spare disjoint block with invertible differential, solving for that block after small variations. Thus each equality has empty interior in a small open of the smooth fibre. A finite union of these closed sets can be avoided. The resulting divisor is linearly equivalent to $mO$ over $k_v$. Nearby sections retain their distinct split zeros. The same argument works at infinity and even allows all zeros to be chosen in a fixed neighborhood of $O$, with the required threshold depending on that neighborhood.

Take a prime $m$ above these thresholds, larger than $2g$, $3$, $[C:k]$, and any other desired fixed disjointness degree. Choose a function $h_m$ with unique pole of order $m$ at $O$, by Riemann–Roch. At one further good finite place where the curve, $O$, and this section have good integral models and its leading coefficient is a unit, take the target section $1+\pi h_m$, with $\pi$ a uniformizer. All zeros specialize to $O$, with local equation $t^m+\pi(\text{unit})=0$ in a parameter $t$. The valuation $1/m$ forces any zero to have field degree at least $m$ locally. This property persists under sufficiently close approximation. Approximate all these local sections by one rational section using the finite-dimensional space $H^0(D,\mathcal O(mO))$, avoiding its finitely many proper subspaces of sections vanishing at excluded points. Its divisor is one closed point of degree $m$, splitting at all prescribed places. Its residue field is the required $k_*$. The explicitly chosen prime degree ensures disjointness from $C$.


## 3. The same twist family and the same elliptic pair

Take $k$ now to be a field carrying an admissible seed of support.md, and $K=k(\zeta)$. Use the actual input coordinates of the seed on (3) or (4) of result.md. Those identities still hold over the current field. Choose a general affine $k$-line in $q,s$ through them at $z=0$; keep the free scalar $l$ of the second chart fixed. The three homogeneous output forms $f_1,f_2,f_3$ restrict to degree $3,3,6$ polynomials, simple and disjoint over an algebraic closure. In fact the geometric components are the hyperplanes and nonsingular quadrics of support.md §4, with the base point off all components. Bad directions for the line form proper closed sets, by the ordinary discriminant of the restrictions and avoiding the pairwise intersections by projection from the base point. Take $A$ to consist of all these roots, and $C/k$ to contain them, $K$, the rotations, any prescribed finite initial action through the desired precision and any other chosen finite Galois data. Use §1. Set $K_*=Kk_*$ and $C_*=Ck_*$.

At $z=P(u)/Q(u)$ substitute the **homogeneous** inputs, e.g. $q=q_0 Q(u)+q_1 P(u)$ and likewise for $s$, normalizing $P,Q$ by a simultaneous scalar so that $Q(0)=1$. This gives a family over $k_*$, with exactly the seed at $u=0$. In both charts scaling the inputs only changes the twist by a cube, transporting the points by the standard identification. The product of the pulled-back output forms
$$
                     W(u)=\prod_i f_i(P(u),Q(u))
$$
is a $k_*$-polynomial of degree $12n$, simple with nonzero constant and leading coefficients. Its roots have precisely the free Galois action of §1. The norm form $D\bar D$ in the second chart counts the two conjugate factors separately in this product.

Enlarge a fixed finite set $S$ on $k_*$ to cover all seed exceptions, places over three, bad reduction, nonunit constants and leading coefficients, denominators, discriminants, all ramification in the chosen finite data, and all needed finite old places. Take all places over each affected rational prime. Outside $S$, any prime with a nonunit output in primitive homogeneous coordinates has a simple residue root of $W$. Frobenius fixes that root and hence a geometric root, since the roots remain distinct. By §1 Frobenius is the identity on $C_*/k_*$. This proves:

* All new twist support outside $S$ splits completely in the same prescribed finite field $C_*$.
* At a good prime outside $S$ split completely in $C_*$, one can select any of the three outputs and make that output alone have any prescribed positive order. Use a simple lifted root of the selected factor and perturb by precisely that order. In the conjugate-output case use the specified $K_*$-component. This is an open local condition.
* At the fixed places take $u$ sufficiently close to zero. Thus the old twist is retained locally up to cubes, and the two actual elliptic points and any fixed finite division comparisons are retained through any specified precision. This includes compatibility (15) when it held at the seed: take the division ratio of (16) with the same constant phase. The ratio of the parameter functions before and after is near one. At new places the good or split-ramified comparison of relative.md §1 applies.

Every specialization in the stated open with those fixed local comparisons therefore has a genuine exchanged pair and an everywhere locally Kummer common first class. This follows directly from (6) of result.md and the vanishing of all rotations at any new ramification. There are arbitrarily many distinct twist classes, by selecting a new split prime with order one outside the union of all previous supports. This argument requires no extra field changes after §1.

One may alternatively reduce the moving support to just the first two outputs. Replace $q,s$ by $w q_0,w s_0$ with $w=1+\sqrt{-3}\,z$. The third output of either chart is multiplied by $N(w)^3$, hence fixed modulo cubes. In the first chart the two moving outputs are $\operatorname{Im}(U_0 w^3)$, $\operatorname{Im}(V_0 w^3)$. In the second they are $U_0 w^3+\bar V_0\bar w^3$ and its conjugate. Each is a homogeneous binary cubic and the two are disjoint and simple by nonvanishing of the third output of the seed. Choose the parameter at infinity off their roots by a fractional linear change fixing zero. Apply §1 to these six roots only. At a nonunit of $N(w)$ away from $S$, primitive coordinates force both moving outputs to be units, and the third output order is a multiple of three. This smaller variation cannot supply a new third-output probe.

## 4. Uniformly bounded additional primes

Fix the field and the polynomials of §3. Outside $S$ one can prescribe any finite collection of the new split ramified primes there, to arbitrary finite local precision. In addition one can bound the number of **all other** ramified primes by a constant depending only on the fixed family. We include the elementary sieve argument because the independence from the size of a later prescription matters.

Use $u=1/x$ so that large positive rational increments of $x$ approach the seed at infinity. Write $W^*(x)=x^{\deg W} W(1/x)$. Its leading coefficient is a fixed nonzero constant. Clear denominators over $k_*$ once, enlarge $S$ for them and the leading coefficient, and include all places over rational primes up to $2D^2+2$, where $D=[k_*:\mathbf Q]\deg W$. At fixed finite places take $x$ sufficiently near the local pole giving $u$ close to zero. At prescribed new places take the desired local conditions using reciprocal coordinates (all selected roots are nonzero). At every other place over the same rational primes as these probes impose an integral value with unit $W^*$, possible since the residue field is large. Use approximation and congruences to take
$$
                        x=x_0+a m,\qquad m\in\mathbf Z,
$$
where $x_0$ is integral outside $S$, and $a$ is a positive rational integer supported on the fixed and prescribed rational primes, divisible enough to preserve all the finite conditions. The integer polynomial obtained by the norm of $W^*(x_0+am)$ and clearing denominators supported on $S$ has degree $D$. Its leading coefficient is a unit away from the fixed and prescribed primes. At any other rational prime $p$ it has at most $D$ roots modulo $p$. These root-count hypotheses are uniform over all the progressions.

By §5 there are arbitrarily large positive $m$ with at most $R(D)$ prime divisors of the value outside the fixed and prescribed rational primes, counted with multiplicity. Every as-yet unprescribed support prime on $k_*$ divides that integer norm, so their number is at most $R(D)$. This count uses the integral polynomial at places outside the fixed and prescribed sets, where $x$ is integral. There is no dependence on the size or precision of the probe list. The progression may have to run extremely far, which is immaterial to existence.


## 5. A small sieve proof

Let $F\in\mathbf Z[x]$ have degree $D\ge1$, and suppose $\mathcal E$ contains all primes $\le2D^2+2$ and all primes dividing the leading coefficient. Write $\rho(p)\le D$ for the number of roots at a remaining prime. We prove the assertion of §4 with a constant $R(D)$ independent of $F,\mathcal E$.

For $1\le m\le X$, sieve the primes $p\le z=X^\delta$ outside $\mathcal E$, in blocks
$$
                  z^{2^{-j-1}}<p\le z^{2^{-j}},\qquad j\ge0.
$$
There are $O(1+\log\log z)$ nonempty blocks. In each,
$\sum \rho(p)/p\le A_D$ for a fixed constant. For a direct bound, the primes in $(N,2N]$ divide ${2N\choose N}\le4^N$, hence number at most $N\log 4/\log N$ for $N\ge2$. Summing the reciprocal-prime bounds on dyadic intervals between $Y$ and $Y^2$ gives a uniform constant for $Y\ge2$, by summing $O(1/j)$ over the corresponding dyadic indices. Smaller blocks are harmless.

For a block let $e_{j,l}$ be the $l$-th elementary symmetric sum of its indicators $1_{p\mid F(m)}$, with $e_{j,0}=1$. Take $h_j=h+j$, and put
$$
 U_j=\sum_{l=0}^{2h_j}(-1)^l e_{j,l},\qquad
 B_j=e_{j,2h_j+1}.
$$
By the alternating binomial partial sums the no-divisor indicator $I_j$ is between $U_j-B_j$ and $U_j$. Since $U_j\ge I_j\ge0$, telescoping gives
$$
                    \prod I_j\ge \prod U_j-\sum_j B_j\prod_{i\ne j}U_i.
$$
In the independent model with probabilities $\rho(p)/p$, every block has no-divisor probability at least $\exp(-2A_D)$ and
$$
 \mathbb E B_j\le A_D^{2h_j+1}/(2h_j+1)! .
$$
Choose $h=h(D)$ so the sum over all $j\ge0$ of these last bounds times $\exp(2A_D)$ is below $1/2$. By independence between blocks the expected lower polynomial is then at least $\tfrac12\prod_j\mathbb E U_j$, hence $\gg_D(\log X)^{-O_D(1)}$.

The actual sum of each monomial for $1\le m\le X$ differs from $X$ times its independent expectation by at most $\rho(d)=\prod_{p\mid d}\rho(p)$, by the Chinese remainder theorem, with $d$ the squarefree product in that monomial. Every such $d$ satisfies
$$
       d\le z^{\sum_{j\ge0}(2h+2j+1)2^{-j}}=z^{4h+6}.
$$
Take $\delta=1/(3(4h+6))$. Then $d\le X^{1/3}$ and $\rho(d)\le\sqrt d$ since $p>D^2$. Each $d$ occurs at most once in each of the $O(1+\log\log X)$ products. Thus the total error is $O(X^{1/2}(1+\log\log X))$, dominated by the main term. There are arbitrarily large $m\le X$ with no sieved prime divisor. Discard the finitely many zero values. For large $X$ depending on the fixed polynomial in this progression, $|F(m)|\le X^{D+1}$, so there are at most
$$
                              R(D)=(D+1)/\delta
$$
prime factors with multiplicity outside $\mathcal E$. The threshold is not claimed uniform in the progression; $R(D)$ is.

## 6. Arithmetic scope

This does **not** supply the primary stopping theorem. The extra primes are split in $C_*$ and their count is uniformly bounded, but their mutual cubic residue symbols, as well as the symbols between them and the prescribed probes, are uncontrolled. They can still contribute new Selmer classes. Moreover the finite field $C$ was chosen before $k_*$, so one cannot assume it contains the splitting fields of all the classes subsequently arising over $k_*$.

There is nevertheless a uniform linear consequence. At a good new split scalar place with zero fixed first derivative $B$, the local mixed graph is multiplication by the common scalar $\tau$ on each of the three directions. If the current first Selmer is restricted to classes unramified at all unprescribed extra places, the codimension cost in the full first Selmer over $K_*$ is at most $6R(D)$: at most two places of $K_*$ per prime of $k_*$, and at most three inertia coordinates per place. Each such restricted class then vanishes locally at these scalar places because the graph is transverse to the unramified subspace. For a projected $P$-test the analogous bound is $4R(D)$ and for a scalar test $2R(D)$. These are bounded costs independent of the size of a later prescribed list, not vanishing statements.


## 7. A uniform first-Selmer bound for arbitrarily many probes

Choose $C$ to split the untwisted first derivatives of the two elliptic factors and the mixed factor in addition to all preceding fixed data. Let $S$ also denote its lift to $K_*$. Write
$$
       H_S=H^1(G_{K_*,S},\mathbf F_3),\qquad d_S=\dim H_S .
$$
This space is finite, for example by Kummer theory, the finite class group and finite generation of the $S$-units. Its dimension is fixed **after** the field choice and **before** any new probe list. At every fresh prime of scalar ramification all three local first Kummer spaces are the common scalar line $\langle\tau\rangle$ tensored with their respective kernels, since $B,\psi$ vanish there.

For any number $m$ of prescribed new split primes impose any one nonzero output order modulo three at each, but leave the choice of leading unit free. There is a simultaneous choice of these units and of a parameter from §4 such that the scalar space
$$
 H_{\rm rel}=\{y\in H^1(K_*,\mathbf F_3):\
   y_v\in\langle\tau_v\rangle\text{ at fresh scalar ramification},
       \ y_v\text{ unramified at every other }v\notin S\}
$$
satisfies
$$
 \boxed{\qquad \dim H_{\rm rel}\le d_S+2R(D),\qquad
                  \dim S_W\le 3(d_S+2R(D)).\qquad}                  \tag{50}
$$
Here $S_W$ is the full mixed first Selmer on the one resulting twist. The bounds for $S_P,S_e,S_\Sigma$ are respectively two, one and one times the scalar bound. These hold without any rank parity or Sha hypothesis.

For the proof write $Q$ for the $2m$ places of $K_*$ over the prescribed primes. For each pair take a tame inertia generator and a Frobenius lift at one member, and their conjugates at the other. The scalar slopes
$$
                      d_i=\tau(\operatorname{Fr}_i)/\tau(I_i)
$$
are the same at both members since the character of the scalar term is odd under conjugation. Each is freely prescribable in $\mathbf F_3$. Indeed the prescribed prime splits in the cyclotomic field, the output has a simple local root, and the leading unit of the local parameter can be varied through all residue cube classes. In (3)–(4) the corresponding exponent in the twist is a unit modulo three; its other factors are locally fixed units up to cubes after fixing the order. Changing the leading unit varies the unramified part through all characters with unchanged nonzero inertia. These are independent open conditions for the different primes.

Consider $H_{S\cup Q}=H^1(G_{K_*,S\cup Q},\mathbf F_3)$, before any further support is chosen. Its map to inertia coordinates has kernel $H_S$. Take a linear section on the image $V\subset\mathbf F_3^{2m}$, and let $A:V\to\mathbf F_3^{2m}$ give the Frobenius values of this section. Extend $A$ by any linear map on a complement. The polynomial
$$
                  \det(A-\operatorname{diag}(d_i I_2)_{i=1}^m)
$$
has degree at most two in each $d_i$, with coefficient one on $\prod_i d_i^2$. It has a nonzero evaluation over $\mathbf F_3$: a polynomial of degree at most two in each variable vanishing everywhere is zero by repeated one-variable interpolation. Choose the units to realize such an evaluation. On the classes of $H_{S\cup Q}$ satisfying the new graph equations at $Q$, projection onto $H_S$ along the chosen section is injective. Indeed a class from the section would require $Ax=\operatorname{diag}(d_i I_2)x$, forcing $x=0$.

Now impose these units in §4. Requiring a class of $H_{\rm rel}$ to be unramified at the additional support costs at most $2R(D)$ independent conditions, and then it lies in the just-bounded subspace of $H_{S\cup Q}$. This proves the scalar estimate. Every mixed coordinate belongs to $H_{\rm rel}$, as do the indicated projected coordinates, proving (50). If the units at $m_0$ probes have to be fixed in advance, omit their $2m_0$ graph equations in the determinant argument, equivalently allow those places into $S$. This costs at most $2m_0$ more in the scalar bound.

One cannot conclude from (50) that the rank bound is one, or that the additive classes of $H_{\rm rel}$ are supported entirely on the fixed field $C_*$. In particular the cost from the unprescribed primes remains even when the determinant is invertible.
