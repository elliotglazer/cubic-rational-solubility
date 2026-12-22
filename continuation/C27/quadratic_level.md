# A power level uniform in the degree for the averaged quadratic lemma

Use [C07/quadric.md](../C07/quadric.md) §§1–1.2 and all its assumptions. Let $n=[k:\mathbf Q]$, $M\le\Lambda^{1-\sigma}$, $\sigma>0$ fixed. The following refinements give
$$
 \sum_b\left| \#_w(b,R_b)-
        \Lambda^{4n} M^{-n} J(b/M)\prod_{\mathfrak p}\sigma_{\mathfrak p}(b,R_b)\right|
     \ll \Lambda^{4n-\kappa n}M^{2n}                                  \tag{Q1}
$$
for residue tests modulo an ideal of norm at most $\Lambda^{a n}$. One may choose $a,\kappa>0$ depending only on $\sigma$ when the number of prime factors of $b$ outside the exceptional places is bounded. The implicit constant and threshold may depend on the fixed fields, patches, congruences and smooth weights. The claim also holds for a smooth weight depending on $b/M$ with uniformly bounded derivatives in the $z/\Lambda$ coordinates on the fixed compact box. This last qualification permits unit partitions and the exact transported archimedean weight.

To verify the weight extension, enclose the compact $z$ support in a larger box, extend periodically by zero and expand in an absolutely convergent Fourier series. A separated smooth majorizing cutoff identically one on that box allows direct use of the two separated ternary exponential sums of C07 §1.1, with extra linear frequencies. Their minor-arc estimates are uniform in those frequencies, and the coefficients have uniformly summable bounds independently of $b$. The major-arc integrals apply directly to the original smooth weight. In particular, replacing a smooth majorant by the actual transported smooth weight costs no field-dependent factor in the **main term**.

## Multiplicative major arcs

Put $Z=M\Lambda^2$, $P=\Lambda^{\eta n}$ with $\eta=\min(\sigma,1)/100$ and $0<\xi<\eta/20$. For the major arc at a rational frequency $t$ require its additive denominator to have norm at most $P$ and
$$
         \prod_{v\mid\infty}
              \max(1,Z|\theta_v-t_v|)^{d_v}\le P.                      \tag{Q2}
$$
Use translates on the dual torus. Distinct arcs do not overlap. A nonzero difference of two centers has absolute norm at least a fixed constant times $P^{-2}$, since the product of their denominator ideals clears the difference into the codifferent. The upper bound for the norm of a difference under (Q2) is $2^n P^2 Z^{-n}$, which is smaller.

In C07 §1.1 the term $h=0$ and the independent-vector estimate after the prefactor are bounded by
$$
          O(\Lambda^{3n+3n\xi+o(1)} M^{3n}).
$$
This saves $\Lambda^{(\sigma-3\xi)n-o(1)}$ relative to (Q1) before its saving. For proportional vectors with ordinary denominator norm larger than $P$, the reciprocal-square ideal sum saves $P$ against the same estimate. With ordinary denominator norm at most $P$ the additive denominator also qualifies. On the minor arcs, $|\theta_v-t_v|\ll\Lambda^{-1+\xi}/V_v$ at every place by the proportionality calculation. Therefore
$$
             H=\prod V_v^{d_v}
                  \ll (M\Lambda)^n\Lambda^{\xi n}/P .
$$
Indeed $V_v\ll M\Lambda$ and the product in (Q2) exceeds $P$. The proportional bound in C07 is proportional to $H^2$, yielding the required power of $\Lambda^n$. This replaces the one-embedding loss in the rectangular arc convention. Multiplication by at most $\Lambda^{6an}$ for the additive expansion of a residue restriction is harmless for $a$ sufficiently small.

## Major arcs and residues

In the major arc at $t$ sum by Poisson summation in each coset of the product of the additive denominator ideal with the imposed modulus, of norm $D\le P\Lambda^{an}$. At each place put $B_v=\max(1,Z|\theta_v-t_v|)$. For the normalized weight on the $z/\Lambda$ box with the remaining archimedean phase, each derivative in a coordinate at $v$ costs $O(B_v)$ and mixed derivatives have the corresponding product bounds. Every nonzero dual frequency has at least one nonzero $k$-coordinate $u$ of absolute norm $\gg D^{-1}$, by choosing a fixed basis and clearing fixed denominators. Hence
$$
           \max_{v\mid\infty}\frac{\Lambda |u|_v}{B_v}
                  \gg \Lambda(DP)^{-1/n}
                  \ge \Lambda^{1-2\eta-a}.
$$
The same separation holds for differences between distinct dual vectors. Integrate by parts in the coordinate realizing the maximum, using one real component of comparable size at a complex place. Euclidean packing in these rescaled coordinates bounds the sum over all nonzero frequencies by any prescribed inverse power of $\Lambda$, after taking sufficiently many derivatives depending on $n$. Each coset error has its own volume prefactor. Summing these prefactors gives the full lattice volume, and the $O(P^2)$ arcs and their volumes cost at most another fixed power for fixed $n$. This gives arbitrary power savings in replacing every coset sum by its zero-frequency integral.

For the remaining integral, C07's bound $\ll\prod_v(1+Z|\theta_v-t_v|)^{-3d_v}$ gives an integrable majorant even after multiplication by the product in (Q2). Thus the infinite integral tail saves $P$. The finite denominator tail saves $P^{1/2}$ by C07 §1.2, before allowing $\Lambda^{6an}$ for the restriction. The Euler factors at the bounded number of divisors of $b$ cause only a bounded cost in this estimate. Summing over $O(M^{3n})$ balanced $b$ gives (Q1), for instance with $a=\eta/1000$, $\kappa=\eta/10$. Constants in errors are allowed to depend on all final fields and forms. This proves only uniformity of the **exponents**. For a uniform leading comparison one needs a normalization such as the tuple comparison in [ranks_uniform.md](ranks_uniform.md).
