# C08 • Many pairs of norm planes with a common third cubic

This extends rough.md. The references to normprimes are to the numbered estimates of the current paper draft, with its prime-weight and lattice inputs retained. The extra progression estimate at powers of a *fixed finite set* of primes is justified below using [Kai, Theorem 3.1.1](https://arxiv.org/pdf/2209.11816#page=10). The second-moment estimate is the main point of the extension.

## 1. Statement

Use the data of rough.md §1 for irreducible binary cubics $P,H,G$ with inputs in $K/k$, $[k:\mathbf Q]=n$. All fields, original Frobenius conditions and original local data are fixed. For each fixed $b_0>0$, there are pairs $(v_i,t_i)$ at comparable heights $N$ for at least $(\log N)^{b_0}$ indices such that

* $s=v_it_i$ is the same element for all indices.
* $P(v_i),H(t_i)$ each give the two prescribed fresh prime factors, and all these fresh prime ideals of $k$ are pairwise distinct over all indices.
* The common $G(s)$ has only a bounded number of fresh prime factors, each simple, of absolute degree one and of norm at least $N^\epsilon$. They are disjoint from all the displayed norm primes.
* The ratios $v_i/v_j=t_j/t_i$ have height $\le\exp(O((\log N)^\theta))$ for a fixed $0<\theta<1/2$, with all divisors above a fixed finite set of additional good primes. At all these additional primes the three cubic outputs are units.

The exponent $\epsilon>0$ and the auxiliary support can depend on the fixed data and $b_0$. The statement does not control which subsets of the candidate indices survive. In particular it gives neither joint choices of distinct local patterns for two indices nor equidistribution of their mutual residue symbols.

## 2. A norm plane with a large local line constraint

Write $L=\log N$. In one copy of normprimes use $N=AB$, $A=B^2/T$. Let $W$ be a fixed finite set of additional good primes $p$ of $k$ splitting in $K$, disjoint from $S$. Fix one prime above each $p$. Write
$$
 \mathfrak m=\prod_{p\in W}p^{e_p},\qquad
 M=N\mathfrak m\le\exp(C L^\theta),\qquad
 T=M^{1/n}T_0,\quad T_0=L^{M_0},\quad R=T_0^\delta,
$$
where $e_p\ge1$. A norm $N\mathfrak m$ always denotes the absolute ideal norm, distinguished from scales by its argument. Impose on the output $v=ab$ in plane coordinates that its chosen $K$ component vanish modulo $p^{e_p}$ and its other component be a unit. In the integral norm plane this is a primitive line congruence modulo $\mathfrak m$, whose nonzero reductions have invertible norm-plane element. Indeed the coordinate axes in the split algebra are nonzeros of the cubic away from finitely many bad primes, by irreducibility over $k$ and $[K:k]=2$. The original norm-prime weights have their fixed conditions at $S$, with no new Artin prescription at $W$.

The conclusions of normprimes:eq6 and eq11 hold on this constraint with $A^{2n}B^{2n}/M$ as the main scale. They also admit the small sieve tests of rough.md §2 off $S\cup W$. All estimates are uniform for the displayed $\mathfrak m$. In particular the weighted lower count with small tests excluding boundedly many admissible lines up to $Z=L^J$ is
$$
                    \gg N^{2n}M^{-1}(\log L)^{-C_1}.
$$

### Progressions

For a marked modulus supported at $W$ of norm $\le\exp(O(L^\theta))$ times any fixed power of $L$ elsewhere, normprimes:eq2 holds with error
$$
       O_K(B^{3n}L^{-K}/(N\mathfrak m_*)^3)
$$
per residue in the second factor, where $\mathfrak m_*$ denotes the marked part of the actual test modulus and $K$ here denotes any desired fixed saving. Apply Kai's theorem upstairs in the fixed field of the prime weight. The total norm of the lifted modulus is $\exp(O(L^\theta))$ and the number of residues is of this same size. The theorem's exponential error absorbs this cost. A primitive quadratic character inducing a real exceptional character has bounded conductor at the fixed marked primes, since a fixed open subgroup of local units consists of squares. Its primitive conductor therefore has norm $O(L^{C_2})$ and the Siegel estimate argued in normprimes gives a saving $\exp(-cL^{3/4})$ on the fixed compact unit patch, with ineffective constant. The smooth pushforward and boundary meshes in the prime weight cost arbitrary logarithmic saving relative to the mass of the residue, which is $O((N\mathfrak m_*)^{-3})$ at these primes. This proves the stated version.

The same assertion for the rough model follows by its lattice argument, with the primitive Möbius cutoff enlarged to $\exp(L^\kappa)$ for $\theta<\kappa<1/2$. The packing tail $O(B^{3n}\exp(-2L^\kappa))$ absorbs the marked residue cost. In every retained term the inclusion-exclusion for roughness at primes off $W$ has its usual small truncation error times the marked additive density, since the marked local tests are separate by the Chinese remainder theorem. The primitive terms carry their additive factors $(NI)^{-3}$ off the test modulus. For primes in the remaining polylogarithmic part of the test modulus one can lose a fixed logarithmic power, absorbed by the factorial truncation error. The lattice errors still total $O(B^{3n-1+o(1)})$. All components at $W$ are tested for being units in the rough weight once $R$ is large, so the two finite models there are identical.

### Plane lattices

For fixed $a$ a unit at $W$ first impose just the homogeneous line condition on $b$, allowing the origin modulo $p$. This multiplies the covolume in normprimes:eq3 by $M$. For fixed $b$ and $a$ varying through units at $W$, the analogous lattice bound has a possible loss $N(\mathfrak m,c(b))$. Indeed after dividing out the local content of $b$ up to exponent $e_p$, either the condition disappears or the resulting primitive reduction must be a unit in the cubic algebra. This follows because $a$ is a unit and the target primitive line consists of units modulo $p$. Thus the residual line has the full residual index. Its last minimum is $\ll M\max_v\|b_v\|$ by multiplication by the rational integer $M$. For the short $b$ counted below and also for $b$ of size $B$ this is $o(A)$.

Set $Y=A^{1/2}M^{1/(2n)}L^{-2}$. The total exceptional count of $a$ with a nonzero shorter vector in the homogeneous lattice is bounded by
$$
 \ll \frac{A^{2n}}M
      \sum_{0<\|b\|_\infty\le Y}\frac{Nc(b)\,N(\mathfrak m,c(b))}{H(b)}
 \ll_W \frac{A^{2n}}M Y^{2n}=A^{3n}L^{-4n}.
$$
Here $H(b)$ denotes the product of embedding lengths in normprimes. The content proof of eq4 still applies because $\sum_I N(\mathfrak m,I)/(NI)^2$ is bounded by a convergent product with only the finitely many factors at $W$ changed to geometric series of ratio $1/Np$. For every remaining first factor Minkowski gives last minimum $\ll A^{1/2}M^{1/(2n)} L^{4n}$ and hence relative lattice error $\ll D_0 L^{4n}T_0^{-1/2}$ at further squarefree level $D_0$. Requiring a nonzero complementary component at $W$ cuts out a fixed positive proportion by bounded-index cosets inside this lattice. The local tests outside $W$ have exactly their previous probabilities. The omitted nonprimitive tail of $b$ has $c(b)$ prime to $W$ outside its fixed part, so the original eq4 estimate applies with the additional $M^{-1}$ saving. This proves the rough lower bound and its small-sieve variant with $T_0$ in place of $T$.

### Cross products

In the second moment of normprimes:eq11 keep the unit condition on $a$ at $W$ as well as the two product tests $ab,ab'$ on the prescribed lines. We need
$$
            \mathcal E=o(B^{6n}T^{-n}M^{-2}L^{-2})
                  = o(B^{6n}M^{-3}T_0^{-n}L^{-2}).
$$
The proportional part costs $O(B^{6n}T^{-2n}M^{-1} L^2)$ by fixing $b$ and using the line index in the $a$ count. This suffices for large $M_0$.

For independent $b,b'$ put $x=b\times b'$, $I=c(x)$, $a=tx$ as in the paper. Locally at $p\in W$ write $q=Np$, $r=v_p(I)$ and $e=e_p$. The two products on the same primitive line and invertibility of $a$ force $b'$ to be a unit multiple of $b$ modulo $p^e$, hence $r\ge e$. After fixing $b$, complete it to an integral basis on the $b$ side and write
$$
             b'=z b+\pi^r(y_1b_1+y_2b_2),
$$
where $(y_1,y_2)$ is primitive and $\pi$ a uniformizer. The map from $y$ to $x/\pi^r$ identifies the rank-two lattice with $b^\perp$ on the $a$ side. Multiplication by the unit $b$ then identifies $b^\perp$ with the norm plane. Thus the requirement that $tx b$ lie on the prescribed line costs a further factor $O(q^{-e})$, since $t\pi^r$ is a unit. The total local bound is
$$
       O(q^{-2r-e}),                                               \tag{1}
$$
for both the additive count and the prime or rough measures. The constants here can be multiplied over the fixed set $W$. The (O(q^{-e})) factor beyond cross divisibility is essential.

On the archimedean support, with $u_v=\|x_v\|/B^2$, $u=\prod_vu_v^{d_v}$, eq13 gives
$$
       NI\asymp T^n u=M T_0^n u,\qquad |t|_v\asymp (T u_v)^{-1}.
$$
Therefore $NI/M\ll T_0^n$ and $u\gg T_0^{-n}$. In particular every $u_v$ is bounded below by a fixed inverse power of $L$. One can insert a smooth cutoff at the latter bound, retaining the entire support. Enumerate candidate contents $\mathfrak h=\mathfrak m h$, $Nh\ll T_0^n$, and the $O(1)$ choices of $t$ per dyadic cell as in normprimes. Require exact content at $W$, a cylinder modulo $p^{r+e}$ there when combined with the line tests (and $r=v_p(\mathfrak h)$). Write $I^o,\mathfrak h^o$ for the parts off $W$. Test $I^o=\mathfrak h^o$ by
$$
        \sum_{\mathfrak h^o\mathfrak j\mid I^o,\ N(\mathfrak h^o\mathfrak j)\le D}
                 \mu(\mathfrak j),\qquad D=L^{H_*},
$$
with $H_*$ sufficiently large.

For detail on this truncation, let $\mathcal C$ be the necessary marked event that $e_p\le r_p\le e_p+\log_{Np}(C T_0^n)$ and $(x/\pi_p^{r_p}) b$ is on the prescribed line at every marked prime, with both vectors units. Its additive mass is $O_W(M^{-3})$ by summing (1). All its defining moduli have norm $\exp(O(L^\theta))$. For any unmarked divisor $J$ of norm at most $B^{1/4}$ the proportion of boxed pairs with fixed contents meeting $\mathcal C$ and $J\mid I^o$ is $\ll M^{-3}(NJ)^{-2}$ by the Chinese remainder theorem and the primitive multiple count of normprimes:eq9. One can bound each residue count by the additive volume bound up to a constant since the rational integer modulus is $o(B)$. At primes of $S$ the fixed contents change the constant as in the paper. If $NI^o>D$ use a divisor of norm between $\sqrt D$ and $D$ or a single prime above $\sqrt D$. Up to $B^{1/4}$ the combined cost is $O(M^{-3}D^{-1/2})$. Above $B^{1/4}$ the nonzero minor estimate of normprimes:eq11 gives $O(LB^{-1/4})$ even on dropping the marked restriction. Also the fourth moment of $\tau_D(I^o)$ on $\mathcal C$ is $O(M^{-3})$ by the least common multiple argument there. For each pair the marked part of a candidate is unique and the absolute cost of the truncated sum over candidates and divisors is $O(\tau_D(I^o)^2)$. Cauchy therefore bounds the weighted tail by $O(B^{6n} M^{-3}L^2 D^{-1/4})$.

In the retained calculation the large marked modulus can be summed over using the progression bounds per residue above. Their errors give arbitrary logarithmic saving *times* $M^{-3}$, by (1) and the additive count of allowed marked residues. The remaining moduli, powers in the dyadic mesh and number of candidate indices are polylogarithmic, including the denominators off $W$. The Lipschitz constants from $\psi(tx/A)$ are bounded by powers of $L$ since $T|t|_v\asymp1/u_v$. The prime and rough densities agree at $W$. Elsewhere normprimes:eq10 applies in total variation, including further unmarked small cylinder tests. Thus for the term indexed by $\mathfrak h=\mathfrak m h$ and $\mathfrak j$ the finite factor is
$$
       \ll \frac{(\log L)^C R^{-1/3}}
                    {M^3(Nh)^2(N\mathfrak j)^2}.
$$
Indeed at $W$ use (1), and off $W$ use the cross modulus $\mathfrak h^o\mathfrak j$. If a further test has new unmarked primes outside this modulus, restricting to those residues can only cost the same total variation estimate after including the primes of the test modulus in the comparison. At most $O(\log L)$ primes of polylogarithmic norm occur and an untested component can change a unit density only by $O(1/R)$ there. With the archimedean volume bound $O(u^2)$, summing over $Nh\asymp T_0^n u$, over $\mathfrak j$ and over dyadic cells costs $O(T_0^{-n})$ besides the displayed factors independent of $h,\mathfrak j$. This completes the second moment.

For a fixed small-test polynomial of the types in rough.md §2 one can apply this calculation termwise on the comparison side. The number and coefficients of its terms cost fixed powers of $L$ independent of $M_0$, absorbed by the choices of $\delta M_0$, $M_0$ and $H_*$. The positive rough estimate uses the lattice bounds directly. In particular the two comparable bounds in rough.md (1) hold with the marked density factor for each input.

## 3. Choosing rotations and sifting the common cubic

Take $m$ distinct additional good split primes, and elements $\beta_j\in\mathcal O_K$ each generating a positive power of one prime above the corresponding base prime and no other ideal factors. Powers suffice by finiteness of the ideal class group. The powers can be chosen congruent to one at the original finite places to any fixed precision. Put
$$
 U=\lfloor L^\theta\rfloor,\qquad D_* =\prod_{j=1}^m\beta_j^U,
 \qquad d_i=\prod_{j=1}^m\beta_j^{i_j},\qquad
 e_i=D_*/d_i,\qquad 1\le i_j<U .
$$
One may multiply $D_*$ and the $d_i$ by arbitrary units congruent to one at the original places. Using the logarithmic unit lattice, choose these units to make all infinite components of each $d_i$ comparable to $|N_{K/\mathbf Q}d_i|^{1/(2n)}$ and likewise for $D_*$. Then $e_i$ is balanced too. A bin of bounded width in $\log|N_{K/\mathbf Q}d_i|$ contains $\gg U^{m-1}$ indices. Retain just this bin. Thus the marked ideal norms $M_i=|N_{K/\mathbf Q}d_i|$ are comparable across the bin, as are $M_i'=|N_{K/\mathbf Q}e_i|$. The marked primes for $d_i$ and $e_i$ are over exactly the same components.

At each index apply §2 to the first and second plane separately and write
$$
                       v_i=d_i\rho,\qquad t_i=e_i\tau .
$$
The original finite conditions can be taken in fixed fractional lattices, so $\rho,\tau$ lie in the same respective fixed fractional lattices. At the marked primes both inputs vanish on the chosen component and are units on the other, so $G(v_i t_i)$ is a unit there. Take small tests off $W$ as in rough.md. If the two copies' prime size ranges could overlap, multiply one archimedean scale by an appropriate fixed constant. Indeed the respective prime norms have orders $N^{2n}/T^n$ and $N^n T^n$ for $T^n=M_i T_0^n$ or $M_i' T_0^n$. After passing to nonnegative or nonpositive $\log(M_i/M_i')$ on one half of the bin, one can arrange both ranges disjoint by two fixed choices, one when the ratios are bounded and the other when they are already separated. Alternatively drop collisions as below.

The angular estimate rough.md (2) applies directly in the $\rho,\tau$ boxes of respective scales
$$
               N_1=N/M_i^{1/(2n)},\qquad N_2=N/(M_i')^{1/(2n)} .
$$
All moduli are off $W$ and the extra character factors from $d_i,e_i$ have absolute value one. In (3) replace $N^{4n}$ by $(N_1N_2)^{2n}$ and $N^{2n}$ in the denominator by $\min(N_1,N_2)^{2n}$. This changes no admissible fixed $\delta_1<2/3$. The coprimality errors are identical in these boxes because $D^{1/n}=o(\min(N_1,N_2))$. The nonprimitive product error off $W$ uses these scales too. In the estimates with a positive power saving in rough.md §5 one can even revert to the original $v_i,t_i$ boxes, since $M_i M_i'=N^{o(1)}$. Hence for each index at least
$$
                   \gg (N_1 N_2)^{2n} L^{-C_3}                  \tag{2}
$$
distinct pairs $(\rho,\tau)$ succeed. The log exponent can be taken independent of $m$. Indeed the weights cost at most $L^4$, the large sieve survival product is $\gg L^{-3}$ by $\rho_p\le3$ and Mertens, and the remaining small-sieve factors cost fixed powers of $\log L$ for each fixed support. Thus $C_3=9$ suffices. For irreducible $G$ the exact sieve dimension one improves this, but the improvement is unnecessary.

The union of the candidate boxes has $O((N_1N_2)^{2n})$ lattice pairs by balance. Choose $m$ with $\theta(m-1)>b_0+C_3$. Summing (2) over the bin proves that some pair $(\rho,\tau)$ gives at least $L^{b_0}$ successful indices with $s=D_*\rho\tau$.

For distinct indices $i,j$, the binary forms $P(d_i X)$ and $P(d_j X)$ have nonzero resultant. Otherwise irreducibility implies proportionality, so multiplication by $d_i/d_j$ permutes three distinct projective roots and has finite projective order. This would force equal valuations on both components of every split base prime, contrary to the index choices. The resultant has norm at most $\exp(O(L^\theta))$ after clearing fixed denominators. No fresh norm prime can divide it, and $\rho$ is primitive there by the simple norm-prime valuations. The same reasoning works for $H$. For mixed pairs fix $\rho$ with successful $P(d_i\rho)$ and forbid a prime divisor thereof on $H(e_j\tau)$ for every $j$. Each such condition cuts out at most three lines in $\tau$ modulo a prime of norm $N^{n+o(1)}$ or larger. The packing bound of rough.md §5 gives a power saving even after summing over all pairs of indices. This deletion can be made in (2) before averaging. It also handles equality of the underlying rational primes in the mixed case by testing all primes over those rational primes. If desired, within each of the two families a further thinning by bounded degree makes the underlying rational primes distinct as well. This proves §1.
