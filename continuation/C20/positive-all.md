# C20. An incomplete extension via a third scalar class

**Open gap.** This tries to extend [positive-nu.md](positive-nu.md) by removing the assumption of a special tame place. The third scalar class need not be genuine by the primary calculation alone. See §4. The claimed generalization is unproved. The inputs are the manuscript's cubic norm-prime assertion, finiteness of the three-primary Tate–Shafarevich groups of the elliptic curves and threefolds used over number fields, and the proposed two-sign arguments [C23/nu.md](../C23/nu.md) §§1–7 with the changes proved below. There is no Schinzel hypothesis in this route.

## 1. Statement

Let X be a cubic in the cyclic quartic family of [descent.md](descent.md), with the parameters of [wild-isolated.md](wild-isolated.md), the indicated line action and independent movements, and the same geometric simplicity hypotheses. Suppose 3 splits in the quadratic label field Q(z) and

    v₃(w)=2h−1>0,      |v₃(s)|=h,       d=(s/c)³≡1 mod 3

in the orientation where v₃(s)=h. The proposed goal is a rational point given points everywhere locally. The following calculation does not establish that goal. This is decidable on these parameters by [tame.md](tame.md) and wild-isolated.md. The other isolated residue sign is addressed separately in [assembly.md](assembly.md).

The new scalar target is

    A_E=⟨α,β,γ⟩,       B_E=0,       d_P=4.

The letter γ here is an additional cohomology class, independent of the two movements. It is unrelated to the order-four label generator. At two places over three we use γ to correct the two missing axes at the last plane letter. At the first level this same property keeps all mixed planes inside the four matrices on α,β. At the norm-prime step the only additional scalar pairing requiring control after ordering α is the one on β,γ.

## 2. Local schedule and the two graphs

Keep k₁=Q(z), χ,κ,ν=χκ and the graph of positive-nu.md §2. Use the same notation for its signs, scalar digits and mixed grades. Write D₀ for the local quadratic fixed field of simultaneous negation of λ,i in H=Q₃(λ,i). Thus χ is unramified negative and ν trivial on D₀. Write H' for the unramified cubic extension of H.

Take a totally imaginary working field k of degree eight over k₁ for h≥2 and degree sixteen for h=1. As in positive-nu.md §5 require disjointness by an extra total ramification prescription. At the two places over three use

| h | split site | nonsplit site | nonsplit site |
|---|---|---|---|
| ≥2 | H with C=λ | D₀ with C=1 | D₀ with C=4 |
| 1 | H' with C=λ | D₀ with C=1 | D₀ with C=4 |

These degrees add up to eight or sixteen respectively. The isolated axis at the two different places is interchanged by the label action. Use only copies of the full ordering algebra over k₁ at all other prescribed original places. Thus every tame place at which geometry matters has both signs split. Take the ramified scalar comparison of tame.md §2 at every noncentral tame inertia and the C=1 comparison of §4 there at every other tame place. These are actual comparisons by the assumed local solubility.

We recall precisely which wild facts are used. At the split sites take the coupled comparison of positive-nu.md §3. At D₀ with C=1 the scalar additive-grade condition is the full local space, of dimension three, represented by [ζ],q,n₀ where n₀ is unramified and q is the movement. The mixed B middle is the line of [2], annihilating q,n₀. The plane admits both q,n₀ on either axis and misses just [ζ] on the axis supporting the movement. At C=4 the scalar condition is ⟨q,n₀⟩, the mixed middle is the line of [2], and the plane is two scalar copies. These are the first-space calculations of positive-pair.md §2.2. The markings for C=1 are from wild-isolated.md. For C=4 the calculation over H of positive-nu.md §3 also covers h=1, and descends by restriction and corestriction since the twist is stable under the quadratic sign action. The same calculation of the old sum holds over D₀ after sign restriction. In particular at h=1 the extra unramified center is harmless since τ is a unit class. All old sums in middlestart:sum therefore vanish termwise, including the toric sites where r=τ=0.

For the global differences, the split sites contribute zero after the half-degree and three-half-degree adjustments at three for E and P respectively. At D₀ with C=1 the first dimensions are 3 and 6, the kernel dimensions 1 and 2. Thus each contributes (+1,+1) after adjustment. The C=4 sites have first dimensions 2 and 5 and contribute zero. The adjusted terms at infinity vanish since k is totally imaginary. As in positive-nu.md §5 add one fresh good ramified site of signs (χ,ν)=(−,−) with pure involution on the lines, contributing (+1,+3). Including the global kernel difference gives

    (d_E,d_P) = (0,−1)+2(1,1)+(1,3) = (3,4).

Include two fresh good places splitting both signs and all lines with scalar valuation one. Write v₁,v₂ for these. The comparison is zero and the local conditions are direct ramified lines on the three coordinates. These cost nothing numerically. Include the four coefficient class-group controls, then pay the initial scalar localization by the extra positive prime as in positive-nu.md §5. The old comparisons, index and sum are unchanged.

Use U,V,Hν,Hχ,D,L,Π,Ξ,G,E₀,T as in positive-nu.md §6 and write F₂ for the two-dimensional plane. The only change in the plane inclusions is a quotient Z of dimension two:

    Ξ⊂F₂D,     F₂R⊂Π,      Z=F₂D/(F₂D∩Π),       R=⟨α,β⟩.

Each of the two D₀ sites with C=1 contributes one coordinate of Z, evaluating the [ζ] entry on the missing axis. The axes are distinct. In D choose γ with [ζ] at both such sites, zero elsewhere. It is independent of R. Consequently F₂γ→Z is an isomorphism. Set R₃=R+⟨γ⟩ and choose

    Hν=R₃⊕W,

where W is any complement to D in U. Its dimension is the required dim U−dim D+3. Then Hν∩D=R₃ and Hν^⊥∩D^⊥=0, as desired.

Write e=dim E₀, g=dim G/E₀, a=dim Π/(Π∩F₂D). The same projection calculation as in positive-nu.md gives dim T=e+g+a, and now dim L=e+2 dim D−2+a. Therefore

    4=dim L+dim Hχ+2 dim Hν−dim V−2 dim U,
    dim Hχ=dim V−e−a.

The middle cost of a matrix plane Sr is well defined in G/E₀. At the split places over three it imposes both axis equations for purity, by positive-nu.md §3. At the nonsplit places it contributes zero, since the two q axes are available purely. At any ramified tame movement the equation for purity is uᵗ S u=0 for one diagonal u. At good unramified places the matrices are already pure and at toric places r=0. Thus there are exactly two cases.

* If some tame movement is ramified the cost has rank three, with kernel the skew line. Take Hχ a complement to T together with a lift of G/E₀ in G containing τ, as in positive-nu.md.
* If all tame movement is unramified the cost has rank two. In the original pair basis its kernel is the skew line and the symmetric off-diagonal line generated by S with both off-diagonal entries one and zero diagonal. Take a nonzero additive μ at v₁ only, on the ramified line annihilating the full local T there. Also take a nonzero odd b supported at v₂ only, on its pure middle line E₀. Choose Hχ as a complement to T in μ^⊥, plus a lift of G/E₀ containing τ, plus the line of b. Since τ has nonzero middle cost, the lift and b are independent. The lost dimension in the complement is restored by b.

Use the independent selections of C23/nu.md §1. Retain R literally. Both γ and μ are specified as *recorded images* and become global characters by the selection. In particular γ need not exist before choosing the graphs. At the auxiliary sites of this selection any nonzero μ lies on the additive middle annihilator line. All these sites have χ split, with ν either sign, and the lines split after the sign extension. In the case ν negative the local scalar cohomology vanishes. The movements and the mark vanish on the local sign group at every site of nonzero μ.

In either case Hχ∩T⊂G. Therefore every mixed B plane belongs to F₂(Hν∩D)=F₂R₃. The quotient Z forces its γ coefficients to vanish. Conversely every Sr occurs since Hχ∩G surjects onto G/E₀. The pure middle is zero in the first case and the line of b in the second. With d_P=4 this yields respectively

    (i)    A_P=0,         B_P=⟨t_e,(0,Jr),R₁,R₂⟩,
    (ii)   A_P=⟨(μ,0)⟩,   B_P=⟨t_e,(0,Jr),(0,Sr),R₁,R₂⟩.

In (ii) the opposite row (μ,0) exists since μ annihilates T. Use b as one of R₁,R₂ in (ii). In both cases the two complementary middle characters are independent modulo τ by the cost computation. Choose the ordered character basis so that S_{ββ}≠0 in (ii), for example take the sum and difference as the two new coordinates. This changes a matrix by inverse congruence and preserves the common scalar plane metric up to scale. It also preserves the isomorphism F₂γ→Z. We use α,β for the chosen two coordinates from now on.

## 3. The additional elliptic class in the terminal argument

We verify the changes to C23/nu.md §§2–5. The ordinary additive and χ groups retain the same switch formulas. At every new site with χ positive and ν negative neither scalar group has local degree-one cohomology. The same is true through the higher scalar filtrations. The space R₃ therefore persists literally and B_E remains zero. One can prescribe the chosen representatives to satisfy γ(f)=0 at these sites. This is compatible with the line and scalar prescriptions, since γ is independent of R and has type ν. In the product problem over the cubic of α, γ is a ν-valued character after the chosen sheet is fixed, negated by the involution on the residual kernel. Its representative value can thus be adjusted by a commutator over that cubic. In fact the local vanishing assertions below require only γ(f²)=0, which also follows immediately from ν(f)=−1.

The initial old sums already give the primary zero between α and β by middlestart:lift, since their pairing formula uses only those two local Kummer lifts. They do not guarantee a global second lift before testing against γ. To arrange the latter, for i=α,β solve

    dz_{iγ}=i∪γ

on the group unramified outside the finite controls. The local class vanishes by scalar self-duality when χ splits and degree-two vanishing otherwise. Degree-two injection therefore applies. The ordinary alternating primary entries on the elliptic first space between i and γ can be set to zero at the preliminary prime p₀ by varying the two readings z_{iγ}(f²)/2. Indeed use the primary twist-change formula gen:change after restriction to both signs, exactly as in C23/nu.md §5 for the two mixed complementary rows. At the added prime the scalar local group is zero and the two ν-characters become zero on Frobenius squared. The primitive has trivial coefficient and the scalar inertia change is nonzero. At the fixed old places only the local scalar class matters in that formula, so no previous vanishing of these two entries is assumed.

At this same p₀ impose the old second letters of α by the probes of C23/nu.md §3. Their cosets are globalized with zero other cosets since B_E=0. They are independent modulo the full R₃ by these local cosets. In a common finite quotient choose elements g_α,g_β,g_γ dual to the three characters and h_a dual to the probes a, all on the subgroup of both positive signs and with the other indicated readings zero. The commutators

    [g_α,g_γ],     [g_β,g_γ],     [g_α,h_a]

prescribe the two primary readings and the individual second-letter readings independently by the determinant formulas for their differentials. They do not alter the elementary or line readings since the second entry of each kills R. Squaring the preliminary representative doubles each increment on the primitive, whose coefficient is trivial. These are choices of a single preliminary representative. There is no circularity with the existence of the lift: the primitives for the probes depend only on a,α before the switch. In the reciprocity calculation C23/nu.md (6) take the desired local second letters at the old sites. Once the primary entries are zero the global second lift exists by alternating duality, and the chosen readings force exactly the desired coset for this lift. At this stage β also has a global second lift.

Use the nonnormal cubic and the terminal norm schedule of C23/nu.md §§2–4 with the actual α orders. The abelian product test on the center uses the preliminary global α lift just obtained. There is no new prescribed abelian total on z_{αγ}. Indeed the α norm point will itself force the final primary entry against γ to vanish. The two complementary middle characters remain literal by the zero readings on them at the preliminary and terminal probes as in that note.

At the terminal representatives the change of the β,γ primary entry is again a unit times the sum of the two z_{βγ}(f²)/2 readings, with zero contribution at the preliminary fixed auxiliary o. The commutator [g_β,g_γ] now lies over the cubic since both entries kill α. Use it to give zero primary pairing, preserving the line data and the abelian product. The same operation does not constrain the second-letter probes of β in C23/nu.md §5: their characters are independent modulo R₃, so choose g_γ zero on all those probes and their duals zero on γ. The β,γ operation does not alter the primary entry on R₁,R₂, since both plane components are matrix multiples of r and the two ordinary middle readings can be chosen zero on these dual elements. Conversely the primary commutator on the two complementary middle readings preserves all the scalar readings by sign separation. Later commutators of length at least three preserve these primitive readings. These prescriptions precede the single use of normprimes:product.

For the resulting scalar, the actual α point and alternation leave only the β,γ primary entry, now zero. Since B_E=0, the opposite finite first kernel vanishes. Therefore the first kernel of the finite group on the A side is its entire three-torsion. This is as far as the argument reaches at present.

## 4. Precise gap

Let D_A,D_B denote the finite three-primary obstruction groups. A zero primary entry on β,γ does not imply they are genuine. For example take

    D_A=(Z/9)²,        D_B=(Z/3)²,

with their standard alternating forms divided by 9 and 3, respectively. Use reduction modulo three as λ_A and multiplication by three as λ_B, up to the conventional sign. They are adjoint and compose to multiplication by three. Then K_B=0 and K_A=D_A[3] has dimension two, with identically zero restriction of the alternating form. This allows α genuine and β,γ mapping to a basis of K_A. The example concerns the finite-group inference, without an arithmetic assertion that these obstruction groups occur.

If two independent ordered scalar points on the same twist were obtained instead, dim K_A≤1 would force zero by alternation. An alternative would be an odd change of the relative local indices with the extra quadratic sign, enabling the two-dimensional scalar construction of positive-nu.md without a special tame place. Both remain to be justified here.
