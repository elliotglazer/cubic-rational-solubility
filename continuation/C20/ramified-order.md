# C20. The other ramified quadratic ordering and a two-letter adjustment

This treats the ramified quadratic ordering **distinct** from Q₃(ζ), with nonzero crossed movement. The key local step is a nonsingular alternating form on four shared first rows. It corrects all residual bottom readings at once. We use the coefficient c of the nonzero gap class over the ordering, including when the gap has λ-depth only three. The global result uses the same manuscript normprimes:product, three-primary finiteness and proposed [C23/nu.md](../C23/nu.md) inputs as [two-sign-criterion.md](two-sign-criterion.md). There is no additional Schinzel assumption.

## 1. Scope and field

Use the cyclic quartic hypotheses of nonsplit-cube.md §1 and the tame solubility criterion there. At one split place of k₁ above three suppose

    L=Q₃(√3),       x, Z=1−y conjugate over Q₃ in L,
    v(x)=v(Z)=n≥3,     [x]=−[Z]≠0,

where K=Q₃(ζ), λ=ζ−ζ², v(λ)=1. Then X(Q₃) is nonempty. Under the stated global hypotheses X(Q) is nonempty.

Write H=K(I), I²=−1, s for the involution negating λ,I, σ for the one negating only λ, and N for the unramified cubic line or a generator. The two sign characters χ,κ over Q₃ detect λ, √3 respectively. Thus s fixes L, and ν=χκ equals χ on L. The κ eigenspace of the H cube classes has dimension one, of grade one with coefficient in I·F₃. This follows by decomposing the valuation, grades one and two, and the last line N, of character χ. Consequently n is divisible by three and A=[x] is a generator of that κ line. Interchanging the choices of I if necessary its first coefficient is I. Since 1−x and 1−Z are cubes (the depth-three residues at n=3 are trace zero), all other differences are cubes apart from the two gaps. Here trace zero at n=3 follows because x/λ³,Z/λ³ are negated by s on residues.

Let V denote all cube classes of H and put

    S=V^{σ=−1}=⟨A,[ζ],N⟩,      W=⟨[ζ],N⟩=S^{s=−1}.

In particular S^{s=+1}=⟨A⟩. Write S_C for the first scalar condition for z³=c T(T−1), C=[c]. We use three basic identities:

    S_{0}=⟨[ζ],N,[1+3I]⟩,      S_A=S_{−A}=S,       S₀∩S=W.     (1)

For completeness, besides the proof of the first identity in wild-isolated.md §2, all three can be checked by the exact residue enumeration in [ramified_order_check.py](ramified_order_check.py), using checks/scalar-plane.py. Here is a short certificate. In the coordinate order of that script the classes A,[ζ],N are

    (0,0,1,2,0,0),        (0,2,0,2,0,0),        (0,0,0,0,0,1).

The six generators are valuation λ, 1+λ, 1+Iλ, 4, 1+3I, 1+3λ. The first of the three classes is represented by (1+Iλ)·4². For A and −A, besides the coefficient first row from branch torsion and N from the small root at z=λ, we can take

    T₊=4I+5Iλ,                T₋=5I+4Iλ

respectively. Each has class [ζ] and the product cT(T−1) is a cube. These tests use only reduction modulo nine: the unit kernel one modulo nine consists of cubes, and modulo nine the cubes are precisely the eight Teichmüller lifts times the three residues 1+3Iλj, j∈F₃. This follows by expanding the cube of 1+λy and using the trace-zero residue line. Thus each displayed triple gives three independent first classes, exhausting the dimension by the local square relation.

## 2. Mixed first conditions, including depth three

Use the branch vectors g,i,j,e,u of valuation-pair.md §1, with i on x,0 and j on y,1. The movement is proportional to uA and the mark has top proportional to gA. For the common coefficient C=A one has

    L_mix=g S ⊕ i S₀ ⊕ j S.                                 (2)

All first components are units by the two-gap valuation argument in wild-short.md §1, because the coefficient is a unit and both gap valuations are divisible by three. Local self-duality therefore gives the three pure N columns. In each internal disk use the integral parameters of the scalar curve with effective coefficient C−A=0 or C+A=−A. When n>3 the external factors have constant cube classes. At n=3 and a noncritical unit scalar parameter, use the unit derivative to adjust this parameter in depth at least three for the mixed product to be a cube. At the critical residue −1 for the coefficient-one disk the change in external factors is already a cube by the trace-zero condition, since the leading residues have only F₃ multipliers there. This also holds at residues 0 and 1. The evaluations on the remaining columns can differ only by N, which is already available. This gives the two pure internal columns by (1) and the branch limits.

For g, obtain A by the first-kernel point g/λ since g is perpendicular to movement. For [ζ] use T₋ of (1) in the outer region of the mixed equation with coefficient A. Its limiting equation duplicates the linear factors of the inverse scalar curve. The same unit derivative lifts a correction in depth three at n=3, and the g reading is a nonzero multiple of [ζ] modulo A,N. The other two readings are zero modulo N. Thus (2) follows by dimension. On L all first coordinates select s-positive cube classes, with no invariant first-kernel vectors. Here S₀^{s=+1}=0, so

    D_v=⟨A⟩,          L_v=g⟨A⟩ ⊕ j⟨A⟩.                       (3)

The projected plane is D_v², the pure plane is g⟨A⟩ and the pure middle is zero. The middle cost on Sr for a matrix S, in the notation of two-sign-criterion.md §5, is the diagonal evaluation uᵗSu.

## 3. An alternating form controlling the bottom

Write q_C for the scalar Tate action over H, q_C R for the mixed action, and B for the actual gluing, allowing its first phase. The normalized first digit R₁ kills g and maps the plane to the middle. We will use signed lifts of the branch coordinates over L as in crossed-central.md §5. One may work on a finite torsion quotient through every digit used here and lift the involution by taking the odd power of an element above it: the kernel acting over H on this quotient is a three-group. Averaging the basis gives the required semilinear coordinates.

Start with the two first-kernel points g/λ and Bg/λ. Their three-letter Kummers are

    P₃=(q_C R−1)g/λ,         E₃=(q_C−1)Bg/λ.

The first letters give the required top and its scalar image after one common nonzero scaling, since C=A. After matching the common scalar action the second discrepancy is the residual vector Z₂ from Rg=g+λ²Z₂ mod λ³. This is a character by the vanishing of R₁g. Its g projection is zero by unitarity as in crossed-central.md §5. Its remaining entries in cube classes lie in V^{s=−1}=W: over L the branch labels are fixed, the scalar factor q_C has been divided out, and the coefficient uses the even power λ². Equivalently average the comparison by s; all residual second discrepancies select the negative cube part. The marked middle δ is also a character since the top is perpendicular to movement. By the same sign projection it can be taken in W. Its additive sign is trivial and its cube sign negative. The matched first top is fixed by the signed projection. Thus λ times a mixed first Kummer of δe−Z₂ is available by (2). It supplies the marked second middle and matches the second planes.

The graph Kummer now has the desired top and middle by crossed-central.md §6. The residual bottom after subtraction and signed projection consists of two characters in V^{s=+1}; use the residual B to identify their coordinates with the named plane. Embedded scalar Kummers allow changes by ⟨A⟩ on each axis. We show that all four dimensions of

    (V^{s=+1}/⟨A⟩)²

are available by other actual Kummers with zero top and middle.

Use as input the four-dimensional space

    P₀=gW ⊕ uW.

For X∈P₀ choose a mixed two-letter Kummer with first vector X and zero first middle and a scalar pair with first B X. These exist by (1)–(2). Denote their second-plane difference in the common plane coordinates by Δ(X), taking mixed minus scalar. It is a character since the first plane action is scalar and the first middle is zero. The ambiguity is contained in the sum of the two first plane conditions, including the first-digit coboundaries. Pair it with Y∈P₀ by the Hilbert pairing in the plane metric:

    Ω(X,Y)=inv_H⟨Δ(X)∪Y⟩.

It is well defined since Y is pure mixed and scalar first. It is alternating. Indeed subtract the mixed and scalar two-letter Kummer isotropy relations, using the constant normalization taking the scalar metric to the common one by B. The terms due to the action of the first digit on a pure plane first vector cancel on that plane. The first middle is zero, so any off-axis term pairs trivially. The remaining two terms are exactly Ω(X,Y)+Ω(Y,X), because the Weil pairing is alternating and cup factors are interchanged in degree one. Equivalently one can use the two-letter determinant formula of middlestart:unram with the orthogonal sum of the plane metric. Choose the mixed lifts in an orthogonal integral basis and the scalar lifts in the corresponding B₀ coordinates with no first phase for this calculation. Restoring the phase adds a linear combination of first letters, whose pairing against W is zero since W⊂S, a Lagrangian.

The Hilbert pairing between V^{s=+1}/⟨A⟩ and W is perfect. In fact the full positive and negative subspaces are dual, and the positive line A already annihilates W by (1). Thus nondegeneracy of Ω supplies all four dimensions above. To see the actual change multiply the chosen pair of point Kummers by λ. The first entries are now zero and the second plane entries match, with zero middle. Formula (6) of crossed-central.md gives precisely −BΔ(X) as bottom up to the harmless phase. Averaging by s in these graph coordinates leaves unchanged the invariants against W. This argument does not assume that first lifts through the third letter are unique.

## 4. Valuation test for the alternating form

We prove nondegeneracy by pairing the two inputs on [ζ] against the two inputs on N. Pairing against N reads the valuation modulo three. For the analysis of the cochains put

    M=H(∛A,∛ζ,∛N),

where the notation means cube roots of representatives. The valuations of actual characters on H can be compared on G_M modulo classes represented by units one to λ-depth at least two. Indeed M/H has ramification degree nine and last upper break two, since the only ramified original characters in the defining span have grade one. A valuation class of H has break three, so after restriction to M it has break 2+9(3−2)=11 by the lower numbering calculation in deep-pair.md §5. A class represented to λ-depth two over M has break at most 27−18=9. This proves the valuation test. In what follows equalities on G_M are taken modulo these depth-two classes. A character tested by the argument may arise as a difference of two second entries which individually are only cochains on H.

For a section with all individual linear factors and edges killed on G_M, the ordered terms in the second letter become the Kummer classes of

    V₀(ξ)=(1−ζξ)/(1−ζ²ξ),              ξ³=(T−t_i)/(t_j−t_i)

by scalarkummer:cochains. At a small argument of depth at least one the term is zero in our convention; at inverse depth at least one it is its constant at infinity, a power of ζ, also zero on G_M. Reversal of a pair negates its term on differences of sections by the two-label identity of wild-short.md §2. The constants in that identity are zero on G_M as well, by evaluating at the normalized parameter arbitrarily near one with both factor characters killed. At such a point one of V₀'s values approaches V₀(1)=−ζ, and the other approaches one. On unit arguments reducing away from one, changing the root by a term of depth at least one has no effect in our convention, by the determinant of V₀. This allows the corrections in depth three before taking a root. In particular the following calculations apply to n=3 as well as n≥6.

Write Y₀,Y₊,Y₋ for the scalar second cochains on the first class [ζ] at coefficients 0,A,−A respectively. Use T=−ζ,T₊,T₋ from (1), subtracting a scalar reference arbitrarily close to one with [T_*]=0. In the two-label evaluations the first factor differences are ([ζ],−[ζ]); the second entry in the first factor is minus the class of V₀(ξ) and the other is its negative on G_M. The same deck normalization applies to both first and second letters. Then

    Y₊+Y₋=Y₀                   on G_M modulo depth two.       (4)

To verify (4), put ω³=ζ. The roots of T₊,T₋ can be taken aω,bω with a,b in H, having residues −I,I respectively. We may replace b by −a. Since

    V₀(aω)V₀(−aω)=1/V₀(a²ω²),

and a² reduces to −1, the right side agrees with 1/V₀(−ω²). Now ω²=ζ/ω, so we may replace it by 1/ω. The product V₀(−1/ω)V₀(−ω) is a power of ζ. This proves (4).

The character Y₀ has nonzero valuation modulo three. Here is a direct local verification, also following the scalar fact in C29/wild.md §1. On H(ω) put π=1−ω, of integral depth one. We have

    V₀(−ω)/V₀(−1)−1=λ(ω−1)/((1+ζ)(1+ζ²ω)),

of exact integral depth four. Since V₀(−1)=ζ, this gives a character of break five on H(ω). The calculation of Y₀ by this single V₀ term is valid there: both factors of −ζ have classes in ⟨[ζ]⟩ and the reference factors may be taken cubes. A unit class on H has break at most two, hence retains break at most two over H(ω), by the same numbering formula. Thus Y₀ is not a unit. A change of first lifting adds a unit only.

## 5. The two diagonal entries

All the next calculations are still on G_M modulo depth two. The resulting plane differences are characters over H, so §4 determines their valuations.

For g[ζ] use the duplication with the scalar parameter T₋. In the mixed four-factor evaluations the two internal terms have inverse depth at least one, and the cross terms are the scalar terms twice, with unit residues in the permissible region. Thus the mixed g second equals −Y₋ and its u second is zero. In this construction the first vector may need adjustment by gA and by N on any axes. For gA take the divided g first-kernel point of §3. Its second vector vanishes on G_M: the common scalar second digit has only the quadratic term in A and the reference digit in [ζ], and the additional Z₂ has entries in W. The N corrections are treated below. For an explicit mixed reference one may take a point near infinity: the inverse parameter t solves t=c z³∏(1−t_i t) with z arbitrarily deep. The difference subtracts a constant first vector before projecting off constants, and all ordered terms are their constants at infinity. In this way the two duplicated first values [ζ] and −[ζ]+A give the g coefficient [ζ] modulo A. Hence no first adjustment other than those just listed occurs.

For u[ζ]=i[ζ]−j[ζ] take the two internal scalar lifts at coefficients 0 and −A. The mixed second on u is (Y₀+Y₋)/2 and that on g is zero. Indeed in either internal disk use the indicated unit parameter and a reference close to one in that disk. The internal ordered terms alone survive: the terms from the disk to an external label have argument of depth at least one, the reverse terms vanish by reversal, and the two external labels have inverse argument of depth at least one. Thus the second internal vector equals the respective scalar one. Reversing the orientation of the two factors changes both its first and second signs, with no effect after normalization. A parameter correction in depth three for the mixed equation changes the individual classes only by N and changes the roots of the unit factors relatively at depth at least one. The reference can be taken with no such correction since the external factors there are already cubes. Every individual factor in this and the preceding calculation lies in the span of A,[ζ],N.

The first vectors gN,iN,jN admit lifts with zero second vector in our convention. For the internal ones use the scalar small roots with ordinates of depth one and three in the respective disks. They have parameter depths three and nine. Vary the leading residue of the first ordinate to make the last-line trace nonzero. The small internal argument has depth at least one, so this term also vanishes. The other ordered terms vanish as in the internal calculation. The external unit corrections are cubes since the disk parameter is small. For gN use the infinity chart above with ordinate depths one and three. The inverse parameters have depths three and nine. The first readings on the pairs differ by a nonzero N by the same choice of leading trace. The inverse arguments all have depth at least one, so all second terms vanish. On the scalar side the corresponding N lifts likewise have zero second contribution by the small-root construction. These observations justify all the N corrections and also the N-against-N block below.

Subtract the scalar seconds and use (4). The diagonal plane discrepancies on the [ζ] inputs are

    on g       −Y₋−Y₊=−Y₀,
    on u       (Y₀+Y₋)/2−Y₊=Y₀.

The second identity uses 1/2=−1 modulo three. Each crossed valuation is zero. Thus in the ordered bases g[ζ],u[ζ] followed by gN,uN the upper right two by two block of Ω is diagonal with both entries nonzero, and the N,N block is zero. Since Ω is alternating it is nonsingular. This proves the bottom adjustment required by §3, without any trivial-center hypothesis at depth three. It gives an actual comparison over H and, after the signed projection, over L. The local point over Q₃ follows by quadratic descent.

## 6. A cubic completion and its first space

Take L′=L(∛x) and F=L′H. The extension L′/L is totally ramified cubic, since the class A has grade one over H. The sign over L′ is still χ=ν unramified quadratic. Here A dies and all label differences are cubes. Use coefficient one, which is the restriction of the chosen coefficient class over L. The comparison just proved restricts to this coefficient. This step permits a ramified central character on F.

We claim that the first mixed condition over F consists of three copies of the scalar first space S₀(F). It is sufficient to work modulo the last unit line: valuation divisibility for the two gaps and self-duality put this line on every individual axis. In λ-depth the gaps are still at least three. For each internal disk take integral scalar parameters, with inversion for poles. At a noncritical unit residue the parameter can be corrected to depth at least three by the unit derivative, giving the same first class modulo the last line. At the other residues 0,1,−1 the product of external terms is already a cube as in §2. The residue of F is still F₉ and the depth-three gap residues have trace zero. This proves both internal columns. In particular the full internal projection lies in these columns by orthogonality.

For a pure g projection take a scalar parameter t with t,t−1 units and apply the same reasoning to the duplicated scalar equation, using the noncritical derivative or the trace-zero correction at −1. For a small factor of depth 0<d<3 arrange by 1−t that this is t. Solve the mixed equation at T=ta by

    a(a−x/t)(ta−1)(ta−y)=(t−1)².

At a=1 the derivative is a unit and the error has depth at least 3−d. Thus there is a solution with v(T−t)≥3. In the outer reading the external product then agrees with (t−1)² modulo cubes and the last line. The internal product is determined by the equation, giving precisely the duplicated g reading up to the same ambiguity. The two internal columns already proved remove the other readings. Small factors of depth at least three contribute only the last line, and inversion handles nonintegral parameters. This proves the claim.

By signed descent let l be the dimension of the positive scalar image over L′. The mixed first dimension is 3l. The first kernel invariant dimensions both vanish. We only need l≤7, which follows from the scalar dimension over F since [F:K]=6.

## 7. Global scheduling and verification

Take a totally imaginary working degree eight over k₁. Above one place of three take one L′ and one L, above the other take four copies of L. Use c=x with its conjugate orientations on the L sites, and c=1 on L′. The chosen comparisons give zero old sum. To check this on L, over H the movement entries are proportional to A. Each cup primitive through the line image differs from the usual square primitive by a character of that image. On the kernel of A its only further part is the central reading, a multiple of the marked middle by the commutator formula of middlestart:unram. The marked middle may be taken in W by §3. Its pairing with τ, proportional to A, is zero by (1). The cyclic calculation of the same lemma therefore applies. On L′ both τ and r are zero.

Use the split tame choices and the auxiliary direct private, disjointness and class-group prescriptions of two-sign-criterion.md §4, now taking two copies of the ordering algebra at the original tame sites. Including the archimedean terms and global kernels, the baseline is

    (0,−1)+5(1,2)+(l,3l)−(8,24)=(l−3,3l−15).

Take 7−l fresh good primes of signs χ=ν negative, and two with χ negative and ν positive. They have the ramified scalar and pure involution data as in that note. This gives (2,4). The approximation and graph switches use just one global scalar.

The two plane inclusions hold everywhere by (3), §6 and the tame choices. The two perpendicular diagonal costs over L give j=2, with τ nonpure. The surviving symmetric line is the diagonal trace-zero one in the original axes. On both wild orientations Sr is a signed multiple of the actual marked top and Δ_S=0. After subtracting that multiple of its trial the remaining middle is in W, available purely on e by (1)–(2) over H. Its plane discrepancy is scalar-dual because the first scalar letter of the corresponding difference is zero. Taking sign projections gives the same local correction over L. At the cubic place r=0. These checks verify the symmetric trial of two-sign-criterion.md §6. The two remaining equations there use the same local conditions, in particular vanishing of degree two with trivial coefficient at each of these nonsplit-χ wild sites. Hence the graph of §§5–6 there gives the required primary, secondary and fourth comparisons. The single terminal norm-prime application and the graph inversion yield X(Q) nonempty under the stated hypotheses.

## 8. Three examples

Use w=a/b, z=R/U, R²=D and s=(f+R)/h · (1+JR)/(1−JR). Here n is λ-depth.

| n | a | b | D | U | f | h | J |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 181 | 142 | 333245797 | 25702 | 17634 | 4721 | 1698 |
| 6 | 173 | 110 | 8435653 | 19030 | 2898 | −193 | 4689 |
| 9 | 20 | 371 | 85104685 | 1855 | 1854 | −9037 | 8469 |

In the notation of nonsplit-cube.md §4 the first and last have k=1,3 respectively, t=1 and leading d/3^k residue −1. Hence the ordering is L and the two gap classes have nonzero first digit. The middle example has k=2 and s≡35 modulo 81. Dividing the gap polynomial by 27 in the root coordinate gives discriminant (1+s³)²/27²−4(d/9)³≡7−4=3 modulo nine. This gives the same L, and the unit after removing 27 has nonzero first digit from √3. Real positivity, the tame tests and the 97 certificate are as in nonsplit-cube.md, with s positive at the positive root when h<0. See [ramified_order_check.txt](ramified_order_check.txt).
