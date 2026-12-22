# C20. A local point at three in the cyclic quartic family

This is the local application of [central.md](central.md) to [descent.md](descent.md). In particular the field K below is the completion at three of the **ordering field** in that family. We prove local solubility over K and hence over Q₃. No finiteness assumption on Sha is needed.

## 1. Hypotheses and the test on the mixed Jacobian

Use the valuation v(λ)=1, λ=ζ−ζ². The field K is unramified of degree four over Q₃(ζ), with residue field k of order 81. By central.md, the labels x,y,0,1 satisfy

    v(x)=v(y)=−3,        v(x−y)=0,

all pairwise differences are cubes, and the line action is central unramified. In what follows unramified centrality and these local conditions suffice. Write P for the Picard Jacobian, using the equation

    W³=t(t−1)(t−x)(t−y).

The factor d² has been absorbed. Write e=[P_x+P_y−P₀−P₁] and f₁=[P_x−P_y], f₂=[P₀−P₁]. Let Q_e in P[3](K) be a λ-division of e, allowing an overall Eisenstein unit on e. Such divisions are rational since all differences are cubes. A function F_e with divisor three times a degree-zero divisor representing Q_e gives a homomorphism

    m:P(K)→F₃,       m(D)=v(F_e(D)) mod 3.

This definition uses degree-zero divisors and is unaffected by the choice of function and divisor by Weil reciprocity. It is the valuation of the ordinary three-Kummer paired with Q_e. Write the first Kummer evaluation in coordinates

    e(t)=(t−x)(t−y)/(t(t−1)),     f₁(t)=(t−x)/(t−y),    f₂(t)=t/(t−1).

**Sufficient condition.** It suffices that m vanish on all points of P(K) with zero first e-coordinate.

Indeed let q:S=P×E₁²→A be the polarized graph quotient of multisection.md, with A identified with the Fano Albanese over K. For a generator of the central subgroup of H₃ its marking has a nonzero middle entry and zero top, by the rotation formula in paper/definitepair.tex. The image of the difference from identity is the whole bottom plane. The point q(Q_e,0) belongs to A[λ] and has nonzero middle and zero top. To see this, represent Q_e in rational Tate coordinates by a lift of e divided by λ², up to a unit and arbitrary first-kernel terms. The quotient map in graph coordinates is multiplication by λ, giving the asserted coordinates. Consequently the mark is cohomologous to l·q(Q_e,0) for an unramified character l:G_K→F₃. This also covers trivial local line action by taking l=0. Any difference in the bottom can be removed by one coboundary, since the representation and marking factor through this cyclic subgroup.

By [Tate local duality](https://www.jmilne.org/math/xnotes/Tate100.pdf#page=2) and functoriality it suffices to annihilate l·(Q_e,0) against the image of q^†:A(K)→S(K). For (D,D′) in this image the three-Kummer cocycle takes values in ker q. Indeed lift the preimage under q, using q^† q=[3]. The kernel has representatives

    (m₀ e/λ + v₀/λ², B₀ v₀/λ²)

modulo T₃S, where v₀ is in the mixed plane and B₀ is the gluing. It follows on multiplying by λ that the first Kummer of D has zero e-coordinate. The local duality pairing is the cup product of l with the three-Kummer evaluated against Q_e. An unramified character kills units, by the norm on units from an unramified extension. Thus vanishing of m as stated proves that the mark has zero image in H¹(K,A), and paper/mastergeo.tex, Lemma fano:point gives a point of X.

We verify the sufficient condition explicitly. Write U_i for the classes of principal units of depth ≥i. Then U₄=0 by Hensel or logarithms. Each of U₁/U₂ and U₂/U₃ identifies with k additively and U₃ is one-dimensional over F₃ by the trace test of central.md. Since P[λ] has dimension three and each of the three tangent eigenvalues of λ on P has valuation one,

    dim P(K)/λP(K) = 3+3·4 = 15.

Indeed on a sufficiently small open subgroup take logarithms and then account for the kernel on the full group. We will exhibit 15 independent first Kummer classes. Every coordinate will be a unit class. This last property implies that m kills λP(K), by adjointness: evaluating Q_e on the three-Kummer of λD amounts to evaluating −λQ_e on that of D, which is a first-kernel evaluation. It also means that changing Q_e by a first-kernel point does not affect m.

## 2. A function for a cross difference

Take the difference P_x−P₀. Put

    V=(t−x)/t,        α³=(y−x)/y,       β³=1−x,

so v(α)=1, v(β)=−1. As in central.md §1, adjoining R³=V gives

    w³=R³(R³−α³)(R³−β³)/(R³−1),
    h(R)=R(R−α)(R−β)/(R−1),     H=h(ζR)/h(R),
    U=w/h(R),                   f=1+U+U²/H.

All changes of ordinate use constants already in K and rational functions of t. A function for a (1−σ)-division of P_x−P₀ is

    F_{x0}=f³ · (R−α)²(R−ζ²α)(R−β)²(R−ζ²β)(R−ζ)²(R−ζ²).       (1)

To justify it, the polynomial product has vanishing divisor −3D₀ at the nine ramification points tabulated in central.md, and poles of order nine at the three points over R=∞. The divisor of (1) therefore pulls back from three times D₁−3P₀, using the notation and divisor identity there, meaning 3(D₁−3P₀). The function itself is invariant under R ↦ ζR: the multiplier of f³ is h(R)³/w³ and that of the product is its reciprocal, by the factors (or their divisors and the leading term at infinity). Thus it is defined over K on the original Picard curve. The difference between 1−σ on divisors and λ on the Jacobian is a fixed unit, the same for every such calculation.

Define F_{y1} by the same rule in the coordinates

    t′=1−t,    x′=1−y,    y′=1−x.

Then F_e=F_{x0} F_{y1} works in §1. At P∞ one can take R=1 in (1): f has value one, and the α,β,ζ triples of factors have valuations 0,−3,3 respectively. Thus evaluation at a point less P∞ requires no valuation correction. The same holds for F_{y1}.

## 3. Two types of points and the valuation of (1)

We use points with

* t=u where u and u−1 are units (the disk of the pair 0,1), or
* t=xu where u and u−1 are units (the region between the two pairs).

Respectively their reduced ordinate equations, after absorbing the cube constants xy or x⁴, have right sides

    G₁(u)=u(u−1)(1−u/x)(1−u/y),
    G₂(u)=u(u−1/x)(u−1)(u−y/x).

They agree with [u(u−1)]^i modulo λ³, for i=1,2, with integral polynomial coefficients. In the second region we will need a valuation calculation only for residues ū≠−1. In the first region it is needed also when u=−1+λδ with δ a unit reducing to ±1.

### Noncritical residues

For t=u, v(R)=−1 and the residue of (R/β)³ is 1/ū. Thus R/β reduces to neither 1 nor −1 if ū≠−1. For t=xu, R is a unit and reduces to neither 1 nor −1 under the same restriction. In either case

    v(H−1)=1,         v(U³−1)≥2,        v(f)=1.

For the first equality expand h(ζR)/h(R) to first order. The relevant logarithmic derivative reduces in the two regions to 1+Z/(Z−1) with Z=R/β, and to 2−R/(R−1), respectively. It vanishes only at residue −1. The second equality as an inequality follows from

    U³=h(ζR)h(ζ²R)/h(R)²

by cancellation of the linear terms. Consequently v(U−1)≥2/3 by the cubic expansion. In 1+U+U²/H the term U²(1/H−1) now dominates 1+U+U². The polynomial product in (1) has valuation −9 or −3, respectively, so v(F_{x0}) vanishes modulo three. The same holds under t′=1−t: in the first region ū becomes 1−ū, still noncritical, and in the second t′/x′ has the same residue as u. Hence m is zero on these points less P∞.

### Critical residue in the first region

For u=−1+λδ, with residue δ=±1, the two calculations for F_{x0}, F_{y1} give opposite signs of δ. Here we can choose the ordinate W among its three possibilities. The two f-factors can be made to have valuations 4/3 and 5/3 in some order. Thus m is again zero since the two polynomial products still have valuation −9 each.

Here are details, with ρ³=λ and O(ρ^i) denoting valuation at least i/3 in an algebraic closure. Put Z=R/β=−1+ρa. Since

    Z³=(1−u/x)/((1−1/x)u),

we obtain a³=−δ+O(ρ³), in particular a=−δ̄+O(ρ) with the sign lifted as ±1. Factor h(R) as β² Z(Z−1) times (1−α/R)/(1−1/R). This last ratio changes by a factor 1+O(ρ⁶) under R ↦ ζR. In the product of its two conjugate ratios divided by its square the error is O(ρ⁹), as follows by using the products 1−(α/R)³ and 1−(1/R)³. Hence

    H=1+ρ⁴a+O(ρ⁵),
    U³=(Z³−1)/(Z−1)³+O(ρ⁹).

Write U=1+ρ²b₀. Then

    b₀³−ρ²b₀−ρ⁴b₀²=−Z/(Z−1)²+O(ρ³)=1−ρ²a²+O(ρ³).

In particular b₀=1+O(ρ). Indeed its residue is one and, if the ρ-order of b₀−1 were 0<d<1, comparison in this identity, using a²=1+O(ρ), would force 3d=2+d. Therefore

    f=ρ⁴(1−a)+O(ρ⁵).

For a reducing to −1 the valuation is exactly 4/3. For a reducing to 1 it is at least 5/3. Replacing W by ζW replaces U by ζU and b₀ by b₀−ρ+O(ρ³). The change in f then has ρ-order precisely five, from the term (U−1)², the other changing terms having larger order. Thus a choice makes the latter valuation exactly 5/3, without changing the former one. This calculation only needs one point for each prescribed first row. The change of W leaves all three first evaluations unchanged.

## 4. Spanning and the middle adjustment

For both regions take points less P∞. We first describe a common supply of u. Let a∈k other than 0,1,−1, let [a]₀ denote its Teichmüller lift, and put L(u)=u(u−1). Prescribe the ordinate with Teichmüller residue whose cube reduces to L(a)^i. Hensel solves G_i(u) equal to the chosen cube since L′(a)≠0. Write u=[a]₀+λ²d₁+O(λ³). For r³=a in k we obtain

    d₁/a = r(r−1)/(2r³−1).                              (2)

In fact [a]₀−1−[a−1]₀ ≡ 3r(r−1) modulo λ³. This follows by cubing [r]₀−1, since that element differs from [r−1]₀ by a multiple of three. Substitution in L(u), or its square with the same unit derivative factor canceled, gives (2).

In the first region the f₁-coordinate vanishes: after the cube constant x/y the remaining ratio (1−u/x)/(1−u/y) differs from one by depth at least six. The middle coordinate lies in U₃ since G₁(u) is a cube and both outer factors are in U₃. The f₂-coordinate modulo U₃ is twice the class of u, with depth-two coefficient

    2r(r−1)/(2r³−1) = z−z³,       z=1/(r+1).

Here the equality is in characteristic three. These coefficients span the entire trace-zero subspace of k, of dimension three: z runs through k outside F₃, and z ↦ z−z³ has kernel F₃ and trace-zero image. In the second region both plane entries are in U₃ and the middle modulo U₃ is −2 times the same f₂ expression, from ((u−1)/u)². Thus the middle yields three independent depth-two directions as well.

For each region we can vary only the corresponding main coordinate by a generator of U₃, while keeping both others unchanged. Multiply the prescribed ordinate by 1+λw. Then u varies in depth three and the leading difference of [u] there is

    (a−1)/(i(2a−1)) · (w³−w)

in residue notation, by the unit derivative. The two coordinates involving ratios already congruent to one in depth three do not change as classes: their variations have depth at least six. The main coordinate changes by a nonzero F₃ multiple of the displayed residue. As (a−1)/(i(2a−1)) is outside F₃, multiplying the trace-zero hyperplane by it does not preserve that hyperplane (use the nondegenerate finite-field trace pairing). Some choice gives nonzero trace. In particular in the second region we obtain a **pure middle generator of U₃** with m zero, by differences of noncritical points.

Finally in each region there is a depth-one main entry. Put u=−1+λδ, set the prescribed ordinate to −1 or 1 respectively, and divide the equation by λ² after moving its right-hand constant. The resulting residue equation is δ²−1=0 in both cases. This uses G_i=L^i modulo λ³. Both roots lift by Hensel. The main entry has nonzero depth-one coefficient from u/(u−1), respectively its inverse square. In the first region we have already arranged m=0 for such a point in §3. In the second region no value of m is needed for this critical point.

We have thus constructed five independent f₂ rows with f₁ zero and middle in U₃, all with m=0. Subtract multiples of the pure middle generator to make their middle zero. Now use the affine normalization that exchanges the pairs

    t′=(x−t)/(x−y),    x′=x/(x−y),    y′=(x−1)/(x−y).

The hypotheses are identical, f₁ and f₂ interchange and the middle inverts. The corresponding point classifications and valuations for the new functions transfer to the original m. Indeed the new division of the middle is the negative of the old one up to first-kernel torsion (choose the same associate convention). A change by that torsion has zero valuation on any point with unit first entries, as all our constructed points have. This supplies five independent pure f₁ rows with m=0 as well.

The remaining five rows from the second region have independent middle coordinates (three at depth two, one at depth one, and the pure U₃ generator). Together these fifteen rows span P(K)/λ. Thus all first Kummer coordinates are unit classes, and the ten-dimensional subspace with zero middle is generated by the indicated ten pure plane rows. Since m kills λP(K) as explained in §1 and vanishes on those rows, the sufficient condition holds.

## 5. Consequences

The cubic X has a K-point on the local field of ordering. Its degree over Q₃ is eight, hence X(Q₃) is nonempty by [Alexeev–Schreieder, Theorem 1.2](https://arxiv.org/pdf/2609.15930#page=2). Combining with [tame.md](tame.md), for j ≡ 0 modulo 19·61 in the family of [descent.md](descent.md), every finite completion has a point. The real place is automatic by odd degree. The Brauer group modulo constants vanishes by the normal H₃ calculation. We therefore obtain **infinitely many distinct geometric cubic surfaces defined over Q admitting Brauer–Manin families**, with m=3, positive Sylow scalar pair of pure lattice 3I₂, exact zero opposition over the ordering field, and line group H₃ ⋊ C₄. The proof gives no global rational point by itself.

### Numerical audit

The standalone [check_wild.py](check_wild.py) tests the calculations independently on actual local points. The [recorded run](wild.txt) uses 72 points per setting, j=0 at precisions 3¹⁷ and 3²² and j=1159,915,−1159 at precision 3¹⁷. The evaluation uses the cubic algebra defined by R³=V in (1), with cancellation of both nonconstant coefficients checked. The ranks of the first rows, their middle entries, and the augmented middle-and-m entries are 15,5,5 respectively in every run. At the critical first-region points it gives valuation pairs (−5,−4) or (−4,−5), including all three choices of W. The second-digit residue in central.md is independently checked against s³. These finite-precision runs are consistency checks. The proof above does not rely on them.
