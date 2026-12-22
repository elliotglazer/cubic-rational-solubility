# C20. A split auxiliary completion at the isolated pair

This note supersedes the proposed use of enlarged scalar groups in [private.md](private.md) §§4,8. The local assertion below supplies the private tests of [C13/quartic.md](../C13/quartic.md) while keeping the scalar index equal to one. All calculations are for m=h, d_original≡−1 in [wild-isolated.md](wild-isolated.md). No global rational point is inferred from a local test alone.

## 1. Statement

Use K=Q₃(ζ), λ=ζ−ζ², ζ₉³=ζ, π=1−ζ₉. At a completion of the quartic Sylow base equal to Q₃ use as **split-sign** auxiliary field

    H = Q₃(ζ₉) with its unramified cubic extension,    v(π)=1.

Write k=F₂₇=F₃[u]/(u³−u−1), and use any unramified lifts of the following coefficients:

    c=u²−1,        t=u−1,      C=1+cπ⁷+tπ⁸.

Choose the generator ζ or its inverse so the center a=(x+y)/2 is congruent to −ζ modulo π⁹. In fact a=(1+Y)/2 with Y congruent to either λ or −λ modulo λ³. The gap x−y has depth at least 18. All differences are cubes over H and the line action is trivial. Indeed the two possible centers −ζ,−ζ² and their differences from one are cubes over Q₃(ζ₉); errors of depth nine become cubes over its unramified cubic extension. Over K inertia on the lines factors through q by wild-isolated.md §1, and q on inertia is proportional to [ζ]. Thus all line action over Q₃(ζ₉) is unramified, killed by the unramified cubic since H₃ has exponent three.

Use the same C on the scalar and mixed equations of private.md §1. Let S be the scalar first Kummer condition, L the mixed one with axes e,f₁,f₂ as there. We identify the two split-sign coefficient groups using the chosen root of unity. Let U_j be the image of the j-th group of principal units in U=H×/H×³. Use E₀,T for the pure and projected middle spaces of L, and Ξ,Π for the pure and projected plane. Put D=S, K₀=D^⊥=S and G_mid equal to the middle projection of the rows with plane in FD. Every statement here is a statement about the full local Kummer spaces, including norms of extension-field points.

**Proposition.** We have

    dim U=20,   dim S=10,   dim E₀=8,    dim G_mid=10,  dim T=12,
    E₀∩S=G_mid∩S=U₇,        dim U₇=7,     T=E₀^⊥,
    Ξ ⊂ FD ⊂ Π,          h=z₀=0,           dim(Π/FD)=2.

The space E₀ has one direction μ outside S and the full G_mid has three. Thus the two necessary supplementary directions for G_mid/E₀ leave one independent E₀ direction per completion. Moreover the class of μ modulo S lies outside the coefficient space of Π/FD on f₂. The two classes in Π/FD are concentrated on the f₂ axis.

The middle conditions E₀ and T^⊥ coincide, so the new direction is available as a pure middle A test as well as a B middle lift. The inclusion FD⊂Π means that at these private sites there is no exceptional ordering requirement.

## 2. High unit grades

All scalar and mixed evaluations are units modulo cubes by the valuation argument of private.md §2, valid over every finite extension. Local duality therefore gives the last line U₉ on each axis separately. Use the four rows (1) of that section. For the coefficient C here, K₂=J₂ has arbitrary grade-eight coefficient. The classes K₁ and J₁ both have grade-seven coefficient the residue of their input, since the factors C or C⁻¹ change the units only in depth ten or higher. To see this, divide the representing unit by (1+πv)³ and then by (1−π²v²)³, using 3/π⁶≡−1 mod π. The lower two high rows in (1) therefore permit removal of each cross term. Thus U₇ is present on each of e,f₂ separately, and also on the scalar. As usual f₁ S occurs purely by the isolated pair calculation of scalarplane:one.

For entries of depth at least four it now suffices to retain the graded coordinates

    [1+Xπ⁴+Yπ⁵] modulo U₇,          X,Y∈k.

These give a copy of k², since grade six is removed by a cube, with no effect below six. Products add these coordinates. The total scalar dimension is 1+[H:Q₃]/2=10 and the mixed dimension is 30. Hence after the high rows we need three more dimensions on the scalar and six on the pair e,f₂. The necessary rows below will have all X-coordinates independently.

## 3. Critical points and a ramified quadratic norm

In the mixed equation we can use

    G(T)=T(T−1)(T−a)²

at points with T,T−1,T−a units; the correction by the actual gap is a cube and f₁ is zero. For the calculation of G through depth eight replace a by −ζ. In the unramified quadratic H(i), i²=−1, let b=√5 with b≡i modulo π. Use the critical point

    r=(4−λ+b)/8,          G₀(r)=(61−5λ b)/512,

where G₀ uses −ζ. This is checked by the critical equation 4r²−(3−2ζ)r−ζ=0. Take

    z₀=−1+iπ−(1+i)π².

Then

    G₀(r)−z₀³ ≡ −iπ⁷+iπ⁸ mod π⁹.

For example 3≡−π⁶ mod π⁹, λ≡π³−π⁶+2π⁷−2π⁸ and b≡i mod π⁶. Thus G₀(r)≡−1−iπ³+(i−1)π⁶−2iπ⁷+2iπ⁸ and z₀³ has the same expansion with the last two coefficients −i,i. The quadratic Taylor coefficient of G₀ at r is −1 modulo π³. The other critical point is the conjugate under i↦−i, which fixes H. For the scalar equation write the argument as 1/2+v and take z₀=−1−π² instead. Then z₀³+1/4≡π⁸ modulo π⁹.

Let ρ²=π and work temporarily in an extension containing ρ, the indicated unramified constants and a square root of each required residue below. Take z=z₀+ρ⁵w with w an unramified lift. Write v for the displacement from r in the mixed case as well. Division of the scalar equation by C, and expansion of the mixed one C G(r+v)=z³, give

    v² ≡ a₀ρ¹⁴ + σ w³ ρ¹⁵ + a₁ρ¹⁶ − σ w ρ¹⁷ mod ρ¹⁸,

for v of depth seven in ρ, with

| equation | a₀ | a₁ | σ |
|---|---|---|---|
| scalar | c | 1+t | +1 |
| mixed at r | −i−c | i−t | −1 |

All displayed coefficients on this range can be calculated in the residue field. The term of degree 17 is from 3z₀²ρ⁵w with 3/ρ¹² reducing to −1. The change from −ζ to a is invisible to this precision. The mixed cubic Taylor terms have depth at least 21. In particular both a₀ are nonzero.

Set v=ρ⁷(A+Bρ+Dρ²+Eρ³+…). The equation for A is A²=a₀ and has a simple root, so this is an actual solution by applying Hensel to the scaled equation. The next coefficients satisfy

    2AB=σ w³,      2AD=a₁−B²,      2AE=−σ w−2BD.

Choose any B by varying w. Elimination gives

    E = R(a₀,a₁; B)
      = −(B/a₀)^(1/3) + (a₁/a₀) B − B³/a₀.               (1)

In these formulas all letters after A denote residue coefficients. Unramified lifts make sense through this precision, since 3 has ρ-depth twelve. We can arrange all square roots over an unramified extension of degree a power of two.

Take the difference from the point obtained with w=0 and form the norm under ρ↦−ρ. For a rational function of T used in the evaluations, the logarithmic derivative at the center is constant modulo π³ up to its residual value. Its quadratic terms in v have depth at least 14 in ρ. Consequently, modulo π⁶, the normed evaluation has graded coordinates given by the residual logarithmic derivative times

    2(B,E).

Indeed the terms of odd ρ-degree cancel, and the first even term has degree eight. The constant root and every choice of the square root of a₀ have disappeared from (1). Norms from extra unramified quadratic fields with B fixed therefore only multiply this row by a nonzero element of F₃. These norms of point differences are legitimate local Jacobian classes; the scalar case uses the elliptic group norm in the same way.

## 4. The finite linear calculation

On the scalar any nonzero residual derivative scales both coordinates equally in F₃. Write

    R_s(X)=R(c,1+t;X),     R_m(B)=R(−i−c,i−t;B).

The scalar graph is Y=R_s(X) modulo U₇. For the mixed evaluation the two residual logarithmic derivatives are i,−1: at r one has r(r−1)=1 and 2r−1=i in the residue field. Take the further unramified quadratic norm to H, allowing B=y+ix for any x,y∈k. The sums iB−i B̄=x and −B−B̄=y show that the two grade-four entries are x,y after removing common nonzero factors. The grade-five entries are the imaginary and real coordinates of R_m(y+ix), respectively. These statements exhaust the dimensions from §2.

Measure the grade-five deviations from the scalar condition in each coordinate. With the ordered bases 1,u,u² on k and **row** inputs (x,y), the map

    (x,y) ↦ (Im R_m(y+ix)−R_s(x), Re R_m(y+ix)−R_s(y))

has the following matrix over F₃:

    1 0 2   1 1 2
    1 2 0   1 0 2
    0 1 0   0 1 0
    2 1 1   2 2 1
    0 0 2   1 1 2
    0 0 0   0 0 0

The calculation uses (1), u³=u+1 and i²=−1. An exact check is in [critical_check.py](critical_check.py). The kernel is spanned by (0,0,0,0,0,1). With y=0 the kernel of the last three columns is generated by (2,1,1), whose first three outputs are (0,0,1). With x=0 the kernel of the first three columns is generated by (0,0,1), mapping to zero in both outputs.

It follows that E₀ contains U₇ plus one extra class μ of grade four with coefficient u²+u−1 and grade-five deviation u². The pure f₂ space contains U₇ plus one extra class in S. In particular Ξ⊂FD and therefore FD⊂Π by split self-duality. The image on f₂ modulo S is the span of the last three columns read as outputs; it has dimension two and excludes u². To obtain G_mid set these last three outputs to zero: the kernel has dimension four, of which one dimension maps to zero in the first three outputs. Thus the latter cover all k. The middle projection of this kernel has dimension three since the pure f₂ kernel has dimension one. It follows after restoring the high spaces that G_mid has dimension ten, with intersection with S exactly U₇. Finally T=E₀^⊥ by self-duality, finishing the proof.
