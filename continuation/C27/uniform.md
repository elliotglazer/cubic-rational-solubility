# A uniform obstruction for the exact sign projection

This concerns the local design in C08 `donor.md`, C07 §§4–6, C27 `local-branches.md`. The lemma is independent of the global prime and Sha hypotheses. It restricts one sufficient construction. It does not obstruct points on a cubic surface.

## 1. Statement

Let F/Q₃ be any finite extension of degree prime to three, without ζ. Write E=F(ζ), π=2ζ+1, v the integral valuation on E, m=v(π), e=2m=v(3). Both m and the residue degree of E are prime to three. The involution of E over F is denoted by a bar. A sign class is fixed in E^×/E^{×3} and an ordinary class is anti-invariant, using the Kummer identification by ζ. Write W(c) for the scalar λ Kummer image of E(c) over E in the conventions of `local-branches.md`. In particular

    [H]∈W(c) when [H(1+H)]=c,

and all classes are so obtained apart from the flex values 0,±c. The class c comes from F. Assume

    W(c)=W(−c)=L,        P_X = X(c),                                 (1)

where X(c) is the sign part of L, and P_X is the sign pure first coordinate of the branch Kummer condition. We impose no equality on the ordinary pure first coordinate. By the cross pairing and local duality of reversebridge:columns, every ordinary y in L must then belong to the second projection of the ordinary branch condition.

**Theorem.** Conditions (1) imply that F/Q₃ is unramified. Moreover c has a representative C=1+3j with j a unit of F, and neither 1+j nor 1−j has nonzero square residue in F. The ordinary part of L is the unramified line and the sign part consists of all unit classes.

In the remaining case suppose u∈Q₃^× has v₃(u)=2 mod three, and w is a ramified ordinary cubic character from Q₃. Then there are no labels T,γ in the sign and ordinary spaces respectively satisfying

    (w,γ) in the ordinary branch condition,    c ∈ W(T),
    γ+c ∈ W(T+u+w).                                                 (2)

In particular adding the omitted and second paired tests cannot help. The last assertion uses a local observation of C07.

## 2. Tools

Write U_{>n} for units 1+z with v(z)>n, and call the first nonzero filtration grade of a nontrivial unit cube class its depth. A representative 1+z with v(z)=n<3m and 3∤n has depth n. Grades divisible by three below 3m can be removed successively by cubes, since the residue field is perfect. Above 3m every unit is a cube by Hensel on principal units. These assertions follow by expanding (1+b)³ and comparing 3v(b) with 2m+v(b). In particular two cubes with the same unit residue cannot differ at a valuation prime to three below 3m. The last grade 3m is the unramified line: for a unit 1+π³b put a cube root equal to 1+πz. Its equation reduces after division by π³ to z³−z=b, with derivative −1. This has cokernel of dimension one on the residue field.

A necessary test for any ordinary y∈L under (1) is the following one from the mixed-map calculation of `local-branches.md`. Write C for a representative of c, α³=C, D=E(α). In the two twists choose points P_± with scalar value y, viewed on H(1+H)+Z³=0 over D. Then

    [f_R(P_+) f_R(P_−)] ∈ res_D L,                                  (3)
    f_R(H,Z) = ((ζ²−ζ)H+(1−ζ)−3ζZ)/((ζ²−1)(−1−H)).

Indeed a branch lift forces cancellation of the two middle displacement coefficients of λ³ divisions. On D these coefficients are the two tangent evaluations. Changing either point at fixed scalar value changes its coefficient by the restriction of a scalar class. Only necessity is used here. This argument still applies for c=0 by taking α=1. It suffices to lift the branch image to the two CM factors and use the actual preimage displacements as in that appendix. For such a pair with y ordinary, (3) holds regardless of any excess in the ordinary first coordinate.

The following elementary restriction calculation helps identify the tests precisely. Normalize the valuation on D to be integral. Suppose C=1+κ of depth δ=v(κ)<3m with 3∤δ. Then D/E is totally ramified of degree three, and ξ=α−1 has E-normalized valuation δ/3. For a unit of E of depth n, 0<n<3m, 3∤n, n≠δ, the restricted depth in D is

    R(n)=6m+3n−2δ   if n<δ,     R(n)=6m+n   if n>δ.                  (4)

At n=δ either the depth is 6m+δ or one can increase n by multiplying by a power of C. Depth 3m restricts to depth at least 9m.

For a direct proof choose a uniformizer θ of E and write the representative as 1+z. Expand z as a convergent sum of terms b³ θ^(3k) κ^l, of strictly increasing valuations, where b is a unit, k may be negative, and l=0,1,2. At each step solve 3k+lδ for the next valuation, then choose the residue of b. Let s be the sum of the corresponding b θ^k ξ^l. Since ξ³=κ−3ξα, the difference (1+s)³−(1+z) has two candidate leading valuations, measured over E,

    2m+n/3    from 3s,      n+2m−2δ/3   from the first ξ³ correction.

The cross terms in cubing the sum have valuation at least 2m+n. The first summand of z has l≠0 since 3∤n. Thus both proposed coefficients are nonzero when the valuations differ. Multiplying the minimum by three gives (4), strictly below 9m and prime to three. When n=δ the first summand has l=1,k=0. Cancellation occurs only if the residue of b equals its cube, exactly when subtracting an F₃ multiple of c raises the input depth. This proves the claim. The function R is strictly increasing through the exceptional value 6m+δ. The adjustment by c is legitimate when testing (3), since c∈L.

If v(C) is nonzero mod three, (1) already fails. A valuation-one label admits all first unit digits among its pure units, using H=−1+x and x(1−x) a fixed label representative times an arbitrary unit cube. A valuation-two label admits no nonzero first unit digit among its pure units. Indeed a unit H for this label must have v(1+H)≥2. For v(H)≠0, the class of H has nonzero valuation mod three, as is seen by replacing H by H⁻¹ if necessary, which preserves the label. Flexes obey the same restriction. Henceforth C is a unit. All of W(c) consists of unit classes.

## 3. Two elementary restrictions on scalar values

Suppose H represents a class of depth n≤e, 3∤n. Write H=V³(1+s), v(s)=n. When v(H)<0 replace H by H⁻¹, preserving the label H(1+H) mod cubes. If v(H)>0 then 1+H differs from (1+V)³ at depth greater than n, so the label has depth n. If V is a unit with residue different from −1, use the exact difference

    H(1+H)/V³ − (1+V)³
       = −3V(1+V)+(1+2V³)s+V³s².                                    (5)

For residue different from ±1 and n<e this has depth n. For residue 1 the middle coefficient has valuation 3v(V−1) when this is below e, and at least e otherwise. If V has residue −1, put d=v(V+1). In 1+H the two leading candidates are 3d and n, distinct since 3∤n. If n<3d the label is not a unit class. If 3d<n, division by (1+V)³ gives label depth n−3d, since terms from 3V(1+V) have higher valuation before division.

Two consequences follow.

* For a label of depth δ<e and a class of depth n≤e with n>δ, membership in W(c) requires δ=n−3d for some d>0. The flex values cannot provide such a class.
* Suppose m<n<e and n≡m mod three. For δ≤e with δ≡e mod three, **no class of depth n belongs to W(c)∩W(−c)**. Indeed for δ<e the only depths below e allowed by (5) and the other cases are n or n±3d, all in the wrong residue class. Here 2n>e. For δ=e the only possibility is V≡1 with the first term of (5) leading, since n+3d cannot equal e. This forces the label to have the form 1+3j with j≡−1 in the residue field, by dividing (5) by 3(1+V)³. The inverse label has the opposite coefficient.

A third observation will remove most of the intermediate labels. If m<δ<e then W(c)∩W(−c) has no class of depth n<m. Indeed if such a class is represented by H,H′ with the two labels, both must have residue 1 by (5) and the other cases. Write H=RU and H′=R⁻¹U, with R a cube of residue one. This is possible since H/H′ is a cube and has a unique square root of residue one. The product of the two labels is trivial, so

    R+R⁻¹+U+U⁻¹ is a cube.

Write R=A³, U=V³(1+s) of depth n, all residues one. Subtract the cube of A+A⁻¹+V+V⁻¹. Modulo terms of valuation at least e the difference is

    (V³−V⁻³)s + V⁻³ s²/(1+s).

Its valuation is 2n or n+3v(V−1), whichever is smaller. These are distinct, and the minimum is prime to three and below e. This is impossible for two cubes of the same unit residue.

## 4. Testing the unramified ordinary class

For C=1+κ, v(κ)>0, choose Z_±=πα^±1 and H_±=−1+x_± where x_± is the small root of x_±(1−x_±)=π³ C^±1. Both scalar classes are y=[1−π³], the restriction of a nonzero unramified ordinary character over Q₃. Nontriviality follows from the residue trace of 1, since the degree is prime to three. For x=1+H the exact identity is

    x f_R(H,Z)=1+ζ²x−πZ,     [1/x]=[1−x] on D.

Since v(x_±−π³)>3m, (3) requires the class on D of

    1−π²(α+α⁻¹)=7+3S,       S=(α−1)²/α                              (6)

to be in res_D L. Indeed the two factors of 1−x cancel the two ζ²x terms to this precision. Here and below computations with D at cutoff 3m use E-normalized valuations.

If C=1 or v(κ)>e, (6) is [7] because v(S)>m, taking α=1 in the trivial case. Thus [7] must belong to W(c), since the kernel of restriction is ⟨c⟩. This is impossible. For H=7V³, compare

    7(1+7V³)−(1+V)³=3(2+16V³−V−V²).

The residue polynomial V³−V²−V−1 has no root in F₃, hence none in our residue field of degree prime to three. At V a unit with 1+V also a unit the label has depth e. At V≡−1 it has depth e−3v(1+V) or nonzero valuation mod three. At V small the depth is e, and at V large invert the point and apply the positive-valuation case of §3 to a class of depth e. This proves the assertion for deep and trivial labels.

For δ<m, the restriction of [7] has depth 8m in D by (4), while the correction 3S has D-valuation 6m+2δ<8m, prime to three. Thus (6) has depth 6m+2δ, and (4) would require a class of depth 2δ in W(c), impossible by §3 since δ is not divisible by three.

For δ=m write κ=πj. Then E/F must be unramified, since in the ramified case m is odd and depths of sign classes below 3m are even. The nonzero residue of j is anti-invariant, hence j² is not 1 in the residue field. The identity

    κ²/C=S(S+3)²

shows that (6) has the same cube class as 7/(1+κ²/C). Indeed (1+3S)(1+κ²/C) differs from (1+S)³ by 3S⁴+18S³+30S²+9S, of valuation above 3m because v(S)=2m/3. Also 7+3S and 7(1+3S) agree to this precision. The resulting element of E has depth e, with coefficient 2+j² after division of its difference from one by 3. It cannot belong to W(c) by §3 since δ=m is not congruent to e mod three. This excludes δ=m.

For m<δ<e the correction in (6) has D-valuation 6m+2δ>8m. By (4), membership requires a class of depth e in W(c), hence

    δ=e−3d,    d≥1.                                                   (7)

In particular δ≡e mod three.

## 5. Reduction of intermediate and critical labels

Suppose (7) holds. If there is an integer r satisfying

    m−3d < 3r < m−3d/2,

choose V=1+θ^r and solve (5) with the left side equal to κ(1+V)³. The constant discrepancy has depth δ and the linear coefficient depth 3r. Since δ>6r, Hensel gives a root s of exact depth n=δ−3r<m, prime to three. Thus W(c) has a class of depth n, contradicting the third observation of §3 and equality in (1). Such an r exists for d≥3 by interval length, for d=2 since neither endpoint of the length-three interval is divisible by three, and for d=1 if m≡2 mod three by using 3r=m−2. The only remaining intermediate possibility is

    δ=e−3,     m≡1 mod three,    m≥4.                                (8)

Here E/F is unramified since δ is odd.

Now let δ=e, C=1+3j. The image of W(c) in unit grade m is the F₃-span of a square root of 1+j in the residue field, or zero if there is no nonzero square root. To justify projection, no shallower class occurs. In (5) for n<m and V≡1 the smaller of 2n and n+3v(V−1) is below e and prime to three, and all other cases were covered in §3. For n=m use s=πx. Then V≡1 and 3v(V−1)>m are necessary. Dividing (5) by 3(1+V)³ gives j≡x²−1. Conversely the roots of H²+H+C=0 exist when the residue of 1+j is a nonzero square, since 1−4C=π²(1+4j), and give the claimed nonzero grade. For E/F unramified, both 1±j are squares or zero in the quadratic residue extension. The two grade projections cannot coincide since j is nonzero and the only nonzero F₃ scalars have square 1. For E/F ramified, equality requires neither 1+j nor 1−j to be a nonzero square. In this case m is odd.

## 6. A second ordinary class

We still have (8), or δ=e with m odd. Assume m>1. Choose a positive integer l and put k=m−l as follows.

| case | l |
|---|---|
| (8) | 1 |
| δ=e, m≡2 mod three | 2 |
| δ=e, m≡1 mod three | 4 |

In the second and third rows m is odd and at least 5 and 7 respectively. We have k>m/3, δ>3l, l≡m mod three. Choose t∈E with v(t)=k and bar t=−t. For E/F ramified this is possible because k is odd, and in the unramified case an anti-invariant unit is available. Set

    N=m+k=2m−l,      m<N<e,      N≡m mod three.

Take Z_±=t α^±1 and H_±=−1+x_± with x_±(1−x_±)=t³ C^±1 and x_± small. Since δ+3k>3m, both give the same class y=[1−x] with x(1−x)=t³. It is ordinary. Indeed x=t³+t⁶+O(t⁹), and the product of 1−x(t) and 1−x(−t) equals 1−3t⁶+O(t⁹), trivial modulo U_{>3m}.

Up to the two factors [1−x_±] already in res_D L, the product in (3) is represented to precision above 3m by

    B−πt S,     B=(1+ζ²x_+)(1+ζ²x_−)−2πt+π²t² ∈ E.                   (9)

The omitted mixed terms have valuation ≥m+4k, which exceeds 3m if k>m/2. For the only smaller value, k=3,m=7, they have valuation at least 19. This remains strictly above the restricted depth in that case, computed below. The class of B in E has depth N. Indeed x_±=t³ up to valuation strictly greater than N, since 6k>N and 3k+δ>N. The term 2ζ²t³ can be removed to that same precision by dividing by (1−t)³, since v(ζ²−1)=m, 2m+k>N and 3t³ has valuation greater than N. The resulting leading term is −2πt.

For δ=e the restricted depth of B is R(N)=6m+3N−2δ=2m+3N in D by (4). The correction πt S has D-valuation 3N+2δ, strictly larger. All omitted mixed terms have D-valuation at least 3(m+4k)>R(N), since 9k>2m. Hence (9) has depth R(N). Membership in (3) requires a class of depth N in W(c)∩W(−c), excluded by §3.

For (8), N=e−1>δ and R(N)=6m+N. The correction has D-valuation 3N+2δ, larger than R(N) if m>4. At m=4 the two valuations coincide. To check noncancellation in this last case, use the expansion in (4) for B after removing the cube above. Its leading residue term is A=−2πt of valuation N. Write s for the approximating cube-root increment used in (4), so s³ has leading term A. The two possible cancelling terms are −3s and −πt ξ², with ξ=α−1 and ξ³ having leading term κ. Cubing their leading terms, cancellation would require

    −27 A − π³t³κ² = 0 at leading order,

equivalently (tκ/3)²≡1. The residue of tκ/3 is nonzero and anti-invariant since C is chosen in F and bar t=−t. It cannot equal ±1 in the quadratic residue extension. This proves noncancellation. Once again (4) and §3 exclude membership. The only remaining possibility is m=1 with δ=e, E/F ramified.

## 7. Unramified F and the upper conditions

Here F/Q₃ is unramified and C=1+3j with the residue condition of §5. There are no first-grade classes in L by §5. All classes are units, so L equals the image of 1+π²O_E by dimension. Indeed the two grades 2,3 have dimensions f,1 respectively where f=[F:Q₃], and dim L=f+1. The sign part is all unit classes over F, the ordinary part the unramified line.

By (1), the second coordinate γ of a branch class is in this ordinary line. The nonzero class γ+c has depth two. By the last condition of (2), it, or a flex value, must be represented by H with label T+u+w. That label has a nonzero first unit digit from w, since sign classes have none and w is ramified. Thus neither zero nor either nonzero flex value can be γ+c. The same first digit must occur in 1+H. If H has nonzero valuation it is a multiple of three. A small H gives no first digit in 1+H, and a large one is treated by inversion. Thus H is a unit of residue −1, as all other residues have no first digit in 1+H. Write H=V³(1+s), v(s)=2. Then v(1+H)=2 because v(1+V)≥1 and the cube perturbation has valuation at least three. So T+u has valuation 2 mod three over E, or 1 over F. Since u has valuation two over F, the label T has valuation two over F and one over E.

In W(T) a pure unit class would be represented by H of valuation zero over E, with 1+H of valuation 1 mod three. Indeed when v(H) is a nonzero multiple of three, H(1+H) has valuation divisible by three. Moreover [H] would have to be c of depth two. But then H has residue −1 and v(1+H)=2 exactly, by the same calculation as above. Flex values have nonzero valuation or vanish. Therefore c∉W(T). This is C07's companion obstruction in tangent-ratio coordinates, and proves the theorem.


## Checks

`uniform_check.py` verifies the case split, existence of r, and all inequalities used for the second ordinary class for m below 500, along with the residue polynomial and cube identity in §4. The proof uses the displayed general formulas, not a bound on m. As a separate field check, `quartic.py` and `quartsearch.py` compute the scalar profile over F=Q₃(a), a⁴=3, E=F(i), i²=−1. Of all 243 c from F only 0 and ±[1+3a] have W(c)=W(−c), all deep. The latter give 18 candidate upper t values each before testing P_X, for all nine choices of u,w up to simultaneous sign normalization. The deep case in §4 rejects them. All entries used in this finite search reach the full scalar dimension by enumeration of actual points modulo a⁷. For a unit label, the class test itself only needs precision through a⁶. For a nonunit label the quadratic discriminant H(H+1)=t q³ is a unit, so its square root lifts uniquely with a prescribed residue and leaves the selected unit H class unchanged.
