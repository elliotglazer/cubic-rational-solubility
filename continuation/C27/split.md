# The split completions for the exact sign obstruction

This continues the proof in `uniform.md`, using its numbering locally. Write E for a finite extension of Q₃ of degree prime to three, now **containing** ζ. Write π=2ζ+1, v=v_E integral, m=v(π), e=2m=v(3), and k for the residue field. Write U_n for the image of the n-th unit filtration in E^×/E^{×3}. The first grade of a unit is always taken after removing the Teichmüller lift of its residue. Here all ordinary and sign spaces are identified by ζ.

Assume u∈Q₃^× has valuation two mod three over Q₃, U=[9], and w is a ramified ordinary cubic character from Q₃. Thus v(u)≡v(U)≡m mod three and w has depth m. For a label c let P denote the pure first coordinate of the triple-difference branch Kummer condition W_B. We prove the following exclusion:

    W(c)=W(−c)=P=L,          (w,γ)∈W_B,
    c∈W(T),    γ∈W(M+U),    γ±c∈W(M±w),      M=T+u                  (S)

are inconsistent over every such E. This completes the prime-to-three local exclusion for the C08 exact sign criterion in combination with `uniform.md`. This is a necessary-condition test for that construction, with no implication against points on the surface.

## 1. Reductions by depth

The cross pairing of reversebridge:columns implies that the second projection of W_B is L. Here the scalar condition L is self-annihilating for the cubic Hilbert pairing by scalar isogeny duality. Therefore the mixed test (3) of `uniform.md` applies to **every** y∈L, with no requirement of anti-invariance. Its explicit formulas are in `local-branches.md`.

Nonunit labels, the zero class and classes deeper than e are excluded as in §§2,4 of `uniform.md`. Write C=1+κ representing c, with δ=v(κ) its depth. We can assume δ≤e, prime to three. The same unramified test excludes δ<m. At δ=m it imposes

    κ=πj,       j²≡1 mod the maximal ideal.                            (14)

Indeed (6) there gives the class 7/(1+κ²/C) of depth e unless 2+j²≡0, and that depth is impossible for a member of W(c) when δ=m. For m<δ<e the entire argument through (8) there applies. Hence the only intermediate possibility is δ=e−3 with m≡1 mod three and m≥4. Finally for δ=e the grade-m calculation of §5 there shows that neither 1+j nor 1−j has nonzero square residue, with C=1+3j in this case. We no longer infer that m is odd.

We give the extra calculations needed to finish these possibilities. All valuation estimates for D=E(α), α³=C, use the integral valuation of E unless an integral D-grade is explicitly indicated.

### δ=m, m≥4

Take t of valuation m−1. Put Z_±=t α^±1 and H_±=−1+x_± as in §6 of `uniform.md`. Their scalar classes coincide since δ+3v(t)>3m. Use (9) of that proof with N=2m−1 and S=(α−1)²/α. The F-part there, now B∈E, lies in U_N. Indeed 3v(t)>N. By (4) its restriction has integral D-depth at least 6m+N=8m−1, even if N is divisible by three. But the term −πtS has D-grade

    3N+2δ = 8m−3,

prime to three, and the omitted terms are deeper. Thus (3) and (4) would require an element of W(c) of depth 2m−3>δ. This is impossible by §3 since δ and 2m−3 are incongruent mod three.

### δ=m, m=1 or 2

Suppose |k|>3. For each r∈k outside 0,±1 take a point of label c with H of residue r. Such a point exists by lifting a unit cube factor with the desired residue and applying Hensel, since 1+2r≠0. If R₀ is the Teichmüller lift of r then H=R₀(1+πx) with

    x ≡ j (1+r)/(1−r).

Indeed a unit cube agrees with its Teichmüller residue through grade m, as 3>m and e>m. The same holds for the unramified lift of r(1+r) used in evaluating the label. Equality W(c)=W(−c) requires a representative H′ with this same class and the opposite label. Neither a flex nor a nonunit H′ can work since x is different from 0,±j. Residue −1 would give v(1+H′)=m, not a unit label, and residue 1 gives no grade m in its label. Thus H′ has residue r⁻¹ by the displayed formula with j negated.

Write H=RV, H′=R⁻¹V with R=A³ of residue r. This is possible by taking a square root of the cube H/H′ with residue r, which is itself a cube. Then V=1+πx to leading order. As in §3 the element R+R⁻¹+V+V⁻¹ must be a cube. Subtracting the cube of (1+A)²/A at grade e and writing a for the residue of A gives

    x² = (1+a)⁴/a²   in k.

In fact (1+A³)²/A³−(1+A)⁶/A³ equals −6(1+A)⁴/A²+9(1+A)²/A, and V+V⁻¹−2 has leading term −3x². Cubing the necessary equality gives

    j⁶ r²(1+r)²=(1−r)⁶

for every allowed r. This degree-six equation cannot hold at more than six points. If |k|=9 the monic polynomial with exactly those six roots is r⁶+r⁴+r²+1, whereas (1−r)⁶−r²(1+r)² is different by (14). Thus |k|=3.

For m=2 with |k|=3 one of the two labels C,C⁻¹ has 1−4C^±1 a square of valuation two. Indeed the two leading coefficients are opposite and −1 is nonsquare in k. The roots of H²+H+C^±1=0 then give a class of depth one. It cannot be common to both scalar images by the third observation of §3 of `uniform.md`. Its proof uses n<δ and n<m, also valid here. The small case m=1, |k|=3 is finished in §2 below.

### δ=e−3, m≡1 mod three

For m>4 use §6 of `uniform.md` with l=1, now without any anti-invariance. No leading cancellation is possible. For m=4 the following argument works over all residue fields. Choose θ a uniformizer with π/θ⁴ a Teichmüller unit, possible by extracting a fourth root on the principal units. Set

    t=θ²,        s=κ t³/3,      t_±=t±s.

Here v(s)=3. Take Z_±=t_± α^±1, x_±(1−x_±)=t_±³ C^±1 with x_± small, H_±=−1+x_±. Up to terms of valuation above 12,

    x_±=t³±s³±κ t³+t⁶.

Consequently 1−x_± agrees to that precision with (1−t³−t⁶)(1∓s)³. Their common class is an allowable y in (3). After removing these two scalar factors, the product in (3) agrees to valuation strictly above 26/3 with

    1+2t³−2πt −πs(α−α⁻¹).

In fact the term involving πt(α+α⁻¹−2) has valuation 6+10/3, and the mixed products have valuation at least 12. The E-part 1+2t³−2πt is a cube through grade nine. One uses (1+bθ²)³ with b the Teichmüller lift of the required residue cube root, since π/θ⁴ is Teichmüller and a difference of unramified integers with the same residue has valuation at least eight. The remaining term has integral D-grade 26, prime to three. Formula (4) would give an input depth four, because 6m+3·4−2δ=26. This is excluded directly by (5) with n=m=4. The possible nontrivial leading depths at most five in that formula are four and depths below four, whereas the label has depth five.

### δ=e, m≥4

Use §6 of `uniform.md` with l=1 for m≡1 and l=2 for m≡2 mod three. No anti-invariance or parity of k=m−l is needed, and k>m/2. The term πtS is deeper than the restricted class of depth N=2m−l, giving the same contradiction to (3).

We are left with m=1 or 2 only.

## 2. Upper tests at m=1

The scalar class of a unit H may be analyzed by writing H=V³(1+s) as in (5). If a unit class [H] has a label with nonzero valuation mod three, H must be a unit of residue −1, since a nonzero valuation of H would be a multiple of three. At m=1, if [H] has depth one or two, the valuation of 1+H is exactly that depth. If [H] has depth three, the valuation of 1+H is exactly three when H has residue −1. Indeed a larger value would make [H] trivial.

When δ=e=2, L equals U₂ by dimension, since the grade-one projection vanishes. A nontrivial element of L is therefore impossible at a label of valuation one. The condition c∈W(T) allows v(T)=0 or 2 mod three, hence v(M)=1 or 0 mod three. In the first case both γ±c would have to vanish, impossible. In the second case M+U has valuation one, hence γ=0. A label of valuation zero representing a class of depth two must have vanishing first unit grade. This follows by using (5), with the nonunit H case treated by inversion when needed. Thus both M±w have vanishing first unit grade, contradicting w of depth one.

When δ=m=1 we have already reduced to |k|=3, so L=⟨c,β⟩, β the unramified line from §4, since dim L=2. The possible valuations of T are 0,1 mod three, giving v(M)=1 or 2 respectively. In the second case at least one of γ±c has depth one, impossible for valuation two. In the first case M+U has valuation two, so γ=0. Both paired labels then have valuation one and must represent the same class c, since W(t) is a vector space. Write the two representatives as H,H′, units of residue −1. Then H′/H is a cube of residue one and thus agrees with one through grade two. Since 1+H has valuation one, the two labels agree through their first unit grade. This contradicts their difference 2w.

## 3. The remaining profile at m=2

Here δ=e=4, C=1+3j, v(j)=0 and L=U₄. Indeed the grade-two projection vanishes and no shallower class occurs by §5 of `uniform.md`. Grade three is removable, while grades 4,5,6 have total dimension 2[k:F₃]+1, exactly dim L. Choose θ of valuation one so π/θ² is Teichmüller, and put τ=3/θ⁴.

For a nonzero unit class in L represented by H with label of nonzero valuation mod three, v(H)=0 and v(1+H)>0. The possibilities for v(1+H) are three or the class depth 4,5,6. This follows from H=V³(1+s), V≡−1, as in (5). In the last grade, cancellation raising v(1+H) above six would make the class trivial. Thus among labels of nonzero valuation, a depth-four class requires label valuation one and a depth-five class requires valuation two. A depth-six class can only have label valuation zero mod three.

Consequently v(T)=0 or 1, and v(M)=2 or 0 mod three respectively. With v(M)=2 both γ±c would have to belong to U₅, impossible since their difference has depth four. Therefore M is a unit class, M+U has valuation two, and γ is either zero or of depth five.

To exclude γ=0, note that both paired unit labels would have to represent c. For a class of depth four a unit label has depth at least four unless H=−1+x with v(x)=3. In this case write

    x=θ³ a(1+θ b+θ² d+...),       A³=a,

with Teichmüller coefficients, a≠0. Dividing 1−x by (1−θ A)³ gives grade-four and grade-five coefficients −ab and τA−ad respectively. In particular b is nonzero. The unit label [x(1−x)] has first two coefficients b,d. Since the paired labels differ by a class of depth two, either both have depth one with the same first coefficient b, or one would have depth two. The latter is impossible. In the former case the grade-four coefficient of c fixes a, then the grade-five coefficient fixes d. Thus the two labels also agree through grade two, a contradiction.

We must have γ of depth five. The next mixed calculation excludes it.

## 4. Mixed slope at m=2

As P=L the branch condition defines a map h:L→(E^×/E^{×3})/L by taking the first coordinate of any lift of a given second coordinate. For each nonzero residue b take its Teichmüller lift, still denoted by b, and put t=θ b. Define

    Z_±=t α^±1,   x_±(1−x_±)=t³ C^±1,    H_±=−1+x_±,

with x_± small. Also let x(1−x)=t³ with x small. Then x_±≡x≡t³+t⁶ modulo valuation above six. The common scalar class y_t=[1−x] has depth five. In fact dividing by (1−t)³ gives the representative

    1+3t−3t²−t⁶     modulo terms of valuation above six.

**Mixed calculation.** Every h(y_t) is a unit class modulo L, and its first unit grades run bijectively over the nonzero residue elements.

For the proof, put q³=1−x, M′=E(q), D=E(α), N=DM′. These are distinct cubic fields M′ and D and their degree-nine compositum. From (4) the depths of y_t on D and c on M′ are respectively 17 and 14. Both cubic steps to N are totally ramified. To calibrate the middle character in `local-branches.md`, take

    q_±=q(1+u_±),      (1+u_±)³=(1−x_±)/(1−x),      v(u_±)≥3.

Such roots lie in E by the principal-unit cube map. We have v(u_++u_−)≥5. Indeed x_++x_−−2x has valuation at least 11 by the series for the small root and v(C+C⁻¹−2)=8. Adding the two cube expansions gives the bound.

Let r=r_++r_− be the middle character of the λ³ divisions using these q_±. It belongs to L by the existence of a branch lift, because its restriction to D is in res_D L by (3), and c∈L. Its restriction to M′ is given by

    [a(q_+) a(q_−)],       a(q)=(q−ζ)/(ζq−1).

Indeed a(q_±) is the tangent ratio of the λ inverse Q_± and the top character vanishes over M′. The ratio of this product to a(q)² equals 1 up to terms of valuation at least five over E. To check this, v(q−1)=v(ζq−1)=1 and the difference a(q+s)−a(q) is (ζ²−1)s/((ζq−1)(ζ(q+s)−1)). The two increments have valuation at least three, their sum at least five, and replacing the varying denominators by the common one incurs an error of valuation at least five.

For the untwisted point (H,Z)=(−1+x,t), the class [a(q)] on M′ is the restriction of [f_R(H,Z)] by the same λ² displacement calculation of `local-branches.md`. The latter belongs to U₅, since it is represented by (1−x)(1+ζ²x−πt), equal to 1−πt modulo terms of valuation at least five. The leading term −πt is a Teichmüller coefficient times θ³ and is removed to this precision by a cube. It follows that r restricts to M′ at grade strictly above 14. A grade-four class of E would restrict to grade 14 by (4), as M′ has label of depth five. Consequently r∈U₅.

Choose A on the plus twist with scalar class r in the near-origin form Z_A=t_A α, v(t_A)≥1, or take the origin for r=0. This is always possible. The formula 1+3t_A−3t_A²−t_A⁶ prescribes the grade-five coefficient freely and changing t_A in grade two prescribes the last grade freely. Replace P_+ by P_+−λ A. This makes the middle sum exactly zero over E. On N the resulting first coordinate restricts, by (C) in `local-branches.md`, to the class of

    f_R(Q_+)/f_R(Q_−) / f_R(A)
       = ((q_−−1)/(q_+−1)) · ((1−Z_+/q_+)/(1−Z_−/q_−)) / f_R(A).

Here an origin correction is omitted. With the inverse torsion basis the entire class may be negated, which will not affect the conclusion.

We read this expression through integral N-grade 23. The first ratio lies in M′ and differs from one at E-valuation at least two, hence M′-grade at least six. Its restriction to N has grade strictly above 23 by (4) applied at m=6, δ=14. The correction f_R(A) is represented up to cubes by (1−x_A)(1+ζ²x_A−π Z_A), differing from one at E-valuation at least three, again beyond the cutoff. The remaining ratio agrees to E-valuation strictly above 23/9 with

    1−t(α−α⁻¹).                                                       (15)

Indeed α−α⁻¹ has valuation 4/3, the q_± differ from q at valuation at least three, and replacing q or the final unit denominator by one in the difference term makes an error of valuation at least 10/3. The class (15) on D has integral grade seven. Its restriction to N has grade 36+3·7−2·17=23 by (4) applied at m=6, δ=17. For distinct b the quotient of the two expressions (15) has the same grade, since the difference of their t parameters has valuation one.

Finally a nonunit class of E restricts to N at grade 14. To see this, (C−1)/θ³ has valuation one in E and differs from the cube of (α−1)/θ by a relative term of D-grade four, from (α−1)³=C−1−3α(α−1). Every E-unit restricts to D at grade at least seven by (4), so a nonzero valuation mod three gives grade four. Its subsequent restriction to N gives 36+3·4−2·17=14. A unit of E of depth at least two restricts first to D at grade at least ten, then to N at grade at least 32. Hence grade 23, for each value and for all their differences, implies precisely the asserted bijection on the first unit grade. The ambiguity by L is harmless, since L=U₄.

## 5. Contradiction from the pairing

Under (S), the cross pairing of (w,γ) against every (h(y_t),y_t) vanishes. Since w has depth two and y_t has depth five, their cubic Hilbert symbol is zero, so all h(y_t) pair trivially with γ. The vanishing for unit depths adding to more than six follows at once from the Steinberg relation applied to −a(1+b), since 1+a(1+b) differs from 1+a by a cube factor when v(a)+v(b)>6.

But γ has depth five. It annihilates U₂, and the h(y_t) are units with all possible nonzero first grades. Thus γ annihilates all unit classes. By nondegeneracy of the Hilbert pairing this annihilator has dimension one and equals U₆, the unramified line. This contradicts the depth-five conclusion of §3. The proof of (S) is complete.

## Numerical check

The small quartic instance `slope.py` checks the mixed calculation independently of the general proof, using C=4(1+θ⁵), θ⁴=−3. Both choices t=±θ have restricted grade 23, the ratio against (15) has grade 44, and their first grades in E are opposite. The program checks calibration of the middle sum both over D and M′. Output is in `slope.txt`.
