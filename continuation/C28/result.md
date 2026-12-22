# Unequal scalar lengths in the H₃ case

Research note, 22 December. Consider intrinsic m=3 of paper/partition.tex, the full line image H₃ over Q and scalar action on the definite pair over k=Q(ζ). Here λ=ζ−ζ², λ²=−3 and O=Z₃[ζ]. This note concerns necessary restrictions on these hypotheses. It uses no Sha assumption and does not itself give a point construction. Any application of the subsequent arithmetic construction would need the stated finiteness of the three-primary Tate–Shafarevich groups for all the elliptic curves and threefolds over number fields in that construction, and one simultaneous twist.

**Scope and conclusions.** For unequal lengths (2,2b), b≥2, the normalized short norm separates two cases. With a suitable principalization over k, §§2–5 and §9 give explicit systems of three cube tests, one system for each sign. In the minus case the short character vanishes locally at three, and for b=2 both additive characters vanish there (§10). Even without principalization the tame determinant restrictions of §14 hold. With principalization over Q there are additional rational constraints in §§6 and 11, including a positive rank test on a rational Fermat cubic in the minus case. For b=2 the adapted rational parameter in that case has height at least 3760, or at least 649414 with local solubility at all tame primes (§§17–18). The two explicit covering surfaces have general type, and §§13 and 16 exclude low-genus curves with constant or degree-one projections as well as degree two in s for the minus case. The auxiliary fourfold extends the local minus-sign tests to arbitrary inert valuations in §19. The case of short norm −1 and long norm +1 is treated separately in [split.md](split.md). None of these results yet excludes every unequal lattice.

### Later results and how to read them

* [Neighbors](neighbors.md) classifies all stable self-dual lattices at three for these lengths. The original K′ alone has trivial positive residual action, even after any extension of degree prime to three. At every inert prime of odd valuation in D₀ the binary projective image must have order prime to three for a rescaled principalization after such an extension. This is an equivalence, for the given form up to rational scaling. Short norm −1 always obstructs it when such a prime occurs.
* [Split plane](split.md) treats ε_f=−1, ε_g=+1 without principalization of the threefold. At three α=0. For b=2 also β=0 except possibly in a specified three-against-three configuration. There the decomposition on the lines is noncyclic exactly when both internal relative depths are nine. A single tame ramification prime would have to be at least 919, or at least 9109 given local solubility there.
* [Rank tests](rank.md) gives necessary positive rational ranks on the two cubic twists attached to the opposition, with the precise sign in each case. It includes equal lengths and a separate rank-two test for the rescaled principalization. Write K_α K_β for the degree-nine abelianization of the line field. When b=2, the specified opposition twist gains at least eight in rank over this field for ε_f=+1, and at least ten for ε_f=−1, regardless of the determinant. Each cyclic cubic subfield contributes at least two in these bounds. The proofs for positive short norm are [plus-rank](plus-rank.md) with ordinary principalization, and [six-rank](six-rank.md) for the auxiliary fourfold, including the rotation of E and g when both are negative. The [split partition test](split-partition.md) also supplies eight ranks in the equal-length split case when the induced auxiliary elliptic multiplier is greater than two. The negative short norm uses [minus-rank](minus-rank.md) for the ordinary model and [six-rank](six-rank.md) when ε_g=+1. For both negative signs with odd inert valuations, [transfer](transfer.md) gives the global second-digit matrix and four new ranks over the short field, while [partition](partition.md) computes the long partition through the third digit and proves the remaining six ranks.
* [Auxiliary multiplier](auxiliary.md) explains why the auxiliary elliptic factor can be chosen with multiplier greater than one for D₀>1 and greater than two for D₀>2. Consequently the equal-length rank growth is at least eight for D₀>2, and the unequal (2,4) bounds of eight or ten can be increased by one for the total ranks whenever D₀>1.
* [Extra rank tests](extra-rank.md) uses the unused phase choices and an explicit further cube-class test. [Toric places](toric.md) gives an independent local index choice for the extra-sign equal-length comparison at a nonsplit tame place of nontrivial unipotent inertia.
* [Generic ranks](generic.md) gives exact function-field ranks from four-label pencils on elementary cubic covers of ordered configurations. The two parameter-plane calculations continue in [minus-rank](minus-rank.md) and [plus-rank](plus-rank.md). These generic upper bounds do not bound the ranks after arithmetic specialization.

The references to C13 are to [its main note](../C13/result.md) and [the six-label extension](../C13/sextic.md). The rank bounds are necessary conditions. They do not yet convert to a uniform obstruction or produce the simultaneous global twist.

## 1. Lattices and two cases

By the argument of C13 §1 the only unequal λ-lengths are (2,2b), b≥2. For clarity, after removing a cubic character on the Hom lattice of the definite pair the remaining involution is semilinear and trivial mod λ. At three average a basis under it. The resulting Gram matrix is symmetric over Z₃, whence the λ-lengths are even. Some noncentral inertia away from three exists since the additive characters of Q unramified off 3 form just one line. The rotation and Fourier changes in paper/deepexchange.tex, proof of deepexchange:inertia, turn it into support two. Proposition inertiadefinite:pair forces one length to be 2.

Take the orthogonal mixed complement K. The discriminant anti-isometry gives its lengths 0,2,2b. Choose a diagonal basis as in paper/picardrestriction.tex, proof of picardrestriction:finite, taking nonzero residual diagonal values after dividing by the least power of three at each step. Divide these three vectors by 1, λ, λᵇ respectively, obtaining a self-dual lattice K' with orthogonal basis e,f,g. Divide the action by the common scalar on the definite pair. On the positive group this gives unitary operators R with

    (R−1)ᵢⱼ ∈ λ^(dᵢ+dⱼ) O,    d=(0,1,b),    R₀₀≡1 mod λ.

Indeed (R−1)K# lies in K by projection from the ambient unimodular lattice as in paper/scalarzero.tex. This proves positive stability. The diagonal basis of K can also be chosen fixed by the sign involution, since it acts trivially modulo λ on K and averaging commutes with splitting orthogonal summands from a diagonal basis. Its action on K' mod λ is then diag(1,−1,(−1)ᵇ). The unit norm of e reduces to −1 in the convention of paper/scalarassembly.tex. The e–f and e–g entries after division by λ and λᵇ are independent additive characters α,β up to common normalizations. They are precisely the action from the upper plane to the middle of the H₃ module, using the lifts λ⁻¹f, λ⁻ᵇg in the dual lattice.

Assume in §§2–4 a deck-compatible principally polarized model over k, with this K' and with the 3-adic form transported isometrically. This holds e.g. if the definite determinant has even valuation at every inert prime, by C13 §3. The signature (2,1) gives determinant −1 mod λ on K'. Therefore f,g have a common norm sign ε. By paper/picardrestriction.tex the first kernel is the sum-zero subspace of four coordinates with minus the dot product, and e is a partition. Over k the four labels are ordered, since the projective first-kernel action is trivial. In this model the first digit modulo a scalar annihilates g. For ε=+1, g and f are the two within-pair differences. For ε=−1, they are the remaining two partitions. By paper/scalarzero.tex, Lemma scalarzero:opposition, the opposition ρ is nonzero, since otherwise there would be a nontrivial Fermat cubic point over k. It is independent of α over F₃ by the opposite actions of conjugation.

## 2. A cover in the case ε=+1

Choose labels x,y,0,1 with g the x,y difference and f the 0,1 difference. Using paper/scalaratthree.tex, Proposition scalaratthree:plane, the vanishing long entry and scalar compression give

    s³=x−y,  R³=x/y,  S³=(x−1)/(y−1),   s,R,S ∈ k*.
    y=(1−S³)/(R³−S³),     x=R³ y.

Write a=[y], d=[y−1] in k*/k*³, in additive notation. Then a−d and a+d are independent, being the short and opposition characters up to units. Make a common auxiliary scalar twist over k to kill the first elliptic digit. This tests the representation, without prescribing the terminal twist of the point argument. The coefficient computation of paper/scalarplane.tex gives the model

    C: W³=(T−x)(T−y)T(T−1)/(y(y−1)).

The reference elliptic factor on this twist is E: Y²+Y=X³, whose full three-torsion is over k. Its flexes have X=0 or X=−ζⁱ besides infinity. Introduce the degree-three unramified cover π:C'→C with

    z³=(T−x)/(T−y),   v=W(z³−1)/(s² z),
    v³=(z³−R³)(z³−S³)/(z³−1).

It is connected because Pₓ−Pᵧ is nonzero of order three. The covering automorphism is h:(z,v)↦(ζz,ζ²v). The deck automorphism σ on v induces the deck automorphism on W. Set

    Bᵢ=(z−ζⁱR)(z−ζⁱS)/(z−ζⁱ),     A=B₀, B=B₁, C₋=B₂,
    F=B/C₋,     H=1+v/B+ζv²/(BA).

Write Qᵢⱼ for the point z=ζⁱtⱼ, (t₁,t₂,t₃)=(R,S,1), with weights m=(1,1,−1), and let

    D' = Σᵢⱼ i mⱼ Qᵢⱼ,   i=−1,0,1.

Then div(F)=3D'. Since h*F/F=(v/B)³ and h*H/H=B/v, the function FH³ descends to κ on C, with divisor 3D for a rational divisor D and π*D=D'+div(H). Thus D is a 3-torsion class. Its λ-multiple is a nonzero multiple of Pₓ−Pᵧ. Indeed π* kills precisely the line generated by this class, as any function with invariant divisor is an h-eigenfunction and therefore a base function times a power of z. Also D' is killed by λ and is not the pullback of a first-kernel class. Such pullbacks have coefficients constant on each triple Qᵢⱼ, taking P∞ as reference on C. Any principal relation on the nine branch points of C' has coefficients modulo three proportional to the weights mⱼ, because a function supported there is a σ-eigenfunction. These cannot remove the dependence on i. The identification of the λ-kernel here follows by the same argument as paper/picardrestriction.tex, using the nine branch points with the one relation and genus seven.

Varying the cube roots R,S independently shifts D' by the pullbacks of Pₓ−P₀ and Pₓ−P₁, respectively, up to signs. Indeed the coefficient change under R↦ζR is −1 on each member of the corresponding triple plus 3 at one of them. Three times a branch point is equivalent to the fibre of the z-map at zero, which equals π*Pₓ. The S calculation is identical. These two directions span the image of π* on the first kernel, since in the label presentation the two constant-triple vectors are independent modulo the weight vector. Consequently R,S may be chosen so D represents the adapted long vector modulo the line of Pₓ−Pᵧ, up to sign. Adding that line to a generator of the long O/3 direction amounts to changing it by a unit 1+cλ and preserves its norm modulo three.

## 3. The second digit

Put V(t)=(1−ζt)/(1−ζ²t), φ(t)=[V(t)], Z=[ζ]. For the adapted roots in §2, a necessary condition is

    φ(R)−φ(S)−φ(S/R)+Z=0.                                      (I)

If b≥3 there is also

    φ(R)+φ(S)−2Z=0.                                             (II)

Indeed the first λ-Kummer of D, computed on the adapted long generator by (R−1)/λ² with unnormalized scalar action restored, has only a possible e entry in the f,e coordinates for b=2, and neither entry for b≥3. The f and e evaluations can be obtained by pulling D back to C'. For a degree-zero divisor on C with ordinary first Kummer evaluations a₁,a₂,a₃,a₄ at x,y,0,1, the evaluation at the three z-labels of a fixed index i on its pullback gives

    a₃−a₂,   a₄−a₂,    −a₂,

by multiplying z−ζⁱtⱼ over a fibre. The differences between these three values are independent of constants used in defining the original evaluations. They detect a₃−a₄ and a₃+a₄. Since a₁+a₂+a₃+a₄=0 these detect the f and e entries. This is the same linear-factor Kummer computation as in paper/scalarkummer.tex or the divisor pairing of paper/scalarzero.tex.

Evaluate on D' instead. At a branch point with label t the regularized value of z−t is given in cube classes by the product over the other labels of their differences with t, with powers −m_other/m_t, using v or 1/v as parameter. At the three labels of index zero no regularization is needed, since D' has zero coefficients there. Direct evaluation gives

    L_R = Z+φ(S/R)−φ(1/R) = −Z+φ(S/R)+φ(R),
    L_S = Z+φ(R/S)−φ(1/S) = Z−φ(S/R)+φ(S),
    L_1 = φ(R)+φ(S)−Z,

using V(t)V(1/t)=ζ² and V(1)=−ζ. Taking L_R−L_S and L_R+L_S−2L_1 proves (I) and (II).

## 4. A diagonal third digit

A further necessary condition for b≥2, for the same choices of R,S, is

    [λ(R−S)/((R−1)(S−1))] = 0.                                 (III)

Here is a method to compute the coefficient. On a rational 3-torsion class D with div κ=3D the Weil pairing of D with its multiplication-by-three Kummer class is, up to a common orientation convention, the class of κ(D), taking regularized values. This follows by moving one divisor as in paper/scalarzero.tex, Lemma scalarzero:opposition. Regularizing by local parameters is legitimate, since changing a representative by a principal divisor changes the product only by cubes, by reciprocity. For the long generator its value agrees with the same value on a λ-primitive rational 3-torsion generator of E. Indeed the diagonal action agrees modulo λ⁴ by §1, and taking the 3-Kummer divides by 3; the other entries are orthogonal. A generator on the long axis modulo three has the same norm as an elliptic generator because ε=+1. The assertion is unchanged by replacing a generator by a unit 1+cλ modulo three, whose norm is 1 modulo three. On E at the flex (−1,ζ) the tangent Y−ζ+λ(X+1) has leading coefficient 1/λ in parameter X+1, and at infinity leading coefficient −1. The elliptic value is therefore [1/λ].

To evaluate on C put

    L=B/C₋+A/B+C₋/A−3ζ,       L*=C₋/B+B/A+A/C₋−3ζ².

Both are rational functions of u=z³. Since L=F H·σ*H·σ²*H, the apparent zeros of κ away from the branch labels project to the roots of L. Work first generically in R,S. At Qᵢⱼ the order of H is the minimum of

    0,  mⱼ−3mⱼ·1_{i=1},  2mⱼ−3mⱼ·1_{i=0,1},

with a unique leading term. Hence on C the divisor D has simple poles at P₀,P₁,P∞. For regularized values of κ use the lifts Q₀ⱼ at z=tⱼ. Here H has a simple pole so its cube contributes nothing. The cover is unramified and the chosen lifts have the same residue field, so the product at the three poles has class

    Σⱼ [F(tⱼ)] = Σⱼₖ mₖ φ(tₖ/tⱼ) = −Z−φ(R)−φ(S).

This includes the leading constants at the poles.

At a zero of H put U=v/B, V₀=ζv²/(BA). Then U+V₀=−1 and UV₀=ζ/F, so (σ*H)(σ²*H)=3(1−ζ/F). Consequently

    κ/L³ = F/(27(F−ζ)³) = −1/(27 L*).

For the second equality use the cubic with roots B/C₋, A/B, C₋/A, product 1 and sum 3ζ. This expression is a function of u alone. Hence the product at the three zeros of D is, up to cubes, the ratio Res(N,Den)/Res(N,N*) for N=L·Den, N*=L*·Den and Den=(u−R³)(u−S³)(u−1). The exact calculation in third.py, third.txt, uses sparse polynomial arithmetic over Z[ζ] and the determinant of the Sylvester matrix. The ratio is

    −ζ (R−ζ)²(S−ζ)²(R−ζS)²(R−ζ²S)² / (729 (R+S)⁶).

Subtract the pole class and use φ(t)=2Z+[t−ζ²]−[t−ζ]. The self-value becomes

    [(R−ζ)(R−ζ²)(S−ζ)(S−ζ²) / ((R−ζS)(R−ζ²S))]
       = [(R−S)/((R−1)(S−1))],

where the second identity uses s³=(R³−1)(1−S³)/(R³−S³). Comparison with [1/λ] proves (III). These calculations apply generically, since the resultant is nonzero and N has three simple roots generically (see the test below). They specialize even when R+S=0 or N has a repeated root. For instance deform R,S over k[[t]] away from the exceptional set and lift s by the unit derivative criterion. The smooth curve and its three-torsion extend. The displayed divisor class also extends since the functions F,H have the indicated nonzero specializations and the pole orders stay the same. Alternatively the finite torsion section specializes using the equality π*D=D' in the Jacobian, which suffices up to the line of g. The regularized Kummer pairing specializes on finite étale 9-torsion, and the final simplified unit in (III) specializes without zero or pole.

## 5. A simpler form of the three equations

Set X=λ/(R−1)−ζ², Y=λ/(S−1)−ζ², so R=(X+ζ)/(X+ζ²) and similarly for S. Then letting A=X(Y−1), B=Y(X−1), one has

    X−Y,     A/(B+1),     B/(A+1)    are cubes in k*.           (IV)

For b≥3 also XY/((X−1)(Y−1)) is a cube. In detail the first assertion of (IV) follows from (III). The numerator of R³−1 is 3λX(X−1), where 3λ=−λ³, and similarly for S. The three linear factors of R³−S³ have numerators λ(Y−X), (1−ζ)(B+1), (1−ζ²)(A+1), respectively. Thus the original s³ equation gives [AB]=[(B+1)(A+1)]. Also V(R)=−ζ X/(X−1) and V(S/R)=−ζ(B+1)/(A+1), so (I) gives [A/B]=[(B+1)/(A+1)]. Together these are exactly (IV). Equation (II) gives the additional assertion.

Equivalently, writing r³=A/(B+1), t³=B/(A+1), one has

    A=r³(t³+1)/(1−r³t³),     B=t³(r³+1)/(1−r³t³),
    (r³−t³)/(1−r³t³)=A−B=Y−X ∈ k*³.

The exceptional case r³t³=1 would require A+B+1=0, and is treated separately below. The further condition (A−B)²+2(A+B)+1=(X+Y−1)² is necessary. These are restrictions, not a proof of nonexistence.

### An excluded component

In fact A+B+1=0 is impossible. It gives Y=(X−1)/(2X−1), and with T=2X−1 and z³=X−Y one has

    (T²+1)/(2T)=z³,    (T−z³)²=(z²)³−1.

The elliptic curve y²=x³−1 has just its four two-torsion points over k. Here is a small verification. Over Q translate x to x+1, giving y²=x³+3x²+3x. The two-isogeny partner is y²=x³−6x²−3x. For the ordinary maps to Q*/Q*² by the x-coordinate the first image has order two, since x≥0 and only 3 can support it, with class 3 from (0,0). The second contains −3 and cannot contain −1, since that would give coprime integers u,v with w²=−u⁴−6u²v²+3v⁴, impossible mod 3 or mod 9. For the descent formula, on y²=x³+ax²+bx the map to the partner takes x to y²/x², with y-coordinate y(b−x²)/x², and the dual is given by the same rule followed by scaling by 4 and 8. The x-square map (value b at the origin of the affine chart) has kernel the image of the dual. This follows by solving the quadratic equation for the preimage x-coordinate, whose discriminant is 16y²/x. The two maps compose to multiplication by two up to sign. The partner's rational kernel point is not in the image of the first map since its class −3 is nontrivial. Thus the rank is zero. Over k the rank remains zero since for any point P both P+bar P and ζP+ζ² bar P are rational, making λP torsion. The good reductions over 7,13 have 4,12 points respectively by direct counting, so all torsion has order dividing four. The four two-torsion points account for all of it. Hence T=z³=±1, forcing X=0 or 1, impossible.

Another form of (IV) is that all three differences

    X−Y,   M(X)−M²(Y),   M²(X)−M(Y),       M(t)=(t−1)/t,

are cubes. In fact these are X−Y, (B+1)/A and −(A+1)/B. They are cyclically permuted by changing R,S to ζR,ζ²S. This form is useful when there is a principalization over Q.
## 6. A Q-form of the plus-sign equations

Suppose the principalization and identification descend over Q as in paper/scalarassembly.tex. For ε=+1 the adapted roots in §2 satisfy

    b even:   bar R=S,     bar S=R,      bar X=1−Y,
    b odd:    bar R=1/S,   bar S=1/R,    bar X=Y.

Indeed the sign acts projectively by (34) for b even and (12)(34) for b odd. Their actual actions on the first kernel are the indicated permutations, with no Torelli minus sign, by the e,f,g matrix of §1. Thus the conjugate affine equation identifies with the original by T↦1−T, interchanging x,y just in the odd case. On the auxiliary cover take z↦z in the even case and z↦1/z in the odd case. The extra coordinate v is immaterial on the nine branch labels. The common normalization of the elliptic scalar may require a deck factor in this comparison. It is immaterial on π*D, which is killed by λ. In fact π*D transforms by (−1)^(b+1) since D lies on the adapted long generator modulo the g line on the ordinary three-torsion, whereas §1 uses the sign-twisted Tate module. Complex conjugation reverses the exponent i of ζ in the labelling, and inversion of z reverses it once more. A discrepancy ζʲ between bar R and the stated value therefore adds a constant j on the corresponding triple of labels in D'; likewise for bar S. Neither affects the triple at 1. The only relation is the weight vector, so both discrepancies are zero.

For even b take U=N(X), V=N(1−X). The three cubes in §5 are then

    U−V,    (V−1)/U,    (1−U)/V

in Q*, and 4UV−(U+V−1)² is three times a rational square. A rational element that is a cube in k is a cube in Q by the degree-two norm argument. Thus in this case the equation r³+s³+t³+(rst)³=0 in three rational variables, with the displayed square condition and U+V≠1, is necessary. The two characters α and ρ must still be independent. These equations are not asserted sufficient.

## 7. The opposite norm sign. A restriction at every tame place

Assume ε=−1, retaining the polarized realization over k only. Label the four finite points so that

    e=(1,1,−1,−1),  f=(1,−1,−1,1),  g=(1,−1,1,−1).

Then the compressed first-digit character equations are

    [x−y]=0,   [x−1]=[y]=B,    [x]+[y−1]=2B,
    α=[x]−B=B−[y−1]    up to a nonzero common factor.

This follows by taking the e-column (−p,q) in paper/scalaratthree.tex and imposing g orthogonal to the column. Thus p=q. The class B is invariant under conjugation and α is anti-invariant. This assertion concerns the classes, not the equations of the conjugate curves. It follows from the first-digit action on the given Q lattice exactly as in C13 §3.

**Tame obstruction.** Every rational prime l≠3 ramifying in the H₃ line image satisfies

    4l = u² + 3^(2b+1) v²,   u,v ∈ Z,  v≠0.                   (V)

Thus l≥61 already for b=2. At the completion k₃ the restrictions of both α and β lie in the line generated by [ζ].

Here and below the assertion uses the polarized realization over k. Away from 3 any nontrivial line inertia must be split-sign by the tame relation, since conjugation in the 3-group cannot invert a nontrivial element. It is noncentral by paper/inertiadefinite.tex, Proposition inertiadefinite:pair. The image of this inertia in the plane D from the middle line is spanned by the corresponding nonzero column (α,β). In a marking taking the inertia to a support-two rotation, that image is the line Z, so the cited proposition also forces the short column α nonzero on inertia. Indeed on D the norm divided by 3 has rank one and kernel the long line. This argument is invariant under the rotation and Fourier changes used in §1.

Use the twist on which the elliptic scalar is that of E:Y²+Y=X³. On inertia at l the scalar is 1. Write I for the operator of a generator on K' and consider (I−1)/λ. This is integral, with residual matrix

    ( ρ  α  0 )
    ( α  0  0 )
    ( 0  0  0 )

after choices of units, by unitarity and the equal norm signs on e,f. All eigenvalues of I are in μ₃. Indeed inertia here is pro-three by reduction on K', it is quasi-unipotent, and roots of unity of order divisible by 9 cannot be 1 modulo λ in the valuation ring. The two nonzero eigenvalues of the displayed matrix have product −1. Hence they are opposite, ρ vanishes on inertia, and I has three distinct eigenvalues 1,ζ,ζ². In particular its fixed line reduces to g.

After finite extension the principally polarized Picard model has good reduction. On its special fibre I induces a polarized automorphism by descent, and the three eigenspaces give a polarized product of elliptic curves. To see integrality, I−1 kills the full étale λ-kernel and thus (I−1)/λ is an actual endomorphism. The three distinct eigenvalues of the latter differ by units of Z[ζ], so the projectors are actual endomorphisms too. They are self-adjoint by unitarity. The fixed factor has the minority deck character. Indeed it has norm −1 mod λ on a primitive generator. On a principally polarized elliptic factor the majority character gives norm +1 and the minority gives −1, by the lifting and pairing argument in paper/inertiadefinite.tex, Lemma inertiadefinite:toric (replacing the deck by its inverse negates the form).

A Frobenius lift commutes with I since l≡1 mod 3. Divide its action by the scalar on E, and write ν for its eigenvalue on the fixed line. A vector on that line with last coordinate 1 has first two coordinates in λᵇO and λ^(b−1)O respectively. This follows by inverting the upper 2-by-2 block of I−1, whose determinant has valuation two and whose diagonal entries have valuations at least one and two respectively. The bottom row of the Frobenius difference in §1 now gives

    ν≡1 mod λ^(2b).

Let π∈Z[ζ] be the arithmetic Frobenius on E, of norm l. This is an Eisenstein integer since it commutes with the deck, whose centralizer on the elliptic Tate space has dimension two, and Frobenius is integral. Over the algebraic closure of the residue field the fixed elliptic factor is E with inverse deck. Hence the action of a Frobenius lift on it is bar π times a sixth root of unity. Indeed after an isomorphism over the residue closure the two descent maps differ by an automorphism of the elliptic curve, all of which here are sixth roots of unity since l≥7. One can use a good reduction field on which the chosen lift acts as Frobenius, by the unramified enlargement and fixed-field argument of paper/deepexchange.tex, proof of deepexchange:nine. Thus ν=ξ bar π/π. The congruence removes any minus sign in ξ. Multiplying π by a cube root of unity absorbs the remaining ξ. Write the resulting integer as (u+wλ)/2. Since λ^(2b) divides wλ, one has 3ᵇ|w. This proves (V).

Finally k has class number one. The two additive characters α,β are anti-invariant when written as cube classes over k. Their valuations outside 3 are supported at the split primes just discussed and are opposite on the two conjugate primes. Thus each is a product of powers of ζ and of π/bar π for these choices of generators, modulo cubes. There is no λ factor since its class is invariant. All the latter quotients are 1 mod λ⁴ and hence local cubes by the logarithm. This proves the local assertion.

## 8. The short character at three for ε=−1

In fact α **vanishes** over k₃. The proof uses a two-letter point comparison at infinity. Normalize depth by v(λ)=1. Recall that a unit is a cube precisely when it is ±1 modulo λ⁴ and the depth-three unit grade is the unramified Kummer line. In particular a nonzero multiple of [ζ] has depth one.

Suppose α≠0 locally. By replacing the ordered labels by (x/(x−y),(x−1)/(x−y),0,1) we may assume n=v(x−y)≥0. This operation exchanges the two pairs while preserving the equations of §7. The three classes [x],B,[y−1] all have the same valuation modulo three since α has valuation zero. If n>0 and v(y)≤0, then p=[1+(x−y)/y] is unramified. If n>0 and v(y)>0 both x,y have positive valuation divisible by three, so [x−1],[y−1] and hence α are unramified. Both alternatives contradict §7.

Suppose n=0 and v(y)=−h<0. If h=1, the cross quotient x(y−1)/(y(x−1)) differs from 1 to exact depth 2, impossible for a cube. For h≥2 the depth of p is at least two. Thus x,y are integral with distinct residues. Every positive depth among x,y,x−1,y−1 is divisible by three. If one label reduces to −1 then the other reduces to 0 or 1, so that other label is 0 or 1 mod λ³. The cube x−y is ±1 mod λ⁴. Hence both labels are rational integers modulo λ³, and for the label reducing to −1 both its factors are units. Their ratio has no depth-one class. This rules out this possibility since q=[x/(x−1)]=[y/(y−1)]. If x≡1 and y≡0 then [x],[y−1] are unramified and 2B is their sum. The only remaining case is

    v(x),v(y−1)≥6,      B=0.

Indeed in this orientation B is both invariant and unramified, hence zero; depth three at either factor would violate that equality. The scalar normalization of §7 therefore gives the local Picard coefficient 1, since its class is −2B.

### The long 3-torsion class

We use the order-three Kummer coordinates of paper/scalarkummer.tex, Lemma scalarkummer:cochains. In both dimensions 3 and 1 the top is the sum-zero space of evaluations, and multiplication by σ−σ² sends the top identically to the bottom. The pairing of the top with the bottom is a common nonzero multiple of the dot product in each model, by the first-kernel pairing and duality used in paper/scalarzero.tex. The pairing on two top lifts is alternating, so it vanishes if both tops are on the same line.

A rational 3-torsion generator D on the long axis can be chosen so that its three-Kummer cocycle has top supported on g. For b>2 this holds immediately since the off-axis entries in its column are divisible by λ³. For b=2 the possible e entry is proportional to β, a multiple of α locally by §7. Replacing the Tate generator g by g+cλf with c∈Z₃ kills this entry because the e,f entry has leading character α. Its f entry is still zero after division by three and reduction mod λ. The diagonal match with E is unchanged through λ⁴, since the g,f and f,g entries have order at least three and the f,f difference from the scalar has order at least two.

Choose the generator of E[3] and D so their top vectors are (1,−1) and g respectively. In shape their three-Kummer cocycles now have the same projected coefficients

    top  τ,     bottom  θ mod F₃τ.

Indeed in an O-basis the comparison follows from dividing the action minus identity by three and retaining two letters. The actual scalar is 1 mod 3 since E[3] is rational. Changing from this basis to the cochain basis preserves the bottom identification by the deck operator, and changes the projected second letter by a linear function of the first, here a multiple of τ. Both projected letters are characters since the first digit has g in its kernel and no g component in its image, using the polarized form. The character τ is a multiple of [ζ], since the scalar has cyclotomic norm and is 1 mod 3. More explicitly, writing the scalar as 1+3a gives 2a≡(κ_cyc−1)/3 mod λ. The character θ has nonzero valuation modulo three. In fact the self-pairing on E is [1/λ] by §4, and changing the lift of the top can only add a multiple of τ.

### The test row at infinity

Take the elliptic equation z³=T(T−1), isomorphic to E by Y=T−1, X=z. Write u=1/T, and solve u(1−u)=t³ for the small root, taking t=λ and t=λ². At the first point [T]=[1−u] is a nonzero unramified character a, and at the second point it vanishes. The two points lift to the Picard curve at the same T since replacing T²(T−1)² by T(T−x)(T−1)(T−y) changes it only by a unit of depth at least nine. Let the elliptic difference have letters (a,h) in the (1,−1) coordinate. The Picard difference has top ag and bottom g coefficient

    −h mod F₃a.

Here are details of the sign and precision. Take roots of the two factors on the elliptic curve compatible with the chosen z. The Picard roots in each of the two clusters can be chosen relatively equal to these through depth seven, and their product then gives a rational Picard lift. For ordered pairs in different clusters the label difference differs from the corresponding ±1 relatively to depth at least six. All these label characters vanish. Choose their cube roots to relative depth at least four. The ξ,b terms of scalarkummer:cochains therefore agree with the elliptic ones relatively to depth at least four. Since ξ has depth ≤−1, the two V-values agree relatively to depth at least six by the determinant of V. Their cube roots agree relatively to depth at least four, and the U terms in that cochain formula to at least the same depth. The roots of unity in the two cochains must coincide. Thus every cross-pair Dᵢⱼ agrees with its elliptic counterpart.

Within a cluster write A for the common linear-factor character and l for the label difference character. On the base punctured at just these two labels the cochain Dᵢⱼ+Dⱼᵢ+(aᵢ−l)(aⱼ−l) is a character, by its differential. Its geometric part is a linear combination of the two linear-factor characters, so between the two points its change is a multiple of a. In the sum Bᵢ+Bⱼ of scalarkummer:coord the square terms and the internal pair consequently give

    A²+(A−l)²+2Al−l² = 2A².

The four cross terms give −4 times the single elliptic D in the corresponding direction. Thus the change in the cluster sum agrees modulo F₃a with the change of the elliptic coordinate A²/2−D. The g coefficient of the difference of the two cluster sums is obtained by dividing by four, whereas the elliptic coefficient divides the same difference by two. This gives the asserted minus sign in F₃. Projection away from constants does not affect either reading.

Finally the two elliptic Kummer cocycles annihilate one another for the local Weil pairing, as do the two Picard cocycles. Since both tops lie on the respective single line and the bottom-to-top form there is nonzero, these two equalities read, up to a common convention for cup products,

    τ∪h − θ∪a = 0,      −τ∪h − θ∪a = 0.

The ambiguities pair trivially since τ is a unit character and a is unramified. The equalities force θ∪a=0, impossible because θ has valuation prime to three and a is nonzero unramified. This proves the vanishing of α at three.
## 9. A rational parameter surface for the minus sign

There is an independent calculation of the second and diagonal third digits for ε=−1. It gives a shorter proof of the exclusion at the end of §8, and a strengthening in §10. Let k and the principalized model be as in §7. There must be r,s in k* with

    r³=(x−1)/y,   s³=x−y,     y=(s³−1)/(r³−1),   x=(r³s³−1)/(r³−1),

and the following three quantities must be nonzero cubes for i=0,1,2:

    Gᵢ = 3 (s−ζⁱ)(rs−ζⁱ)(s−ζⁱr) / (r²+r+1)
       = (s−ζⁱ)³ − D,      D=(r−1)²(s³−1)/(r²+r+1).              (VI)

The exceptional choice r³=1 would give s³=1, so x−1=y. This is impossible by the intrinsic m=3 hypothesis. Indeed T↦x−T permutes the four labels in two transpositions, preserves the polynomial and lifts to an involution fixing W. It fixes the three points over the centre of reflection and the point at infinity. By Riemann–Hurwitz the quotient has genus one. Its Jacobian supplies a proper nonzero deck-stable subvariety, contradicting paper/partition.tex, Lemma partition:minority. The same argument excludes x+y=1 and x−y=−1.

Here is the calculation on r³≠1. It uses the geometric first digit of paper/picardrestriction.tex and the arithmetic evaluation of paper/scalarzero.tex. On the universal ordered (x,y)-plane with labels distinct, consider

    W³=T(T−1)(T−x)(T−y)/y².

Normalize by the action on E:Y²+Y=X³. This is unitary, since the scalar has the same cyclotomic norm, and the normalized representation on the first kernel is trivial. Take an orthogonal O-basis lifting e,f,g of §7, with all three norms −1, possible by splitting unit norms and taking principal square roots. Write R for the normalized action. The two entries of its first digit from g to e,f are respectively

    −[(x−1)/y],    −[x−y]

up to a common nonzero multiplier. The diagonal g-entry is minus their two underlying characters added, up to the same multiplier. In fact with lᵢⱼ the six differences, the digit is the sum of −[1/y²] times identity and the negative Laplacian of the lᵢⱼ, up to a common multiplier, by the branch computation of paper/scalaratthree.tex. The reference scalar has zero digit. These two classes are independent geometrically by valuations, so the (r,s)-cover is connected and Galois with group F₃².

On its fundamental group the first digit kills g. Unitarity gives (R−1)gg∈λ³, because if that entry were λ²a its trace to this precision would be 2λ²a and the norm of the remaining column is divisible by λ⁴. Consequently

    V = ((R−1)eg,(R−1)fg)ᵗ/λ² mod λ,     Θ=(R−1)gg/λ³ mod λ

are additive characters. This is immediate from multiplication since all entries from or to g have valuation at least two. The two V components and Θ depend only on the lift of g modulo λ² up to a multiplying unit, since Θ uses the diagonal pairing against g and both cross terms of an order-two change have valuation at least four. The other basis lifts matter only modulo λ. At a specialization under consideration one can choose the two roots r,s to identify this lift with the adapted g of the lattice argument up to the stated indeterminacy. Indeed transport by a geometric element varying the roots adds to g/λ in the first infinitesimal neighbourhood precisely the two independent column values just calculated. Thus

    V_f=Θ=0,    V_e is a nonzero multiple of β if b=2
                   and zero if b≥3.                            (VII)

This is a simultaneous assertion, using only one ordering of the roots.

### Residues on the parameter plane

On the rational plane (r,s), the only boundary lines or curves with nontrivial geometric residues are

    Eᵢ: r=ζⁱ,     Bᵢ: s=ζⁱ,     Cᵢ: rs=ζⁱ,      Dᵢ: s=ζⁱr.

Indeed r=0 and s=0 give a two-label collision with multiplicity three, hence trivial action, including the chosen coefficient. At Cᵢ and Dᵢ there is a single two-label collision. At Eᵢ and Bᵢ there are two disjoint pairs after rescaling, with the scalar coefficient making the two outer elliptic pieces untwisted on inertia. Thus in all four families R on geometric inertia is a single order-three rotation. For C,D this is the separating-circle calculation in paper/picardrestriction.tex, formula picardrestriction:first. For E take u=1/y, replace T by yU, and use the equation

    W³ = u⁻² U(U−u)(U−1)(U−1−s³u).

The two inner coordinates U/u and (U−1)/u give limiting elliptic equations z³=t(t−1) and z³=t(t−s³), with both coefficients untwisted. After adjoining a cube root of u the central coordinate u^(2/3)W gives the remaining elliptic component. For B the pairs (0,y) and (1,x) have gaps y,r³y and coefficient 1/y² gives the same conclusion. This verifies the geometric inertia statement also for these boundary families, since each inner piece is fixed and the central piece has finite order dividing three. Equivalently normalize the blow-ups separating the two pairs after cubic base change. Locally at either new node the base has equation ab=t³ and the cover, up to an étale cube root of a unit, adjoins a cube root of a. Its normalization has equation a' b'=t, a=a'³, b=b'³. The special fibre is a tree of the three smooth elliptic components. Its Jacobian is their polarized product, with the stated action on the components.

The first-digit matrices N on inertia, in a common scale, are respectively

    −P_e,     −P_f,     P_(e+f),    P_(e−f),

where P denotes orthogonal projection. One can check directly using the e,f block

    ( −a−d    d−a     )
    (  d−a    −a−d−B  ),   a=[x], B=[y], d=[y−1].

For a rank-one rotation with nontrivial eigenvalue ξ the integral projector is (R−1)/(ξ−1). Its image is a unit-norm line since the orthogonal decomposition is integral. If the reduction of the line is n in the e,f plane, let its g coordinate be λh to first order. With the equal norm conventions, write κ=(ξ−1)/λ mod λ. The residue of V is −κ h n/(nᵗn) and that of Θ is −κ h²/(nᵗn). In particular the latter is minus the dot square of the former divided by κ.

Choose the initial lift of g so V has zero residue on E₀ and B₀. These two changes are independent by the two projections. The point (r,s)=(1,1) has trivial inertia on the exceptional divisor of its blow-up, since the generic limit has arbitrary y, x=y+1 and the original model is smooth there. The four residues of V must therefore sum to zero, and the C₀,D₀ residues vanish too by their independent directions.

The remaining V residues follow by conjugation. An element moving r,s by ζ^j,ζ^k has first digit T with e,f part of Tg proportional to (−j,−k). Conjugation changes V on inertia by the e,f coordinates of (TN−NT)g=−NTg. A common sign depending on transport convention is harmless. On dividing V by the resulting common nonzero factor and Θ by the corresponding cube of the first-digit scale, the residues are as follows.

| curve | V residue | Θ residue |
|---|---|---|
| Eᵢ | −i e | i² |
| Bᵢ | −i f | i² |
| Cᵢ | −i(e+f) | i² |
| Dᵢ | i(e−f) | i² |

For example the C index is j+k and projection of (j,k) to (1,1) gives (j+k)/2 times that direction. The D index is k−j. The Θ entries use the rank-one formula and 2=−1 in F₃.

### Constants and equations

Write J(t)=[(t−ζ)/(t−ζ²)], L(t)=[t²+t+1], and Z=[ζ]. Since the affine parameter plane is factorial, the residues determine the characters up to constants. They are

    V_e=−J(r)−J(rs)+J(s/r)+Z,
    V_f=−J(s)−J(rs)−J(s/r),
    Θ=L(r)+L(s)+L(rs)+[s²+rs+r²]−[3].                         (VIII)

For the constants use the generic decomposition group at E₀. By the explicit reduction chart above, its two tails are both E over k(s), the second by scaling by s, with the majority deck action. Their Galois action after normalizing by E is exactly trivial. The central inertia projector has reduction P_e and carries g into λ² times the line, since the residue of V there is zero. The normalized action on the central line is 1 mod λ. Consequently V and Θ are both zero on this decomposition group: the g column has order at least three and the g diagonal at least five. This argument uses the polarized decomposition on the Tate module for a curve of compact type. One can see the specialization on finite torsion directly by using degree-zero line bundles on each component. Since the nodes separate, gluing these bundles introduces no multiplicative torus, and division by 3 is étale in residue characteristic zero. Specializing (VIII) at r=1 now determines the constants, using J(1)=Z and L(1)=[3]. Specializing at s=1 gives the same result.

Put Fᵢ=(s−ζⁱ)(rs−ζⁱ)(s−ζⁱr). Then V_f=0 gives [F₁]=[F₂]. The condition [x]+[y−1]=2[y] says [F₀F₁F₂]=0, so the three classes are equal. The condition Θ=0 says [F₁F₂]+L(r)=[3]. Together these are exactly the three cube tests in (VI). Their second displayed form follows on expanding the product. All residue computations above use only the universal ordered family. The scalar normalization at the specialization is the same one used in the lattice test, by the coefficient computation of paper/scalarplane.tex.

## 10. Consequences of the minus-sign tests at three

In the notation of §7 the local restriction of α vanishes for all b≥2, and **for b=2 the restriction of β vanishes as well**. Thus at b=2 there must be at least two distinct tame ramification primes of the form (V), since otherwise one nonzero linear combination of α,β would be everywhere unramified. More specifically all columns of the abelianization of the line action are supported away from three.

Here is a second proof for α. Follow the first two paragraphs of §8 through the remaining close case x≡0, y≡1. In this case r,s are units reducing to −1. Every unit reducing to 1 is congruent to precisely one ζⁱ modulo λ². Thus for some i both rs−ζⁱ and s−ζⁱr have valuation one, whereas s−ζⁱ and r²+r+1 are units. This makes v(Gᵢ)=4, contradicting (VI). In particular this orientation of two close pairs is ruled out even if α=0 locally.

Take b=2 and therefore α=0 locally. All four cross classes [x],[x−1],[y],[y−1] equal the invariant B. The anti-invariant component of V_e is unchanged by independently multiplying r,s by powers of ζ. Indeed in the conjugation calculation leading to (VIII), the change is a multiple of the e,e and e,f entries of the first digit, here respectively invariant and zero. We can therefore choose convenient phases when evaluating the anti-invariant component of V_e. Equations (VI) themselves are used only at the original adapted phases. In each case we show that the anti-invariant component of V_e has a representative of depth at least two. By (VII) and §7 it must then vanish, so β=0 locally.

Again arrange n=v(x−y)≥0 as in §8. This pair exchange preserves the three lines e,f,g and changes the normalizations of their characters at most by signs.

* If n>0 and v(y)=0, the identity [x/y]=0 forces n≥6. Also [y/(y−1)]=0 forces y≡1/2 mod λ⁴ when y−1 is a unit. In that case s has depth at least two and r can be taken −1 mod λ². The two J terms at rs and s/r are equal modulo depth two, and J(r) agrees with J(−1)=Z to that precision. If y or y−1 has positive depth, both x and y reduce to the same label 0 or 1. This three-point cluster is addressed below.
* If v(y)=−h<0 then [y/(y−1)]=0 implies h≥4. Suppose first that s³−1 is a unit, so v(r³−1)=h. The case h=4 is impossible. In fact at the adapted phase r is congruent to one of the ζʲ modulo λ². If j≠0 then r²+r+1 has depth 3, and each Fᵢ is a unit, contradicting (VI) by valuation. If j=0 then r−1 has depth two and r²+r+1 has depth two, so D in (VI) has depth exactly two. Each s−ζⁱ is a unit and subtracting D from its cube cannot give another cube. Thus h≥5. Taking r closest to 1 gives v(r−1)=h−2 and J(r) agrees with Z to depth h−3. The two terms J(rs),J(s/r) agree modulo depth two since their arguments are congruent to depth h−2 and do not reduce to 1. If instead s³−1 has depth j>0, this depth is at least four. Take r,s closest to 1. Then v(r−1)=h+j−2, so J(r) agrees with Z to depth h+j−3, and the two remaining terms agree to that depth as well. These estimates use that the determinant of the fractional linear function in J has depth one.
* If n=0 and the labels are integral, exactly one of them reduces to 0 and the other to 1. Indeed if one reduces to −1 the argument in §8 shows a noncube unit ratio, contrary to α=0. The orientation x≡0,y≡1 has already been excluded by (VI). In the orientation x≡1,y≡0, the invariant B is unramified and hence zero. The depths of x−1,y are at least six, as in §8. Take s closest to 1, giving v(s−1)≥4. If r is a unit reducing to 1 take its phase also closest to 1. Replacing s by 1 changes J(rs) and J(s/r) only in depths ≥3, since when r is close to 1 both denominators and numerators have depth one, and otherwise one obtains at least as much precision. But at s=1 the expression for V_e is zero by J(1/r)=2Z−J(r).

To exclude the three-point cluster in the first item, the local argument of C13 §2 applies. In fact the projective sign on the given first kernel is represented by a double transposition. If b is odd the exceptional line is e, and if b is even it is f. Both are partition lines. The lemma there uses this projective permutation transported to the Kummer images, without descent of the Picard model.

The finite computations accompanying §§4 and 9 are checks of polynomial identities and signs, not a search for cubic surfaces.

## 11. A rational elliptic test in the minus-sign case

If the principal model descends over Q as in §6, there are further restrictions on (VI). For even b the sign is represented projectively by (14)(23), the double transposition corresponding to f. It acts by the negative of that permutation on the first kernel. This possible Torelli minus sign is invisible on the four labels. Normalization gives

    bar x=(1−y)/(x−y),  bar y=−y/(x−y),   bar s=1/s,   bar r³=r³.

For odd b the projective action is (12)(34), so bar x=1−y, bar y=1−x, bar r=1/r and bar s³=s³. A relation bar s³=1/s³ automatically gives bar s=1/s, and similarly for r. In fact the adapted roots in (VII) have r rational for even b and s rational for odd b. Indeed J(1/t)=2Z−J(t), J(ζt)−J(t)=[t³−1] and bar J(t)=−J(bar t). If b is even the conjugate of V_f=0 in (VIII) gives the same equation with r replaced by bar r. The difference is a multiple of [y−1]−[x] by the exponent of bar r/r. For b odd use V_e=0 and vary s in the same way. Since [y−1]−[x] is nonzero, the phase in each case is trivial.

Write z for the norm-one parameter and t for the rational parameter, so (z,t)=(s,r) for even b and (r,s) for odd b. Define

    Uᵢ=ζⁱ(z−ζⁱ)/(z−1),    c=(t−1)²/(t²+t+1),
    h=c U₀U₁U₂.

All are rational, U₀=1 and U₀+U₁+U₂=0. They are nonzero and pairwise distinct. Equality of two Uᵢ would give z³=−1, excluded in §9. Also 0<c<4 since t≠±1. For even b the class of h is [y], since D=(r−1)³y. For odd b it is −[y]. In either case h is not a rational cube by nonvanishing of opposition.

* For even b each Uᵢ³−h is a nonzero rational cube by dividing (VI) by (s−1)³.
* For odd b, U₁³−h and U₂³−h are nonzero rational cubes. Indeed interchanging r,s in (VIII) interchanges V_e,V_f and preserves Θ. The ratio F₁/F₂ and the Θ equation alone imply that the corresponding G₁,G₂ are cubes, without using the last first-digit equation. Moreover 1−1/h is a nonzero rational cube, by using the original G₀ divided by (s−1)³.

In either case the Fermat cubic U³−V³=h has **positive rational rank**. To see this use the group law with origin [1:1:0]. Its rational torsion has order dividing six: at every good prime p≡2 mod 3 there are p+1 points by bijectivity of cubing, and injectivity on prime-to-p torsion with primes in prescribed progressions gives the bound. Specifically residues 5 mod 12 and 2 mod 9 bound the 2- and 3-parts, and imposing p≡1 mod l for any l≥5 excludes that prime, by Dirichlet. There is no nonidentity rational point of order three because the nine flexes are the coordinate points on the curve, by its Hessian, and h is not a cube. The two distinct affine rational points with U=U₁,U₂ cannot both be torsion. Their V signs are prescribed too, since Uᵢ³−h=Uᵢ(Uⱼ²+(2−c)UⱼUₖ+Uₖ²) for distinct i,j,k, with positive quadratic factor. This gives a necessary rank test and no assumption on Sha.

### More precision at ramification primes

For every prime of k above a tame prime ramifying in α, one has

    r≡−1,     s≡−ζⁱ  for some i.

If b≥3 then i=0. Indeed the opposition has zero residue and α is ramified, so x and y−1 have positive valuations which are opposite and nonzero modulo three, while x−1 and y are units. Therefore r³,s³ both reduce to −1. Write r≡−ζʲ, s≡−ζᵏ. The denominator of (VI) is a unit. The two nonunit factors rs−ζ^(j+k) and s−ζ^(k−j) have valuations v(x) and v(y−1) respectively, since y is a unit. Thus they must occur in the same Gᵢ, giving j=0. In (VIII), the valuation of V_e is then i times a nonzero multiple of α on inertia, so (VII) gives the last assertion. For b=2, the ratio of the two inertia readings β/α therefore records i up to a common nonzero multiplier. By §10 at least two indices i occur. In the rational parameterization for b=2, at each such prime t≡−1 and the two U-coordinates with indices different from i coincide modulo the prime after projective scaling.

For example, write the adapted rational t as P/Q in lowest terms, Q>0. The ramification congruence is p | P+Q. At b=2 there are at least two such primes. The first two distinct possibilities under (V) are 61 and 67, by direct enumeration below 67. Since t≠−1 it follows that

    max(|P|,Q) ≥ 2044.

For b≥3 the same argument with one prime gives the lower bound (3^(2b+1)+1)/8. These are lower bounds on one parameter in the non-excluded case. They do not give a point-search stopping bound.

## 12. The two covering surfaces are of general type

These unconditional geometric assertions concern systems (IV) and (VI), without assuming that all points of those systems arise from cubic surfaces. Work over C. For each system take the degree-27 cover of P¹×P¹ by adjoining cube roots of the three respective functions, using for (IV) the three differences at the end of §5. Their characters are independent by valuations at the individual graphs for (IV) and the horizontal divisors for (VI). In both cases there is a smooth projective model of general type. The following counts give canonical squares on the indicated resolutions. They are not claims about minimality.

Here are details for checking the singularities. We record the three valuations modulo three on a component as its inertia vector. Blow up each ordinary intersection of at least three components. The exceptional has vector the sum of the vectors there. At a remaining crossing, independent nonzero vectors give the smooth covering with independent cube roots of the coordinates. Two equal nonzero vectors give the equation w³=xy in each local sheet, hence an A₂ singularity with crepant resolution. Opposite nonzero vectors give a scalar order-three quotient of the plane, with one curve of square −3 and discrepancy −1/3 per singularity. These are seen by normalizing the monomial covers, as in paper/picardrestriction.tex, Lemma picardrestriction:type. A zero vector means the exceptional is unbranched. On the normalization the canonical class is pulled back from K+2D/3 on the blown-up base, D the reduced branch. At an ordinary m-fold point the exceptional coefficient relative to the initial log canonical class is 1−2m/3, with 2/3 added if the exceptional branches.

**Plus sign.** The branch on the configuration square (X,Y) consists of the three vertical and three horizontal lines over 0,1,∞ and three graphs Y=M^(2i)X, i=0,1,2. Thus the initial K+2D/3 has bidegree (2,2). The three graphs meet transversely at the two fixed points of M, with three independent vectors. Each of the nine grid points is a triple point. Indeed the unique incident graph has vector eᵢ and the two lines have −eⱼ,−eₖ, with i,j,k either all distinct or all equal. The latter occurs exactly at the three simultaneously infinite pairs of the corresponding difference. This follows by listing the three powers of M. Every exceptional is branched. Only in the three equal-index cases is there a crossing with opposite vectors, one with the positive graph on each such exceptional. Each has nine singular points above it, since the local inertia has order three. Thus on the resolution

    K²=27(8−11/9)−27/3=174.

**Minus sign.** On (r,s) the reduced branch consists of the three horizontal lines s=ζⁱ and the six graphs rs=ζⁱ, s=ζⁱr, each of vector eᵢ, and the two verticals r=ζ,ζ² of vector −Σ eᵢ. No branch remains at infinity generically. The total bidegree is (8,9), so K+2D/3 has bidegree (10/3,4). At r=1 there are three triple points, each with the three vectors equal and the exceptional unbranched. At each vertical there are three quadruple points, the three positive vectors being distinct and their sum cancelled by the vertical, hence again with unbranched exceptional. At the four corners r,s∈{0,∞} one family of three graphs meets transversely, with independent vectors and branched exceptional. The remaining crossings between the two graph families have r,s negative cube roots of unity, with equal or independent vectors. This exhausts the crossings by solving the monomial equations. There are no noncrepant singularities. Thus

    K²=27(80/3−3−6·25/9−4/9)=177.

On either resolution K has positive intersection with the pullback of a divisor of bidegree (1,1), which is nef. Consequently Riemann–Roch gives quadratic pluricanonical growth. Under weak Bombieri–Lang for surfaces over number fields the principalized configurations under study therefore come from finitely many curves and points on each of these particular covers. The field is the fixed k, including for the adapted roots. The hypotheses do not give a list of these curves.

## 13. Elementary low-degree exclusions on the covers

Retain the open conditions on x,y above, and take a smooth projective base curve of genus at most one with a nonconstant map to the cover. Neither coordinate can be constant. For (IV), for example, fixing X leaves six distinct prescribed values of Y over which every multiplicity is divisible by three, from the three zeros and three poles. The exceptional fixed points of M correspond to R=0 or ∞, already excluded. For (VI), fixing r gives nine distinct values of s from the three numerator families, and fixing s gives six distinct numerator values of r. The exceptions r³,s³=±1 are excluded by §9. These ramification requirements violate Riemann–Hurwitz.

In fact no such map to the plus cover can have degree one in either coordinate. Suppose X has degree one, and write Y as a rational function of X of degree d>0. Above the three target labels 0,1,∞ every pole of each M^(−i)Y has multiplicity divisible by three, with the only possible exception the simple pole of MⁱX, where a simple pole on Y can cancel. A pole there of multiplicity greater than one still has multiplicity divisible by three. Riemann–Hurwitz gives a total ramification budget 2d−2. Thus all three exceptions occur and are simple, all other preimages have multiplicity three, and there is no further ramification. Indeed a fibre without exception costs at least 2d/3, and each simple exception saves just 2/3.

Use the cubic differential q=dt³/(t²(t−1)²) on the line. Its only singularities are three double poles at the labels and it has no zeros. The pullback by Y has exactly the same divisor, so is a constant c times q. At infinity the two simple poles of X and Y cancel in X−Y, so Y=X+O(1). This gives c=1. Integrating the finite positive area density |q|^(2/3) gives |c|^(2/3)=d, whence d=1. But then all three differences have no poles and are constant. At X=0 one must have Y=1 and at X=1 one must have Y=0, incompatible with Y=X+constant. The case of Y degree one is symmetric.

For the minus cover the degree of **r** cannot be one either. Use r as coordinate, and write s=s(r) of degree d>0. Any preimage of s=ζⁱ outside r∈μ₃ must have multiplicity divisible by three, by (VI), since neither of the other two numerator factors then vanishes. The only possible exceptions are therefore the three points r∈μ₃. Riemann–Hurwitz as above forces all three to map to μ₃ with multiplicity one, and all further preimages to have multiplicity three. Hence s pulls back

    q₀=dt³/(t³−1)²

to a constant of absolute value d^(3/2) times q₀. In particular at any r with r³=±1, s(r)³=r³, one has |s'(r)|=d^(3/2). At positive cube roots compare leading double-pole coefficients (whose absolute values coincide); at negative roots use the regular value. If d=1 the permutation of μ₃ would give s=ζⁱr or ζⁱ/r, excluded. Assume d>1.

At r=0 the function s can be neither zero nor infinite. Indeed, if it has a zero, for at least two i the factor s−ζⁱr has order one and the other factors are units. If s has a pole of order m, for at least two i the product has order 1−3m. Both contradict (VI). The same holds at r=∞ by invariance of (VI) under r↦1/r.

Put T=rs, of degree d+1. Above μ₃, except for r∈μ₃, its multiplicities must again be divisible by three. To verify this, a simultaneous zero of rs−ζⁱ and s−ζⁱr would require r=−1 outside μ₃, hence s³=−1. But then both these factors have simple zeros since |s'(−1)|=d^(3/2)>1, giving multiplicity two in (VI), impossible. Simultaneous vanishing with s−ζⁱ requires r=1. The two corners where s and r could cancel were excluded. Applying the same ramification argument to T gives |T'(1)|=(d+1)^(3/2). Yet |T'(1)|≤1+d^(3/2), a contradiction.

These low-degree exclusions do not cover all low-genus curves.

### Degree one in s for the minus cover

This last degree-one possibility is excluded by an elliptic differential. Write Zᵢ³=Gᵢ and uᵢ=s−ζⁱ. Assume s has degree one. For each distinct i,j, with k the remaining index, one has

    Zᵢ³−Zⱼ³ = uᵢ³−uⱼ³ = −3(ζⁱ−ζʲ) s(s+ζᵏ) = Δ.

On the smooth plane elliptic cubic w³=Δ, the functions U=Zᵢ/w, V=Zⱼ/w give a map to U³−V³=1. This map is nonconstant because the right side Δ is not a cube in C(s). The two nowhere zero regular differentials on the elliptic cubics satisfy

    (dU/V²)/(ds/w²) = Zᵢ Zⱼ' − Zⱼ Zᵢ'.

Indeed expanding dU gives (Zᵢ'Δ−ZᵢΔ'/3)/Zⱼ², which simplifies to the right side. Hence each of the three indicated Wronskians is a nonzero constant.

The three functions Zᵢ therefore span a two-dimensional vector space over C, by the alternating identity involving their three Wronskians. Writing Z₂=aZ₀+bZ₁, the nonconstant ratio

    (Z₀³−Z₁³)/(Z₀³−Z₂³)

factors through Z₀/Z₁ and is a Möbius function of s by the formula for Δ. Thus Z₀/Z₁ has degree one. Its derivative is a nonzero constant divided by a square of a linear polynomial, and also a nonzero constant divided by Z₁². Hence all Zᵢ are affine linear.

Their leading coefficients have the same cube. This common cube is nonzero by the quadratic differences. After separate root-of-unity changes write Zᵢ=c s+bᵢ. Comparing the coefficients of s² gives bᵢ=b−ζⁱ/c². Comparing the coefficients of s for two pairs then gives b=0, c³=1. Thus Zᵢ³=uᵢ³, forcing D=0 contrary to the open conditions.

In summary both degrees of any remaining low-genus curve on either of the two covers are at least two. On an arbitrary curve the same Wronskian identity gives

    ordₚ(Zᵢ dZⱼ−Zⱼ dZᵢ) ≥ floor(2 ordₚ(Δ)/3).

Indeed pull back to w³=Δ, where division by w² gives a regular differential. The possible ramification indices one and three give exactly this inequality, including at poles.

## 14. Combining the tame calculation with the nonprincipal determinant test

This part does **not** assume a principal model away from three. Retain the original full-Q scalar hypotheses and lengths (2,2b), b≥2. Write ε_f,ε_g for the individual norm signs of the scaled short and long directions of §1; they need not agree. Let D₀>0 be the determinant of the definite integral Hermitian lattice divided by 3^(b+1), a positive integer prime to three. Form the mixed quotient P at three using K', with polarization of degree D₀². Let p≠3 be any tame prime of nontrivial line ramification. Such a prime exists as in §1.

**If ε_f=−1**, the necessary condition becomes

    4p = u²+3^(2b+1) D₀² v²,     u,v ∈ Z,   v≠0.                (IX)

The prime-to-three part of the definite binary cokernel must be cyclic. Both α,β belong locally at three to the line of [ζ]. Also if D₀ has odd valuation at any inert prime, no rational rescaling of the mixed polarization admits a Galois-stable self-dual enlargement over k, or over any extension of degree prime to three. The restrictions involving the cluster computations still need a suitable principal model.

Here is the verification adapting C13 §10. The first-digit inertia matrix and splitting in §7 depend on e,f and only on nondegeneracy of g. Thus the three special elliptic projectors are integral and self-adjoint as before, though the polarizations now have multipliers mᵢ with product D₀. For a prime q≠3,p the polarization kernel is identified with the one on C by gluing; the normalized inertia on C is trivial, as we made the common twist giving E. Both nontrivial inertia factors on P therefore have multiplier a power of p, since λ is a unit at q. Their primitive eigenvectors reduce to e±f of norm +1. As p≡1 mod 3 both are majority elliptic curves. The fixed elliptic factor is then minority by the specialized Lie ranks. This proves §7's congruence without any principalization outside three. In addition π itself is 1 mod 3 because E[3] is rational over k, so the twisting unit ξ in §7 is exactly 1.

For each q≠3,p the entire q-part of the kernel on P is on that one fixed elliptic curve. It is cyclic as an Eisenstein module at q. The Frobenius on it is both bar π by specialization and π by gluing with C. Hence q^v_q(D₀) divides the integer (π−bar π)/λ. At q=p one must work on the generic fibre instead, as in C13 §10. Over a totally ramified cubic extension all three special elliptics are ordinary because p is split, and the inertia on the étale quotient of generic p-torsion is the descent action on special p-torsion. The connected part is the dual étale part for the dual abelian variety twisted by the cyclotomic character, by connected-étale duality for ordinary good reduction. The mod-p cyclotomic character remains nontrivial on inertia over the cubic field since p−1≥6. Thus in comparing simple constituents with E one must compare étale with étale, or multiplicative with multiplicative. On the rotating parts neither can match because of the nontrivial residual inertia scalars. On the fixed factor the two deck eigenvalues are reversed by the minority identification, so again there is no match. This excludes p from D₀ by the generic gluing. The same ordinary argument works with nonprincipal special polarizations, since the dual elliptic factors can be identified by their intrinsic principal polarizations. Combining the primes with the divisibility by 3ᵇ from §7 proves (IX).

At an inert q of odd determinant valuation the three eigenspaces split integrally on every stable lattice by the three spectral projectors, since q≠p,3. Restriction to a prime-to-three extension retains the inertia image at at least one place over p, because at least one local degree is prime to three. In a stable lattice the three norm valuations have parities (0,0,1) in the order two rotating directions and one fixed direction. Changing a lattice on each line shifts its valuation by an even integer, and a common rational scaling shifts all three together, which cannot give three zero valuations. This concerns the fixed underlying polarization up to scaling.

**If ε_f=+1**, the inertia eigenvalue at 1 is simple and the other two coincide. Indeed the two nonzero first-digit eigenvalues have product +1 and belong to {1,−1}. Their common eigenspace cannot be semisimple for I. Otherwise (I−1)/(ξ−1) would be an integral idempotent whose reduction on e,f is invertible but not the identity, contradicting idempotence. Thus the second eigenspace has a nontrivial Jordan block, yielding a toric part of rank two. The fixed Eisenstein line belongs to the elliptic abelian quotient, whose deck type is majority since the toric part consumes one of each Lie character. The same 2-by-2 inverse in §7 gives ν≡1 mod λ^(2b), now for a sixth root of unity, so ν=1, without the bound (IX). At each q≠3,p the prime-to-three polarization kernel is again cyclic as an Eisenstein module locally at q. Indeed I−1 is invertible over the lattice on the nonfixed rational generalized eigenspace, and that eigenspace splits integrally by the relatively prime factors X−1 and (X−ξ)² at q. The kernel with trivial inertia is thus entirely on the fixed line. The argument at inert primes using three different spectral projectors is not applicable in this case.

## 15. Checks, scope and next tests

The exact resultant calculation is in third.py and third.txt. The generic specialization giving three distinct roots has R=2, S=4, ζ=3 mod 13 and discriminant 7. The independent finite script phase_check.py tests the substitutions (I)–(IV), (VI)–(VIII), exchange of the V-coordinates and shifts by ζ in the two parameters, over eleven split prime fields. It covered 28,458 plus-sign and 27,108 minus-sign parameter pairs, including 1,050 and 804 passing the three respective cubic conditions. See phase-check.txt. These are algebra checks only.

None of the restrictions here proves a general exclusion of unequal λ-lengths or a new unconditional theorem of rational solubility. The main remaining arithmetic questions are the low-genus curves of coordinate degrees at least two and the rational points on the explicit covers. For the minus cover the identities of §13 constrain all three Wronskian differentials even at higher degree. In the inert case the short positive norm still needs a way to obtain an appropriate small-field Picard model or a direct Kummer calculation. The opposite sign obstruction in §14 rules out the simple rescaling strategy in the stated odd determinant case.

## 16. Excluding degree two in s on the minus cover

**Proposition.** In §13 the degree of s is at least three. In fact this uses only that Zᵢ³=(s−ζⁱ)³−D for a common nonzero meromorphic D and three nonzero meromorphic Zᵢ. All curves and maps below are over C.

Suppose the smooth base B has genus g≤1 and deg(s)=2. Put z=(Z₀:Z₁:Z₂) and introduce two smooth cubics on this plane,

    P=Σ ζⁱ Zᵢ³,   Q=Σ ζ^(2i) Zᵢ³.

For the literal triple of functions these equal 9s and −9s². In particular s=−Q/P, so z is nonconstant. The cubics meet transversely in the nine points (1:ζᵃ:ζᵇ). No two Zᵢ are proportional since their difference of cubes has zeros above s=0 of order one or two.

### The line case

If the image of z is a line, let l=(l₀,l₁,l₂) be linear coordinates on it in a rational parameter t. Writing Zᵢ=f lᵢ, we get a necessary cube root on B,

    f³=−9 Q(l)/P(l)².

At a common point of the cubics the tangent line to either cubic passes through one of the two other points in the orbit under

    σ:(zᵢ)↦(ζⁱ zᵢ).

This follows by taking the derivative of the equations, and the three points of such an orbit are linearly independent. If the line contains two of the nine points they must belong to one such orbit, because otherwise a pair of coordinates would be proportional. After multiplying coordinates by cube roots it is then the line spanned by (1,1,1) and (1,ζ,ζ²). Thus Zᵢ=a+bζⁱ, and comparison gives a²b=−s², ab²=s, whence Zᵢ³=(s−ζⁱ)³ and D=0.

If the line has no common point, both P and Q have at least two distinct zeros on it. Indeed the flexes of a diagonal smooth cubic have a coordinate zero by its Hessian, and each flex tangent is a proportionality between two coordinates. The four or more zeros now force ramification of index three in the cube-root extension, giving genus at least two. If there is just one common point then there is no tangency there, and the common point still contributes to ramification. To have at most three ramification points P and Q must both have double roots elsewhere. Normalize the line as (1,1+v,1+tv), where it passes through (1,1,1) at v=0 and t is a constant. The discriminants of P/v and Q/v vanish simultaneously only if

    1+ζ(4t+4t³−6t²)+ζ²t⁴=1+ζ²(4t+4t³−6t²)+ζt⁴=0.

This requires 4t+4t³−6t²=t⁴=1, impossible by the four fourth roots. The line case is excluded.

### Two small plane degrees

The plane curve z is birational to B. Otherwise the map to the normalization of its image has degree two because s factors through it. On that normalization s has degree one. The ratios Zᵢ/Zⱼ belong to the smaller field, as do Zᵢ³ by the cubic differences. Thus the Zᵢ themselves belong to it since a quadratic extension cannot be required to adjoin a cube root. This would contradict §13's degree-one argument.

Consider the plane map γ represented by the three coordinates of the cross product z×dz, using the literal functions. It is the map of tangent lines to the image of z. By the Wronskian estimate of §13 its three sections lie in

    Ω¹_B(2(s)∞).

Indeed at a pole of order m the bound on each is −ceil(4m/3)≥−2m, and elsewhere the differentials are regular. Removing any common zeros gives

    deg γ*O(1) ≤ 2g+2.

It is nonconstant and nondegenerate. A constant tangent would force z into one line, and if all tangents passed through one point the ratio of two coordinates with that point as common zero would have zero differential. The latter assertion follows after taking that point as a coordinate vertex. The tangent relation recovers z from γ by the same cross product construction, since γ·z=γ·dz=0 implies dγ·z=0. For this reverse construction take the three sections of γ*O(1). Their cross product with the differentials is a triple of sections of Ω¹_B⊗γ*O(2), as changes of local trivialization cancel the derivative of the scalar. Thus the plane degree d of z satisfies

    2≤d≤2 deg γ*O(1)+2g−2 ≤ 6g+2.

At a preimage of a grid point let n=min(ord P,ord Q) in a regular local lift of z. Transversality makes this the multiplicity of the corresponding branch of the plane curve. The sum of all n is 3d−2 since the reduced pencil gives s. At any zero or pole of s of order e, necessarily e=1 or 2, one has n≡e mod 3 by the formulas for P and Q when a common scalar is removed. Thus such points all map to the grid and have n≥e. At the other grid preimages n≡0 mod 3. In total the excesses n−e (putting e=0 elsewhere) sum to 3(d−2).

### The conic case

For genus zero we must have d=2. The image is a nonsingular conic, and the preceding count gives four distinct grid points, two over zero and two over infinity. At p over zero the conic is tangent to Q and hence its tangent passes through σ⁻¹p. At a point over infinity the tangent passes through σp. Neither other point on such a tangent can belong to the conic.

Among four grid points two belong to the same orbit, say A and B=σA. Thus A must be over zero and B over infinity. Their tangents meet at C=σ²A. After multiplying coordinates by cube roots take A=(1,1,1), and use A,B,C as coordinate vectors. The conic is then xy=k z² with k nonzero. Every grid point off the three vertices has Fourier coordinates (x,y,z) of the same nonzero absolute value. Indeed the three sums computing these coordinates each involve two equal and one distinct cube root. Hence |k|=1. The tangent at another selected point must contain one of the cyclic permutations of its coordinates, since σ acts by that permutation. Substitution in yX+xY−2k zZ=0 gives either x²+(1−2k)yz=0 or y²+(1−2k)xz=0. This requires |1−2k|=1 and hence k=1. But then x=t z, y=z/t with |t|=1, and constancy of the absolute values of x+yζⁱ+zζ^(2i) gives t²+2/t=0 by Fourier inversion. This is impossible.

### The elliptic case

For g=1 a birational plane image has d≥3. Each point of multiplicity m contributes at least m(m−1)/2 to the genus drop, by the first blow-up. In particular the drop is at least the sum of n(n−1)/2 over the individual branches. Each excess 3j in n=e+3j contributes at least 3j. The genus formula gives

    (d−1)(d−2)/2−1 ≥ 3(d−2).

For 3≤d≤8 only d=8 is possible. The total available genus drop is then 20, with a required minimum 18. Thus all six excesses of size three must be on separate branches with n=3 and e=0. Putting two on one branch, or putting one at n≥4, costs at least three extra. Two of these branches cannot meet at the same grid point, since the combined multiplicity would cost at least nine more. Nor can any three of the six grid points be collinear, by Bézout.

Equality in the degree bound forces deg γ*O(1)=4. At each of the six triple branches, the section obtained by pairing γ with the corresponding grid point p has divisor 4P on B, where P is the preimage on this branch. To check the order take a normalized local lift z=p+a t³+O(t⁴) with a independent of p. The cross product z×z' has order two; pairing it with p gives order at least six since the term a×a vanishes. After removing the common factor this gives order at least four, as asserted.

We finish by checking the configuration of these six sections in the plane of sections defining γ. On the elliptic curve choose an origin for which L=γ*O(1)=O(4·0), possible by divisibility over C. The sixteen possible sections of divisor 4P, up to scalar, correspond to P∈B[4]. For each T∈B[2] the involution P↦T−P gives a double cover of a projective line. Its degree-two line bundle squared is L, since a fibre at a fixed point is twice that point. Take the induced linear involution on H⁰(L) with three-dimensional fixed space, the pullbacks of quadratics on the quotient. Its other eigenspace is a line. This follows also by descent of invariant sections, as the action is taken on the pullback bundle. These four linear involutions commute. Their projective actions commute, and a scalar in conjugating one linear lift to itself must be 1 by the unequal eigenvalue multiplicities. Their one-dimensional negative eigenspaces are distinct since the projective actions on the embedding by L are distinct. They therefore give four simultaneous coordinate axes.

The four sections with 2P=T are in the corresponding coordinate hyperplane, each having all other coordinates nonzero. Indeed vanishing on another coordinate would make its divisor invariant by the other involution, impossible for a single point with 2P=T. These four sections form one orbit under sign changes of the three nonzero coordinates modulo common sign. Products of two of our involutions give the translations by B[2] acting transitively on them. In particular no three in this orbit are collinear, and the join of any two contains a coordinate vertex.

The projective plane of sections defining γ contains our six sections. It cannot be a coordinate hyperplane, since each such hyperplane contains only four of the sixteen. Hence it contains at most two from each orbit. It contains at least one coordinate vertex since some orbit contributes a pair. It cannot contain two vertices, since its intersections with both coordinate hyperplanes through them would then consist of their joining line, carrying none of the sixteen sections. This would leave room for only four. Thus it contains exactly one vertex. The orbit in the hyperplane opposite this vertex contributes at most one section, since a pair would force a second vertex. The other three orbits contribute zero or two each, as negating the distinguished coordinate preserves the plane and exchanges the members of each pair. Hence all six come from these three paired orbits, and this sign change induces a fixed-point-free permutation of the six by a projective involution.

This is impossible for the six grid points. In the grid (1:ζᵃ:ζᵇ), the rows, columns and constant-difference diagonals are lines. To avoid three collinear points, our six omit exactly one point in each line of each of these three families. The omitted three are consequently b=c−a, since any permutation of F₃ is affine and the differences must also be distinct. Scale to c=0. For completeness involution.py checks all 15 pairings of the remaining six grid points, imposing that a 3-by-3 matrix sends each point to its partner projectively. Each of the 15 homogeneous systems has rank nine already modulo 7 with ζ=2, and hence over C, since its coefficients are Eisenstein integers. The log also checks 13 and 31. The sections of divisor 4P above really have these plane coordinates, since they are obtained by pairing with p in the three independent coordinates of γ. This contradiction completes the proof.

## 17. Mutual residues and improved height bounds

Retain the Q-principalized minus-sign hypotheses of §11 with b=2, and write t=P/Q as there. In this case

    max(|P|,Q) ≥ 3760,

and if X has local points at the tame ramification primes, then

    max(|P|,Q) ≥ 169297.

The latter improvement uses [C20, determinant.md, (1)](../C20/determinant.md) as an additional input. With the notation of §14, that local criterion improves (IX) for ε_f=−1 to

    4p=u²+3^(2b+3) D₀² v²,      v≠0,

since in §14 the distinguished π is already that of the Fermat elliptic with rational three-torsion over k. Its coefficient (π−bar π)/λ is divisible by 3^(b+1) by the local criterion and independently by D₀, which is prime to three. The improvement of the exponent here does not require a principalization, whereas its use for the rational parameter does.

By §10 the conductor of the plane of cubic additive characters has at least two distinct prime factors, all away from three. Each divides P+Q by §11. At each such prime p the decomposition group projects onto a line in the abelianization. Indeed in H₃ the centralizer of a noncentral element projects onto just the span of that element. Tame Frobenius centralizes inertia in this group since p≡1 mod 3.

If only two primes p and q occur, choose a nonzero character in the plane trivial on inertia at p. This character is unramified outside q, hence it cuts out the unique cyclic cubic field of conductor q, by Kronecker–Weber. More explicitly any order-three character on q-power units factors through the units modulo q, since q≠3. Thus its vanishing at Frobenius at p means that p is a cube modulo q. By interchanging p and q we see that they must be mutual cubic residues.

For the first bound the smallest admissible primes under (V) through 123 are 61,67,73,103. The least mutually cubic product is 73·103=7519. No larger prime can improve the product since 7519/61<124. Any product of at least three distinct primes is larger too. For the second bound the first admissible primes through 619 are 547,577,619 by the improved formula, and the least mutually cubic product is 547·619=338593. The calculation with D₀ omitted is a necessary test even for D₀>1. Again a larger prime or three distinct primes cannot improve this bound. Now 0<|P+Q|≤2 max(|P|,Q), proving the assertions. These are necessary conditions only. In particular the prime pairs attaining the numerical minima have not been shown to arise from a cubic surface.

The small integer enumerations and the checks for the descent in §5 are in norm.py and norm.txt. C05 has also checked the §9 projection signs and constants independently.

## 18. A central character obstruction at two ramification primes

The local-soluble lower bound in §17 improves again to

    max(|P|,Q) ≥ 649414.

The new input is the full nonabelian line field. Here is the field-theoretic statement separately. Let N/Q be H₃-Galois with exponent three, abelianization the compositum of the cyclic cubic fields K_p and K_q of two distinct prime conductors p,q≡1 mod 3. Assume that 3 splits completely in both cubic fields, there is no ramification in N away from 3,p,q, and at p,q the decomposition groups in N equal the order-three inertia groups. The H₃ setting of §17 with exactly two tame ramification primes has these properties. In fact both characters vanish locally at three by §10. The centralizer of noncentral inertia in H₃ is generated by that inertia and the center. A nontrivial central element in the decomposition group is impossible by paper/inertiadefinite.tex, Proposition inertiadefinite:pair, applied at the split primes p,q. Central-only inertia elsewhere away from three is excluded by the same proposition. The split-sign assertion for any prime with line inertia was checked in §7.

For each l=p,q choose the least g_l>1 which is not a cube mod l. Let L_l be the additive cubic logarithm modulo l, normalized to take value 1 on g_l. Write L₉ for the corresponding logarithm on units modulo nine with L₉(2)=1. Let

    ε_p=Norm_{Q(ζ_p)/K_p}(1−ζ_p),       σ_p: ζ_p ↦ ζ_p^(g_p).

Thus ε_p is an algebraic integer of norm p. Fix any prime Q of K_p over q. By §17 the residue field is F_q. Define

    A(p,q)=Σ_{i=0}² i · L_q(σ_p^(−i) ε_p mod Q)     in F₃.

This is independent of Q since the sum of the three unweighted logarithms is L_q(p)=0. Then a necessary condition is

    e L₉(p)= A(p,q),       e L₉(q)= −A(q,p)      for one e in F₃.       (X)

To prove this write a,b for the Galois characters of the cyclotomic quotients K_p,K_q normalized by g_p,g_q. In the Galois group of N choose lifts U,V of the respective coordinate vectors, and let Z=[U,V]=UVU⁻¹V⁻¹. Write group elements U^a V^b Z^c. On the subgroup over K_p and separately over K_q the coordinate c is an additive character, with the same values on their common center. Conjugating the first subgroup by U adds b to c, and conjugating the second by V subtracts a. None of this asserts that c is additive on the full group.

Apply global reciprocity on K_p to the character c and the principal idèle ε_p. Use the convention in which a local uniformizer maps to arithmetic Frobenius. The prime over p splits in N/K_p by the decomposition-group hypothesis. At every other prime outside q,3 the element is a unit and the character unramified. At the three places above 3 the full decomposition groups in N/Q lie in the center, so c has the same local values on Q₃ units at all of them. These values equal e L₉ for some e, since cubing on 1+3Z₃ has image 1+9Z₃. Their sum on ε_p is e L₉(p).

At Q over q the restriction of c to units is a multiple of b since inertia is cyclic and b is nonzero there. On the units at σ_p^i Q the multiple increases by i, by the conjugation formula. Under the local identification with Q_q the character b on units is −L_q, by cyclotomic reciprocity. Thus the contributions over q sum to −A(p,q), since the initial multiple times L_q(p) is zero. Reciprocity gives the first equation of (X). The second follows by the same calculation with K_q. The coefficient e is unchanged because c is the same on the center. The sign of the weighted sum reverses by the second conjugation formula.

Here are all mutual pairs with product at most 1298827 satisfying the improved prime-shape test in §17, with D₀ omitted.

|p|q|A(p,q)|A(q,p)|possible e|
|--:|--:|--:|--:|:--|
|547|619|2|2|none|
|577|619|1|1|none|
|577|757|2|2|none|
|547|1303|1|1|none|
|967|1009|0|2|none|
|577|2251|0|0|0,1,2|

For an exact check, central.py enumerates all such pairs until reaching the first one which passes. To evaluate A form the three conjugate cyclotomic products ε_i=σ_p^(−i) ε_p in the ring Z[x]/(x^p−1). For any invariant expression its value at a primitive root is the constant coefficient minus the coefficient of x. Compute the first two symmetric functions and the cyclic sum Σ ε_i² ε_{i+1} in this way, with indices modulo three. The norm is p. These data recover the three values modulo q up to cyclic permutation, since reversing the cyclic sum changes it by the Vandermonde determinant up to sign. If residues repeat, all three logs are equal by L_q(p)=0 and A=0. The separate script central_check.py verifies each entry via Euler's criterion applied to ε₁ ε₂² in the three-dimensional period algebra over F_q, using multiplication by exact counts of residues in cubic cosets. See central.txt and central-check.txt. Without the strengthening from local solubility, the first mutual pair (73,103) passes (X) but forces e=2 for these conventions.

The new bound follows since any three distinct allowed primes have product at least 547·577·619, and 577·2251=1298827. As before this is only a necessary test. In particular the last pair need not be realized geometrically.

## 19. Transferring the local minus-sign vanishing through the fourfold

**Extension.** In §14 suppose ε_f=ε_g=−1 and allow arbitrary inert valuations in D₀. Use the auxiliary fourfold argument of [C13, sextic.md, §§1–5](../C13/sextic.md) if no suitable principalization of the threefold over k is available. Then α vanishes at three for all b≥2, and for b=2 so does β. In particular the two-prime field restrictions of §§17–18 apply at b=2 independently of the principalization. The height assertion still requires the additional hypotheses on the rational parameter. This section does **not** transfer all of (VI).

First, D₀≡1 in this case. For example the scaled residual unit norms of the mixed plane are the negatives of the two scaled definite norms by the discriminant anti-isometry at each distinct length. The products agree. Equivalently the determinant of the orthogonal sum of the definite and mixed lattices has square-class residue −1 after dividing off the norms of the uniformizers, whereas e has norm −1. Thus the construction of C13, sextic.md §1 appends a majority elliptic axis of norm +1. The four labels of that construction can be normalized as x,y,0,1, and the projective sign on their first condition is a double transposition as in §10. The fourfold is an auxiliary model over k. The sign is used on the original descended threefold only.

Here are the inputs to transfer from that note. The off-diagonal and diagonal digit equalities in its §2 hold because the threefold plane still has zero first block. With the additional vanishing of the long column we get exactly the three class equations of §7, with [t₄−t₃]=B for the original cube labels tᵢ. The proof of its §3 only requires the fixed-point-free projective involution on the four labels and the extra elliptic axis, so applies literally. The four original labels are therefore all congruent to 1 modulo λ⁴. Its §4 identifies the entire first Kummer image locally, including over extensions, and gives the triple-cluster exclusion of §10. On differences of points integral in the normalization by a minimum pair valuation, its §5 identifies the second letters projected to the original threefold up to unramified characters and linear functions of the first letters. In this transfer the first letters of the extra axis are zero. These facts are valid for the scalar normalization with E[3] rational. The first-digit identities make the local four-label coefficient have class −2B as in §9. By §14 both α and β are locally multiples of [ζ].

### The close orientation x≡0, y≡1

If α is nonzero locally the argument at the start of §8 places us in this orientation with both depths ≥6 and B=0. In fact if α=0 and the same orientation occurs, all four cross classes are equal to B, and [x−1],[y] are unramified by the positive depths, multiples of three, of x,y−1. Thus B=0 by invariance, and both depths are ≥6 here too, since a unit exactly three deep relative to ±1 is not a cube over k₃. We exclude both cases at once.

Use the [3]-Kummer class of the adapted long generator D as in §8. If α≠0 remove β locally by changing g to g+cλf there. Its first letter is then τg. When α=0 allow the first letter τg+β' e with β' a multiple of [ζ]. In either case the g second letter is θ modulo multiples of [ζ] in cochain coordinates, since the gg diagonal agrees with that of E through λ⁴. When the e term is present this comparison of the projected letter is still valid: the first-digit image has no g coordinate and any change of the top lift adds a linear function of the top terms only.

Use **two** poles in the test at infinity of §8, solving u(1−u)=t³ with t=λ,−λ and taking T=1/u. Both u have depth three with opposite leading coefficients, so a, the difference of the elliptic first letters [1−u], is nonzero unramified. The four-label comparison gives top ag and g bottom −h modulo unramified characters. This follows by the same cluster-sum calculation as in §8. For α=0 the e bottom is unramified as well. To see this, within either close pair all label classes are then zero. The arguments ξ in paper/scalarkummer.tex, (scalarkummer:coord), have depth at most −3 for the internal pair, so V(ξ) agrees with its value at infinity to depth at least four. Here V(X)=(1−ζX)/(1−ζ²X). All linear-factor characters vanish on inertia. The internal terms therefore have zero variation on inertia, and the external terms agree there within each cluster by §8. Since e is a difference inside each of these clusters, the assertion follows.

For the fourfold transfer, [t₄−t₃]=B=0, so v(t₄−t₃)≥6 and the affine normalization with these two labels has minimum pair valuation. Put δ=(t₄−t₃)/t₃. Transfer each pole as in C13, sextic.md §4, so u'/u agrees with one to depth at least three. The four original first entries on differences are unchanged and the fifth is unramified. For g the aggregate within-pair computation is unchanged on inertia even if the pair label class is nonzero: use the reversal identity in §8, since all differences of the first entries vanish on inertia. Across the two pairs the linear-factor and label characters vanish on inertia, and the arguments ξ change relatively to depth ≥1 and have depth −1. The determinant of V thus gives changes of depth ≥3 in the V-values, zero as characters on inertia. The same argument inside a pair applies for e when α=0. Finally for the extra fifth label use compatible cube roots

    ξᵢ³=(1+δT')/(1+δbᵢ),      bᵢ=x,y,0,1.

They may be chosen over the maximal unramified extension with both ξᵢ−ζ and ξᵢ−ζ² of valuation one. For an exact depth-three perturbation of 1 this follows by solving the residual equation z³−z=c≠0 after writing ξ=1+λz, otherwise take the closest root. Varying i changes the argument to depth ≥4 and hence V to depth ≥3. The common terms vanish on projection, using reversal for the opposite order. A linear change of lift on the direct sum affects the second terms only by unramified characters.

As in §8, pair the actual long generator against this test. The possible e first character pairs trivially with the unramified e second character. The two identities from the elliptic and threefold pairings thus still force θ∪a=0, impossible. This proves the exclusion and in particular α=0 locally.

### Transfer of the long second digit when b=2

With α=0 we may read β modulo the unramified line from the anti-invariant part of V_e in (VIII) even on the fourfold. Here are details to avoid assuming a λ³ comparison. The first-kernel point g is the signed sum of the four branch points with coefficients (1,−1,1,−1). The [3]-Kummer of this point is obtained by multiplying the [3]-Kummer of D by λ. Its first letter is zero and its e bottom is a nonzero constant times β, up to an e coboundary, which is a multiple of the invariant B by the first matrix. Apply the integral second-letter transfer to differences of sections approaching the branch divisors in this sum. They can be chosen on both equations at the same normalized parameter, since the extra factor is a cube for integral parameters. Local constancy identifies the resulting classes with those of the branch divisors. The extra first characters are zero. In the four-label model the same [3]-Kummer evaluation gives the e bottom V_e up to a nonzero constant and the same possible invariant coboundary, since the first digit kills g. Thus their anti-invariant parts agree up to scale modulo the unramified line.

In this calculation one may always use (VIII) at the convenient phases, by the first-digit change-of-lift rule. If x−1=y and x−y=1 the parametrization degenerates. The calculation of the e bottom still follows by local continuity from nearby pairs with the same classes. For example keep y fixed and move x by arbitrarily small nonzero amounts, taking the local cube roots r,s tending to 1. The branch evaluation of this finite Kummer class is locally constant: the [3]-division scheme of a section of a smooth abelian family is finite étale, and the nearby fibres give the same Galois set with its torsor structure by Hensel lifting over a finite splitting field. The same observation applies to the first kernel and its pairing. The expressions J in (VIII) at these phases have no pole.

Apply the depth estimates of §10. Every case except possibly v(y)=−4 with s³−1 a unit gives V_e of depth ≥2 in the anti-invariant component. In particular β, a multiple of [ζ], vanishes there. Those estimates used only the second digit. The remaining case used Θ in §10, so we replace it next.

### A second-letter test at the distant gap four

Suppose v(y)=−4, s³=x−y integral, s³−1 a unit, and β≠0. Let F_A=(1,−1,0,0), F_B=(0,0,1,−1), so g=F_A+F_B. Take

    t₊=−1+λ+λ²,     t₋=−1−λ+λ².

Both t(t−1) are cubes, being −1 modulo λ⁴. On the elliptic curve z³=t(t−1) let the point difference give letters (a,h) on (1,−1). Here a=[t₊/t₋] is anti-invariant and hence is in the span of [ζ] and the unramified line. In particular [ζ]∪a=0. Form the two point differences on the Picard equation by taking

    row B:  T=t,           row A:  T=y+s³t.

In both cases the external factors after scalar normalization give a cube, as they agree relatively with their constant values to depth ≥4. Indeed the two external factors have class B each, canceled by the coefficient. The internal difference scale is a cube in both rows. The tops are a F_B and −a F_A, respectively. Both rows are integral after normalization by the minimum pair valuation, so the fourfold transfer applies. We claim that row B minus row A has first letter ag, second g entry h, and second e entry

    [1+(s³−1)(t₊−t₋)/(3λy)]                              (XI)

up to unramified characters and multiples of a in both second entries. The class in (XI) has exact unit depth two.

Here is the verification in the four-label model. All second-coordinate computations in the rest of this paragraph are modulo unramified characters and multiples of a. In either row the internal cochains are the elliptic ones with the indicated ordering, by taking the internal roots scaled by 1 or s. Terms with two external indices have no variation. Indeed their ξ and b have depths at most −4/3 and change relatively to depth ≥3 because the linear factors change relatively to depth at least five. Consequently V changes relatively to depth >5, the ratio of its cube roots can be chosen one to depth >3, and the U factors in scalarkummer:cochains agree relatively to depth ≥3. So the defining roots of unity coincide. The same argument works for a deeper internal gap.

For an external index i and internal index j choose the compatible closest roots

    ξ³=(T−tᵢ)/(tⱼ−tᵢ),     ξ≡1 mod λ²,

where in this paragraph tᵢ denotes the normalized labels x,y,0,1. Such choices for both j can be made by fixing each external root at one parameter and choosing compatible roots of the cross differences. The cochain Dᵢⱼ is the character of V(ξ). The difference between the two evaluations on t₊ and t₋ equals the class

    [1+(T₊−T₋)/(3λ(tⱼ−tᵢ))]       modulo the unramified line.

Indeed the difference of the ξ values is (T₊−T₋)/(3(tⱼ−tᵢ)) up to a relative error of depth ≥1 by subtracting cubes near 1, and the logarithmic derivative of V at 1 is 1/λ. The change has depth ≥2 in V, so a relative error of depth one in the increment suffices. The reversed cochain contributes the negative of this character modulo multiples of a by the reversal identity of §8, as aᵢ−lᵢⱼ=0 for the external index. The quadratic cross terms sum to zero on an external index since the two internal first characters have fixed sum, and are constant for an internal index.

The common cross value for the four pairs in row B is therefore the class of 1−(t₊−t₋)/(3λy), and in row A the class of 1+s³(t₊−t₋)/(3λy). Each external coordinate gets minus twice this value and each internal coordinate gets twice this value. Thus these contributions lie on e with opposite signs in the two rows, giving (XI) on subtraction. The internal elliptic entries give h on g after subtracting, with no e contribution. Choices of lifts or reversal identities on the internal elliptic pair can only add multiples of a. This proves the claim.

Finally the elliptic Kummer pairing gives τ∪h−θ∪a=0. On the threefold the adapted D has top τg+β' e with β' a nonzero multiple of [ζ] and g bottom θ modulo multiples of [ζ]. Pair against the transferred difference of rows. The g terms cancel by the elliptic identity, and the top-to-top ambiguity is zero since [ζ]∪a=0. The bottom-to-top pairing on e is nonzero. Thus β' must pair trivially with (XI), impossible by the perfect pairing of unit grades one and two. This proves β=0 without using the diagonal third digit on the fourfold.
