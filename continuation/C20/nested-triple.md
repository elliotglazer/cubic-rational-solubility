# C20. Two-sign comparison for a nested triple at three

This is a separate application of [C23/nu.md](../C23/nu.md) §§1–10. The hypotheses include the manuscript’s normprimes:product and three-primary finiteness for the elliptic and threefold factors used in that argument. There is **no additional Schinzel assumption**. The result is conditional on those inputs and the cited two-sign terminal argument.

## 1. Scope

Use the cyclic quartic data, independent movements and geometric hypotheses of positive-nu.md §1. Write k₁=Q(z) for the real quadratic label field and F=k₁(Y,ζ). Assume

* 3 splits in k₁, v₃(w)=2h−1>0, and m=|v₃(s)| satisfies m≥h+2.
* The movement is unramified at all finite ordered places away from three.

Then X(Q) is nonempty under the stated inputs. A coupled witness at a tame place instead permits [rotation-general.md](rotation-general.md) with the stronger prime-value assumption. The borderline m=h+1 needs different index data, as explained in §7.

As in [wild-triple.md](wild-triple.md), at either completion of k₁ above three the labels after affine normalization are rational over Q₃. In the order x,y,0,1 they satisfy

    v(x)=v(y)=n=6(m−h),         v(x−y)=n+6h,

where v(λ)=1 and λ²=−3. All the differences are cubes, the movement vanishes and the central action is unramified. Here n≥12. The two independent global signs over k₁ are χ and ν=χκ as in positive-nu.md §2. At these completions ν=χ, both nontrivial, since the quadratic ordering extension with character κ splits. We use the middle e and two named plane coordinates f₁,f₂. Over the splitting field the evaluations are

    e=(T−x)(T−y)/(T(T−1)),      f₁=(T−x)/(T−y),       f₂=T/(T−1).

The alternating local duality on these three cube-class coordinates is the Hilbert form with diagonal coefficients proportional to (1,−1,−1), from the orthogonal vectors (1,1,−1,−1),(1,−1,0,0),(0,0,1,−1) and their respective squares. In particular the vector w₀=e+f₂ is isotropic. Write C additively for the class of the common coefficient in the equations

    Z³=C u(u−1),         W³=C T(T−1)(T−x)(T−y),

using the same letter for a multiplicative representative. Thus C=1 as a representative means the zero class.

## 2. An exact first-space identity

Let H be any finite extension of Q₃(ζ), and write V for its cube-class space, S for the scalar first image. The full mixed first condition is

    L_H = f₁ S  ⊕  w₀ C^⊥  ⊕  e⟨C⟩.                         (1)

Here orthogonality uses the Hilbert pairing on V. To see the first summand, use integral scalar u in the disk T=y+(x−y)u. Both external factors have fixed cube classes because the relative changes have depth ≥6. The gap is a cube. The f₁ evaluation is [u]−[C], and the e evaluation is constant in this disk by the product condition. Differences and the branch torsion therefore give f₁ S purely. Integral u suffice: replacing a nonintegral u by 1/u preserves the scalar equation up to a cube and negates [u]. A reference approaching 1 has zero [u] and branch torsion supplies C. The mixed plane torsion rows and middle torsion give the individual coordinate multiples of C, since the first digit over the ordered field is scalar when the movement vanishes.

For any finite extension and any nonbranch point of the mixed curve,

    [e]−[f₂] = [(1−x/T)(1−y/T)] = −[C]−[T−1].

For v(T)≤3 the first expression on the right is zero, and for v(T)>3 the second is −[C]. Norms of these evaluations generate the full image by moving divisors off the branch labels. This proves that the difference always belongs to ⟨C⟩. Consequently w₀ C^⊥ annihilates the full local image and belongs to it by local self-duality. The three indicated summands are independent and have total dimension 3 dim(V)/2, proving (1). This argument includes curves with nontrivial unramified center.

## 3. Two nonsplit completions

Let D be the unramified cubic over Q₃ and H=D(ζ). Put f=[D:Q₃]=3. In this paragraph write σ for the involution of H/D. Both the scalar A coordinate and all mixed B coordinates have character χ. In cube classes this means taking σ-positive parts. The full positive space V⁺ has basis the valuation and all f grade-two unit directions. It is isotropic since the Hilbert pairing is anti-invariant. The unramified central character over Q₃(ζ) dies over H, so both scalar choices below have the zero marked comparison there and downstairs by restriction and averaging.

For coefficient one the scalar S⁺ has dimension f−1. Here is a direct verification. The unramified line and [ζ] belong to S, by the small-disk and critical-residue calculation of wild-isolated.md §2. Both are σ negative. For each residue a outside F₃, choose u close to its Teichmüller lift and solve the scalar equation with the ordinate the Teichmüller lift of the cube root of a(a−1). This is possible by the nonzero derivative. For a=t³ the grade-two coordinate of [u] is

    t(t−1)/(2t³−1).

Indeed cubing the lift of t minus 1 gives the correction 3t(t−1) to the Teichmüller difference, as in wild.md (2). Twice the displayed expression is Z−Z³ for Z=1/(t+1) in the residue field. The images span the trace-zero space of dimension f−1: the map Z↦Z−Z³ has kernel F₃, and all Z outside F₃ occur. These classes come from D. Together the dimensions exhaust the full scalar dimension f+1.

For coefficient 9 use the class [λ] since λ⁴=9. The scalar image equals V⁺. Indeed the valuation comes from torsion and the grade-two directions from the small solutions u(u−1)=λ²z³ with z any unramified unit, by subtracting references closer to zero as in positive-pair.md §2.1. These classes are σ positive and span the required dimension.

Now (1) and the isotropy of V⁺ give the following dimensions. In each row the invariant first kernels over D are zero on both graded modules.

| coefficient | scalar A | mixed B | pure middle E₀ | projection Π |
|---|---:|---:|---:|---|
| 1 | f−1 | 2f | 0 | f₁ S⁺ ⊕ f₂ V⁺ |
| 9 | f+1 | 2f+3 | 1 | f₁ V⁺ ⊕ f₂ V⁺ |

In particular at each place the projected plane contains both copies of the scalar first condition, and the pure plane lies inside these copies. In the first row the only pure plane is f₁ S⁺. In the second row its additional f₂ coordinate is ⟨C⟩. The adjusted index contributions together, subtracting half and three halves the local degrees to account for the archimedean places, are (f,f+3).

At a split-sign copy K=Q₃(ζ) instead take C=−2. The actual marked lift is wild-triple.md §§1–3, with no need to suppose the center trivial. Both inclusions of plane conditions follow from (1) and ⟨C⟩⊂S⊂C^⊥. The old invariant is zero because the only possible central character is unramified and C is a unit.

## 4. Working field and indices

Take k/k₁ totally imaginary of degree eight. Over the first place of three prescribe the two cubic completions D of §3 with their indicated coefficients and one split K. At the other place take four copies of K with the same split prescription, allowing the affine exchange of the pairs. Away from three use the full ordering algebra at each original place twice. At good and unramified places take coefficient one. For a triple cluster take a nontrivial unramified coefficient as in positive-c4.md §3. The movement there is zero by tame.md §4. The scalar and mixed first spaces are then unramified, and the unramified marking comparison and the vanishing of the old sum apply as there. At places with unramified nonzero movement the normalized reduction is good, by the same lemma. Thus throughout the original set the projected plane contains both scalar coordinates and the pure plane is contained in them.

The field is realized disjointly by approximation as in positive-nu.md §5. Include adequate class-group controls and the usual one extra both-positive prime for the initial scalar. The dimension difference from global kernels is (0,−1), and all split contributions cancel archimedean terms as usual. Add one good prime with χ negative, ν positive, pure on the lines and scalar valuation one. It contributes (−1,−1): after the unramified quadratic restriction, ramification gives all the direct scalar lines, of which only the mixed middle survives. The invariant first kernels have dimensions 1 and 2. Hence

    (d_E,d_P)=(0,−1)+(3,6)+(−1,−1)=(2,4).

Include at least eight further fresh both-positive places splitting the lines, with scalar valuation one. They contribute direct lines and zero index. They furnish private coordinates in the graph below. The assumed independent signs and full movement give the initial scalar by exactly the ordinary Poitou–Tate prescription of positive-nu.md §5. The old sums of middlestart:Brauer vanish place by place, since the only possible nontrivial central unramified contribution has a unit scalar and all other places are unramified or split on the lines.

## 5. Selection of the two independent relaxed images

Use U for the sum of local ν spaces and V for the sum of local χ spaces. Denote their dimensions by N and m₀. Let D⊂U now denote the entire scalar local condition, R=⟨α,β⟩ the two entries of r and L⊂V⊕U² the mixed B condition. Write Π for its plane projection, Ξ for the pure plane, E₀ for the pure middle, T for the middle projection and G for the middle projection with plane in D². Use e₀=dim E₀, g=dim G/E₀ and a=dim Π/D². The local calculations give

    Ξ⊂D²⊂Π,       dim L=e₀+2 dim D+a,       dim T=e₀+g+a.

The last identity follows since T/G≅Π/D² by Ξ⊂D². All matrix planes Sr, including I and J, occur purely since r=0 at every potentially exceptional local site. The torsion middle τ belongs to E₀.

Let Hν,Hχ be the recorded relaxed images. By the indices,

    dim Hν=N−dim D+2,           dim Hχ=m₀−e₀−a.

Use C23/nu.md §1 to select Hν=R⊕W for any complement W to D. This gives A_E=R, B_E=0. We arrange the following ordinary middle data. Choose two independent b₁,b₂ in E₀, each supported nontrivially at a separate private place. Let B₀=⟨τ,b₁,b₂⟩, of dimension three by the remaining private coordinates. Choose three independent additive vectors μ_i in T^⊥, each supported on its own pair of the remaining six private places, with nonzero local values at both. These values are on the common scalar line, the annihilator of the local middle line T. Every μ_i kills B₀. Choose a lift Ĝ⊂G of G/E₀. We require

    Hχ∩T=Ĝ+B₀,           Hχ+T=⋂ ker μ_i.

For this, lift a complement to T in the common kernel of the three μ_i and adjoin Ĝ+B₀. The dimension is m₀−3−(e₀+g+a)+g+3=m₀−e₀−a. Realize this image containing τ by the other independent selection of C23/nu.md §1, retaining the two opposite images and their injectivity.

Every mixed first B row then has its middle in G. Because Ξ⊂D² its plane lies in D² and hence is a matrix multiple of r. All those planes are pure, so the only permitted middles are B₀. The opposite first space contains the three pure middle rows μ_i, and these exhaust it by d_P=4. Explicitly,

    B_P=⟨t_e,(0,Jr),(0,Sr) for S∈Sym₂,(b₁,0),(b₂,0)⟩,
    A_P=⟨(μ_i,0):1≤i≤3⟩.

Pure last-plane discrepancies vanish by D²⊂Π. Any remaining middle test annihilates E₀. Its space has dimension dim(Hχ^⊥∩E₀^⊥)=a+3 by the index. In addition to the three pure tests there can therefore be extra tests. These are addressed explicitly in §6.

## 6. Local and terminal checks

For any middle test its additive μ annihilates E₀ locally and Hχ globally. Since Ĝ⊂Hχ this forces it to annihilate G in the local sum, hence separately on each component. A plane partner may therefore be chosen in the scalar-dual plane. Indeed prescribe its value on Π by negating the middle pairing, well defined modulo E₀. This functional kills D² by the definition of G and extends to all of U². It gives the stated partner and kills every global matrix plane. Thus each test is a sum of a pure-plane test and a test with b=0 in the notation of C23/nu.md §6. This argument also applies to the auxiliary graph switches after directly eliminating their scalar conditions. The additional a tests are precisely of the latter type.

For a symmetric matrix S, put Δ_S=−rᵗSr/2 as a pointwise quadratic primitive. Its coefficient is trivial since r has character ν. Denote the old actual scalar second letters by Y_v. Use the local trials

    (λΔ_S, Sr+λ(SY_v+w_v)),

with w_v in the local scalar-dual plane, as in middlemore:local. Over the two signs, wherever r=0 we have Δ_S=0 and Y_v scalar-dual Kummer. Take w_v=−SY_v. This includes the center at three, whose possibly nonzero marked lower letters introduce no constraint on this symmetric trial. At fresh direct places one can equally take w_v=0 by the direct scalar comparison. At all other places the movement, the scalar and the mixed comparison are unramified with good reduction. There the uncorrected trials are Kummer with unramified representatives. Averaging descends the corrections as cosets wherever signed representatives differ by coboundaries. Their pairing against each B_P first plane vanishes by local scalar duality. Thus the symmetric rows are in the primary radical, and a common shift of Y_v by r at a split site is harmless since the entire matrix plane is pure.

For the two equations of C23/nu.md (10), extend the symmetric trial and its separate scalar plane one further letter. The plane discrepancy divided by λ² gives a local solution for d_S by the graph formula of middlemore.tex:207–217. Equivalently use zero over the signs wherever r=0 and an unramified solution where r≠0. For the remaining equation the product with the mark vanishes locally in cohomology. Indeed on the sign cover at r=0 both tops and the symmetric middle vanish. At r≠0 one may use the unramified d_S modulo the scalar conditions, whose changes have zero pairing with Jr. Prescribe zero modulo the scalar conditions at every private direct site. The local plane cosets globalize since B_E=0, and the two equations follow by degree-two injection. Independence of the fourth test from the higher choices is middlemore.tex:226–244: the two additional w_v terms cancel because the first letters of the two plane differences coincide. There is no extra compatibility imposed by a pivot.

For clarity on the use of the full symmetric terminal statement, the following details verify its hypotheses.

* The three μ_i are prescribed on disjoint pairs of recorded split sites. Their actual global extensions may also be nonzero at the auxiliary graph switches. All such extra sites are direct over the signs with r=0. The local additive middle condition is the same scalar line as the odd one there, since opposition is zero. Consequently a cup of any two such tests has zero local invariant. The additional supports present no problem for C23/nu.md (11): choose the L_i locally scalar Kummer as in that argument, possible since r=0 at all their nonzero sites and B_E=0. Each corrected second middle is on the direct local line there, hence annihilated by μ_i. This is the same verification as in positive-triple.md §5. The nonzero site on a recorded pair used for the scaling in C23/nu.md §10 is still private.
* The preliminary and terminal choices of C23/nu.md §§3–5 use χ positive and ν negative with pure line involutions. The plane cohomology is zero there, and the ordinary middle transfer retains the displayed first groups. The old second comparisons can be prescribed because the two scalar first groups are R and zero. The extra middle tests use the independent ordinary directions as in C23/nu.md §6. At nonsplit χ sites with ν=χ the movement vanishes, so there is no extra degree-two condition at either cubic completion.
* Use the ordinary alternating primary freedom between b₁,b₂ to make their entry nonzero, and the freedom on the three μ_i to set their block to zero. In C23/nu.md §§7,8,10 the commutators with the β direction set the two symmetric functionals S↦S e_β. The private scaling on one site of each μ_i pair sets the remaining S_{αα} functional. No old comparison is lost under scaling the cubic vector by a local base factor. The commutator with the line center sets the skew reading to zero for these and all the other independent middle tests. The fourth readings use the two β commutators and the commutator with the cube of the α direction as in §10 there. These are the three independent symmetric controls. Thus the secondary pairing of the three symmetric rows with the three private tests is nonsingular, the marked row pairs to zero and all three fourth readings are zero. The norm-plane application is made once, after all these choices. Independent middle directions here mean classes modulo the fixed τ for the two odd ones and ordinary additive characters for the others. The latter remain distinct from the two movement characters because ν is nontrivial. No nonzero opposition is needed.

For the finite group conclusion, the opposite radical has dimension at most three and the B radical at most four modulo torsion. The nondegenerate secondary block forces the opposite radical to have dimension three. By the parity argument of C23/nu.md §7 the remaining possible one-dimensional kernel of the secondary pairing on B vanishes, so the marked row is genuine. The two secondary radicals vanish, hence λ² annihilates both finite groups. The three fourth tests ensure that the matched three-letter solution has genuine two-letter truncation. Its last correction can be absorbed since every B_P plane belongs to the genuine scalar matrix planes. This proves the required genuine comparison. The graph inversion of scalarassembly.tex and prime-to-three descent conclude.

## 7. The threshold n=6

For n=6 a point of valuation v(T)=3 can have [e]−[f₂] in the last unit line even when C=1. Write N for the unramified cube line. For coefficient one the exact formula is then

    L_H=f₁ S ⊕ w₀ N^⊥ ⊕ e N.

Indeed the preceding containment gives [e]−[f₂]∈N after all divisor norms. All f₂ entries are units modulo cubes. To check the latter on any extension use the integral valuation v' there, with v'(λ)=e'. For 0<v'(T)<3e' the correction factors 1−x/T,1−y/T are cubes, so 1−T is a cube and 3 divides v'(T). For 3e'<v'(T)<6e' the product of these correction factors must be a cube. Its difference from one has depth exactly 6e'−v'(T), since x,y have the same leading term. That depth must be divisible by three. Equality at either boundary gives divisibility directly. If v'(T)>6e' then the cubic equation again forces 3 to divide v'(T). For v'(T)=0 with T near 1 the equation forces 3 to divide v'(T−1), and outside these disks the valuation of the ratio is zero. Hence the f₂ entry lies in the units N^⊥ and the formula follows from the dimension and the pure f₁ summand.

For C=9 the earlier formula (1) still holds. At v(T)=3 on an extension the class of C must become unramified, since each factor in the product after removing −T³ is one in depth at least three. Thus the ramification index of that extension over H is divisible by three when C is ramified on H. The norm of its unramified cube line is then zero, by the valuation pairing. Use this argument on H=Q₃(ζ) or its unramified extensions, where 9 has valuation prime to three. This removes the only exceptional case in the previous proof.

In §3 the coefficient-one positive part of N^⊥ loses the valuation and N is σ-negative. The first mixed dimension drops from 2f to 2f−1. Hence d_P in §4 becomes odd. This is a specific obstruction to that schedule. It does not imply failure of rational solubility.

## 8. The threshold with an additional tame triple

For m=h+1 the same two-sign conclusion holds under the extra assumption of positive-triple.md §1: an odd rational p≡−1 modulo three splitting in k₁, with a place where v_p(s)>0 and b,c are units. At the split three-adic fillers the coefficient −2 is ramified as a cube class, and the last-line argument of §7 for 9 works unchanged. Thus D²⊂Π, Ξ⊂D² and the old comparisons continue to hold. At the coefficient-one cubic completion the positive part of N^⊥ still contains S⁺ because S consists of units. The pure plane only has the f₁ summand there, since N is negative. The two inclusions persist there too. Before further changes the indices are now (2,3).

At the selected place of p insert Q_p with C=1 and its unramified cubic with ramified scalar, using the rest of the degree over the quadratic sign field. The computations of positive-triple.md §2 give (0,1) and (1,3) while retaining the two plane inclusions. Add one more fresh good decrement of type (−1,−1) from §4. The resulting indices are (2,6). All the new sites have r=0 and retain the marked comparison and old sum exactly as there. At least ten fresh direct private sites are used.

In §5 take B₀=⟨τ,b₁,b₂,b₃,b₄⟩ with separate supports for the four b_i. The required Hχ dimension increases by two relative to the formula in m₀,e₀,a, exactly the change in B₀. The same choice using three μ_i works verbatim. The first mixed dimensions are 9 and 3. Make the alternating block on the four b_i nondegenerate, using the ordinary odd commutator for each pair of their independent middle readings. These controls preserve the primary-radical choice on the other rows, since the commutator elements can be chosen to kill all the movement and ordinary additive readings. They also preserve the actual scalar orders exactly as for the two b_i of §6. The radical and all secondary and fourth tests are consequently the same as there. This proves the asserted conditional extension.
