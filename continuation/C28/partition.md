# C28. A rational three-parameter model for the long partition

This supplies the diagonal third digit left open in [transfer.md](transfer.md). Its consequence is a new system of **27 explicit cube-class readings** in the two-negative-sign case with a nontrivial auxiliary fourfold. The readings use one simultaneous choice of phases. A four-label pencil in §5 then proves the ten-rank growth of [minus-rank.md](minus-rank.md) also in this case.

## 1. Statement and parameters

Assume the scalar H₃ setting of [result.md §19](result.md), λ-lengths (2,2b), b≥2, and ε_f=ε_g=−1. Use a nontrivial auxiliary fourfold over k=Q(ζ) as in [C13, sextic.md §1](../C13/sextic.md), so the appended elliptic direction E has norm +1. Normalize its six labelled equation, after a common auxiliary scalar twist, to

    w³=T(T−A)(T−B)(T−1)(T−D),

where A,B,1,D are nonzero cubes. Write x=(A−1)/(D−1), y=(B−1)/(D−1), d=[y], α=[x]−d. Then

    [D−1]=d,     [B−1]=[A−D]=−d,     [A−B]=d,
    [A−1]=−d+α,                [B−D]=−d−α,

with d nonzero invariant and α a nonzero short movement. The axes e,f,g have first four entries (1,1,−1,−1), (1,−1,−1,1), (1,−1,1,−1) and fifth entry zero. The extra axis E is (1,1,1,1,−1), using the five finite coordinates.

The parameter choice is

    u³=(A−D)/(D(B−1)),   v³=(A−B)/(B(D−1)),   q³=BD/A.

Thus all three parameters can be taken in k. We claim that for suitable simultaneous phases of u,v,q, setting

    Q(u,v,q) = (uvq−1)(v−u)(q−1)/((u−1)(uq−1)(v−1)(vq−1)),
    M(u,v,q) = (q³−1)Q(u,v,q)/3,

one has, for all i,j,k₀∈F₃,

    [M(ζ^(−i)u,ζ^(−j)v,ζ^(−k₀)q)]
      = d+(i−k₀)β′+d(i−k₀)²−α(i−k₀)(j−k₀).                   (1)

Here β′ is a nonzero multiple of the long movement β for b=2 and zero for b≥3. In particular nine of the readings equal d and the other eighteen equal −d plus the shifted movement. The use of k₀ as exponent is independent of the base-field notation.

First exclude A=BD. Then T↦A/T, w↦Aw/T² is a deck-commuting involution of the actual fourfold curve. The two fixed base points are not labels by the distinctness assumption. All six points above them are fixed. The genus-four curve therefore has elliptic quotient by Riemann–Hurwitz. Its pullback is a nonzero deck-stable elliptic subvariety and must be the given E, since the actual threefold factor is deck-simple and has no deck-compatible homomorphism from an elliptic curve. But the involution swaps the labels zero and infinity, so acts as −1 on the residual E axis. It must act as +1 on the quotient pullback, a contradiction. This also ensures all factors of (1) are nonzero, by §4 below.

## 2. A rational base for the comparison

Use the universal family with ordered parameters A,B,D, now independent. Work with coefficient c=(B−1)(D−1) multiplying the quintic. This is a cube at our arithmetic specialization. Normalize the Tate action R by the elliptic scalar from w³=T(T−1). This scalar is 1 modulo λ² and the action is unitary. In the parameters of §1 the rational inverse is

    B=(u³−1)/(u³−q^(−3)),   D=(v³−1)/(v³−q^(−3)),   A=BD/q³.

In particular the parameter cover has rational function field k(u,v,q), with the three independent deck shifts of u,v,q. The base field is k(u³,v³,q³) by the two inverse expressions. Over this cover the first digit N=(R−1)/λ modulo λ kills g. More precisely on an element with shifts (i,j,k₀) the e,f,E entries of Ng are, up to one nonzero common scale,

    (−i+k₀, −j+k₀, k₀).                                           (2)

Indeed the negative first-digit Laplacian of C13, sextic.md §2 gives the e entry

    −[(A−D)/(B−1)]−[A]+[B]−[D]=−[u³]+[q³],

and the f entry is −[v³]+[q³]. The E entry is −[A]+[B]+[D]=[q³], taking the dot square of E equal to −1. For the g diagonal the negative digit is the sum of [c], the four classes of differences in 12,14,23,34 and [ABD]. Using the parameter definitions this sum is [u³]+[v³]−[q³], which proves the claim over the cover. Here [u³],[v³],[q³] are taken on the original base, before adjoining their roots.

Choose a Hermitian basis lifting e,f,g,E of norms −1,−1,−1,+1, and put

    V=(R−1)_{e,f,E;g}/λ² mod λ,      Θ=(R−1)_{gg}/λ³ mod λ.

These are additive characters on the cover. The divisibility and additivity follow from unitarity and multiplication exactly as in [result.md §9](result.md), since both first row and column along g vanish. The choice of the g lift matters only up to adding λ² times an arbitrary vector and multiplying by a unit congruent to 1 modulo λ. Formula (2) shows that changing the phases spans all three residual transverse changes in a lift of g modulo λ². Thus at the arithmetic specialization we may arrange the actual adapted lift. In particular

    V_f=V_E=Θ=0,      V_e=β′.                                     (3)

A common nonzero scaling of V in the formula below is absorbed into β′. The actual long column has second entry only on e, and its diagonal agrees with the scalar modulo λ⁴ by the lattice bounds. These facts hold also after the prime-to-three isogeny used to create the auxiliary fourfold.

## 3. Calculation of the characters

In additive notation put J(t)=[(t−ζ)/(t−ζ²)], L(t)=[t²+t+1], Z=[ζ]. In suitable lifts and common nonzero scales on V and Θ we have

    V_e = J(u)+J(uq)−J(uvq)+J(v/u)+Z,
    V_f = J(v)+J(vq)−J(uvq)−J(v/u),
    V_E = J(u)−J(uq)+J(v)−J(vq)−J(q)+Z,
    Θ   = −L(u)−L(uq)−L(v)−L(vq)+L(uvq)+[v²+uv+u²]+L(q)+[3].     (4)

Here is the residue proof. In affine (u,v,q)-space the only possible nonzero residues are on the seven families in the table below. This follows from the inverse expressions and the identities of §4. At u=0 or v=0 the only collision has order three and hence trivial inertia. At q=0 the four labels A,B,D,0 form a single cluster of thickness three, with distinct residues on rescaling by q³. The coefficient c is a unit there. Splitting off the four-label Picard component as in [transfer.md §1](transfer.md) shows the inertia is trivial.

In the e,f,E subspace use the matrix J₀=diag(1,1,−1) for the dot form. On each meridian the first digit in a common scale is κ n nᵗ J₀. The last two columns give the residues of V and Θ, with the family parameter set equal to ζ^l.

|parameter|n|κ|V residue|Θ residue|
|---|---|---|---|---|
|u|e+E|1|l(e+E)|−l²|
|uq|e−E|1|l(e−E)|−l²|
|v|f+E|1|l(f+E)|−l²|
|vq|f−E|1|l(f−E)|−l²|
|uvq|e+f|−1|−l(e+f)|l²|
|v/u|e−f|−1|l(e−f)|l²|
|q|E|−1|−l E|l²|

For the first four rows the degeneration is a triple against a triple, with a rank-one unipotent difference R−1 over the Eisenstein field. For instance u=ζ^l puts labels A,B,0 in a disk of thickness one, the other three outside. At uq=ζ^l scale T by B, giving coefficient cB⁵ of valuation −6. Now the triple 1,D,0 lies in a disk of thickness one. The v and vq cases exchange B and D. The negative Laplacian for three coalescing labels is the outer product of their incidence vector, giving the indicated n and κ. To justify the rank assertion geometrically, over the separating annulus the cyclic cover has three disjoint annuli since the enclosed exponent sum is three. The two limiting covers are connected triple covers each with three branch points. They are joined by three nodes, with smoothing orders one, since the base is unramified in the cover at the nodes. Thus a meridian acts topologically by twists in three disjoint circles whose oriented sum bounds one component. Their classes span at most two dimensions on ordinary homology. Equivalently, cutting and regluing a transverse path at a node adds its intersection multiplicity times the vanishing circle. These twists give a difference of rank at most two, thus at most one over the Eisenstein field. The nonzero first digit proves equality. This computation uses complex geometric inertia in characteristic zero, equivalently the action on finite torsion via the analytic Jacobian.

For uvq or v/u equal to a cube root of unity the collision is respectively 13 or 24 with multiplicity one, giving a single rotation. At q=ζ^l all four labels approach one. Here c has valuation two. Scaling T=1+(D−1)X gives the inner component with coefficient

    c(D−1)⁴=y(D−1)⁶.

It is unramified, while the outer elliptic component rotates. The first Laplacian is +1 on E and zero on its perpendicular. In particular all seven rows have R−1 of rank one.

For a unitary meridian with this rank property we may write R−1 as a scalar times w w*, with w a primitive generator of the image line and * the Hermitian adjoint. Indeed the kernel is the orthogonal complement of the image. This works also for the isotropic n in the unipotent rows. The scalar has valuation one since the first digit is nonzero. Write the g-coordinate of w as λh to first order. Then, in the first-digit scale, the V residue is −κhn and the Θ residue is −κh², by conjugating the coordinate λh. A harmless common change in the signs or scales of the characters does not affect the following argument.

Choose the g lift by the product specialization at q=1, with no component on the outer elliptic curve, and take the adapted lift of result.md §9 on the inner threefold. On the generic point of q=1 the normalized four labels are x,y,0,1 with

    y=(v³−1)/(u³−1),       x=(u³v³−1)/(u³−1).

This follows by taking the limit of (B−1)/(D−1) and using x=y+Bv³. The coefficient y agrees with 1/y² up to cubes. Therefore V_e,V_f,Θ restrict exactly to the ordinary expressions (VIII) at r=u,s=v and V_E restricts to zero. This specialization uses the compact-type identification after a cubic root of the parameter as in transfer.md §1. On the decomposition group the inner representation is already unramified, since y is a unit at this generic point after the displayed scaling. The V and Θ residues at q=1 vanish.

All l=0 residues of V are now zero. The rows for uvq and v/u follow directly by restriction to q=1 and (VIII). The rows for u and uq add to zero by the same restriction, hence both vanish because e+E and e−E are independent. The same argument applies to v and vq. To see the restriction rule directly, all characters on the rational cover are combinations of the irreducible boundary polynomials and constants, by factoriality and Kummer theory. The vanishing residue at q=1 permits ordinary restriction of the other defining polynomials. The rank-one calculation gives the corresponding zero residues for Θ.

For the remaining residues conjugate by the phase shifts (2). As in result.md §9 this adds −N(Tg) to V, with T the first digit of the conjugating element. In the seven rows the dot products nᵗJ₀(Tg) are respectively

    −i,   −i−k₀,   −j,   −j−k₀,   −i−j−k₀,   j−i,   −k₀.

This gives the V residues in the table up to the common scale, and the rank-one formula gives the Θ residues. The constants are recovered by restricting to q=1 once more, using J(1)=Z and L(1)=[3]. In particular the constant in Θ is −2[3]=[3], and the v/u row uses the polynomial v²+uv+u² rather than a function with a pole at u=0. This proves (4).

## 4. The shifted formula

Write P=A−BD and C=[P]=[q³−1]. Direct substitution gives

    u³−1=P/(D(B−1)),              (uq)³−1=P/(A(B−1)),
    v³−1=P/(B(D−1)),              (vq)³−1=P/(A(D−1)),
    (uvq)³−1=P(A−1)/(A(B−1)(D−1)),
    v³−u³=P(B−D)/(BD(B−1)(D−1)).

The corresponding classes at the arithmetic specialization, ordered u,uq,v,vq,uvq,v/u,q with v³−u³ used for the sixth row, are therefore

    C+d, C+d, C−d, C−d, C−d+α, C−d−α, C.

The signed sum using the Θ signs in the table is d−C. Subtracting the nonzero-phase terms by (3)–(4) gives [Q(u,v,q)]=d−C+[3]. For any pair U,V the class [U−ζ^lV] equals

    [U−V]−l J(U/V)−l²[U³−V³].

Applying this identity to Q under the indicated shifts, the linear terms, including the common phase iZ from the monomials, are

    (i−k₀)V_e+(j−k₀)V_f+k₀ V_E.

The quadratic terms are

    (i²+(i+k₀)²)(C+d)+(j²+(j+k₀)²)(C−d)
     −(i+j+k₀)²(C−d+α)−(j−i)²(C−d−α)−k₀² C
     = d(i−k₀)²−α(i−k₀)(j−k₀).

Finally multiplication by (q³−1)/3 removes the common correction, proving (1).

## 5. The four-label pencil and ten new ranks

For any shifted triple in (1) use u,v,q for its values and put

    X=qu+1/u,   Y=qv+1/v,       p_t=tq+t²     (t=1,ζ,ζ²),
    R=p_ζ,      S=p_{ζ²}.

Then **the class of M is the four-label bracket of X,Y,R,S**. More precisely

    [M]=[(X−Y)(R−S)(X−R)(X−S)(Y−R)(Y−S)].                      (5)

For the proof, use

    X−p_t=(u−t)(qu−t²)/u,        Y−p_t=(v−t)(qv−t²)/v.
    X−Y=(u−v)(uvq−1)/(uv),       R−S=λ(q−1).

Thus the products over all t of X−p_t and Y−p_t have classes 2(C+d) and 2(C−d) respectively by §4. Their combined class is C. Removing the t=1 factors, the right side of (5) is therefore

    C+[λ]+[Q(u,v,q)].

This is [M], since 3λ is a cube. All five labels X,Y,p₁,R,S are distinct by the nonvanishing in §4 and q³≠1. In particular the pencil is defined even at the arithmetic specializations.

Take U=(X−R)(Y−S) and V=(X−S)(Y−R), so [UV(U−V)]=[M]. For b=2 and i−k₀=1 the three choices of j−k₀ give the three classes

    −d+β′,       −d+β′−α,       −d+β′+α.

Each yields two new ranks on F_{−d} over the corresponding cyclic cubic field by [rank.md §5](rank.md). All three fields are distinct and independent in the sense of the trace-zero summands there. Together with the four ranks already obtained in [transfer.md §2](transfer.md), this proves

    rank F_{−d}(K_α K_β) ≥ rank F_{−d}(Q)+10 ≥ 11.               (6)

Here the last inequality uses the positive base rank for the nontrivial auxiliary fourfold in rank.md §6. Without odd inert valuations [minus-rank.md](minus-rank.md) gives the same ten-rank growth, without this last base-rank assertion for b=2. For b≥3 only β′=0 occurs in (1). This method then does not detect the long character.

The test in [partition_check.py](partition_check.py) exhausts the ternary first-digit and quadratic coefficient calculations, checks the inverse formulas on 227,772 admissible tuples over five small fields, and verifies (1) with the corrections for arbitrary V_f,V_E,Θ as well as the bracket (5) on 75,816 phase shifts. See [partition-check.txt](partition-check.txt). These checks concern the polynomial identities and class bookkeeping. The geometric inertia and specialization arguments are independent.
