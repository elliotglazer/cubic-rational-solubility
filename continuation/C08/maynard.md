# C08 • Simultaneous weighted tests on a fixed array of binary cubics

This is a conditional finite-array lemma for the fixed-$\gamma$ construction of result.md and spin.md. It uses the divisibility distribution of [C07/level.md](../C07/level.md) §1, with the hypotheses on prime-element weights there. The lemma below is a variant of Maynard's multidimensional Selberg sieve. All the moment computations used are included. Only one two-prime event per moment is needed. The lemma does not provide a joint distribution of two two-prime events.

## 1. Data and parameter order

Let $[k:\mathbf Q]=n$, and let $Q_i$ be a fixed list of $h$ pairwise nonproportional irreducible binary cubic norm forms on a rank-two lattice over $k$. We allow their coefficients to have been multiplied by constants, and their inputs changed by nonsingular $k$-linear transformations. For instance take
$$
      G_a(\tau)=G(\rho_a\tau),\qquad
      H_b(\tau)=H(\tau/d_b),\qquad
      P_{ab}=P(\rho_a d_b).
$$
Only the $G_a,H_b$ are on this list. All the $P_{ab}$ are already fixed. Write $X$ for the scale of $\tau$ at every archimedean place. Use smooth boxes and fixed finite patches with normalized expectation $\mathbb E_X$, over the original lattice. Shrink the patches to keep the relevant archimedean linear factors away from zero on the scaled box. Include in the fixed places all bad primes of the forms, all their pairwise resultants, every norm at most $W$, and the prescribed patches. We only test at the remaining primes, called good below. At such a prime $v$ put $q=Nv$,
$$
       E_{iv}=1_{Q_i(\tau)=0\bmod v},\qquad
       g_i(v)=(\rho_i(v)(q-1)+1)/q^2,\qquad
       h_i(v)=g_i(v)/(1-g_i(v)),
$$
where $\rho_i(v)$ counts projective roots. Each $g_i\ll 1/q$ is the exact additive density including the origin. At a single prime the intersection for any two distinct forms is the origin, of density $1/q^2$.

Take $z=X^{\delta n}$ and $R=X^{\theta n}$ with $\delta,\theta>0$ small. Let $L_i$ denote genuine survival of $Q_i$ at all good primes of norm at most $z$. For a distinguished form $b$ we may replace $L_b$ by a nonnegative two-prime weight $T_b$ supported on $L_b$. Write $m_b$ for its mean, assumed $\asymp1/\log X$ for the fixed data. This is the scale after the dyadic sum and multiplicity normalization in [C07/marked.md](../C07/marked.md) §3. Use the following version of the input level estimate. On multiplying by $T_b$, the expectation of any linear combination of squarefree tests on other forms of level $X^{\lambda n}$ equals $m_b$ times its independent finite-prime expectation, conditioned at each good prime of the test on $E_{bv}=0$, with additive error $O_A((\log X)^{-A})$ for any fixed $A$. At each modulus $d$ the sum of the absolute coefficients is bounded by a fixed divisor power times a fixed log power. In this statement $m_b$ may also be an asymptotic main term with arbitrary log savings. A centered signed weight for which the same input holds with main term zero is treated separately in §4.

The parameters must satisfy
$$
                2\theta+C_r s\delta<\lambda                         \tag{1}
$$
for a sufficiently large absolute $C_r$ depending only on a fixed bound $r$ for the number of detected indices, and $s$ a sufficiently large initial sieve order. In the unweighted problem one may take any sufficiently small absolute $\lambda$ by elementary residue counting. Indeed each modulus lattice has covering radius $O((Nd)^{1/n})$ by balancing ideals using units or by the ideal norm bound and the successive minima. Smooth box counts then have relative error $O(X^{-1+\lambda})$ per residue. Tests against $T_b$ use the smaller allowed level. The parameters $\theta,\delta$ can be different. We take $h$ sufficiently large that
$$
                        \theta h^{-1/2}<\delta .                     \tag{2}
$$
The fields, $h$, and all the forms are fixed before $X$ tends to infinity. Uniformity in changing fields is required only for the exponent if bounding the number of fresh primes independently of the field. All error thresholds for $X$ can depend arbitrarily on the fixed data.

## 2. Weight and local second moment

Use a nonnegative bounded Riemann integrable $F$ supported on $0\le t_i\le h^{-1/2}$ and $\sum t_i\le1$, continuous except on a finite union of smooth faces. Choose its values on the faces to preserve these bounds. Put
$$
 \mathcal L(\tau)=\sum_{\boldsymbol d}
  F\!\left(\left(\frac{\log Nd_i}{\log R}\right)_{i\le h}\right)
  \prod_i\prod_{v\mid d_i}\frac{g_i(v)-E_{iv}}{1-g_i(v)} .              \tag{3}
$$
Sum over tuples of good ideals with squarefree product. Put
$$
  I(F)=\int F^2,\qquad
  J_A(F)=\int_{\boldsymbol t_{A^c}}
              \left(\int_{\boldsymbol t_A}F\right)^2 .
$$
All integrals are on nonnegative coordinates. Extend $h_i$ multiplicatively to squarefree ideals, with zero weight at the excluded primes. Define $c_i$ by
$$
     \sum_{Nd\le y}\mu^2(d)h_i(d)=c_i\log y+O(1).
$$
To verify this, the series with local factors $1+h_i(v)q^{-s}$ is the Dedekind zeta function of the cubic root field at $1+s$ times an Euler series absolutely convergent for $\Re s>-1/2$. The coefficient of $q^{-1-s}$ agrees up to $O(q^{-2-\Re s})$, since roots count the relative degree-one primes. The finite omissions change only the finite factors. Convolution with the elementary ideal counting theorem proves the formula by partial summation. Equivalently that theorem follows from lattice counts in the finitely many ideal classes on a unit fundamental region. In particular $c_i>0$. If $V_i(z)=\prod_{q\le z}(1-g_i(v))$ over good primes, the ordinary number-field Mertens estimate gives
$$
                     V_i(z)\sim e^{-\gamma_{\rm E}}/(c_i\log z).
                                                                    \tag{4}
$$
Here $\gamma_{\rm E}$ is Euler's constant. This follows also by taking the ratio with the cubic-field Mertens product, using the same absolutely convergent correction at zero.

Let $A$ be a set of at most $r$ detected indices. Use the weight $\mathcal L_A$ obtained by substituting $E_{iv}=0$ in (3) whenever $i\in A$. By (2) it equals $\mathcal L$ on joint survival of these indices. In the independent finite-prime model, condition on absence at every index of $A$ for the primes used in (3). Write $Z_A$ for the mean square of $\mathcal L_A$ in this model. Then
$$
 Z_A=(\log R)^{h+|A|}
       \left(\prod_{i\notin A}c_i\right)
       \left(\prod_{i\in A}c_i^2\right)
       \bigl(J_A(F)+O_{h,F}(e_W)+o(1)\bigr),                         \tag{5}
$$
where $e_W=\sum_{Nv>W}(Nv)^{-2}$ and $o(1)$ is for $X\to\infty$ at fixed data.

Here are details concerning relative errors. In the square of (3) each prime can occur in either copy at one slot. An undetected factor alone has conditional mean $O_r(q^{-2})$, because conditioning excludes probability $O_r(1/q)$ and overlaps cost $q^{-2}$. Two such factors in different slots have product mean $O_r(q^{-2})$. Two in the same slot have product mean $h_i(v)+O_r(q^{-2})$. A detected factor is just $h_i(v)$. The main sum thus uses identical ideals in the two copies at every undetected slot, and independent ideals in both copies at each detected slot. One can ignore collisions among the resulting $h+|A|$ independent ideal variables, at the same error. Indeed any exceptional local term or collision costs $O_h(q^{-2})$, and its total contribution after discarding the simplex condition is bounded by
$$
    O_{h,F}(e_W)\prod_{i\notin A}\prod_{q\le R}(1+h_i(v))
              \prod_{i\in A}\prod_{q\le R}(1+h_i(v))^2.
$$
Expand the product of the exceptional factors to see this even for multiple exceptional primes. Formula (4) gives precisely the outer scale of (5), with constants independent of the extra fixed omissions. Finally the one-variable partial sums converge on scaling by $c_i\log R$ to Lebesgue measure on bounded intervals. The joint sums therefore give $J_A(F)$, including the shared undetected coordinates. In particular $\mathbb E_X\mathcal L^2$ is (5) with $A=\varnothing$.

## 3. Combining rough survival with the weight

Let $B$ be empty or a singleton $\{b\}\subseteq A$, and let $D=A\setminus B$. Set $m_\varnothing=1$, $m_B=m_b$ for the singleton. With the weights stipulated in §1, for $I(F),J_A(F)>0$ one has
$$
 \frac{\mathbb E_X\left[\mathcal L^2\prod_{i\in D} L_i
                                      \prod_{b\in B} T_b\right]}
      {\mathbb E_X\mathcal L^2}
  = \frac{J_A(F)}{I(F)}\,m_B
         \prod_{i\in A}(c_i\log R)\prod_{i\in D} V_i(z)
       \left(1+O_r(e^{-c s\log s})+
                       O_{h,F}(e_W)+o(1)\right).                    \tag{6}
$$
The constants of the second error can depend on the displayed integrals. For any fixed $h$ all such errors can be made arbitrarily small by choosing $W$ large, provided the enlarged collection of omitted primes still admits the desired fixed patches.

First replace $\mathcal L$ by $\mathcal L_A$ on the support of the detected weights. Divide primes up to $z$ into blocks with logarithmic endpoints $\log z/2^j,\log z/2^{j+1}$. At each prime the forbidden event is the union of the $D$ events. Use the even upper Bonferroni polynomial of order $2s(j+1)$ in each block, and the product of these uppers minus the sum of one upper-minus-lower difference times all the other uppers for the lower bound. Each monomial of the joint approximation has level at most $z^{C_r s}$, so (1) suffices after multiplication by the weight square.

To see that the coefficient bound from §1 holds, expand (3) in the actual divisibility indicators only. Every unused prime in any slot of an ideal contributes a factor $O(1/q)$, so summing all such possible primes gives only a fixed log power. Those used have coefficients bounded by an absolute constant. Multiple assignments of a prime to slots and copies, including the sieve monomial, only cost a fixed constant per prime depending on $h$. A product of distinct local tests at a given prime either vanishes under the primitive restriction, or is the origin test, which is handled by direct lattice counting. This proves the required divisor bound independently of the number of blocks (in the lower bound an exceptional term uniquely identifies the block exceeding its even order). Thus all upper and lower polynomial averages can be evaluated in the independent model, with negligible additive error. For $B=\{b\}$ work throughout with the local measure conditioned off the $b$ lines.

We justify the relative sieve error in this model, since the weight can use primes from the same blocks. For a fixed monomial in $\mathcal L_A^2$, at prime $v$ write $Z_v$ for its random local factor, including $Z_v=1$ if the prime does not occur. Let $D_v$ denote the forbidden event, $\beta_v$ its probability under the indicated measure. Write
$$
       u_v=\mathbb E Z_v,\qquad
       d_v=\mathbb E(Z_v 1_{D_v})-u_v\beta_v .
$$
For used primes $d_v\ll_r q^{-2}$, and $d_v=0$ at unused primes. Indeed all detected factors are constants, and the undetected events meet the forbidden lines only at the origin. The elementary bounds $|Z_v|\ll1$, $\mathbb E|Z_v|\ll1/q$ at used primes then give this assertion, also for pairs of random factors.

For any multilinear block polynomial $U$ the exact expectation of $U$ times the monomial within the block is
$$
       \sum_J (\partial_J U)(\boldsymbol\beta)
                   \prod_{v\in J}d_v\prod_{v\notin J}u_v .
$$
This follows by expanding in the centered variables $1_{D_v}-\beta_v$. Every derivative appearing has absolute value $\le\prod_{v\ \mathrm{in\ block}}(1+\beta_v)=O_r(1)$, since the sum of the forbidden probabilities in a block is bounded by a fixed constant. For the empty derivative the upper value differs from block survival by $O_r(e^{-c s(j+1)\log(s(j+1))})$ and the same bound holds for the upper-minus-lower difference. These estimates follow from bounding the $m$th elementary symmetric sum by $(\sum\beta_v)^m/m!$. The block survival is bounded below by a positive constant depending only on $r$ if $W$ is large. In using these uniform block bounds one can take $W$ past the fixed Mertens thresholds, or bound the root sums blockwise directly by Mertens in the finitely many cubic fields.

For the product upper the nonempty derivative terms cost at most $C_r^{|J|}$ relative to the true survival and bring an exceptional $O_r(q^{-2})$ for each member of $J$. For the sum of upper-minus-lower terms, blocks not touched by $J$ still give the summable factorial bound, and at most $|J|$ touched blocks use the bounded derivative estimate. Thus the total relative exceptional cost is $O_{h,F}(e_W)$ by the product argument of §2. The terms with $J$ empty give the block survival factors up to relative $O_r(e^{-c s\log s})$. Their remaining average is (5), since using $\mathbb E Z_v$ instead of its conditional expectation off $D_v$ again changes only the $O_r(q^{-2})$ exceptional terms. Finally
$$
                  \prod_v(1-\beta_v)
                     =(1+O_r(e_W))\prod_{i\in D}V_i(z)
$$
by the disjoint-line calculation. This proves (6). The same proof with separate survival cutoffs works for an upper bound on a product of several distinguished two-prime indicators, by replacing them by their necessary roughness conditions. It gives only an upper bound in that use.

## 4. Signed tests and angular size

For a complex test $T_b'$ with $|T_b'|\le T_b$ suppose the level estimate of §1 holds with main term zero. Then in (6) with $T_b'$ in the numerator the right side without its final parenthesis is an upper bound for the absolute value after multiplication by
$$
                      O_r(e^{-c s\log s})+O_{h,F}(e_W)+o(1).          \tag{7}
$$
Indeed use the upper polynomial to obtain the zero main term, and bound the replacement error by the upper-minus-lower polynomial against $T_b$. When $D$ is empty no such error is needed. For an ordinary linear combination of induced characters one must check the actual zero main term on each fixed compatible ray. A positive weight supported on a prescribed conjugacy class with no such cancellation does not imply the signed hypothesis.

One useful $F$ has, uniformly for $|A|\le r$ as $h$ increases,
$$
             \frac{J_A(F)}{I(F)}
                     =(1+o_h(1))\left(\frac{\log h}{4h}\right)^{|A|}.
                                                                    \tag{8}
$$
Take $m=\sqrt h$, $a=2\log m$,
$$
     f(u)=1_{0\le u\le m}/(1+a u),\qquad
     F(\boldsymbol t)=1_{\sum t_i\le1}\prod_i f(h t_i).
$$
Without the simplex constraint the ratio is exactly
$\bigl((\int f)^2/(h\int f^2)\bigr)^{|A|}$, giving (8). The truncation costs $o_h(1)$ relatively. In the remaining integral the $h-|A|$ shared coordinates $h t_i$ have independent law proportional to $f^2$. Their means are
$$
   \frac{\log(1+am)+(1+am)^{-1}-1}{a(1-(1+am)^{-1})}
                         =1/2+o(1)
$$
and their variances are $O(m/a)$. The other coordinates cost at most $r m=o(h)$ in either of the sums tested against $h$. Chebyshev's inequality proves the assertion.

For example normalize by $\mathcal L^2$ as a probability measure, additionally by a single positive $T_b$ if desired, and take $h_G$ undistinguished $G$ indices with $h_G\asymp h$. The mean count of rough successes is then
$$
       (1+O(e^{-cs\log s})+o_h(1))
           \frac{e^{-\gamma_{\rm E}}\theta}{4\delta}
                             \frac{h_G}h\log h                         \tag{9}
$$
when $W,X$ are taken sufficiently large after $h$. Its variance divided by the square of its mean is at most $O(e^{-cs\log s})+o_h(1)$ for fixed $\theta,\delta$. These statements use (6) with up to two extra detections. For a family of phases $\omega_i(\tau)$ of modulus at most one suppose $T_b\omega_i\overline{\omega_j}$ satisfies the centered signed assumption for every $i\ne j$. Then the normalized second moment of $\sum_i L_i\omega_i$ divided by the square of (9) is bounded by the same expression by (7). More generally the sum can include arbitrary constant coefficients of modulus at most one. It need not obey the estimate for coefficients depending on the additional prime factors of $G_i$.

For equal phases on a three-element group, the application is by additive characters. For $r_0$ target coordinates over $\mathbf F_3$ there are $3^{r_0}-1$ nontrivial Fourier modes. Given a common unknown target one may take the triangle inequality on the expected absolute Fourier sums. If
$$
                  3^{r_0}\bigl(C e^{-cs\log s}+o_h(1)\bigr)^{1/2}
                         < 1/2,                                      \tag{10}
$$
then the expected count hitting even an arbitrary common target (a function of $\tau$) is at least half the mean in (9) divided by $3^{r_0}$. This follows by Fourier inversion pointwise, multiplying each Fourier sum by a unit depending on the target. The constant and exponent in the error can be taken independent of $r_0,h$ when the *same* exponent $\lambda$ and uniform moment majorant apply to every Fourier mode. In particular $r_0=O(s)$ is permissible if (1) is available at a level independent of $r_0$. No condition of independence between different rows' prime factorizations is asserted here.

## 5. What is conditional in a use for the branch

If the $P_{ab}$ have been fixed first, with disjoint supports in a column and the compatibility of spin.md, then the second variation in spin.md (5) can be read with the roles of the two norm inputs exchanged. For the mixed comparison one would take $T_b$ on $H_b$, and the Fourier mode of the differences coming from $P_{ab},P_{a'b}$ in that column. At the formal group level the last commutator in spin.md is invisible to the product abelianization over the input cubic field and changes the desired reading. The mixed root fields depend on a single *linear combination* of the old sign classes for a single Fourier test. A precise implementation still needs normalized input and local lift compatibility, as well as descent of the cochain reading with the chosen lifts in [C07/level.md](../C07/level.md) §3.

For this use there are three separate issues.

1. The old patches, the prescribed $\rho_a,d_b$ and their norm-prime supports must permit the single mixed comparison, with all the old signs fixed. The lemma assumes a finite array. It does not choose those elements.
2. A bounded number of additional congruence levels or sieve variables can be accommodated in (1), and the moment statements for the *upper* sieve on $G$ alone hold without the exponential error (7) when the signed test is present. The large-divisor rank estimates of [C07/quadric.md](../C07/quadric.md) for actual factors of $G$ do not follow from (6). Any use of their major arcs with (3) must recheck the local densities of every new divisibility event.
3. Success with a common target does not imply success with an arbitrary row-dependent target. For instance let $Z_{ac}$ be independent uniform elements of $\mathbf F_3$, and let $\omega_{abc}$ encode the trit $Z_{ac}+1_{b=a+c}$ on finite additive index sets. The trits are perfectly independent over $a$ for each column $(b,c)$. If the additional $ac$ test asks for $Z_{ac}=-1$, simultaneous success with trit zero then forces $b=a+c$. Thus one cannot freely change the matching condition in an argument based solely on these column moments, even under perfect marginal independence.

In particular this is a step toward controlling the mixed symbol alongside roughness, and a separation of that problem from choosing a basis of moving $G$-evaluations. It is not yet a simultaneous specialization result.
