# Local CM branch at three

This supplements C27 §7. The notation for the branch comes from C07 §§2,4.1 and `paper/reversebridge.tex`. All cube classes below are additive. Work over a local field F containing ζ. Set π=2ζ+1, β=(1+3π)/(1−3π), U=2[3], u=2[3]+j[4], w=b[ζ]+r[β], j,r arbitrary mod three and b=±1. Thus w comes from an ordinary character ramifying at three and v₃(u)=2 mod three over the ground field Q₃.

## Statement and scope

Let W(t) be the scalar CM Kummer image for E(t) and let W_B be the triple-difference Kummer image on B for the label c. Write P for its pure first coordinate. For a conic label t put M=t+u. Over each of the two degree-four fields

    F=Q₃(ζ,i), i²=−1,       F=Q₃(a), a⁴=−3, π=a²,

the following requirements are inconsistent:

    c ≠ 0,   W(c)=W(−c)=P=L,
    (w,γ) ∈ W_B,    c∈W(t),    γ∈W(M+U),    γ±c∈W(M±w).             (A)

This is only an exclusion for the indicated exact scalar construction. The second ramified quadratic extension of Q₃(ζ) is covered too by conjugation π↦−π, which interchanges the square classes π,−π, preserves u,U and negates the class representing w. It leaves open higher-degree completions and solutions with asymmetric local images. It gives no point obstruction on the surface.

For context, an additional degree-ten example below satisfies the scalar and paired requirements but fails P=L by four dimensions. This shows why the comparison with the full branch can matter even when the two CM conditions coincide.

## Scalar tables

Give E(t) the coordinates H=l₀/l₁ and Z with equation H(1+H)+tZ³=0, writing t multiplicatively here. The origin is P₂ at H=−1. The scalar Kummer image contains the torsion line t, and any H with [H(1+H)]=[t] contributes [H]. These assertions follow also from the explicit λ-division below. The image has dimension 1+[F:Q₃]/2, since λ²=−3 and E[λ] has order three rational over F. Indeed on the compact local group the cokernel/kernel ratio squares to 3^[F:Q₃] by applying λ twice.

The two tables `local9.py`, `localram.py` use the bases

    [3], [4], [ζ], [β], [1+iπ], [1+iπ²]   in the first field,
    [3], [4], [ζ], [β], [1+a], [1+a⁵]     in the second field.

Representatives are multiplied modulo π⁴ and a⁷ respectively. These precisions suffice since every unit of strictly greater depth than 3v(3)/2 is a cube, by Hensel on the principal units. The scripts check the full partition of residue units into the indicated cube cosets. Direct enumeration of H uniformizer powers times units, keeping H+1 a unit, and their resulting spans finds 27 members for every W(t) in either field. Hence the tables are complete by dimension, without assuming every point takes that shape.

The pure first condition P contains W(c)+W(−c), and by the local duality in reversebridge:columns the second projection is P^⊥. In particular γ∈L is necessary in (A). There are 60 and 182 nonzero c respectively with W(c)=W(−c). The scripts `unrestricted.py`, `unresram.py` examine all such c, all γ∈L and all t. One can fix b=1 by negating w and γ and exchanging the paired conditions. For every j,r there are no candidates in the first field. For every j,r in the second field, putting e=[1+a⁵], the exact list before testing the full branch is

    c=s e, γ=0, s=±1,                             54 choices of t per s,
    c=h[4]+s e, γ=h[β]−s e, h,s=±1,               27 choices of t per (h,s).

In the first row w∉L so (A) fails. In the second L=⟨[4],e,[β]⟩. It suffices to treat h=s=1, using a↦−a and simultaneous negation of c and γ (reindex i↦−i on the cubic algebra). The full first coordinate for γ in this case is

    [1+a] mod L,                                                       (B)

with a possible common sign if the opposite torsion basis is used. Its projection to the first unit grade is nonzero, whereas w is zero there. This excludes the second row. We give the calculation explicitly next.

## The mixed branch map

Use the curve E(1) over the geometric closure, ρ rotating Z, λ=ρ−ρ². Put T=P₀, R=(ζ,ζ²), λS=R. Then λR=T, as can be checked by the horizontal line Z=1 through ρR and −ρ²R. Write C for a representative of c, D=F(∛C), and take C noncube. The two twist curves E(±c) identify with E(1) by multiplying the Z coordinate by C^(±1/3). We use their own Galois actions when taking displacements. On the two copies of E[λ³] those actions have opposite middle shears because ρ=1−λ mod λ².

For local points P_± of E(±c) with the same scalar Kummer value y, choose geometric λ³ divisions V_±. Write their displacements as

    y S + r_± R + p_± T.

These are coordinate functions on the local Galois group. Only y is automatically a character in this display. Apply h_D of C07 §2 to (−V_−,V_+). Its displacement lies in the kernel of triple difference precisely when r_++r_−=0. Indeed ρ^i−ρ^(−i)=iλ for i=0,1,2 read mod three, and constants in R are killed by the quotient. The two kernel coordinates are then

    (p_+−p_−, y)

in the basis ΔT,(iR). Conversely every branch Kummer element arises this way. Lift its geometric triple-difference division via h_D. The displacement is sent to a combination of these two kernel coordinates. Such combinations have preimages of the displayed form by direct substitution, and the ambiguity is precisely ker h_D of C07 §2. Therefore the λ³ multiples of both lifted points are rational and the preimage displacements have the form asserted.

Here r_++r_− is a character because the opposite shears cancel. Over D it can be computed by the functions

    f_T(H,Z)=H,
    f_R(H,Z)=((ζ²−ζ)H+(1−ζ)−3ζZ) / ((ζ²−1)(−1−H)).

The first has divisor 3P₀−3P₁ representing three times a divisor of class −T. The second is the tangent at R divided by the tangent at the origin, with divisor 3R−3P₂ and leading coefficient one in parameter Z at P₂. The values of the functions, up to cubes, give the coefficients y,r_± respectively of the λ² displacements yR+r_±T over D. To see the common sign, λ²=−3 and the Weil pairings of R against −T and of T against R agree. The normalization of y follows directly by choosing q³=−H. An inverse Q under λ is

    H(Q)=(q−ζ)/(ζq−1),        Z(Q)=−Z/(ζq(ζq−1)).

The formula follows by intersecting the line through ρQ and −ρ²Q with the cubic, or by substitution in the addition law. Multiplication of q by ζ adds T, since it changes an inverse of P₂ from P₂ to P₀ and the difference is constant. It also gives

    f_R(Q)=π(q−Z)/(q(q−1)).                                         (C)

For y in L=W(c)=W(−c), the obstruction to the second projection is consequently the linear map

    y ↦ [f_R(P_+) f_R(P_−)] in D^×/D^{×3} modulo res_D L.             (D)

In fact changing P_+ by λA changes the restricted middle character by the scalar class of A, and every change with fixed y is of this form, likewise for the minus factor. Thus the obstruction is well-defined and additive. If its value vanishes, correct the restricted character by such a λA. The remaining r_++r_− is a multiple of c since it vanishes on G_D. Changing a geometric division by S changes the middle character by ±c, killing the remainder. This proves the criterion. The dimension of P/L equals the rank of (D) by duality.

## A degree-four mixed value

Take C=4(1+a⁵), y=γ=[β]−e, G=β/(1+a⁵), M'=F(∛G), N=DM'. The label M' denotes a field, unrelated to M in (A). The following data are generated by `branch.py`, `further.py`, with elementary field arithmetic in `extensions.py`. For each H in the list choose the indicated sign of the point represented by H, and set Z equal to C^(±1/3) times a cube root in F of −H(1+H)C^(∓1). Use the first factor sign + for P_+,A and the minus for P_−. The point sign in the table means to negate the point in the group after choosing H,Z.

    point            H                        point sign
    P_+              8+3a²−4a³                     −
    P_−             −1+18a−2a³                     +
    A               17+9a+6a²−4a³                  +

The class of A is e. The checks give [f_R(P_+) f_R(P_−)]=e on D. For the other independent value [β] one can use H=−55−9a+12a² and H=−1−9a+6a² with signs +,−, obtaining −e on D. Together with c, which is in the second projection by the torsion boundary (U,c), these form a basis of L. Thus P=L here by (D).

Replace P_+ by P_+−λA to correct the middle. To compute the first coordinate one must enforce zero middle over F itself. For the inverses Q_± of the uncorrected P_± choose q in M' from q³=−H, using (C) and negating the whole inverse when the point sign is negative. Over M' the displaced middle coefficients r_± are exactly the λ boundaries of Q_±, since y vanishes there. The check

    [H(Q_+) H(Q_−)]=e on M'

then gives the required zero middle after correction over M'. The two restriction kernels ⟨c⟩ and ⟨γ⟩ are disjoint, proving zero over F. The program tests all nine choices of the two q offsets, finding three which work.

On N both y and c vanish. The first coordinate of the branch now restricts by λ² division of Q_± and the correction A to

    [f_R(Q_+)]−[f_R(Q_−)]−[f_R(A)] = [1+a]−e.

The signs of points are included by taking reciprocal values. The equality on the right is the final cube test in `further.py` for all three calibrated choices. Since the restriction kernel to N is ⟨c,γ⟩⊂L, this proves (B). The separate check `decode.py` eliminates cubes from the four classes [a],[ζ],[1+a],e in N and obtains respective unit grades 14,32,23,54. The residual first coordinate has grade 23, reduced to grade 54 by subtracting [1+a], and killed by adding e.

## A degree-ten example

Set a¹⁰=−3, π=a⁵, F=Q₃(a), C=1+a¹⁴, c=[C]. Here

    W(c)=W(−c)=W(0)=L,    dim L=6,    dim(P/L)=4.

The L basis consists of [ζ], a second class differing from [ζ] at grade seven, and four classes of grades 11,13,14,15 spanning the image of 1+a¹¹O. In `deep.py` the first two representatives H₀ are ζ and the root near ζ of H₀(1+H₀)=−(1+a⁴)³, chosen by Newton iteration. Then H=H₀(1∓a³)³ supplies points in the two twists. For the last four take the root near −1 of H(1+H)=−C^(±1) a^(3j) for j=1,3,4,5, and likewise for the trivial twist. Direct cube tests and elimination verify equality and independence of the six classes. On D=F(∛C) the five nonzero L pivots after elimination have grades 17,23,35,41,45. The six products in (D) give four additional pivots of grades 2,8,26,32. This gives the stated defect.

This example actually permits γ=0, t=c and all the scalar and paired constraints of (A). Indeed w∈L and c∈W(t). To put c into W(M±w), choose H=−1−a¹⁴v with v∈1+a²O. Then [H]=c, since all units of depth 16 are cubes. The label [H(1+H)]=c+2[3]+[v] ranges over both needed values on varying v. Nevertheless the full pure first Kummer group is larger than L. This example is a failure of a sufficient dimension bound.

## Verification of arithmetic and precision

All scripts use integer arithmetic. In the totally ramified fields with residue three, valuation normalized to Z, let d=v(3) and θ be the current uniformizer. To compare two elements modulo cubes, remove their valuations (which must agree mod three), then their residue signs. In the unit ratio, a nonzero grade n<3d/2 can be removed exactly when 3 divides n, by multiplying by a cube of 1+b θ^(n/3) with prescribed residue b. At grade 3d/2 the leading cube coefficient vanishes for every b because π²=−3, so a nonzero grade there also fails. Above it every unit is a cube. This proves the tests and the use of leading grades as pivots.

The degree-four base uses coefficients modulo 3¹⁹ and the degree-ten base modulo 3¹⁸. In the degree-four calculation D has uniformizer (∛C−1)/a. The remaining towers are obtained by removing the lower cubes in each radicand x until x=1+u θⁿ with n positive, prime to three and below the cutoff. For n=3m+1 one uses (∛x−1)/θᵐ, and for n=3m−1 one uses θᵐ/(∛x−1). Their cubic relations are Eisenstein by expansion. This gives valuations, division by a uniformizer and residue operations exactly as in `extensions.py`. For D,M',N over the degree-four field the cutoffs are respectively 18,18,54. The restricted slope ratio numerator and denominator in N have valuations 63 and 54, so the comparison only needs precision through 117, against starting precision 684 in N and chosen base cube roots verified beyond grade 29 in F. For the degree-ten field D the cutoff is 45, against starting precision 540. The largest total denominator valuation in the two tangent evaluations is 120. The near-origin roots are obtained by six unit-derivative Newton steps and the tangent products use the exact multiples of ∛C there. For the two near-ζ classes the base cube-root residual is at least 45, with unit H+1. These bounds exceed the precisions needed for the respective cube tests.

To reproduce, run each of `unrestricted.py`, `unresram.py`, `branch.py`, `further.py`, `decode.py`, `deep.py` from this directory. Their saved outputs use the corresponding .log suffix.
