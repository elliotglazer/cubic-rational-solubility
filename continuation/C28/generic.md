# C28. Exact generic ranks from four-label pencils

This gives a function-field test for the scope of [rank.md §§5–7](rank.md). It concerns the **first cube-class equations only**. The more restrictive geometric realization of an actual cubic surface, the higher Kummer digits, and arithmetic specialization can change the ranks. In particular the upper bounds below are not upper bounds over number fields at individual configurations.

## 1. Statement

Let X=M_{0,n} over C, n≥4, with distinct ordered labels on the projective line. Normalize three to 0,1,∞. Write K=C(X), and let L be obtained by adjoining the cube roots of all nonzero differences of finite labels. The nonconstant differences are independent modulo cubes by the individual valuations, so

    G=Gal(L/K) ≅ (Z/3)^{n(n−3)/2}.

The associated covering Y of X is finite étale. For each four-element subset I of the labels form the class D_I of the product of the six pair brackets [ij] within I. Here [ij] denotes the determinant of two homogeneous coordinate columns, so in the affine normalization the factors involving infinity can be ignored. The class modulo cubes is unchanged by projective coordinates: each column occurs three times and a common matrix contributes its determinant to power six. Equivalently if t is any cross ratio of the four labels then D_I is the class of t(t−1), by the three-term relation on brackets.

Take any intermediate field K⊂F⊂L. Let D be a product of integral powers of label differences which is **not** a cube over F. Put

    E_D : y²=x³−27D²/4.

Then the exact rank formula is

    rank E_D(F) = 2 · #{I : D_I = [D] in F*/F*³}.                 (1)

In particular the sign of a nontrivial character matters. A four-label pencil gives the indicated twist, not both it and the reciprocal twist. The proof below also shows directly that the only period directions of maps from Y to elliptic curves are obtained from the four-label projections. We only need n=5,6 for the applications.

## 2. A cocycle calculation for the upper bound

Use complex topology, Γ=π₁(X) and Γ₀=π₁(Y) with quotient G. For a nontrivial character χ of G, the χ period space on Y can be computed by crossed homomorphisms

    z(gh)=z(g)+χ(g)z(h),    modulo z(g)=(1−χ(g))a.

Indeed restriction to Γ₀ gives homomorphisms with z(ghg⁻¹)=χ(g)z(h) for h∈Γ₀, and every such homomorphism extends up to the indicated ambiguity by inflation–restriction. The positive-degree cohomology of the finite quotient G with complex coefficients vanishes by averaging. We use the deck convention in which a positive loop around a simple zero sends its chosen cube root to ζ times that root.

For a collision of labels i,j write χ(hᵢⱼ)=ζ^{wᵢⱼ} on a positive meridian. The weights are symmetric and sum to zero at every vertex, by moving that point once about all the others on the punctured sphere. They determine the character since the ordinary affine difference meridians already generate G. Let S be the support, consisting of vertices incident to a nonzero weight.

Choose k∈S and forget label k. This is a locally trivial fibration with fibre the sphere punctured at the other labels: on a small neighborhood of a fixed configuration one transports disjoint small disks around the punctures by homeomorphisms varying continuously with their centers. The image of the fibre group is normal in Γ by the homotopy exact sequence. Its restriction of χ is nontrivial. Hence a crossed homomorphism class is determined by its restriction to the fibre. Indeed after killing a principal restriction, vanishing on that normal image forces z(g)(1−χ(x))=0 for every g and every x in that image, by conjugation. Take x with χ(x)≠1.

Suppose the class is nonzero, and choose i,j different from k with wᵢⱼ≠0. Such an edge exists since nonzero weights have sum zero at every vertex. Realize h=hᵢⱼ by a positive full turn of that pair in a disk missing k and all other labels. Take standard fibre generators x_s for moving k around the labels s≠k, with xᵢxⱼ the boundary of the pair. The loop h commutes with x_s for s outside the pair, and with xᵢxⱼ. Moreover h xᵢ xⱼ commutes with both xᵢ and xⱼ. For the last assertion take a slightly larger disk containing k but no further labels, and use concentric circles for the inner pair and k. Rotating the three points together is the product of the two commuting turns, and is central in the braid group of this disk. Centrality follows by applying the circle action of rotation to each loop, giving a homotopy of the two orders of traversal. All these statements persist on passing to the projective configuration space.

Subtract a principal cocycle to set z(h)=0. Then z(x_s)=0 outside the pair, and z(xᵢxⱼ)=0 by commutation. At least one of z(xᵢ),z(xⱼ) is nonzero by the restriction argument. Commuting this generator with h xᵢ xⱼ gives

    wᵢⱼ+wᵢₖ+wⱼₖ=0.

The restriction has only one free value in this normalization. Hence the crossed homomorphism space modulo principal classes has dimension at most one. The triangle equality holds for every triple in S: use a nonzero edge in the triple and forget the remaining vertex. For a triple with no nonzero edges it is automatic.

If |S|≥5, fix vertex 1 and set tᵢ=w₁ᵢ for i∈S other than 1. The equations give wᵢⱼ=−tᵢ−tⱼ and tᵢ+tⱼ+tₖ=0 for each triple omitting 1. Thus all tᵢ coincide, and all weights on S are the same nonzero value. This is impossible. Indeed among the points other than k take two disjoint pairs, in disjoint disks, and choose the generators above so the paths to each pair avoid the other's disk. The two turns commute, so after setting the first cocycle value to zero the second is zero too. Every generator is outside one of the pairs and hence has zero value. This contradicts the nonzero restriction. For |S|≤3 the vertex sums force all weights zero. Thus |S|=4.

On four vertices the triangle equations give equal weights on opposite edges and three weights summing to zero. The character is therefore pulled back from the corresponding M_{0,4}, as is seen by comparing the weights of the three puncture meridians. Since this projection has connected fibres and surjects on fundamental groups, its nontrivial twisted H¹ of dimension one injects. The dimension on the four-point line also follows by assigning arbitrary values to two free generators and subtracting one principal parameter. Thus every such class is pulled back from this line.

When one of the three weights is zero, the class cannot be a nonzero period of a regular differential pulled back from an elliptic curve by an algebraic map. In fact the crossed homomorphism then takes a nonzero value on the zero-weight puncture loop: otherwise it factors through the cyclic quotient obtained by filling that puncture, with zero twisted H¹. Above the corresponding pair collision the third power of its meridian lifts to Y and still has nonzero period. This is impossible for an elliptic map, which extends across a general point of the lifted boundary by properness. Concretely one can restrict to a transverse punctured disk after the cubic base change there. The same vanishing applies to linear combinations of periods of such maps.

The remaining possibilities have all three weights equal and nonzero. The two characters on that four-set are the character χ_I of ∛D_I and its inverse. On the cyclic curve z³=t(t−1), the differential dt/z² extends to a nonzero holomorphic differential on the smooth compactification and transforms by χ_I. This is also the character of its pullback to Y. Its conjugate, an antiholomorphic differential, gives the opposite character. Both have nonzero periods, since a complete curve inside a compactification can be chosen mapping nonconstantly to this elliptic pencil. Thus each spans the corresponding period line by the preceding dimension bound. No nonzero period in the opposite line can come from a holomorphic pullback or complex linear combinations thereof. To see this directly, restrict to a smooth compactified algebraic curve on which the pencil is nonconstant and all the maps are defined generically. Such a curve is obtained, for example, by varying one label in the four-set, fixing generic distinct other labels and taking a component over that parameter line. On the compact curve the maps extend. A holomorphic differential cannot have the periods of a nonzero antiholomorphic one: pairing with the conjugate of the latter by integration gives zero for the holomorphic differential and a nonzero multiple of a positive area for the latter. This proves the claimed distinction of the two characters. If one also considers the trivial character, its periods descend by averaging to ordinary periods on X. They vanish on every collision meridian by the same compact extension argument, hence vanish identically since the puncture generators in the forgetful fibrations are collision meridians.

## 3. Passing to the elliptic twist

Write H=Gal(L/F). Over L the map from E_D to E_1 divides coordinates by T²,T³ for T³=D. Thus each point of E_D(F) gives a rational map Y→E_1 transforming under H by the character χ_D of T, acting on the first Weierstrass coordinate. Pullback of the elliptic differential therefore gives a period homomorphism of that same character. The construction adds under addition of points. Rational maps here are defined outside codimension at least two by properness, so the periods are well-defined on π₁(Y) by perturbing loops and homotopies off that subset. A map with all periods zero is constant, by restricting to a varying algebraic curve and using the compact elliptic target. Equivariance then leaves only finitely many constant values, since χ_D on H is nontrivial.

Decompose the periods under the full G by finite averaging. Each component is still a complex linear combination of holomorphic pullbacks from deck translates. By §2 only the χ_I with χ_I restricted to H equal to χ_D restricted to H can contribute, precisely the condition D_I=[D] over F. The complex dimension is at most their number r. The period homomorphisms have values in a fixed lattice of C, so in the space of evaluations on finitely many generators they form a discrete group. Thus their rank is at most 2r. Finite generation of the group of loops follows also inductively from the forgetful fibrations and the finite covering.

Conversely each such I supplies a nonconstant map to E_1 of the required character. Use the point of rank.md §5 with u=t,v=1, so D=t(t−1), then divide coordinates by the powers of ∛D as above. Its first-coordinate cube is −27t/(t−1)², a nonconstant function. This gives a point on the chosen twist over F because the restricted characters agree. Its periods and those after multiplication by ζ supply two independent rational directions. For different I these directions are independent by their distinct full characters. This proves (1).

## 4. Exact tables for the first cube conditions

Here are the nonzero twists in (1) for each formal first system, with their **multiplicities**. The generic rank is twice the displayed multiplicity. We use independent formal classes before imposing any further restrictions. The finite verification in pencils.py uses the simple rule that the class for a four-set is the sum of its six edge classes, setting the brackets with infinity to zero.

**Ordinary four-label system.** The five labels are x,y,0,1,∞, with [x−y]=0 and [x(y−1)]=[y(x−1)]=h. Take F by adjoining the two cube roots for these relations. In terms of the independent h,p,q of rank.md §6 the answer is

    −h once,     h±p once each,     h±q once each.

Thus rank.md §§2,6 find every forced generic pencil. In particular the reciprocal sign at the rational twist is essential.

**Auxiliary fourfold, extra elliptic norm +1.** For the six labels t₁,t₂,1,t₄,0,∞, the first four are cubes and the difference classes are in the table of rank.md §6, including l₁₂=l₃₄=−h. The multiplicities are

    −h three times,      h±p and h±q twice each,
    h±p±q once each, with independent signs.

All four cubic directions occur. No isogeny to a threefold or a scalar elliptic direction is imposed in this formal function field.

**Auxiliary fourfold, extra elliptic norm −1.** Use p,J,α of rank.md §7 and its classes on a,c,1,d,0,∞. The multiplicities are

    p three times,      −p twice,        −p±α once each,
    −p±J±α twice each, with independent signs.

In particular there is **no** generic pencil at −p±J. The missing fourth direction in the split rank test cannot be supplied by another algebraic point of this twist over the same generic first-equation field.

For the unequal first systems one composes the corresponding table with the quotient of the character space given by the additional zero movement. The same rank formula applies, adding multiplicities when entries coincide. The generic statements concern fields built by adjoining **all** cube roots of the imposed relations. They give no bound on rank jumps at particular number-field points.
