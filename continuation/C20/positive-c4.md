# C20. Keeping the full cyclic quartic action in the isolated positive regime

This is the local and graph part of a proposed comparison with C23. It needs no particular tame prime. Sections 6–9 give the working schedule with the removable prime, including arbitrary soluble tame collisions. The paired-order terminal argument in [C23/c4.md](../C23/c4.md) uses ordinary Schinzel for one irreducible polynomial. The manuscript's three-primary Tate–Shafarevich finiteness hypotheses remain in force. Sections 2–5 explain an alternative local schedule if a different terminal operation is available.

## 1. Data and target

Use the cyclic quartic realization of [descent.md](descent.md), with independent movement and geometric simplicity, and the isolated positive residue

    3 split in Q(z),      v₃(w)=2h−1>0,      |v₃(s)|=h,
    d=(s/c)³≡1 mod 3 at the embedding with v₃(s)=h.

Assume there is no ramification of either movement at a finite ordered place away from three. There may be tame triple clusters and central Frobenius.

Let χ be the cyclotomic sign. By descent.md (1), the residual plane representation ρ=χεR has image the rotations of order four, and is independent of χ. We now use ρ for the **plane representation**. The opposition remains zero. In detail, the generator of the totally real cyclic quartic acts as −J on this plane and conjugation as −I, with J the plane rotation of order four. The bottom representation is identified with the same ρ by the gluing B. The middle action is trivial. The joint image is (H₃⋊C₄)×⟨χ⟩ by the full H₃ over F from descent.md and the two independent characters. The plane movement r is a crossed homomorphism of type ρ, and the mark projects to Jr up to a fixed nonzero scalar. This follows over the common kernel by multisection.md §4, and descends since J commutes with ρ and averaging off the finite signs gives compatible representatives.

Let E² denote the definite pair, which is a signed permutation form of the two identical elliptic factors. Its two first graded kernels are ρ,χρ. The two mixed grades B,A have first kernels χ⊕ρ, 1⊕χρ respectively. This follows by the same λ-projections as positive-nu.md §2; the equality εδ=1 for the order-four generator leaves the middle unchanged. After passing to the ordering field the chosen basis identifies the plane metric with a common scalar, and the two first compressed actions agree through the gluing. The reference scalar is the Fermat scalar of descent.md, so the same coefficient C runs through all prescribed common cube classes. Use the choice of basis on the definite plane transported by B, whose inverse has only powers of two in its denominators. This is legitimate on all completed Kummer groups. The rotation J acts integrally at three on E², preserves every scalar local condition and commutes with the full signed action. Thus the scalar first groups are vector spaces over F₉=F₃[J]. The first group of concern contains F₉r, a single F₉ line. Its dual has type χρ because ρ is self-dual.

The following construction gives first groups

    A_{E²}=F₉r,       B_{E²}=0,       B_P=⟨t_e,(0,Jr)⟩,      A_P=0.

Here t_e is the torsion row from the ordinary middle kernel. The mixed plane of t_e is a nonzero multiple of r. Every local first plane projection Π equals the scalar condition D on the whole two-dimensional plane. There are no independent third-letter middle tests.

## 2. The completion carrying a nonzero cost

Use k₃ the unramified extension of Q₃ of odd degree f=3. Its sign-splitting field is H'=k₃(λ,i), with i²=−1, λ²=−3. The local character on the two plane axes is the same, ν=χκ where κ negates i. Let σ negate λ alone. Use C=λ in cube classes, represented already by 9 over Q₃.

Over H' the comparison, including h=1, is [positive-nu.md](positive-nu.md) §3. We record the descent carefully. The residue field has degree 2f over F₃. The scalar first image is the full σ-invariant space S in cube classes, the valuation line and all grade-two classes, of dimension 1+2f. For the isolated axis f₁ the mixed condition splits off exactly S. For the remaining coordinates (e,f₂) use L₂, as in positive-index.md §1. Its simultaneous σ-positive part has dimension 2+2f. Indeed the two limiting rows and the 2f small rows of positive-pair.md §2.1 generate this part. The other 2f independent rows from infinity project isomorphically to grade one on either coordinate, with negative σ action there. In particular the projection of the positive part to either coordinate is exactly S. Its pure f₂ part is one-dimensional with nonzero valuation on its generator.

In cube classes the local descent on both scalar axes is σ positive, κ negative. The mixed descent is σ positive and then κ positive on e, negative on f₂. This follows because the cube-class identification adds χ to the ordinary character on every coordinate. Thus the scalar first dimension is 2f: each plane coordinate retains exactly the κ-negative grade-two subspace of S of dimension f. On L₂ the rotation of positive-index.md (1) commutes with σ and anticommutes with the simultaneous action (u,v)↦(κu,−κv). It therefore makes the two κ-test eigenspaces inside the σ-positive part equal in dimension, contributing 1+f. The f₁ summand contributes f. Projection and taking these invariants commute by averaging. Consequently

    dim D=2f,        dim L=1+2f,        Π=D.

The nonzero local movement q on the transverse f₂ axis is of grade two and cannot be pure, by the valuation assertion above. The plane Jr is pure by the marking. The scalar torsion digit τ therefore has nonzero image modulo the pure middle E₀, using the t_e row. Both local first kernel invariant dimensions on the index sides are zero. Thus for f=3 we have (d_v(E²),d_v(P))=(6,7). The marking descends to k₃ from H' by restriction and corestriction of degree four. The line image after sign restriction is cyclic by positive-nu.md §3, so the old invariant sum contribution vanishes.

## 3. The remaining local choices and indices

Over Q₃ itself use C=4 and the sign-splitting field H=Q₃(λ,i). By positive-pair.md §2.2 and positive-nu.md §3 the split first conditions on all three entries are exactly U₂, with the actual marking even for h=1. Taking σ-positive, κ-negative classes selects the grade-two trace-zero line on each scalar coordinate. The positive middle selects [2]. Thus the plane is precisely D and the local indices are (2,3). The same choice over H itself gives a split direct sum and local indices (4,6) by the split square relation. The possible unramified center at h=1 pairs trivially with the unit τ, as in positive-nu.md §3.

At every old tame place use the full ordering algebra F/Q, of degree eight. At ordinary good places take C=1. Where there is a triple cluster take a **nontrivial unramified** scalar class on the split field. Here r=0 by tame.md §4, and the same section gives the actual marking, with one change in the proof: the scalar-twisted Frobenius on the rational inertia invariants is used. Its difference from one is invertible there by finiteness of local three-primary torsion on the twisted fivefold. The lifted marking has zero top so still belongs to the reduction of those inertia invariants by the argument there. No twisting of inertia has occurred. The scalar first condition is unramified. If the mixed inertia is trivial its first condition is unramified as well. Otherwise the normalized inertia is unipotent and the toric quotient Frobenius before twisting is one. In fact its eigenvalue has finite order by middlemore:away and is congruent to one modulo λ² by the vanishing of r, the opposition and the initial scalar digit. The new eigenvalue has difference of λ-valuation one from one. The argument of middlemore:away then gives the full unramified first condition. Explicitly, a rational torsion representative has image of denominator at most λ on the toric quotient, and inertia minus one is divisible by λ² on the lattice. Therefore its Kummer inertia has zero reduction. This exhausts the first condition by dimension. This choice removes even the extra projection from a split toric site. The scalar and central contributions to the old sum are unramified.

Take k totally imaginary of degree eight over Q, with completions k₃, Q₃ and H at three and the full split algebra as above elsewhere at the original prescribed finite set. Impose disjointness as in positive-nu.md §5. The global kernel contributions are zero on the definite pair and −1 on the mixed factor. Each complex place contributes −2,−3. Thus before other additions

    (d(E²),d(P))=(0,−1)+(6,7)+(2,3)+(4,6)−4(2,3)=(4,3).

At a fresh good negative place take χ negative, ρ=I, line component trivial, and scalar valuation one. Over its unramified quadratic sign field all first conditions are the ramified lines by division of kernel points. The two scalar axes and the mixed plane descend with trivial sign, so no ramified class survives. The mixed middle is odd, so the full ramified middle survives. Both local kernel invariant dimensions are two, giving (−2,−1). We reach

    d(E²)=2,       d(P)=2.

All these indices are in F₃ dimensions. The plane condition remains D. Include enough good unramified controls to kill the class groups modulo three after adjoining the two signs and the quartic. Include one additional good positive place with ρ=I and trivial lines for the initial scalar localization. As in positive-nu.md §5, the ordinary additive functional has no constraint on the joint line and sign quotient, since the movement representation has no trivial quotient. The fresh scalar valuation and scalar unit data are therefore compatible with one initial global scalar. At such a fresh place the ramified conditions are direct, and at further good places the unramified conditions are direct after taking signs. None changes the index or introduces a plane defect.

## 4. The middle selection and the F₉ cuts

Write V for the sum of recorded odd local groups, U for the sum of local ρ groups. Let Hχ⊂V and Hρ⊂U be the two relaxed images with orthogonal opposite images, initially injective by the class-group enlargement. Let D⊂U be the first scalar condition. Write L⊂V⊕U for the mixed B condition and E₀⊂V for the pure middle. We have just shown Π=D, hence dim L=dim E₀+dim D. The two index formulas give

    2=dim Hρ+dim D−dim U,
    2=dim Hρ+dim Hχ+dim L−dim U−dim V.

Consequently dim Hχ=dim V−dim E₀. Choose Hχ a complement to E₀ containing τ; this is possible by §2. Use the ordinary Grassmann switches of C23/nu.md §1 with χ positive and ρ=−I and pure order-two line component. The ρ and χρ groups have zero tame local cohomology there. Ordinary additive and χ readings are independent of this line requirement: the ordinary signs are independent of the rotation character, and over their common kernel the two movement readings belong to the irreducible module ρ, with center adjustable by their commutator. In particular the proof of the ordinary selection there applies verbatim. After eliminating these direct auxiliary sites the chosen Hχ and its opposite remain injective on the recorded set.

There is no need for a general F₉ Grassmann theorem. If the scalar B group is nonzero, the scalar A group contains F₉r properly by the index. Choose one old class X outside F₉r on A and one nonzero old class Y on B. Select a fresh good prime q with

* χ positive, ρ=I, lines trivial;
* every old ordinary additive evaluation zero on the full group supported on all old sites, and τ(q)≠0;
* nonzero evaluations of both X and Y.

Indeed on the subgroup of the two signs and rotation the maps of X and r have type ρ and are independent over End(ρ)=F₉. Their joint image is full on the splitting subgroup by semisimplicity of the quotient of order eight, irreducibility and restriction injectivity. Here “splitting subgroup” means the kernel of χ and ρ, before fixing the line action. The map of Y has distinct type χρ. Neither irreducible representation contains the ordinary characters, so the ordinary choices and the two nonzero evaluations with r=0 are compatible. Multiplication by a commutator of two elements of the common sign kernel dual to the independent movement coordinates adjusts any remaining central value without changing these readings. This is a finite Chebotarev prescription.

Take a scalar switch ramified just at q outside the old set and trivial at that set, by the full old additive vanishing and Poitou–Tate. The ordinary middle groups remain frozen by the one-prime argument of middlefour.tex:175–200, since τ(q)≠0. The ρ scalar side has a simpler description. The images at q of the old scalar groups fill both unramified planes: the F₉ multiplies of the nonzero evaluations of X and Y exhaust each two-dimensional plane. A global scalar class on either side meeting all old conditions and relaxed at q must pair trivially with the full opposite old unramified plane. It is therefore still unramified at q by local duality. The new ramified scalar line in each coordinate intersects this unramified plane trivially, so the new condition is precisely vanishing at q on each old scalar group. This removes one F₉ dimension from each and gives no new class. The scalar line need not be prescribed in its unramified coordinate. The movement is retained literally. These steps also use the direct mixed conditions at q since the lines are split and the scalar is ramified.

Iterate through the finite initial B dimension over F₉. We obtain

    A_{E²}=F₉r,        B_{E²}=0.

The argument for the ordinary images first imposes the direct conditions at every such switch. On the old coordinates Hχ is still complementary to E₀. Since Π=D the mixed B plane of any first class is therefore in F₉r, and its middle is unique because Hχ∩E₀=0. Conversely both t_e and the first marked plane (0,Jr) occur. Their planes span F₉r over F₃, proving the asserted mixed first groups by d(P)=2. Moreover any middle test for the last letter must belong to Hχ^⊥∩E₀^⊥, which is zero by complementarity. Any test with zero middle already vanishes since Π=D.

## 5. Interface for a terminal ordered point

The remaining requirement is one terminal ordered point on the scalar pair of first class r, with a single scalar, preserving the bounds just obtained and matching the second letters of the recorded actual comparisons, up to the common frame changes. It suffices to have the standard third-letter torsion ambiguity of middleaxis:ordered, with directly compatible comparisons at the fresh sites. All scalar rotations then act on genuine Kummer classes. A single such point gives all of F₉r, and the last plane shifts corresponding to it are genuine.

For a terminal change preserving the first spaces and the complement on the recorded set, the mixed A finite first kernel is zero. The B first kernel is thus the full three-torsion by composition and has dimension at most one since t_e is torsion. Under the finiteness and alternating assumptions this gives zero. Both mixed obstruction groups are then zero. The middle equation in middlelocal:prescribed is soluble by degree-two injection and the actual comparisons. Its last local corrections globalize with no tests by §4. Global rotations on the scalar pair commute with the order-four action, so the genuine graph inversion of scalarassembly.tex gives the marked first Kummer, then a point over k and finally over Q by the prime-to-three degree theorem. This conclusion is conditional on the terminal input just described.

## 6. A second schedule including the removable negative place

The ordering argument under investigation by C23 can need a removable negative place, so we give a different schedule. It applies to **all h≥1** and is independent of whether the zero-defect ordering input of §5 becomes available. The same scalar pair and representation are used. Here the scalar first group may have an extra F₉ line. Its genuineness is not needed. This is different from the unsuccessful extra scalar argument of positive-all.md where the additional class itself was required genuine.

Put D₀=Q₃(λi), the fixed field of the simultaneous involution θ=σκ on H, and D' its unramified cubic extension inside H'. The local plane character is trivial on both D₀,D', and χ remains unramified negative. Take k totally imaginary of degree sixteen over Q, with the following algebras at three:

* one D' with C=λ (represented by 9);
* five copies of D₀ with C=1.

Use twice the full ordering algebra at the old tame places, with the same prescriptions as §3, and impose disjointness as there. Let D⊂U denote the entire two-coordinate scalar condition, and L⊂V⊕U the mixed B condition. Write

    Π=π_U L,        E₀=L∩V,
    a=dim Π/(Π∩D),       z=dim D/(Π∩D).

All dimensions are over F₃ unless indicated otherwise. The following table gives the local contributions above three, subtracting the local degree from the index of E² and three halves that degree from the index of P. These adjustments cancel the complex places on the field k.

| site | multiplicity | dim D | dim L | adjusted E² | adjusted P | a | z |
|---|---:|---:|---:|---:|---:|---:|---:|
| D' | 1 | 6 | 10 | −2 | −1 | 3 | 0 |
| D₀ | 5 | 6 | 6 | +2 | +1 | 0 | 1 |

At D₀ the computation is positive-pair.md §2.2. The isolated axis is full in the plane. The opposite axis retains q and the unramified line, losing [ζ], while the pure middle is the line of [2]. The marking is wild-isolated.md. In particular τ=0 at every missing axis.

At D' apply §2 over H' of residue degree six. In cube classes use the θ-negative part on the plane and θ-positive on the middle. The scalar S is σ-invariant, so its θ-negative part has dimension three. On the (e,f₂) pair the θ-test selects half the full dimension 14 by the rotation of positive-index.md, giving seven. Its pure middle has dimension one: the pure middle line over H' has nonzero valuation by positive-pair.md §2.1, and θ preserves valuations, so this line is positive. Both statements on pure generators hold over H' by exactly the degree-six calculation in positive-nu.md §3. The projection on f₂ thus has dimension six, containing the scalar three-dimensional subspace by taking θ-parts. The isolated f₁ contributes exactly three more to L. Hence dim Π=9 and a=3. The plane r is still not pure by the valuation test on f₂ q. This makes the middle torsion τ independent of E₀. The actual marking descends from H' by restriction and corestriction. At either D₀ or D' the invariant kernel dimensions on E² and P are two and two, giving the displayed indices. Notice that D' is a signed extension with θ still present. Replacing it by the full split H' would change all these dimensions.

At good finite places prescribe two decrements of the kind in §3 with χ negative and ρ=I, and one **removable** place r₋ with χ negative and ρ of order four pure on the lines. Use scalar valuation one on all three, with zero comparisons. At r₋ the local cohomologies of both ρ and χρ vanish. Indeed the Frobenius on the plane has eigenvalues of order four, so neither unramified nor inertia readings can occur. This persists for higher scalar precision by exact sequences. On the middle, χ is negative and the prescribed ramified scalar keeps precisely the odd ramified line, giving local indices (0,+1). One can check this after passing to the unramified extension of degree four splitting the signs and projecting. The line image at r₋ has order four and the marking is zero after choosing a compatible origin. At all three places the projected plane equals D. After the usual good class group controls and the one extra positive prime for scalar approximation, we have

    (d(E²),d(P))=(0,−1)+(−2,−1)+5(2,1)+2(−2,−1)+(0,1)
                  =(4,2),
    a=3,      z=5.

This arithmetic accounts for r₋ before it is removed. All initial choices are allowed by the full independent signs and Chebotarev as in §3.

## 7. A rank improvement over F₉ with only one controlled slope coordinate

Write Hρ,Hχ for the relaxed recorded images as in §4 and use N=dim U, m=dim V. The index and projection formulas give

    dim Hρ=N−dim D+4,
    dim L=dim E₀+dim D−z+a,
    dim Hχ=m−dim E₀,
    dim Hρ+dim Π=N+2.

Choose Hχ complementary to E₀ containing τ by the ordinary Grassmann selection at positive χ and ρ=−I in §4. We claim we can also get

    Hρ∩Π=F₉ r.                                              (4)

The aim is an exact intersection over F₃; the subspace Π need not be F₉-linear. The inclusion on the right follows from torsion and the marked row locally. Keep these actual characters throughout.

Suppose instead that x∈Hρ∩Π lies outside F₉r. Choose an F₉-linear functional F on Hρ with F(x)=1 and F(r)=0. Since dim Hρ+dim Π=N+2 there is a vector w outside Hρ+Π. We describe an exchange giving the new recorded relaxed image

    ker F  +  F₉(w+t x),                                      (5)

where the real part of t in F₉=F₃+J F₃ is arbitrary after an unknown imaginary part has been fixed. The ordinary pair Hχ,Hχ^⊥ is to be unchanged, and all previous auxiliary conditions are retained.

Let Σ include the recorded and previous auxiliary places. Use a new good prime q where both signs, rotations and lines split. Normalize the two-dimensional residue space as F₉, and impose the following Frobenius readings:

1. The ordinary additive group unramified outside Σ has evaluation zero. Also τ(q)=1.
2. The full ρ evaluations extend F on the current relaxed ρ group (identified with its image by injectivity).
3. On the full χρ group unramified outside Σ prescribe the evaluation giving, on pairing against inertia 1 at q, the negative of the recorded pairing with w.

The third prescription is possible because every F₃-linear functional on a vector space over F₉ is obtained by composing an F₉-linear functional with a fixed nonzero F₃-linear map F₉→F₃. To see this use an F₉ basis: on each entry multiplication by the two-dimensional field followed by that map gives the full dual. This applies to the perfect local pairing with the chosen inertia vector. All three prescriptions are compatible by the independence and central adjustment in §4.

Poitou–Tate gives a global ρ class X with residue 1 at q, recorded value w, zero at previous auxiliary sites and unramified elsewhere outside Σ,q. Its unramified reading s at q may be any element of F₉. There is also an ordinary odd switch ξ_q of residue one, zero on Σ and unramified outside Σ,q. We need the local scalar graph at q to have an arbitrarily adjustable **real** slope. To obtain this, use exactly the compensating site of C23/nu.md §1: choose a further good t₀ with χ positive and ρ=−I pure on the lines, killing all ordinary additive evaluations off Σ, with

    τ(t₀)=0,       ξ_q(t₀)=1.

Find an odd switch ξ₀ of residue one there, zero at Σ, unramified elsewhere, with ξ₀(q)=l for any prescribed l∈F₃. This is the same Poitou–Tate argument with one additional ordinary additive class X⁰ ramified at q. Such a class with residue one exists by the killed class groups. Its evaluation at t₀ may be chosen freely by its private ramification and independence from the opposite-sign ξ_q. This is the one extra condition for ξ₀(q)=l. As in C23/nu.md (3), the additive residues at the two sites obey the nonsingular system with rows (1+l,−1) and (−l,1). Therefore the ordinary relaxed images and injectivity are unchanged, with the new scalar τ+ξ_q+ξ₀. At t₀ both ρ-cohomologies vanish. The use of a pure involution is compatible with the ordinary readings by the same finite-group argument as in §4.

At q the scalar plane now has a common slope s₀∈F₃ in unramified versus inertia coordinates, varying through all F₃ as l varies. Any new ρ class is x_old+bX with x_old old and b∈F₉ by its inertia reading. It obeys the local condition precisely when

    F(x_old)=b(s₀−s).

This is (5) with t=s₀−s. It is injective since w∉Hρ. The dual map remains injective as well: a dual class zero on the recorded set pairs at q against the old relaxed classes whose F evaluations fill F₉. By reciprocity and orthogonality at previous switches it has zero residue at q. It is then old and zero by the previous injectivity. Thus the exchange can be iterated.

It remains to check the real freedom suffices. Work modulo Π+ker F. The row x has zero image there, and write u for the image of Jx. The old two-dimensional summand F₉x had image of dimension zero or one. For t=A+JB the two new columns have images

    w+B u,      Jw+A u.

By choice w is outside the span of u. If u=0 the first new column already increases rank. If u≠0 the first column is independent of u, so at most one of the three A can make the second lie in the span of the first. In either case the rank of Hρ modulo Π increases. The process terminates at (4).

There is now a unique mixed middle for each admissible plane since Hχ∩E₀=0. The two rows t_e,(0,Jr) realize the entire plane space in (4), so

    B_P=⟨t_e,(0,Jr)⟩,      A_P=0.

The mixed last-letter middle tests vanish since Hχ+E₀=V. We require no description of Hρ∩D beyond the genuine F₉r to be supplied by one ordered point. In particular the extra two dimensions called for by d(E²)=4 impose no genuineness requirement on unknown scalar classes.

## 8. Terminal interface with the removable place

A sufficient terminal operation takes the old scalar good at r₋, changes it by a specified ramified ratio at one new site p with χ positive and ρ=−I, and introduces just one further ramified site q with χ negative and ρ of order four. Both scalar coefficient groups have zero local cohomology at all three places. Thus the plane group transfer is literal. For the ordinary middle use C18/one-prime.md §1 with τ_i=τ. The positive site is chosen to kill the unrestricted ordinary additive classes and to detect τ. At q the line image of a lift of order-four rotation may still have a central or movement component. To use the direct comparison there, require that this element itself have order four, equivalently that its fourth power be trivial on the lines. This condition must be verified by the ordering argument, or replaced by a direct local calculation. Merely knowing the two signs is not in itself a proof of that assertion.

Under these conditions impose the direct sites first. The recorded plane intersection and middle complement persist by the two transfers. An actual ordered scalar point of class r, with the prescribed old second letters, supplies also Jr via the rotation. At every defective site C=1 and τ=0, so the matched first division gives equality at the third letter after restriction to the sign group by middleaxis:ordered on the two actual coordinates. At the other sites a third-letter ambiguity by a multiple of the scalar torsion has a compatible mixed middle shift by division of the plane kernel point over the splitting field. These assertions descend by averaging; the sign-restricted plane comparisons use one and the same scalar identification. At the fresh sites the zero plane cohomology and trivial lines after sign restriction give the comparison. Thus local matching is obtained with the fixed genuine scalar continuation. The vanishing of the middle tests in §7 now suffices, and the finite groups and degree descent conclude as in §5.

The orders required in [C23/c4.md](../C23/c4.md) §1 have individually defined axes at every nonsplit cyclotomic completion where special orders occur. Indeed the places D₀,D' and the good decrements have trivial plane character. The exceptional case r₋ needs only a good scalar with no special orders. Other good places added to the polynomial support use unramified membership. Every old tame completion requiring special orders contains the full ordering field locally. At the positive corrective primes used to adjust the two quadratic signs only the old scalar condition is retained. These checks apply just as well to §9. This schedule and the earlier one are alternative local inputs. Only one ordering operation and one scalar are required for the chosen schedule.

### The central check at the unknown q

In fact the indicated order-four condition follows from the ordered point and the recorded local comparisons. Use the invariant alternating form J on the rotation plane, normalizing the mark so that

    dδ_J=rᵗJ∪r.

This holds over the whole base as the middle cocycle equation for the mark in the graph, after normalizing the chosen complement. The invariant form is well defined since every matrix of ρ has determinant one. For the actual scalar pair lift (r,Y) use

    Θ=YᵗJ∪r−τ∪δ_J.

This is a closed χ-coefficient cochain from dY=−τ∪r. Its invariants may be tested after restriction to the two sign fields, whose total degree divides eight and is invertible modulo three. At the recorded sites it is the alternating linear combination of middlestart:Brauer terms, insensitive to common changes of scalar frame by the coboundary calculation there. The invariants vanish individually: the line image after sign restriction is noncentral cyclic on D', at D₀ the possible extra center is unramified and τ=0, and at tame toric sites both τ and the possible center are unramified with r=0. At the controlled direct sites, the sites with pure order-two or order-four line components, and at p,r₋ the lines split on the sign group. All further good unramified places have unramified representatives.

At q take the unramified extension of degree four. The fourth power of its base Frobenius has zero movement since I+ρ+ρ²+ρ³=0, so it is at worst central, and r is zero on this sign group. Thus the only invariant is that of −τ∪δ_J. The first factor has nonzero inertia since the scalar has new valuation one modulo three, and the second is unramified. Global reciprocity therefore forces δ_J to vanish on the fourth power. It detects the entire center, since on commutators of positive elements the differential gives −2r_gᵗJr_h, nonzero for some pair. This proves the required order condition without separately prescribing a nonabelian Frobenius. The marking is trivial on the sign group there, and the local comparison and direct condition of §8 follow.

## 9. Including arbitrary soluble tame collisions

The schedule with the removable place in §§6–8 also works **without the unramified tame assumption of §1**, provided the local criterion of tame.md holds at all ramified movement collisions. This extension uses the same terminal input.

For each rational prime of noncentral tame inertia take initially one copy of the ordering algebra F/Q. Its individual completions are split for all signs and have the cyclic comparison of tame.md §2 with nonzero scalar inertia. The first condition in middledirections:coupled contributes a=1, z=0 at each such completion. Let A be their total number, known before choosing the working degree. Their local indices are zero, the old invariant is zero by noncentral cyclicity, and the projected planes contain D.

Take a sufficiently large working degree n≡8 modulo 24 over Q, with the same disjointness and no real places. At each selected tame prime the remaining degree n−8 is a multiple of 24. Fill it by triples of the ordering algebra in the following sense: over **each** of its local factors take the totally ramified cubic adjoining the collision radical, as many times as necessary. This kills the movement and the line action by tame.md §2. A ramified scalar on these fillers has direct conditions and the zero comparison. At other prescribed tame primes take n/8 copies of the ordering algebra as in §3. This ensures the number A does not grow with n.

Above three take the single D' of §6 with C=λ, then 5+A copies of D₀ with C=1. Fill the rest with D₀ with C=4, possible for n≥16+2A. This last type is direct and has adjusted indices zero by positive-triple.md §3. Take 2+A good decrements with χ negative and ρ=I, together with the one removable negative place r₋ of §6. The arithmetic becomes

    (d(E²),d(P))=(0,−1)+(−2,−1)+(5+A)(2,1)+(2+A)(−2,−1)+(0,1)
                  =(4,2),
    a=3+A,        z=5+A.

All equations in §7 persist exactly. At every defect the scalar is C=1, and at the new coupled sites Π contains D. The proof of the central condition in §8 gains only noncentral cyclic or line-trivial places. The terminal order, once supplied, therefore gives the comparison for the full isolated positive residue family. This argument has a stronger prime-value input than the two-sign approaches in positive-nu.md and positive-triple.md.

## 10. Exact residual finiteness hypothesis

Use the terminal construction of [C23/c4.md](../C23/c4.md) §§1–8. In the proof using §§6–9 above, **no elliptic or definite-pair Tate–Shafarevich finiteness hypothesis is needed**. There is also a precise dichotomy for the mixed factors at every terminal prime. Write P_A and P_B for the domains of the uniformly denoted λ-isogenies in grades A,B, and D_i for their three-primary Tate–Shafarevich groups. The following argument has the same Kummer convention as paper/fano.tex:435–454.

The mixed first groups have dimensions 0,2 in grades A,B. Their kernel modules have invariant dimensions 1,0 respectively. In B the first torsion row t_e is nonzero because its projected plane is a nonzero multiple of r. It follows that

    D_A[λ]=0,        D_B[3]=D_B[λ],        dim D_B[3] ≤ 1.

Indeed λ_B sends D_B[3] to D_A[λ]. The Kummer exact sequences also give

    P_B(k)=λ_A P_A(k),             P_A(k)[3]=P_A(k)[λ_A]≅F₃,
    P_A(k)/λ_B P_B(k)=P_A(k)/3P_A(k).

The second equality uses P_B(k)[λ_B]=0. Thus the common Mordell–Weil rank is exactly 1−dim D_B[3]. If the groups are modeled up to prime-to-three isogeny, the statements on rational points apply to their three-adic completions with the same proof.

A three-primary torsion abelian group with at most three elements killed by 3 is cyclic of finite order or the Prüfer group Q₃/Z₃. Indeed its subgroup killed by each 3ⁿ is finite by induction, mapping under multiplication by three to the preceding one with kernel of order at most three. It is cyclic by the one-dimensional bound. An unbounded chain gives exactly the Prüfer group. In the finite case the perfect alternating pairing on D_B from the principal polarization forces D_B=0, as in fano.tex. Then D_A=0 by injectivity of λ_A. In the infinite case λ_A D_A contains 3D_B=D_B, so both groups are Prüfer. Consequently the only alternative to the mixed rank-one conclusion of this argument is the simultaneous rank-zero, corank-one case.

In particular it suffices to assume three-primary finiteness for **one** of the two mixed factors at **one** successful terminal prime. Under an infinitude of the prescribed prime values, failure of the conclusion would force the exceptional case at every such prime. Neither statement requires prior finiteness on the original fivefold. Once D_A=D_B=0 all the mixed Selmer lifts are genuine, the scalar lifts used are already actual points, and the last step of scalarassembly.tex:388–437 uses only the torsion-free Tate quotient of the ordinary global Kummer sequence.
