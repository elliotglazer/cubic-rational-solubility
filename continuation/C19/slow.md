# Arbitrarily slow growth of the support in full compatible descent

This strengthens and shortens [compatible.md](compatible.md). It uses its §§1–2 for notation and the finite simultaneous theorem of [finite-brauer.md](finite-brauer.md). After one initial finite application we need neither activation at a fresh prime nor a new collection of auxiliary places. All exponents can increase by arbitrary amounts in two steps.

## 1. The assertion

Let $X/k$ be a smooth cubic surface over a number field, $U$ its line complement and $z:U\to T$ the normalized rank-twenty unit evaluation. Prescribe local points of $U$ at a sufficiently large finite set $S$, with zero Brauer sums on $X$. For a tuple of actual local points in $U(k_v)$ write
$$
 s_m=\#\{v\notin S:\operatorname{ord}_v z(P_v)\notin m\Lambda\},
 \qquad \Lambda=X_*(T).
$$
At good places use the unramified valuation in geometric coordinates. The count does not depend on the chosen geometric prime. Let $g(m)\to\infty$ be any function, without a monotonicity assumption.

**Theorem.** All the conclusions of [compatible.md](compatible.md), §1, hold on a single tuple with
$$
                       s_m\le g(m)\qquad(m\gg 1).
$$
It can have infinitely many genuinely nonintegral places. These places can also be made arbitrarily sparse in norm. Every nonintegral place outside $S$ has valuation $a_v r_{L_v}$ at a single smooth boundary branch, with $a_v>0$, for the integral line column $r_{L_v}$. For every $m>1$ the compatible global class has a representative $t_m\in T(k)$ with **exact** prescribed valuations at the finite places in $S$, and with
$$
 \operatorname{ord}_v t_m =
 \begin{cases}
     \operatorname{ord}_v z(P_v) & v\notin S,\ m\nmid a_v,\\
     0 & v\notin S,\ m\mid a_v ,
 \end{cases}
$$
where $a_v=0$ at integral places. Thus the support counted for these representatives is exactly the visible support. Simultaneously every finite commutative étale torsor has globally matched evaluations and every Brauer class of $U$ has finitely many nonzero invariant readings with sum zero. The tuple is adelic on $X$, and need not be adelic on $U$.

More quantitatively put $b=\#(\mathcal L/G_k)$, where $\mathcal L$ is the set of lines. After a fixed initial step any jump from a current modulus $D$ to any multiple costs at most $4b$ new nonintegral places. For transitive line action this is at most four. The old local points remain fixed exactly while the modulus increases. No height bound is obtained.

## 2. One fixed collection of auxiliary places

Use the split-over-$B$ tori and exact sequence from [compatible.md](compatible.md), §2,
$$
               1\to T_A\to Q\overset{\pi}{\longrightarrow}T\to1,
       \qquad Q=\prod_{L\bmod G_k}\operatorname{Res}_{K_L/k}\mathbf G_m,
$$
where $B/k$ is the line field and $K_L=k(L)$. Fix the same leading coefficients $A_L$, with the local formula
$$
                   z(P_q)=\varpi_q^{a r_L} A_L\,\epsilon              \tag{1}
$$
at a distinguished degree-one place of $K_L$ over a good $q$, with $\epsilon$ a principal unit and $a$ any positive integer. Fix a finite subgroup $\mathcal C$ representing $\operatorname{Br}(U)/\operatorname{Br}_1(U)$ and let $D_*$ kill $\mathcal C$. Include in $S$ the fixed geometry and model exclusions of those notes. If necessary first enlarge $S$ by finitely many places admitting integral witnesses. All fixed exclusions may instead be included from the outset. Write $H=[B:k]h(B)$, where $h(B)$ is the class number.

For each of twenty basis columns prescribe **four** additional good places split in $B$, distinct even in rational residue characteristic across the entire list, with residue characteristics coprime to $H$. They can exceed any fixed lower bound. At each take a local point transverse to that line with valuation one, using (1). Fix the labels by choosing the geometric primes above these places. All $A_L$ are integral at them. These points can be prescribed before applying the finite theorem because the Brauer condition on $X$ is unaffected by good places. Colour two places of each column red and two blue.

There are bounds $R_p$ indexed by rational primes, zero except at finitely many $p$, with the following properties.

* For each auxiliary place $v\nmid p$, we have $v_p(Nv-1)\le R_p$.
* For every finite set of rational primes $I$, any integers $n_p\ge R_p$ for $p\in I$, and any $\sigma\in G_{K_L}$, one can write $\sigma=\sigma_1\sigma_2$ with both factors fixing $L$, and with
$$
      v_p(\chi_p(\sigma_i)^{f_i}-1)\le n_p
          \qquad(p\in I,\ i=1,2),                                  \tag{2}
$$
where $f_i$ is the order of the line action of $\sigma_i$.

Indeed the simultaneous cyclotomic image of $G_B$ contains an open product in $\widehat{\mathbf Z}^{\times}$, since it has finite index. Outside a finite set its factors are full and $p-1>[B:k]+1$. Take $\sigma_1=w\in G_B$, $\sigma_2=w^{-1}\sigma$, and let $f$ be the order of $\sigma$ on the lines. At each such large prime choose $\chi_p(w)\bmod p$ to avoid 1 and the at most $f$ solutions of $x^f=\chi_p(\sigma)^f\bmod p$. At each remaining prime the product contains an independent $1+p^{d_p}\mathbf Z_p$ factor with $d_p\ge2$. Choose $1+p^{d_p}$ or $1+p^{d_p+1}$ for $\chi_p(w)$. Their $f$-th powers have distinct distances from 1 with valuations $d_p+v_p(f)$ and $d_p+1+v_p(f)$, including at 2 by the binomial formula. At least one thus differs from $\chi_p(\sigma)^f$ modulo $p^{d_p+2+v_p(f)}$. Taking $R_p\ge d_p+1+v_p([B:k])$ suffices there. Enlarge finitely many $R_p$ for the first property.

Fix a starting modulus $D$ divisible by $D_*$, by every $p^{R_p}$ and by every prime of $H$. It may be as large as desired. Apply [finite-brauer.md](finite-brauer.md) at modulus $D[B:k]$, with exact valuations as in [twenty.md](twenty.md), §6. The finite set $S'$ of now-fixed points includes $S$, the eighty auxiliary positions, the twenty new ones, the primes above $D$ and the realization cutoffs at $D$. The resulting $t\in T(k)$ has at every finite place in $S'$ exactly the valuation of $z(P_v)$, is integral elsewhere, and at every $v\in S'$ satisfies
$$
             z(P_v)/t=h_v^D,\qquad h_v\in\pi Q(k_v).                  \tag{3}
$$
This last strengthening follows since $T(k_v)/\pi Q(k_v)$ is killed by $[B:k]$. The sum on each member of $\mathcal C$ is already zero over $S'$.

These conditions are the induction hypotheses. One may always enlarge $S'$ by any finite set, fixing integral witnesses to the current modulus at the added places. Indeed the full geometric Kummer monodromy on $U$ gives the uniform integral realization beyond the cutoff, as in [odd.md](odd.md), §3. The local $D$-th roots are integral and in $\pi Q(k_v)$ by smooth lifting and Lang's theorem. The extra $\mathcal C$-readings are zero.

## 3. The simultaneous Frobenius choice

Given a multiplier for $D$, partition its prime powers into two groups, one avoiding all the red residue characteristics and the other avoiding all the blue ones. This is possible by their distinctness. Handle each group once with the same argument. Let $A>1$ denote the multiplier for this step and take the colour it avoids. Set $M=AH$. The chosen auxiliary colour is disjoint from residue characteristics dividing $M$. Enlarge $S'$ as above to include primes over $DM$ and the integral cutoffs for $DA$.

For one line representative $L$ write $Y_L$ for the finite group of $\mathbf Z/M$-characters of $G_{K_L}$ unramified away from the primes over $S'$ and unramified also at all places over the chosen auxiliary colour. For each $\ell^{n_\ell}\parallel D$ choose a cocycle representing
$$
              \alpha_\ell=\kappa_{\ell^{n_\ell}}(t/A_L)
                    \qquad\text{over }K_L.
$$
Every functional on $Y_L$, in units of $1/M$, is the sum of two Frobenius readings at distinguished degree-one places over distinct fresh ground primes $q$ with
$$
 \begin{split}
  v_p((Nq)^f-1)&\le v_p(D)\qquad(p\mid M),\\
  t/A_L&\in T(k_q)^D,                                                \tag{4}
 \end{split}
$$
where $f$ is the line Frobenius order. Any finite set of ground primes can be avoided.

To prove this, evaluations form a subgroup of the dual with zero annihilator, so realize the functional by one $\sigma\in G_{K_L}$. Use (2) for the primes dividing $M$. It remains to change each factor without affecting any of its line, simultaneous cyclotomic or $Y_L$ readings, so that every $\alpha_\ell$ vanishes on it. Here the cyclotomic readings to preserve are those for $p\mid M$ only.

Process the primes $\ell\mid D$ in increasing order. For each basis column choose one of the two auxiliary places of the chosen colour for that column whose rational residue characteristic $Q_i$ is different from $\ell$. Its inertia at the specified geometric prime lies in $G_B$, preserves every cyclotomic reading for $p\mid M$, and is killed by all the $Y_L$-characters. Its $\alpha_\ell$ values are tame and additive, spanning the cyclic module on the specified column modulo $\ell^{n_\ell}$. Indeed the valuation of $t$ there is precisely that column and $A_L$ is integral.

One must check that earlier cocycles can be kept zero even if $Q_i$ is among the earlier primes $j<\ell$. For $j\ne Q_i$ impose a power divisible by $j^{n_j}$ on the inertia element, killing the $j$-reading since the coefficient action there is trivial. For $j=Q_i$, the pair consisting of the $j$-cocycle and the action on $T[j^{n_j}]$ lies in the finite semidirect product of a $j$-group with a subgroup of $(\mathbf Z/j^{n_j})^\times$. Its order has all prime factors at most $j<\ell$. Raise the element to a multiple of that order too. The combined power is coprime to $\ell$ and leaves the $\ell$-readings surjective on the column. Multiplying on the left by such inertia elements therefore kills $\alpha_\ell$ without affecting the earlier zeroes, and the twenty columns span. This completes the correction.

Chebotarev in a finite normal quotient recording all these finite cocycles, actions, characters and the cyclotomic readings modulo $p^{1+v_p(D)}$ for $p\mid M$ gives the two required primes. The fixed line gives the distinguished degree-one place and the unramified zero cocycles give the second part of (4). This argument permits both primes to be genuinely fresh even for the zero functional.

## 4. One global correction and exact valuations

Choose $a_v\in Q(k_v)$ with $\pi(a_v)=h_v$ at every old $v\in S'$, using (3). Seek $a\in Q(k)$ in the local classes $a_v\bmod Q(k_v)^M$ except at the chosen auxiliary colour, where impose only their valuations modulo $M$. For each factor $K_L$, these conditions give an old sum functional on $Y_L$ by local duality. Choose two primes as in §3 giving its negative with the sign convention of tame duality. Prescribe valuation one modulo $M$ at the distinguished places, zero modulo $M$ at all other places outside $S'$, and leave all their unit parts free. Avoid all earlier choices across the factors. These conditions are soluble by scalar Poitou–Tate, exactly as in [compatible.md](compatible.md), §7, now at modulus $M$. Indeed the annihilator on the dual global side of the free local unit variations is exactly $Y_L$. Outside $S'$ and at the chosen colour both the scalar Kummer group of units and its annihilator are the unramified subgroups. Their pairing with the prescribed valuations has been cancelled by construction.

We may arrange that $\pi(a)$ has **zero** valuation at every old finite place and at every other finite place except the new primes, where it has valuation precisely $r_L$. Initially the valuation errors lie in $M\operatorname{ord}_v T(k_v)$. This follows at old nonauxiliary places from (3) and equality of the old valuations, at the auxiliary places from splitting, and elsewhere from the imposed scalar valuations and the degree-one places. As in [twenty.md](twenty.md), §6, $H$ times any finite tuple of local valuation images is the divisor of a global point in $\pi Q(k)$. Indeed principalize over $B$ by the class number and take a norm. The result is in $\pi Q(k)$ since $\pi$ is surjective over $B$ and commutes with norms. Write the errors as $AH$ times a tuple and divide $a$ by the corresponding global $A$-th power in $Q(k)$. This preserves all conditions at the needed modulus $A$ and gives the desired exact valuations.

Set
$$
                         t'=t\,\pi(a)^D,\qquad D'=DA.
$$
At old places other than the chosen colour, $h_v/\pi(a)\in\pi Q(k_v)^A$, proving (3) at $D'$. At places of that colour $h_v/\pi(a)$ has valuations divisible by $A$, so is an $A$-th power times an integral point in the split torus. For every $p\mid A$ the reduction group has $p$-part killed by $p^{v_p(D)}$ by §2. Principal units are $p$-divisible there. Thus the $D$-th power of any integral point is a $DA$-th power, and splitting gives (3) again.

At each new prime take (1) with $a$ in that formula equal to **the old modulus $D$**. Writing $\pi(a)=\varpi_q^{r_L}\omega$, we have
$$
                     z(P_q)/t'=(A_L/t)\,\epsilon\,\omega^{-D}.
$$
Here $A_L/t$ is a $D$-th power of an integral point by (4) and torsion-freeness of the valuation lattice. Every integral $D$-th power is a $DA$-th power, since the reduction group embeds in copies of the multiplicative group of the degree-$f$ residue extension and (4) bounds its relevant primary exponents. The principal unit is divisible by $DA$ too. Thus the new root may be taken integral, hence in $\pi Q(k_q)$. The valuations of $z(P_q)$ and $t'$ agree exactly. The invariants of $\mathcal C$ vanish by the local residue formula since $D_*\mid D$. This proves all induction hypotheses with the two new places per orbit added to $S'$.

## 5. Scheduling all moduli

Use any increasing sequence of integers $B_j$ tending to infinity such that $g(m)\ge100+4b(j+1)$ for all $m>B_j$. Start with a modulus $D_0$ as in §2 divisible by all positive integers through $B_0$. Make the $j$-th jump, for $j\ge1$, to a strict multiple $D_j$ of the preceding modulus divisible by all positive integers through $B_j$, with at least one nontrivial multiplier. Each jump takes at most two steps above. Fix successively all places of $k$ by an enumeration, using the enlargement allowed in §2. Require each new nonintegral place to exceed any chosen successive norm lower bounds. All finite steps have actual local witnesses and the old witnesses stay fixed.

Given $m>1$, take the first modulus in the entire sequence of steps divisible by $m$. Its torus point is the desired $t_m$. Every later change is a global $m$-th power. At every place the evaluation agrees modulo $m$ because the place eventually becomes fixed. At a new place the raw multiplicity is the preceding step's modulus and cannot be divisible by $m$ if that place was introduced at or before the first multiple of $m$. At every later place the multiplicity is divisible by $m$. All line columns are primitive, since any line can appear in a basis by relabelling. Hence the asserted exact valuations hold. In particular for $B_j<m\le B_{j+1}$, at most the initial hundred places and the places of $j+1$ jumps can contribute to $s_m$, giving the bound. Infinitely many nontrivial steps introduce genuine nonintegrality. The conclusions for all commutative torsors and all Brauer classes now follow as in [compatible.md](compatible.md), §8, from (3) and the fixed $\mathcal C$-sums.

This argument controls the **number** of visible primes. Neither their sizes nor the heights of the representatives are bounded in terms of $m$. A fixed bound on $s_m$ over a cofinal divisibility sequence is a different condition. Indeed the visible sets increase with divisibility and exhaust the raw support.
