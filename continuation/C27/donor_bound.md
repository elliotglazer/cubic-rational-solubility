# A uniform lower bound for the sign projection over every 3-adic field

## Statement

Use the reversed d=−2 CM frame of C07 §2 and C08 `branch.md`. Let F be **any** finite extension of Q₃, with ramification index e and residue degree f. For c∈F×/F×³ write P_X for the pure first sign projection of the branch Kummer group at c. Equivalently this is the first projection of the corresponding Kummer group on the unquotiented sum-zero triple, twisted by the sign. Then

    dim P_X ≥ [F:Q₃]/2 + dim μ₃(F).                               (1)

Here dim μ₃(F) is one or zero over F₃. More precisely, when F does not contain ζ,

    dim P_X ≥ f·⌈e/2⌉.                                           (2)

There are no upper-condition, solubility or tame restrictions. In particular this covers all degrees divisible by three. It excludes the possibility of a negative individual sign contribution at three to the pure-first Euler index of C07 and C08. It does not exclude a different global organization of the lifts.

Write E=F(ζ), π=2ζ+1, d the ramification index of E/F, v the integral valuation on E, and m=v(π), so 2m=de. Denote the scalar images by W(c),W(−c) over E and their sign parts by X(c),X(−c) over F in the Kummer convention of `uniform.md`. The sign part in cube classes is the invariant part, and when E=F it is the full space. We use

    X(c)+X(−c) ⊆ P_X                                          (3)

by CM gluing, as in C07 §4.1. An actual tangent ratio H with [H(1+H)]=c contributes [H] to W(c), and the flex contributes c. The scalar dimension over E is 1+[E:Q₃]/2 since the CM difference squares to −3 and has rational kernel of order three. Thus (1) holds at once when E=F. We assume E/F quadratic below. Then d=2 for e odd, d=1 for e even. This follows by adjoining √−3. In the even case its unit part must be a nonsquare since E≠F.

All grades in the scalar counts are measured in **F**. We use E grades only in §1 and where specified in §4. Let ϖ be a uniformizer of F. Each positive grade i<3e/2 prime to three gives f cube-class dimensions. Cubes remove the intermediate multiples of three by successive extraction of residue roots. Above 3e/2 all units are cubes. At 3e/2 if integral there is no further F grade, since the residual map for the cube of 1+ϖ^(e/2)z is a linearized cubic with nonzero kernel precisely when −3 is a square in F. These facts follow by comparing the terms of the cube expansion. We say a subspace supplies a grade when it contains classes with all prescribed leading digits at that grade, possibly with higher terms. Distinct supplied grades give independent contributions of f.

## 1. Two mixed tangent calculations

This section uses E grades. For a nontrivial unit class choose C=1+κ with δ=v(κ)<3m and 3∤δ. This is possible because C is from F and the preceding filtration applies. Set D=E(α), α³=C. For the trivial class use C=1, D=E, α=1 and regard δ as infinite when testing an inequality on the input.

Recall the following consequence of `local-branches.md`. Suppose two points on the C and C⁻¹ twists have equal scalar class y, and write them after untwisting as H_±,Z_± on H(1+H)+Z³=0. Then the product

    f_R(H₊,Z₊) f_R(H₋,Z₋),
    f_R(H,Z)=(1+ζ²x−πZ)/x,            x=1+H,

is, modulo cubes in D, the restriction of some pure first branch class over E. One may take its invariant part, i.e. half the norm in additive notation, to obtain a sign class over F. To verify the assertion, take λ³ divisions V_± with displacements yS+r_±R₀+p_±T_E in the notation of `donor7.md` §3. In the gluing of (−V₋,V₊), the S terms cancel except for the multiple of e₂ and the only middle term is (r₋+r₊)L₁, modulo constants in R₀. Applying the triple difference gives a displacement purely on e₁ with coefficient r₋+r₊ up to a fixed sign. Over D this coefficient is given by the displayed tangent product, as evaluated using the two λ² displacements. Inverting the result if necessary gives the indicated class. No condition on the sign of y is needed. For descent one may take the quadratic norm divided by two since restriction and norm preserve the point conditions. The involution of E over F extends to D fixing α.

For precision, write n for an input E grade prime to three, 0<n<3m. For nontrivial C the restriction has D grade, in the integral valuation of D,

    R(n)=6m+3n−2δ if n<δ,     R(n)=6m+n if n>δ.

At n=δ the same grade holds unless subtraction of a multiple of c raises the input grade. The formula and this exception are proved in `uniform.md` §2 by expanding a unit against powers of κ and cubes. That proof uses only 3∤δ, not 3∤m or the residue degree. For nonzero valuation the leading grade is 6m−2δ. Indeed κ/(α−1)³=1+3α/(α−1)² and κ has valuation prime to three. Multiplication by a unit cannot remove this grade by the displayed formula. Consequently, if the tangent product agrees with the restriction of a unit of E of grade n up to cubes and terms strictly above R(n), the desired grade in the pure image follows, allowing addition of a multiple of c by (3). If the unit is fixed by the involution, projection to the invariant part keeps this leading digit. When D=E one simply uses the input precision n.

**Unramified test.** Suppose 3∤e and δ>m, or C=1. Then P_X supplies grade e in F. Choose any unit b∈F and put

    Z_±=πbα^±¹,       H_±=−1+x_±,       x_±(1−x_±)=Z_±³,

using the small root. The scalar classes coincide since x_±≡(πb)³ through E grade 3m. In D cube classes 1/x_± equals 1−x_±. Thus the product is represented by

    ∏_± (1−x_±)(1+ζ²x_±−πZ_±)
           ≡ 1−2π²b−π²b(α−1)²/α

through E grade 3m, using ζ²−1 of valuation m. The last term, when present, has E valuation 2m+2δ/3>8m/3. This is strictly greater than R(2m)/3, or than its upper bound 8m/3 if the leading direction is c. The sign class 1−2π²b=1+6b supplies arbitrary leading digit in F grade e. It is not necessary for a single rational unramified character to remain nonzero under extension. The residue of b varies through the full field.

**High-unit test.** Suppose δ≥2m or C=1. Let k satisfy

    m/3 ≤ k < m,     3∤(m+k),     d | (m+k),

using strict k>m/3 if δ=2m. Then P_X supplies F grade (m+k)/d. Take z∈E anti-invariant of valuation k, so πz ranges over sign elements of grade m+k with arbitrary F leading digit. Use Z_±=zα^±¹ and the same small roots as above. Their classes agree because the difference of the x_± has valuation at least δ+3k>3m. For C=1 the roots coincide exactly. Put n=m+k. The tangent product is represented by 1−2πz up to terms above n+2m/3, with the following precision convention when k=m/3. Indeed the discarded terms have valuations bounded below by

    6k,   m+3k,   2(m+k),   m+k+2δ/3

from x², (ζ²−1)x, the quadratic product and α+α⁻¹−2 respectively. Omit the last for C=1. These bounds are strictly greater than n+2m/3 for k>m/3. At equality k=m/3 the first two are n+2m/3, which is still strictly greater than R(n)/3=n+2m−2δ/3 since then δ>2m. This gives the claim by restriction, or immediately over E in the trivial case.

## 2. Scalar classes for a shallow unit label

If c has nonzero valuation, the two scalar spaces together already supply every positive grade and a valuation class. For grade n prime to three use x(1−x)=C^±¹b³ with valuation n and arbitrary leading digit, choosing the sign and then b. Take H=−1+x for the small root. The valuation class comes from torsion.

Now let C=1+κ with t=v_F(κ)<e and 3∤t. Write R=C or C⁻¹, and take a scalar point of the form H=P³(1+s). The exact equation for its label to be R via H(1+H)=RP³(1+P)³ is

    (1+2P³)s+P³s²=3P(1+P)+(R−1)(1+P)³.                    (4)

The two scalar spaces together supply all of the following grades in F.

    t+3k,                 −t/6 < k ≤ (e−t)/2,  k integral,
    n,                    (3e−t)/2 < n < 3e/2,  3∤n.          (5)

For negative k use P=1+bϖ^(−k) with b a unit. The derivative valuation is −3k and the error is of grade t>−6k. Hensel gives the first list with arbitrary leading digit by varying the inverse residue cube of b. For k=0 use P with residue different from 0,±1. The leading factor multiplying κ for R=C is ((1+P)/(1−P))³ in the residue field. This Möbius change and cubing give every value except 0 and ±1, which are supplied by zero and the torsion line. For k>0 take P=−1+bϖ^k. The derivative is a unit and the two right hand terms have valuations e+k and t+3k. If k=(e−t)/2 they have equal valuation. Taking the product of the two classes at the same P for C and C⁻¹ cancels the leading contribution of κ, leaving the arbitrary digit from twice 3P(1+P). Otherwise the smaller term gives the required arbitrary leading digit. For the second list take k=n−e>(e−t)/2.

The counts in (5) are

| case | number of grades |
|---|---:|
| e even | e/2 |
| e odd, t≡1 or 2 mod 6 | (e+1)/2 |
| e odd, t≡4 or 5 mod 6 | (e−1)/2 |

For example the first list has ⌊t/6⌋+⌊(e−t)/2⌋+1 entries. For the second, count the integers n strictly between the endpoints and subtract the multiples of three there. Substitution gives the table.

In the last case let j=1 for t≡4, j=2 for t≡5, and put k=(e−t−j)/2≥0. The extra grade is

    n=e+k=(3e−t−j)/2.

It is below the second interval, prime to three, and distinct from t modulo three, hence new. For positive k take once again P=−1+bϖ^k and multiply the two classes from (4). The common right hand term has valuation n, the sum of the two κ terms has valuation at least 2t+3k>n since t>j, and the quadratic errors have valuation at least 2(t+3k)>n. Thus twice the common term divided by the unit derivative gives any desired leading digit. If k=0 then e=t+j is prime to three and 2t>e. Here d=2 and δ=2t>m=e. The unramified test of §1 supplies grade e. This proves (2) in every shallow case.

## 3. Deep or trivial labels when 3∤e

Let t≥e, or C=1. Use (4) with P=−1+bϖ^k, k>0. All grades n=e+k<3e/2 prime to three occur by the common term, since the κ term is higher. With P=1+bϖ^j, j>0 and 6j<e, one also obtains every grade e−3j. For t=e choose the orientation of C for which the right side has exact valuation e. This is possible since the two κ terms have opposite leading digits and 3P(1+P) has nonzero leading digit at that grade. Grade e itself follows from the unramified test of §1.

Counting gives e/2 grades when e is even, (e+1)/2 when e≡1 mod six, and (e−1)/2 when e≡5 mod six. In the last case m=e, d=2. The high-unit test with k=e−2 gives the additional grade e−1, distinct from all the preceding ones. Indeed e≥5, k>m/3 and m+k=2e−2 is prime to three.

## 4. Deep or trivial labels when 3 divides e

A nontrivial label here has t>e, since t=e would be divisible by three. The high scalar grades e<n<3e/2 with 3∤n still occur from (4). Now use the high-unit test of §1 for all

    m/3 ≤ k < m,     3∤k,      d | (m+k).

Since 3 divides m these give distinct F grades below e and prime to three. If e=6a then d=1 and m=3a. The high scalar grades number 2a and the new ones number at least a, since the interval a≤k<3a contains at least a integers prime to three.

If e=6a+3 then d=2, m=e. The high scalar grades number 2a+1. The new grades correspond to odd k from 2a+1 through 6a+1 not divisible by three. There are 2a+1 odd integers in this interval with at most ⌈(2a+1)/3⌉ multiples of three. For a≥1 this gives at least a+1 admissible k. For a=0 one takes k=1. The total is at least 3a+2. This completes (2) and hence (1).

The finite bookkeeping check in `donor_bound.py` tests the count and distinctness of the indicated grades for all e≤240, including all 19,200 admissible pairs 1≤t<e in this range. See `donor_bound.txt`. It is a check on the integer counts only. The mixed-map, leading-term and Hensel arguments above are independent of the finite check.
