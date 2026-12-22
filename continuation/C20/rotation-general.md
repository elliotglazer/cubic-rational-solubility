# C20. Full rotations with one locally coupled comparison

This extends [positive-c4.md](positive-c4.md) §§6–10 and [C23/c4.md](../C23/c4.md) to **arbitrary wild profiles** when there is at least one coupling. The prime input is ordinary Schinzel for one irreducible polynomial, as in C23. In particular the result here does not follow from the manuscript’s trace-zero norm theorem alone.

## 1. Hypotheses and claim

Use the cubic realization of [descent.md](descent.md) §§1,3 or its parameter variants with the same data. We need the following properties.

* The graph over the ordering field F of degree eight over Q has the scalar definite pair, lengths (2,2), zero opposition and full Heisenberg line group. The signed descent, signed permutation form of the scalar pair, common scalar parameter, compatible plane basis and full independent cyclotomic and order-four rotation characters are those of [positive-c4.md](positive-c4.md) §1. In particular the only marked plane is a nonzero multiple of Jr.
* X is everywhere locally soluble. Equivalently here X has a Brauer–Manin family by [tame.md](tame.md) §1. The field F can also serve to check local solubility by the prime-to-three degree theorem in the manuscript.
* At one finite completion of F, or any finite extension L thereof, there is a common scalar and an actual local marked comparison such that the scalar torsion digit τ is **not** a pure middle Kummer of the mixed factor. We call this a coupled comparison in this note. In the notation below it means τ∉E₀. The comparison need not come from a direction and the local extension degree need not be prime to three.

Then under the prime input above and three-primary Tate–Shafarevich finiteness for one of the terminal mixed factors, X has a rational point. The sharper alternative in positive-c4.md §10 applies. No elliptic or definite-pair finiteness input is used. In particular **any** locally soluble example with some noncentral tame inertia satisfies the third condition, irrespective of the three-adic cluster. Indeed [tame.md](tame.md) §§2,4 and the ramified first-condition calculation of middledirections:coupled give an actual comparison on a ramified scalar with E₀=0 and τ nonzero. The isolated positive profile of positive-c4.md supplies another witness at three, before signed descent.

## 2. The common scalar and the old invariant sum

At the initial finite set of rational places use all local factors of F. For each such factor K choose a point of X(K) in the good open for the tangent construction of basejoint.tex and take **both directions**. These are a quadratic étale algebra over K. The scalar values and actual marked comparisons come from its points, using the line on the cyclic threefold and compatible divisions as in basejoint.tex. Local points may be moved in a nonempty open since X is smooth and the local field is infinite.

The sum needed is that of the alternating combination

    Θ=YᵗJ∪r−τ∪δ_J,          dδ_J=rᵗJ∪r,         dY=−τ∪r.

It is enough to carry out the construction over F. There all the data are ordered and the sign is trivial. The proof of middlestart:unram applies unchanged there: the projection gives cohomology classes on the open of directions, and on every line stabilizer the movement and the central character vanish. The proof of zero residues needs no nontrivial cyclotomic sign. Frame changes are coboundaries as in that lemma. The resulting Brauer classes of the directions may be corestricted to X_F. The line group over F is H₃, so Br(X_F)/Br(F)=0 by tame.md §1. Take the initial rational set large enough for the spreading out used in middlestart:sum. The total of the local invariants over F at both directions is then zero, by global reciprocity applied to the constant classes. Taking any fixed number of copies preserves this assertion.

For explicit degree accounting write l=[L:Q_p] for the chosen witness above a rational prime p. Use a totally imaginary working field k/Q of degree

    n=32+96l.

At p take **two** copies of the ordering algebra with both directions as above (total degree 32) and 96 copies of L with the witness comparison. At every other initial finite prime take 2+6l copies of the ordering algebra with both directions. All repeated copies within each choice have identical localized data. The multiplicity of every local comparison is even, and the supplementary multiplicities are zero modulo three. Hence the alternating invariant sum remains zero. This degree is prime to three. It is deliberately nonminimal. Local approximation on a monic polynomial and total ramification at a further good prime unramified in all the fixed extensions give the required disjoint field, as in positive-pair.md §3. All the specified completions contain the local ordering field.

The possible preliminary choice of plane chart for the secant argument of C23/c4.md causes no circularity. Over every completion of F the norm surface attached to the rational data has points after an extension of degree at most two by the local divisions on the directions. For the contracted plane this suffices by restriction and corestriction since its class has order dividing three. Equivalently one may directly contract over Q(ζ), where each local obstruction dies after an extension of degree a power of two, using the same directions over F. Thus the contracted plane splits and a chart can be chosen before the final old set. Good extra primes and class-group controls added after choosing k have unramified conditions and change neither the sum nor any index. As in positive-c4.md §3 use the independent signs and a further positive prime splitting the lines to obtain the initial global scalar with all the prescribed localizations. The corrections below require only valuations at fresh sites. All the extra ramified sites are pure on the lines, with zero local comparisons over the sign cover.

## 3. Automatic index and parity

Use U,V,D,L_v,Π_v,E_{0,v} as in positive-c4.md §§6–7, writing L_v for the mixed first Kummer condition locally, separate from the completion L above. At each initial finite place v both signs split. Write 2d_v for the dimension of its one-coordinate local first cohomology group. The split local scalar and mixed conditions are Lagrangian by local duality and the principal polarizations at three. The pairing on the mixed first kernel uses the orthogonal sum of a nondegenerate middle and the plane. Hence

    dim D_v=2d_v,     dim L_v=3d_v,     dim E_{0,v}≤d_v,
    dim Π_v−dim D_v=d_v−dim E_{0,v}≥0.

Equality in the last inequality would make E_{0,v} a full Lagrangian on the middle. Orthogonality of L_v to that subspace forces every middle coordinate to belong to E_{0,v}. This is impossible at the witness since the torsion row has middle τ. Let

    S=Σ_v (dim Π_v−dim D_v)=a−z.

The sum is a positive even integer by the repeated comparisons. There is no restriction on the individual projection deficits. All split choices have local dimension indices zero after the usual archimedean adjustment. The baseline is therefore (d(E²),d(P))=(0,−1) by positive-c4.md §3.

Use the following fresh large good primes with pure line action and scalar valuation one:

* S/2−1 primes of type χ negative, ρ=I, each giving (−2,−1);
* S/2+2 primes of type χ negative, ρ of order four, each giving (0,+1).

Reserve one prime of the latter type as the removable r₋. The local analysis is positive-c4.md §§3,6. All have Π=D. Hence

    d(E²)=2−S,                   d(P)=2.

A negative scalar index presents no obstruction because the construction never requires a basis of the scalar first group by actual points. The only scalar line needed is F₉r. In particular with N=dim U, m=dim V,

    dim Hρ=N−dim D+2−S,       dim Hρ+dim Π=N+2,
    dim Hχ=m−dim E₀.

At every place r and Jr lie in Π by the torsion and marking. Globally τ is outside E₀ by the witness. Choose Hχ complementary to E₀ containing τ, then use the F₉ rank improvement of positive-c4.md §7 to impose Hρ∩Π=F₉r. Its proof only uses the two dimension equalities above. The previous injectivity and the opposite injections persist. The mixed first groups become B_P=⟨t_e,(0,Jr)⟩ and A_P=0.

## 4. Terminal comparison at an unrestricted defect

The only extension needed in the hypotheses of C23/c4.md §1 concerns an old split site where D_v is not contained in Π_v and τ_v might be nonzero. At such a place **both** first divisions are ordered. On each coordinate use the proof of middleaxis:ordered. In a common frame the two second letters agree with the chosen ones and a change of further divisions changes the third plane letter by a vector in

    (F₃ τ_v)² ⊂ Π_v.

The inclusion is exactly division of the two mixed plane kernel points, since the first plane digit is the scalar digit. The same remains true after applying J. If these changes induce middle letters, take them as part of the local middle comparison. They will be globalized by complementarity. Thus every pure last-letter test vanishes, even at **two** defective directions and with no hypothesis on τ_v. This proves the required extension of the terminal input, without a prescription on the unknown prime.

The remaining special nonsplit-χ sites have ρ=I and hence individually defined axes, or have order-four rotation requiring no special orders. At the additional unchanged order-four primes with ramified scalar, one should specify the original coefficient, since they are not removed. The local realization of that prescription is treated in §5 below. Conditional on it, apply C23/c4.md §§2–8. The alternating invariant sum was verified in §2, and no separate central Frobenius prescription is needed. All middle tests vanish by complementarity, so a single global scalar and the two genuine rotations of its ordered point give the desired three-letter lift. The mixed groups and graph inversion conclude as in positive-c4.md §§8,10.

## 5. Ramified scalar at extra order-four places

At a fresh good prime with χ negative and pure order-four rotation the plane cohomology vanishes at every required precision by C23/c4.md §7. Thus we need only the specified coefficient, of valuation one modulo three. Here is how to prescribe this in the secant chart of C23/c4.md §3 despite the two axes being interchanged.

Work over its sufficiently large residue field of odd order q, with the finite exclusions of the chart fixed beforehand. The boundary line D₀₀ of that note is rational since the pure rotation sends subscript zero to zero. In the pencil of planes through D₀₀ take one whose residual conic C is smooth. There are only boundedly many bad planes. Indeed over an algebraic closure, with coordinates as in C23 §5, D₀₀ is x=z=0 on xy(x+y)=zt(z+t). Substitution z=kx leaves the conic

    y²+xy−k t²−k² xt=0.

Its determinant is k(1−k³)/4. This also shows the property persists after good reduction. The conic is not a contracted line of either chart.

Take a rational point x₀∈D₀₀ outside C and the other boundary lines. The conic has q+1 rational points. For instance diagonalize its nondegenerate ternary form. Setting the third variable to one gives a solution by intersecting two subsets of size (q+1)/2, and projection from that solution parametrizes the conic. At most two lines through x₀ are tangent, so at most (q+1)/2+1 of the q+1 rational lines through x₀ in the plane meet C rationally. Choose one of the others avoiding the finitely many excluded chart points. Its two intersections are conjugate over the quadratic sign field, and together with x₀ form a transverse secant of the cubic. This gives a simple zero of the secant polynomial by the reduced boundary and the local isomorphism of pair coordinates in C23/c4.md §§3,5. Hensel lifting now gives valuation one with prescribed leading unit. The unit may in fact be arbitrary because every local unit is a cube at this sign. The terminal ratio therefore vanishes at each such unchanged old place. There is no new plane constraint or contribution to the central test.

For the same reason, at a pure order-four place with χ positive one may use rational secants with two rational intersections with C to vary the parity of the norm order while keeping its cube class. The number of these secants is at least (q−1)/2, by the same counting argument.
