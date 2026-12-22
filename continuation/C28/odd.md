# C28. Odd long exponents in the multiplier-two model

Continue [height-split.md §9](height-split.md) with full line image H₃ over Q, positive scalar on the definite pair, intrinsic m=3, elementary λ-lengths (2,2b), short norm negative, and D₀=2d² where d is prime to three. **Here b is odd and b≥3.** The long norm is positive.

For k=Q(ζ) define the height of an element represented by a primitive Eisenstein fraction X/Y as max(|X|,|Y|), with the ordinary complex absolute value. This agrees with the rational height on Q. There are normalized six-label roots s,t with

    labels  s³, t³, 1, (st)³, 0, ∞,          s rational,   t·bar t=1,
    max(height(s),height(t)) > 10¹².                               (1)

Unlike the even case the height bound is on the maximum of **both** roots. This is a necessary condition, subject to the same geometric and division inputs as height-split.md. It uses no Sha or local-solubility assumption.

## 1. The phases can be made simultaneous

Use the rational gluing in height-split.md §§1,9. In this parity the semilinear action on E,e,f,g has signs −,+,−,− up to common sign. The associated permutation is (13)(24)(56), so the base action is T↦a/bar T. Since d_label=ac by the multiplier-two involution, the labels a,c satisfy a rational, c·bar c=1. Choose the rational root s of a and initially any norm-one root t₀ of c.

Use (2)–(3) of height-split.md, replacing the second row character β' there by **zero** since b≥3. The true long movement β is still independent of α. At every p in the nonempty tame line-ramification support S, (4) is replaced by

    p=z₀²+3⁷w²,         w≠0,                                      (2)

by the same determinant argument. Work at each prime over p. As in height-split.md §2 both a and c reduce to −1, and v(a−c),v(1−ac) have opposite nonzero residues modulo three. Write s≡−ζⁱ, t₀≡−ζʲ. The first and third rows of (3) **separately** have zero valuation, so the root-phase exponents l,m,n there satisfy

    l+i−m−j=0,       n+i+j=0.

In particular 2i=m−l−n is constant. Since s is rational, i changes sign at conjugate primes. Thus i=0 everywhere, n=m−l and j=l−m. Take t=ζ^(m−l)t₀. Both s and t now reduce to −1 at every prime above S and the original adapted roots are

    (ζ^l s, ζ^l t, 1, st).

The common phase on positions 1 and 2 can be removed without changing (3). Indeed the vector (1,1,0,0) is killed by the weighted Laplacian on the six first differences, directly from the values (h−α,−h,h,h,−h,h+α) in order 12,13,14,23,24,34. The phase formulas for F and its diagonal in [split.md §§3–4](split.md) give the assertion since F=0. We therefore use (s,t,1,st) throughout.

## 2. One norm-one parameter is a rational cube in a new coordinate

Define

    x=−(1−ζt)/(ζ(1−ζ²t)),     t=(1+ζx)/(ζ+x).

Then x is rational by the norm-one condition and [x]=r(t) in the notation of height-split.md. We prove

    x=z³,       z=M/N rational.                                  (3)

At a prime away from three the valuation of r(t) is zero modulo three unless t is a unit, C=v(c−1) is positive and C is nonzero modulo three. In this last case v(a−1)>C as in height-split.md §3. Write s≡ζⁱ, t≡ζʲ. The valuation of the third row r(s)+r(t)+r(st) is jC modulo three, exactly as in that section. Hence j=0, giving the claimed divisibility of v(r(t)) in all cases away from three.

At three use v(λ)=1 and recall α=0 locally. The element t is a unit. So is s. Otherwise [a−1]=0 since s is rational and v(a) is a nonzero multiple of six, giving h=0 locally. The four labels would have two scales with two labels each, forcing a nonzero F component by the calculation in split.md §4. Also a and c both reduce to 1. If both reduced to −1, their differences from 1 would both have class [2], contrary to (2) of height-split.md. If just one reduced to −1, the four labels would have two of each sign. The same-sign differences have valuations divisible by three, since the opposite-sign class is a unit and all six are ±h. The final sum of (3) in height-split.md would have valuation 4 modulo three by the two-pair argument of §5 there.

Thus s≡1 modulo λ² and we can write t=ζʲu with u≡1 modulo λ². For any y≡1 modulo λ² the valuation of r(ζʲ y) is −j v(y³−1) modulo three. Indeed the three linear factors of y³−1 have valuations v(y−1),1,1. In the third row the two terms from t and st have v(c−1) and v(ac−1) congruent by the first equations, so the row again has valuation jC modulo three. Hence r(t) has valuation zero modulo three here too. Since x is rational, including at the ramified prime of index two, every rational valuation of x is divisible by three. This proves (3).

We can invert s,t simultaneously as before and thus z as well. Take M,N coprime with |M|>N>0, since x=±1 would give c=±1. We have 3∤M+N. Otherwise x≡−1 modulo nine and the displayed t is −1 modulo λ, excluded above. In particular the numerator and denominator in

    t=(N³+ζ M³)/(ζ N³+M³)

are coprime Eisenstein integers, since a common prime must divide 1−ζ². Put

    F=M⁶−M³N³+N⁶ = height(t)².

Each p in S divides M³+N³ to an exponent e_p nonzero modulo three, and satisfies

    v_p(s+1)=e_p.                                                 (4)

Indeed the two valuations v(a+1),v(c+1) coincide and equal the smaller of the two unequal mixed valuations as in height-split.md §2. At p, cubing preserves relative depth at −1, as does the displayed transformation from x to t.

## 3. Conditions involving both heights

Write s=P/Q with primitive rational integers and Q positive. The following product condition is useful:

    |P Q| / F is a rational cube.                                (5)

To prove it, take q≠3 and a place above q, and put X=v(s), Y=v(t). If either is nonzero then h=0 locally, since the corresponding cube difference from 1 is a cube. Also α=0 locally because at least one of the two mixed differences is a cube by unequal valuations. Thus each of the six differences of labels has valuation divisible by three. In the last sum of (3) in height-split.md the contribution of any pair of roots has valuation twice the smaller root valuation modulo three. This is immediate for unequal valuations. For equal valuations, scale to units and factor the difference of cubes. If the unit ratio reduces to 1 then the quadratic factor is a unit, and otherwise its valuation is a multiple of three.

The four root valuations are X,Y,0,X+Y. After subtracting their minimum, which changes the sum by a multiple of twelve, these become 0,r,R,r+R in increasing order, with r=min(|X|,|Y|), R=max(|X|,|Y|). Hence 4r+2R≡0 modulo three and |X|≡|Y|. The first absolute valuation equals v_q(PQ). The second equals v_q(F) at any prime dividing F: the coprime numerator and denominator are conjugate up to a unit, and all such primes are split. In fact every prime dividing F is 1 modulo eighteen, since the reduction of M/N has exact order eighteen and q=2,3 are impossible. At three both valuations are zero. This proves (5), and also shows that α vanishes locally at every prime dividing F.

For q≠3 with C=v_q(M³−N³) nonzero modulo three, we have v(c−1)=C, since

    c−1=3λ x(1−x)/(ζ+x)³.

As in height-split.md §3, α vanishes locally and v(a−1)>C with residue −C modulo three. In particular

    P³≡Q³ modulo q^(C+(C mod 3)).                              (6)

At each q≠2,3 outside S dividing M³+N³ to exponent nonzero modulo three, the proof of (9) in height-split.md shows again that α vanishes locally, since v(c+1)=v_q(M³+N³).

Finally s≡1 modulo nine. Indeed s is a rational unit reducing to 1 at three. Depth v(a−1)=4 is impossible since the same valuation comparison would require v(c−1)<4, whereas c is a cube unit reducing to 1. We use also the possible stronger condition when C₃=v(c−1) is nonzero modulo three. If 3 divides MN then C₃ is a multiple of three by the displayed formula, including when x has negative valuation. Otherwise C₃=5+2v₃(M−N). Let f be the least integer at least two with

    2f+2>C₃,       2f+2≡−C₃ modulo three

in the nonzero residue case, and put f=2 otherwise. Then

    P≡Q modulo 3^f.                                              (7)

This uses v(a−1)=2v₃(s−1)+2 and the comparison from the first equations with α locally zero.

## 4. Finite test of the norm-one parameter

Suppose both heights are at most H=10¹². Since F≥3M⁶/4 we may take |M|≤10,500. The C++17 test [height-odd.cpp](height-odd.cpp) uses this slightly larger range without imposing the exact F bound. It tries the admissible primes (2) through 3·10,500², testing primality by a sieve. Each p in S divides either M+N or B=M²−MN+N², and at least one such prime must occur.

The first enumeration uses the multiples of p in the first case. In the second case, for ζ=(−1+λ)/2 one of the two conjugates of z₀+27wλ must divide M+ζN. Multiply both conjugates separately by r+uζ with norm at most 3·10,500²/p, using the bounds 3r²,3u²≤4(r²−ru+u²). This enumerates the whole second case. A separate run with the command-line argument `direct` instead marks all admissible multiples through the bound and sweeps every M,N in the sector. The two sorted outputs agree byte for byte.

For each pair, try all nonempty supports S satisfying (2) and the exponent condition of (4). Count a support only at the step associated with its smallest prime. For a single p the two additive characters necessarily span the fields of conductors p and nine. Hence p≡1 modulo nine by the tame decomposition restriction, as in split.md §5. In every case α is a sum of characters of conductors in S with all coefficients nonzero and no conductor-nine part, by vanishing at three. As in height-split.md §7, test every such vector up to sign against the required splitting rows obtained in §3:

* q≠2,3 dividing M³−N³ to exponent nonzero modulo three,
* q≠2,3 outside S dividing M³+N³ to exponent nonzero modulo three,
* q dividing F among the small primes tested through ⌊√(3·10,500²)⌋.

The last test is deliberately partial, which only enlarges the remaining set. The two implementations gave 706,018 singleton, 13,759 two-prime and 19 three-prime trials. Of these, 23,948 pass the first two groups of rows and 8,550 pass the last. The [saved list](odd-pairs.txt) has two header rows and then |M|,M,N followed by S.

## 5. Finite test of the rational root

The remaining [integer calculation](height_odd.py) uses the modulus L which is the product of the mutually coprime moduli in (4), (6) and (7). For (4) take a=∏_{p∈S}p^{e_p} and use P≡−Q modulo a. In (6) each ratio P/Q is a cube root of unity modulo the indicated prime power. All possibilities are enumerated: at 2 and primes 2 modulo three the root is 1, and otherwise the three roots are obtained by powering a unit by one third of the order of the group of units until a nonidentity root is found. In (7) use just 1.

**Large modulus.** For each combined residue R of P/Q modulo L, reduce the lattice with basis (L,0),(R,1) by the elementary two-dimensional nearest-integer reduction. If its new basis is X,Y with |X|≤|Y|, write the vector (P,Q) as uX+vY. Set B=H(|X₁|+|X₂|). Then

    |v|L≤B,      |u(X·X)+v(X·Y)|≤B,

by taking the determinant and dot product with X. This bounds both loops. If v=0 only ±X can be primitive. Test every primitive candidate inside the height rectangle by (5), checking that both numerator and denominator after cancellation are exact cubes.

**Small modulus.** Remove all cube factors of F, giving its cube-free representative K. After small prime division it suffices to test the integers 1 modulo eighteen through the cube root of the remaining factor, because these include all its possible prime cube divisors. Now

    P Q = ε K r³,      1≤r≤(H²/K)^(1/3),     ε=±1.

The right-hand side J must be coprime to L. Its sign is determined by J≡1 modulo three. For q in (6) the congruence Q²≡J modulo q^e has to be soluble, and the possible Q residues in the original problem are its roots multiplied by the cube roots of unity. Indeed multiplying by a cube root of unity squares to its inverse. For (7) use the unmodified square roots. At each p in (4) use the roots of −J. Square roots are computed by elementary powering modulo odd primes and simple lifting, with both next digits tried at each power of two. Combine all resulting classes of Q modulo L. Test 1≤Q≤H, Q dividing J and the height and primitivity for P=J/Q.

With the cut between methods at 10²¹, the first method treats 8,408 parameter-support choices and enumerates 143,618 candidate lattice points. The second treats 142 choices with 26,536 products passing the coprimality check. Neither gives a single surviving pair. Moving the cut to either 10²⁰ or 10²² gives the same conclusion, see [odd-bound.txt](odd-bound.txt). The [independent helper tests](check_odd.py) compare both methods with direct bounded searches on 128 small instances and check 7,230 lattices and 6,850 square-root inputs by brute force, see [odd-check.txt](odd-check.txt). This proves (1).

For reproduction in this directory, compile height-odd.cpp with C++17 and save the sorted output of either mode as odd-pairs.txt. Then run height_odd.py under Python 3. The included file height_full.py supplies the prime table and factor generator. No third-party package is needed.

**Scope.** Together with height-split.md §9 this covers every b≥2 when the short norm is negative and D₀ is twice a square. For even b the lower bound applies just to t. For odd b the rational parameter z need not itself be large: it is the combination of (4)–(7) with both height bounds that gives the exclusion. None of these bounds rules out larger auxiliary heights or establishes solubility of the original cubic.
