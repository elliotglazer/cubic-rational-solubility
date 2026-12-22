# The split residual plane, equal lengths

Use the notation and hypotheses of result.md §§1,10, allowing D≡−1 mod 3. All conclusions concerning the global method retain the paper's hypotheses. The first observation below concerns the actual graph of the fivefold and does not use a principally polarized realization. In particular no geometric identification of a possible toric direction is needed. This removes the away-from-three obstruction noted in sextic.md §7.

## 1. Away from three, the split plane is harmless after a local choice

Work after the prescribed original tangent direction and sign base changes, at a finite place away from three. Use the split-sign coordinates of middledirections:coupled. Denote the scalar first character by τ and the opposition by ρ, the two additive characters by r, and the plane metric by G, normalized by the middle norm. Thus the positive first digit on the threefold P after removing the scalar is

    N = ( ρ      −rᵗ    )
        ( −G⁻¹r   0     ).

Let D_v be the scalar local condition, Ξ,Π the pure and projected plane spaces. At every original place one can retain or replace the scalar and the compatible marked Kummer lifts, preserving each local invariant of middlestart:Brauer, such that

    Ξ ⊂ F D_v ⊂ Π

and the discrepancy conclusions of middlemore:away hold. No change of completion degree or line data is made. New scalar choices are **local prescriptions for the one global twist**. In particular the split-sign local indices are unchanged.

Here is a proof. Use R for inertia on P divided by the common scalar, and Q for Frobenius including the scalar. The scalar-normalized R is an actual representation on inertia because the reference elliptic curve has good reduction here. It is unchanged under simultaneous twists.

* For ramified r the noncentral inertia calculation in result.md §1 applies before the auxiliary extensions, using the support-two marking. The normalized R has two primitive eigenvalues counted with multiplicity and a fixed direction. This persists if r is still ramified after base change. Thus the two nonzero eigenvalues of N(I) are nonzero in the residue field by division by λ. Their product is −r(I)ᵗG⁻¹r(I), so this quantity cannot vanish. In particular the two columns G⁻¹r(I), Jr(I) are independent. These are exactly the uses of anisotropy in the ramified case of scalaraway:all and middlemore:away. Keep the old scalar and comparison.
* Suppose r is unramified but τ is ramified. Then r=0, since a ramified scalar line cannot contain a nonzero unramified character. Plane division by the kernel points gives Fτ=F D_v in Π, hence Ξ⊂F D_v by duality. Keep the old comparison and apply the r=0 argument of middlemore:away.
* Now suppose r and τ both unramified. The line action is unramified as well. We justify this assertion below. Thus all old invariants of middlestart:Brauer vanish, by the noncentral cyclic case of middlestart:unram or the central formula −τ∪z with both factors unramified. We can prescribe a nonzero unramified scalar digit t instead if desired, provided we supply the actual comparison. In the central case the invariant stays zero, and in the noncentral case it stays zero by the same lemma.

To see that inertia is trivial on the lines, recall R≡1 mod λ and all its eigenvalues belong to μ₃ by the integral digit argument of scalaraway:all. Put a=ρ(I). If a=0, R is unipotent with (R−1)²=0 by semistable monodromy, hence rank(R−1)≤1. Here R≡1 mod λ². Its second digit is skew-adjoint and rank at most one, so zero. If a≠0, split off the simple nonzero eigenvalue of (R−1)/λ integrally by Hensel. Its line projects to e modulo λ and is unimodular. The complementary lattice is unipotent with R≡1 mod λ² on it, hence R≡1 mod λ³ there by the same skew-rank argument. The projection onto the first eigenline has plane-plane block divisible by λ² by orthogonality. In both cases R has plane-plane block 1 modulo λ³, and off-diagonal blocks divisible by λ². In the graph lattice

    T = {(m e+λ⁻¹p, λ⁻¹p+λd)}

these statements give identity modulo λ on T. Faithfulness on the lines gives the assertion.

If a≠0, the first Frobenius digit commutes with diag(a,0,0) by the tame relation, hence r=0. The line image is central and unramified. If nontrivial it gives a nonzero unramified middle character δ_J by middlestart:unram. The given local marked lift on P has first row (δ_J,0), and the middle torsion row is (τ+ρ,0). Their Hilbert pairing is nonzero since τ+ρ is ramified. This contradicts the local Lagrangian property. Therefore all lines split. Use any nonzero unramified t, with comparison from a fixed line. Plane torsion gives F D_v in Π as above and middlemore:away applies for r=0.

Suppose a=0. Inertia is now unipotent. If R=1, the unramified mark admits all lifts by good reduction, and one can take a nonzero unramified t. Assume R≠1 and let w span the primitive saturation of im(R−1) in the lattice of P. It is isotropic and the fixed lattice is w^⊥. In particular the plane part w_F is primitive, since e has unit norm. This allows w to be entirely in F on reduction, which is the issue for a split plane.

The Frobenius preserves the axis of w, so modulo λ its normalized first digit N(Fr) preserves the reduction of this axis. In particular

    w_Fᵗ G Jr(Fr)=0 .

Indeed when w_e≠0 modulo λ the plane equation gives G⁻¹r(Fr) proportional to w_F. When w_e=0, the middle equation gives r(Fr)ᵗw_F=0, and w_F is isotropic in a nonsingular binary plane, so again G⁻¹r(Fr) is proportional to w_F.

For any unramified scalar twist the rational image of inertia minus identity on the fivefold has primitive generator (λw,0), whose graph coordinates are (λw_e,λ²w_F,−w_F) in order (m,p,d). The fixed lattice T^I is its perpendicular. The displayed identity implies that the marked value η(Fr), with top Jr(Fr), lies in the reduction of T^I by unimodularity. Lift it to y∈T^I. Frobenius Q_J minus identity is invertible on T^I[1/3] since local rational three-primary torsion is finite. Solve (Q_J−1)x=y in this space. The local point x mod T has unramified Kummer cochain (g−1)x reducing to the mark on inertia and Frobenius, hence on the full group. This supplies the genuine lifts through all needed lengths without adjoining an unramified cubic.

Finally choose the unramified scalar t≠0 so that the eigenvalue θ of Q on the rank-one quotient of P by P^I has θ−1 of λ-valuation one. This is possible since its first digit changes additively with t, leaving at most one forbidden value. With t≠0 we already have F D_v⊂Π by plane torsion. Every local Kummer through length two on P is now unramified by the θ≠1 argument of middlemore:away. Explicitly (Q−1)x integral bounds the denominator of x in the quotient by λ, and R≡1 mod λ³ gives (R−1)x≡0 mod λ². The unramified Kummers exhaust unramified classes by the local cardinality there. For r≠0 both trials are unramified, so there is no discrepancy, and for r=0 the original argument applies.

The replacement occurs before all choices of the global scalar, graph and ordered letters. The original tangent family is used to assert the initial sum in middlestart:sum and to exclude nontrivial center in the a≠0 case above. Since the replacements preserve each invariant, this use of the original family is legitimate. The replacement comparisons are actual torsion lifts, exactly as in middledirections:coupled, so their ordered divisions can be used in middlestart:order. The supplementary places away from three of the draft are either coupled in nonisotropic directions, or line-split with prescribed ramified scalars, or good places. They require no modification.

## 2. Remaining issue

This does not provide the original and auxiliary local calculations at three. In particular a split metric can give h_a>z_a on an isotropic line there, and the single-axis discrepancy argument must be checked separately. The above may be used regardless of any chosen branch-label model at three.

## 3. A six-label triple test at three

Work under sextic.md §§1,7 over K₃=Q₃(ζ), with the transported sign on the genuine P. Write w for the incidence vector of a triple of labels, as a class in W. If an edge of the geometric tree separates it from the other three, **w belongs to the original plane F**, at any positive edge length. In particular up to taking the complement the triple is (a,d,0) or (b,1,0). The same argument strengthens the sign test of sextic.md §3 when m≡1.

First w is perpendicular to the auxiliary E by the valuation test of sextic.md §7. Choose a coordinate putting the interior triple in the maximal ideal and the other labels at 1,t,∞ with t a unit. If the exterior labels have a close pair at the outer end of the separating edge, use this pair at 1,t, so t reduces to 1. Otherwise the three exterior labels are in separate residue directions, t reduces to −1, and any one of these three may be used as pole. These coordinates can be taken over K₃ by scaling by a difference of actual labels.

Use an extension H Galois over Q₃ of three-power degree over K₃ trivializing all fixed coefficients in these finitely many coordinate choices, and the original scalar coefficient, modulo cubes. Enlarge by a totally ramified cubic and its conjugates if necessary. The integral depth of λ is e, odd. Over the fixed field of an involution use one simultaneous scalar twist making the coefficient c have valuation −1 modulo three. This tests a local representation after base change. It is independent of the final global twist.

With the five finite labels tᵢ write T=1/u and B(u)=∏(1−tᵢu). The equation at this pole asks that c u B(u) be a cube. For every positive k≡1 mod 3 choose z with v(z³/c)=k and arbitrary nonzero leading residue, and set b=z³/c. Solve u B(u)=b near zero, obtaining

    u=b+(Σtᵢ)b²+O(b³).

Relative to a point sufficiently close to that pole the first row is π([1−tᵢu]), with π the projection along constants onto the sum-zero five-coordinate model of W. The common −[u] cancels and the reference has zero projected row. All power series here are integral. At k=1 these rows have leading vector π(−tᵢ). In the close-pair case, tᵢ reduce to (0,0,0,1,1), so this gives w. In the separate-residue case these leading vectors are the differences of the exterior pairs as the pole varies. They span w since the sum of the three exterior basis vectors is a sum of differences in characteristic three. Thus after projecting to P we have rows with arbitrary leading residue times w at depth one.

At k=(3e−1)/2, also 1 modulo three, add the two rows using b and −b. Their leading vector at depth 3e−1, up to a nonzero common factor and the square of the leading residue, is

    π(−2 tᵢ Σtⱼ − tᵢ²).

In either residue pattern this is a nonzero multiple of w, since the two exterior entries agree and are nonzero. The squares span the residue field additively, for instance by taking differences of squares. Hence the projected first space on P contains all the indicated leading residues on both complementary grades, with no lower terms.

The sign acts semilinearly on the actual local Kummer image of P for this twist, with e and F having opposite signs. Pair the depth-one rows with the sign-translates of the depth-(3e−1) rows. The complementary unit grades have perfect Hilbert pairing as in result.md §2, so isotropy implies (w,sw)=0 for the residual sign s. Write w=w_e+w_F. The vector w is isotropic and orthogonal to E. Therefore (w,sw)=0 forces w_e=0, proving the assertion. This calculation does not require any prescribed action on the auxiliary equation.

## 4. The first movement at three

Use H=[d], α=x−y with x=[a−b], y=[1−d], and p=[a−1] as in sextic.md §7. There is a useful consequence of the tame point test. Under local solubility at all primes away from three, α belongs locally at three to the line of Z=[ζ]. Indeed every tame prime ramifying in α has inertia only in this direction and distinct nontrivial roots. To see this, the plane axes f,g have norms −1,+1 before dividing by the middle norm −1. The product of the two nonzero digits is −uᵗG⁻¹u in the notation of §1. For u with both entries nonzero this would vanish, impossible. For a nonzero first entry alone the product is −1, so the digits are distinct. By C20/determinant.md §§1–4, three is a cube at each such tame prime. Apply its principal-idèle argument just to α. On K₃ the local additive characters form the anti-invariant plane of unit grades one and three. Those annihilating the rational uniformizer have dimension one and contain Z, the local cyclotomic cubic character. Equivalently, the local cubic Hilbert symbol of ζ with 3 is trivial by the norm of 1−ζ₉, or by the Steinberg relation for 1−ζ and its conjugate.

**Claim.** The local movement has rank at most one. More precisely, either α=0 or α=±H≠0, p=0, and the six labels have a separating triple as in §3 with gap at least six in the original depth v(λ)=1. If H=0 the whole movement vanishes. The case α=H=0 is allowed.

Here are the details. Put X=a, Y=d/b. Both are cubes. In the local cube-class group the equations of sextic.md §7 become

    [X−1]=[Y−1]=p,       [d]=H,
    [X−d]=[Y−d]=q=−p−H,
    [XY−d]=x=q−α,        [1−d]=y=q+α.                 (4.1)

Here p is invariant, α and H are anti-invariant. Use integral depths v(λ)=1. Cube units are exactly ±1 modulo λ⁴. An anti-invariant class has valuation zero modulo three. An invariant unit class is a multiple of [2] and if nonzero has exact grade two. A unit of exact depth three relative to ±1 gives a nonzero unramified class.

First suppose H ramified. For t=d/u with u=1,X,Y,XY we have [t]=H. At positive or negative valuation (necessarily multiples of three), the grade-one part of [1−t] is respectively zero or that of H. At valuation zero and residue −1 its grade-one part is −H at that grade, by 1−t=2 plus the variation from −1. At residue 1, v(1−t)=1.

If v(p)≠0 modulo three, both X,Y are near one with differences of depth ≥4 and d is near one with v(1−d)=1. In fact the two internal depths v(X−1),v(Y−1) are at least five since they are −1 modulo three by (4.1). Thus x=y and α=0. If v(p)=0 modulo three, the grade-one part of q=−p−H forces d/X and d/Y to be units with residue −1. This puts v(X)=v(Y)=v(d). If their common valuation is zero then d also has residue −1, and X,Y are cubes near one. Now x=y=q, since each is the class of the difference of d from a unit equal to one modulo λ⁴. If the common valuation k is nonzero, then p=[X−1] is unramified and invariant, hence zero. We have |k|≥6, since |k|=3 gives a nonzero unramified class. Here x,y are H,0 in some order, so α=±H. The labels a,d,0 form the separate triple if k>0, while b,1,0 do if k<0, with gap |k|. This gives the stated exception.

It remains to exclude α≠0 when H is unramified, including H=0. In this case α has nonzero grade one. If v(p)≠0 modulo three, all four nonzero finite labels are near one, because every one of the six differences has nonzero valuation modulo three. In particular H=0, since otherwise a difference 1−d with unit d of nonzero unramified class would have depth three. The four cross differences between the pairs (a,1),(b,d) all have minimum depth r and the two internal differences are strictly deeper. Indeed in any triangle the unique edge of valuation class v(p) cannot be one of two minima when the other two have valuation class −v(p). Write U=(X−1)/(1−d), V=(Y−1)/(1−d). Both have positive depth. Now [1+U]=[1+V]=−α, forcing depths exactly one. On the other hand

    [1+U+V+(1−d)UV] = x−y = α = [(1+U)(1+V)].

The ratio of the two expressions differs from one to exact depth two since d is a unit, impossible for a cube.

Assume finally v(p)=0 modulo three. Both x,y have nonzero grade one. Thus a,b have equal valuations and equal leading sign, and so do 1,d. Otherwise the difference of such labels would have no first grade, since one is a cube and the other has unramified class. These two pair valuations must agree, since otherwise a disk around zero or infinity contains one whole E pair together with a zero-weight label, contrary to the E test. Hence all four are units. If the residue signs of the two pairs differ, the four cross differences all have invariant part [2], because each label agrees with its residue sign to depth at least three. Two of these differences have invariant part p and two have −p, impossible. Thus X,Y,d all reduce to 1. The depths v(X−1),v(Y−1) are ≥6, being multiples of three. If H≠0 the depth of 1−d is three, so x−y is unramified, a contradiction.

We have reduced to H=0 and all six differences of the four units have depths divisible by three and ≥6. Put D=1−d, U=X−1, V=Y−1. Since [D] has nonzero grade one and [D+U],[U] have grade one zero, v(D)>v(U). Indeed if v(D)<v(U), the relative change has depth at least three, while for equal valuations a cancellation would require agreement to depth at least three after a sign, impossible by the differing first grades. Without a cancellation the sum still has nonzero first grade. Likewise v(D)>v(V). Then p=q by equality up to unramified classes and invariance, so p=0. As [D+U+V+UV]=x has nonzero first grade, U and V must have equal depth r and cancel at that grade of valuation, giving v(a−b)>r. The four cross differences are cubes. The two pairs (a,b),(1,d) have gaps at least six beyond r, since a relative gap three would give a nontrivial unramified ratio of two cross differences.

This last configuration is impossible by the extra E projection alone. With T=a+(a−1)λ take the local coefficient [c]=−[T(T−a)(T−b)(T−1)(T−d)]. Its valuation is one modulo three. The E evaluation is [(T−a)(T−b)/((T−1)(T−d))]. Adding [c] gives

    −[T]−2[T−1]−2[T−d].

This is a unit of exact grade one since [T]=0, T−1=(a−1)(1+λ) and T−d agrees with T−1 modulo relative depth six. As [c] and the E evaluation both belong to the scalar first Kummer space of coefficient c, this contradicts its only allowed unit grade two. The claim follows.

## 5. The triple case with vanishing movement

**Conditional comparison.** Retain the full H₃, scalar, equal-length assumptions of this note including D≡−1 and the Brauer–Manin and finiteness hypotheses of scalarassembly. Assume the sextic has a separating triple at three and the local movement vanishes, i.e. α=H=0. Then the scalar comparison gives X(Q) nonempty, subject to the auxiliary results of the paper. The changes to the local and global arithmetic argument are detailed below. In this case one must avoid multiplying every original completion at three by the sign field. The isotropic line can produce a defect visible only on the wrong side of the graph in split coordinates.

### 5.1. Geometry and normalized coordinates

By §3 the triple has incidence w in F. In particular w is isotropic and the two triples each contain one label of each of the three E weights and one of each e weight. We also have p=0 locally. Indeed after inversion if necessary the deeper triple is (a,d,0) against (b,1,∞), whence v(a)>0. If one inverts, [1/a−1]=p too since a is a cube. Now [a−1] is unramified because a has strictly positive valuation divisible by three, and p is invariant. Consequently all differences of finite labels, including differences from zero, are cubes by (4.1).

We may choose new ordered coordinates as follows, no longer requiring the E and e weights to be zero at zero and infinity. All cross ratios and all nonzero differences of the renormalized labels remain cubes, by using a Möbius transformation given by three labels. The coefficient class remains C=[c], the scalar class, since the coefficient changes by a product of powers of differences up to a cube. Every separating gap in the tree of six labels has length at least six. Indeed each nontrivial gap can be read as a positive valuation of a cross ratio t with [t]=[1−t]=0, so its valuation is a multiple of three, and depth three is impossible. At either end of the triple edge two of the three exterior labels form a closer pair. Otherwise one can normalize the opposite side into the maximal ideal and use 1,u,∞ for the three labels, with u reducing to −1. Then u is a cube, so [1−u]=[2]≠0. Put the singleton on the first side at zero, the singleton on the second side at infinity, and one label of the second pair at one. The finite labels thus have the form

    0, A, D, B, 1,      v(A)=v(D)=k≥6,     v(A−D)≥k+6,    v(B−1)≥6,

with k divisible by three. The curve has equation

    z³=c T(T−A)(T−D)(T−B)(T−1).

Here w is the triple incidence of (0,A,D). In W, the two within-pair differences v₁,v₂ together with w span w^⊥. Each of E,e has both pair coordinates nonzero, since all three weights occur on either side. Thus E and e are linear combinations of v₁,v₂,w with nonzero coefficients on v₁,v₂. They are independent modulo w. This description does not require the isolated pair on either side to have predetermined labels.

### 5.2. First local conditions over Q₃

Write S=K₃*/K₃*³, S⁻ for its anti-invariant plane and U for the unramified line. We use C=0 and one nonzero invariant C specified below. Denote the elliptic first Kummer over K₃ by 𝒟(C), its anti-invariant and invariant subspaces by D_v and D_v^⊥ respectively. These are dual local conditions over Q₃. We have 𝒟(0)=S⁻, as is also seen from the near-zero solution of u(u−1)=z³ giving the unramified line and a critical unit u=−1+λ+λ² giving a class of grade one. Indeed the product is −1 modulo λ⁴. For C an invariant nonzero unit class the space is spanned by C and U, using the same near-zero test. For v(C)≡2 modulo three the space is spanned by C and a grade-one unit class by scalarcluster:main. This unit line is anti-invariant since the invariant subspace pairs with S⁻ and C has nonzero valuation. Equivalently it is the intersection of S⁻ with C^⊥, of dimension one, and is produced by a near-zero solution of depth one. Here and below C^⊥ without D denotes the annihilator in S under the cubic Hilbert pairing.

Consider the three evaluation functions, written additively,

    U₁=[(T−A)/(T−D)],    U₂=[(T−B)/(T−1)],
    W₀=[T(T−A)(T−D)].

They measure the pairings with v₁,v₂,w up to a common unit. The reference can always be taken sufficiently near infinity, since their values vanish there. The following bounds hold on all first Kummer rows over K₃:

    the e coordinate is in 𝒟(C),
    W₀ lies in ⟨C⟩ except for C=0, k=6 when W₀ lies in U.         (5.1)

To prove this take a point over an arbitrary finite extension, using the original depth scale. One of U₁,U₂ is zero: for v(T)>0 the second is zero by the gap on B−1, and for v(T)≤0 the first is zero. If v(T)<k−3 the inner factors agree with T modulo relative depth greater than three, so W₀=0. If v(T)>3 the two outer factors are constant modulo cubes, so W₀=−C by the equation. The only uncovered case is k=6 and v(T)=3. Both W₀ and the product class of the outer factors are then unramified by the depth-three criterion. Thus the restriction of C is unramified. For C≠0 as above this forces ramification index divisible by three, by restricting a ramified order-three character to inertia. The norm of an unramified class then vanishes, since corestriction on unramified characters multiplies the Frobenius value by the ramification index. This proves the second bound on taking norms. For C=0 the norm of an unramified class is in U. In every case the norm of W₀ lies in 𝒟(C). As the E coordinate is in the scalar condition by the genuine elliptic factor, and at most one of U₁,U₂ is present, the e coordinate after norm is in 𝒟(C) too. The norm argument exhausts the first space by using the rational reference and closed points. On projecting to P the e and w pairings are unchanged. This proves (5.1).

It follows by duality that the pure e space on P is exactly 𝒟(C) and splits off. Choose an isotropic w′ in F dual to w. If C≠0 the w′ coordinate is exactly ⟨C⟩ and the plane space is

    w C^⊥ ⊕ w′ ⟨C⟩.

Indeed plane torsion gives C independently on each axis since r=0, and the w′ bound and duality give the assertion. With C=0 and k>6 the exact plane space is w S. When C=0 and k=6, the w′ projection is exactly U. Here is a direct witness. Reduce A/λ⁶ to a₀=±1. Take T=λ³ t with unit residue t₀ over an unramified extension. Modulo cubes the inner and outer products are unramified with respective grade-three residues proportional by the same constant to a₀/t₀ and t₀. The trace of their sum must be zero. For a₀=−1 take t₀=1 over F₃. For a₀=1 take t₀=1+i over F₉ with i²=−1; its norm is −1 and trace nonzero, so the trace of 1/t₀+t₀ is zero. In either case the equation lifts since the restriction of C is trivial and the sum is a cube class zero, whereas W₀ is unramified nonzero. The norm down the unramified extension preserves its nonvanishing. Thus the plane contains w U^⊥ by duality. On anti-invariants this contains w S⁻ and the w′ projection is U by averaging.

In particular over Q₃ the middle is pure D_v^⊥ and the plane is both Ξ and Π. Its exact value, the indices as in tamebalance and the graph contributions are

    C                  Π                      d_E   d_P   Δ    h   z₀
    0, k>6             w S⁻                    1     0   −2    0   2
    0, k=6             w S⁻ ⊕ w′ U             1     1   −1    0   1
    nonzero as above   w D_v                   0     0   −1    0   1

Indeed the local indices subtract one elliptic and two threefold kernel dimensions. In all cases w D_v⊂Π, with no local loss on passing to Z since r=0. The only defects are quotients transverse to w.

### 5.3. Obtaining actual marked comparisons

The residual line action over Q₃ is central. If nontrivial write δ for its nonzero additive middle mark, viewed over K₃ as a class in S⁻. By the central coboundary we can represent the mark with bottom and top zero and middle δ, since the nonzero skew central block is invertible. If the action is trivial use a fixed line for every choice below.

Use C=0, and also a nonzero invariant C annihilating δ. In the latter case take valuation two modulo three if the valuation is nonzero, by choosing one of the two generators. If the line action is trivial simply take C=[2]. By §5.2 the scalar D_v contains δ for both choices. In fact in the nonzero case D_v=⟨δ⟩ when δ≠0. We now verify that the mark is locally Kummer on the actual fivefold in either case. It is enough to do so over K₃ by restriction and corestriction.

For C=0 the first e space supplies δ and all bottom additive classes are Kummer over Q₃ from the scalar copies. To spell this out use the graph map from P times the scalar pair to the fivefold, inducing on lattices multiplication by λ into T. The two plane components of a pair of [3]-Kummers agree in the first letter if their images under graph gluing agree. Applying the graph map then lands in the first kernel M, producing the first middle letter of P, zero top, and bottom the discrepancy of the next plane letters. This is a Kummer since a [3]-division point whose cocycle maps into M maps to a λ-division point of a rational point. For the pure e row take the scalar pair zero. Average the bottom discrepancy over the sign; it then belongs to S⁻ on each component and can be removed by the scalar copies because 𝒟(0)=S⁻. This is the same graph computation as C20/wild-triple.md §2, with our original graded signs.

For C nonzero we give a two-letter verification. Use the outer isolated pair at 1,B. Put T=1+(B−1)u, choosing scalar points off the branch locus on

    z³=c u(u−1)

with u of depth one when v(C)=2 modulo three and depth three when C is a unit class. Take a reference point of sufficiently large positive u depth, obtained by the same equation. The differences give a nonzero unit character δ₀ in D_v by §5.2. In the six-label equation the other three factors are cubes since their values at T=1 are cubes and the variations have depth at least seven. The scale B−1 is a cube. Thus these are actual point rows whose first differences are the pair vector times δ₀ up to a common nonzero factor. Projecting to P gives a nonzero middle multiplicity and possibly a plane vector times δ₀. Multiply to give the required middle δ and use the same scalar point rows with appropriate factors on the two scalar copies to match that plane, via the graph.

We claim the second plane letters also agree on the subgroup of Galois killing C and δ₀. Use scalarkummer:cochains on the five finite labels and on the two scalar labels. All first letters of the individual points vanish on this subgroup; indeed [u],[1−u] are in ⟨C,δ₀⟩, all other factors are cubes, and all finite differences are cubes. The two internal cochains therefore give precisely the elliptic second differences on the same pair vector, using the normalized roots scaled by a cube root of B−1. For any exterior first index i the ratio (T−tᵢ)/(tⱼ−tᵢ) changes relatively to depth at least seven. The cube roots can be chosen to change relatively to depth at least five. Their V values, V(X)=(1−ζX)/(1−ζ²X), then change relatively to depth at least four, so give identical characters. Indeed for unit arguments choose the phase so both numerator and denominator have depth at most one (if a root is closer to a cube root of unity than depth one, choose the phase near one); the determinant has depth one. For nonunit arguments the same bound follows directly or by inversion. The phases can be taken compatibly for the two points using fixed denominator roots. If a different phase is used for a pair it adds a first character, zero on the subgroup. Equivalently the cyclic change of the V class is a multiple of the other normalized first character. Reversal removes every remaining term with an exterior second index, as in sextic.md §5. Thus on this subgroup the second letter agrees on projection with the same scalar second letter multiplied by the first vector. Changes of adapted bases add only first terms and have no effect there.

The graph computation above now gives a Kummer with the desired middle and top and a bottom discrepancy vanishing on that subgroup. Since r=0 the discrepancy is a character on each component and is in ⟨C,δ₀⟩=𝒟(C). It is removed by the scalar embeddings, proving the claim. All these are actual Kummer comparisons through the full required precision, by taking compatible divisions of local points.

The old local contribution to middlestart:Brauer at three is zero, including the original tangent directions. Indeed r=0 and ρ=0. After passing to the sign field, a marked local lift on P has first letter zero and second middle δ. Dividing by λ gives a first Kummer with that middle coordinate, by the same cohomological inclusion as in middlefour. The middle torsion row is (τ,0), so τ∪δ has zero invariant. On the center every primitive z_{ab} in middlestart:Brauer is proportional to δ. This gives the assertion for the old data and also for our new data. In particular changing the number of original local copies at three does not change the initial sum.

### 5.4. Degree and index schedule

Both axes occur at tame noncentral primes, since each of α,H is globally nonzero and locally trivial at three, and the only additive characters unramified off three form the cyclotomic line, nontrivial at three. They occur at distinct split-sign rational primes p₁,p₂ by §4. For each use coupled copies over Q_p itself. To justify the degree here, remove the scalar and use a Frobenius lift trivial on lines. The scalar twist in middledirections:coupled has nonzero inertia canceling a primitive eigenvalue and zero first digit on this Frobenius. The proof of C20/determinant.md §§3,5 gives actual local lifts for **this** twist already over Q_p, in both cases of the primitive eigenvalues. In the distinct case local solubility gives the required divisibility there. In the repeated case either nonzero inertia exponent works. Thus no extra unramified degree divisible by three is needed here. All supplementary copies have invariant zero by middlestart:unram.

Take a sufficiently large odd N prime to three with the congruences of tamebalance:indices at the finitely many fixed primes away from three. Retain the original data there with their sign algebra in a fixed multiplicity prime to three, making the replacements of §1. Fill at the two indicated primes with Q_p coupled copies, giving N−O(1) of each type. At the other finite primes away from three use the bounded nonsplit and remaining split line-trivial fillers of scalardonors:schedule. At infinity take one real place. Above three take **N copies of Q₃**, n₀ of them with C=0 and the rest nonzero as in §5.3. Choose n₀ even and within a bounded distance of 3N/5.

The total adjusted elliptic index is then n₀−(N−1)/2+O(1), positive and arbitrarily large by taking N large. The total difference d(P)−d(E) is negative and odd: it is −N if k=6 and −N−n₀ otherwise, by the table and tamebalance:indices. Use the equal negative decrements at line-split places of that proposition to obtain d(E)=1 and d(P) even and negative. As in scalardonors:schedule these can be specified before the global approximation and scalar construction. They add no plane defect and use zero marked comparison.

Here h=0 and z=z₀≤N+n₀. Every coupled direction is nonisotropic and hence different from w, so its copy of D surjects onto Z. In making δ_M surjective in middlegraph:selection we can use N−O(1) inputs from each of the two families, not just half that number. In each family fix one reference copy and subtract its extra unramified input from that of every other copy, with matching τ readings. These differences are independent since each has its own non-reference coordinate. All the inputs lie in the domain for M and project as the same direction times the input; giving zero to the reference coordinate allows independent arbitrary prescriptions on the differences. This supplies more than N+n₀ inputs, enough for Z. There are no X restrictions. The two tame directions give j=2 as before. This accounts for the local degree bound while N itself grows.

### 5.5. Use of the global comparison

Take the ordered first character proportional to wᵗr in the dual coordinates, with an independent second character. The column J e_β is then on w, up to a unit. The table verifies middleaxis:condition and the local marked points of §5.3 permit its ordering argument. We have F R₁⊂Π everywhere and the graph hypotheses just verified. The local discrepancy test (a) of middlemore:criterion uses zero correction at three: r=0, so the second-plane discrepancies are scalar and annihilate F D_v. Away from three use §1. The old sum was justified in §5.3 and the full scalar lifts and single terminal norm twist are as in middlestart. The metric use in middlemore for the coupled torsion is exactly nonisotropy of each of the coupled directions. The use in middlegraph:exact was for axis inequalities, unnecessary since h=0. The metric in middleaxis:ordered need not be scalar; its final paragraph is a special application only. Thus middlemore:criterion and the return to the original fivefold in scalarassembly apply with the unchanged hypotheses. No auxiliary scalar curves or fourfolds enter the finiteness assumption beyond the draft's elliptic and threefold factors.

## 6. Nonzero isotropic movement on a triple at three

Suppose now α=±H≠0 in §4. Locally H=±[ζ]. After inversion if necessary use the original coordinates

    v(a)=v(d)=k≥6,     v(b)=0,       a/d ≡ b ≡ −1 on residues,

where k is a multiple of three. The triple incidence w of 0,a,d belongs to F. We also write u for a nonzero column so r=uH. By the first digit G⁻¹u lies on w. For instance in the five finite coordinates the inertia column in the plane projection of the valuation-independent class Laplacian can be read directly: on a,d,0 versus b,1,∞ the common cross-class within a given pair of levels gives the triple incidence. More explicitly for k>0 the classes of a,b,d, a−b,1−d,a−1,a−d,b−1,b−d are 0,H,H,H,0,0,−H,−H,−H respectively. Applying L−HI to e=(1,−1,1,−1,0) gives a nonzero multiple of w=(1,0,0,1,1). Thus Jr and the first projection of middle torsion span the same axis w. Here ρ=0 locally. Use S,S⁻,U as in §5.2.

### 6.1. Cyclicity on the lines

The real cyclotomic cubic D₃=Q₃(ζ₉)^+ splits all the lines, since its sign extension L=K₃(ζ₉) kills H and hence all the label differences. To check the central part, take the auxiliary scalar twist C=0 and work over L. The whole first digit on P is now zero. The central part on the fivefold is the skew plane-plane block in the normalized second digit, by the formula in the graph. It suffices to compute its f,g entry. Use the first evaluation of sextic.md §9 on a λ-division of g=P₀−P∞. This calculation depends only on the four label cubes and the coefficient being cubes over L. It does not require g to be a genuine elliptic factor. Since the first digit on the whole auxiliary fourfold vanishes over L, changing a division by a first-kernel point has no effect on the λ-Kummer of that division. The latter is, up to a common unit, the second digit column of g. In particular its f entry is proportional to

    Σᵢ fᵢ Σ_{j≠i} [V(aⱼ/aᵢ)],       aᵢ³=tᵢ,   (t₁,t₂,t₃,t₄)=(a,b,1,d).

Now V(t)V(1/t)=ζ² is a cube in L. The two internal pairs 14 and 23 have constant f sign, so cancel, and the cross terms are a common multiple of the sum of the four terms with positive ratio valuation k/3. Each V value differs from one to depth ≥1+k/3 in the original normalization. For k>6 they are cubes. For k=6 multiply the four. The order-three terms cancel because the two roots at each level have opposite leading residues, so this product too is a cube. This proves vanishing of the center over L. The field D₃ has degree two below L and the line image is a three-group. This proves the asserted cyclicity.

### 6.2. First Kummer conditions

At the Q₃ site use C=0. At D₃ sites use C=[2]⁻¹, corresponding to the scalar t=1 of tamebalance:two. At the latter sites the lines split but the sign does not. We record a direct scalar dimension check. Over L, normalized by π=1−ζ₉, one has v(λ)=3 and the coefficient 1/2 is a unit of grade six before diagonal reduction. Its class is nonzero: Q₃(ζ₉)/K₃ is the one cubic extension of character [ζ], which cannot kill [2]. The local index d_E=2 follows by the elliptic part of tamebalance:two with ramification index three and residue degree one. Thus the anti-invariant scalar dimension is three, and the invariant scalar space is exactly the line of C. At Q₃ we have 𝒟(0)=S⁻ of dimension two.

Use the first evaluation functions

    U₁=[(T−a)/(T−d)],      U₂=[(T−b)/(T−1)],     W₀=[T(T−a)(T−d)].

The E and e coordinates are U₁+U₂ and U₁−U₂. For v(T)≤3 we have W₀=0, since a+d has depth at least k+1 and ad has depth 2k. For v(T)≥3 we have W₀=−C, since b+1 has depth at least one, [b]=H and the actual coefficient has class C−H. Over every extension use the same original depth scale. For v(T)<3 the first U₁ vanishes. For v(T)>3 we have U₂=H in the scalar condition. At v(T)=3 the two values U₁ and U₂−H are unramified. For C=0 these give scalar entries on taking norms. For C≠0 this equality of depths implies C becomes zero, so its ramified character forces ramification index divisible by three and these unramified classes norm to zero as in §5.2. This proves the e projection lies in the scalar condition after norms. By duality the e space splits off as that full scalar space. At Q₃ the plane condition over K₃ is exactly w S by W₀=0 and duality. Over L at D₃ the shape is w C^⊥ ⊕ w′⟨C⟩ as in §5.2. Consequently at both types of site

    Π=Ξ=w D_v,    h=0,

and the local indices and full quotient dimensions are

    site     d_E    d_P     Δ     z₀
    Q₃         1      0    −2      2
    D₃         2      2    −3      3.

On D₃ this uses that the anti-invariant hyperplane annihilating C is exactly the dimension-three additive scalar condition. All these statements use the actual P, with the sign applied only on its transported space.

### 6.3. The marked comparison at Q₃

We give the extra local construction since the line action here is nontrivial. Work over K₃ first. The scalar first image is D=S⁻, spanned by H and U. The P first image is

    eD ⊕ w S.

Choose an isotropic w′ dual to w. Write W for the w′ coordinate, equivalently pairing with w. The normalized first-digit action on P is supported only from e to w and from w′ to e. The scalar first digit is zero.

Given x∈S, lift the first Kummer wx to length two. Its W coordinate at the second letter is a character B(x). Indeed the first-digit image has zero W coordinate. A change of lift changes the bottom by a first Kummer, whose W coordinate is zero. Coboundaries of the first-kernel vectors have W coordinate zero as well. The result is a linear map B:S→S once coefficient lifts are fixed modulo λ². The only value needed below is B(H)∈D, which follows immediately by restriction: on the field killing H the lifted top vanishes, so its second letter is a first Kummer there. Over this field the depth estimates of §6.2 for C=0 still imply W=0 on every first Kummer. The restricted W character is literally the original restriction, since the top vanishes as a cocycle and the first digit has no W entry. Hence B(H) belongs to the line of H.

Here is an independent check of the same conclusion. By local duality on the length-two Kummer space,

    ⟨x,B(y)⟩ + ⟨y,B(x)⟩ = 0.                                (6.1)

Here brackets are the cubic Hilbert pairing. For detail, use a common lift of w, and choose representatives with top wx,wy. The top-to-top metric on w vanishes even modulo λ² since a Hermitian norm is rational and divisible by three. The action on the top w produces no correction since its first digit is zero. The coefficient of λ in the Hermitian cup product is thus the difference of the two top-bottom pairings by conjugation of λ. The alternating Hilbert pairing gives (6.1). It suffices to prove B(U)⊂D to infer B(H)∈D from (6.1), since D is its own annihilator.

Take T=λ³ and T′=λ³(1+λ³). These are genuine point abscissae by §6.2 since C=0. Their first difference is w times a generator of U. All three inner factors have changed by 1+λ³ modulo cubes and both exterior factors are unchanged. On the subgroup killing H and U all individual linear factors at both points are cubes: the inner ratios to T or T′ are principal units of depth ≥3, and the outer factors differ from the fixed labels relatively to that same depth. The five-label cochain calculation of scalarkummer:cochains therefore uses only changes of V on this subgroup. The W projection is the sum over the three inner indices, with the common projection along constants immaterial since the sum has three terms. Terms internal to these three cancel by reversal, and every quadratic term vanishes on the subgroup.

For an inner i and exterior j put ξᵢⱼ³=(T−tᵢ)/(tⱼ−tᵢ). The root has depth one. Choose the corresponding root at T′ so that ξ′ᵢⱼ/ξᵢⱼ agrees with a fixed cube root of 1+λ³ to relative depth greater than one. Indeed the cubes of these ratios differ relatively from 1+λ³ by terms of depth ≥6, whose nearest cube roots change by depth ≥4. The chosen root of 1+λ³ is one to depth one over the unramified cubic. Thus the change of V is one to depth ≥3. In depth three its increment is a common constant times the leading coefficient of ξᵢⱼ, for fixed j, by the determinant of V. These three leading coefficients are identical because T−tᵢ has the same leading term for all three i and likewise the denominator. Hence the product of the three changes has depth greater than three and is a cube. This argument may use the same root of the T-change for all inner indices, fixing the normalized denominator roots. The cochain basis and the adapted basis differ on the second letter by a linear function of first characters, zero on the subgroup. Therefore B(U) vanishes there, proving B(U)⊂D and hence B(H)∈D.

Choose scalar Tate Kummer lifts on the two elliptic copies with first vector wH, and a P Tate Kummer lift with first vector wH. Their plane second letters are characters since the first digit kills w. On the elliptic pair the W component of the second letter belongs to D, since the corresponding first coordinate is zero. On P the same holds by (6.1). We can therefore match the W components by changing the elliptic lifts by λ times first Kummers. The other plane coordinate can be matched by changing the P lift by λ times Kummers along w S. The two plane representatives now agree modulo λ² and the P middle is divisible by λ. All first identifications and coefficient lifts are those of the graph, so any linear change of lift here contributes only multiples of H to a W coordinate. Applying the inverse graph map ψ⁻¹ as in the end of scalarassembly gives an integral Tate cocycle on the fivefold reducing to a first Kummer with top wH. It is Kummer because 3ψ⁻¹ induces a morphism on completed Kummers and the Tate quotient is torsion-free.

Rescale to give the actual top Jr and average over the sign. The discrepancy from the mark has top zero and hence additive middle, a class in D. The pure e first classes on P give all these middle corrections by the graph argument of §5.3, since their first plane vanishes. The remaining discrepancy is an additive bottom character, also correctable on the scalar copies since D=S⁻. This furnishes an actual marked Kummer over Q₃ on C=0. Its higher letters can be taken from the same local point. At every D₃ site use the zero comparison from a split line.

The original and replacement invariants of middlestart:Brauer at three are all zero by §6.1 and middlestart:unram. This permits replacing all the local directions here by the specified actual comparisons.

## 7. A torus calculation at C=[3]

The following strengthens §6.3. The reason for working also at C=[3] is to save a dimension of Z when only one tame prime supplies coupled copies. Work over K=K₃ until specified otherwise.

### 7.1. The actual toric line

The threefold P at C=0 has potential toric rank two. Here is a direct justification. In the equation of §6, for 2<v(T)<k−2 both

    (1−a/T)(1−d/T),        (1−T/b)(1−T)

are cubes analytically on this annulus. Indeed a+d and b+1 have an extra unit of depth, so the variations have depth >3 and the binomial expansions converge. As cb is a cube there are three disjoint lifts of its skeleton segment. At the Gauss points of depth zero and k there is a unique preimage: after scaling, the residue functions at these points have the shapes X³(X−1)(X+1) and X(X−1)(X+1) times nonzero constants, neither a cube. The degree-three extension of completed residue fields accounts for all of the degree. To see that this gives cycles, use compatible skeleta with the six labels marked as in [Amini–Baker–Brugallé–Rabinoff, Theorem A](https://arxiv.org/pdf/1303.4812#page=2). The base contains the segment between these Gauss points. By harmonicity each lift of an interior edge extends by paths to both endpoint fibres, so the graph has a cycle.

Use [Baker–Rabinoff, §§4.1–4.5 and 5.2](https://arxiv.org/pdf/1308.3864#page=8) on the uniformization after a finite semistable extension. Its torus has character lattice the graph homology. The elliptic summand has potentially good reduction, so the nonzero toric part belongs to P. This also follows directly from the uniformization of the fourfold and the prime-to-three isogeny from the product. The deck action has no invariant vector, so the torus rank of the threefold is even and hence two. The torus is canonical in the uniformization, so its Tate line descends with Galois action and is compatible with twisting. Explicitly, over a finite Galois field of split semistable reduction, the uniformizing group maps to the abelian variety with kernel a free period lattice. Its maximal torus is canonical, and its maps on points and torsion are equivariant for the descent action by uniqueness of the uniformization. Hence the lattice of cocharacters descends as a torus with finite Galois action, and its local Kummer classes map to actual Kummer classes. The induced Tate sublattice is saturated: the period lattice is free, and the quotient inside the uniformizing group is an abelian variety, giving injectivity on every finite torus torsion subgroup. Projecting to P by the prime-to-three isogeny preserves these properties.

The rank-two cocharacter lattice is free of rank one over the Eisenstein integers. Its finite Galois action over K commutes with deck, hence is by sixth roots of unity. Its Tate action includes the ordinary cyclotomic character κ, which is one modulo λ². At C=0 the first digit on P is nilpotent since ρ=0 and the movement is isotropic. The residual action is trivial. Thus the finite character on the torus is one, and the reduction of a toric generator v lies on w, the kernel of the nonzero nilpotent digit. In particular v=(λa₀,v_F) in the middle and plane coordinates, with v_F primitive. Under arbitrary scalar twist σ the torus Tate action is κσ, where σ is the same cubic character as on the majority scalar elliptic E. No splitting of the full semiabelian uniformization over K is used.

### 7.2. A toric Kummer criterion

Write O=Z₃[ζ]. Fix the twist C=[3], with cubic character σ and T=(σ−1)/λ modulo λ, a nonzero multiple of C in Kummer coordinates. Denote the torus by R. On O/λ³ the toric action is κσ and the O(1)-dual action is σ⁻¹. A cocycle b_R in the former is Kummer from R precisely when the cup with

    q_R=(σ⁻¹−1)/λ

vanishes in H²(K,O(1)/λ³). Indeed for an integral Tate Kummer its cup with this integral cocycle is killed by λ in H²(K,O(1)), hence zero by torsion-freeness of the local invariant. The resulting test on all length-three classes is nonzero: insert λ² times any character pairing nontrivially with T by local duality. The inclusion of the last digit is injective in degree two, by the Brauer invariant or the Kummer sequence on the cyclotomic module. Finally the obstruction group H¹(K,R) has order three. The cocharacter lattice O with the order-three action is the augmentation ideal of the integral permutation module of the cyclic splitting field. Thus R is a norm-one torus, and the assertion is the local norm index by Hilbert 90 and local class field theory. The Kummer image has codimension at most one in the sense of index three, proving the criterion.

### 7.3. Cancellation of the obstruction

Write π for the untwisted Fermat elliptic Tate character. Then π=1 modulo λ² and π·barπ=κ. Write

    d=barπ=1+λ² x+λ³ l mod λ⁴,

using ordinary integral lifts of residue coefficients. Both x,l are characters. In Kummer coordinates x is a nonzero multiple of [ζ]=Z and l is a multiple of [λ]. To verify, the global character on the Fermat elliptic is unramified outside three and trivial modulo λ². The elementary cubic characters at these two digits therefore have classes in the span of [ζ],[λ] by the class number one argument of C20/determinant.md §4. Complex conjugation acts evenly on x and oddly on l as characters, giving the stated respective signs on cube classes. The second digit of κ is 2x and is nonzero at three by the cyclotomic cubic extension. In particular x∪l=0 in cohomology by the Steinberg relation, since λ=ζ(1−ζ). Likewise x is in the scalar first condition for C=[3]: by scalarcluster it has a unit line of grade one and by duality this is the line in S⁻ annihilating C, which contains Z.

Take an integral Tate Kummer b for the scalar curve with first digit x. Write b=x+λ y modulo λ². With the convention d₀f(g,h)=f(h)−f(gh)+f(g) for trivial coefficients, we have d₀y=−T∪x. The toric trial is

    b_R=b+λ² m mod λ³,           m=x²/2   pointwise.

It is a cocycle since the toric action is the elliptic one times d and d₀m=−x∪x. We prove that this particular choice is toric Kummer. The elliptic O(1)-dual action is σ⁻¹d. The cocycle q_E=(σ⁻¹d−1)/λ is a dual elliptic torsion Kummer, so b∪q_E has zero invariant. These O-valued assertions follow from the ordinary local Weil pairing by applying deck as well, or equivalently by using the Hermitian form on the rank-one Tate space and its conjugate. The class of q_E is obtained by taking the division of the invariant first-kernel generator on the conjugate Tate line. There is no choice of a second simultaneous twist.

For clarity we include the cochain identity. Form

    b_R(g) σ(g)⁻¹ q_R(h) − b(g) σ(g)⁻¹ d(g) q_E(h).

Modulo λ³ this equals −λ x∪x plus λ² times

    m∪T − x∪l − y∪x + (xT)∪x + x∪(Tx).                   (7.1)

Indeed substitute d−1=λ²x+λ³l and σ⁻¹=1−λT modulo λ², noting x²−m=m. The first term of degree one is the coboundary of λm modulo λ³ since κ=1 modulo λ² and the lifts of residue values are rational integers. Adding d₀(mT) to (7.1) leaves

    −x∪l − y∪x − T∪m.

The last two terms equal one half of

    x∪y+(xT)∪x−y∪x+d₀(xy)

by expanding d₀(xy) and using d₀y=−T∪x. The expression without d₀(xy) is the λ coefficient of the elliptic Kummer pairing of b with itself, conjugating the first factor. Thus its invariant is zero, and x∪l is already zero. This proves the toric criterion. The finite coefficient check in torus-check.py tests both identities with all 6561 assignments of σ(g),σ(h),x(g),x(h),y(g),y(h),l(g),l(h); it is an algebra test only.

### 7.4. Back on the graph

Lift b_R to a toric Tate Kummer, and take its image on P via v. On the scalar pair take the two entries v_F b. These are valid Kummer classes since O acts on the scalar copies over K. The graph conditions hold on cochains after choosing representatives as above: the middle is divisible by λ, and the two planes agree modulo λ². Apply ψ⁻¹ as in §6.3. The reduction in graph coordinates (m,p,d_bottom) has entries

    a₀ x,       v_F x,       −G v_F x²/2,

with all coefficients reduced. It factors through the local cubic character x, and its top is a nonzero multiple of the marked top. The actual mark also factors through this cubic character by §6.1. Rescale to agree on the top. On their difference, kill the middle by a coboundary of a constant plane vector, possible since the movement is nonzero. The remaining bottom is a pair of multiples of x, Kummer via the embedded scalar copies because x is scalar Kummer. This proves actual marked Kummer membership over K and then over Q₃ by odd-primary restriction and corestriction.

The first local calculation of §6.2 at this Q₃ twist is unchanged in form. Indeed H is in the scalar first condition and C ramified. The bound W₀∈⟨C⟩ holds on every point since at the borderline both values force C trivial after restriction. The e projection lies in the scalar condition as before, so e splits off. Plane torsion gives the w′ projection C since W₀ pairs with w and the scalar block is C. The anti-invariant plane over Q₃ is exactly w D_v: its w′ projection is zero, and w C^⊥ is supplied by the bound and duality. Here D_v=⟨H⟩ and D_v^⊥=⟨C⟩. Hence

    L_B=e D_v^⊥ ⊕ w D_v,    d_E=d_P=0,     Δ=−1,    h=0,   z₀=1.

This is the local saving used in the next section.

## 8. Arithmetic comparison for the nonzero triple case

Assume the same global hypotheses as §5, but with a separating triple at three and nonzero local movement. By §3 and (4.1) we are necessarily in §6. Indeed after inversion a,d have positive valuation, as the separated triple is (a,d,0). The cube X=a has [X−1] unramified and invariant, so p=0. If α=0 and H≠0 then y=[1−d]=−H must be unramified by v(d)>0 divisible by three. In this case v(d)=3 since H≠0. We have v(a)≥6 since p=0. The class [a−d]=−H would then be H plus an unramified correction of depth v(a)−3. Thus v(a)=6 is required. Since the triple is separated, v(b)<v(d), so v(Y)>0. As [Y−1]=0, we must have v(Y)≥6. But then [XY−d]=H, contradicting x=−H. This excludes the unramified alternative.

### 8.1. Schedule

Take N=1+3m odd and as large as needed, with m even. At three use one Q₃ site of §7 and m sites D₃ of §6.2. At every tame prime supplying noncentral inertia take **N copies over Q_p itself** with the coupled choice. As justified in §5.4 each of the old and replacement invariants there vanishes, and the actual lift exists without spending three units of local degree. At least one such prime exists by result.md §1. Elsewhere use the original sign and direction copies, §1 replacements, and bounded nonsplit fillers as before. The fixed congruences on N are compatible by taking N congruent to the original degree four modulo a common odd power of three and odd, as in tamebalance:indices. At infinity take one real place. Thus the global index before the final equal decrements has

    d(E)=m/2+O(1),      d(P)−d(E)=−N.

The bounded term comes from the finitely many nonsplit away fillers. The equal decrements give d(E)=1, d_B=d(P) even. The sign remains independent, the line action full and ρ globally nonzero by degree and the original hypotheses. At three h=0 and z₀=N. The quotient by FR₁ costs exactly one dimension, because the only site there with r≠0 is Q₃, where D_v is precisely the local line of r and Π=w D_v. Thus z=N−1. The ordered first character a is proportional to wᵗr, so J e_b spans w for the second character b, and the condition of middleaxis:ordered is satisfied. The notation a,b in this subsection concerns characters, not labels.

Use the N−1 independent differences against a single reference copy at one tame prime as in §5.4. Every tame direction c is nonisotropic, so cD surjects onto Z, all of which is transverse to w. The only extra restriction on M is therefore surjectivity of δ_M, and those N−1 inputs suffice exactly. There are no X inputs. The rank j of the τ readings is the number of tame directions among the two nonisotropic axes: one or two. Indeed the places over three have Π⊂FD and T annihilates R₁ there, while §1 gives full scalar plane with unramified first images when r is unramified away from three. At r=0 away from three, plane torsion with nonzero τ gives pure FD. In the unramified case of §1 we can use nonzero t throughout. Each coupled direction contributes its asserted nonzero reading. All comparisons are fixed before the scalar is globalized as in middlestart, with unchanged sum. In particular the local multiplicity of the old tangent data need only be preserved at places where the invariant can be nonzero.

### 8.2. One missing matrix on B_P

We spell out the variant of middlemore because FR₁ is not contained in Π in this case. Let v represent the direction of r at the Q₃ site, so w spans the annihilator of v in plane coordinates. The admissible matrices are exactly

    S with vᵗSv=0.                                              (8.1)

This is a three-dimensional space including J and the torsion matrix −G⁻¹. The latter assertion uses isotropy of v. For the symmetric pure plane rows impose also uᵗSu=0 for each tame inertia direction u, from the ramified part of the coupled formula. Consequently their dimension is 2−j. For j=2 a binary quadric vanishing on three different projective directions is zero. For j=1 take b vanishing on the tame direction. Then v=e_b, the tame direction is e_a, and only the symmetric off-diagonal matrix remains. Every admissible matrix satisfying these extra equations indeed gives a pure row: at three the plane is pure and at each coupled site the middle of Sr is a multiple of uᵗSu, while at the other sites with nonzero r the whole condition is unramified.

Carry out middlegraph:selection with the second-kind fresh primes, allowing B₀ of arbitrary dimension B as in middlemore. All its graph choices and the rank formula for A_P use z₀ in n=2−d_B+h−z₀ and the actual z only in constructing δ_M. These have already been supplied. In detail let G_mid and T denote the middle spaces there. The fresh coordinates make H_add^⊥∩T equal to the chosen lift of G_mid/E₀ plus B₀ (writing H_add for the relaxed scalar graph), with that lift including τ+ρ. The surjection onto the old dual and completion to an isomorphism in middlegraph:selection use the rank j of T on R₁ and reserve n+B−2+j pure private tests, with B large as needed. The proof eliminates g+B fresh coordinates exactly as in middlemore. Its hypotheses concerning the lifted classes hold since G_mid annihilates R₁ by pairing with opposite plane torsion on plane components in FD. The factorization of third-letter tests through the zero odd row tests and the pure plane tests still follows from H_add∩E₀^⊥⊂G_mid^⊥. Only the matrix count changes. Indeed, on B_P any global middle lies in G_mid and hence its plane lies in FD because X=0. The intersection H_add∩D=R₁ then gives exactly (8.1) with kernel B₀. Each admissible Sr has a lift since the prescribed graph intersection projects onto G_mid/E₀. Thus

    dim B_P=3+B,    dim A_P modulo its two torsion rows=1+B−d_B.

The pure odd plane kernel of A_P has dimension 2−j by the same codimension calculation of Π+F H_add as in middledirections:one. For j=1 it is congruent modulo torsion to the pure middle b, since b annihilates T. All remaining middle projections can be taken independent modulo R₁. None of the pure tests or graph completions requires any additional axes to be nonisotropic.

### 8.3. Primary and higher pairings

For j=2 take B odd and sufficiently large. In addition to B₀, the complement on B_P to torsion and mark has one further row with independent middle projection modulo τ and ρ. Indeed the two coupled forms uᵗSu give two independent functionals on the admissible symmetric matrices, and the torsion row gives a nonzero reading. The second-kind fresh primes separate τ and ρ as in middlemore. Thus the complement has even dimension 1+B and can be made nonsingular by the odd commutators there. On A_P the complementary dimension 1+B−d_B is even with independent middle projections. Its pairing can be made nonsingular by the additive commutators. The primary radical then consists only of the required mark and torsion.

For j=1 take B sufficiently large and even. The single symmetric row S is pure. At every active site the two-letter trial for it is locally Kummer after the middle correction of middlemore:away away from three and zero correction at three. Indeed at D₃ sites, r=0 with zero comparison. At Q₃ use Sr=kJr locally. Subtract k times the marked trial. The plane discrepancy is a scalar second letter over zero and hence belongs to F D_v^⊥. The middle discrepancy δ_S−kδ_J is a multiple of H by cyclicity and the quadratic value being zero. It belongs to D_v. This pair lies in the opposite local Kummer space by the direct sum at the end of §7. At the coupled sites the middle correction annihilates all global middle projections as in middlemore. Thus the symmetric row has zero primary pairing against every global row, and the old local conditions (a),(b) for its fourth calculation hold. At the remaining old sites with r=0 one may use §1 and the stated zero corrections, which only require vanishing on V_v.

The nonsingular B₀ block can be set as before. On A_P take one private test as radical: the complementary dimension 1+B−d_B is odd. Use the preliminary prescription for the distinguished b of middledirections:one against a different private test, and zero against the selected radical test, as in middlefour. All other entries needed are free by the independent middle projections. The secondary test pairs the one symmetric row perfectly against the chosen private test and the mark to zero. The secondary and fourth controls are precisely the restriction of middlefour and middlemore to S supported on the two off-diagonal entries. In particular the extra imposed zero S_{bb}=0 only removes a reading. The terminal transfer for the off-diagonal coefficient, the ordered first division and the scalar second-letter gauges are unchanged. Every plane in B_P is still a matrix multiple of r, as required when absorbing the last difference into genuine scalar lifts.

In both cases the actual global matching and return argument are now middleaxis:ordered, middlelocal:kernel, middlefour with middlemore:criterion and scalarassembly. There is just one final global twist and the degree used to return to Q is prime to three. This proves the same conditional conclusion as §5 in the nonzero movement triple case.
