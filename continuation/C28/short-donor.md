# Short-pair calculations on a supplementary odd-degree field

Use [positive-local.md](positive-local.md), with u_f≡+1 and α or ρ nonzero at three in the original field. Write k=0,1,3 or ≥4 for the short gap. The following is an exact first Kummer calculation on e,f of K′ over the auxiliary odd field. It uses no claim about the higher long comparison. For application to [C23, packet.md](../C23/packet.md) assume the long part supplies U′D,V D independently, with the indicated e,f identification, after the fixed change of coordinates. The necessary separation for b=2 is discussed in [positive-packet.md](positive-packet.md); see [C23, long.md](../C23/long.md) for the higher comparison.

Let D₀ be an odd-degree field over Q₃ as in paper/scalardonors.tex, with ramification e odd divisible by three and residue degree l odd and arbitrarily large. Write H=D₀(ζ), v_H(λ)=e, and kill all line data and the fixed constants used below by the Sylow construction there. In particular all nonzero label differences, the constants 2,y,y−1, the original coefficient and the extra constants in the samples below may be assumed cubes. Take the coefficient class C from D₀ with v_H(C)≡2 modulo three. Denote the additive scalar space by D=D(C), and set

    q=(e+1)l/2,          w=(e−1)l/2.

Thus dim D=q by scalarcluster:main. On unit grades of H below 3e prime to three the odd grades go to additive characters and the even grades to the other sign. The B first condition uses additive characters on f and the other sign on the middle e. We distinguish the axis e from the ramification number by context.

Let Y be the e,f first condition, and take its B grade Y_B. Define Ξ,Π here on just the f axis as the pure and projected B conditions respectively. In particular

    h_f=dim Ξ/(Ξ∩D),             z_f=dim D/(Π∩D).

The calculation gives

| short gap | dim Y_B | defect | d_v(E) | d_v(M) with scalar U′,V |
|---|---:|---|---:|---:|
| k≥3 | 1+2q | h_f=z_f=0 | q−1 | 4q−2 |
| k=1 | 1+2q | h_f=0≤z_f | q−1 | 4q−2 |
| k=0 | 1+2w | h_f≤z_f | q−1 | 2el−2 |

The table has the two index possibilities of C23 §9.2. The difference z_f−h_f can always be supplied by enough coupled split copies in that schedule since the projection to f of a coupled direction is nonzero. The fixed line characters vanish on this supplementary field. If h_f>0 the f projection of X from this table is injective. For a global application the order with unordered U′ must be available at the other sites too.

## 1. Genus-two samples

Use x,y,0,1 with g on the pair x,y in the ordinary case or the corresponding within-disk pair G′ of [positive-local.md §3](positive-local.md) in the auxiliary case. Put δ=x−y. Then v_H(y)=v_H(y−1)=−ke and v_H(δ/y)≥6e. On e,f use the normalized readings

    E(T)=[T(T−1)],             F(T)=[T/(T−1)].

These agree with the partition and short-pair coordinates up to fixed nonzero factors by the first-product relation. The long pair has an independent full scalar condition and may be removed by projection, by the isolated-pair argument. For the auxiliary reduction to four labels, use the first comparison of C13, sextic.md §4 as explained in positive-local.md §3.

It suffices to produce rows on the genus-two equation

    c R_y(T)  a cube,          R_y(T)=T(T−1)/(T−y),   [c]=C.    (1)

All the samples in this note have v_H(T−y)<v_H(y)+3e, so that 1−δ/(T−y) is a cube. This proves their validity on the Picard model: multiply by (T−y)³ and that unit and use the killed constants. At a sufficiently distant reference the required class of T can be prescribed by (1), so the resulting evaluations are as written modulo C. Equivalently use the branch at infinity on the Picard curve. The kernel torsion rows supply C independently on each of e,f over H. The dimension of the whole Y over H is 2(1+el) by self-duality. Thus the independent samples exhibited below will exhaust it before sign projection.

There is an exact useful change of variable on (1). For T′=y/T we have

    R_y(T′)=1/R_y(T),       (E(T′), F(T′))=(−F(T),−E(T))

on differences, up to the constant and coefficient classes, by (1). Hence samples near zero for coefficient −C supply samples at infinity for C, with e and f interchanged. This is just an identity of point tests; the common global twist is still the one with class C.

For each 0<j<3e with j≡1 modulo three, take u of depth j satisfying c u(u−1) a cube. This is possible with all nonzero prescribed leading residues via the simple-root equation at zero. Coefficients may be multiplied by fixed cubes. The complementary list j′≡2 modulo three uses −C. The standard scalar first samples [1−u] and C give all of the full scalar condition 𝒟(C) and similarly for −C, by their independent grades as in scalarcluster:main.

## 2. Gap k≥1

Take T near zero. Solve

    T(T−1)/(1−T/y)=u(u−1).

The solution near u has v_H(T−u)≥ke+2j by the unit derivative. Modulo C and constants its two entries are

    E(T)=[1−T/y],             F(T)=[1−T/y]+[1−T].

The second has leading grade j and the first has grade ke+j when this is below 3e. When ke+j>3e the row is exactly (0,[1−u]). At the complementary samples near infinity the coordinates are exchanged by §1. Over H the independent leading grades in the relevant coordinates, together with C on each axis, exhaust Y. After projection the f-leading rows with j odd and the e-leading rows with j′ even give q dimensions each, and C contributes on e only. To see that these are bases also after projection, the associated graded spaces of this basis are stable under the sign and scalar there, since the two coordinates have distinct leading grade sets. Taking the appropriate sign is exact.

For k≥3 this is literally the e condition 𝒟(−C) and f condition 𝒟(C), proving the first row of the table. For k=1 a projected f-leading row of grade j<2e has middle entry of leading grade e+j, unchanged under projection since j is odd. No linear combination of the e-leading rows can cancel the first nonzero such leakage: the e-leading grades are 2 modulo three and e+j is 1 modulo three, and the coefficient class has nonzero valuation modulo three. More explicitly, order each list by its middle leading grade; at each grade its leading coefficients form an independent residue basis. Thus a pure f row can use only j>2e. These rows belong to D by the exact calculation above. Equality j=2e never occurs since 3 divides e. This proves h_f=0.

## 3. Gap k=0

Write t=2T−1 and a=2y−1. Here v_H(a)=e or ≥3e, allowing a=0. Indeed a has positive depth and its depth cannot be 2e since y/(y−1) is anti-invariant in classes and its distance to −1 would be of that exact depth. At this gap the samples below are near either endpoint T=0,1; their images under T↦y/T are at infinity or near y with v_H(T′−y)=j′<3e. Thus the lift condition of §1 holds.

Modulo the killed constants, (1) has right hand side

    c (t²−1)t²/(1−a/t).

Use u of depth j≡1 modulo three with c u(1+u) a cube, again with every nonzero leading residue. Kill both constants 1±a in the field choice. For σ=±1 put

    t_σ=σ√(1+u_σ),
    u_σ(1+u_σ)/(1−a/t_σ)=u(1+u)/(1−σa).

Choose the square root near one before multiplying by σ, and solve for u_σ near u by the unit derivative. If a≠0, expansion gives

    u_σ/u = 1+σ a u/2 + terms of depth > v_H(a)+j.

Indeed (1+u_σ)^(−1/2)=1−u_σ/2+O(u_σ²), and the derivative of u(1+u) is one modulo the maximal ideal. If a=0 take u_σ=u. These are two actual samples on (1). Their entries, modulo constants and C, are

    E_σ=[u_σ],
    F_σ=σ(2[√(1+u_σ)+1]−[u_σ]).

Average the two rows. Its E coordinate has leading grade j, from [u]=−C−[1+u]. In its F coordinate the square-root term varies only in depth ≥v_H(a)+2j. Thus when v_H(a)=e the F entry has leading grade e+j for e+j<3e, with nonzero coefficient a fixed multiple of the residue of u. It vanishes for e+j>3e. For v_H(a)≥3e the F entry is always zero. With −C and the reciprocal change of variable the leading entry is on f in grade j′≡2 and the possible leakage on e is in grade e+j′.

Again the two lists and the C rows exhaust Y by the leading grades. On B take j even and j′ odd: there are w dimensions of each type, plus the middle C row. The possible leakage at grade e+j or e+j′ survives the projection, since e is odd. When v_H(a)≥3e the f condition is exactly D(−C), disjoint from D, and h_f=w, z_f=q.

Suppose v_H(a)=e. Let n₁ and n₂ count, with residue multiplicity l, the j even and j′ odd respectively below 2e. They are equal since the two lists have forms 4+6i and 5+6i and 2e is a multiple of six. On e, leakage from the low j′ list has distinct leading grades from the e-leading list, since the former are 2 and the latter 1 modulo three. Hence Ξ consists exactly of the high j′ rows and has dimension w−n₂. It is disjoint from D by the leading grades. The projection Π is generated by all f-leading rows and at most n₁ further rows, since the high j rows have zero f entry. No nonzero combination of f-leading rows alone belongs to D, again by their grades. Thus dim(Π∩D)≤n₁, and

    h_f = w−n₂ ≤ q−n₁ ≤ z_f .

This proves the final row of the table. The ranks and dimensions use the actual first conditions, and give no assertion by themselves about the higher ordered comparisons.
