# Typical affine point height for cubic surfaces

Research-only companion, 22 December 2026. This does not modify the working Fano/Selmer compilation, its source hashes, or the uniform decision problem. It is a deduction from Browning–Zanoli's [Theorem 1.4](https://arxiv.org/html/2611.33932v1#S1.Thmtheorem1.4), not a new proof of that theorem.

## Statement

For a cubic $f$ in exactly three affine variables, homogenize to $F(X_0,X_1,X_2,X_3)$. Write $H$ for the Euclidean norm of its 20-entry primitive integer coefficient vector, counting up to nonzero rational scaling. Put $M_{\mathrm{aff}}$ equal to the minimum Euclidean norm of a primitive integer representative of a rational point of $F=0$ with $X_0\ne0$, or infinity if no such point exists.

For every positive function ξ(H) tending to infinity, among everywhere projectively locally soluble equations of height at most A the fraction satisfying
$$
 H/\xi(H)<M_{\mathrm{aff}}\le H\xi(H)
$$
tends to 1 as A tends to infinity. Among all equations, the fraction with the indicated upper bound tends to the local density (approximately 0.999927). This is not a worst-case bound or a decision procedure for arbitrary input.

## Removing boundary witnesses

Set $\psi(H)=H\min(\xi(H),\sqrt{\log(2H)})$. This meets Theorem 1.4's growth hypothesis. At H≤A all the projective points supplied by the theorem have height ≤B=A√log(2A). It suffices to show that equations admitting any boundary point of height ≤B form o(A^20) inputs.

For a primitive integral vector x with x_0=0 and Euclidean norm comparable to R≥1, the degree-three monomial vector ν(x) is primitive (a prime dividing every pure cube would divide every coordinate of x). Consequently the coefficient lattice perpendicular to ν(x) has rank 19 and determinant ||ν(x)|| comparable to R^3. Its nineteenth successive minimum is O(R): choose j with x_j≠0, and the three independent linear forms x_jX_i−x_iX_j (i≠j), each of norm O(R). Their products with all degree-two monomials span the dimension-19 cubics vanishing at x. This follows by a real linear change of coordinates, taking x to a coordinate point solely for the dimension count; see also [Lemma 2.1](https://arxiv.org/html/2611.33932v1#S2). Choose 19 independent integral products.

For clarity, these vectors generate a full-rank sublattice L' of the coefficient lattice L. In each coset of L', disjoint translates of its fundamental parallelepiped (radius O(R)) centered at lattice points of norm ≤ A fit in a 19-dimensional ball of radius A+O(R). Thus the count per coset is O((A+R)^19/det L'). Multiplying by [L:L']=det L'/det L gives O((A+R)^19/R^3), without imposing primitivity on the coefficients.

There are O(R^3) integer vectors in the boundary hyperplane in the dyadic shell [R,2R). Summing the incidence count over shells to B gives O(A^19 log(2A)+B^19)=o(A^20). Overcounting pairs and nonprimitive coefficient vectors is harmless. Discard these exceptional equations from the conclusion of Theorem 1.4 and use that every affine witness is projective for the reverse density inequality. Theorem 1.4 and its cited Le Boudec lower-scale bound then imply the statement, since the affine minimum is at least the projective minimum. Equations of degree below three lie in a proper coefficient subspace.

For a smooth cubic surface, the classical [Segre–Manin–Kollár unirationality theorem](https://arxiv.org/abs/math/0005146) also ensures any rational projective point implies some point off the boundary, by Zariski density. That alone gives no same-height conversion; singular inputs need separate handling.

## Three exact negative benchmark controls

- x^3−2, regarded as a polynomial in three variables, has no rational zero. Its homogenization has [0:0:1:0]. An infinity-only witness cannot be accepted.
- x^3+2y^3+7z^3+49 has no rational zero. In the homogeneous equation with final term 49w^3, cubes modulo 7 lie in {0,1,−1}. Vanishing forces x,y divisible by 7. Reducing modulo 49 forces z divisible by 7; modulo 343 then forces w divisible by 7. This explicitly excludes all primitive tuples modulo 343.
- 5x^3+9y^3+10z^3+12 is the affine chart of the classical Cassels–Guy surface, [1966](https://doi.org/10.1112/S0025579300003879) (equation and non-solubility also cited in [Poonen, cubics, p. 6](https://math.mit.edu/~poonen/papers/cubics.pdf)). No rational projective point exists. Explicit Hensel checks: at p=2, (-1,-1,0) has value -2 and x derivative 15 (valuation 0); at p=3, (1,0,1) has value 27 and x derivative 15 (valuation 1, and the equation value has valuation 3 > 2·1); at p=5, (-2,-2,0) has value -100 and y derivative 108 (valuation 0). At other primes Chevalley–Warning gives a nonzero homogeneous point mod p and smooth reduction gives a local lift. Smooth local points can be moved off the hyperplane at infinity, and real solubility follows from odd degree. Local tests alone must not be treated as a positive rational certificate.

A bounded search may return Unknown when no affine witness or certified obstruction is found. The benchmark oracle for all three is No. These are calibration controls, not a full benchmark or a proof of the open general affine problem.
