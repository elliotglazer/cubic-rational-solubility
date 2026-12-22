# C12. The lower comparison and all additive coefficients under a prime-values hypothesis

This note adds a **separate arithmetic hypothesis** to [original.md](original.md) §3. In the full rotation case $\epsilon=+1$ it gives the scalar equality in (14) with both elliptic points actual and the mixed second Selmer preserved. In either first commuting pattern of (78) with $\epsilon=+1,\delta=-1$ it simultaneously gives (A5) of [C25/inert-rank.md](../C25/inert-rank.md) on every mixed and elliptic first Selmer coordinate. The new input is the following restricted Schinzel hypothesis over the rational integers.

*For at most six distinct nonconstant irreducible integer polynomials with positive leading coefficients and no fixed prime divisor of their product, there are arbitrarily large positive integers at which all are prime.*

This is stronger than the single-polynomial assumption in [C26/oneprime.md](../C26/oneprime.md), whose argument we adapt. No prescribed Frobenius extension of that hypothesis is needed. The last step uses the fixed field of root marking. The prime-values hypothesis does not enter the preceding unconditional-in-this-respect reduction (141).

## 1. Fixed-field selection with inert residual primes

Let $K=k(\zeta)$ be quadratic and $h_i\in k[u]$, $1\le i\le s\le6$, distinct irreducibles normalized by $h_i(0)=1$. Protect a finite set $S$ containing places above three, all bad and denominator places, primes dividing leading coefficients or discriminants and pairwise resultants, and the archimedean places. At each finite place of $S$ prescribe $u$ sufficiently near zero. At a list of distinct fresh inert primes $p$, designate a single $i(p)$ and a simple residue root of $h_{i(p)}$. Prescribe $u$ in an open ball about a value near this root giving order one there. All lists with the following parity are allowed:
$$
             (-1)^{\#\{p:i(p)=i\}+1}
                    =\prod_{v\ {\rm real}}\operatorname{sign}_v
                               (\operatorname{lc} h_i)
                    \qquad(1\le i\le s).                         \tag{147}
$$
Primes in the list are to be taken above sufficiently large rational primes. By choosing an extra inert place of any required type per index, (147) can always be arranged in the application below.

Then there is $u\in\mathcal O_k$ meeting all the finite conditions, with exactly **one** other prime $q_i$ of positive order in $h_i(u)$ outside $S$ and the list, for every $i$. These $q_i$ are distinct, of order one, of absolute residue degree one, and **all inert** in $K/k$.

Here is the proof. Protect entire rational residue characteristics of $S$, and all rational primes at most $D=\sum_i[k:\mathbf Q]\deg h_i$, prescribing near zero at all additional places. Protect the residue characteristics of the list likewise, with near zero at every unlisted place above them. Write $u=a+N m$, with $a\in\mathcal O_k$ in the finite congruences and $N>0$ a rational integer supported on the protected characteristics, sufficiently divisible there. We can ensure that the polynomials
$$
                         P_i(m)=N_{k/\mathbf Q}h_i(a+N m)
$$
are irreducible up to constants and pairwise coprime over $\mathbf Q$. Indeed take the disjoint union of the sets of pairs $(\sigma,\alpha)$, where $\sigma:k\hookrightarrow\overline{\mathbf Q}$ and $\alpha$ ranges over the roots of $\sigma h_i$ for all $i$. Require the values $\alpha-\sigma a$ to be distinct. With equal $\sigma$ this is automatic. Otherwise equality cuts a proper affine subspace of the rational vector space $k$. A full congruence lattice avoids their finite union at some point. Each individual set for $i$ is a single Galois orbit by irreducibility over $k$, proving both claims.

At each protected rational prime $\ell$ divide each $P_i$ by $\ell^{\operatorname{ord}_\ell P_i(0)}$, also when the exponent is negative. The constant term is nonzero and its order prescribed. Sufficient initial divisibility of $N$ makes all nonconstant coefficients after this operation divisible by $\ell$, by polynomial expansion at integral $a$ and the fixed denominators. At every other prime the leading coefficient is a unit and all coefficients integral. Thus the resulting signed polynomials with positive leading coefficients have integer coefficients and no fixed prime divisor of their product, by the degree bound. They are primitive, and hence irreducible over the integers. The hypothesis supplies large $m$ as asserted, with the rational prime values distinct by pairwise coprimality and avoidance of the finitely many small primes. Taking norms proves the order and degree statements over $k$.

Finally apply global reciprocity for $K/k$ to each $h_i(u)$. At finite protected places outside the list the elements are local norms by proximity to one. At real places their signs for large positive $m$ are the signs of the leading coefficients in (147). Every listed prime for $i$ contributes the nonidentity element of the quadratic group. The only remaining contribution is $q_i$, which therefore must be inert by (147). In particular the argument does not need $k$ totally imaginary. It retains finite local approximation. There is no claim of real approximation of the actual point.

## 2. Killing all relevant positive characters

Use the construction of [original.md](original.md) §§3.1–3.2 on its marked field $k_*$, renaming that field $k$, and similarly $K,C$. The six distinct root polynomials there are the $h_i$, normalized at zero. Their degree is $[C:K]$, and the field generated by each selected root is $C^{\langle s_0\rangle}$ for an involution $s_0$. The old and moving scalar ratios satisfy
$$
            T(u)/T(0)\equiv\prod_i h_i(u)\pmod{k^{\times3}} .
$$
Fixed powers from the two cubic outputs are one modulo three. If the chart has additional poles, avoid the finitely many forbidden specializations. Use the same protection at finite places as in that note.

Let $H_S^+$ be the space of positive additive characters over $K$ unramified outside $S$. Include all ramification of $C/k$ there. Put $A_C=\mathcal A(C)^+$, the positive characters over $K$ factoring through $C$. Choose probes among inert primes with Frobenius $s_0$ on $C$, whose Frobenii over $K$ span the dual of $H_S^+/A_C$. More precisely their readings vanish on $A_C$ and span its annihilator. To see this, take a complement of $A_C$ in $H_S^+$. The field of the complement intersects $C$ in $K$, since a larger common elementary quotient would give a common character. As the complementary characters are positive, the signed extension is a direct product with a chosen involution. In the compositum we can thus prescribe the square of a lift of $s_0$ arbitrarily on the complement. Apply Chebotarev outside all protected places. At each such probe every $h_i$ has a simple local root under the selected embedding. Assign the probes to indices arbitrarily, adding as needed further primes of the same type with zero complementary readings to arrange (147).

Use §1. At a further prime $q_i$ its Frobenius fixes a root and its square acts trivially on $C$, since the positive group acts freely on these roots. The same holds at every probe. At each such place of $K$, the new first Kummers of the mixed threefold and both elliptics are the separate coordinate copies of the **same** line generated by the new scalar character, by the proof of (115). The line is negative, since the old action splits and the change is the Kummer of an element of $k$. Hence the positive scalar part of **each** coordinate vanishes there. For coordinates not themselves signed, take the ordinary signed projections of the scalar character. They preserve this local line because there is just one place above the inert prime. This also applies to a scalar in $S_\Sigma$. Elsewhere outside $S$ the scalar conditions are unramified. Thus
$$
    \text{all these positive parts belong to }A_C.                 \tag{148}
$$
By the positive part of (112), $A_C=\mathcal A(F_0)^+$, since $c,\tau$ for the input are negative. In particular these are fixed **preseed** characters.

At the retained good split probes at which $v=0$, every such preseed character is unramified and the scalar sum $\mathcal D_w$ for (14) is precisely the scalar line of the ramified twist. Indeed the elliptic derivatives agree, and the first row of $B_W$ vanishes by (11) and symmetry. The unramified line intersects this ramified line in zero. The preseed Frobenii at those probes span the kernel of the rotation evaluations in the fixed additive quotient. Their selected order-one local copies survive all subsequent split approximations. Thus (148) gives
$$
              S_\Sigma^+=\langle b,\psi,\gamma\rangle^+
                            =D_0^+ .                              \tag{149}
$$
Here the reverse inclusion uses both actual elliptic labels and the torsions as in [gluing.md](gluing.md) §3. For any mixed $Y$, the $e$-coordinate is in $S_\Sigma$ by definition, so (146) follows as well.

If $B_W$ vanishes on the rotation kernel, then at those same preseed probes each of the three mixed coordinate conditions is the common scalar line. The preceding argument applies individually to all three coordinates. In particular for $(\epsilon,\delta)=(+,-)$,
$$
  \text{every positive scalar part in the mixed and elliptic
           first Selmers belongs to }\langle b,\psi\rangle.         \tag{150}
$$
This includes the first exceptional row of [exceptions.md](exceptions.md) and proves precisely (A5) there without abandoning the actual elliptic points.

## 3. What this proves and what remains

The marked family retains the actual elliptic pair, all protected finite local prescriptions and the mixed second Selmer lifting $X$, by [original.md](original.md) §3.2. Thus, under the six-polynomial hypothesis, (149) eliminates the lower requirement of (14) over the fixed marked field. If $\dim R_W/U_W\le1$ on this **same** twist, the mark is actual under finite mixed three-primary Sha. No elliptic Sha hypothesis is needed.

If needed, the parity on $W$ can also be retained when $k$ is totally imaginary. Then each list length in (147) is odd, so the total count including the six additional primes is even. More generally the parity of this count equals the product of all archimedean signs in (147) in the multiplicative convention. If retaining odd parity at the outset and total imaginary signature are both desired, they must be realized simultaneously before this last construction, or the real signs checked. This is irrelevant to the implication from the bound on $R_W$, since $X$ already lifts and is nontorsion by the original probes.

The remaining rank problem is real. Even with (150) one has introduced negative scalar coefficients at the inert primes. Their primary pairings and the conditions on any further switches have not been controlled by (147)–(150). In particular one cannot infer a rank bound from this specialization.
