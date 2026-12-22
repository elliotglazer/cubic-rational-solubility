# Removing odd inert valuations when the residual binary plane is anisotropic

This extends result.md §§1–5 in the full H₃ case over Q, positive scalar and lengths (2,2). All conclusions retain the hypotheses and auxiliary theorems of the draft. In this note assume B is the binary Gram matrix of result.md §1 and D=det B≡1 mod 3. The point of the construction is to allow **any** inert valuations subject to this single residue condition. The construction at the other residue is distinguished below.

## 1. A fourfold auxiliary model

Use the quotient P of the threefold making its polarization perfect only at 3, with degree D². Let m be the product of all inert primes with odd valuation in D, so m≡1 mod 3. If m=1 use result.md §3 directly. Otherwise append one copy of the common majority scalar elliptic curve E, with polarization m times the principal one. Over K=Q(ζ) principalize P×E away from three as follows. At split primes take one whole deck side. At inert primes reduce each elementary cyclic discriminant by the middle powers as in result.md §3, leaving one residue line per odd exponent. The parity of the number of such lines is now even. The positive action on all these lines is the same scalar, by transport of the P discriminant from the original definite pair and the choice of E. Hence one can use any Hermitian Lagrangian over the residue quadratic extension. At primes dividing m there are exactly two such lines, one from P and one from E, since the starting P discriminant has at most two elementary summands. A Hermitian Lagrangian intersects each nonsingular line trivially. The quotient A therefore has E as a primitive subvariety of induced degree m. This argument also treats the inert prime two.

The principally polarized A is geometrically indecomposable. A transitive deck permutation of three factors would give a nonzero fixed vector. All factors therefore inherit the action. By partition:minority, the two geometric deck factors P and E have no Homs between them and are both simple in that category. Thus a decomposition would split precisely the E factor, contrary to its induced degree. At three all the identifications respect the actual polarizations and Tate lattices, and Kummer conditions, including after any common scalar twist. In particular A in the local computation has an orthogonal direct sum P⊕E at every three-power precision.

The geometric recognition argument of notes/h3-branch-neighbor.md applies: a principally polarized indecomposable fourfold with unimodular Eisenstein action of signature (3,1) is a cyclic triple Jacobian with six simple branch labels of equal exponent. For clarity the period argument uses uniqueness of the Hermitian lattice, by Meyer on the underlying indefinite rank-eight form, a hyperbolic splitting by the surjective integral trace, and the definite rank-two unimodular complement. For that complement the real covolume is 3/4, so an open ball of squared radius two has volume 2π²>16·3/4 and supplies a vector of integral norm one by Minkowski. The domain of negative lines is connected of dimension three. The six-label family has dimension three and finite fibres by Torelli and finite automorphism groups, so is dense in the corresponding irreducible moduli space. More explicitly, with a fixed identification of the lattice, the inverse image of the closed Torelli locus on the ball is analytic. It contains an open subset by the dimension and finite-fibre argument, hence is the whole ball. This is the family in [Moonen, §3.4 and Table 1, no. 10](https://arxiv.org/pdf/1006.3400#page=11). The closed Torelli locus in the interior consists of Jacobians of compact-type stable curves by [Landesman, Theorem 4.1](https://people.math.harvard.edu/~landesman/assets/properness-of-compact-type.pdf). Indecomposability forces the curve to be smooth, since every end of a nontrivial stable tree has positive genus. Torelli lifts the order-three action to the curve, since an extra sign is excluded by odd order. Riemann–Hurwitz gives six labels and the signature forces equal exponents. These are the geometric ingredients in the recognition, independent of the arithmetic comparison.

The first kernel is W={x∈F₃⁶:Σxᵢ=0}/⟨(1,…,1)⟩, with the branch divisors giving the coordinate differences, by the same function argument as picardrestriction. Its norm form is **minus** the dot product: permutations act isometrically by the six-label family, making all pair differences have the same norm, and the local two-branch disk gives a principally polarized majority elliptic summand of norm one exactly as in picardrestriction:first. Polarizing the differences determines the whole form. Projective permutation faithfulness follows since the fifteen unoriented differences are distinct projective lines. The first action is trivial over K. Hence the labels are individually ordered over K by Torelli, and the only descent ambiguity for the Jacobian is a deck twist as in scalarassembly. Normalize an equation with a finite coefficient.

The middle axis e has norm −1, so is a partition into three pairs: a representative has exactly two entries each of 1,−1,0. Its orthogonal complement has as orthonormal basis the three within-pair differences. In this space the only lines of norm one are the individual basis lines. As m≡1 the extra E line must be one of them. Put this pair at 0,∞. Label the remaining pairs by t₁,t₂ and t₃,t₄, scaling to t₃=1. The equation is

    w³=c T ∏_{i=1}^4(T−tᵢ).

With the infinite coordinate set to zero, W is the sum-zero hyperplane on the five finite labels. The E line is represented by (1,1,1,1,−1) and the P projection is the sum-zero projection on just the four original coordinates. Thus the first E evaluation on a difference of points is [T/T_*] up to a unit; use the relation among all five characters. The evaluation on a single point gives [T] by taking the reference at T near t₃=1.

## 2. The digit equations recover the original four labels

The argument of scalarkummer:cochains holds also for n=5. In fact the projection along constants exists since 3∤5, the single relation of the linear factors is unchanged, and the genus is four. Its first digit on W in the five finite coordinates has entries

    (N x)_i=−[c]x_i−Σ_{j≠i}[tᵢ−tⱼ](x_i−xⱼ),       t₅=0.

The extra E line is an eigenline. Comparing its first four entries gives [t₁]=[t₂]=[t₃]=[t₄]=0. The common scalar digit is thus −[c]. This proves in particular that at any local point on any local coefficient twist the value [T] belongs to the first scalar Kummer condition 𝒟(c). A local coefficient may be chosen freely in the positive field, since all identifications commute with the common twist.

Set lᵢⱼ=[tᵢ−tⱼ] for 1≤i<j≤4. The equal diagonal and zero cross terms on the original two plane directions give

    l₁₂=l₃₄=l₁₃+l₂₄=l₁₄+l₂₃=:R.

Indeed the cross entry gives equality of the two sums, and the diagonal corrections are 2l₁₂+R and 2l₃₄+R. Normalize the four labels by subtracting t₃ and dividing by t₄−t₃, giving x,y,0,1. Then [x−y]=0 and [x]+[y−1]=[x−1]+[y]=−R. The resulting four-label Picard coefficient is c(t₄−t₃)^4 up to cubes. Its compressed coefficient is [c]+4R−R=[c]. In particular the first digits on P agree literally with the four-label model. The transported involution acts on this P first condition as in result.md §§2–3, irrespective of whether the auxiliary equation descends to Q. Thus the conjugate class relations of §3 also hold here; in particular R is invariant and the two movement characters and the nonzero opposition are the same as there.

## 3. All four labels lie in one small disk at three

In this section work over K₃=Q₃(ζ), with integral valuation v(λ)=1. The tᵢ are nonzero cubes, so valuations belong to 3Z and, after division by a power of λ of that valuation, the units are ±1 modulo λ⁴. Use the extra E evaluation of §2 with an arbitrary T and c=(T∏(T−tᵢ))⁻¹. If v(c)≠0 modulo 3 the scalar condition has one valuation generator [c] and unit grades exactly j≡−v(c) mod 3, 0<j<3. This is the small-disk calculation of scalarcluster. For a unit coefficient all evaluations are units modulo cubes, by taking valuations in the elliptic equation.

Here is one additional constraint from the sign. **No three of the tᵢ can form a cluster deeper by at least four than their distances to both the fourth label and zero.** More precisely, let a be one of the three labels and d the minimum of v(a),v(a−t₄), with labels renamed for this assertion. Suppose v(a−tᵢ)≥d+4 for all three. Take T_* with v(T_*−a)=d+2. Make a finite extension H of K₃, Galois over Q₃, containing the constants to trivialize the initial Picard coefficient and the value of T_*∏(T_*−tᵢ) modulo cubes. We may take it of three-power degree over K₃ and enlarge it by a further totally ramified cubic and its conjugates. Put e=v_H(λ)>2. For this test we use the original descended P with no twist, writing the auxiliary equation with coefficient one over H. For any principal unit 1+z of depth at least e+1 put

    T=a+(T_*−a)(1+z).

Relative variation of each inner factor is 1+z modulo depth >3e, and all exterior factors agree to depth >3e. Hence the point lifts and the difference of first evaluations on P is precisely the projected triple incidence vector times [1+z]. Its image under a lift of the sign has the distinct triple incidence vector obtained by the double transposition. Their inner product is nonzero: the two triples meet twice and the sum of each is zero in F₃. The depth-(e+1) unit space contains two classes pairing nontrivially, since complementary grades j,3e−j with 3∤j can both be taken there (take e a multiple of three and j=e+1). Apply the sign to one of the rows, using its bijection on this unit space. This contradicts the local Lagrangian property on the actual P. The argument requires no sign action on the auxiliary fourfold.

Order the four valuations a₁≤a₂≤a₃≤a₄, temporarily independent of the pair names. If a₂<a₃ take T of valuation a₂+1. Then v(c)≡0 as exactly two labels are deeper. This contradicts the nonunit [T] in the scalar condition. Hence a₂=a₃=a.

If a₁<a, take T of valuation a−1. There are three deeper labels. Hence v(c)≡1 and the only possible unit grade in 𝒟(c) is two. But [c]+[T] is a unit class whose first grade is, up to sign, the sum of the leading residues of the labels of valuation a, divided by the leading unit of T. Indeed the factors from the lower singleton and from labels of valuation >a contribute no first grade, and the higher powers of T cancel modulo cubes. Therefore the residues at a sum to zero. If a₄=a this makes all three equal, so these three have gaps ≥a+4 and are forbidden by the sign argument. If a₄>a the two residues at a are opposite. The difference between them then has class [2], nonzero at grade two. All differences involving the lower or the upper singleton are unramified classes, and their own difference is a cube since the valuation gap is at least six. This contradicts the four equalities of §2: if the opposite middle labels form one pair its paired difference is the singleton difference, and otherwise exactly one of the cross sums contains [2]. The case of a single upper singleton follows by T↦1/T, which preserves the cube labels, both pair axes and the extra elliptic axis.

All four valuations now agree. Rescale by a cube so they are zero. If the signs split as three and one, the three equal residues violate the sign argument. In a two and two split take T=t_i(1+λ). Then v(c)≡1 and [T] has grade one, again impossible. Thus all tᵢ have the same valuation and the same residue after uniform scaling. In fact all are units congruent to 1 modulo λ⁴ since t₃=1.

## 4. Exact transport of the first local Kummer space

Choose a label a and a difference d of minimum valuation among the four differences in the sense of the minimum over all six unordered pairs. Set T=a+d t and δ=d/a, so v(δ)≥4. The extra factor after extracting the cube a is 1+δt. Let bᵢ=(tᵢ−a)/d, four integral labels. The local equation is

    w³=c′ (1+δt) ∏(t−bᵢ).

Compare with the genuine Picard equation obtained by omitting 1+δt. The threefold P projection of the first evaluations is unchanged on integral t because the extra factor is a cube. For any finite extension H of the base put e=v_H(λ). If t has negative depth −k with k>3e, the Picard evaluations on differences from infinity are all zero since [1−bᵢ/t]=0. For 0<k≤3e put u=1/t, B(u)=∏(1−bᵢu). The Picard cube condition is that c′B(u)/u be a cube. Solve

    (1+δ/u′) B(u′)/u′ = B(u)/u

for u′=u(1+h). Equivalently (1+h)² B(u)=(1+h+δ/u)B(u(1+h)), with unit derivative in h at zero modulo the maximal ideal. Thus h has depth ≥4e−k. This gives an actual point on the fourfold model with the same projected classes, since the changes in 1−bᵢu have depth ≥4e. There is a zero reference on A for every coefficient: use a point sufficiently close to T=0 in the original coordinate, obtained by the simple-root equation. All four original factors have cube classes zero there, since each tᵢ is a cube. Thus all Picard point rows relative to infinity occur on P. Over every finite H the argument is the same, hence passes to norms of closed points. The rational point at infinity on the Picard curve lets these norms generate the first Kummer image. By equality of dimensions the first local conditions on P and the Picard model are identical. The proof holds after every finite base extension and every local twist, so it applies to both original tangent and auxiliary choices. At nonsplit sites the transported sign on P can be used on this exact first space as in result.md §5.

## 5. The second letters needed by the comparison

Here we work at the original split-sign places K₃ or its unramified quadratic extension, and use depth v(λ)=1. The following observation is sufficient: **for differences of points with integral t the second cochains in the two models agree modulo linear combinations of the first entries and unramified characters.** Here the comparison is on the P projection only.

To check this use scalarkummer:coord for n=5 on A and n=4 on the Picard curve. For the first four labels the internal Dᵢⱼ can use identical normalized roots, since the common scaling d cancels in both ratios. The characters aᵢ and lᵢⱼ are all translated by [d]. In the sum of the quadratic terms this adds [d] times the sum of all four aᵢ, and constants, hence has no effect on projected differences. The fifth label is 0 in T, with a₅=0 since T=a(1+δt) is a cube. Also lᵢ₅=0.

Write V(X)=(1−ζX)/(1−ζ²X), X(t)=(1+δt)^{1/3}, choosing the closest root to one. Then D₅ᵢ is the character of V(X(t)/X(bᵢ)). The choices are compatible by fixing the fifth root and its denominator roots first. All X are one to depth at least two. For any two such units X,Y,

    V(XY)V(1)/(V(X)V(Y)) ≡ 1 modulo depth 3.

Indeed after forming the difference from one the cross-multiplied numerator is, up to sign, (ζ−ζ²)(X−1)(Y−1)(XY−1), and the denominator has depth four. Hence modulo unramified characters the variation of D₅ᵢ on two sections is independent of i and dies on projection. Reversal uses the character Dᵢ₅+D₅ᵢ+aᵢa₅ on the twice-punctured base, as in quartic.md §4. Its geometric part is a linear function of aᵢ,a₅, and the constant cancels. This proves the observation. On the actual P projection the choice of lift of an adapted basis adds only a linear function of the first entries. For integral t the fifth first coordinate on differences is zero.

Here are the places where the observation is used.

* The short isolated gap exclusion of result.md §4 is unchanged. Those endpoint lifts are integral in the normalization by the minimum distance. Their first differences on P are zero, and an unramified error cannot cancel the nonzero invariant second grade producing the contradiction there.
* In scalarkummer:isolated the points in the first pair disk are integral in that same normalization. The second g coordinate was needed only modulo the scalar space and the unramified line. Linear functions of the first coordinates are scalar, exactly as in that proof.
* In middletwins:ramified all the displayed points and reference points are integral in the normalized four-label coordinate. The extra terms vanish on I′ because the first characters of the differences and unramified characters vanish there. This includes the points used for the last axis. The proof only needs depth at least six on each close pair, not equality of those two depths, as in result.md.
* In scalarkummer:unram the two pair directions use integral points. Their first differences are unramified. Thus on I′ the restricted equality is literal; in the distant case the extra middle entry also vanishes on inertia, as needed there. The only use of a pole for the second comparison is the third direction in the close case, treated next.

In the close case the normalized labels are x,y,0,1 with y and x−1 of depth at least three. The normalization here is by a minimum distance, so d can be taken to be the difference t₄−t₃. Locally R=0 by the class calculation of result.md §3 since [x]+[y−1]=0. In particular d is a cube and v(δ)≥6. For the remaining direction of scalarkummer:twin use **two** poles of depth three, in the sense v(u)=3 for u=1/t. The scalar coefficient is a unit by the unramified movement condition. The solutions u of the equation in that lemma with z of depth one have arbitrary nonzero leading coefficients. Choose two whose difference gives the required nonzero unramified first character (the residues 1 and −1 already have distinct traces in residue degrees one and two). The calculation of the direction in that lemma uses only the classes on I′ and applies to the difference of these two poles: within either pair V agrees with its limiting value to depth at least three, and across the pairs changing the first index within its pair changes V to depth at least three. This gives the stated support on I′ for either pole.

Transfer each pole by §4. Now u′/u agrees with one to depth at least three. On inertia all four finite factor characters are unchanged and the fifth is zero since 1+δt′ is one to depth three. For internal Dᵢⱼ on I′ the normalized characters are zero. The arguments of V have depth at most −1 and their relative change has depth at least one, so V changes to depth at least three by the fractional-linear determinant. For the fifth label use ξᵢ³=(1+δt′)/(1+δbᵢ). Over the maximal unramified extension choose its root near one. The three denominators obtained by multiplying the argument by powers of ζ have the two required depths one: for an exact depth-three difference from one this follows by the three-factor identity, and otherwise use the closest root. Changing i changes the argument relatively to depth at least four because v(δ)≥6. Thus the V values for different i agree relatively to depth at least three. Their common character dies on projection. Again reversal adds only linear functions of first entries. These entries on differences, including the fifth, vanish on I′. This proves the same remaining-direction assertion for P.

No second-letter point calculation occurs in scalarkummer:independent or scalarkummer:ramified beyond the shared first spaces, scalar digits and actual marked lift. All the new pole calculations were only for the proof of the discrepancy statements. The actual old comparisons continue to come from the given fivefold.

## 6. Incorporation and scope

Apply the substitutions from result.md §§2–5 to the four normalized labels of §2 here. In particular the triple exclusion of result.md §2 now applies on the exact first Kummer conditions of §4, including the auxiliary tests over higher extensions. Use the local second-letter transfers of §5 above wherever second coordinates of point evaluations were invoked. The global and local Kummer problem throughout remains on the original threefold P with its polarization prime to three. No finiteness hypothesis for A, no arithmetic lift on A and no extra twist is involved. The preliminary arithmetic graph, choices of donors, fourth tests and final fivefold comparison then use the same argument of scalarassembly and result.md as for the original (2,2) case. In particular the literal unramified cochains, old scalar data and geometric frame identifications are for the actual factors of the original fivefold; §4 only replaces a local Kummer space, and §5 supplies the required local evaluation lifts.

The scope is the full H₃ over Q, positive scalar, lengths (2,2), D≡1 mod 3 case including odd inert valuations, always subject to the original Brauer–Manin and stated three-primary finiteness hypotheses. The next section explains the remaining determinant issue.

## 7. What changes when D≡−1

The same auxiliary construction of §1 exists. But the extra E has norm −1, so is now a sum of two pair differences in e^⊥. Here is an explicit first-digit system for this case. Reorder so the extra elliptic line is E=(1,1,−1,−1,0,0), the middle e=(1,−1,1,−1,0,0), and E labels are (a,b),(1,d),(0,∞). The actual P plane has basis f=(1,−1,−1,1,0,0) and g the last pair difference. It is split. In five finite coordinates g=(1,1,1,1,−1).

Write A=[a], B=[b], D′=[d] and

    p=[a−1], q=[a−d], r=[b−1], s=[b−d], x=[a−b], y=[1−d].

Write t for the correction to the coefficient [c] in the common scalar class [c]+t. Then

    A=0,       B=D′=t=:H,       r=q,       s=−q,
    p=−q−H,    x+y=−q.

To verify, apply the same five-label Laplacian L=Σ lᵢⱼ(eᵢ−eⱼ)(eᵢ−eⱼ)ᵗ. The eigenline equation LE=tE gives

    A=t+p+q,    B=t+r+s,    0=t+p+r,    D′=t+q+s.

Its fifth equation follows by summation. The g diagonal in the scalar compression gives A+B+D′=2t, hence t=−(p+q+r+s). The f,g cross entry gives A−B+D′=0, so q=r. These relations give the first five displayed conclusions. The f diagonal gives x+y+p+s+2t=t and hence x+y=−q. The two movement entries relative to f,g are proportional to x−y and H respectively, by taking the cross terms with e. The opposition is proportional to the trace of L−tI, namely t+q. Thus H and x−y are anti-invariant in cube classes and ρ is proportional to −[a−1]. The latter is nonzero globally over Q(ζ) by the nine-flex Fermat calculation since a is a cube. The new system is not a direct instance of §2.

There is also a local test for every T away from the labels,

    [(T−a)(T−b)/((T−1)(T−d))] ∈ 𝒟(cH),
    [c]=−[T(T−a)(T−b)(T−1)(T−d)],

where cH means the sum of coefficient classes. This is the extra E projection, now using the reference at infinity. In particular if a disk isolates exactly three of the six branch labels, they must have one label from each E pair. Indeed choose the coordinate with infinity in the complement, and make a finite extension of the local field with ramification divisible by three so that the separating edge has an interior integral depth not divisible by three. Scale the coordinate if necessary by a constant in the original field. For T in the corresponding annulus the scalar coefficient has valuation zero modulo three: the three inner factors contribute three times the chosen depth, and all constants from the original field have valuation divisible by three. The E value has valuation the chosen depth times the sum of the three E weights, modulo three. The same formula after a coordinate change follows by cancelling the common Möbius denominator since the weights sum to zero, and the constant contributes a multiple of three. Thus the sum must vanish. With weights 1,1,−1,−1,0,0 precisely one of each must occur.

The split plane obstructs directly importing the previous donor and rank arguments. In particular there are now isotropic directions entirely in the plane. The arguments of §§3–5 do not assert a complete comparison here. In particular the determinant condition D≡1 cannot simply be inferred from even lengths at λ.

## 8. Reduction at three and the ν-extension

There is one more use of a curve, beyond the first and second Kummer spaces, that must be justified in §6. The potentially good reduction argument of scalardonors:compact applies to the actual sextic cover. The two labels 0,∞ lie outside the disk of the other four by §3. A separating edge cutting the six labels three against three would therefore cut off three of those four inside this disk. That is excluded by result.md §2, applied to the exact first Kummer comparison of §4. All six labels have exponent one and the only forbidden size in the compactness criterion is three. Thus A and hence P have potentially good reduction, as required. One need not infer potential good reduction from a first-kernel match.

The D≡1 extension also applies in the ν-case of result.md §§6–9 under the same remaining hypotheses there. In constructing A over K take the common definite character on K, including the sign ν on the auxiliary E. Work on ordered labels over Kk₀. The positive ν lift acts on the kernel as +1 on e and −1 on all three pair axes, so it induces the projective permutation (12)(34)(56). In particular after placing the last pair at 0,∞ the transformation on the base has the form T↦a/T, interchanging also the labels in each remaining pair. The ratio t₁/t₂ is thus fixed by ν. If the opposition vanished, t₁/t₂ and (t₁−t₂)/t₂ would both be cubes in Kk₀, by §2. Both descend as cubes to K by the degree. This contradicts the nine-flex Fermat calculation there. This also gives an alternative proof of nonvanishing in §2 when ν is absent.

At the two places over three the local ordering fields are K₃ and both have the transported sign of §§3–5. The two normalized four-label configurations are related by the inversion and internal permutations just described. All individual tᵢ are cubes and all relative ratios are one to depth four by §3. Under inversion a difference tᵢ−tⱼ is multiplied by −1/(tᵢtⱼ) up to a common factor. Thus all the normalized valuations of differences are the same at the two places, and the normalized classes correspond exactly. In particular the same pair axis is isolated when one occurs and the close or distant designation agrees. The common f of result.md §6 still works. The rank-two averaging at the two places concerns the actual signed threefold and scalar lifts, so does not require equality of the auxiliary four-label equations. All other uses of the positive-field Picard model in that argument were addressed above.

## 9. Two further necessary equations from the auxiliary elliptic line

Here take the situation of §§1–2 with m≡1 and m>1. Only the proper auxiliary A and its extra E line are used. In particular the calculation also applies to unequal lengths when the norm of E is one and the other plane axes form an anisotropic plane with the scalar compression of §2. Use the positive field and set the coefficient c=1 by a simultaneous auxiliary twist. The E curve is then z³=u(u−1). The following computation uses the λ-division method of C28/result.md §§2–4, now for the **extra** E line in the six-label cover.

There are choices of aᵢ³=tᵢ such that, writing V(r)=(1−ζr)/(1−ζ²r), φ(r)=[V(r)], Z=[ζ], we have

    Σ_{j≠i} φ(aⱼ/aᵢ)=0        for each i,                          (9.1)
    [∏_{i<j}(aᵢ²+aᵢaⱼ+aⱼ²)]=0.                                   (9.2)

All four roots in (9.1) and (9.2) are the same choices. The assertions are in the base field modulo cubes.

**Division.** Take z³=T, v=w/z. This is a connected unramified cubic cover π of the sextic curve because the divisor of T is three times the nonzero first-kernel class g=P₀−P∞. The upper curve is v³=∏(z³−aᵢ³), with covering transformation h:(z,v)↦(ζz,ζ²v) and σ multiplying v by ζ. Use

    B_j=∏ᵢ(z−ζ^j aᵢ),       A=B₀, B=B₁, C=B_{−1},
    F=B/C,                  H=1+v/B+ζv²/(BA).

As h*F/F=(v/B)³ and h*H/H=B/v, κ=FH³ is a function on the sextic curve. Write Q_{ji} for the points over ζ^j aᵢ and D′=Σ_{j,i}jQ_{ji}, using j=−1,0,1. Then div κ=3D with π*D=D′+div H. The λ-multiple of D is ±g: the pullback is killed by λ, and ker π* is generated by g by the covering eigenfunction argument. It cannot be zero, since the coefficients of D′ on each triple are nonconstant modulo three. A pullback of first-kernel branch classes would have constant coefficients on every triple up to a principal divisor, and a function supported on the upper branch set is a σ-eigenfunction, so principal relations add only a constant modulo three. For the reference at infinity use π*P∞∼π*P₀ by the function z.

Changing each aᵢ by ζ shifts this class by a preimage of the pullback of ±(P_{tᵢ}−P₀), exactly as in C28 §2: the term 3Q at one member is the fibre of the z-map, equivalent to π*P₀. These changes span the pullback of the first kernel. Hence the roots can be chosen so that D lies literally on E[3], since the remaining ambiguity is g itself. The curve E has rational three-torsion for coefficient one.

**First evaluation.** The λ-Kummer of D has no P component. Its evaluations by (T−tᵢ)/(T−tₖ) are therefore zero. Equivalently evaluate (z−aᵢ)/(z−aₖ) on π*D and hence D′, since its divisor is divisible by three. This gives equality of the four rows Σⱼφ(aⱼ/aᵢ). Their total is Z by V(1)=−ζ and V(s)V(1/s)=ζ². Since 4≡1, each is Z, which gives (9.1).

**Diagonal evaluation.** Use regularized values as in C28 §4 to compute the multiplication-by-three Kummer self-pairing κ(D). It must equal the elliptic value −[λ] in these conventions because E has polarization multiplier m≡1 and the norm of each unit acting on the primitive direction is 1 modulo three. The poles of D occur at the four finite aᵢ³, with order one. Indeed on the three branches of the unramified cover H has orders −1,−2,0 at indices 0,1,−1 respectively, by the three terms in its definition. At index zero the H³ factor contributes no regularized class, so the total pole contribution is Σᵢⱼφ(aⱼ/aᵢ)=Z.

Put

    L=B/C+A/B+C/A−3ζ,        L*=C/B+B/A+A/C−3ζ²,
    Q=ABC,      N=LQ,        N*=L*Q,        u=z³.

These are rational functions of u. At a zero of H the product of the other two σ-translates equals 3(1−ζ/F), and L=F H σ*H σ²*H. Thus κ/L³=F/(27(F−ζ)³)=−1/(27L*) there, the last equality by the cubic with roots B/C,A/B,C/A. For a generic configuration N has four simple roots, none at the poles, zero or infinity. For instance ∏(z−aᵢ)=z⁴+1 gives simple roots and distinct label cubes. Hence the zero contribution is the class of Res(N,Q)/Res(N,N*), with both second arguments of degree four. At u=aᵢ³ one has A=0 and N=BC², giving [Res(N,Q)]=Z. Therefore [κ(D)]=−[Res(N,N*)].

For the second resultant write

    A=z⁴+d z³+c₂ z²+b z+a,    X=a+d u,    Y=u+b.
    N=3(−λ X³+(1−ζ)uY³+3ζ c₂uXY),
    N*=3(λ X³+(1−ζ²)uY³+3ζ² c₂uXY).

In particular N+N*=9uY G with G=Y²−c₂X. On G=0 one has N=−3λ(Y³/c₂³)J for J=Y³−c₂³u. The polynomial identity

    Res(G,J)=−c₂³∏_{i<j}(aᵢ²+aᵢaⱼ+aⱼ²)

is checked in sextic-resultant.py by reducing J modulo the monic quadratic and expanding in the four formal variables. Explicitly, for G=u²+eu+f and J≡hu+j, the left side is f h²−e h j+j². The comparison has 640 monomials of degree 18, with zero difference. Substituting also N(0), N(−b), and Res(G,Y)=−c₂(a−bd) gives

    Res(N,N*)=9⁴ (−3λ)⁴ a³(a−bd)⁶ ∏_{i<j}(aᵢ²+aᵢaⱼ+aⱼ²).

The factor 9⁴ has class [λ], whereas −3λ is a cube. Thus comparison with the elliptic value proves (9.2). Dropping 9⁴ would give a spurious obstruction. As in C28 §4, specialize along a generic formal deformation of the aᵢ. The branch divisor class D′ and its preimage up to the g line extend by finite étaleness of the torsion on the smooth family. Adding g to D does not affect this self-value: it is multiplication by a unit 1+cλ on the direction and its norm is 1 modulo three. The regularized Kummer self-pairing specializes on the étale nine-torsion. The simplified answer has no zero or pole when the label cubes are distinct and nonzero. Thus the necessary equations apply also to the exceptional resultant presentations.

## 10. A stronger small-disk bound

Under the equal-length assumptions of §§1–3 the minimum depth r of the six differences tᵢ−tⱼ is at least six. For the proof it suffices that the sign acts as in §2, the opposition is invariant and the movement entries anti-invariant. In particular the stronger bound does not enter the earlier comparison.

By §3, r≥4. If r=4 or 5, the first-digit identities force the two actual residue clusters to be precisely 12 and 34 after scaling to minimum distance. Indeed three original labels cannot form a proper smaller cluster by result.md §2 applied through §4. The residue field has three elements. In a 2+1+1 or crossed 2+2 configuration one of l₁₂,l₃₄ is at minimum and one cross sum has both entries at minimum. This would give r≡2r mod 3. Thus R has valuation 2r modulo three and is locally nontrivial. All cross differences have the same valuation r.

Choose cube roots Aᵢ≡1 modulo λ², possible by logarithms since tᵢ≡1 mod λ⁴, and set aᵢ=ζ^{uᵢ} Aᵢ as required in §9. Define Fᵢⱼ=φ(Aⱼ/Aᵢ)−Z, a skew array, fᵢ=ΣⱼFᵢⱼ, and let L be the weighted Laplacian with edge entries lᵢⱼ. Writing P(a) for the class in (9.2), direct cyclic permutation of the factors Aᵢ−ζ^l Aⱼ gives

    f+Lu=0,           P(a)=P(A)+uᵗLu−uᵗf.

For clarity on one pair the change of Fᵢⱼ is (uᵢ−uⱼ)lᵢⱼ. The change of the pair factor in P is (uᵢ+uⱼ)Z+(uᵢ−uⱼ)²lᵢⱼ−(uᵢ−uⱼ)Fᵢⱼ. The first terms sum to zero since each index occurs three times. The valuation of f is zero in each entry because the two factors of V on the chosen roots have equal depth one. The valuation of L has off-diagonal movement entries zero, since these are anti-invariant. Its only nonzero part is therefore the e diagonal, since R has nonzero valuation and the compression on the two pair axes is zero. Thus u is orthogonal to e. By the full compression uᵗLu=0 even before taking valuations. It follows also that uᵗf=0. Consequently P(A)=0.

If r=4 this is impossible. Indeed modulo cubes

    P(A) = Σ_{i<j} [1+(Aᵢ−Aⱼ)²/(3AᵢAⱼ)],

since the factors 3AᵢAⱼ cancel. Each cross pair contributes the same nonzero leading residue at depth two, and both internal pairs contribute zero at that grade. The four residues cannot sum to zero. If r=5, use f instead. For Aⱼ/Aᵢ=1+δ the relative variation of V from V(1) starts with a nonzero constant of depth −1 times δ, by its determinant and the two factors of depth one. Since v(Aⱼ−Aᵢ)=v(tⱼ−tᵢ)−2, each nonzero leading entry Fᵢⱼ has grade two on the cross pairs and strictly greater depth on the other pairs. The two leading cross entries in each row agree, so f has a nonzero second grade. But Lu is in the e direction with anti-invariant character by u⊥e and the movement sign. An anti-invariant unit cannot have a first nonzero term at grade two. This contradicts the first identity. The bound follows.
