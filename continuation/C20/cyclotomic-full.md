# C20. Both movement characters active at the shortest cyclotomic gap

Retain the cyclic quartic hypotheses of cyclotomic-order.md and the arithmetic hypotheses of its §8. Let K=Q₃(ζ), λ=ζ−ζ², and assume the conjugate crossed gaps x,Z=1−y have λ-depth three and A=[x]=−[Z] is ramified. Put B=[1−x]=−[y], a nonzero unramified class. Thus A,B form a basis of W=⟨[ζ],B⟩ over F₃. **Require X(Q₃) nonempty.** This test on the cubic is a separate local input here.

Then X(Q) is nonempty under those arithmetic hypotheses, including the tame local criterion. There is no additional ordinary Schinzel hypothesis. We first show that local solubility supplies one of two possible coefficients. It is not necessary for this implication to determine which of the two. In particular this argument does not infer local solubility from the two first conditions alone.

## 1. First spaces at the shortest gap

Use g,u,e,i,j of cyclotomic-order.md with i=(e+u)/2 and j=(e−u)/2. All three of g,u,e have the same nonzero residual norm. Use the first-digit convention of scalarkummer:cochains, choosing the sign of the uniformizer accordingly. Thus up to a common change of the sign of the digit, the scalar digit is τ=−C, and in the threefold after removing the scalar the first motion is

    R₁ e = g b + u a,       R₁ g=e b,       R₁ u=e a,

where a,b denote the additive characters of A,B. Indeed the four edges x to 0, x to 1, y to 0, y to 1 have classes A,B,−B,−A. The negative Laplacian gives the displayed formula. Scale the mark to top ga−ub.

For an unramified extension H of K and the unit coefficients below the mixed first space is

    L_H=g S_{−C}(H) ⊕ i S_{C−A}(H) ⊕ j S_{C+A}(H).       (1)

All first entries are units by the two-pair valuation test of wild-short.md §1, hence all three pure last lines occur. For small parameters the coefficient rows follow from first-kernel torsion: the three relevant axes have scalar first digits −C, −C+A, −C−A modulo b. The possible discrepancies involving B are in the last line. For a unit parameter with both scalar factors units, use the internal disks and outer duplication as in cyclotomic-order.md §2. At a noncritical residue correct in depth at least three by a unit derivative, which costs at most the last line. At the critical residue −1 the leading error cancels. Indeed Z≡−x modulo terms of depth greater than three. In the first internal disk the external product at T=xt differs from one by −Z−2xt to that precision, zero at t≡−1. The other disk follows by conjugation about 1. In the outer product the relative error is −x/T+Z/(T−1), again zero at T≡−1. Parameters with a small factor have depth at least three there since the coefficient is a unit; these contribute only the last line and coefficient. Inversion handles poles. Thus (1) follows by dimension. This proof applies also after killing B by an unramified extension.

In particular take F/K unramified cubic. Then A restricts to ±[ζ], and B dies. Write N_F for the new last line. On F one has the scalar intersection I_F=S_A(F)∩S_{−A}(F) of cyclotomic-order.md §5. It has first digits exactly the α with α³−α∈F₃, and second logarithmic digit zero. Indeed formula (7) there with coefficient digits ±1,0 gives precisely this set, with N_F the kernel. Consequently

* if a class in either S_A(F) or S_{−A}(F) has first digit fixed by Frobenius over K up to an F₃ translation, it belongs to I_F;
* a class on K restricting into I_F belongs to W, since valuation and the second logarithmic digit are preserved.

The normalized second digit Z₂ of R in row u and column g has dZ₂=−a∪b. It restricts to a character on F. That character has negative cube sign for the local involution: it is an even power of λ on two axes with the same sign. In particular its valuation and second logarithmic digit vanish. Use a signed orthogonal lift of the basis as in cyclotomic-order.md §3, taking an involution above the local sign on the finite quotient, fixing the unramified cubic of Q₃. The Frobenius change of Z₂|_F is a multiple of a|_F by its differential. Hence

    Z₂|_F ∈ I_F.                                             (2)

The restricted lines act through a|_F and Z₂|_F. This follows from the compressed plane action of multisection.md §4: the alternating part of the normalized second digit determines the center, and with b=0 its u,g entry determines that alternating part. The marked middle δ has dδ=a∪b−b∪a, and differs from ab+Z₂ by a linear combination of a,b. Indeed the normalized u,g entry is read by the plane action of the lines, so this difference is a character through the H₃ image, whose abelianization consists of the two movements. Thus δ|_F differs from Z₂|_F by a multiple of a|_F. On F the marked g bottom is likewise a character through a|_F,Z₂|_F, in particular a unit class.

## 2. Restricting the possible coefficients

A local point supplies an actual comparison on a quadratic étale direction over Q₃ by basejoint.tex. After adjoining K it is over H=K or K(I), with the coefficient descending to the direction field as in cyclotomic-order.md §2. Both A,B belong to the scalar first space, so C must be a unit since B detects valuation. The mixed projection also requires A∈S_{−C}(H). Thus the complete candidate table of that section holds by (1). We exclude 0 and ±Aᵢ there by the same nonzero two-letter valuation, recalling the changes needed at depth three with active b.

The g second of a mixed lift above ga−ub differs from the scalar second above a by a character, since the first mixed middle is zero. Its valuation is independent of the lift, as all first entries are units. On H at C=0 or ±Aᵢ work on the subgroup killing W and C, taking classes modulo depth two as in ramified-order.md §4. The elementary extension has ramification degree at most nine and last upper break two. The same break argument detects valuation for both degrees three and nine. The uB part can be made from the two internal small-root differences with ordinates of depths one and three. The effective coefficient in each disk has class in ⟨W,C⟩, and the external factors at the small parameter can be replaced by their values at the center since the relative error has depth at least six. All individual factors are killed on the test subgroup. External ordered terms have V argument or inverse argument of depth at least one, or use reversal on differences. The two internal terms sum to zero. Thus these lifts give no g valuation. The same bounds apply to any last-line corrections including the outer infinity shift.

For the g[ζ] input at C=0 use duplication at −ζ,−ζ². At C=±Aᵢ use T of class [ζ] with coefficient −C as in ramified-order.md §§4–5. The noncritical corrections of depth three affect the V terms only in depth two, and the critical residues are allowed by §1. For any required g coefficient correction the divided g first-kernel point has extra first e component in the last line, correctable as above. Its second g valuation contributes nothing: the scalar second is a combination of [ζ] and a square cochain in C, and the normalized g,g second is the pointwise square of b up to scaling by unitarity. Thus precisely the same nonzero discrepancy valuation as for cyclotomic-order.md §2 results. Concretely the outer second doubles the reference scalar second at C=0. At ±Aᵢ the difference is the negative reference second by the product identity of ramified-order.md (4). Both valuations are nonzero. This excludes all three coefficient possibilities.

We are now over K with C ramified in W. Replacing the comparison by its local conjugate if needed, use

    C=A+t B,       t∈F₃.

The next test excludes t=0.

## 3. A necessary nonzero shift

Work over F. The normalized g first row and column vanish there. Put

    q₀=1+λ²a₀+λ³b₀,        Rg=g+λ²Z+λ³Ψ

to this precision. The g component of Z is zero by unitarity. We need only the valuation assertion

    v(Ψ_g)=v(b₀)≠0 mod 3.                                  (3)

Indeed the first Kummer of the reference g/λ² is a₀g+Z, and the second g entry is b₀+Ψ_g. By (1) at C=0 the other first entries are in the respective internal scalar spaces. Any internal first has a mixed lift with zero second g valuation. Here is one uniform valuation check. Kill the cube roots of every unit class of F. If this extension has ramification degree e, its last upper break is two. A nonunit class has break at least 2+e on restriction, whereas a class one to λ-depth two on the extension has break at most e. Therefore all ordered V terms with argument or inverse of depth at least one can be discarded for this test. At internal parameters the only potentially contributing terms are the two internal terms, with sum zero on differences; all individual factors are units modulo cubes by the first-space construction. For the outer [ζ] lift the same duplication as in §2 gives twice the scalar second valuation on a₀, namely twice that of b₀. The scalar valuation was proved in ramified-order.md §4 and is preserved by unramified restriction. This proves (3). The internal valuation assertion also works for the mixed condition at C=A over F, by the identical disk argument.

Given an actual comparison on K, restrict to F and add the two g/λ torsion triples. Their common first is −a g on F. Divide the resulting triples by λ there. Their first g entries agree, because the actual comparison agrees on g through two letters and the torsion pair has zero second g discrepancy. Put Y for this common first g entry. It belongs to I_F. The second g difference of the divided triples is tested against N_F by Ω_A(Y,N_F) in cyclotomic-order.md (3); the additional mixed inner first rows have no second g valuation by the preceding paragraph. The form is alternating and kills the line of A by the torsion comparison on F.

If t=0, already on K the scalar g first after adding torsion was zero. Thus Y descends from K, and its membership in I_F implies Y∈⟨A|_F,N_F⟩ by §1. Hence Ω_A(Y,N_F)=0. On the other hand the marked g bottom over F has valuation zero, and adding the torsion triples introduces exactly the nonzero valuation of Ψ_g by (3). This is a contradiction. We have proved

    C=A+t B,                 t=±1.                           (4)

For completeness, among these two normalized choices **at most one** can work. When t≠0 the scalar g first after adding torsion is −t b. The second cochain before restriction thus has differential t τ∪b. Exactly as in cyclotomic-order.md §§5,7, Y modulo ⟨A|_F,N_F⟩ is t times a fixed nonzero element. The form Ω_A on I_F has rank two by the next-unramified-cubic argument there, which uses only (1) over F and its unramified cubic extension, the torsion pair and the scalar first space. Thus the valuation change is t times a fixed nonzero constant, and (3) selects one t. We make no converse assertion from this valuation check alone.

## 4. The symmetric trial

At a site K using (4) the scalar first space is W and (1) reads

    gW ⊕ i S_{tB} ⊕ j W.

The two different lines outside ⟨B⟩ of S_{tB} and W span all units together with B, as checked in cyclotomic-order.md §2. Therefore E₀=⟨B⟩, G=W, T=units, Π=gW⊕u(units), Ξ=gW⊕u⟨B⟩. The matrix cost modulo E₀ is the diagonal form on u. In particular τ is not pure. The two orientations at three give both perpendicular costs, leaving the symmetric line diag(1,−1) in the original axes. In the present axes it interchanges g and u.

The top of this symmetric trial is ga+ub. Subtract the actual marked trial of top ga−ub. The needed additional first is 2ub. The needed second middle has differential −2a∪b, and equals 2Z₂ up to a character in ⟨a,b⟩. Indeed the symmetric square primitive is ab in the sign convention where the middle action is rᵗ, while δ=ab+Z₂ up to such a character, and −1=2 modulo three. The common scalar second to use on u is an actual lift above 2b. We show more generally that the following trial is possible with scalar-dual plane corrections:

    first ub,       second middle Z₂,      scalar second Y_u above b.

Take any actual mixed lift above ub, available by (1), and an actual scalar lift above b on u, zero on g. Form the three second discrepancies with these desired entries. They are characters over K by the stated differentials. Use the g,i,j components, so the target i,j entries are Z₂+Y_u and Z₂−Y_u. On F both first vectors vanish. Thus the restrictions of the mixed second entries belong respectively to S_{−A},S₀,S_{−A}, and Y_u restricts into S_A. The g second is already a character on K, so by the first-digit test of §1 it belongs to W. The j second on F has first digit changing by an F₃ translation under Frobenius, since the first vector on K is a fixed multiple of b and the first action is generated by a,b. This follows by expanding the cocycle at fγf⁻¹ as in cyclotomic-order.md §5. The same holds for Y_u. Thus by (2) and §1 their j discrepancy with Z₂−Y_u lies in W over K. The i discrepancy is at least a unit, since every term restricts to a unit on F.

Consequently the mixed g discrepancy can be removed by a mixed first change, and the i,j discrepancies can be removed by mixed first changes and a scalar-dual u change. In detail use a u change from W to put the i discrepancy into S_{tB}; it changes the j discrepancy only by W. This suffices by the two internal columns in (1). The additional ⟨a,b⟩ middle above is possible by the same argument, since adding a W term leaves all three tests unchanged. This proves the local symmetric comparison of C23/nu.md (9). It does not require the actual third letters of the comparison at K to be changed.

## 5. Old invariant sums

The old sums at K vanish individually. We include this check because the movement now has rank two. The local expressions are those of middlestart:Brauer for the two scalar characters and their actual second lifts. Their invariant is bilinear and alternating, using the canonical square primitives. Indeed the diagonal is zero by the two-letter scalar Kummer self-pairing, and a character ambiguity from line-group primitives lies in W, annihilated by τ∈W. The two movements span W, and τ is nonzero in W. It therefore suffices to test the row τ. Use its scalar divided torsion point. Its second is the sum of a₀ and the pointwise square of τ up to the common unit normalization. The class a₀ spans [ζ]. Under local conjugation all of a₀,a,b,τ are invariant as additive characters, since their cube signs are negative. The line-group cup primitive can be taken invariant as an additive cochain as well. In fact the line image over Q₃ lies in H₃ since χ=κ locally, the graded signs are trivial and the kernel acts through the unipotent group. Choose the lift of conjugation with trivial line component. Thus the entire closed expression is fixed in additive coefficients. The local degree-two invariant changes sign on identifying those coefficients with μ₃. It must be zero, as asserted.

## 6. The field of the local lines

Let D/Q₃ be the splitting field of the local lines. It is Galois of degree 27 with ramification degree nine and residue degree three. Indeed the two independent movements give the full H₃ already over K, and §5 puts the action over Q₃ in the same group. The unramified character b is present, and the cyclic unramified quotient has order at most three by the exponent of H₃. The field H=DK thus has residue size 27, integral valuation v_H(λ)=9, and the involution over D negates λ. The line action is trivial here, so zero comparisons work for arbitrary coefficients and contribute zero to the old sums.

Use two copies of D. On the first take coefficient one. On the second take a uniformizer c of D, with v_H(c)=2. On both copies we need the following identity over H:

    L_H = g S_{−C}(H) ⊕ i S_C(H) ⊕ j S_C(H),               (5)

where all label differences are now cubes. For coefficient one use the proof of ramified-order.md §6 with λ-depth three. It applies verbatim at this larger ramification: first readings are units and all pure last lines occur, noncritical parameters can be corrected in depth three, critical parameters already have cube errors by the cancellation of §1, and small factors of depth ≥3 cost at most the last line. To recall the remaining step, for t of depth 0<d<3 solve

    h₀(h₀−x/t)(th₀−1)(th₀−y)=(t−1)²

near h₀=1 with unit derivative. This gives T=th₀ with T−t of depth at least three. The external product agrees with (t−1)² modulo the last line; the internal one follows from the equation. Both internal columns are obtained directly on the pair disks.

For the nonunit coefficient use a uniformizer π_H of H negated by the involution, for instance λ/c⁴. The scalar S_C is generated by the valuation direction and the full residue dimensions at integral grades

    1,4,7,10,13,16,19,22,25.

Indeed small solutions of c t(t−1)=z³ with v_H(z)=1 through 9 give the indicated leading grades in [1−t]. The grades are prime to three below 27, so these are independent, and adding the coefficient gives dimension 28 as required. For the inverse coefficient use c⁻¹π_H³ as representative. The grades are now

    2,5,8,11,14,17,20,23,26.

The internal small parameters all have positive λ-depth so the external factors at T=xt or in the other disk agree modulo cubes with their values at the center. Together with first torsion, since r=0 on H, this supplies both internal columns of (5). These force all internal projections by orthogonality.

For the outer projection take t of the inverse equation at any of the listed small-factor depths d<3. Use the displayed equation for h₀ again. In this case one needs the exact class, not just equality modulo the last line. Expanding at h₀=1 shows

    T−t = x/2  modulo terms of λ-depth >3.

Indeed the leading perturbation is −x/t and the derivative has residue two, while the corrections of order higher than 3−d give higher depth after multiplication by t. Thus (T−1)(T−y)/(t−1)² differs from one in depth greater than three since 2(T−t)+Z agrees with x+Z to that precision. The complementary product is then forced by the equation. The resulting g projection gives the duplicated first input exactly. This proves (5) also for the nonunit coefficient.

In the sign projections as in nonsplit-cube.md §3 the scalar and plane select negative cube classes and the middle positive. On the first copy of D put l=dim S₀(H)^−. The first dimensions are l and 28+l. On the second write X=S_C(H)^−, Y=S_{−C}(H)^−. The involution acts by (−1)^k on grade k. Thus X,Y have dimensions 15 and 12 and are disjoint by the leading grades, and S_C(H)^+ has dimension 13. The first dimensions are 15 and 40. In particular

    D_v=X,       Π=Ξ=uX ⊕ gY,       E₀=G=T=S_C(H)^+.

On both copies the invariant first-kernel dimensions are 1 and 2 because ν=1 and χ remains nontrivial.

## 7. Global schedule and conclusion

Take working degree 64 over k₁, totally imaginary with the disjointness, tame, class-group and arbitrarily many private-place prescriptions of two-sign-criterion.md §4. At one place above three take both D copies and five K summands; at the other take 32 K summands. Use (4) on K with its actual comparison in the respective orientation. These choices give the baseline

    (0,−1)+(l−1,l+26)+(14,38)−(27,81)=(l−14,l−18).

Put h₀=max(0,13−l), and take 3+h₀ good + primes and l−13+h₀ good − primes of two-sign-criterion.md §4. Then

    d_E=2,         d_P=4+2h₀.

All signs and movement hypotheses of the two-sign method are retained by the disjointness provision. The common scalar approximation uses the old tests of §5, the triviality at both D factors and the standard tame choices.

Use cyclotomic-order.md §9 with these changes. The exceptional second D has fifteen missing and twelve extra directions, so for e₀=dim E₀, g₀=dim G/E₀, p=dim(Π+D²)/D², m₀=dim V, now using D for the scalar first-condition sum,

    dim L=e₀+2 dim D+p−15,        dim T=e₀+g₀+p−12.

Tilt the complement to X by a fixed injection Y→X at this site. This kills all gY occurrences in the intersection of Π with the two copies of Hν, since the movement restrictions there vanish. The three independent linear forms on X killing the image give the pure g rows in A_P by extending them by zero on the original complement. The α coordinate parallel to u, β parallel to g make J e_β span u there, as required by middleaxis:ordered. All other sites satisfy the two plane inclusions. Take b₀=d_P+3 fresh pure B₀ directions and four private additive μ_i as in that note. Then Hχ has dimension

    g₀+b₀+m₀−(e₀+g₀+p−12)−4 = m₀−e₀−p+d_P+11

as required. The two costs are nonzero and perpendicular, and only the one symmetric generator remains. Thus B_P has dimension 4+b₀ and A_P has dimension seven, comprising the three pure g rows and four μ_i. Pair the 3 by 4 opposite block by [I₃ 0], set the μ block to zero and impose a nonsingular alternating block on the d_P+4 complementary middle rows. The remaining μ_i is the single secondary and fourth test. Every other third test has the scalar-dual partner by the annihilation of G proved in cyclotomic-order.md §9. The symmetric correction at K is precisely §4 above. The d_S and fourth equations follow by the local argument of two-sign-criterion.md §6 since all active wild sites are split in χ. At D the movement vanishes.

The primary, secondary, fourth and norm-prime arguments of cyclotomic-order.md §9 and C23/nu.md §§1–9 apply with these dimensions; in particular S e_β≠0. The final single scalar comparison and inversion give the conditional rational point. No statement about the availability of a local point for every choice of the parameters is needed.

## 8. Test parameters

At w=1/4 in cyclotomic-unramified.md §8 use b₀=59013,65124,8379. The first-grade depth is one in δ−1 there, so all three have the full local movement of this note. They pass the same real, tame and 97 tests by the log there. The separate X(Q₃) test remains to be performed before any positive conclusion about those three examples.
