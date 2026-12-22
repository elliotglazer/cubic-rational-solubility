# C20. An exact index obstruction for the other isolated residue sign

Use the cyclic quartic hypotheses, labels and notation of [wild-isolated.md](wild-isolated.md) §1, in the case

    3 split in Q(z),    v₃(w)=2h−1>0,    |v₃(s)|=h,
    d=(s/c_original)³ ≡ +1 mod 3

at the place with v₃(s)=h. The local points at three in that note remain available. The following is an obstruction to carrying over the *global method* of [assembly.md](assembly.md). It is independent of Sha finiteness.

**Proposition.** Let k be any finite extension of the Sylow field k₀ of [descent.md](descent.md) retaining the nontrivial cyclotomic sign. For every common scalar twist, in the conventions of paper/tamebalance.tex, the two global differences of first Selmer dimensions satisfy

    d(P)=d(E).

The equality holds for arbitrary local extensions and scalars at three, in the sense that

    Δ_D = d_D(P)−d_D(E)−[D:Q₃] = 0.

In particular the approach requiring d(E)=1 and d(P) even cannot be repaired in this case merely by changing auxiliary completions. It would need genuinely different global data or a different conclusion from the pairings. This is a limitation of the method, not a negative answer to the rational point problem.

## 1. A two-coordinate reduction valid over all local extensions

Fix the ordering at a place over three as in wild-isolated.md. Write λ=ζ−ζ², v(λ)=1. Then H₀=Q₃(ζ,√5), and the local Sylow base D₀ is fixed by simultaneous negation of λ and √5. Its sign character is unramified quadratic. The same descriptions after relabelling hold at the other place above three. Set

    a=(1+Y)/2,      g=(x−y)/2,       x=a+g,    y=a−g,
    b=(1+√5)/2,

choosing the sign of √5 so v(a−b)≥4. This is possible since Y²≡5 mod 9 and the two roots are distinct modulo three. We have v(g)≥6, and a,a−1 are units. Let D be a finite extension of D₀, H=D(ζ). Work first over H, and allow any common class C in H×/H×³. Write S for the scalar first Kummer condition of Z³=C u(u−1) in cube-class notation.

Let L denote the full mixed first Kummer condition over H, with the middle e and pair axes f₁,f₂ as in [private.md](private.md). The model is

    W³=C T(T−1)(T−x)(T−y).

There is an exact equality of local conditions

    L = f₁ S ⊕ L₂,

where L₂ on (e,f₂) is the first Kummer space of the Jacobian of the smooth projective genus-two curve

    B_C:      Z³=C T(T−1)(T−b)².

Here its two evaluations are

    (T−b)²/(T(T−1)),       T/(T−1).

The divisors divided by three on B_C represent the branch differences P_b−P_∞ and P₀−P₁, respectively. Indeed div Z=P₀+P₁+2P_b−4P_∞. The differences are independent: on a cyclic cover an invariant divisor which is principal has an eigenfunction, hence the orders at all branch points modulo three must be a multiple of the one relation just displayed. Thus these are coordinates on the full first Kummer group by the usual evaluation pairing for λ. The dimension of its first kernel is two by λ²=−3.

For the equality, f₁ S is present purely by the isolated-disk proof of paper/scalarplane.tex, Proposition scalarplane:one. Its coefficient is C since the gap and y(y−1) are cubes. The latter assertion uses d=y(x−1) a cube and v(x−y)≥6. For the other two coordinates compare evaluations on points over *every* finite extension of H. One may use differences from infinity, since both displayed functions there have value one. At points with v(T−a)≤0 simply replace a±g by b, with both ratios of corresponding factors cubes by v(a−b)≥4. If 0<v(T−a)≤3 translate T by b−a, preserving the external factors modulo cubes. The product of the two internal factors agrees with the square modulo cubes since 1−g²/(T−a)² is one to depth ≥6. These changes work in both directions.

At v(T−a)>3 the external factors have the fixed classes [b],[b−1]. The cube equation determines the class of the product of the internal factors, so the same projected row occurs on B_C near b. Conversely it occurs on the mixed curve near x. In each case the rational branch point is approached by nonbranch local points, using a local parameter on the normalization. For B_C this uses its unique rational point above the ramified label b. The same argument treats the analogous disk on the genus-two side. These comparisons pass to divisor norms and generate the entire images by moving divisors off the branch locus. They prove equality of the projections to (e,f₂). Moreover the component on f₁ of every mixed row lies in S by local orthogonality against the pure f₁ S and scalar self-duality. This proves the direct sum formula. No claim about separability of a family of Kummer germs is required.

## 2. An explicit symmetry of B_C

Over H the space L₂ is invariant under the rotation

    (u,v) ↦ (v,−u).                                         (1)

We give the algebraic derivation. It is convenient to start with C=1 as an equation coefficient. Put d₅=√5, t=b/(b−1)=(3+d₅)/2 and U=T/(T−1). Then s=Z/(T−b) has

    s³=(1−t)U/((U−1)(U−t)).

Solving the quadratic for U gives the hyperelliptic model

    Y₁²=s⁶+2(1+t)/(1−t) s³+1.

Use the two degree-two quotients of paper/scalarzero.tex, paragraph “The elliptic quotients”. They give an isogeny of the Jacobian to E×E′ with inverse up to a factor of two, where

    E: V²=X³+(q−3X)²,       q=−2−2d₅,
    E′: same with            q′=−2+2d₅.

For clarity the first quotient uses r=s+1/s, z=Y₁(s+1)/s², X=q/(r+2), V=qz/(r+2)². The second replaces s by −s and q by q′. The two invariant differentials dX/V pull back to

    (1−s) ds/Y₁,      −(1+s) ds/Y₁.

In this basis the deck difference σ−σ² for σ(s,Y₁)=(ζs,Y₁) has only the two off-diagonal entries, both −λ, on differentials. The involution ι:(s,Y₁)↦(1/s,Y₁/s³) acts by diag(1,−1).

There are two explicit 2-isogenies ψ₊,ψ₋:E→E′ over H. We specify them and their invariant differentials to verify all field and integrality assertions. For l=λ or −λ put

    u=(d₅+l)/2,      p=−(1+u)²,     p′=−(1+(−d₅+l)/2)².
    A=9+3p, B=3p²+18p−6q,       A′=9+3p′, B′=3p′²+18p′−6q′.

Then p,p′ are roots of the respective Weierstrass cubics, and

    −2A=u² A′,          A²−4B=u⁴ B′.

These are direct identities using l²=−3, d₅²=5. In x=X−p the source has V²=x(x²+Ax+B). The map

    x₁=x+A+B/x,       V₁=V(1−B/x²)

has equation V₁²=x₁(x₁²−2Ax₁+A²−4B), by substitution. It extends to a degree-two morphism carrying the origins to each other, with kernel the origin and x=V=0. Thus it is an isogeny. The final coordinates on E′ are X′=p′+x₁/u², V′=V₁/u³, proving that the differential multiplier of ψ_l is u.

Use on E×E′ the endomorphism

    W = [ 0      ψ₋^∨ ]
        [ ψ₊       0  ] .

Both off-diagonal multipliers equal u₊=(d₅+λ)/2, since u₊u₋=2. Transport W back by the displayed quotient isogeny. This defines a quasi-endomorphism with only powers of two in the denominator, sufficient integrally at three. It commutes with the deck and anticommutes with ι by the differential matrices. Indeed commuting with σ−σ² suffices since 1+σ+σ²=0 on this Jacobian. These differential calculations imply the equalities of homomorphisms in characteristic zero. We also have

    W⁴−W²+4=0,

since u₊²=(1+d₅ λ)/2. Commutation with the deck descends W to every C twist over H. In particular it preserves the first Kummer condition. This is a direct construction of the extra multiplication behind (1), without an appeal to a list of CM values.

To identify the action modulo λ use the untwisted geometric kernel. The involution ι exchanges the two branch points over s=0 with those over s=∞. These two pairs are the positive and negative label pairs 0,1 and b,∞ of the original cyclic cubic cover. Consequently it exchanges the two indicated branch differences up to signs whose product is one. On their evaluation coordinates its matrix is therefore the interchange up to an overall sign. In these coordinates the induced W anticommutes with this matrix. This conclusion is unaffected by a scalar in the evaluation convention or by identifying the first kernel with its dual via the polarization: one may transport the entire pair of operators by the same pairing. Equivalently ι conjugates the deck difference to its negative, which contributes at most a common sign in this identification. The matrices are the same on the twisted kernel since deck twists act trivially there.

An anticommuting 2-by-2 matrix has the form

    [ a   b₁ ]
    [−b₁ −a  ] .

Its square is scalar a²−b₁². The polynomial of W reduces to (W²+1)²=0, forcing a²−b₁²=−1 over F₃. Thus a=0 and b₁=±1. This proves (1).

## 3. Descent of dimensions

When H/D is quadratic, its involution on the labels induces T↦1−T together with conjugation of coefficients. In first cube coordinates the mixed B condition over D takes the invariant middle and anti-invariant plane entries, as in [private.md](private.md) §5. In particular on L₂ the involution is

    (u,v) ↦ (ū,−v̄).

It anticommutes with (1), so the two eigenspaces have equal dimension. This assertion uses only stability under the rotation, not descent of the quasi-endomorphism to D. The dimension of L₂ over H is 2+[H:Q₃] by the local square relation and the size of the first kernel. Hence the signed part on these two coordinates has dimension 1+[D:Q₃]. The f₁ coordinate contributes exactly the additive elliptic first condition by §1. Subtracting the two-dimensional invariant first kernel on the threefold and the one-dimensional one on the elliptic gives Δ_D=0. If H=D, the same formula follows immediately from the local square relation, with all kernels split.

There is also a direct obstruction to obtaining the split private sites of [critical.md](critical.md). At any split place the pure middle space on (e,f₂) equals the pure f₂ space by (1). Thus if Ξ⊂FD as there, every such pure middle character already belongs to the scalar condition. The same observation applies to the *opposite* pure middle over a nonsplit site, since it selects the same anti-invariant classes as the B plane. This differs from the original sign of [assembly.md](assembly.md).

## 4. Outside three and the global formula

At a split place away from three both local indices vanish. At a nonsplit place away from three the sign is unramified. Over the original Sylow base the lines have trivial inertia there: a nontrivial cyclic tame image of order three would have to be conjugated to its inverse by Frobenius, impossible in H₃. The wild image has order prime to three, so contributes nothing. This persists under all extensions.

Before common twisting, normalize the scalar to the Fermat model with zero first digit. Inertia on the mixed ordinary lattice is then identity modulo λ² by zero opposition and the vanishing movement on inertia. In the ordered family the reduction over the sign extension is semistable by [tame.md](tame.md) §4. Thus the inertia action is unipotent with square-zero difference of Eisenstein rank at most one, as there. If nonzero, the primitive generator of the image line has isotropic reduction and both its middle and plane projections are nonzero by anisotropy. This line would be Frobenius stable. But on the reduced first space a negative Frobenius acts by opposite signs on the middle and the plane. No such line is stable. Consequently the normalized action is unramified. The same conclusion also follows from the fixed lattice argument of paper/scalaraway.tex using zero opposition.

A common twist unramified on inertia leaves good reduction, and both indices are zero by the unramified conditions. A twist ramified on inertia leaves only first-kernel three-primary torsion over the sign extension because the new inertia difference divided by λ has invertible reduction. Descent gives the two indices −1,−1 as in paper/tamebalance.tex. Thus there is no finite contribution away from three to their difference. Summing the isogeny dimension formula in tamebalance:indices, the archimedean difference is −[k:Q], cancelled by the total of [D:Q₃] over three. The global kernel terms are identical for the two isogenies, proving the proposition.
