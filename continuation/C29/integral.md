# An integral restriction on the simultaneous tame slopes

Assume the ordered signed normalization of generic.md, with both additive characters $\alpha,\beta$ nonzero. The rational label $s$ is nonzero. The case $s=-1$ is excluded in characters.md §5, and $s=1$ gives $\beta=0$ by the identity for $B_1-B_2$ in border.md §1. The coordinate $u^3=-1$ is impossible by $1+u^3\ne0$, and $u^3=1$ would give $\alpha=0$ by the cross-ratio cube below. We keep one coherent root $u$, so the statements about individual slopes concern this frame.

## 1. Integral equation

With $\delta=\zeta-\zeta^2$, write
$$
 s=m/n,\qquad u=(a+\delta b_0)/(a-\delta b_0),
 \qquad (m,n)=(a,b_0)=1.
$$
The second parametrization follows by taking $(u-1)/(\delta(u+1))=b_0/a\in\mathbf Q$. Set
$$
 D=a^2+3b_0^2,\quad U=a(a^2-9b_0^2),\quad V=3b_0(a^2-b_0^2),
 \quad P=m^3+n^3,\quad Q=m^3-n^3 .
$$
Then $U+\delta V=(a+\delta b_0)^3,\ U^2+3V^2=D^3$. The cross-ratio condition is
$$
 w^3=R=\frac{(u^3-s^3)(u^3s^3-1)}{u^3(1+s^3)^2}\in\mathbf Q^{\times3}.
$$
Indeed its Kummer class is $d+e'-2S$ from generic.md and a rational cube over a quadratic field is a rational cube already. Substitution gives
$$
 (-wD)^3=3V^2+(UQ/P)^2,\qquad
 \alpha=-[\delta V-UQ/P],\qquad
 \rho=[2U/P].                                                     \tag{1}
$$
In fact $(u^3-s^3)/(1+s^3)=(\delta V-UQ/P)/(a-\delta b_0)^3$. Equivalently on $Y^2=X^3-3V^2$ the two points $(D,U),(-wD,-UQ/P)$ have $s^3=(U-Y_2)/(U+Y_2)$. Neither the existence of the first point nor the individual rationality of a second point removes this last condition.

Let $g=\gcd(P,U)>0,\ p=P/g,\ c=U/g$. Then
$$
 (-pwD)^3=pA,\qquad A=c^2Q^2+3V^2p^2 .
$$
An integer that is a rational cube is an integer cube. Every odd prime $\ell\mid p$ is prime to $cQ$, since $\gcd(P,Q)\mid2$. So each such valuation of $p$ is a multiple of three. If $e=v_2(p)>0$, then $m,n,c$ are odd and $\min(v_2P,v_2Q)=1$. For $e\ge2$ one has $v_2Q=1,\ v_2A=2$, forcing $e\equiv1\bmod3$, as also holds for $e=1$. Thus (1) requires and is equivalent, for its cube equation, to
$$
      p=2^\epsilon t^3,\qquad 2^\epsilon A=z^3,\qquad
      \epsilon\in\{0,1\},\quad t,z\in\mathbf Z .                  \tag{2}
$$
In particular $\rho=[2^{1-\epsilon}c]$. This reduction does not itself enforce any of the higher local comparison tests.

## 2. Tame support and slopes

For every odd $\ell\ne3$, ramification of $\alpha$ is equivalent under (1) to
$$
                    v_\ell(V)=v_\ell(Q)=h>0,\qquad 3\nmid h.    \tag{3}
$$
To see this, take the two factors $\delta V-UQ/P,\ -\delta V-UQ/P$ with product a cube. If the valuations of the two summands differ, both factors have the smaller valuation, necessarily a multiple of three. Otherwise the common valuation is nonnegative and at least one factor has precisely this valuation, since 2 and $\delta$ are units. Thus both valuations are nonzero modulo three exactly when the common valuation is nonzero modulo three. In that event $\ell\mid V$ forces $\ell\nmid U$ by coprimality of $a,b_0$ and the displayed factorizations. Therefore $\ell\mid Q$ and $\ell\nmid P$. Conversely (3) implies equality of the summand valuations. Ramification forces $\ell$ split in the sign field, since a rational order-three character can ramify tamely only at $\ell\equiv1\bmod3$. In particular two cannot supply an additional coupled slope.

At each such split prime, $s\equiv\zeta^k$ and $u\equiv\zeta^j$ for a choice of embedding. As in shifted-row.md §5, the local character equations are
$$
  \beta=-j\alpha,\qquad b=-k\alpha,\qquad
                      \psi=-[3]-jk\alpha .                     \tag{4}
$$
For completeness, on rotating both residues to 1, all nonzero-index terms of generic.md (1) and (2) can be read from $1-\zeta^i$ or $1+\zeta^i$; this gives $\beta=b=0,\ \psi=-[3]$. Rotating back reindexes $D,E,C,S$ by $j-k,j+k,j,k$, respectively, and adds the constant unit classes from the prefactors. Here $S=c_{\rm char}=[2]$, $d=S-\alpha,\ e'=S+\alpha$, with $c_{\rm char}=[1+u^3]$. Direct substitution gives (4). The residue $j=0,1,-1$ corresponds respectively to a prime factor of $b_0,a-b_0,a+b_0$, and $k=0$ exactly to $\ell\mid m-n$. For $k\ne0$ it divides $m^2+mn+n^2$.

If, in addition, a marked comparison exists at that completion as in tame.md, or after a residue extension of degree prime to three with the same test, (4) forces $[3]=0$. In fact the Frobenius killing $\alpha$ also kills $\beta$, and the normalized third $g,g$ entry must vanish there. The class of 3 is unramified and retains its nonzero reading under any such residue extension. Hence every tame coupled prime must have $3^{(\ell-1)/3}\equiv1\bmod\ell$. The first four primes meeting both congruences are $61,67,73,103$.

## 3. Consequences for the exceptional array

Suppose all three slopes $r=\beta(I)/\alpha(I)$ occur with $b(I)=0$ at tame places and with the preceding marked comparisons. Three distinct rational primes must divide $m-n$, by (4). Thus
$$
  |m-n|\ge298351,\qquad H(s)=\max(|m|,|n|)\ge149176 .
$$
If there is also a tame coupled place with $b(I)\ne0$, then $\gcd(Q,V)\ge30730153$.

Alternatively count the wild ramified site as $(r,b(I)/\alpha(I))=(0,0)$ in the deep adjusted frame of result.md §4. Assume $\beta|_K=0$, as follows in this case from reciprocity.md when all exceptional tame third inertia readings are zero. One has $s,u\equiv1\bmod\lambda$ by the deep frame choice. In border.md §1 the calculation for this residue chart only uses the cube equation and the choice $u\equiv1\bmod\lambda^3$. It gives $k_0=v_\lambda(s-1)\ge4$ even, $l_0=v_\lambda(u-1)\ge5$ odd, $2+\min(k_0,l_0)\equiv0\bmod3$. The case $k_0=4$ gives $\beta|_K\ne0$; $k_0=6$ fails the congruence whether $l_0=5$ or $l_0\ge7$. Thus $81\mid m-n$. With both remaining zero-$b(I)$ slopes at tame places, $H(s)\ge165524$; an extra nonzero-$b(I)$ tame coupled site also implies $\gcd(Q,V)\ge298351$.

These bounds concern the original reduced parameter in the stated signed ordering. They do not give an upper bound or an exclusion of the array. The local examples and their global limitation in shifted-row.md §5 remain relevant.

## 4. Exact bounded test

The companion integral.py verifies the rational identity and reduced cube predicate in 49,612 small nondegenerate cases (no cubes there), 1,824 dyadic valuation cases and the prime list and slope labels in (4). For a larger box the script integral_search.py uses a divisor condition. Define
$$
 k(P)=\prod_{\ell\mid P}\ell^{(v_\ell(P)-1_{\ell=2})\bmod 3}
$$
with the least nonnegative exponents. Then (2) implies $k(P)\mid U$. For odd primes subtract the valuation of $p=P/g$, which is a multiple of three, and use $g\mid U$. At two a positive valuation of $p$ is 1 modulo three, and if $p$ is odd the full valuation of $P$ occurs in $g$. This gives the stated divisibility in either case. The script indexes the $(m,n)$ by this key and checks only the corresponding divisors of $U=a(a-3b_0)(a+3b_0)$. Every remaining cube test uses integer arithmetic.

Running integral_search.py at bounds 16, 128 and 400 found **no nondegenerate rational cross-ratio cube** for $H(s),\max(|a|,|b_0|)\le400$. The largest box has 97,354 representatives of $s$ and 97,353 of $u$, using $s\leftrightarrow1/s,\ u\leftrightarrow1/u$ independently since they preserve $R$. Out of 9,477,703,962 pairs the divisor condition leaves 1,326,611 and the first equation of (2) leaves 1,148,648. None passes the second equation. The exclusions were $mn=0,\ m=\pm n,\ ab_0=0,\ a=\pm b_0,\ a=\pm3b_0$, as in the introduction. At bound 16 the 24,806 reduced pairs equal half the direct box, with the same result. These finite checks concern the cube equation alone and give no unbounded exclusion.
