# C20. A nonsplit tame triple in the two-sign positive comparison

This extends [positive-nu.md](positive-nu.md) to families where **no noncentral tame ramification is required**. It uses a different kind of suitable tame place. We keep the manuscript's norm-prime and three-primary Tate–Shafarevich finiteness inputs and the proposed arithmetic supplement [C23/nu.md](../C23/nu.md) §§1–8. The two-dimensional scalar target is retained. The incomplete three-dimensional scalar argument of [positive-all.md](positive-all.md) is not used.

## 1. Statement and example

Keep the cyclic quartic hypotheses, isolated d≡+1 regime at three, and tame local condition of positive-nu.md §1. In place of its assumption of noncentral inertia at p, suppose that at some place of the quadratic label field k₁ over an odd rational prime p≡−1 modulo three splitting in k₁,

    v_p(s)>0,         b,c are units.

Then X has a rational point under the stated inputs. In particular, the condition is compatible with the movement over the ordered field ramifying **only over three**.

For an example take [patterns.md](patterns.md) with D=229, n=1 and j=44. Thus

    r₀=√229,   b=(r₀−9)/(r₀+9),   c=24/(r₀+9),
    w=3/4,     s=−(15+r₀)(1+44r₀)/(2(1−44r₀)).

We have the following reductions.

| modulus | r₀ | s | c | b | 1+s³ |
|---:|---:|---:|---:|---:|---:|
| 9 | 7 | 6 | 6 | 1 | 1 |
| 17 | 5 | 0 | 9 | 7 | 1 |
| 37 | 9 | 10 | 26 | 0 | 2 |
| 43 | 10 | 32 | 42 | 34 | 3 |

The first row gives h=1 with d≡1. At 17 the condition of the statement holds. The only possible noncentral tame inertia was at 37, excluded by the displayed unit sum. At 43 the certificate of [ordering_split.txt](ordering_split.txt) applies, giving geometric simplicity and independent movements. The real sign of s at the positive square root makes the discriminant positive. Thus the example satisfies the requirements. Varying the coefficient point among multiples of P₂₂₉ sufficiently close to the given one at 3,17,43 and then the norm parameter j, imposing the unit sums at the other varying divisors of b as in patterns.md, gives a Zariski-dense set of such ordered examples. At 17 one keeps b,c units and s of positive valuation, all open conditions. The real positivity and 43-certificate are kept as in that argument.

## 2. The extra local index over Q_p

The labels are defined over Q_p because Y²=(1−s³)²+4(s/c)³ reduces to one, with p odd. Either x,y converge to 0 together or they converge to 1 together. In the first case the relations

    y(x−1)=(s/c)³,       x(y−1)=(bs/c)³,       x−y=s³

show that x,y,x−y all have the same positive valuation 3v_p(s). The second case is equivalent by interchanging 0 and 1 with the paired labels. Thus the cluster is an ordinary triple, with three distinct directions on the inner component. Here χ=ν is unramified negative over Q_p and the ordering extension is the unramified quadratic K.

Take C=1. Over K all the relevant unit label differences are cubes since they come from Q_p, and the valuations are multiples of three. Thus r=0 and the scalar-normalized ordinary mixed action is the identity modulo λ². Over K the split-sign scalar first condition is unramified. The mixed first condition is

    unramified part wᵖᵉʳᵖ,          ramified part ⟨w⟩,                 (1)

where w is the reduction of a primitive generator of the toric Tate image. It is isotropic and has both middle and plane nonzero.

Here are details to check specifically that the ramified part is present. The stable marked line has two components; on the outer component the cubic cover reduces after normalization to a cubic root of a linear function up to a constant and a cube. On the inner component it is a cubic root of a polynomial with three distinct simple roots. Both components are geometrically connected. Their node has exponent three and lifts to three unramified branches. Consequently the dual graph has two vertices and three edges, of first Betti number two. Equivalently in the annulus between them the three internal factors are T³ times a principal unit and the fourth is −1 times a principal unit in the near-zero orientation. The three cube roots exist over K on this annulus. The semistable description of tame.md §4 therefore has a torus of rank two, split over K. The toric monodromy calculation of paper/inertiadefinite.tex and middlemore:away gives nonzero unipotent inertia R with (R−1)²=0 and Eisenstein rank one. The image is isotropic and its primitive perpendicular is the fixed lattice. The indicated nonzero components of w follow by anisotropy of the plane and nondegeneracy of the middle.

Let Q be arithmetic Frobenius over K. The action on the rational quotient by the fixed lattice is one by the split torus description in middlemore:away. Alternatively its eigenvalue has finite order and is one modulo λ² by zero first digits, hence is one. On the rational fixed lattice Q−1 is invertible by finiteness of local three-primary torsion. Thus Q fixes a vector mapping nontrivially to the quotient. Rescale it to x so that (R−1)x is a primitive vector lifting w. This gives a local torsion point x modulo the ordinary Tate lattice with first Kummer inertia w and Frobenius zero. The fixed lattice gives all unramified wᵖᵉʳᵖ by solving with Q−1 there. These dimensions exhaust the local condition and prove (1).

In descending to Q_p all three mixed B coordinates and the scalar A coordinate are of character χ. In each copy restriction selects precisely the ramified line over K, as in positive-nu.md §4 using the square of a Frobenius lift. Therefore

    D=0,       L=⟨w⟩,       d_v(E)=0,       d_v(P)=1.                (2)

The invariant first kernel is zero in both cases. In particular the projected plane has one departure, Ξ=0, E₀=G=0 here. The actual comparison over K is the unramified marking argument of tame.md §4, and descends by restriction and corestriction. The old scalar invariant is zero by r=τ=0.

For a second summand over the same place take the **unramified cubic** Q_{p³}. This kills the unramified center over the sign extension. Inertia on the lines is already trivial by tame.md §4. Now take a ramified common scalar. Over the quadratic sign extension its inertia difference on the ordinary mixed lattice divided by λ is invertible modulo λ since the original inertia difference was zero modulo λ². Division of first-kernel points gives precisely the three ramified scalar lines. The same computation applies to the scalar. The adjusted unramified reading can be taken zero by using C=p. Descent keeps all the ramified lines. Both local conditions are direct, the marking is zero after sign restriction and the indices are (+1,+3). There is no need to kill the infinite toric inertia on the mixed Tate module.

## 3. The working field and the graph

Use the notation of positive-nu.md §§2,5–6. Take k totally imaginary of degree eight over k₁ if h≥2 and sixteen if h=1. As there, impose disjointness from the fixed data. Use the two fields of §2 above the distinguished place of p and fill the remaining degree by copies of K with C=1. At other original places away from three take repeated copies of the full ordering algebra and the same comparisons as in positive-nu.md §5.

At each place over three use a split coupled site H with C=λ if h≥2 and H' with C=λ if h=1. The gap, center and second letters at h=1 are treated in positive-nu.md §3. At **one** of the two places add two nonsplit copies of D₀ with C=1 and C=4 respectively. At the other place add H with C=4. Here D₀ is fixed by simultaneous negation of λ and i, so χ is unramified negative there and ν trivial. The prescriptions have the required total degrees.

At the D₀ copy with C=1 use the actual comparison of wild-isolated.md. Its scalar first condition is the whole additive-grade group with basis [ζ],q,n₀, with n₀ unramified. The pure middle and full middle both equal the line of [2]. The mixed plane is pure and contains the two copies of ⟨q,n₀⟩ together with the [ζ] direction on the isolated axis. It omits the [ζ] direction on the movement axis. At the D₀ copy with C=4 the plane is exactly the two scalar copies, each ⟨q,n₀⟩, and the middle is again [2]. These calculations are positive-pair.md §2.2. For the latter coefficient the actual comparison of positive-nu.md §3 descends by restriction and corestriction from H, including at h=1. That section's argument for the old sum via the unramified extra primitive applies after sign restriction. Thus all recorded comparisons satisfy the old invariant sums.

The D₀ first dimensions are 3,6 for C=1 and 2,5 for C=4, with kernel dimensions 1,2. After subtracting the half and three-half degrees their contributions are (+1,+1) and (0,0). The split sites and complex places cancel as before. Consequently

    (d_E,d_P) = (0,−1) + (0,1) + (1,3) + (1,1) = (2,4).

The first term is the global kernel difference, the next two are §2. Do not add another negative increment. Include two fresh direct sites v₁,v₂ of split signs and lines with scalar valuation one, as well as class-group controls and the extra positive prime paying the initial scalar as in positive-nu.md §5.

Use U,V,Hν,Hχ,D,L,Π,Ξ,T,E₀,G, e,g as there. We have Ξ⊂F₂D and F₂R⊂Π, with R=⟨α,β⟩. The dimension of

    Z=F₂D/(Π∩F₂D)

is one. It reads just the [ζ] entry on the missing axis of the exceptional D₀ copy. Let u be that axis, and choose a basis so u=e_β, that is, J e_β is the available axis. Put a=dim Π/(Π∩F₂D). Then

    dim T=e+g+a,      dim L=e+2 dim D−1+a,
    dim Hν=dim U−dim D+2,      dim Hχ=dim V−e−a+1.

The last formula follows from d_P=4 exactly as in positive-nu.md §6.

At the split coupled site over the same place of three there is a pure projected departure supported on the axis u. More explicitly the space of plane projections modulo F₂D there consists of u times a nonzero subspace of U/D. Take a row (t₀,x₀) in L supported there, with x₀ modulo F₂D equal to u w₀ for w₀≠0 in W=U/D. Then t₀ is nonzero modulo G by the projection isomorphism Π/(Π∩F₂D)→T/G. Choose a local splitting of W into U, taking representatives supported at their original sites. Let d₀∈D be [ζ] at the exceptional D₀ copy only, and let l be a functional on W with l(w₀)=1. Set

    Hν = R + {w+l(w)d₀ : w∈W}.

This gives A_E=R, B_E=0. The chosen tilt makes a departure proportional to x₀ impossible on a mixed B row whose plane lies in F₂Hν and whose middle modulo G is proportional to t₀. Indeed x₀ itself is supported away from D₀, whereas the lift of u w₀ in F₂Hν has nonzero reading in Z. Adding F₂R does not change that reading.

The cost of Sr has both axis equations by the two coupled sites over three. Every D₀ site has both q axes pure, and in §2 we have r=0, so there are no additional costs there. If there is any noncentral tame ramification the corresponding split site imposes one diagonal equation, giving rank three for this cost. Otherwise its rank is two and the kernel consists of the skew line and the symmetric off-diagonal matrix S with S₁₂=S₂₁=1 in the chosen axis basis. Indeed the other split toric sites have r=0, and the remaining unramified comparisons have zero cost.

Take a lift Ĝ of G/E₀ in G containing τ. If the cost has rank three put

    Hχ = (a complement of T in V) + Ĝ + ⟨t₀⟩.

For rank two use an ordinary additive μ nonzero only at v₁ on the local ramified line annihilating T, and an odd b₀ nonzero only at v₂ on the pure middle line E₀. Use

    Hχ = (a complement of T in μ^⊥) + Ĝ + ⟨t₀,b₀⟩.

Both dimensions are as prescribed. These recorded images are simultaneously achieved by C23/nu.md §1, retaining R, τ. The additive μ and odd b₀ become actual global classes by specification of their recorded images. The auxiliary switches are direct and eliminated when working with these images.

For a mixed B row the middle modulo G is proportional to t₀. The tilt calculation forces this coefficient zero, so the plane belongs to F₂R. Every matrix plane occurs since Ĝ lifts G/E₀, and the pure middle is zero or the line of b₀. The two configurations are therefore respectively

    (i)   A_P=0,        B_P=⟨t_e,(0,Jr),R₁,R₂⟩,
    (ii)  A_P=⟨(μ,0)⟩,  B_P=⟨t_e,(0,Jr),(0,Sr),R₁,R₂⟩.

Use d_P=4 and in (ii) the pure row μ annihilating T. In (ii) one takes b₀ as one complementary row. In either case the two complementary middle characters are independent modulo τ by the cost calculation. The middle parts of the third-letter tests annihilate G because Hχ surjects onto G/E₀. Thus every test splits into a zero-middle test and a test whose plane partners are scalar dual Kummers. At the sole exceptional site J e_β is the available axis, by construction. This gives the ordered pure-plane condition of middleaxis:ordered on every site.

## 4. Checking the symmetric row when all tame movement is unramified

Case (i) uses exactly C23/nu.md §§2–6 as in positive-nu.md §7, now employing the ordered α point at the exceptional site. The remaining check for (ii) is the local comparison and the terminal arithmetic in §§7–8 there.

Keep the original axes as in §3, swapping them if necessary. Let S be the symmetric off-diagonal matrix. For the fixed old second comparisons Y_v take

    δ_S=−rᵗSr/2,         Δ_S=δ_S.

Products in this primitive are pointwise. We claim that local corrections w_v in the scalar dual conditions make

    (λΔ_S, Sr+λ(SY_v+w_v))                                     (3)

locally Kummer on the threefold. The plane entries separately are then local scalar Kummer lifts through the same precision.

At the wild sites r is supported on a single axis. Thus Sr=kJr for a sign k, and δ_S=0. Subtract k times the marked trial. Its remaining plane second letter is (S−kJ)Y_v, belonging to the scalar dual group since the first difference is zero. Its remaining middle second letter is −kδ_J. At a split coupled site the line action is cyclic through q, hence δ_J is a multiple of q after restriction and belongs to G=S_C on this site. The equality G=S_C on the two-coordinate pair was proved in positive-pair.md §2.1, with its degree-six residue variant in positive-nu.md §3. At a split H with C=4 the same conclusion holds because δ_J is in ⟨q,n₀⟩⊂U₂. Thus in both cases the required middle can be obtained with a scalar plane, and w_v accounts for the difference from that plane. At the nonsplit sites D₀ the second middle is additive. Both q,n₀ annihilate the full first odd middle [2], and the first plane splits off. Thus the required middle is available purely in the dual condition. These assertions apply also to h=1 since the line action factors through q and n₀ there. The quadratic primitive δ_S and the signed middle satisfy these comparisons on the full local group, or by projection from the sign group when taking the representative modulo local coboundaries.

At a tame place with r=0 on the sign group, the trial has zero first entry and zero second middle there. Its second plane is scalar dual and can simply be removed by w_v. Where r is nonzero and unramified, the normalized factor has good reduction by tame.md §4, and on the sign field the trial is unramified and Kummer. At all fresh direct sites with trivial movement use the zero comparison. These verifications descend by averaging the difference classes, since the extension splitting both signs has degree dividing four and the image of the local corrections is stable under it. This proves (3).

The local corrections pair trivially against every global B_P plane, since those are Sr-type planes inside F₂D. Hence S is in the primary radical by the usual sum formula. A common shift of the old Y by a multiple of r preserves this assertion and (3), using the pure Sr. For the fourth test form x_S=(d_S,Δ_S,Sr) as in C23/nu.md (10). The first equation there is locally soluble by extending (3) and the separate scalar pair through one more letter and comparing the planes. At split signs where r≠0 adjust d_S modulo scalar conditions against Jr to annul [x_S∪η], using the nonzero local linear form. Where r=0 on the sign extension the only possible term is the middle pairing, which is zero since Δ_S vanishes there. At nonsplit χ the degree-two group of the trivial coefficient vanishes. These local changes are simultaneously available by B_E=0. In particular choose zero d_S modulo scalar conditions at the direct sites of nonzero μ, where x_S then is Kummer by division of the dual kernel points. All degree-two globalizations use the class-group enlargements for both signs. Thus the two cochains of (10) exist. Independence of the old fourth comparison from higher choices follows by subtracting the two pairings with (3) and its scalar plane as in middlemore:criterion. The two w_v terms cancel because the first plane entries agree. A common lower shift pairs to zero by the second equation of (10).

## 5. Terminal controls and the extra signs

We give the modifications to [C23/nu.md](../C23/nu.md) §§6–8 explicitly.

First the restriction of μ to recorded sites is zero away from v₁. It may have further support at the auxiliary graph switches, all of them split for χ with direct conditions. After restriction to both signs they split the lines, their r is zero, and the ordinary middle annihilator is the scalar ramified line. Any negative ν switch has zero local plane cohomology already on the base. Thus every nonzero μ site has the ordinary direct calculation required in C23/nu.md §7. No use of a nonzero ρ is necessary here. In particular in the equations

    dL_μ=μ∪r,      dV_T=μ∪Δ'_T+L_μᵗ T∪r      (T=J,S)

one may choose L_μ locally scalar Kummer since the first product is zero on the local sign groups, R is zero wherever μ is supported and B_E=0. If the signed representatives of r are not literally zero on an involution, perform this choice after sign restriction and project the difference cosets by averaging. On the support of μ the corrected second middle Δ'_T is on the direct middle line, annihilated by μ. This follows from the vanishing of the first movement, the direct second Kummer condition and the corrected lift from the primary radical. At other places use scalar local duality for L_μ and r or trivial-coefficient degree-two vanishing. The private site hypotheses of §7 are used only for these calculations, the zero old choices and independence of the relevant additive μ. They hold here with one recorded private site because the middle and plane groups were selected independently. In particular μ can lie on the scalar line itself there. At every such direct site the actual second letters are prescribed by the preliminary and terminal choices, and the comparison in (3) is zero after sign restriction.

Any additional middle tests have scalar-dual plane partners as in §3. Use C23/nu.md §6 for these. In the equation dL=μ'∪r the possible negative-χ places where ν=χ have zero movement, including the triple place in (2), and at D₀ we have ν trivial. At split signs apply the plane kernel argument of middlelocal:kernel. The degree-two correction for dV uses B_E=0. The controls for the other tests use elements dual to them and zero on μ.

Here S_{ββ}=0 but S e_β≠0. The one-row form of §8 therefore applies. To see this directly, let g_α,g_β be positive duals to r and z₁=[g_α,g_β]. Let h be positive dual to μ and zero on r and the other independent first readings. The commutator [z₁,h] varies the J reading by a unit and does not change the symmetric reading. The commutator

    [g_β,[g_α,h]]

varies the S reading by a unit times S_{αβ}, using the displayed differentials. Both outer entries of this last commutator fix the selected cubic sheet, since the inner commutator is positive and kills α. Any simultaneous J change is corrected by the first commutator. This gives a nonzero secondary entry against S and zero against J, preserving the elementary and primary controls. For the fourth test use

    [g_β,[g_α,z₁]].

The inner value of x_S is (−D_{z₁} S e_α,0,0) with D_{z₁} nonzero skew. The resulting change of the fourth primitive is a unit times S_{βα}, using the pairing with J e_β. Again the outer entries fix the cubic sheet. This leaves all lower controls unchanged as in §7. As in that note all actual readings use squared representatives and division by two at the new χ-positive, ν-negative primes. These commutators preserve the abelian product over the nonnormal cubic. All controls and the lift of the α order are fixed before the one use of normprimes:product.

For clarity on the finite groups in (i), the zero A_P kernel implies K_B=D_B[3]. Its dimension is even by the perfect alternating pairing, and the primary radical inside K_B has dimension at most one because the two complementary rows pair nontrivially. This radical must therefore vanish, so the mark is genuine. Moreover λD_A on three-torsion is exactly this radical, and λ on D_A is injective. Thus D_A=0 and D_B is killed by λ. A last B_P row suffices to remove the obstruction of the matched lift. In (ii) use the secondary and fourth pairing argument of C23/nu.md §7, the full radical modulo torsion being spanned by S and J and the opposite radical by μ. In both cases the available B_P planes are precisely the genuine scalar matrix planes. The ordered α point gives the only needed exceptional axis by §3. The genuine three-letter comparison, graph inversion and degree descent of positive-nu.md §7 now apply to this single scalar. This proves the conditional statement.

The argument does not ensure such a tame triple exists for every parameter. In particular having s supported entirely over three would preclude the place in §1.
