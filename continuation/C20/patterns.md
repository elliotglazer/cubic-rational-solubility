# C20. Prescribing many tame ramification primes with either local outcome

This strengthens [density.md](density.md) and [wild-movement.md](wild-movement.md) §5. It supplies instances with genuine noncentral tame ramification for the comparison in [C13/quartic.md](../C13/quartic.md) §8.

## Theorem

For each of the two choices D=5,229 there are disjoint positive-Dirichlet-density sets of rational primes G_D and B_D. For **any finite subsets** G⊂G_D and B⊂B_D there is a Zariski-dense set of ordered exact zero-opposition parameters giving smooth cubic surfaces X/Q with the following properties.

* The mixed factor is absolutely simple, the definite lattice is 3I₂ and the full line image is H₃⋊C₄ as in [descent.md](descent.md). Over the ordering field F the two movement characters of H₃ are independent.
* The rational primes below places of F of ramified movement are exactly G∪B. At every such prime the field F splits completely and the two opposite nonzero collision depths occur. There is no other odd-order ramification on the lines over F.
* Over the ordering field at three, the action is unramified central nonzero if D=5, and unramified noncentral if D=229. The local surface has a Q₃-point in either case.
* The completions of Q where X has no point are **exactly** the primes in B. In particular with B empty one obtains Brauer–Manin families with arbitrarily many noncentral ramified tame primes, with either of the preceding actions at three.

The density is in the ordered parameter surface of density.md, and hence in the ordered (x,y)-plane. The sets of good and bad ramification primes in this theorem are selected by Chebotarev. No arbitrary prescribed rational prime outside the corresponding sets is asserted admissible. The theorem is unconditional, with no assertion about existence of global rational points.

## 1. Coefficient curves

Put r=√D. Consider

    E_D:  Y²=X³−432 D³,
    P_5=(40,100),       P_229=(16D,4D²) for D=229.

Write (A,C)=nP_D on E_D and set

    w=12D/A,      z=rC/(3DA),
    b=(rC−36D²)/(rC+36D²),     c=6DA/(rC+36D²).

Then w³+3wz²=4, b=(z−w)/(z+w), c=2/(z+w) and b³+c³=1. At n=1 these are the original coefficients in descent.md and wild-movement.md respectively.

Use the following auxiliary prime L, modulus N and condition on the independent rational parameter j, always taking n≡1 modulo N.

| D | L | order of P_D modulo L, denoted N | condition at L | s |
|---:|---:|---:|---|---|
| 5 | 61 | 21 | j≡0 | (1+r)/2 · (1+jr)/(1−jr) |
| 229 | 43 | 6 | j≡1 | −(15+r)/2 · (1+jr)/(1−jr) |

In both cases N is divisible by three, and we require j≡0 at three. The points P_D have infinite order. For D=5 this was checked in density.md. For D=229 the reduction orders at 43 and 61 are 6 and 21, impossible for a torsion point since its 7-part would survive at 43. These calculations and those below use only small primes, see [patterns.py](patterns.py) and [patterns.txt](patterns.txt).

Write

    a=s³,      Y₀²=(1−a)²+4a/c³,     x=(1+a+Y₀)/2,    y=(1−a+Y₀)/2.

For each fixed n we may take s arbitrarily large in absolute value at the chosen real embedding, by taking j near the pole of its defining Möbius map. This gives Y₀²>0 there and also in the conjugate embedding, since its conjugate is Y₀²/s⁶. The norm −1 of s and the argument of descent.md §3 give the totally real cyclic quartic and F=Q(r,Y₀,ζ). The residue conditions at L are identical to the two original examples, so absolute simplicity and independence follow from their finite certificates.

At three, the reduction of E_D is the cusp Y²=X³. The two starting points reduce to its smooth affine locus. On the smooth group the parameter X/Y is additive, as is seen directly from the line intersection rule. Indeed with X=t⁻²,Y=t⁻³, the three intersection parameters with a line sum to zero since the resulting cubic has zero quadratic coefficient, and inversion negates t. The smooth reduction group has order three. Thus n≡1 mod 3 retains both nonzero reduced coordinates of P_D. This also follows by direct calculation on the integral curve: 3P_D reduces to infinity (the tangent and secant formulas on smooth points), and the formal kernel of reduction acts trivially on the smooth reduction. Consequently c has rational 3-adic valuation one with c/λ²≡−1/r for D=5 and c/3≡−1 at r≡1 for D=229. The arguments of [central.md](central.md) §2 and [wild-short.md](wild-short.md) for D=5, and wild-movement.md for D=229, apply verbatim. For D=5 the varied real size of s is harmless: only its norm −1 and its residue at three are used. The Sylow base and the sign at three are the same as in the original examples.

## 2. A set of primes with compatible reduction conditions

In this section T is a nonzero three-torsion point of E_D whose X-coordinate is nonzero. Such points satisfy

    X³=1728D³,       Y²=1296D³.

Indeed the tangent condition 2T=−T gives the alternatives X=0 or X³=1728D³. At a prime p split in Q(r), for T rational modulo p we may therefore choose the local root r so that rY=36D². Thus nP_D reducing to such a T forces v_p(b)>0 at the chosen prime above p.

Consider these four seed primes; π is the Eisenstein Frobenius of the scalar Fermat curve E₁:z³=u(u−1). The column m is the order of P_D modulo p and M the order of the whole reduced E_D group.

| D | p | local r | m | M | a choice n with n≡1 mod 3 | nP_D | tr π | absolute (π−π̄)/λ |
|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 5 | 919 | 286 | 6 | 972 | 4 | (496,16) | −52 | 18 |
| 5 | 19 | 9 | 3 | 27 | 1 | (2,5) | −7 | 3 |
| 229 | 61 | 31 | 21 | 63 | 7 | (3,35) | −1 | 9 |
| 229 | 37 | 9 | 3 | 27 | 1 | (1,11) | 11 | 3 |

All these primes split in Q(r,ζ). At each, the three-primary projection of P_D in E_D(F_p) is exactly T=nP_D as in the table. It has order three and nonzero X-coordinate. Also M is prime to N/3, which is 7 for D=5 and 2 for D=229. The last two columns come from counting the scalar curve equivalently as Y²=X³+1/4 and using 4p−(tr π)². The first seed for each D has scalar Frobenius on E₁[9], the second does not. Indeed on the free Eisenstein Tate line it is scalar modulo 9 precisely when 9 divides (π−π̄)/λ.

Here are details ensuring that these properties persist on a positive-density set of primes, including the assertion about the **three-primary projection**. Fix a row and write a₀=v₃(M) there. Use the finite Galois extension of Q generated by the following points and constants:

* r,ζ, the nine-division torsion E₁[9], and E_D[N/3],
* E_D[3^(a₀+1)],
* all solutions Z of [3^a₀] Z=P_D−T as T ranges through E_D[3] with nonzero X-coordinate.

This extension is unramified at the seed. Indeed these are good reductions of the elliptic curves and all the orders used are prime to the seed. The multiplication maps for these orders are étale on the good models, so the finite fibres over the integral points are unramified and specialize with their Frobenius action. At any other prime of the same Frobenius conjugacy class, omitting the finitely many bad characteristics, the following facts therefore persist.

1. The prime splits in Q(r,ζ). The scalar test on E₁[9] is unchanged.
2. The cardinality of the reduction group E_D(F_p) is prime to N/3, as seen on E_D[N/3]. Its three-primary subgroup has order exactly 3^a₀, since the fixed part of E_D[3^(a₀+1)] has that order. Any larger three-primary group would yield a larger fixed part already at that exponent.
3. There is a rational pair (T,Z) in the last set of fibres. Equivalently P_D−T belongs to the prime-to-three subgroup of E_D(F_p): multiplication by 3^a₀ kills the three-primary subgroup and is bijective on its complement. Thus the three-primary projection is again of the required kind. At the seed this existence follows from the table, so it persists under conjugation.

By [Chebotarev, Theorem 28.9](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6) the resulting prime set has positive Dirichlet density. Remove any bad characteristics, L, 2 and 3. Denote the first set for each D by G_D and the second by B_D. They are disjoint by the scalar test. The original seeds remain admissible.

## 3. Simultaneous prescription

For each p∈G∪B let d_p be the prime-to-three part of the order of P_D modulo p. Each d_p is prime to N by §2. Choose n≡1 mod N divisible by every d_p. These congruences admit infinitely many positive n. Then nP_D reduces at every prescribed prime to exactly the three-primary projection of P_D, since it has order three and n≡1 mod 3. In particular v_p(b)>0 at the appropriate selected embedding. None of b,c,A vanishes in characteristic zero by the nontorsion of P_D and the displayed relations (or omit finitely many exceptional values).

For this n there are finitely many rational primes with a place of nonzero b-valuation, all split in Q(r) since b has norm one. None is 2 since both quadratic discriminants are 5 mod 8. None is three or L by §1. At each choose the place where b has positive valuation. For p∈G∪B impose

    v_p(1+s³)=1,

which is possible, for example by approximating s=−1+p closely. For every other one of these primes impose s≡1 modulo p. These are open conditions on j because the displayed fractional linear formula for s is nonconstant and invertible on the projective line over the split local field. Together with the conditions at three, L and infinity there are infinitely many j by weak approximation.

At a prescribed prime c is a unit, and the two numbers x,1−y have sum 1+s³ of valuation one and product −(bs/c)³ of valuation 3v_p(b). Their discriminant is a square in Q_p by Hensel, since the product has valuation strictly greater than twice that of the sum and p is odd. Thus F splits completely there. The valuations are 1 and 3v_p(b)−1, both nonzero modulo three, giving noncentral tame ramification of the movement. At the other selected places over the remaining divisors of b the sum is a unit, giving both valuations divisible by three. At all other tame places the movement is unramified by [tame.md](tame.md) §4; that section also proves inertia on all the lines is then trivial over F.

The point criterion of tame.md §2 is precisely the scalar test on E₁[9]. Hence the surface has local points at every place outside B and has no point at every place in B. Its Brauer group modulo constants is zero by tame.md §1. Finally the infinitely many choices of n produce infinitely many b values, since P_D is nontorsion and C determines b by a fractional linear map. For each of these parameters we obtained infinitely many distinct s. The fibre argument of density.md §2 proves the asserted Zariski density.

For example, to combine a noncentral unramified wild movement and a genuine but soluble noncentral tame collision, take D=229, G={61}, B empty and n≡7 mod 42. To retain instead the central wild action take D=5, G={919}, B empty and n≡22 mod 42.
