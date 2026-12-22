# Fixed γ at three, nondegenerate sign excess and the actual branch lift

## Claim and scope

Suppose d=−2, U=−9, h=0, v₃(u)=2 modulo three and w₃ ramified. Use the fixed independent γ construction of C08 `result.md`, its two independent norm forms H,P and third factor G, with c=H/P, M=GHP. The following **conditional branch result** uses the paired formula, local and group identities of C07 §2 and C08 `branch.md`, the elliptic and branch 3-primary Sha finiteness hypotheses, and the fixed-input comparisons of C08 `result.md` and `spin.md`. In particular their fixed ray prescriptions and the mixed Frobenius grid must be available. The argument shows that the algebraic hypotheses on the branch in `spin.md` can be met by the ordinary scalar cuts. The occurrence of the pure first class (γ,0) causes no difficulty in this setup.

The result gives an actual branch lift retaining the joint lower equality locally at the old places and the four H,P terminal primes. The **number and splitting signs of fresh G primes are irrelevant for this branch calculation**. The result does not give the actual omitted lift, the joint lower equality at G or the companion c. It also does not show the existence of the mixed grid if the third factor has prescribed roughness or is held fixed up to rotations.

## 1. The local schedule

Take a totally imaginary working field k of degree ten with three-adic completions

    Q₃,      F₃, F₃, F₃,      F₃=Q₃(∛3).

These are completion specifications, with K=k(ζ) remaining quadratic. Polynomial approximation and disjointness are as in C08 `donor.md`. At each of the four places take c=γ=0. Here c is the local class only. At all four take the conic parameter m sufficiently small in a prescribed class M. Use the paired ratios (m²−1)/(1+mB) and its conjugate with [B]=w, B of norm one and B nonreal. Thus the ratios are near −1 and give the labels M±w. These are available local data of the two independent norm inputs by C08's direct inversion. Both actual points are zero modulo three by continuity at the origin through fixed twist classes. The companion and omitted tops vanish. The ray contributions of c, γ and m²−1 are zero. At the three cubic places take M=[1+∛3] as in C08. At Q₃ we may take any M. The character γ is subsequently globalized with zero restriction at these places, as in C08.

The local scalar groups of the two CM elliptic curves at ±c agree. Denote the common sign, ordinary groups by X_e,Y_e and the pure first groups of the branch by P_X,P_Y. The dimensions are

| place | X_e | Y_e | P_X | P_Y |
|---|---:|---:|---:|---:|
| Q₃ | 0 | 2 | 2 | 2 |
| each F₃ | 2 | 2 | 2 | 4 |

The cubic line is precisely C08 `donor.md`. At Q₃ the first two entries are C07 §4.1. They also follow directly on restricting to Q₃(ζ). There the two independent ordinary classes [ζ],[β] are scalar, using the point H=ζ and the near-origin point with x=1+H, x(1−x)=π³. Thus Y_e is full and P_Y is full. In the last calculation β is the unramified line and π=2ζ+1. The mixed tangent calculation in C27 `donor_bound.md` §1 at C=1 gives [7] in P_X. Since P_X/X_e has a nondegenerate alternating form by C08's local radical calculation, P_X has dimension two. This also follows from the untwisted isogeny computation in C08. In all four completions the full ordinary φ condition at c=0 gives an actual lift of (−w,0) with p=q′=0 by the quadratic-index triple Z_i=i²Y of C08. This gives the local paired lower compatibility, with root choices adjusted as in reverselower:obstruction.

Take the old non-three preparations of C07 §4.3 in five pairs at ramified w, unramified choices elsewhere, and the γ prime and fixed γ prescription of C08. Do not insert an index-changing inert place unless specified separately. At non-three places the branch scalar and pure first conditions agree in both signs, either unramified or the common line at split ramification. Good fresh G sites have c=γ=0 and impose only the unramified branch condition, regardless of the behaviour of M there. Good H,P terminal sites are split with u=U=w=γ=0 and c=±M ramified.

In Euler indices counted before fresh G primes the scalar CM pair and the two pure first groups therefore give

    I_e=−1−1/2+3·(1/2)=0,      I(P_X)=2,       I(P_Y)=6.

The first index is sign minus ordinary, the other two are relative to their own local annihilator groups. The omitted and companion indices, recorded for separate scalar constructions, are

    I₀=d_X(M+U)−3,             I_T=d_X(M−u)−3,

where d_X is at Q₃. Taking M=0 there gives −2,−1 respectively. Taking M=u plus a noncube unit gives −1,−2. These numbers assume no additional nonsplit index switches. They impose no rank conclusion on those two axes here.

## 2. Scalar assumptions and fixed sign classes

Assume the ordinary CM scalar cuts have been made for the common pair at ±c, as follows. Before the H,P terminal primes require

    X_e=Δ,        Y_e=P₀+⟨γ⟩,          dim Δ=4,   dim P₀=3.

The γ prime is included in the old set S. Use the private sites of C08 `branch.md`, with two copies of Δ in the old opposite branch group and the first in the omitted sign space. All Δ and P₀ vanish at the four three-adic places. Use invertible sign evaluations of Δ and ordinary evaluation rank three on P₀ at the four terminal primes, with γ vanishing there. These are the scalar hypotheses, conditional on compatibility with the other axes. They give X_e=⟨c⟩ and Y_e=⟨γ⟩ finally. Indeed four transverse lines eliminate four old sign dimensions and three ordinary dimensions. The bound on new valuations by duality permits only one new sign dimension and no ordinary one. The actual classes attain the bounds.

For clarity write X₁,Y₁ for the global Selmer groups of P_X,P_Y. The local annihilators of these pure projections are contained in the opposite scalar condition. Conversely the old P₀+⟨γ⟩ and Δ are in the appropriate annihilators since their three-adic values are zero, and the other conditions agree. Thus before the terminal changes the global annihilators have dimension four each. Hence dim X₁=6 and dim Y₁=10 before the terminal changes. Afterwards both annihilator groups are lines, spanned by γ and c respectively. This follows from the upper branch top and torsion, or from the scalar inclusion and their zero localizations at three. Consequently

    dim X₁=3,              dim Y₁=7.

In detail, the old X₁ evaluates with rank four since Δ does. Its two-dimensional kernel 𝓧 is fixed when the old sign evaluations are fixed. Hence

    X₁=𝓧+⟨c⟩.

Here c is new by ramification and the two old vectors vanish at all four new sites. In particular the auxiliary sign classes needed for the mixed comparison are obtained as an evaluation kernel. They need not be chosen in advance to have w-orthogonal restrictions at three.

The second projection inclusions and the given top and torsion now show

    X_B=(X₁,0)+⟨(U,c)⟩,         Y_B=(Y₁,0)+⟨z⟩,      z=(−w,−γ).

These have dimensions four and eight.

## 3. The primary pairing and the sign kernel

By C08 `branch.md`, on the pure first global groups the primary pairing is the sum of the local alternating graph forms. Their local radicals are exactly the sums of the two scalar groups in the same sign, here the common scalar group. The restriction map

    X₁/⟨c⟩ → P_X(Q₃)/X_e(Q₃)

is injective since the only place where the sign conditions differ is the single rational completion. It is an isomorphism by dimensions. Likewise

    Y₁/⟨γ⟩ → ⊕_{three cubic completions} P_Y(F₃)/Y_e(F₃)

is an isomorphism. Thus the primary sign pairing has rank two, and the pure ordinary pairing has rank six.

The opposite branch kernel on Sha has dimension at most two by the two rational torsion columns, and at least two by the sign pairing. Hence it is exactly two-dimensional, represented by (𝓧,0), and the **full** Cassels–Tate form restricts nondegenerately to it. The distinction between this property and an upper bound on the opposite Selmer group is essential.

The pure ordinary class (γ,0) is Kummer. In each scalar pair the sign kernel on Sha is zero by the torsion c. The ordinary kernel has dimension at most one and is even by the square-order argument of C07, so it is zero. The CM embedding of one scalar curve sends its kernel point T_E to e₁, and intertwines the differences up to sign. Naturality sends the rational Kummer class γ to (γ,0) up to sign. This proves the assertion independently of any branch primary adjustment.

## 4. The two comparisons

Impose the fixed-test lower comparison of C08 `result.md`. Its remaining constant tests are generated by z,(0,γ),(γ,0) provided there is a nonzero-w old type r site, as in C07 §4.5. To see this, subtract multiples of the first two. A pair (jγ,lw) must at that site have first coordinate in the span of c,U on the branch, where c=−γ ramifies and U=−w is a nonzero unit. The coefficient of the U column is zero, giving zero second coordinate on the branch. The required difference lw cannot lie on the omitted line of c unless l=0. The three displayed tests have zero value by alternation and by the Kummer assertion above. Such an old type r triple with w=u≠0, U=−u can be inserted before globalizing γ in the independent u,U case. The three contributions to the finitely many initial symbol sums cancel. In general take this exclusion as a hypothesis.

Thus the fixed-test variation kills the entire functional on 𝓓_S. In particular it kills the z row against Y_B, which lies in this fixed space by the Δ support argument of C08 `spin.md`. The ordinary branch kernel on Sha has dimension at least six by the primary pairing and at most seven because (γ,0) is Kummer. Its parity is even by adjointness, the square orders and the opposite kernel dimension two. It therefore has dimension six. The primary ordinary radical is two-dimensional and equals the Kummer subspace, proving z Kummer.

Both algebraic hypotheses of C08 `spin.md` are now satisfied. With its full product-Frobenius comparison on a grid of **nine rows including the baseline, and two columns**, its formula (5) prescribes all nine relative values in the dual of 𝓧. One cell gives zero on 𝓧, so its branch lift is actual. In particular no scalar-sum radical and no further comparison at three survive in this construction.

The order of quantifiers matters here. The rough-prime count for G on a single pair does not give the grid with its variable row fields. Nor does the mixed comparison by itself keep the supports of G fixed. Further work must impose the omitted and companion conditions and the moving lower tests under the same choices, or establish a compatible replacement for the grid. This note gives the branch conclusion only with the specified comparison inputs.
