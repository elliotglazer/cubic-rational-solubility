# A single large prime with a moving small multiplier on the other cubic

This gives the lower normalization for the asymmetric proposal of C06. It uses [fulllevel.md](fulllevel.md) §5. The constants below can be read relative to the original prime-plane constants and the **actual** products of local survival probabilities. A separate rank upper bound with the same normalizations is required.

## 1. Statement

Take K/k quadratic and [k:ℚ]=n. Use the coefficients of C08/result.md in

    H(t)=Im(D t³),   P(v)=Im(C bar D v³),   G(s)=Im(C s³),   s=t v.

All three forms are assumed irreducible. Outside a fixed original set S include only good primes, where the forms and quadratic coordinates are integral and separable, C,D are units and the quadratic algebra is étale. Write Q=Np. Let X be the scale of v, Y=X^n. Allow any fixed list F of additional good primes and compatible v conditions there, including fixed orders of P and fixed generator conditions as in oneprime.md. Denote their additive v-density by d_F. Include all primes of F in the initial support of P, retaining the **actual** fixed orders in its lattice. Use the same fixed archimedean patch and original data at S. For variable t in a fixed fractional lattice take balanced size ≤O(X^α), nonzero and projectively primitive away from S and F. Exceptional congruences and all old coefficient data at S,F are fixed as X grows, or taken from a fixed finite list. Write

    R_P(F)=∏_{p∈F}u_P(p)^{-1},      V_G(z)=∏_{p∉S∪F, Q≤z}(1−ρ_G(p)/Q),

where u_P is the plane P-unit probability and ρ_G counts projective roots. Put z=Y^β. For a sufficiently large absolute K₀ put

    C(t)=∏_{p∉S∪F, p|N_{K/k}t · H(t)}(1+K₀/Q).

All local representations here and below may use the original fixed denominator clearings.

There is an absolute β>0 under the field-independent progression range of fulllevel §4. For 0<α<β/5, and all sufficiently large X, the number of v in these conditions with P(v) having **one new absolute-degree-one prime** and G(tv) a unit at every retained prime of norm ≤z is bounded below by

    c · d_F R_P(F) · (Y²/log Y) · V_G(z) / C(t).                       (1)

It is bounded above by the same expression with C(t) in the numerator instead, up to another fixed constant. Here c is positive and depends on the original fixed data, not on F or t. The threshold for X may depend arbitrarily on all fixed data including F and its local orders and precisions. The specified Frobenius of the single prime must follow from the abelian product law of oneprime.md. We may keep the conclusions that all fresh primes of G are simple of absolute degree one, that tv is primitive outside S,F and that the fresh G-primes are disjoint from the fresh prime supports of H and P. The new H-support need not be a prime tuple for this assertion, though that is the intended application.

## 2. Moving tests and exact densities

The proof of fulllevel permits the auxiliary lines to vary with t. All references to the finite list of forms use just (i) the bounded number of permitted lines, (ii) disjointness from the intrinsic projective roots at every tested prime, and (iii) a divisor bound on the values of the auxiliary forms in all intermediate sums. Here (iii) holds uniformly, because t has polynomial height and fixed denominators, and the nonzero plane vector v never gives G(tv)=0 by irreducibility and K a field. Clear the fixed denominators in all intermediate vectors as in fulllevel §2. The product norm is bounded by a fixed power of X, sufficient for every B^{o(1)} divisor estimate.

At Q≤z the fresh P-prime cannot divide P(v). For a good p the conditional forbidden probability for G(tv), given P(v) a unit, is

    g_p(t) = r_p(t) (Q−1)/(Q²u_P(p)),                                  (2)
    r_p(t) = 0                         if p|H(t),
             1                         if p|N_{K/k}t,
             ρ_G(p)                    otherwise.

Indeed a nonunit primitive t occurs only over a split p with one component zero. Then H(t) is a unit and G(tv) vanishes exactly on the corresponding complementary axis, disjoint from the P roots. For invertible t any common root forces H(t)=0: at a P root, C bar D v³ is a nonzero scalar, hence C t³v³ is scalar exactly when D t³ is scalar. A P root has both components nonzero in the split case. If p|H(t), the two cubics are proportional modulo p and the G test is automatic after the P-unit condition. Drop this test completely. For the other t the surviving tests are the disjoint projective lines required by fulllevel, with their origin. Formula (2) follows.

For the ordinary factor r_p=ρ_G the conditional survival 1−g_p differs from 1−ρ_G/Q by relative O(Q^{-2}). Thus

    W(t)=∏_{p∉S∪F,Q≤z}(1−g_p(t))  ≍ V_G(z) · C'(t),
    C(t)^{-1} ≤ C'(t) ≤ C(t).                                        (3)

All constants lost in the convergent product are independent of F and t. The fixed primes below a sufficiently large absolute threshold are in S. In particular the ordinary factor product converges relatively, including when the number of marked sites is increased.

## 3. Proof of the rough lower bound

Use fulllevel (9) with the relative tolerance fixed once for bounds between 1/2 and 2. Denote its power level by θ. Take the standard product upper U and lower V of the block polynomials for the moving exclusions (2), using even orders 2s(j+1) and adjacent orders from the largest endpoint down, as in oneprime.md §3. Choose the integer s sufficiently large absolutely and then take β>0 so small that all these products have level ≤Y^θ. Each block sum of forbidden probabilities is bounded by the ordinary ideal Mertens bound times an absolute constant for the blocks whose lower endpoints tend to infinity. For uniform orders one can treat Q≤exp((log X)^{1/20}) by a separate adjacent Bonferroni pair with orders near (log X)^{1/10}, consuming only o(1) of the power level. Its factorial tail divided by its product of surviving probabilities is smaller than every inverse log power, uniformly in t, since g_p(t)≤4/Q at all large primes and the product loses at most a fixed log power. Coefficients of each polynomial satisfy fulllevel (1), by uniqueness of its selected primes and at most a fixed number of choices per prime.

For the independent conditional model M, choose the orders so that

    W(t) ≤ M(U) ≤ 1.01 W(t),         0≤M(U−V)≤0.01 W(t).

Both U and U−V are nonnegative pointwise. The desired count is at least the U-weighted prime count minus the (U−V)-weighted prime count. Applying fulllevel separately to these two polynomials and using its fixed relative bounds gives at least (1/2−2/100) times the unsieved prime main term times W(t), up to arbitrary inverse log errors on the Y² scale. These errors are uniform in t by §2. An upper bound uses U alone. The factor W(t) is bounded below by an inverse log power uniformly by (2) and Mertens, so the errors are negligible.

Relative to the original fixed data, the unsieved prime main term changes by **exactly** d_F R_P(F). At each new place the denominator 1/u_P is the product of the extra inverse additive generator probability in C_S and the removed ratio in 𝔖. The additive density of the prescribed v balls belongs to A₀. This remains true at nonunit markings on inserting the prescribed ideal powers in the generator lattice, as explained in oneprime.md §7. These factors are independent of the number of marks beyond their literal displayed product. This proves (1).

The optional exceptional deletions also have uniform room. The fresh prime of P has norm ≍Y³, and every ideal factor of H(t) or N_{K/k}t outside the fixed primes has norm ≪Y^{3α}<z. Thus the G-sieve avoids those supports, and any common P and G root would force the small H-support. Primitivity of v holds by its single P-prime, and nonprimitivity of tv would occur only at a prime below z or a fixed exception. For the square or higher-degree exceptions of G, inject v↦tv and use the full s lattice of size O(X^{1+α}). The root-line counts of oneprime.md §3 give

    ≪ Y^{2+2α}/z^{1/2} + Y^{3(1+α)/2}

for such points. For a square use determinant p² in the line bound and sum over rational p≥z. For a base prime of absolute degree ≥2 use determinant Q and the O(T^{1/2}) count through norm T. Two different base primes over one rational prime also give determinant p². All these costs are a power saving at α<β/5. The fixed coefficients of the initial congruences may affect the threshold for X but not the leading normalized comparison.

## 4. Averaging the varying factor on the small input

Suppose the small H search uses a nonnegative weight A_H of positive mass ≫_{fixed} T^{2n}/log T at scale T with log T≍log X, and its fresh support consists of boundedly many primes of norm ≥T^c for some fixed c>0. We assume only the one-variable level comparison of C07 [level.md](../C07/level.md) applied to H, and only for the nonunit test of t in K at one good prime at a time, with a simultaneous linear combination. Namely for Q≤T^a, some a>0, suppose

    Σ_t A_H(t) Σ_{p} b_p 1_{p|N_{K/k}t}
      = (Σ_t A_H(t)) Σ_p b_p p_H(p) + o(Σ_t A_H(t)),                 (4)

for the nonnegative coefficients below, where p_H(p) is the conditional additive probability given H a unit. Relative error O(1) on the right-hand main term suffices. Here p_H(p)≤3/Q at all sufficiently large good primes. In fact the condition is one or two split coordinate axes, or the origin at an inert prime. Each axis is disjoint from the H roots. These are exactly the line and origin tests of the level comparison. Although the norm form has degree two, it has no nonzero k-zero, and the proof of fulllevel §1 applies without change. In the original C07/level proof the degree of a tested form matters only for this same pointwise divisor bound. The normalized disjoint-dyadic H weights of C07/marked.md §3 preserve (4) when using the corresponding level estimate on each piece. For fixed t supports requiring none of these averaged weights one can simply retain C(t) in the statement.

Then for every fixed r≥1 the weighted mean of C(t)^r is bounded by a constant depending only on r, K₀, the original field and original exceptions, independently of F. The fresh H support costs 1+o(1) uniformly. The primes of N_{K/k}t of norm >T^a likewise cost 1+o(1), since there are O_{n,a}(1) such primes. Order the others by norm and expand the product according to the last selected prime. The earlier factor product is at most C (1+log Q)^D by the ordinary Mertens estimate in k, so

    ∏_{p|N_{K/k}t, Q≤T^a}(1+K₀/Q)^r
       ≤ 1+ Σ_{p|N_{K/k}t, Q≤T^a} C (1+log Q)^D/Q.

As usual omit S and F in these products. Apply (4) with the displayed coefficients. The conditional mean is bounded by 1+O(Σ_p(1+log Q)^D/Q²), finite. This proves the assertion including any fixed moments needed in exceptional upper bounds. It also gives a lower bound on the weighted mean of C(t)^{-1} by Cauchy, or one may keep at least half the weight on t with bounded C(t). Crucially the whole sum in (4) is normalized by the **same H mass**; one incurs no inverse proportion of auxiliary ray classes when increasing their number.

If only an individual t is desired and (4) is unavailable, there is a weaker alternative. For fixed H search data, assume merely that its successful primitive set has cardinality ≫_{fixed}T^{2n}/log T and that H is rough to a fixed power. Impose fixed unit conditions on t at the primes of norm ≤D₀ where permitted. For the larger primes use the preceding largest-factor majorant against the elementary upper sieve of H. For a single small additional p of norm ≤T^a and a prescribed coordinate line the additive probability is O(1/Q), and the sieve at all other primes retains the same O(1/log T) upper bound by the elementary lattice and block argument of oneprime.md §3. Sift only to a sufficiently small fixed power to allow the extra prime. The factor for these primes has bounded mean, but division by the lower bound may now depend on the fixed H search data. The normalized claim independent of growing ray lists above uses (4) to avoid precisely this loss.
