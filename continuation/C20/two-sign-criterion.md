# C20. An exact parity criterion for two cyclic-quartic profiles

This note collects and strengthens [positive-nu.md](positive-nu.md), [positive-triple.md](positive-triple.md), [nested-triple.md](nested-triple.md), [ramified-sign.md](ramified-sign.md) and [positive-parity.md](positive-parity.md). In particular the nested case now allows **arbitrary soluble tame movement**. The obstruction to the first-index choice is unconditional. The rational-point conclusion uses the manuscript’s three-primary finiteness, normprimes:product and the proposed [C23/nu.md](../C23/nu.md) §§1–10. It has no additional ordinary Schinzel assumption.

## 1. Statement

Use the cyclic quartic realization and hypotheses of positive-nu.md §§1–2, without its auxiliary tame-prime requirement. Thus k₁=Q(z) is the real quadratic label field, F=k₁(ζ,Y) has the independent signs χ,κ cutting out ζ,Y, and ν=χκ. The two movement entries α,β have character ν and are independent. The scalar A module has sign ν. The mixed B module has middle χ and plane ν twice. The opposition is zero. Require the local solubility criterion of tame.md at every ordered ramified movement collision. At three suppose 3 splits in k₁ and v₃(w)=2h−1>0, with m=|v₃(s)|. Treat these profiles:

* I. The isolated positive case m=h, d=(s/c)³≡+1 modulo three at the embedding of positive s-valuation.
* T. The nested triple threshold m=h+1.
* U. The deeper nested triple m≥h+2.

Call a finite place v of k₁ auxiliary for this theorem when v is away from three, χ_v is nontrivial, and at least one of the following holds:

1. κ_v is ramified.
2. Over the ordering field some movement has ramified inertia at v.
3. In the ordered marked affine line there is a strict cluster of exactly three finite labels, meaning a disk containing three of them and excluding the fourth.

These conditions are finite to check. In 2 and 3 the ordering labels are already rational over (k₁)_v, as verified below.

**Claim.** In I and T the existence of an auxiliary place is equivalent to the possibility of d_E=2 with even d_P after a working degree prime to three retaining the two signs and movements. In the absence of such a place d_P−d_E stays odd for every working extension retaining those signs and movements and every scalar. In U the index choice is always possible. Whenever this choice is possible the constructions here give the rational point under the hypotheses on prime values, finiteness and comparison stated above. The claim does not give a rational-point obstruction when the index choice fails.

## 2. Necessity in I and T

The global kernel contributions are 0 and −1 by positive-nu.md §2. At complex places the difference of the indices is −2. At real places it is zero for a totally real quartic, because then χ=ν=−1. More generally the archimedean difference summed over the working field is even also for a totally imaginary cyclic quartic. In that case each real place contributes −1 and their number is even since the degree over Q is even.

Above three profile I has even local difference at every completion by positive-parity.md. For profile T take any finite D/Q₃. When χ splits the difference equals [D:Q₃]. Otherwise put H=D(ζ). Since κ splits on Q₃, both scalar and mixed coordinates in cube notation are the invariant classes in H. Their full one-coordinate invariant space has dimension 1+[D:Q₃]. The unramified line N is anti-invariant: it is the character of the unramified cubic in additive coordinates, with the extra χ from the cube identification. In particular a nontrivial coefficient class C from D is ramified over H.

The exact description of nested-triple.md §7 works on H. For C=1 it gives the pair w₀ N^⊥ ⊕ eN. For nontrivial C it gives w₀ C^⊥ ⊕ e⟨C⟩. To see that the latter proof is uniform, on any extension admitting a point at the critical valuation v(T)=3 (λ-depth) the class C becomes unramified there. Its original ramified cyclic cubic must then lie in the compositum with the maximal unramified extension. Thus the relative ramification index is divisible by three. The possible last-line contribution to [e]−[f₂] norms to zero by pairing against the original valuation class. This is the only extra term in §7 there. In the first case N^⊥ is the units, losing one positive dimension. In the second case all positive classes belong to C^⊥ by anti-invariance of the Hilbert pairing, and eC adds one. Hence

    d_D(P)−d_D(E) = [D:Q₃] or [D:Q₃]+2.

The sum above three is even in either profile since the working field contains k₁.

Away from three the χ-split places have zero difference by the local square relation. At a nonsplit place with none of 1–3, both remaining signs are unramified. The normalized factors have good reduction over the unramified ordering field by tame.md §4, since neither noncentral inertia nor a triple occurs. This holds also after any extension of the base place. An unramified scalar gives both indices zero. A ramified scalar gives (−1,−1) when ν is trivial and (+1,+3) when ν=χ, by the inertia projection calculation of positive-parity.md §7. Thus every difference here is even. The global kernel term now proves the obstruction.

## 3. The three auxiliary local choices

In case 1 use [ramified-sign.md](ramified-sign.md) §1. There is no movement over the ordering field since H¹(ν)=0 locally, and the plane and middle have distinct inertia signs, precluding a toric image. For case 2, if κ were unramified nontrivial then ν would be trivial. The only possible local movement before ordering would be an additive unramified character, since the residue field lacks μ₃. Thus κ splits. For case 3, the unipotent inertia image on the normalized ordinary lattice over the ordered field has isotropic reduction with both its middle and plane parts nonzero. Indeed the existence and split nature of the torus are proved below. This residual line must be stable under the full local decomposition group. The characters on its two parts agree exactly when κ splits. The same argument precludes case 3 with κ ramified. Hence cases 2 and 3 have χ=ν nontrivial and both labels rational over the original local field. In the cyclic quartic situation its rational prime splits in k₁: an inert prime has even residue degree, and at a ramified prime κ itself ramifies by cyclicity.

For case 2 the local degree-four algebra of positive-nu.md §4 gives (1,2) with the two plane inclusions used in that note. Use the rest of a degree-sixteen prescription over split signs. At the other place of k₁ over the same prime the split copies supply the perpendicular tame direction, needed in §5.

For case 3 use [positive-triple.md](positive-triple.md) §2. Here are the details extending its proof to all strict triples, including a nested pair and residue characteristic two. Over the ordering completion all differences have valuations divisible by three by tame.md §4, and the movement vanishes. Equivalently normalize by sending the outer label to 1 and an inner label to 0 by the permitted double transposition and cube slope. The other two inner labels have positive valuation. The two products then give all the cube classes since the far factors are units congruent to ±1. The stable marked line has an edge for the triple. On the outside the cover has branch exponents 1,2 from the remaining finite point and infinity. On the inside the three finite singletons have exponents 1,1,1, or a singleton and a nested pair give exponents 1,2. Both normalized covers are geometrically connected. The intervening node has exponent zero modulo three and lifts to three edges. Any further pair edge is totally ramified; it adds no cycle. Thus the dual graph has first Betti number two. The three edges split over the ordering field since the leading coefficient of the three internal factors times the fourth on the annulus is a cube after removal of the third power of the scale. More explicitly the equation there is a third power times −1 and principal units. The tame semistable description of tame.md §4 now gives the same split torus and nonzero unipotent inertia as positive-triple.md §2. Its full first-space computation applies, including the actual zero-movement comparison and the unramified cubic with a ramified scalar. Thus that degree-four algebra gives (1,4) with the two plane inclusions. Again fill the remaining degree over the quadratic sign extension.

Each of these choices has zero contribution to the old invariant sums. The actual mixed and scalar orders are exactly the ones in the cited local calculations.

## 4. A common index table

Use degree sixteen over k₁ throughout, totally imaginary, disjoint from the fixed finite extension by the usual total ramification prescription. At every original tame place except the one selected in §3 use four copies of the ordering algebra. Use the ramified choice of tame.md §2 at every noncentral collision and the choices of nested-triple.md §4 otherwise. Take these same prescriptions on the split fillers of §3. Above three use the following.

* In I, at each place of k₁ use H' with C=λ and H with C=4 from positive-nu.md §3, for all h≥1.
* In T and U, use the two cubic completions of nested-triple.md §3 at one place of k₁ and fill the remaining degree over either place by copies of Q₃(ζ) with C=−2. The threshold calculation is nested-triple.md §§7–8.

Include the global kernels and archimedean terms but no fresh good prime yet. The baselines are (0,−1), (3,4), (3,5) respectively. A good prime of signs χ=ν negative, with pure Frobenius on the lines and a uniformizer scalar, adds (+1,+3). Denote it by +. The corresponding prime with χ negative, ν positive adds (−1,−1), denoted by −. In the following table choose **one** applicable row.

| profile | auxiliary | its adjustment | fresh good primes | final (d_E,d_P) |
|---|---|---|---|---|
| I | 1 | (0,1) | two + | (2,6) |
| I | 2 | (1,2) | one + | (2,4) |
| I | 3 | (1,4) | one + | (2,6) |
| T | 1 | (0,1) | one − | (2,4) |
| T | 2 | (1,2) | two − | (2,4) |
| T | 3 | (1,4) | two − | (2,6) |
| U | none | (0,0) | one − | (2,4) |

At least twelve additional both-positive direct places splitting the lines with uniformizer scalar may be used, as well as the class-group places and the extra split approximation prime. These change no indices. The one global scalar with all these localizations exists by positive-nu.md §5.

## 5. One graph for the seven rows

Use the notation of nested-triple.md §5, with d_P the final second entry of the table. The two plane inclusions Ξ⊂D²⊂Π hold at every place as in the local references. Let j be the rank of the middle cost Sr↦G/E₀ on matrices, where G is the middle projection with scalar plane. The skew J has zero cost by the actual mark. A split wild C=λ in I imposes the corresponding diagonal entry S_{ii}. Every noncentral tame collision imposes uᵗSu for a diagonal direction u, also at the nonsplit case 2 by positive-nu.md §4. Such a rational prime must split in k₁. Otherwise its decomposition group over Q contains a lift acting by a quarter-turn on the residual plane. The movement image of ordered inertia is a line by tame.md §2 and must be stable under that lift, which is impossible. Both diagonal directions therefore occur whenever some noncentral inertia occurs, since the cyclic generator interchanges them and both conjugate places are retained. At any remaining place the movement vanishes or the good comparison is unramified and pure. Consequently the full pure matrix space is the skew line plus a symmetric space of dimension t=3−j as follows.

| profile | noncentral tame movement | j | pure symmetric space |
|---|---|---:|---|
| I | yes | 3 | zero |
| I | no | 2 | off-diagonal symmetric line |
| T,U | yes | 2 | line of diag(1,−1) |
| T,U | no | 0 | all symmetric matrices |

In the cases j>0 the torsion middle τ has nonzero cost, while for j=0 it lies in E₀. Write e₀=dim E₀, g=dim G/E₀, a=dim Π/D², m₀=dim V as in nested-triple.md. We have dim T=e₀+g+a, dim L=e₀+2dim D+a, now using T for the full middle projection. Select Hν=R⊕W as there. Let

    b=d_P+t−4,                dim Hχ=m₀−e₀−a+d_P−4.

Choose a lift Ĝ of G/E₀ in G containing τ if j>0, and an E₀ subspace B₀ of dimension b containing τ if j=0. Apart from τ use separate fresh direct coordinates, one for each basis element of B₀. Choose t independent ordinary additive vectors μ_i in T^⊥, each on a separate pair of other fresh places, with nonzero local entries on the scalar annihilator. They kill both Ĝ and B₀. Take

    Hχ=Ĝ+B₀+(a complement to T in the common kernel of the μ_i).

Its dimension is g+b+m₀−(e₀+g+a)−t as required. These two recorded images are realized by C23/nu.md §1. As in nested-triple.md §5 the first scalar groups are R and zero. Every mixed plane is a matrix plane since Hχ∩T⊂G and Ξ⊂D². Conversely every such plane occurs by Ĝ. The mixed B first group has dimension 4+b and consists of torsion, mark, t pure symmetric rows, and d_P−2 complementary rows whose middle entries are independent modulo τ. Indeed their number is j+b−1. The mixed A first group has the t private pure middle rows by the index. Additional middle tests have scalar-dual plane partners because their middle annihilates E₀ and Hχ and hence G. Pure last-plane tests vanish by D²⊂Π. This is the required graph for every row of §4.

## 6. All symmetric rows, including the new diagonal one

The cases without a symmetric row use positive-nu.md §7. For the off-diagonal symmetric row use positive-triple.md §§4–5. For the full symmetric space use nested-triple.md §6. In each case the symmetric local comparison uses Δ_S=−rᵗSr/2 and some w_v in the scalar-dual plane such that

    (λΔ_S, Sr+λ(SY_v+w_v))

is locally Kummer. The comparisons at the auxiliary places of type 1 and 3 have r=0, so there the correction w_v=−SY_v works after sign restriction when needed.

For T,U with noncentral tame movement the symmetric generator is S=diag(1,−1). All wild places and all tame places of types 1 or 3 have zero movement. Use the same zero-trial correction there. At all unramified good places the symmetric trial is unramified. At a noncentral tame collision work first over both signs. There is a fixed local diagonal u=(1,±1)ᵗ such that r is a scalar multiple of u. Thus Sr=kJr for a sign k and Δ_S=0. Subtract k times the actual marked trial. The remaining first entry vanishes. Its second middle −kδ_J is a multiple of the same ramified character by cyclicity of the line action (tame.md §2). Its remaining plane (S−kJ)Y_v belongs to the scalar-dual plane since its lower scalar entry is zero. On this splitting field the twisted inertia first digit has rank two and its image projects isomorphically to both scalar plane directions, with a nonzero middle functional, as in positive-nu.md §4. Hence the required middle is obtainable together with some scalar plane, the difference being the permitted w_v. This proves the trial. The same argument descends at the nonsplit collision of type 2 by restriction and averaging the correction coset. All these corrections have zero pairing against the global first B planes by scalar duality, putting S in the primary radical.

The first equation of C23/nu.md (10) is locally soluble by the trial and the separate scalar pair, using their plane difference as in middlemore.tex:207–217. For the second, at χ-split sites with r nonzero one can adjust the bottom entry d_S modulo the scalar condition against Jr, by local duality. At r=0 the symmetric middle vanishes and the product with the mark is zero. At χ-nonsplit sites the trivial-coefficient degree-two group is zero. The prescriptions globalize since B_E=0, including the choices at the private direct sites making x_S locally Kummer there. The independence of higher choices follows by the identical two w_v terms in middlemore.tex:226–244. This verifies all the local inputs for the diagonal generator.

Finally impose the nonsingular primary alternating block of size d_P−2 (two or four) on the complementary middle rows. Each pair is controlled by its two independent odd readings modulo τ, using the positive commutators of C23/nu.md §5. Prescribe zero primary on the private rows and use the t secondary and fourth controls in §§7,8,10 there, as in nested-triple.md §6. For the diagonal generator S_{ββ}≠0 already permits §7. Extra tests use §6 there and affect none of the private rows. The norm step is a single simultaneous use after these controls. The finite-group argument and inversion in nested-triple.md §6 or positive-nu.md §7 give the stated conditional conclusion. The necessity part of §2 was independent of all these terminal constructions.

## 7. A threshold example with none of the auxiliary places

Take the coefficient n=1 at D=229 in patterns.md and j=5/71. Then

    r₀=√229,      c=24/(r₀+9),       b=(r₀−9)/(r₀+9),
    s=(81020+5354r₀)/342,
    Y²/(s³r₀)=882377·637280443/(2⁴·3⁶·19³).

The norm of s is −1. Its two three-adic valuations are ±2 since 5354 is a unit at three and the denominator has valuation two. Thus h=1 and m=2, giving T. The discriminant is positive in both real embeddings. At 37 take r₀≡9, giving s≡29 and 1+s³≡7. Thus the only possible noncentral tame collision does not occur. The numerator factors in the display are prime. The first is inert in k₁ and the second is positive for χ. The remaining possible exceptional rational primes away from three are 2,19,37,229, all positive for χ over k₁. Outside this list and the two numerator primes the coefficient, ordering extension and finite differences are good, by the two product identities. In particular no auxiliary place of §1 exists.

At 193 choose r₀≡6, Y≡70. Then x,y,d reduce to 50,21,64 and x/y is not a cube. The Frobenius polynomial of the mixed factor is

    X⁶+18X⁵−126X⁴−5087X³−24318X²+670482X+7189057.

It is irreducible modulo 53, with no root-of-unity ratio of distinct eigenvalues by the test of descent.md §3. This gives the required geometric simplicity and movement independence. Exact checks appear in [threshold_check.py](threshold_check.py) and [threshold_check.txt](threshold_check.txt), using [ordering_split.py](ordering_split.py) for the point counts and polynomial test.

This example passes all local tests and the Brauer condition. Its d_P−d_E remains odd by §2. Also the movement is zero at three and unramified away from three, so the coupling hypothesis of rotation-general.md cannot be obtained there by any local scalar and extension. Indeed at zero movement the torsion row gives pure middle τ directly. At a good unramified site of nonzero movement a compatible scalar is necessarily unramified by the scalar first condition. Thus a pure unramified middle is available. This records the failure of two proof strategies, without any negative inference about global points.
