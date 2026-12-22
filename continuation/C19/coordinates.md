# An exact support threshold and explicit diagonal counterexamples

This note isolates the distinction between the local Kummer, compatibility and finite-support quantifiers. It is independent of the other C19 proofs, including the Brauer–Manin hypotheses they use. Its tests involve **only projective coordinate ratios**. They do not assert the line-unit or Brauer tests of [compatible.md](compatible.md).

## 1. The threshold over the rationals

Let $X\subset\mathbf P^3_{\mathbb Q}$ be a cubic surface and use a coordinate chart where all four coordinates are nonzero. For a tuple of local points $P_v$ in this chart write $x_{i,v}=X_i(P_v)/X_0(P_v)$, $i=1,2,3$. Suppose for every $n\ge1$ there are $c_{i,n}\in\mathbb Q^\times$ with
$$
                    x_{i,v}/c_{i,n}\in\mathbb Q_v^{\times 3^n}
                           \quad\text{for every }v.
$$
If the set of primes where some $x_{i,q}$ is a nonunit is finite, then $P_3$ has rational coordinates. Indeed put
$a_i=\prod_q q^{\operatorname{ord}_q x_{i,q}}$.
The valuation congruences imply $c_{i,n}/a_i\in\mathbb Q^{\times3^n}$, since the only rational units are signs. Thus $x_{i,3}/a_i$ belongs to $\bigcap_n\mathbb Q_3^{\times 3^n}=\{1,-1\}$. This proves the assertion.

Equivalently put
$$
          s_m=\#\{q:\text{some }\operatorname{ord}_q x_{i,q}
                                       \not\equiv0\bmod m\}.
$$
Along $m=3^n$ these sets increase to the entire nonunit support, so boundedness of their sizes suffices. The converse for existence follows from any rational point in the chart. To avoid omitting points on coordinate hyperplanes, one may take the disjunction over 35 fixed charts. Use the seven forms $X_0+jX_1+j^2X_2+j^3X_3$, $j=0,\ldots,6$. Any four are a basis by Vandermonde and at least four are nonzero at any point. This gives an exact rational-solubility criterion even without smoothness. It still has an unbounded-support existential quantifier and is not a decision procedure.

There is a variant for the large-prime conclusion of [moving.md](moving.md). Suppose the coordinate classes exist at all powers of each sufficiently large prime, with finite nonunit support as above. Choose $p\equiv-1$ modulo $4\cdot3\cdot5\cdot7\cdot11\cdot13\cdot17\cdot19$ sufficiently large by Dirichlet. Then $x_{i,p}=a_i\zeta_i$ with $\zeta_i\in\mu_{p-1}$. Write $p-1=2N$, so every prime factor of $N$ exceeds 20. Removing the odd-order factors of the three $\zeta_i$ preserves the cubic equation: any rational linear relation of length at most twenty among $N$-th roots of unity has its coefficients adding to zero. To see this, for $q\mid N$ group the terms by exponent modulo $q$ relative to $\mathbb Q(\mu_{N/q})$. If $q^2\mid N$ the extension has degree $q$, and if $q^2\nmid N$ the sole relation among powers of $\zeta_q$ is their full sum. Since fewer than $q$ terms occur, in both cases each grouped coefficient vanishes. Induct on $N$. Applying this to the at most twenty cubic monomials with signs absorbed into the rational coefficients gives a rational point. In both variants genericity of the local tuple from [moving.md](moving.md) rules out finite nonunit support already for any one nonconstant rational function: its value at a suitable $p$ would be a rational number times a root of unity.

## 2. An explicit incompatible interchange of quantifiers

Use the Cassels–Guy cubic
$$
             5x^3+9y^3+10z^3+12t^3=0 .                              \tag{1}
$$
It is everywhere locally soluble but has no rational point, as proved by [Cassels–Guy, Mathematika 13 (1966), 111–120, and the independent Brauer computation of Kresch–Tschinkel, §9, (9.4)](https://arxiv.org/pdf/math/0612665#page=21).

**Finite levels.** For every $m\ge1$ there exist three distinct arbitrarily large primes $q_1,q_2,q_3$ such that
$$
       5X^{3m}+9q_1^3Y^{3m}+10q_2^3Z^{3m}
                        -12(7q_3)^3T^{3m}=0                         \tag{2}
$$
has a local solution in four units over every $\mathbb Z_p$ and a real solution with no zero coordinate. It has no rational point since the substitution
$(x,y,z,t)=(X^m,q_1Y^m,q_2Z^m,-7q_3T^m)$
would give one on (1). Thus the coordinate-ratio congruence test succeeds at **every finite modulus**, with just three new primes beyond 7. This assertion needs no compatibility of the choices for different moduli.

To prove it, (1) has local solutions with every coordinate a unit except that $t$ has valuation one at 7. At 2 use all coordinates one modulo two and lift $x$. At 3 take $y=z=t=1$, so $x^3=-31/5\equiv1\bmod9$, a unit cube in $\mathbb Q_3$. At 5 take $(1,1,1,2)$ as residues and lift $y$. At 7 take $(1,-1,-1,7)$ and lift $x$. At all other primes $p\equiv2\bmod3$ use bijectivity of cubing and $t^3=-2$, $x=y=z=1$. For $p\equiv1\bmod3$, $p\ge13$, Cauchy–Davenport on the four scaled nonzero-cube sets gives all residues as sums, since $4(p-1)/3-3\ge p$. Hensel applies. At the real place use $(1,1,1,-\sqrt[3]2)$.

Put $d=3m$, and choose the local solutions just indicated at all primes up to $(d^2+1)^2$. Their ratios divided by $1,1,-7$, respectively, are units. By CRT and Dirichlet choose each $q_i$ larger than the cutoff in the prescribed unit classes modulo local $m$-th powers at these primes. The power subgroups are open even above $m$. This gives the desired local solutions of (2) at the old places. Away from this set each new prime dividing a coefficient has the other three coefficients nonzero modulo it. A diagonal equation of degree $d$ in the three unit variables has a solution with all three nonzero by §3. Set the remaining variable to one and lift. Elsewhere use the four-variable assertion of §3. This proves (2).

## 3. The numerical bound and sample certificates

For a prime $p$, put $r=\gcd(d,p-1)$. For $s=2,3$ and $a_i\in\mathbb F_p^\times$, count solutions to $\sum_{i=1}^s a_i X_i^d=1$ in nonzero variables. Expand the nonzero-root counts by the $r$ multiplicative characters of order dividing $r$, extended by zero at zero including the trivial character. The all-trivial term is $p-2$ or $p^2-3p+3$, respectively. Each other Jacobi sum has magnitude at most $p^{(s-1)/2}$. Indeed expand the additive equation by additive characters. The zero-frequency term is zero if some character is nontrivial. At nonzero frequency each nontrivial Gauss sum has magnitude $\sqrt p$ and each trivial one magnitude one. The resulting outer Gauss sum contributes at most $\sqrt p$ before division by $p$, giving the bound. The Gauss magnitude follows by squaring and using character orthogonality. Thus the three-variable homogeneous diagonal has a solution with all coordinates nonzero for $p>(d^2+1)^2$, and the four-variable one already for $p\ge r^3+2$. We use smooth lifting where $p\nmid d$.

The exact check [coordinate_check.py](coordinate_check.py) verifies the following small examples of (2).
$$
\begin{array}{c|c|c}
3m &(q_1,q_2,q_3)&\text{individual primes checked}\\\hline
9 &(11,13,17)&26\\
18&(89,103,251)&143
\end{array}
$$
The program handles the primes dividing coefficients or $d$ and every remaining prime below the sharper bound $r^3+2$. Each certificate gives unit residues modulo $p^{1+2v_p(d)}$ and verifies the strict Hensel inequality for a partial derivative with a unit coefficient. All other primes are covered by the count above.


## 4. Compatibility at every order with arbitrarily slow support growth

For (1) one can choose **one** tuple of local points with compatible global classes at every positive integer modulus. For any nondecreasing function $g:\mathbb N\to\mathbb N$ tending to infinity, one can require $s_m\le g(m)$ for all sufficiently large $m$. In contrast $s_{3^n}$ cannot remain bounded by §1. This is an exact separation for growth as a function of the modulus, with no new conjectural input.

Take a divisibility sequence $1=m_0\mid m_1\mid\cdots$ cofinal in all integers. At stage $j$ keep the coordinate representatives $c=(c_1,c_2,c_3)\in(\mathbb Q^\times)^3$ giving the local ratios modulo $m_j$-th powers at a finite frozen set, with valuations there equal to the actual ratio valuations. The coefficients are units at every unfrozen finite prime. Start with $(1,1,-7)$, fixing the points from §2 at $2,3,5,7,\infty$. Freeze also enough places to be above the §3 cutoff outside the finite set for the present degree $3m_j$, with integral unit witnesses. At each step first enlarge the frozen set to include all primes below the cutoff for $3m_{j+1}$, and the next unfrozen place. At newly added primes use integral unit witnesses for the current modulus, supplied by the four-variable count and Hensel. At the initial step the explicit §2 points also suffice for any such enlargement.

Write $d=m_{j+1}/m_j$. At the frozen finite places choose units $u_{i,v}$ with $x_{i,v}/c_i=u_{i,v}^{m_j}$. Choose three distinct new rational primes $q_i$ arbitrarily large, in the classes of these units modulo local $d$-th powers by CRT and Dirichlet. Replace
$$
                              c_i\longmapsto c_i q_i^{m_j}.
$$
The frozen ratios are now correct modulo $m_{j+1}$-th powers. The real signs are unchanged, and the old finite valuations are unchanged. At $q_i$, the three remaining coefficients in the diagonal equation
$$
      5X^{3m_{j+1}}+9(c'_1)^3Y^{3m_{j+1}}+
      10(c'_2)^3 Z^{3m_{j+1}}+12(c'_3)^3T^{3m_{j+1}}=0
$$
are units. Use the three-variable count of §3 and Hensel with the other variable one. This gives an actual point of (1) having valuation $m_j$ in ratio $i$ and zero in the other two. Freeze the three new places too. All later changes are by appropriate powers, so the representatives give the claimed compatible system, with one fixed point at each place. The primes can exceed any prescribed successive thresholds.

To obtain the growth bound, choose increasing $B_j\to\infty$ with $g(B_j)\ge1+3(j+1)$ and choose $m_j$ divisible by every positive integer up to $B_j$, as well as by $m_{j-1}$. For $B_{j-1}<m\le B_j$, every prime introduced **after** step $j$ has boundary valuation divisible by $m$. Thus $s_m\le1+3j\le g(m)$ for $j\ge2$, as required.

## 5. The same mechanism for general varieties

Let $X/\mathbb Q$ be any smooth geometrically integral projective variety of dimension at least two in $\mathbf P^N$. Choose a general rational coordinate system. Its hyperplane sections $D_0,\ldots,D_N$ can be made smooth geometrically integral with pair intersections transverse and nonempty, and with each pair intersection having a geometric point away from the other sections, by Bertini applied successively. Suppose $X$ has a point over every completion. For the open where all coordinates are nonzero, the same assertions of §4 hold with $N$ primes per step and an arbitrary prescribed finite set of open points. Conversely the analogue of §1 holds on this chart with the same proof using the prime three.

Here are the replacements for the diagonal counts. On the open, adjoining $m$-th roots of all $N$ coordinate ratios gives a geometrically connected cover by the separate primitive inertia vectors at $D_i$, $i\ge1$. Along a transverse point on $D_i$, $i\ge1$, at any chosen positive valuation the leading-coefficient map from the punctured normal bundle has full geometric Kummer monodromy. The normal coordinate supplies the $i$-th basis vector and each intersection with $D_j$ away from the other components supplies the $j$-th modulo that vector, for $j\ge1$, $j\ne i$. Thus every unramified angular adjustment is possible, after a fixed cutoff for each modulus by twisting, Lang–Weil and Hensel. This is the argument of [odd.md](odd.md), §3, with zero missing rows. There are no further conditions on the coordinate congruences from these new primes.

Initially freeze all bad and small places, choosing arbitrary open points when not prescribed. Set each rational representative to the product of the old primes to the prescribed local valuations and give it the same sign as its real ratio. Off this fixed set the first modulus one has integral witnesses. The induction of §4 now applies without change using the preceding cutoffs. In particular for each individual modulus exactly $N$ fresh primes suffice outside a fixed set independent of the modulus. This is optimal for suitably chosen prescribed points, even if new valuation vectors are not restricted to single coordinates. Indeed at a prime divisor $p\mid m$, choose $N$ independent ordinary $\mathbb Z/p$-characters and large old places where their Frobenius readings form the identity matrix. Such characters are given by independent degree-$p$ cyclotomic subextensions of prime conductors $1\bmod p$, and Chebotarev gives the places. Include their ramification in the old set. Vary the old valuations at the corresponding coordinate hyperplanes, giving an arbitrary diagonal on the old $N$-by-$N$ pairing matrix. Its determinant can be made nonzero exactly as in [twenty.md](twenty.md), §5. Each extra prime contributes an outer product of rank at most one. Reciprocity proves necessity of $N$ for those prescribed data.

This last theorem refers only to the chosen coordinate ratios. The counterexamples of §§2–4 show why replacing the larger line-unit and Brauer tests by these ratio tests loses arithmetic information.
