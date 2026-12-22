# Nonsplit neutral completions and the residue of the middle character

This note uses the CM branch conventions of C07/result.md §2 and [donor_bound.md](donor_bound.md). The fixed frame is d=−2. Let F/ℚ₃ be finite of ramification index e and residue degree f with ζ₃∉F. For the scalar pair at the two labels c,−c write X_±,Y_± for the sign and ordinary scalar images. Let P_X be the pure first sign projection of the local branch and T_+ its cross-annihilator, the ordinary second projection. Thus X_±⊂P_X and T_+⊂Y_+∩Y_−. The claim is that the following requirements cannot hold simultaneously, for any c:

    P_X=X_+=X_−,               dim P_X=ef/2.                        (1)

The result needs no companion or upper data. In particular it applies at auxiliary places where both of the old global characters vanish.

## 1. A shallow label in an unramified quadratic CM extension

If e is even, E=F(ζ)/F is unramified quadratic. Write π=√−3, m=v_E(π)=e/2. We prove the stronger assertion

    dim P_X ≥ max(dim X_+, dim X_−) + f                              (2)

whenever C=1+κ represents c with t=v_F(κ) strictly between 0 and e and 3∤t. Identify W_± over E with the full scalar images, whose invariant and anti-invariant parts under E/F are X_± and Y_± respectively. We use [local-branches.md](local-branches.md) and [donor7.md](donor7.md) §2 for the necessary middle comparison. Namely, with D=E(α), α³=C, if y∈T_+ choose points of common scalar class y written as H_±(1+H_±)+C^{±1}Z_±³=0. Then in D the product

    ∏_± [1+ζ²(1+H_±)−π α^{±1} Z_±]/(1+H_±)                        (3)

must be in the restriction of W_++W_− modulo cubes.

Here and below a grade is the first nontrivial unit grade modulo cubes. The standard cubic restriction formula of [uniform.md](uniform.md) §2 gives, in the D valuation,

    R(b)=6m+3b−2t     (0<b<t),      R(b)=6m+b      (b>t)

for a base class of grade b. At b=t its restriction has grade at least 6m+t. In particular every base unit class of grade ≥t/2 restricts strictly deeper than **3m+t**, since 6m−t/2>3m+t. The strict inequality t<2m will be essential.

First every scalar class is a unit class of grade at least t/2, allowing the trivial class. The scalar labels C^{±1} are units, so the valuations of H are divisible by three. The exceptional torsion values are 0,±c in additive notation and have the claimed property. For a putative nonzero lower grade b write H=V³(1+s) with v(s)=b and V integral, inverting H first if necessary. Since H(1+H)=C^{±1} times a cube, there is Q integral satisfying

    (1+2V³)s+V³s²−3V(1+V)
                  = C^{±1} Q³−(1+V)³.                              (4)

Here Q≡1+V modulo the maximal ideal. The right side agrees with (Q−1−V)³ through every grade below t. If the residue of V differs from 1, the left has leading grade b. Otherwise the relevant minimum is that of 2b and b+3v(V−1), up to terms of grade ≥2m. These cannot tie because 3∤b. In either case a nonmultiple of three occurs strictly below t, a contradiction. This also proves the assertion about the sum of the two scalar spaces.

Next in each Y_± there is a subspace of dimension f giving every anti-invariant leading residue of depth t. To see this for the plus side take a nonzero trace-zero element z of the residue field of E over that of F. In particular z≠±1. Choose V with residue

    V₀=(z−1)/(z+1).

This differs from 0,1,−1. In (4) set Q=1+V. The linear coefficient is a unit so the equation has a small solution with s/κ≡z³. Its scalar class projected to the anti-invariant part has the same leading residue. Cubing permutes the trace-zero space. Choosing an additive basis gives the assertion, and replacing κ by C^{-1}−1 gives the other orientation.

We claim that **no** ordinary class of this depth with a nonzero such leading residue lies in T_+. Suppose it did. In both scalar representations write H_±=V_±³(1+s_±), with s_±/κ≡z³. Unlike the preceding inversion argument, now the representative for the class is fixed. If v(H_±)<0 one can first rule this out by the following elementary calculation. For v(H)>0, H=C^{±1} times a cube times (1+H)^{-1}, and (4) with V of positive valuation shows that the leading digit of s/κ at depth t must be ±1. Indeed Q is integral and Q≡1 modulo the maximal ideal, and Q³−(1+V)³ cannot lead at t. For negative valuation use H^{-1}, which has the opposite leading digit and the same scalar label. Neither possibility gives an anti-invariant nonzero digit. Thus both V_± are units. The torsion labels are excluded by the same leading-digit condition. Reducing (4) at grade t gives

    (1−V̄_±³) z³ = ±(1+V̄_±)³.

Here the bar denotes residue. This forces V̄_+=V₀, V̄_−=1/V₀. In particular 1+H_± are units and in (3) we may use Z_±=−V_±Q_±. Any different cube-root choice has the same residue.

Divide each factor in (3) by its value with α replaced by 1. This base value is

    ((V_±−1)/(V_±+1))³ · (1+O(ϖ^{min(m,t)})),

where ϖ is a uniformizer of E. This follows by reducing the numerator 1+ζ²(1+H_±)−π Z_± modulo that precision, and the leading numerator and denominator are units. By the restriction estimate these base factors disappear modulo cubes through D grade 3m+t, since min(m,t)≥t/2. Set ξ=α−1, of D valuation t. The remaining product is, through D grade 3m+t,

    1+πξ · [ V̄_+(1+V̄_+)/(V̄_+³−1) − V̄_−(1+V̄_−)/(V̄_−³−1) ].

The expression in brackets is twice the first fraction, nonzero since V₀≠0,±1. Thus the exact grade is 3m+t, prime to three, contradicting the necessary comparison with the scalar sum. This calculation also works without the quadratic involution for any residue digit z≠0,±1 on the plus side.

In either Y_± the f-dimensional subspace constructed above is disjoint from T_+. By duality dim(Y_±/T_+)=dim(P_X/X_±), proving (2). This avoids any equality assumption on the two scalar spaces.

## 2. Deep labels

For e odd the dimension bound in [donor_bound.md](donor_bound.md) §3 and §4 already gives dim P_X≥f⌈e/2⌉>ef/2. The same note handles nonunit labels in any ramification by supplying every positive grade and a valuation. Continue with e even and a deep unit label t≥e, including c=0 by taking t infinite. These exhaust the remaining cases by the usual unit filtration.

If 3|e write e=6a, m=3a. The sign grades e<n<3e/2 prime to three give 2a full residue spaces. The high-unit test of donor_bound §1 supplies all additional grades m+k for a≤k<3a and 3∤k. The boundary is allowed because t>e. There are a+⌈a/3⌉ of these, giving strict excess over 3af.

If 3∤e, donor_bound §3 supplies e/2 full sign grades, including e and no grade m. In fact the other grades there are e<n<3e/2 prime to three and e−3l for 0<6l<e. In order for (1) to hold, the sign scalar group for **each** orientation must therefore supply the full grade e and must have no element of grade m.

Write b for the residue of (C−1)/3 in the residue field of F, taking b=0 if t>e. Choose one orientation with a₀=1±b nonzero. A scalar sign value is represented over F itself by descent (restriction followed by trace is multiplication by two). If a₀ is nonsquare, then 1−4C^{±1}=−3 times a unit of nonsquare residue. Since −3 is nonsquare of even valuation, this discriminant is a square. The root H=(−1+√(1−4C^{±1}))/2 has H−1 of valuation m, giving a prohibited scalar grade m.

If a₀ is square, the leading grade-e residues s/3 must belong to the image of the additive map

    z ↦ a₀ z³−z.

Indeed use (4) at depth e, inverting H when needed. The difference Q³−(1+V)³ vanishes through grade e since Q≡1+V and 3∤e. The case V≡1 is impossible since a₀≠0. Otherwise put z=(1+V̄)/(1−V̄). The common term V̄(1+V̄)/(1−V̄)³ equals z³−z in characteristic three, and the label term is ±b z³. Inversion preserves the stated additive image. Torsion labels cause no exception since the values ±b are obtained using z=±1. The map has nonzero kernel for square a₀, hence cannot give the full residue space. This last contradiction proves (1) impossible.

## 3. Scope and checks

The split situation has a different index, and the residue argument has no nonzero z≠±1 over a residue field of order three. In particular it leaves open the split degree-six candidate of C06/neutral.py with t=5. Over an unramified quadratic CM extension of a degree-six ground field the finite tests [neutral6.py](neutral6.py) and [log](neutral6.txt), using arithmetic adapted from C08/donor4.py, give combined sign dimensions 5,5,4,3 at t=1,2,4,5 respectively on both the pure and cyclotomic examples. At t=5 two further sign directions of restricted grades 14,20 are detected by the middle map. These provide illustrative checks of the distinction. The proof above does not rely on these tests.
