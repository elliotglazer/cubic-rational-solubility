# C20. A nonzero unramified gap is obstructed for the cyclotomic ordering

Use the global family and signs of cyclotomic-order.md. Suppose K=Q₃(ζ), x and Z=1−y are conjugate in K, of equal λ-depth n≥3. Assume A=[x]=−[Z] is unramified, possibly zero. The conclusions are

    X(Q₃) ≠ ∅    if and only if    A=0.                        (1)

The local test is unconditional. For A=0 and n≥6 the result and global implication were already given in nonsplit-cube.md. For A=0 and n=3 there is a comparison on the scalar coefficient 4 giving the same conditional conclusion, including without any extra ordinary Schinzel assumption. This is a case with nonzero unramified movement.

## 1. Movement and the marked direction

Write N for a generator of the unramified line in the cube classes of K. Put B=[1−x]=−[y]. It is zero for n≥6 and generates the last line at n=3. The gap valuation n is divisible by three. In the g,i,j,e,u coordinates of cyclotomic-order.md the movement is proportional to

    u A+g B,

since the two oriented movement characters in the original plane coordinates are, up to simultaneous sign, p=A+B and −q=−A+B. The mark has top in the perpendicular direction. If (A,B)≠(0,0), normalize its top to wN where w is a nonzero vector perpendicular to the displayed movement. In particular

    the g component of w is nonzero exactly when A≠0.

The plane metric is a common multiple of the identity on g,u and is anisotropic. All directions w used here have nonzero norm.

The lines become constant over F/K unramified cubic. Indeed every edge becomes a cube there. For n≥6 the central test in wild-short.md gives at most an unramified center. When n=3 put α³=x/y and γ³=Z/(1−x) over F. Their depth-one residues after dividing by λ are opposite since x+Z∈Q₃. The product V(α)V(γ)V(αγ) is therefore one to depth at least three, again giving only an unramified center. Thus the line action over K itself is unramified. Since it has exponent three it dies over F. After changing by a constant-top coboundary the marked middle can be taken zero. The bottom is then unramified on the named subgroup, and the w component is a character. The latter follows as in cyclotomic-order.md §1 since w annihilates movement.

## 2. A valuation calculation over F

At the reference coefficient 1 on F the three first conditions on g,i,j are each S₀(F), the first image of the scalar curve t(t−1)=z³. Every second letter is a character since scalar and label digits vanish. For a first input (X_g,X_i,X_j) in these coordinates the valuation of its second entries, modulo three, is

    (2 V₀(X_g), V₀(X_i), V₀(X_j)),                            (2)

where V₀ means the valuation of the second scalar character over the indicated first class in the same deck normalization. Both assertions include n=3. Although a full second letter depends on its lifting, (2) does not, since all first classes are units on each side by wild-short.md §1.

We give details of the bounds because at λ-depth three replacing duplicates by identical labels is not a cube perturbation for every input. The first space S₀(F) has dimension four. It contains [ζ] by t=−ζ, and the last line N_F by small roots at ordinate depths one and three. The other two dimensions are supplied by noncritical unit residues. Indeed the Teichmüller calculation of cyclotomic-order.md (7) at zero coefficient digits gives first digit zero and second digit (d−d^{1/3})/2, where d=(r−1)/(2r−1) for residues r other than 0,1,−1. These span the two-dimensional trace kernel. Take as test field

    M=F(∛S₀(F)).

This denotes adjoining cube roots of representatives of a basis. Its ramification degree over F is 27 and its last upper break is two: the nontrivial ramified generators have grades one and two, with breaks two and one. A character of F of valuation nonzero modulo three has break three. On restriction to M its break is at least 2+27=29 by the upper-to-lower numbering calculation of deep-pair.md §5. A class on M represented by a unit one in λ-depth two has break at most 3·27−2·27=27. Hence the latter classes can be ignored on G_M for comparing valuations, even on differences of cochains.

The unramified columns gN_F,iN_F,jN_F occur by self-duality and the all-unit first condition. They have lifts with all second readings zero in this valuation test. Use the infinity and internal small roots of ramified-order.md §5, with the leading residue chosen for a nonzero final trace. The same proof applies as the gaps have depth at least three. All individual factor classes belong to S₀(F). Internal arguments starting at the small root have depth at least one, and the other orientation of the pair follows from reversal on differences. The infinity arguments have inverse depth at least one.

For the other generators, take the scalar parameter in each of the two internal disks separately and in the outer duplicated equation. Any noncritical parameter is corrected in depth at least three by the unit derivative. At t=−ζ all correction terms at depth three have residues in F₃, hence have trace zero in the residue field of F; the original product is already a cube there. Thus the respective pure first readings are obtained up to the already available unramified columns. To isolate the internal scalar reading use a reference arbitrarily near one in the same disk, and for the outer reading take a reference near infinity. This exhausts the first dimensions.

On G_M the individual factors and all edges are killed. The only second terms are those of V(ξ) in scalarkummer:cochains. A depth-three correction before the cube root permits roots agreeing relatively to depth at least one, by the cube expansion or by factoring their difference. For units reducing away from one this leaves V unchanged modulo the depth-two classes. All external ordered terms of the internal disks have depth or inverse depth at least one, or are handled by reversing the order on differences. Thus each internal second reproduces its scalar reading on that axis alone. For the outer lift the two internal V terms may be replaced by their constants at infinity, while each cross pair duplicates the corresponding scalar term. Hence the second reading on g is twice its scalar one with no valuation contribution on the other axes. This proves (2) by linearity. It is also valid after changing to adapted Tate coordinates, since additions of first letters are units.

## 3. The obstruction when A≠0

As in cyclotomic-order.md §3 write q₀=1+λ²a₀+λ³b modulo λ⁴, with a₀ spanning [ζ] and v(b)≠0 modulo three. For the scalar-normalized mixed action R put

    Rw=w+λ²Z₂+λ³Ψ mod λ⁴.

The first row and column on w vanish, Z₂ is additive, and its w component is zero by unitarity. Its plane component is unramified: on the subgroup killing the lines, the compressed second digit on the plane vanishes by the graph action. Indeed on the lattice of multisection.md §2 its contribution to the bottom from an input plane is the normalized second digit multiplied by the invertible gluing, with scalar part removed. The first digit vanishes on this subgroup. Hence over F the first mixed Kummer of w/λ² is

    a₀ w + e (Z₂)_e.

Its second w component is b+Ψ_w. Use (2) and write w=c_g g+c_u u. Since the two internal scalar maps in (2) are identical, the e term cancels when projecting on u. The first class a₀ has scalar second b by division of 1/λ². It follows that

    v(Ψ_w) = c_g²/(c_g²+c_u²) · v(b)    mod 3.               (3)

This is nonzero for A≠0, and restriction to F has not changed valuation. The coordinate Ψ_w is additive already over K by the vanishing first row and column. A change of lifts in writing (2) has no valuation effect.

If X(Q₃) had a point, one tangent direction would give a comparison over H=K or its unramified quadratic extension, as in cyclotomic-order.md §2. The scalar space for its coefficient C contains N by the mark. Therefore all its entries, including τ proportional to C, are units by scalar isotropy. Take the marked representative with second middle zero, adjusting the division representative by a coboundary. Compare its two triples by λ³ isotropy against the mixed and scalar w/λ torsion triples. The same subtraction as in cyclotomic-order.md (6) gives

    inv_H(N∪Ψ_w)+inv_H(D_w∪τ)=0,

where D_w is the mixed minus scalar third discrepancy in the w coordinate. In this computation the torsion second middle (Z₂)_e need not be known: it is paired against zero. The remaining transverse second of the input is scalar first above zero, hence a unit. Its product with the transverse part of Z₂ is zero since that part is unramified. Finally D_w is unramified by the graph marking of §1. This leaves only inv_H(N∪Ψ_w), nonzero by (3). This contradiction proves the negative assertion of (1).

## 4. Pure internal top at n=3 and A=0

Here movement is on g and the marked top can be scaled to uN. The coefficient 4 is chosen for both factors. Denote its class by C and put

    W₂(B)={unit classes one to depth at least two over B}

for B=K or F. The scalar first spaces S_C(B) and S_{−C}(B) both equal W₂(B). For K the coefficient and N already supply both dimensions. For F no critical unit with a nonzero first digit occurs: the scalar critical residue equation t²=1+c₂ for coefficient 1+λ²c₂ has right side zero or a nonsquare in the odd residue extension. Noncritical residues have zero first digit by the derivative, and small factors give the coefficient and last line. Dimensions give equality. Alternatively use C29/border.md §6.2.

The mixed first over K is three copies of W₂(K). Every first entry is a unit by the two-pair valuation argument of wild-short.md §1. Consequently all three pure N columns occur by isotropy. Dividing the first-kernel points on the three axes supplies the remaining C columns, since every other first-digit term has class in ⟨N⟩. Over F the mixed first is three copies of W₂(F). The proof of §2 works at this coefficient with the following changes. For the scalar coefficient 4 the parameters lifting noncritical unit residues have second digits d^{1/3}, since the first digit is zero and c₂=−1 in (7). For the inverse coefficient the corresponding map is d+d^{1/3} up to the nonzero normalization, invertible on the odd residue extension. Thus all first directions apart from N_F are obtained by such parameters. In the outer duplication use the inverse scalar coefficient, and in the internal disks use 4. All edges are cubes over F, and the noncritical derivative and the already available N_F columns give the assertion.

For the actual comparison over K use paper/scalarkummer.tex, Lemma scalarkummer:twin (1), on the two internal directions i,j to obtain uN with the same scalar second on u and no other second terms on

    I′=G_{K^nr(∛4)}.

Indeed all finite differences are unramified classes, the Picard and scalar coefficients coincide and are units, and the direction u is the difference of the two internal vectors. We only need equality on I′. In adapted coordinates the comparison is unchanged on this subgroup since the first letters vanish there. Use zero on the other scalar axis. The second discrepancies are characters because the mixed first input is perpendicular to movement. Thus they lie in ⟨C,N⟩=W₂(K). Use λ times mixed first Kummers in the three available columns to set the mixed middle to zero and match the planes. The common g second remains zero as chosen on the scalar pair. When restricted to F the mixed and scalar triples divide by λ to two-letter Kummers with common first uY, Y∈W₂(F), and no other first entries.

## 5. The last correction

For such a pair over F both second plane differences belong to W₂(F). To prove this, put M=F(∛W₂(F)). Its ramification degree is 27 with last upper break one, since W₂ has the three full grade-two dimensions and N_F. Every character outside W₂(F) has break at least two, hence restricts to one of break at least 1+27=28. But a unit of λ-depth two on M has break at most 27. This again permits calculations on G_M modulo units of λ-depth two.

Every internal first Y on F is realized by the noncritical scalar lifts and last-line differences of §4. The internal comparison with coefficient 4 then has matching second modulo depth two in the stated convention. Indeed all individual factors are killed on G_M, a correction of depth three changes regular V terms only in depth at least two, and the external ordered terms contribute nothing modulo depth two exactly as in §2. The N_F corrections have zero contribution in this convention by the small root calculation. Thus both internal axes give their respective scalar second entries, and no contribution on g. The actual differences are characters, and the first Kummer ambiguity on F is W₂ on each axis. This proves the claim for arbitrary lifts above uY.

Now subtract the graph Kummer from the marking over K after the lower match in §4. The remaining bottom consists of two characters. On F the marking is zero and the bottom is the second plane difference just proved to be in W₂(F), up to the invertible gluing. Restriction preserves valuation and the first unit digit. Thus both characters belong to W₂(K), supplied by the embedded scalar Kummers. This proves an actual comparison at 4 over K, and hence (1) and the comparison over Q₃ by sign descent.

## 6. The symmetric trial on the other plane axis

For the global comparison at n=3, A=0 one also needs the two-letter comparison on gN, even though the actual local marking has top uN. On g the movement does not vanish, and its second middle primitive is required. We verify the trial of two-sign-criterion.md §6, or C23/nu.md (9).

Use the mixed lift above gN supplied by scalarkummer:twin (2) at the same coefficient 4, and an arbitrary scalar lift above gN. The mixed second is supported on g over I′. Thus its u component and the difference of its e component from the pointwise unramified square primitive are characters vanishing on I′. Both lie in W₂(K) and can be corrected by λ times first Kummers. Now the e second is that square primitive and the u second zero. The remaining g discrepancy D is a character since the first action on the plane is scalar and the first e entry vanishes.

Pair the two lifts against themselves by the two-letter Weil formula and subtract. The extra normalized action on g goes to e, orthogonal to the first input. This gives inv(D∪N)=0. Next use the two torsion lifts of g/λ as the test pair. Their first vectors are gτ+e kN and gτ respectively for a fixed k, and their second g difference is unramified as a cochain. Indeed the g,g digit of the normalized R at order two is fixed by unitarity to be a multiple of the pointwise square of the first e,g digit, which is itself unramified. The remaining extra terms of the Weil subtraction involve the square primitive, the first e input kN and the first normalized action connecting e with g. Thus every extra term is unramified; in particular the scalar action on the extra e input has no pairing against g. The difference after removing D∪τ is a two-cocycle and has zero invariant since it factors through the unramified quotient. We have inv(D∪τ)=0. Together these give D∈⟨N,C⟩=W₂(K), so we can make the g seconds equal as well.

For any matrix row Sr the local top is a linear combination of uN and gN. The preceding two constructions give the required middle primitive Δ_S=−rᵗSr/2 by linearity, with scalar-dual plane corrections if the prescribed scalar second differs from the lifts used here. At the sign descent to Q₃ use averaging of the matching coset. This works without any restriction on the symmetric row. The remaining local equations for d_S and the fourth test follow by two-sign-criterion.md §6: at K adjust d_S against the nonzero Jr, and at Q₃ the trivial-coefficient group in degree two is zero. All old sum contributions vanish by the cyclic calculation of middlestart:unram.

## 7. Index, first graph and terminal controls

Keep the arithmetic hypotheses of cyclotomic-order.md §8. Use exactly the local fields of nonsplit-cube.md §3 with κ=χ. Thus one Q₃, one unramified cubic D₃ and six K over the first place, eight K over the other, in working degree sixteen. At D₃ the line action over the sign cover F is trivial. Use the same zero trial and coefficient 3 as in that note. The edges are cubes on F. The D₃ first dimensions are 3,4 and the only missing plane is the g axis, of dimension three. Use coefficient 4 and the actual comparisons above on the other wild factors. At K the local first conditions are three copies of W₂. At Q₃ the scalar and mixed plane select the negative cube classes in W₂, hence ⟨N⟩, and the middle selects ⟨C⟩. The first dimensions are 1,3 at Q₃. The first kernel invariant dimensions are 1,2 at both Q₃ and D₃.

After split cancellations and inclusion of the archimedean and global kernel terms the baseline is

    (0,−1)+(0,1)+(2,2)−(2,6)=(0,−4).

Add three good + primes and one good − prime in the terminology of two-sign-criterion.md §4. This gives (d_E,d_P)=(2,4). The direct and private provisions of cube-pair.md §2 remain available.

For clarity the first graph of cube-pair.md §3 now takes j=0 or 2 according as there is no noncentral tame inertia or some such inertia, n₀=3−j and **b=9−j** pure B₀ coordinates. The wild sites impose no matrix costs. Choose 3+n₀ private additive μ_i and the same three pure opposite plane rows (0,g γ_a) on D₃. The dimension of Hχ is

    g₀+b+m₀−(e₀+g₀+p)−(3+n₀) = m₀−e₀−p+3

in the notation there, as required by d_P=4 and the three missing inputs. When j=0 include τ in B₀, otherwise include it in the lift of the matrix costs. The dimensions of B_P,A_P are 4+b and b=6+n₀. The complementary middle block has size j+b−1=8. Thus the opposite primary block, private secondary and fourth controls and single terminal norm-prime of cube-pair.md §§4–5 apply with that complementary block enlarged to eight. The ordered α axis at D₃ is the one allowing J e_β along the available u direction. The only new local symmetric trials needed there or in these controls are precisely §6 at K and Q₃. The conclusion is X(Q) nonempty with the stated arithmetic hypotheses.

## 8. Examples

Take w=1/4, R²=85, z=R/4 and

    s=(6+R)/7 · (b₀+R)/(b₀−R).

The local k of nonsplit-cube.md §4 is one, and d/3≡1 mod 3 for s≡−1 at R≡1 mod 3, so the ordering is cyclotomic with n=3. At b₀=43881 one has s≡8 mod 729, so ℓ=3 and δ−1 has depth three in the notation there. This gives A≠0 unramified, hence no point at three. At b₀=50865 one has s≡26 mod 729, so ℓ=4, δ−1 has depth five, and A=0 gives the conditional rational point by §7. Both have positive s at the positive real root. At the tame candidate 7 take R≡1. The first factor of s equals 7/(R−6), so s reduces to zero there and the adverse collision is absent. The same 97 certificate as in crossed.md applies. These checks are in [cyclotomic_unramified_check.txt](cyclotomic_unramified_check.txt). A deeper obstructed example at n=15 is t₀=3 of cyclotomic-order.md §10, where δ−1 again has depth three.
