# C20. Rational cube gaps in two crossed pairs

In this profile all movement at three vanishes. We use a single missing axis at one nonsplit cubic completion to obtain the right parity. Three extra global opposite plane rows are paired off by prescribed primary entries, even when there is no noncentral tame ramification. The terminal method is [C23/nu.md](../C23/nu.md) §9 with an anisotropic direction and extra middle tests. The hypotheses include the same manuscript finiteness, normprimes:product and proposed two-sign arithmetic as [two-sign-criterion.md](two-sign-criterion.md). No additional Schinzel assumption is used.

## 1. Scope

Take the cyclic quartic hypotheses of [deep-pair.md](deep-pair.md) §1, including independence, ordering signs and geometric simplicity. Suppose the criterion of tame.md holds at all tame noncentral collisions. At one split place of k₁ above three suppose x,y∈Q₃ and

    v₃(x),v₃(1−y) ≥ 3,             [x]=[1−y]=0.

Then X(Q) is nonempty under the stated inputs. In the notation of [valuation-pair.md](valuation-pair.md) §1 this covers the remaining rational cube-class case when 2ℓ<3k. It also applies to equal valuations when the ordered hypotheses hold. Use K=Q₃(ζ), λ=ζ−ζ², v(λ)=1 and the three branch directions g,i,j of that note, with e=i+j and u=i−j. Thus g,u are perpendicular nonisotropic diagonals. The products imply all label differences are cubes, so over K the movement vanishes and the line action is central unramified or trivial by wild-short.md. For the coefficient one we have the actual comparison there, and therefore also over Q₃ by descent.

## 2. One exceptional completion

At the chosen prime use one D equal to the unramified cubic field over Q₃. Write H=D(ζ). The line action over H is now trivial, so we may use the zero comparisons with any coefficient, descending by the quadratic sign. Take c=9, writing C=[9]=[λ] in H. In the notation of valuation-pair.md §1 the first mixed condition is

    L_H=g S_{−C} ⊕ i S_C ⊕ j S_C.                          (1)

Indeed the internal disks give the two pure scalar columns, because both gaps are cubes. The coefficient and the unit directions are obtained on each by branch torsion and small solutions as follows. For the scalar first condition S_C use λ as coefficient representative and take ordinates λa for a an arbitrary unramified unit. The small solutions have depth two and [1−T] has leading coefficient the cube of the residue of a. Hence the valuation and all three grade-two directions belong, giving the full dimension four. For S_{−C} take representative λ². The analogous solutions have depth one, giving all three first grades in addition to the valuation. To obtain these on the pure g axis use the duplication on the inverse scalar curve in valuation-pair.md §1, with small factors of depth one. The gaps are of depth at least six, so the relative errors are beyond three. The coefficient there is also available by division of the mixed g first-kernel point, since the first action at zero movement is scalar. This gives (1) by dimensions. The same argument with c=1 on K gives all three S₀ summands, using the generators [ζ],N of valuation-pair.md §1. In case both gaps have depth six, take N in the outer summand from the mixed infinity chart of wild-short.md §2 for the actual pair partition. The isolated axes already follow from the internal disks.

All scalar A and mixed B first conditions at D select σ-positive cube classes for σ over D. The space S_C is the full positive part V⁺, while S_{−C} has positive part precisely ⟨C⟩. This follows from the valuation, and the negative sign on the first-grade quotient of the kernel of valuation in S_{−C}. The first kernel invariants are zero. In the notation D_v for the descended scalar condition and Π_v for the projected mixed plane, at this one place we have

    dim D_v=4,             dim L_v=9,
    E₀=T=G=D_v,           Π_v=Ξ_v=g⟨C⟩ ⊕ uD_v.             (2)

In particular the defect has dimension three, exclusively in the g axis. At the other nonsplit Q₃ places with c=1 the first dimensions are zero since both [ζ],N are negative. The split K places with c=1 have three direct copies of the scalar and no defect.

Use working degree sixteen over k₁. At the chosen place take D, one Q₃ and six K summands. At the other place take eight K. Use c=1 apart from D. The old sums vanish since r=τ=0 at the coefficient-one sites and the line action is trivial over H. After the split cancellations, global kernels and archimedean contributions the indices are

    (d_E,d_P)=(4,9)−(2,6)+(0,−1)=(2,2).                   (3)

All original tame choices use split completions as in two-sign-criterion.md §4, and the working field is totally imaginary and disjoint as there. Take as many additional split direct places with uniformizer scalar and trivial lines as needed, at zero cost to (3). In particular reserve at least twenty-four, plus spare room for the exchanges below. All these choices pertain to a single common scalar.

## 3. Graph with three extra plane rows

Use the notation U,V,D,E₀,G,T,Π,Ξ of two-sign-criterion.md §5, with D now the scalar first-condition sum. Put e₀=dim E₀, g₀=dim G/E₀, m=dim V and p=dim(Π+D²)/D². Everywhere except (2) the two usual plane inclusions Ξ⊂D²⊂Π hold. Thus

    dim L=e₀+2dim D+p−3,       dim T=e₀+g₀+p.

Let j be the rank of the matrix costs in G/E₀. It is two if there is any noncentral tame ramification and zero otherwise, by the diagonal argument of two-sign-criterion.md §5. Put n=3−j and b=7−j=4+n.

As there let R=⟨α,β⟩, choosing the α direction parallel to u and β parallel to g, so that J e_β spans u. This constant change may be made by a similitude, since the perpendicular diagonals have the same nonzero norm. We continue to use the original axes when naming the space of symmetric matrices. Choose

    Hν=R ⊕ W

where W is the direct sum of local complements to D. Then A_E=R, B_E=0. At (2) the local complement is zero and the restriction of R is zero. In particular all three linear forms on D_v/⟨C⟩, extended by zero elsewhere, belong to Hν^⊥. This gives three pure plane rows

    x_a=(0,g γ_a),       a=1,2,3,

on the opposite mixed first condition, where the γ_a are these forms in dual coordinates, taking the usual plane metric. Indeed g annihilates u, and each γ_a kills C. Their support here refers to the recorded coordinates. The localization images after the ν exchanges are the actual dual images by C23/nu.md §1. At those exchanges the three rows through their scalar-dual continuations meet the direct local conditions. During all ordinary exchanges the ν and χν cohomologies are zero at the new sites. Perform the ν selection first, so γ_a are fixed global characters from this point on.

Choose a lift Ĝ of G/E₀ containing τ when j>0 and a pure middle subspace B₀⊂E₀ of dimension b, containing τ when j=0. Apart from τ give the latter basis elements their own separate fresh direct coordinates. Choose 3+n independent additive μ_i in T^⊥, each on a disjoint pair of further private direct places, with nonzero values on both coordinates in the local middle annihilator. Select

    Hχ=Ĝ+B₀+(a complement of T in the common kernel of all μ_i).

Its dimension is

    g₀+b+m−(e₀+g₀+p)−(3+n) = m−e₀−p+1,

exactly the dimension from (3) and dim L. It contains τ. The ordinary exchange argument of C23/nu.md §1 realizes it independently of Hν. The opposition ρ is zero, so at a private pair the local annihilator of T already kills τ. This removes the need for the independent ρ conditions of §9 there.

The middle of any mixed B first row belongs to G. Since Ξ⊂D², its plane belongs to the two copies of D, hence is a matrix multiple of r. Every matrix occurs since r vanishes at (2), and Ĝ supplies all required lifts. The only pure middle is B₀, so dim B_P=4+b. By (3) we get dim A_P=2+b=6+n. This is exhausted by the three pure x_a and the 3+n pure μ_i, with zero plane on the latter. The μ_i remain pure under the exchange construction by direct local continuation. The other first group has, in addition to the torsion, mark and n pure symmetric rows, exactly j+b−1=6 rows with independent middle projections modulo τ.

## 4. Opposite primary pairings and third tests

Use C23/nu.md §9 with the following details. The direction annihilating u here is the nonzero perpendicular g. The proof of the cross-primary control only requires one nonzero plane direction for all x_a. With our explicit rows the primitive is

    dΔ_a=(rᵗg)∪γ_a

up to the common metric coefficient. It exists by the middle equation of the local length-two lifts of x_a and degree-two injection. This argument requires no isotropy of g.

Introduce the μ_i as the designated last ordinary exchanges, as in that section. More explicitly choose a basis for the additive target containing the stated private vectors and initially use spare vectors in their place, in the annihilator of τ. There is room by increasing the number of other direct places. Substitute the desired μ_i one at a time by grassmann:formula, keeping the earlier ones literal. In each exchange the new μ_i has zero at all earlier auxiliary sites and the first auxiliary prime of its own exchange, residue one at the second prime and prescribed values at the recorded set. Later exchanges retain it. Use χ positive, ν negative and pure involution on the lines there. Its fixed recorded contributions to the primary entry against x_a are now supplemented by the reading Δ_a(f²)/2 at its second prime up to a common unit. Indeed r and γ_a vanish after the quadratic unramified restriction, and one may use the zero local lift. Take both-positive elements h,h_a dual respectively to rᵗg and each γ_a, killing the other readings, with h_a trivial on the lines. These prescriptions use independence of the two movement entries, and distinct nontrivial sign types ν and χν. The commutators [h,h_a] preserve the elementary readings and lines and vary the specified primitive by a unit. They change the square reading by twice this unit since Δ_a has type χ. Thus the three by (3+n) primary block may be set to [I₃ 0]. The mixed entries stay fixed under future switches since the residual product of each x_a with a pure μ_i is zero.

Use the positive commutators on μ_i to set their alternating block to zero at the terminal step as in C23/nu.md §8. Their supports at the recorded and added places are disjoint. The unspecified alternating block on the x_a is immaterial: the full matrix on A_P is

    ( *   I₃   0 )
    (−I₃  0    0 )
    ( 0   0    0 )

and its radical is exactly the last n private μ_i. On B_P impose a nonsingular alternating form on the six complementary middle rows by the independent readings of C23/nu.md §5.

For third-letter tests the chosen J e_β is available on all of D at (2) and the plane contains D² elsewhere. Thus the ordered α division there settles every zero-middle test by middleaxis:ordered. The approximation of that particular local division is made on the norm plane, with no cycling at (2). Every remaining middle character kills E₀ and Hχ, hence G. Its plane partner may be chosen scalar dual by the extension of a functional from Π annihilating Π∩D², as in nested-triple.md §6. Thus all extra tests beyond the private μ_i are of the type handled in C23/nu.md §6, after subtracting the settled pure tests. In particular departures at tame places need no rank condition on their projection to the defect.

## 5. Remaining terminal and finite-group checks

The symmetric space and the local two-letter correction are exactly the ones in two-sign-criterion.md §6 for profiles T,U: over the signs the movement above three is zero, so the corrected trial may be zero there. This also applies at all extra ordinary switch sites on the sign cover. At the noncentral tame places when present the symmetric row is diagonal in the original frame and its action on each movement is a multiple of the mark there. The cited tame correction supplies the middle without changing the plane modulo the scalar-dual condition. Hence all symmetric rows are in the primary radical on B_P, and the local d_S and fourth-test hypotheses hold by the proof of that section. At each designated private exchange the local comparisons after sign restriction are direct, including those for the secondary primitives, as verified in C23/nu.md §9. The remaining μ_i are themselves supported on disjoint pairs with an unshared place for the local scaling of §10.

There is no restriction on S↦S e_β in this argument because C23/nu.md §§7,8,10 give all three functionals, using the private scaling for the missing diagonal if required. Therefore use the n private radical rows to obtain a nonsingular secondary pairing against the n symmetric rows, zero on the mark. Impose the n fourth entries zero. All the additional middle tests can be kept independent by §6 there. These are choices in the same finite group before the single normprimes:product step. The scalar first classes are genuine as in §5 of that note. The secondary block forces opposite radical dimension n. The remaining left kernel has dimension at most one and is even by the finite alternating argument of §7, hence zero. This makes the mark genuine and leaves the two secondary kernels zero. Consequently λ² annihilates the joined finite groups. The n fourth tests give genuine truncation of the matched three-letter lift. Its last change uses only matrix planes already genuine on the scalar side. The inversion in scalarassembly.tex and prime-to-three descent give the conditional conclusion.

## 6. Examples

Use t=99 and the notation R,J,B of deep-pair.md §8. These choices are verified in [valuation_pair_check.txt](valuation_pair_check.txt) by [valuation_pair_check.py](valuation_pair_check.py).

| v₃(x) | v₃(1−y) | J | B |
|---:|---:|---:|---:|
| 3 | 12 | 46929314 | 137466072000001 |
| 6 | 9 | 463146032 | 3711583944000001 |

At the chosen embedding s≡−1−3^{ℓ−1} modulo 3^{ℓ+1}, with ℓ the first column. Hence (1+s³)/(−3^ℓ)≡1 modulo nine. The gap of lower depth has the same class as 1+s³ by the gap between the valuations being at least two, and the other also has class zero by the product. The first row gives nonzero unramified central action and the second has trivial action at three by the V formula of wild-short.md. The same real and tame prescriptions, and the same 97 certificate of simplicity and independence as in deep-pair.md §8, apply. The two-parameter density argument there works unchanged.
