# C28. The multiplier-two case with unequal lengths

Assume the full scalar H₃ hypotheses of [result.md §1](result.md) over Q, intrinsic m=3, elementary λ-lengths (2,4), negative short norm and determinant 3³D₀ with **D₀=2**. The long norm is then positive. The argument uses the fourfold recognition, first kernel and division calculations of [C13, sextic.md §§1,7,9–10](../C13/sextic.md), as in [split.md](split.md). It gives a necessary condition only, with no Sha or local-solubility assumption.

There is a rational parameter t=P/Q, in lowest terms. Its height satisfies

    max(|P|,|Q|) > 10¹².                                         (1)

The parameter is a cube root of one of the normalized six branch labels, not a coefficient of the original surface. No exclusion above this bound is claimed.

## 1. Rational gluing and labels

In [auxiliary.md §§1–2](auxiliary.md) the gluing to the majority elliptic factor E of multiplier two can be made over Q. Indeed at two the two discriminant spaces are one-dimensional nonsingular Hermitian lines over F₄. The positive actions agree and are scalar. Each conjugate-linear involution has a fixed generator, by multiplying any generator by a suitable element of F₄*. Sending one such generator to the other is a Galois-compatible anti-isometry, since there is only one nonzero norm value in F₂. We may choose either of the two quadratic descent signs of E, since they agree on its two-torsion. This does not change its positive action.

In the normalization of split.md §1 choose the sign on the extra E axis negative, relative to e. Then the actions on E,e,f,g modulo λ are −,+,−,+ up to common sign by result.md §1. The fourfold is a Jacobian over the algebraic closure with labels ordered over k=Q(ζ). The conjugate curve is identified with it by Torelli, up to a common sign on its Jacobian. This identification respects the cyclic deck group and induces an identification of the two base lines. The projective action on the first kernel is faithful on the permutations of labels, as in C13. It is precisely (13)(24) in the label order

    a, c, 1, d, 0, ∞.

Indeed the four axes displayed in split.md §1 are eigenvectors of this permutation with the four indicated eigenvalues. By [split-partition.md §3](split-partition.md), the multiplier-two involution gives d=ac. The semilinear base map fixes zero and infinity, and interchanges 1 and a. Hence it is T↦a·bar T and we have a·bar a=1 and bar c=c. All four finite nonzero labels are cubes by split.md §1. Thus

    a=s³ with s in k, s·bar s=1,      c=t³ with t in Q*,     d=(st)³.

The degree-two norm gives the rational cube root of c. We have t≠1 by distinctness and t≠−1 by the genus-two involution argument of [rank.md §3](rank.md). We may invert t if necessary, by interchanging 1,2 and 3,4 and dividing all finite labels by ac. This replaces s,t simultaneously by their reciprocals. Normalize P+Q>0 by a common sign.

Write h=[c−1] in k*/k*³, additively. Let α,β be the short and long additive characters in Kummer notation, independent and anti-invariant under conjugation. The required equations of split.md §§1,3 are

    [a−1]=−h,   [a−c]=h−α,   [1−ac]=h+α,                        (2)

    A=(ζ^l s, ζ^m t, 1, ζ^n st) for some l,m,n in F₃,
    r(z)=[(1−ζ z)/(1−ζ² z)]−[ζ],
    Fᵢ=Σ_{j≠i} r(Aⱼ/Aᵢ)=β' eᵢ,     e=(1,−1,1,−1),
    Σ_{i<j}[Aᵢ²+AᵢAⱼ+Aⱼ²]=0.                                    (3)

Here β' is a nonzero multiple of β. We have used a common root of unity to make the third root 1. Shifting all four roots by a common phase preserves (3).

Write S for the nonempty set of tame line-ramification primes. The input of [result.md §§7,14](result.md) is that at each p in S the short character ramifies, h is unramified, and

    p=z²+3⁵w²,        z,w in Z, w≠0.                             (4)

Indeed insert D₀=2 in that note's (IX). Here noncentral inertia moves the short direction, and its two distinct nontrivial normalized eigenvalues are ζ,ζ², so the normalized first-digit trace, which gives the opposition, is zero. Purely central inertia away from three is excluded in this line setting. In particular the primes in S are odd and split in k.

## 2. Tame ramification and the phases

Work at either prime over p in S and use the integral valuation v. Put D=v(a−c), D'=v(1−ac). By (2) these have opposite nonzero residues modulo three. Since a,c are cubes, they must have equal valuation and their product valuation zero, so both are units. Their residues are equal to each other and to their reciprocals, hence ±1. The value +1 is impossible. Indeed in that case v(a−1), v(c−1) are both multiples of three and

    min(D,D')=min(v(a−1),v(c−1)),

by the invertible linear part at (1,1) since p is odd. Therefore a,c both reduce to −1. The same linear argument at (−1,−1), using that D≠D', gives

    v(c+1)=v(a+1)=min(D,D') ≢ 0 modulo three.

Write s≡−ζⁱ, t≡−ζʲ at this place. Whenever a ratio u reduces to ζ^k its r-value has valuation −k v(1−u³) modulo three. This follows by factoring 1−u³, since ζ remains of order three. Only the pairs 12 and 34 contribute valuations to the first and third rows of (3). Their equality gives

    (l+i−m−j)D ≡ −(n+i+j)D',    hence    l−m−n+j=0.

At the conjugate place j changes sign because t is rational. Thus j=0 and l=m+n. In particular

    p | P+Q,      v_p(P+Q) ≢ 0 modulo three     for every p in S. (5)

The phase relation is global.

## 3. Splitting at divisors of P−Q, and the Eisenstein norm

Let q≠3 be any rational prime with C=v_q(c−1) not divisible by three. Then C>0 and a,c are units by (2). This prime is outside S. Indeed (5) and the oddness of p in S exclude it there. Thus v(a−1)≡−C, and v(a−c),v(1−ac)≡C. These force v(a−1)>C. Therefore a−c and 1−ac are both congruent to 1−c up to a factor of positive unit depth. Such factors are cubes at q≠3. It follows immediately that α is locally zero.

Take s≡ζⁱ and t≡ζʲ at a chosen place. The third row in (3) has valuation

    (l+i)C−(m+j)C−(n+i+j)C=(l−m−n+j)C=jC     modulo three.

This must be zero, since β is unramified. Thus t≡1. In particular no prime outside three occurs with noncubic exponent in

    B=P²+PQ+Q².

Indeed the other factor P−Q of P³−Q³ is coprime to B outside three. We have proved

    B is a cube or three times a cube.                           (6)

In the second case v₃(B)=1 by direct substitution.

Also β is locally zero at every q under consideration. To verify this, choose a phase of s reducing to 1 and use the roots (s,t,1,st) with this phase. All four reduce to 1, hence their r-values vanish, since r(1)=0. The change of roots from these to the adapted ones has exponent vector k with eᵗk=0 by l=m+n, including the equal phase change of s in positions 1 and 4. By split.md §4's phase formula the change of F is the weighted Laplacian applied to k. Here that Laplacian is h eeᵗ by (2) and the local vanishing of α, so F remains zero. In particular

    α and β vanish locally at q≠3 if v_q(P−Q) ≢ 0 modulo three.    (7)

Here and below vanishing over the completion of k also gives vanishing over Q_q, since the local extension degree divides two.

## 4. Additional necessary splitting and valuation conditions

If q≠3 divides PQ then h is locally zero, since t³−1 is a cube up to a unit of positive relative depth. At least one of a−c and 1−ac is a cube for the same reason, by unequal valuations in at least one of the two differences. Consequently α vanishes there. If q is inert then s is a unit by its norm. Put y=v_q(t)≠0. In (3) the root valuations are (0,y,0,y). The two pairs within a common scale contribute 0 and 2y modulo three to the final sum of valuations. Indeed after scaling, the ratio U of each pair has U³=a or 1/a and v(U³−1)≡0. So the valuation of U²+U+1 is divisible by three, whether U reduces to 1 or not. The four cross pairs each contribute 2min(0,y). Thus 2y+8min(0,y)≡0, which forces y≡0. We have proved

    α vanishes at every q≠3 dividing PQ,
    v_q(PQ) is divisible by three whenever q≡2 modulo three.       (8)

Finally let q≠2,3 be outside S and divide P+Q to exponent E not divisible by three. Then v(c+1)=E. The two quantities a−c and 1−ac differ by (a−1)(1+c). If a is not a unit reducing to −1, their ratio is congruent to 1 modulo the maximal ideal, including when v(a)<0. Otherwise their difference has valuation E, but their individual valuations are multiples of three by (2), because c−1 is a unit and α is unramified. The two valuations must coincide and be less than E. Again their ratio is congruent to 1. Hence

    α vanishes at q outside S, q≠2,3, if v_q(P+Q) ≢ 0 modulo three. (9)

## 5. The two cases at three

Here v(λ)=1, λ²=−3. Recall from split.md §§2,4 that α vanishes locally at three and β does too unless the labels have two different valuation scales. We detail the implications in our coordinates.

If t is a three-adic unit, it must satisfy

    t≡1 modulo nine,      B=3N³ for an integer N>0.               (10)

Suppose first that t≡−1 modulo three. Then c≡−1 modulo λ⁴ and h=[2] locally, nonzero. By (2) and a·bar a=1, a must reduce to 1, since the opposite residue would give [a−1]=[2] instead of −[2]. So the internal pairs 13 and 24 have relative differences of depth at least six: their valuations are divisible by three and at least four since a is a cube unit. Choose the four root phases nearest the corresponding signs. For each internal pair the factor Aᵢ²+AᵢAⱼ+Aⱼ² has valuation two, while the cross pairs have valuation zero. These valuations remain unchanged modulo three upon changing phases, since for each internal pair the three linear factors of the difference of cubes have valuations 1,1 and a multiple of three minus 2. This contradicts the last equation of (3).

Now t≡1 modulo three. If t is not 1 modulo nine then v(c−1)=4. By the same valuation argument as in §3, using α=0 locally, we have v(a−1)>4. This is exactly the minimum-depth-four case excluded by the diagonal equation in split.md §4. This proves (10) by (6). In the unit case β vanishes locally at three since all four labels are units, so at least two distinct primes occur in S by independence of α,β.

If t is a nonunit, use inversion to arrange v₃(t)>0. Then h=0 locally since c has depth ≥6. In split.md §4 the two groups at unequal scales have size two each and give a nonzero grade-one component of F. Thus we are in that note's exceptional case, and in particular 27c is a ninth power in k₃. Since c=t³ this implies 3t is a cube in Q₃, by taking the quadratic norm to remove any cube root of unity. Consequently

    P=3^e P₀,    e≥2, e≡2 modulo three,    P₀≡±Q modulo nine,
    B=N³ for an integer N>0.                                   (11)

## 6. Two explicit binary cubics

Outside λ the two conjugates of P−ζQ are coprime in Z[ζ] by primitivity. Thus by (6), unique factorization and (10)–(11) we can write

    P−ζQ=(1−ζ)(m+nζ)³    in the unit case,
    P−ζQ=ζ(m+nζ)³        in the nonunit case.                    (12)

Indeed after removing the indicated λ factor if any, the only unit ambiguity up to sign is ζ^i. A unit at λ has rational cube modulo three. In (10) the quotient by 1−ζ is congruent to Q modulo three since P−Q is divisible by nine. In (11) the original element is congruent to −ζQ. This determines i, and the sign is absorbed by the cube. Here m,n are new integer parameters, unrelated to the root phases of (3).

We may take m>n>0, up to restoring the common sign of P,Q. This is the sixty-degree sector for the six Eisenstein units. Boundary rays would give P=Q or P=0. We have gcd(m,n)=1 and m+n prime to three. Write N=m²−mn+n². Direct expansion gives, before the common sign adjustment,

    unit       P=m³+n³+3m²n−6mn²,      Q=m³+n³−6m²n+3mn²,
               P−Q=9mn(m−n),           P+Q=(m+n)(2m−n)(m−2n),

    nonunit    P=−3mn(m−n),             Q=3m²n−m³−n³.

Let H be an upper bound on max(|P|,|Q|). In (10) each of the three linear factors of P+Q has absolute value at most 2√N≤2H^(1/3), since 3N³≤3H². In particular the second smallest prime fulfilling (4), namely 439, gives H≥439³/8 in the unit case. In (11) we have 9m⁶≤64H² since N≥3m²/4 and N³≤3H². Furthermore each of m,n,m−n individually has only multiples of three for its inert valuations by (8) and their pairwise coprimality.

## 7. Exact sieve for (1)

By Kronecker–Weber, α belongs to the span of the cubic characters of prime conductors p in S, with every coefficient nonzero. Indeed α is locally zero at three, and a cubic character on the units at p≠3 factors through the residue field. In the unit case β belongs to the same span. For q outside S use the row

    L(q)=(L_p(q))_{p in S},

where L_p is any additive logarithm of q^((p−1)/3) in the group of cube roots modulo p. The restrictions (7)–(9) say exactly that all indicated rows annihilate the coefficient vector of α. For (7) in the unit case the common kernel must also contain β and hence have at least nine elements.

The standalone test [height_full.py](height_full.py) uses only integer arithmetic. Here is its enumeration for H=10¹².

* In the unit case the bound for each of u=m+n, v=2m−n, w=m−2n is 20,000, less than the product 307·439 of the first two allowable primes. Two distinct factors must therefore have admissible divisors. We have v=u+w, |w|<min(u,v) and u≠v. For all distinct positive admissible multiples x<y through 20,000, enumerate the six choices of (u,v) given by (x,y),(y,x),(y,y−x),(y,y+x),(y−x,y),(y+x,y). This covers every pair with two such factors. Recover m=(u+v)/3, n=u−m, and test the integrality, size and primitivity conditions of §6.
* In the nonunit case enumerate the complete bounded sector of §6 after the inert tests on m,n,m−n. Apply (11), the height bound and primitivity, and test the remaining inert valuations of Q.
* In either case try every subset S of the primes in (5) with shape (4), of cardinality at least two for units and one for nonunits. For units first require the nine-element kernel from (7) and check (8)'s inert valuations. In both cases enumerate all potential α with first coefficient one and every other coefficient ±1. Apply the vanishing in (8), then (7), then (9). Factoring uses a sieve of primes through ⌊√(2H)⌋+1 and trial division.

The counts in [height-full.txt](height-full.txt) are as follows. In the unit case 52,056 pairs give 52,900 two-prime and 422 three-prime supports. Of these 672 pass the nine-element kernel test, 46 pass the inert tests and eight pass the α tests through (7). In the nonunit case 29,355 pairs give 6,579 after the Q test, with 584 single-prime and eleven two-prime supports. Eleven supports pass (8)'s α test and three pass (7). In both cases (9) removes every remaining support. This proves (1).

An independent implementation [height-split.cpp](height-split.cpp) sweeps the whole sector in both cases, with no generation from pairs of admissible multiples. It orients the cubic logarithms by the smaller integral root and enumerates all vectors including scalar multiples, imposing (7) before (8). The [output](height-cpp.txt) agrees on all comparable counts. The integer square root function corrects its initial estimate by exact multiplication. The products of residue classes and the bounds for sixth powers are computed in 128-bit integers.

## 8. The central character when there is just one tame prime

There is an additional structural condition independent of the height bound. If S={p}, then the decomposition group on the lines at three is cyclic. Both relative depths in [split.md §6](split.md) are at least fifteen. Moreover

    p≥8011,      or p≥26407 if X(Q_p) is nonempty.

In fact this is the nonunit case. The short field is the cyclic cubic field of prime conductor p, and the other abelian generator can be taken of conductor nine. Thus p≡1 modulo nine and 3 is a cube modulo p as in split.md §5. By (8) every prime dividing m,n,m−n in (12) is a cube modulo p. Put η=m/n modulo p, well-defined since p divides P+Q but not P. The nonunit cubic gives

    η³−3η+1=0,

and η and η−1 are cubes. The other roots η²−2=1−1/η and −1/(η−1) are therefore cubes as well. These are the three numbers ηᵢ=ξⁱ+ξ^(−i) for a primitive ninth root ξ in F_p, with i running through the units modulo nine up to sign. The three numbers 2−ηᵢ have mutually cubic ratios, since

    (2−η_{2i})/(2−ηᵢ) = 2+ηᵢ = (η_{i/2})².

Consequently A(9,p)=0 in split.md §5, since its three unweighted logarithms coincide. The asserted cyclicity follows from (5) there. By (6) there the equal relative depths v(a−1) are multiples of three at least twelve. Since conjugation takes a−1 to −(a−1)/a and a≡1, its leading coefficient changes sign. Complex conjugation negates λ and fixes the residue field, so this depth is odd and hence at least fifteen.

Finally intersect A(9,p)=0 with A(p,9)=0 of split.md §5 and (4). The first surviving prime is 8011. With a local point [C20, determinant.md](../C20/determinant.md) replaces 3⁵ in (4) by 3⁷, and the first survivor is 26407. See [height_central.py](height_central.py) and [its log](height-central.txt) for the full lists, using the checked period routines of split.md §5. This does not exhibit a line field or a surface attaining either bound.

## 9. Extension to square multiples and all even long exponents

The height conclusion (1) in fact holds under the following broader hypotheses, keeping the same rational full H₃ and negative short norm:

    D₀=2d² with d prime to three,        (2,2b) with b even, b≥2.

First, the multiplier-two model still exists **over Q**. By [auxiliary.md §§1,4](auxiliary.md) the mixed discriminant at every q≠3 is cyclic as an Eisenstein module. For q odd of exponent 2a divide by its characteristic middle subgroup q^a times this discriminant. This is maximal isotropic, since its linking pairings are integral and its order is the square root of the total order. At q=2 of exponent 2a+1 divide by 2^{a+1} times the discriminant, leaving a nonsingular residue line. Each subgroup is intrinsic, hence stable over Q even at split primes. The positive action is the common scalar on the remaining line. The gluing of §1 applies verbatim. All changes are at primes other than three and the sign on g is positive for even b. In particular (1) and §8 already extend to b=2 with this larger D₀, since the necessary shape (4) remains valid.

For b≥4 even, (3) now holds with β'=0 by split.md §3. The arguments of §§2–3 through (6) are unchanged, using the zero third row. The nonunit case at three is impossible, since it would give the nonzero F component in §5. Thus (10) and the unit part of (12) hold. We do **not** need to assume that the actual long β vanishes locally. Each p in S divides a linear factor of absolute value at most 2H^(1/3) and satisfies the sharper formula

    p=z²+3^(2b+1)d⁴w²,      w≠0.

For H≤10¹² this leaves only b=4, d=1. Through 20,000 the only primes of the shape z²+3⁹w² are 19687 and 19699, by testing w=1 and 1≤z≤17. Neither is 1 modulo nine. If there were only one such prime, the two abelian characters would span the conductor-p and conductor-nine characters. The second one would have to vanish on Frobenius at p by the cyclic projection of the tame decomposition group, a contradiction. Both primes therefore occur. In the notation u,v,w of §7, |w|<min(u,v) implies |w|<10,000 since max(u,v)=min(u,v)+|w|. So u,v are 19687,19699 in some order. But u+v=3m and both numbers are 1 modulo three. This finishes the extension.

For odd b the sign on g is negative. In the same multiplier-two construction the conjugate permutation becomes (13)(24)(56), making a rational and c of norm one. The relation (6) for the rational label no longer follows by the argument in §3, and no odd-b version of (1) is claimed.
