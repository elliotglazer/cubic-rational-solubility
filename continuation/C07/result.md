# C07. The reversed elliptic pencil and the conductor-three CM case

Work in progress. All notation is as in paper/reversebridge.tex unless changed. Geometric descent and all global analytic and Sha hypotheses in the drafts remain hypotheses. Below the branch Jacobian J is distinguished from the moving elliptic curve of notes/reverse-pencil.md.

## Scope and companion notes

* [pure.md](pure.md) gives a direct pencil argument for every rational reversed frame with d,w nonzero, u and U independent, and arbitrary h. It uses (E) over Q and **adds Schinzel for pairs of irreducible cubics**. If [u]=0 and [U]≠0 it instead adds Schinzel for a pair of degrees 2,3. The distinction matters even in the exceptional d=−2 case.
* Within the original draft hypotheses, §§4 and 6 treat d=−2, U=−9, u and U independent for a=0, for a=1 with [uU]₃ nonzero, and for every a when w₃ is unramified. Here a=v₃(u) mod 3. [C08/donor.md](../C08/donor.md) treats the further a=1 case. For a=2 with ramified w₃, [zero.md](zero.md) gives a direct CM lift using the two-norm input when u=±w locally at every q≠3 ramifying w. The remaining case in these approaches has a=2, ramified w₃ and at least one such q with u=−U.
* §5 records a rank obstruction under a different choice of terminal prime. §7 rules out one geometric change of embedding. [spin.md](spin.md) studies an auxiliary analytic estimate. None of those arguments yet proves the remaining case under the original draft hypotheses.

## 1. The original field for the elliptic pencil

In notes/reverse-pencil.md use the original field k not containing ζ. Choose ω with ω³=bar A/A and bar ω=ω⁻¹ (as an action in the splitting field). The cubic splitting field over k of the norm equation is the cyclic field of w because restriction to K=k(ζ) sends w to [bar A/A]. Indeed the lift of the involution commutes with the order-three automorphism of K(ω)/K and η=d x₀+Aω x₁+bar A ω⁻¹ x₂ is fixed by it. The three independent linear coordinates on the cyclic field follow by the Fourier matrix and d≠0. Writing y=Z/X, the pencil is therefore defined over k itself, with split curve

    E_m : z₁z₂z₃=m((z₁+z₂+z₃)/3)³,   m=(1+y³/u)/d³.

Its rational cyclic permutation is free for m≠0,1 and translates by an ordinary rational point Q of order three. Thus the fibre is the image of ±w under E_m[φ]→E_m, with φ quotient by Q and ν its dual. There is no φ torsion boundary from E'_m[ν](k), whereas the ν boundary of Q is ±[m]. The latter follows by restriction to K and reversebridge. Suppose [m]≠0.

Off the fixed primes above 3, constants and resultants, for primitive (Z,X) the local φ conditions are as follows.

* At P₀=Z³+uX³ divisible, the special fibre in z coordinates is a split triangle. The cyclic translation takes the identity component to another component. The three coordinate flexes belong to the smooth loci of three distinct components, unchanged on resolving the nodes. Hence on the split Tate curve the quotient kills a component subgroup and preserves the multiplicative parameter, so the φ-image is zero. The ν condition is full.
* At P₁=Z³−uU X³ divisible, the reduction is nodal with its node at (1,1,1). The three flexes are smooth and distinct, and Q is in the identity torus. The split Tate quotient over the at most quadratic splitting field cubes the multiplicative parameter, giving the full φ-image. This descends by restriction and corestriction. The ν-image is zero. At a prime inert in k(ζ) this is identical with unramified conditions on both sides. Indeed H¹(k_v,F₃) is entirely unramified and H¹(k_v,μ₃) has zero unramified subgroup.
* Where X vanishes and Z is a unit, replace s=(z₁+z₂+z₃)/3 by Xs' in the independent coordinates s,z₁,z₂. The reduction is −z₁z₂(z₁+z₂)=Z³s'³/(u d³), smooth. All remaining good conditions are unramified.

These statements do not require simplicity of a prime factor. If f,g denote the respective φ,ν dimensions, put I=the Greenberg–Wiles difference f−g with actual fixed-place conditions and unramified conditions outside them. For any parameter respecting those conditions,

    f−g = I − # {distinct new P₀ primes} + # {distinct split new P₁ primes}.

In particular an unconditional assertion of g=1 after inserting many more P₀ tests than the number of rough P₁ factors would be impossible. If f=1 with w≠0 in Selφ, a sufficient test is that the primary alternating CT form on Selν have radical exactly ⟨[m]⟩. Indeed the only radical is torsion Kummer, so Sha(E'_m)[ν] is a nondegenerate subspace for the full CT pairing. Write A,A' for the respective 3-primary Sha groups. The quotient |kerφ|/|kerν|=|A|/|A'| is a square since the maps are adjoints, and dim kerν=g−1 is even because the CT form is nondegenerate modulo [m]. Since dim kerφ≤1 it is zero. Consequently w is Kummer, supplying a point. This uses finiteness of these two 3-primary groups. No CT hypothesis is needed if g=1.

## 2. Explicit CM gluing when d=−2, U=−9, h=0

The local formula of paper/reverseweak.tex identifies J with y²+6xy−y=x³. Its normalized quotient by Q=(0,0) has a₄=30,a₆=209. Completing the square and translating X=x+3 gives Y²=X³+729/4, hence after division by 3 in weights 2,3 and rescaling by 2 it is E=J': Y²=X³+16, the split CM label E(1) of reversebridge. The subgroup R₀=kerν has sign χ and differs from the ordinary CM kernel T. Choose the CM generator ρ so λ=ρ−ρ² gives λR₀=T=tilde Q, changing ρ to its inverse if needed. This works since all of E[3] splits over K and the ordinary line is unique over k. Use λ solely for CM multiplication in this paragraph and write D for the triple difference on B.

There is a k-isogeny

    h_D : E(−c) × E(c) → B,  (X₊,X₋) ↦ [(ρ^(−i) X₊ + ρ^i X₋)_i].

The sum of its entries vanishes. The affine permutation of the indices i↦χ(g)i+c(g) gives the two rotations ρ^c and ρ^(−c), as required. It intertwines D with diag(−λ,λ), with the sign twists understood. Before quotienting by ΔR₀ the matrix on entries 1,2 has determinant ±λ, so h_D has degree nine. Its kernel consists of (rR₀+tT,rR₀−tT), r,t∈F₃. Indeed these nine pairs map to Δ(2rR₀); here ρ=1−λ modulo λ² on E[3].

Fix λS=R₀, λV=S. Then 3V=−R₀. The choices in reversebridge:second can be made as L₁=(−iT), L₂=(−V+i²R₀), taking R=ν(−V), so φR=R₀. The choice of R modulo Q can be made exactly by replacing V by V+jT, which preserves λV=S. Suppose literal λ⁴ Kummer displacements in the two *sign-twisted* factors have the forms

    (−γV + ηS − aR₀ + p₊T, −γV − ηS + bR₀ + p₋T).

The maps h_D^χ send this pair to

    (a+b)L₁−γL₂ + (p₊+p₋)e₁ − η e₂.

Indeed ρ^(−i)−ρ^i=−iλ, and ρ^(−i)+ρ^i is 2 for i=0 and −1 otherwise. Since 3V=−R₀ the unwanted constants are diagonal R₀. Thus *on this pair of CM factors* a+b=−w and p₊+p₋=−k_*−wc−b₀ suffice for the branch and the lower matching in reversebridge:equal, provided the other actual Kummer inputs there exist. Conversely each local actual second branch division lifts to such a pair. Take a geometric preimage (Z₊,Z₋) under h_D^χ. Since its image has rational triple multiple and the kernel is killed by 3, 9(Z₊,Z₋) is rational. Displacements are in the displayed form: the formula produces every desired image, and its kernel is exactly the freedom to change a,b oppositely and p₊,p₋ oppositely. This does not assert a global lift from merely local ones.

## 3. Why a purely local large-index bound is inadequate

At a split field F with c=0, put W=Kum₃(E)⊂H¹(F,T)⊕H¹(F,R₀). Write P=pr_T W and L=W∩H¹(F,T). The isogeny sequences give P=Kumφ and L=Kumλ. For r,s∈P choose (r,b)∈W and put β(r,s)=inv(b∪s), up to the chosen pairing convention. This is well-defined and alternating by 3-Kummer local duality (the Weil pairing pairs the two coordinates crosswise with opposite signs). Its radical is L since P^⊥=W∩H¹(F,R₀). At a split good-model place above three of absolute degree n in this case the dimensions are 1+5n/6 and 1+n/2, so β has rank n/3. This is exactly the local term in the primary CT pairing on pure e₁ classes: at c=0 the branch map is φ×ν^χ up to degree two, and the lift sequence on that coordinate is 0→R₀→E[3]→Q→0, split globally as a sequence of Galois modules by h=0. The pure obstruction therefore comes from local Kummer graphs. This can remove primary classes from the CT radical even when the scalar Euler bound fails. On the opposite side these same non-Kummer classes are *unavailable* as global corrections to p. A further comparison is necessary.

## 4. A conditional subfamily at conductor three

**Claim under the draft inputs.** Take the reversed frame over Q with d=−2, U=−9, h=0, w nonzero and u,U independent. Assume the surface is everywhere locally soluble. Write a=v₃(u) modulo three. Assume **a=0, or a=1 and [uU] is nontrivial over Q₃**. No condition on primes ≡2 mod 3 dividing u is needed.

Under the prime and cohomological inputs specified below, and finiteness of the 3-primary Sha groups of the elliptic curves and principally polarized abelian surfaces in use, the surface has a rational point. No Brauer-orthogonality beyond local solubility is used in this subfamily. The proof uses the conic of reverseconic, **not** a claim of simultaneous analytic control of both discriminants of §1. It replaces the unavailable first-axis estimate with an exact scalar pair over an imaginary quadratic working field. It also needs a simultaneous sign-character version of the central prime comparison.

Use the geometric implication reversebridge:target and its sign conventions, the prime weight and multiplier estimates of reverseprimes (including the quantitative inputs to reverseprimes:frob), the cochain descriptions in reversebridge, reverseupper:central, reverselower and the exceptional row computation of reverseweak. I treat those as inputs, not independently checked theorems. The new applications of these inputs are detailed below. No unconditional proof of the analytic estimates is asserted.

### 4.1. The branch local computation

Let C'=Res¹ J' over the cubic algebra of c and keep the symbols T_E=tilde Q and R₀ for the ordinary and sign directions of E=J'. The symbol T from now on denotes the conic label. Write W' for the kernel of H¹(F,ΔE[3])→H¹(F,C') over a local completion F. This is the Kummer group of the canonical degree-nine polarization on C'. Indeed the product polarization on the sum-zero subgroup is induced by its inclusion into triples modulo constants, and applying the difference identifies that quotient with the sign twist of C'. Its kernel pairing on ΔE[3] is the usual Weil pairing up to inversion. For instance in an augmentation basis the polarization matrix is [[2,1],[1,2]], with inverse of denominator three and cyclic discriminant group of order three. The induced alternating pairing on the two elliptic coordinates is therefore perfect with a common scalar. Local duality gives W' self-annihilating also before adjoining ζ.

Let Y₁ denote the scalar ordinary condition (y,0)∈W_B of reversebridge and X₁ the analogous sign condition in X_B. Locally Y₁=pr_T W'. This follows directly from C'→B having kernel ΔR₀, by taking the kernel on H¹. There is the same formula for X₁ with the sign twist. The alternating form of §3 applies to these projections in general, with T_E and R₀ paired against each other. Thus

    dim Y₁ ≡ dim(W'∩H¹(F,T_E)) mod 2,

and likewise on the sign side. The pure intersection on the right is exactly the **sum** of the two ordinary scalar CM Kummer conditions for E(c),E(−c). To see this, quotient C' by ΔT_E using the two maps f_± in reverseeuler:comparison (the paragraph “The comparison index”). Their target is E(−c)^χ×E(c)^χ. The map before the quotient in §2, with D for the triple difference, is the inverse isogeny up to D. The composition on the elliptic pair is diag(−λ,λ). Hence the boundary of any pair of local points is the signed sum of their λ boundaries, and either summand by itself is possible. The argument twists by χ for the sign version.

At F=Q₃, use coordinates (v,t) for a cube class [3]^v[4]^t in multiplicative notation. Let d_X(b) denote the dimension of the sign scalar CM Kummer condition on label b. The local table is

    b                     d_X(b)
    zero                  0
    nonzero unit          1, the line of b
    valuation one         2
    valuation two         1, the line of b.

Here valuations are modulo three. Indeed in the model y²=x³+16b² and its quotient y²=x³−432b² the normalized ordinary isogeny has raw multiplier one. For b=1 the first has type II and the second split IV* after translating x by 3, with constant term −405 of valuation four. For the two noncube units use b=4 or b=7. For b=4 the first has type II and the second nonsplit IV*, the residual constant (1−256)/3 being a nonsquare. For b=7 the constant 16b² is a sixth power over Q₃, giving III and III* on the models with constants 1,−27. For valuation one the types are split IV and II*, and for valuation two split IV* and II after one scaling by 3 in the quotient. These are the translated Tate algorithm tests (in the unit cases translate the first x by −1). The kernel contributes one on the ordinary side. The ordinary cokernel dimension is 1 plus the valuation of the normalized multiplier plus the logarithm to base 3 of the target/source Tamagawa ratio. Subtract from two by local duality and use the torsion boundary b for the sign lines. At b=0 in additive notation the unit model is b=1 multiplicatively.

For c a noncube unit both CM sign conditions coincide with the unit line, both ordinary conditions with the unramified line. The preceding parity formula and dim H¹(Q₃,F₃)=dim H¹(Q₃,μ₃)=2 give

    Y₁=unramified line,    X₁=unit line.

In particular they annihilate each other. By the cross pairing of reversebridge:columns, the projections onto the *second* branch coordinate equal these very same scalar lines. Both full branch dimensions are two. Since U has nonzero valuation, X_B has basis (c,0),(U,c), and the first projection of X_B is all of H¹(Q₃,μ₃). Thus the only upper branch conditions are γ(c)=0 and w(c)+γ(U)=0. The lower discrepancy is automatically adjustable, even with fixed paired points. These arguments hold at each of the two Q₃ completions below.

At every other finite place we use either unramified conditions, or at a split place the ramified plane of reverseupper:slope with h=0. Indeed J and E have good reduction away from 3 by the displayed models. At all these places too Y₁ and X₁ are exact scalar annihilators, and the second projections equal the corresponding first pure conditions. Consequently *anywhere in this construction* one has the global dimension bounds

    dim Y_B ≤ 2 dim Y₁,     dim X_B ≤ 2 dim X₁.

Here and below the same notation denotes the scalar Selmer groups defined by these local conditions.

### 4.2. A working field and the two choices at three

Choose an imaginary quadratic k split at 3, split at rational primes ramifying w other than 3, and with completions containing ζ at the other finitely many originally bad primes different from 3. At rational primes ≡1 mod 3 this last condition costs nothing. Use weak approximation on the quadratic square class. In particular k is disjoint from Q(ζ), the involution of K=k(ζ) remains available and the cubic character independences persist. At the additional good places required later use unramified unit data. Include 2 among the initially specified primes.

At both Q₃ copies choose A representing u+w with B=bar A/A of norm one and B≡1 modulo j=√−3, changing the representative by j³ if required. Use D=2, x=m+1, y=m−1. The paired ratio is H=(m²−1)/(1+mB). Take m=6 in the first copy, and m=12 in the second. The tables are

    m      c       M=T+u      M₀       ([x],[y])       χ on (x,y,D,s), 1=inert
    6    (0,1)     (1,0)     (0,0)      (2,1)              0 1 1 0
    12   (0,2)     (1,0)     (0,0)      (1,2)              0 1 1 1

The unit coordinates in the fifth column are exponents of 4. In fact c=−[N H]=[1+2m] since the denominator of N H is 1+m(B+B⁻¹)+m² ≡1+2m mod 9 and the numerator is 1 mod 9. Then M=c+[m]. The hypothesis on [uU] guarantees both T are nonzero when a=1. Thus d_X(T) is twice 2 (a=0) or twice 1 (a=1), whereas d_X(M₀) is zero at both.

To check γ use ζ=(−1+j)/2 and β=(1+3j)/(1−3j). Write [B]=[β]^r[ζ]^b. These generate the two-dimensional norm-one cube group. The character β is unramified with value −1 on 3 since for Z=(∛β−1)/j the reduction satisfies Z³−Z=1 and ζ≡1−j mod j². The character ζ is cyclotomic of level nine with value −1 on 4 in arithmetic reciprocity, and zero on 3. Equivalently use the local cyclotomic action by the inverse of a unit. Now γ=[bar H/H]=[(1+mB)/(1+mB⁻¹)]. Modulo j⁴ the ratio is 1−2bmj. Since units of depth ≥4 are cubes, γ equals b[β] for m=6 and −b[β] for m=12. This proves γ(c)=0 and w(c)+γ(U)=0 as U=(2,0). It also puts γ in the omitted-axis ordinary condition by the scalar table. The companion condition follows from the same table for c,T. Local lower compatibility holds by §4.1.

Both binary labels and γ are opposite in the two copies. The two x-values have opposite cube classes, as do the y-values. The sign pattern forces the quadratic rays of x,y,D to split and s to be inert when remaining nonsplit places have even valuation contributions. The latter is exactly what will be imposed. These calculations admit direct finite checks in local.py and pairs.py. The small integers above replace the longer residue representatives in the enumeration.

### 4.3. The other old places and the cubic rays

Where w is unramified choose m sufficiently small and a cube, B a unit, D=2 as above. This is possible because A,bar A have the same valuation modulo three. Then H,H' are near −1, γ=c=0, M=0, M₀=U is unramified and T=−u. All branch and axis lifts can be taken unramified, or zero for the paired points sufficiently near the origin. The unramified lower discrepancy is adjustable by the branch. At any additional good nonsplit places where this choice is used take m of even valuation divisible by three. If w=0 one may equally use reverseconic:scalar. At newly introduced small primes the same m choice is allowed when needed. At all other good primes in congruences choose x,y,D,s,F all units.

Insert one good odd inert place with w=0 by Chebotarev. Use the scalar choice m=π² for a uniformizer there. All units are cubes, so c=γ=0 and T=M₀=[π²]. The scalar sign dimensions each increase by one and the branch conditions remain unramified. All quadratic valuation contributions are even and the cubic ray sums are unchanged.

At q≠3 where w ramifies we are split. Put q-units and valuations in additive local cube notation. The three coefficient valuations on the Hesse axes are a permutation of 0,1,−1 modulo three, since they sum to zero and their last two differ. Normalize them to exactly 0,1,−1 using the inverse scaling on the product. In a primitive local solution the coordinate of valuation −1 must vanish modulo q. Reducing modulo q leaves only the unit axis and the Z term. If both vanish the valuation-one axis is the unique term of valuation one. Thus [A_i]+U=0 on the unit axis (the normalized Z coefficient is −1/U). As A₁=u−U+w and A₂=u−U−w the possibilities are

    u=−U,           u=w,           u=−w.

This valuation argument was also communicated independently by C05. We describe both Q_q copies. We use the inversion formulas of reverseconic with arbitrary local H,H' of the prescribed classes and labels, setting m²=(1+H)(1+H'). A ratio near 0 with class b gives label b, a ratio near infinity with class −b also gives label b, and a ratio near −1 with [1+H]=b gives label b and class zero. In each use the size, unit and valuation parity may be chosen so the product is a square, by varying by cubes. In particular both x,y will be units for small m.

* If u=w take T=−w, M=0, M₀=U, γ=0 and c=±w in opposite copies. Take H,H' of common class c with labels w,−w, respectively, one near 0 and the other near infinity. Thus m is large and [m]=−c. The two x,y values have class −c, whose w-symbol vanishes. The companion and paired conditions hold, and z is on the first branch column. The projected branch sign line contains the ramified c, while the omitted-axis sign condition is unramified. Together they adjust any discrepancy. For u=−w interchange the two coordinates and replace w by −w in these instructions.
* If u=−U and U≠0 take T=w−U, M=w+U, M₀=T, c=±T and γ=c in opposite copies. Take H of class −c and label −T, near 0 for c=T and near infinity for c=−T, and H' very near −1 of label U, making m small. The branch membership follows from w=T+U, and the first projection of the opposite branch plane is full because U,c are independent. All scalar conditions hold.
* If u=−U and U=0 take T=w, c=γ=−T in **both** copies. Choose H,H' near infinity of classes T,0 respectively, labels −T,0. Thus m is large of class −w. The ordinary content in the second paired factor uses the negative of the point with ratio H'. The following check is needed since the opposite scalar lines now coincide. Write κ for the local character in gS−S=κ_g T_E, with λS=R₀ as in §2. In a twist with label τ and first cocycle aτ the lifted torsion point has second coordinate a(κ−τ²) modulo the line τ, where the square is pointwise. Indeed use the lift S and expand ρ^(−τ) modulo λ³, or differentiate and note that the remaining term in τ is linear. This applies also to τ=0 for the torsion point a T_E. Near the indicated flexes the formal differences are uniquely divisible by 3. The omitted and first paired representatives therefore contribute −(κ−T²) each and the second paired representative contributes +κ. For the branch part −w e₁ use L₁ and lift to [−iV₁] in C^∨ where V₁=−νS, φV₁=T_E and 3V₁=Q. Its displacement, with i represented by 0,1,−1, has linear Q coefficient p=κ−c² and quadratic coefficient c=−w by the carry i²c−ic². The second column contributes p=0 by U=0. Consequently p+b₀+k_*+wc=0 modulo c, as required. The linear multiples of c are available local adjustments. If an orientation of λ is changed, identify the CM torsion and basis by the same orientation before computing the two labelled twists.

For the last check there is a useful sign safeguard. The common normalized E(1) kernel generator in reversebridge can be carried to T_E by the elliptic isomorphism up to negation, and negating both S,T_E leaves κ unchanged. Inverting the CM generator leaves the action modulo λ³ on S unchanged in its T_E coefficient. Thus the character κ used in the three scalar and branch contributions is the same.

For the linear rays in reverseconic:linray, at the good small-m choices x,y are close to ±1 and D=2 throughout. At the large-m choices the x,y symbols with w vanish since their classes are multiples of w. Use reciprocity for D=2 and the opposite unit coordinates at 3. For reverseconic:normray use [F]=u−w+γ−c+[m²−1], from reverseconic:F, which follows by substitution even for these local parameters. The constant contributions vanish globally by reciprocity. The last term cancels for u,U by conjugation, and for w gives the sum for x,y just checked. The γ−c term cancels in the opposite copies, vanishes at the other choices and is zero in the last ramified case. At any additional good places with all data unramified the symbols vanish. This completes both rays. The quadratic conditions follow from the table and the inert choice. These are individual local assignments of the conic, so they require no degree-eight algebra. The imposed paired representatives can be matched by specifying the local cube root in the choice of A as in reverseconic.

### 4.4. Upper ranks before and after specialization

Let d=4 when a=0 and d=2 when a=1. In this subsection d is an integer rank parameter, unrelated to the Hesse scalar −2. The preterminal indices are

    dim X − dim Y = d−1,    dim X₀ − dim Y₀ = −1,    dim X₁ − dim Y₁ = 0.

Indeed the companion difference is −1 plus the two contributions d_X(T)−1/2 and the extra 1 from the inert choice. The omitted axis has twice 0−1/2 over three and the same extra 1. For the branch scalar pair the global sign/ordinary invariant difference is −1, the single complex place contributes −1, and the two Q₃ places each contribute 1. These are the Greenberg–Wiles calculations of reverseeuler:terms applied to actual local dimensions. At the end q_s is inert, changing the first two indices by one. The branch is unchanged there.

Use case A or B of reverseupper:probes according as γ is outside the ordinary companion condition somewhere or everywhere inside it. Write ε=1 or 0 in those respective cases. In A choose θ as there with L(θ)≠0. The offending place may now be above three and nonsplit, which requires no change in this sign globalization. Specify the local cube class there, multiplying by a cube to adjust its quadratic norm character for the extra split supporting prime. Such adjustment is always possible since a quadratic character is unchanged by cubing its value. The new private prime is type s with T=θ and does not need w=0.

Keep the nonzero-w type r triple with w=u≠0 and U=−u on the chosen component, and one type x test with w=u=0 and U≠0. Use the three common P,Δ classes, the private ψ₀ and the 1+ε ordinary probes I of reverseupper:probes, including their extra type x places with U≠0. Use no ν_* probe. Also take d private sign classes α_i. For each successively use a generator of a split prime p_i, sufficiently close to one at all preceding places, with u=w=0, U≠0 and preceding protected evaluations zero. The independence of sign versus ordinary evaluations and the private supports give these choices by reverseupper's ray construction. Take type s with T=α_i, c=γ=0. This puts α_i in X but excludes it from both X₀ and X₁ by private ramification. It gives L(α_i)=0. Require α_i zero at all further auxiliary changes. In particular the cups u∪α_i and α_i∪α_j (i≠j) vanish locally everywhere, hence globally by restriction to K, Brauer injectivity and corestriction. These are fixed classes, chosen before the final input.

First reduce the genuine scalar pair X₁,Y₁ to Δ,P. At a new split type x prime kill the protected spaces and the constants u,U,w. The intersection of the ordinary excluded span with Y₁ is P. Indeed ψ₀ and I are excluded by their private s-sites, and w by the nonzero-w type r test. On the sign side the intersection with X₁ is Δ, since θ and α_i are excluded by private type s sites, U by the extra type x test, and then u by the type r triple. Thus if oversized both sides have simultaneous nonzero evaluations. Both shrink by one by the transverse-line calculation of reverseupper. These switches preserve the other protected classes. At subsequent type s cuts the branch stays unramified.

Now make the preterminal groups

    Y=P+I,   X=Δ+⟨α₁,…,α_d, θ if present⟩,
    Y₀=P+⟨ψ₀⟩,   X₀=Δ.

The indices agree with these dimensions. Type s switches killing these protected classes give simultaneous nonzero evaluations on both sides of every oversized pair. On the ordinary side the private tests of ψ₀ and I distinguish the two conditions, and on the sign side θ is excluded from X₀ by L, and the α_i by their private sites. The two required evaluations on either side exclude at most two proper subspaces, as in reverseupper:scalar. If one pair is already at target, its zero evaluations leave at most one forbidden slope for T to prevent growth. This proves termination.

At q_x,q_y,q_D take the independent evaluations on Δ, killing u,U and the α_i. Use the ordinary rows of reverseupper:rows, its ψ₀ row, and zero evaluations of I at all five primes. At q_r the sign readings on Δ and α_i vanish by L, while θ gives a nonzero value if present. The evaluation ranks are therefore

    pair             slots (sign,ordinary)   ranks (sign,ordinary)
    X₁,Y₁                    (4,4)                 (3,3)
    X₀,Y₀                    (4,5)                 (3,4)
    X,Y                      (4,5)                 (3+ε,3).

These are the old evaluation kernels and allowable new valuations of reverseupper:end. They imply, with equality by the indicated actual classes,

    X₁=⟨c⟩,       Y₁=⟨γ⟩,
    X₀=⟨M₀⟩,      Y₀=⟨γ⟩,
    X=⟨T,c,α₁,…,α_d⟩,   Y=I in A and Y=I+⟨γ⟩ in B.

The α_i remain locally admissible at every terminal site, including q_s where their unramified sign restrictions are zero. The branch scalar bound of §4.1 now gives the full groups

    X_B=⟨(c,0),(U,c)⟩,   Y_B=⟨z,z₁⟩,   z₁=(γ,0).

Indeed the second projection condition already proves γ∈Y₁ from z. The two ordinary classes are independent by their q_r valuations. The two sign columns are rational torsion boundaries. No pure first-axis index hypothesis remains.

### 4.5. Opposite and primary pairing prescriptions

Keep the entire lower comparison of reverselower:space through reverselower:variation. Its hypotheses on Δ, the linear outputs and the common exceptional input hold by §4.4. Only the membership of the two copies of Δ in the old opposite branch planes is used, supplied by the common probes and the vanishing assignments. At the old ramified sites one can take compatible actual lifts by §§4.1–4.3, with the paired points fixed. The constant test subspace is spanned by z,(0,γ),z₁. After subtracting multiples of the first two, a candidate is (jγ,lw). At the nonzero-w type r sites the branch columns (c,0),(U,c) and the omitted line ⟨c⟩ force l=0 because h=0. The first two tests have value zero by alternation.

For z₁ use the closed cochain q'∪γ−c∪γ²/2 of the exceptional row in reverseweak. After subtracting it by reciprocity the sum is local. All the old summands are fixed by the chosen local data. Changes of a compatible local lift add opposite branch classes whose second coordinates pair trivially with γ by z₁ membership. Changes of roots add multiples of γ to q', also harmless. Thus no assumption of cancellation of every old term by opposite orientations is needed. At all new primes except q_r the value is zero by γ=0 or unramifiedness. At q_r the value up to the same overall convention is

    inv((ξ−κ₉)∪c),

by the computation for z=(U,c) in reverseweak. In this case ξ−κ₉=κ₉. Indeed on G_K write the action on the CM Tate module modulo λ⁴ as 1+bλ²+eλ³, since the 3-torsion is split. The cyclotomic determinant is its norm 1−6b mod 9, so κ₉=b mod 3. On a division V' with 3V'=R₀ this gives R₀ coefficient −b in the displacement, since λ²=−3 and λR₀=T_E. Thus ξ=−κ₉, and restriction to K is injective on ordinary characters.

If w is proportional to κ₉, the branch Γ itself is soluble. For clarity, E=J' has a rational CM kernel point T_E. Its φ-boundary is nonzero, since reduction at 2 gives #J(F₂)=#E(F₂)=3 by the displayed integral models (for E use y²+y=x³) and φ kills the rational order-three subgroup, while reduction injects on 3-primary torsion. A preimage of the torsion point would be torsion. This ordinary boundary is unramified away from three by good reduction, hence spans the character of the real cubic subfield of Q(ζ₉) by the elementary ray class group of Q. The Γ-class is the image of w under Q↪J, by reversebridge:flex. This gives the assertion already over Q.

Otherwise choose one further good split place where w vanishes, κ₉ does not, and all protected ordinary probes vanish. This is possible by their private ramification and the independence just noted. Give unit data there and scale x,y together by a power of a uniformizer as in reverseweak. This has no effect on any label, upper row, cubic ray or old contribution to the z₁ test. It changes the fixed valuation of F bar F by twice the exponent. By reciprocity the value of κ₉ at q_r can therefore take any of the three values, while the valuation of c there is fixed and nonzero. Set it to cancel the sum of the old terms. This choice precedes the search for the common input. We have thus killed the entire constant test subspace.

Use reverselower:variation and reverseupper:central to set the lower functional to zero and the ordinary companion pairing on Y nondegenerate. The independence requirement in case B holds by the private type x sites of I with U≠0, exactly as in reverselower:extra. In addition impose

    CT_X(c,α_i)=0 for all i,
    CT_X restricted to ⟨α_i⟩ nondegenerate.

Here CT_X denotes the companion *sign* primary pairing. The additional prescriptions work as follows. Take primitives of the cups on the list

    u∧α_i,   α_i∧α_j (i<j).

All are fixed before the prime search by §4.4. Their central frequencies are independent, since the classes u,α_i are independent by private support. Include any extra ramification in fixed good congruences. At q_x,q_y,q_D all the inputs vanish on the specified Frobenius. We may independently change the primitive values at q_x and retain them at q_y,q_D. For the α_i,α_j comparisons keep the chosen conjugacy class at q_s as well, including its central value. At q_s the sign characters vanish on the Frobenius over K. Their central term may be computed after squaring a lift of inert Frobenius. This value depends only on the conjugacy class since the involution fixes the centre.

For fixed α_i,α_j the sign pairing varies, up to a nonzero scalar, by the same formula as reverseupper:variation A with multiplier ΔT. For c,α_i the first input is moving, and one needs a separate calculation. Compare over K, with division cochains p₊,p₋ of the two *actual* paired points of reverseconic, in the notation of reverseupper:central. Use the **half-difference** as lower cochain above c, rather than their half-sum above γ. With j₁ the same unit as there,

    d((p₊−p₋)/2)=−j₁((T+u)∪c + w∪γ).

Consequently on the companion the failure to be a cocycle is −j₁(u∪c+w∪γ). Between searches γ is fixed, so this changes by −j₁u∪Δc. If dE_i=u∪α_i the primitive for the change, up to the fixed unit, is

    Δc∪E_i − (u·Δc)∪α_i,

where the dot is pointwise multiplication. Its differential is u∪Δc∪α_i by the ordinary cup rule over K. At old sites Δc=0, and α_i vanishes except at its private site and extra good places. At its private site u=w=0, so the paired half-difference is already a local actual companion lift. At extra good places all local comparisons are unramified. At the five terminal sites α_i=0 and Δc is unramified at q_r and q_s. At the remaining good places use unramifiedness as in reverseupper:central. The local formula for the CT pairing therefore gives

    Δ CT_X(c,α_i) = unit · Σ_q ord_q(Δc) E_i(Frob_q)

over the split x,y,D outputs of both searches. The two split components have equal contributions because the primitive has ordinary coefficients and restriction of the cup invariant uses the same orientation. In particular the coefficient at q_x in each search is nonzero. Unlike a primitive involving the variable conductor of γ, these central tests belong to fixed extensions.

Here is the simultaneous variant needed of reverseprimes:fixed. Put V for the space of readings on all sign characters used, V₀ its quotient on u,α_i. The group over K supplied by their primitives has the form

    H = V × Λ²V₀,  (v,z)(v',z')=(v+v',z+z'+πv∧πv'/2),

with π:V→V₀. One may replace the primitives by the alternating convention by adding half the pointwise products and choosing the common sign. The action of a lift of inversion is negation on V and identity on the central coordinates, as is seen by writing the cocycles over k with sign inputs. Explicitly the twisted product law on inputs and the ordinary differential of each primitive give the homomorphism to H⋊C₂. Its projection has the full V and its commutators generate Λ²V₀, giving surjectivity. This extension is disjoint from every ordinary 3-group used for the previous adjustments, since its abelianization is C₂. At a reading with πv=0 the central coordinates are conjugacy invariants. They can be prescribed independently over a specified sign reading up to inversion.

For the prime-weight argument only the representation step of reverseprimes:frob needs extension. For a nontrivial central frequency λ₀ on Λ²V₀ take the radical R of the induced alternating form on V and a maximal isotropic subspace W containing R. Modulo ker λ₀ the preimage of W is abelian. Decompose the representation into its weights there. Conjugation by V shifts the linear part by precisely all forms on W vanishing on R. When the chosen weight is nonzero on R, inversion interchanges the two V-orbits, the stabilizer is the preimage of W, and the irreducible is induced from this weight. When the restriction to R is zero, choose the weight with zero linear part, with stabilizer including inversion. It extends to that stabilizer with either sign. In both cases the weight space is one-dimensional by irreducibility and the stabilizer quotient of order at most two, and induction gives the representation. An element of W and a translating element of V with nonzero mutual alternating pairing give two fixed cosets with character ratio of order three, as required by reverseprimes:relative. The zero central frequencies are the original inverted elementary case. Taking the product with the ordinary group preserves these tests. Thus the proof of reverseprimes:frob and the multiplier argument give the required simultaneous choices with common exceptional input. In particular one can search the finite list of all central values before knowing any initial pairing. The sign tests leave the ordinary lower variations unchanged.

### 4.6. Kummer conclusion and scope

The resulting sign pairing on X has rank d with radical ⟨T,c⟩. Its image on the 3-primary Sha kernel has dimension at least d and at most d+1 since T is torsion Kummer. The opposite pairing is nondegenerate on the two-dimensional Y, so the opposite Sha kernel has dimension two. By the square-order argument of reverseupper:main the first kernel dimension must be even, hence exactly d. Since the Kummer subgroup lies in the pairing radical, its dimension two forces c to be Kummer. This parity step is essential. Mere vanishing of a row on a larger group would not suffice.

The opposite groups on E₀ and B are torsion Kummer. The first ordinary group on E₀ has dimension one so γ is Kummer by parity. For B use the identically zero CT pairing on ⟨z,z₁⟩, since the common lower functional vanished and alternation leaves only the z-row. One must rule out length-two strings here. Vanishing of the opposite kernel alone does **not** do so for a general dual pair.

Use the CM isogeny of §2. At every old and new place the two elliptic curves E(±c) have exactly the scalar conditions X₁,Y₁, by the table at three, unramifiedness elsewhere and the common line of c at each ramified split site. Hence both curves have opposite sign group ⟨c⟩, a torsion Kummer line, and ordinary group ⟨γ⟩. By parity both isogeny kernels on Sha vanish, hence the full 3-primary Sha groups vanish since the composite is [−3]. The same holds for the sign twists. The isogeny h_D of §2 has kernel killed by 3, so [3] on B factors through E(−c)×E(c). Thus the entire 3-primary Sha of B is killed by 3. The opposite isogeny is injective on the 3-primary Sha of B^χ, forcing the forward isogeny on Sha(B) to vanish by the composition law. Consequently Sha(B)[3∞] equals the first kernel, on which the already zero primary CT pairing is perfect. It is zero. In particular z is Kummer.

Now both opposite groups X₀,X_B are actual Kummer. The final assertion of reverselower:obstruction gives actual simultaneous lifts with the fixed paired points. The label c is nonzero by q_x. Apply reversebridge:target for this very specialization, and descend along k/Q of degree two using the geometric input of the draft.

The new scope is limited to the hypotheses in §4 and the named draft inputs. The same argument does not directly cover a=2 or a=1 with [uU]₃=0. Even rank difference, split versus inert q_s, and opposite lift realization cannot be dropped. The moving-pencil sieve of §1 has not been upgraded to a general opposite CT theorem.

## 5. Split fourth output, conditional probes and an unresolved rank question

Assume the geometric, prime, cochain and finiteness hypotheses of §4, still over Q with d=−2, h=0, U=−9 and u,U independent. The following notes test a possible extension. **They do not prove any further subfamily.** For the local and probe argument in §§5.2–5.4 assume w₃ unramified, including zero, and either of the following cases.

* a=1 and [uU] trivial over Q₃.
* a=2 and the local character w at three is unramified, including zero.

Here **all five terminal outputs split in K/k**. At the fourth linear output impose u=U=0 and sign conditions specified below. The specializations use the split version in notes/reverse-balanced.md §§1–6 and the prime estimates in reverseprimes. The statement reverseconic:local is phrased with inert fourth output, but its prime construction applies with the opposite quadratic ray and an additional fixed sign reading there. At a split fourth output its local verification is exactly the type s paragraph preceding that statement.

### 5.1. Local preparation

Use all the non-three local choices of §§4.2–4.3 except for removing the extra inert place. Use an imaginary quadratic k distinct from Q(ζ) with the same specifications away from three as in those sections. At three use the following choices. All of them give the exact common scalar pair of §4.1 on E(c) and E(−c), including equality with the pure first branch conditions and the second projections. They give the full first sign projection on the branch, so arbitrary lower discrepancies can be adjusted. They also have γ=0.

If w₃ is unramified split k at three, and take identical data at the two copies.
For a=1 use m=3. Then c=−[4], M₀=T=c by the calculation of §4.2. For a=2 and w₃=0 use m=5 and B=1, giving c=[4], M=−[4]. For a=2 and w₃≠0 take A proportional to 1±3j, j²=−3, with the sign giving the required w. Use m=107. Then c=M=[4] and γ=0. For example with A=1+3j, put p=28+107(−26−6j). We have H=28(107²−1)/p. Its norm gives c=−[N H]=[4] and the quotient p/bar p is a cube, by reduction of the unit part modulo j⁴. The conjugate case gives the same labels. Thus when a=2, T has valuation one, M₀ valuation two. At three all the x,y symbols with w vanish, since their valuations are multiples of three. The quadratic output signs cancel between identical copies. The same holds for the cubic norm ray by §4.3, using γ=0 and w(c)=0.

If w₃ is ramified we treat here only a=1 with [uU]₃=0. Take k₃=F=Q₃(ζ) in a globally distinct quadratic field. Regard the characters in the local split identification as cube classes in F. Write w=b[ζ]+r[β], b=±1, with β as in §4.2. Use

    c=b[ζ],     M=r[β],     T=M₀=M+U,     γ=0.

The anti-invariant classes L=⟨[ζ],[β]⟩ form an isotropic plane under the cup pairing. Indeed the quadratic involution reverses the invariant for the chosen identification by ζ. Both scalar CM local groups W(±c) equal L. To check this, the local dimension is two since the endomorphism λ has square −3 and rational kernel of size three over F. The torsion label gives ±c. Choose a tangent ratio H of valuation three with [H]=±c+[β] and [1+H]=−[β]. This is possible by choosing the leading sign, since depth three modulo depth four is generated by β and changing the sign of H does not change its class. This gives the other generator by the ratio H(1+H) for the label. Likewise c belongs to W(M+U). For b=1 use the ratios H=(−13+9r)−14j for r=0,1,2. Direct reduction of the unit parts modulo j⁴ gives [H]=[ζ] and [1+H]=U+r[β]−[ζ]. For b=−1 conjugate those for −r. This table can also be verified using localK.py.

By §4.1 W'∩H¹(F,T_E)=L. The other elliptic intersection W'∩H¹(F,R₀) contains c, by the displacement of (iR₀) in the sum-zero variety. Hence dim pr_T W'≤3. Its parity is even by §4.1, so it equals L. The full branch plane has dimension four, with pure first and second projection both L by cross duality. It contains (U,c). Consequently its first projection is all of F×/F×³. To see this, it contains L and U outside L. Take any lift (v,[β]) in the plane. Pairing against (U,c) gives a nonzero pairing between v and c, since β(U)≠0. But L and U annihilate c. Thus the four indicated generators span. The marked z belongs to the plane because w∈L and γ=0.

For the conic take H,H' both in class c, the first small and the second large, with respective labels M+w=c−r[β] and M−w=−c. For r≠0 take H of j-valuation three with [1+H]=−r[β] as above. For r=0 take valuation six. Take H' of valuation −6 with leading unit 1. Then (1+H)(1+H') is a square. Its square root m has valuation −3 and class M−c by reverseconic:inverse. The classes of x=m+1 and y=m−1 differ from this by multiples of [β], so the symbols with w vanish. The cubic norm ray follows by §4.3. The quadratic character at F is trivial.

For the preparations with k split at three the preterminal indices X₁−Y₁ and X₀−Y₀ vanish. The companion index X−Y is d=0 when a=1 and d=2 when a=2. Here the letter d denotes a dimension as in §4.4. The same indices apply after the terminal primes by the scalar dimensions of §4.1. No inert place was added.

**Separate local calculation only.** For k₃=F each scalar local dimension is two and each local kernel dimension is one, so all three preterminal indices are −1. One extra inert old site with c=T=M₀ ramified and γ=0 would restore the indices. But the extra site must preserve the local pure projection and all the lower and cochain conditions. At an inert place with w=u=U=0 these conditions do follow by restriction to the split quadratic, where c is ramified and the lines are generated by c. Use scalar m=1+π² and adjust the linear quadratic rays by the inert good places with trivial labels of notes/reverse-three.md §3. Thus the same probe computation is available also for this variant, subject to that preparation.

### 5.2. The fourth sign test and a mixed obstruction

Use the nonzero-w tests and the type x test of §4.4, separate from the three new sites below. In case A choose θ as there. Add a **new** triple of split type r sites p₁,p₂,p₃ with identical w=u≠0 and U=−u in the chosen components, all c valuations one. Arrange a sign class δ of inertias (1,−1,0) and an ordinary class η of inertias (1,0,−1), both zero at the preceding places and unramified outside this triple, with δ zero at p₃ and η zero at p₂. At the single common site p₁ reciprocity of their cup forces their lines to agree.

Here are the choices in order. Choose p₁ with the specified evaluations and all preceding nonconstant protected classes zero. Choose p₂ in its ray class, with a generator δ of p₁/p₂ close to one at the preceding places, and the specified sign evaluations there. This is the ray and sign independence of reverseupper. Choose a k-element m_* with m_* and m_*±1 units at p₁ and [m_*]=w there. At p₃ match the evaluations at p₁ of all sign classes unramified off the preceding set enlarged by p₂ but **not** p₁. Also match [m_*],[m_*±1],[2] and take δ zero. These demands are compatible because the matched classes are unramified at p₁ and δ is ramified there. Take w as before and the preceding ordinary requirements. The opposite inertias at p₁,p₃ then give η by the Poitou–Tate prescription of reverseupper, with zero local value also at p₂. The conventions for inertia at each chosen component are the same as in that prescription.

At the three sites choose the line of c prescribed by whichever of δ,η is nonzero, taking c of valuation one. This is possible with the type r assignments of reverseconic:table, by the leading unit of F. At p₁,p₃ take m near m_* and D=2, choosing bar A/A close to −m. Then x,y,D,s have the same unit readings at the two places. Thus the terminal evaluations of η at all four linear primes cancel by reciprocity. The r evaluation also cancels by T=c at the sites, the formula for T, and the matched reading of [2]. The three type r contributions to the norm ray cancel as usual. At two additional split type s sites take identical nonzero unramified η, zero δ, all preceding protected classes and constants zero, and opposite nonzero valuations of s modulo three. This excludes η from Y and Y₀, keeps η in Y₁, and changes none of its five terminal evaluations. At later auxiliary switches always take δ,η zero.

These assignments put δ in X₁,X₀,X and η in Y₁. But in the full ordinary branch no global pair with **second** coordinate η is possible, even when the first coordinate is arbitrary. Such a first coordinate would pair trivially with δ at every place except p₁. Indeed when η vanishes the first coordinate belongs to Y₁ locally. At unramified sites with both inputs unramified the contribution vanishes, and at the terminal sites η vanishes. At p₁ a lift of η has first coordinate congruent to (η/c)U modulo the line of c. Its pairing with the ramified δ is nonzero. This contradicts reciprocity. Likewise no global sign pair with second coordinate δ is possible, testing the first coordinate against η. At the terminal s site both classes are unramified and the branch is good, even though δ will have nonzero evaluation.

### 5.3. Ranks and the lower test

Keep the classes Δ,P,ψ₀,I,θ if present, and d classes α_i as in §4.4. Use the protected scalar targets

    X₁=Δ+⟨δ⟩,       Y₁=P+⟨η⟩,
    X₀=Δ+⟨δ⟩,       Y₀=P+⟨ψ₀⟩,
    X=Δ+⟨δ,α_i,θ if present⟩,    Y=P+I.

These targets have the stated indices. Use the same type x and then type s reductions as in §4.4. For the first reduction η and δ belong to the protected spaces. For the second the two additional type s sites exclude η from both ordinary spaces even in combination with the other protected classes, which are zero there. The separate unused nonzero-w triple excludes w from Y₁. All the other private support arguments are unchanged.

In the terminal search keep the sign and ordinary readings of §4.4 at the three split linear sites, also imposing δ=0 there. At q_s impose δ≠0, zero readings on Δ,u,U,α_i, and retain the ordinary rows of reverseupper. The r readings on Δ,δ,α_i are zero by L, as is the ordinary reading on η by construction. At the first pair X₁,Y₁ there are four active slots on each side, three independent evaluations on each and one-dimensional old kernels ⟨δ⟩,⟨η⟩. At X₀,Y₀ there are five slots and both ranks are four. At X,Y there are five slots and the ranks are 4+ε,3. The common rows used for these calculations are exactly reverseupper:rows and the ψ₀ row. Thus

    X₁=⟨c,δ⟩,       Y₁=⟨γ,η⟩,
    X₀=⟨M₀⟩,        Y₀=⟨γ⟩,
    X=⟨T,c,α_i⟩,     Y=I in A and I+⟨γ⟩ in B.

The mixed obstruction just proved and the pure first and second projection identities imply

    X_B=⟨(c,0),(δ,0),(U,c)⟩,
    Y_B=⟨(γ,0),(η,0),z⟩.

For the lower test space of reverselower, the original probes Δ in both slots still kill the x,y,D valuation vectors. Pairing against (δ,0) now also kills the valuation of the second test coordinate at q_s. In fact δ belongs to the omitted sign condition at all old sites, vanishes at q_r and the other linear sites, and is nonzero unramified at q_s. The first test coordinate is automatically unramified at q_s by good reduction on the branch. Thus there is no additional moving test conductor. Every unramified test pair at q_s is locally admissible by the branch alone. These are the only properties of the fourth site required in the lower variation. In particular its direct local calculation in notes/reverse-lower.md §4 works already over the split algebra, with the same paired origins, and cancels the ramification of the flat cochain for unramified tests.

Consequently the full simultaneous argument of §4.5 applies, with the central values at the split fourth site held fixed. The chosen η here is distinct from the companion probes in I. It is handled by the lower norm variation, which permits ramification at primes with nonzero w. No primitive of w∪η is presumed. This gives 𝒫=0, the ordinary companion nondegeneracy, and the sign companion prescriptions when d=2. In particular CT_B(z,(η,0))=0 by the lower formula, since (η,0) is a global ordinary branch class.

### 5.4. Realization of all branch classes

Here the zero mixed entry on the branch has a second consequence. For either embedding f_i of one elliptic factor in §2 we have f_i(T_E)=e₁. Its polarized adjoint on a triple is the sum of the entries acted on by the inverse rotations, because the polarization pulls back to the triple product form. This is well-defined modulo the diagonal R₀ since the rotations sum to zero. Thus f_i^† e₁=0 and f_i^† e₂=±λR₀=±T_E. Functoriality of Cassels–Tate under dual maps gives

    0=CT_B(z,(η,0))=±CT_{E(±c)}(γ,η).

These equalities are on the corresponding images in Sha, so do not require any Kummer assertion about η or γ. Each elliptic factor has ordinary Selmer group ⟨γ,η⟩ and opposite group ⟨c,δ⟩ by the local calculations. The ordinary primary pairing is therefore zero.

For each elliptic factor let k_Y,k_X be the dimensions of the ordinary and opposite kernels on Sha. We have k_Y≤2 and k_X≤1 by the torsion c. The sum is even by adjointness and the square orders. The rational rank is 3−k_X−k_Y by composition with the opposite isogeny and the rational three-torsion line. **This leaves rank one possible.** For instance k_X=k_Y=1 is consistent with all the primary tests, as is k_X=0,k_Y=2 with nontrivial higher strings. Finiteness alone does not remove them. On the branch the corresponding rank upper bound is 3+3−2=4. Hence both elliptic ranks would have to sum to four for realization of all six branch classes. A sufficient extra input is that either elliptic factor have rank at least two, for its rank is odd and the other has rank at least one. Then the same final lower implication as §4.6 works. There is no proof here that such a factor exists.

Even without that input, the probe construction isolates a concrete mixed obstruction and yields a conditional reduction. It should not be treated as having settled the split fourth output. In particular ordinary primary vanishing with enlarged Selmer groups does not imply that the associated classes are Kummer.

## 6. Successful replacement for the unramified cases of §5

**Conditional extension of §4.** Keep all its draft inputs, geometric and finiteness assumptions, the same d=−2,h=0,U=−9, u,U independent and w nonzero. If w at three is unramified (possibly zero), the condition on a can be removed. The conclusion follows by the original inert q_s argument of §4. This result does not use §5.4.

Take the same quadratic working field prescriptions as in §4, with the single change that 3 is inert in k, giving F=Q₃(i), i²=−1, unramified quadratic. As before k is imaginary and distinct from Q(ζ). Write C=[1+3i] in F×/F×³. The sign scalar CM groups satisfy

    X(C)=X(−C)=all unit classes,    X(0)=⟨C⟩.

Here X(b) is the sign scalar condition at label b. Over F the ordinary and sign cohomology dimensions are both three. For clarity the unit class of z is measured by (z⁸−1)/3 modulo 3. This identifies the unit quotient with the additive residue field, by the Teichmüller decomposition and the cube map on principal units. In particular C corresponds to −i. For X(0) the Tate tests of §4.1 persist under unramified extension at b=0, so the ordinary dimension is two and the sign dimension one. Conjugation over Q₃ shows that X(0) is the imaginary line, since the rational part is zero by restriction and corestriction. One may check directly with H=4+i, whose label H(1+H) is a cube and whose own class is C. For X(C) and X(−C) no ramified class is possible. In the tangent ratio description [H(1+H)]=±C, a nonzero valuation of H gives valuation of the label congruent to v(H) or 2v(H), so that v(H) is divisible by three. The flexes likewise contribute unit classes. Each group contains its torsion label and a nonzero rational unit class, as checked by H=1+i for label C and H=1−i for label −C. This proves the displayed identities. The sign tangent-ratio calculation uses the rational CM cubic H(1+H)=b Z³ for the sign image in the conventions of reversebridge. Equivalently check over F(ζ), where this is the split model, and use the involution and degree-two transfer. In the latter argument the quadratic involution acts by inversion and interchange on the two flex directions, so one needs the rational sign model or the local dimension argument below to exclude ramified classes.

An independent dimension check avoids any descent convention about excluding ramification. For the unit labels 1±3i the ordinary isogeny has raw multiplier one. The first Weierstrass model in §4.1 is type II since its translated constant 16b²−1 has valuation one. In the second translate x by 3. The residual constant after division by 3⁴ is (1−16b²)/3, a nonsquare in the residue field since its norm to F₃ is 2. Thus this is nonsplit IV*, the ordinary dimension is one and the sign dimension two. The two independent sign classes from the split tangent calculations above descend by restriction and corestriction. Similarly the valuation-one sign group is full of dimension three by the split IV and II* test, and the valuation-two sign group has dimension one by split IV* and II, the multiplier contribution in the latter case being two.

When c=±C this gives the ordinary scalar unramified line and the sign scalar unit plane. In §4.1 the pure sign intersection has dimension two and hence already equals the sign projection by parity. On the ordinary side the pure intersection has dimension one. Its projection is at most two since W'∩H¹(F,R₀) contains c, by the displacement of the triple (iR₀). Thus it too equals the pure intersection by parity. These are exactly the projection equalities needed in §4.1. The first branch sign projection contains all units and U of valuation two by the torsion columns, so the lower discrepancy is again automatically adjustable.

Write j=√−3. If w₃ is nonzero unramified take B=(1−3j)/(1+3j) or its conjugate as required. If w₃=0 take B=1. As usual choose A in its prescribed class with bar A/A=B. Use the following local parameters.

* For a=1 with [uU]₃ trivial take m=3i(1+3i). Then c=−C, M=[3], T=M₀=0, and γ=0. In fact c=[1+2m] by taking the norm of H over F as in §4.2. The discrepancy from B in the ratio defining γ has depth at least five in j, so is a cube. The sign companion condition follows from X(0)=⟨C⟩, and both scalar sign dimensions at this place are one.
* For a=2 and w₃=0 take m=2+3i. Then H=m−1, c=C and γ=0.
* For a=2 and w₃ nonzero unramified take m=−1+27t, t=1+3i. Then c=C and γ=0. For the indicated B the denominator 1+mB is p/(1+3j), with p=6j+27t(1−3j). Its norm is (108/28) times a unit congruent to 1 modulo 9. Indeed after factoring 6j from p the two conjugate correction terms have sum and product divisible by 9. Also 28 is a cube. Thus c=[m²−1]+[108]=[t] since −2·4=−8 is a cube. Modulo j⁴ the quotient (1+mB)/(1+m/B) is congruent to −1. To see this, the correction to p/(6j) is −(3/2)tj modulo j⁴, so the ratio is −(1−3tj)(1−6j), and t≡1 modulo 3. This gives γ=0. Conjugating B does not change the conclusion.

In both a=2 cases M is a unit, T has valuation one and M₀ has valuation two. The sign companion and omitted dimensions are respectively three and one. In all three choices the local w-symbols on x,y,D vanish. The only nonunit among x,y when w₃ is nonzero has valuation three. The norm ray follows from §4.3 since w(c)=0 and γ=0. The local quadratic signs at three can be corrected arbitrarily at good inert primes with w=0 by using m=1+π³, −1+π³, π³ and common scaling, as in notes/reverse-three.md. These have trivial labels and contribute nothing to the scalar indices.

Do **not** insert the extra inert site with m=π² of §4.3. With the one unramified quadratic completion at three, the global sign/ordinary invariant term is −1 and the complex term is −1. The three sign dimensions locally at three are 2,1,1+d for the branch scalar, omitted and companion respectively, where d=0 for a=1 and d=2 for a=2. Hence the preterminal indices are 0,−1,d−1 exactly as in §4.4. In particular q_s can remain inert. The rest of §§4.4–4.6 applies verbatim with these rank parameters. If d=0 omit the α classes and their prescriptions. The companion parity argument still applies since its sign kernel on Sha has dimension at most one and its opposite kernel has dimension two.

The cases from this extension and §4 together leave, within this independent-u conductor-three frame, only a=1 with [uU]₃ trivial or a=2, both with w₃ ramified. No assertion of unconditional solvability, or of resolution of these remaining cases, is intended.

## 7. An obstruction to unramifying w by changing the plane embedding

The shift w↦w+tκ₉ with t=±1 can make w unramified at three. It gives an isomorphic abstract branch curve. It does **not** give an equivalent plane triple cover by a rational map respecting the deck action, even if arbitrary degrees and base points are permitted. Here is an obstruction independent of the analytic and Sha arguments.

Let Γ(Q) be empty, since otherwise the surface already has a point. Let L=O_Γ(1). Take the rational T_E on E=J′ in §4.5 and choose V∈J with φV=T_E. Then 3V=νT_E=Q after choosing signs. The cocycle of V is a nonzero multiple of κ₉ times Q by §4.5. Thus changing the geometric origin O to O±V gives precisely the two shifted flex cocycles. The resulting degree-three line bundles are L′=L±Q in additive Picard notation, since L=O_Γ(3O). They are genuine line bundles over Q. For instance the orbit of O±V under translation by Q is a rational effective divisor of degree three in the required class. Notice that Q∉3J(Q) since a division point would be rational torsion of order nine, excluded by good reduction at 2. This also holds over every extension of degree prime to three by trace.

Consider cyclic plane triple covers of Γ with the two line bundles L,L′ and arbitrary nonzero scalar coefficients in their equations. There is no dominant rational map between them, in either direction, intertwining the μ₃ deck actions via either automorphism of μ₃. It suffices first to work over Q. Such a map gives a rational plane map D sending the quotient plane to the other quotient plane. Write π:Y→P² for a resolution by blowing up points, f:Y→P² the resolved morphism, C the strict transform of Γ, and Γ′ the target branch. Then

    f*Γ′ ≡ e π*Γ   modulo three as divisors,     e=1 or 2.

Indeed in the cyclic function field the eigenfunction of weight e is a rational function on the quotient times the eth power of the source radical. Cubing gives the congruence, since affine trivializations of the two cubic forms subtract multiples of three from the zero divisors. The scalar coefficients do not affect the assertion. In particular f maps C to Γ′. Its restriction g cannot be constant because the abstract target curve has no rational point.

Over an algebraic closure write π*Γ=C+Σ m_i E_i with E_i the exceptional curves. When 3 does not divide m_i the congruence forces f(E_i)⊂Γ′. Such E_i are rational so they must contract. Thus for every i,

    m_i (f*H · E_i) ≡ 0 modulo three,

where H is a target line. Let b be the degree of the plane map. Removing the common factors of its pullback linear system gives f*H≃bπ*H−A with A an effective exceptional divisor. Its restriction to C is divisible **pointwise** by three. Indeed over each geometric basepoint p, write A_p for the part of A above p. Since A_p·π*Γ=0 and exceptional curves above different points are disjoint, we get

    A_p·C = −Σ_{E_i above p} m_i (A·E_i)
          =  Σ_{E_i above p} m_i (f*H · E_i).

This is the multiplicity of A|C at p because C→Γ is an isomorphism. Accordingly A|C=3B with B a rational divisor, and g*L′=bL−3B. The torsor class of Γ is nonzero of order three by reversebridge:flex. Every rational divisor has degree divisible by three, by applying the degree map on Picard torsors. Thus B is a multiple of L up to an element of J(Q). Subtracting the degree part, g*L′ must have zero remainder modulo 3J(Q).

On the other hand, the linear part of any nonconstant self-map of the abstract Γ is multiplication by a nonzero integer n over Q. Indeed the derivative injects End_Q(J) into Q in characteristic zero and its elements are integral. The torsor class forces n≡1 modulo three. In the coordinates centered at O the remaining translation A₀ is rational in J, since n fixes the flex cocycle wQ pointwise. The pullback of L′ is therefore

    g*L′ = n²L ± nQ − 3n A₀.

This contradicts the previous divisibility. Interchanging L and L′ gives the reverse result.

The same argument works over extensions of degree prime to three not containing the CM field. In fact it also works after adjoining the CM field. To see this without using an order classification, let α be the linear part there and α† its adjoint. Since φ:J→E is a degree-three isogeny to the curve with full CM ring Z[ζ], the quasi-endomorphism φαν/3 on E is integral in the imaginary quadratic field, hence lies in Z[ζ]. Its action preserves E[ν]. Indeed (φαν/3)φ=φα, and ν(φαν/3)=αν. The line E[ν] is not preserved by ζ since (ζ−ζ²)R₀=T_E. Thus the coefficient of ζ in φαν/3 is divisible by three. It follows that α=a+bνζφ for integers a,b. Both α and α† act on Q by a. Since the torsor is still nonzero, a≡1 modulo three. The same argument with α in place of n now applies. The pullback of the symmetric origin divisor under α differs from its degree times the origin by a two-torsion class at most, irrelevant modulo three. This class is rational because O shifts by multiples of Q and the difference of the two divisor classes has translation discrepancy (α†−deg α)wQ=0. Alternatively the sum of points in ker α is rational as a point of J.

This excludes the natural strategy of transferring the point using a deck-equivariant plane transformation. It says nothing against a construction using extra points or correspondences, or a non-equivariant map.
