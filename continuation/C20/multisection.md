# C20. A simultaneous moving twist in geometric degree at most two

This is a converse construction for the scalar graph in the project snapshot 8983a79. It uses the first-kernel mark and the complex cubic period theorem. It needs neither a Sha assumption nor a statement about the Brauer group.

## Statement

Fix a primitive cube root ζ. Take b transcendental, h=b³, and

    K = Q(ζ,b)(u,s),   s³=(1−h)u/((u−1)(u−h)),
    L = k(u,s),        k = algebraic closure of C(h),   b ∈ k.

Write [ ] for classes modulo cubes and put

    x=h/(h−u),   y=1/(1−u),   d=y(x−1),
    p=[x/y]=[(u−1)/(u−h)],   q=[x/(x−1)]=−[u].

Here x−y=s³ and x(y−1)/(y(x−1))=h. Over L the element d is a cube. The two classes p,q are independent over L by the valuations at 0,1,h on k(u) and the single Kummer relation of s. Thus they are independent over K too.

**Proposition.** For some L′/L of degree at most two and some T ∈ (L′)× the following two conditions hold simultaneously.

* The first Kummer image of E_T: X³+Y³=T Z³ contains p and q.
* The first Kummer image of the Jacobian P_{d²/T} of the smooth Picard curve

      C_{d²/T}:  W³=(d²/T)t(t−1)(t−x)(t−y)

  contains a class with evaluation row (0,q,p), up to a common sign, in the three functions

      (t−x)(t−y)/(t(t−1)),    (t−x)/(t−y),    t/(t−1).

Here the first Kummer map uses λ=ζ−ζ² in the deck action Z ↦ ζZ or W ↦ ζW. The evaluations are on degree-zero divisors. We can represent the Picard point by an effective divisor of degree three minus 3P∞, using Riemann–Roch and the rational branch point P∞. The degree concerns the divisor, independently of the multisection degree. A divisor can always be moved for evaluations. The single-point proposal R−P∞ is ruled out even after arbitrary prime-to-three extensions in the companion result.md.

More precisely, already over **K** there is a smooth cubic X with line group H₃ giving this conclusion over a quadratic or trivial extension of any overfield with an X-point and independent p,q. In particular no unspecified extension enters in recovering X or its polarized Albanese. In this argument the passage from K to L is used to supply a point on X.

## 1. The pure part of the fivefold to be glued

Let E=E₁, P=P_{d²}. Equip S=P×E² with product principal polarization and the indicated Eisenstein action. The differentials dt/W², t dt/W², dt/W on C show that P has signature (2,1), while E has type (1,0). For E this follows also by residue on its plane cubic. Thus S has signature (4,1).

There is no nonzero geometric homomorphism E→P. Here are details avoiding any simplicity claim about a special fibre. Work over the complex u-line with h fixed distinct from 0,1. One can identify the algebraically closed constant field with C abstractly, or spread the alleged maps over a finitely generated field and embed its constants in C. Under t=z/(z−u) the Picard cover, after multiplying W by z−u and a scalar depending on the base, has equation

    W′³=z(z−1)(z−h)/(z−u).

The removed scalar and s require only finite covers of the u-line. Each nontrivial deck eigenspace of cohomology is H¹ of the punctured sphere with rank-one character having values (a,a,a,a⁻¹) on affine meridians of the three fixed finite points and u, where a=ζ or ζ². The monodromy at infinity is nontrivial too. This description follows by restricting to the unramified cover and taking character parts. Filling the punctures adds no relations on nontrivial character parts because all punctures are totally ramified. The affine meridians freely generate, so a cocycle consists of four entries Uᵢ modulo the coboundary line spanned by (aᵢ−1)ᵢ.

Use an ordering of meridians with u last. A braid exchange on two adjacent entries of characters A,B sends (U,V) to ((1−B)U+A V,U), interchanging the characters, by the rules g,g′ ↦ gg′g⁻¹,g. Move u next to each earlier label i by inverse exchanges from the right. Its entry V remains unchanged, and Uᵢ is untouched. A full twist of these two labels, followed by reversing the exchanges, is a based loop of u around label i. In adjacent coordinates the full twist for AB=1 is I+N with

    N(U,V)=(−A,1)((1−B)U−(1−A)V),     N²=0.

The other two entries do not move, so a coboundary difference on this loop must be zero. Any nonzero power has the same kernel of N. The common fixed vectors for powers of the three loops thus have Uᵢ/(a−1)=V/(a⁻¹−1) for all i. They are coboundaries. Scalar ambiguities of the cover lift are finite and disappear on taking further powers. Any geometric nonzero map from the constant E, spread to a finite cover of the smooth base, would give nonzero invariant cohomology there, using its polarized adjoint if necessary. This proves the assertion.

## 2. An arithmetic gluing

Normalize Hermitian forms as in paper/scalarell.tex, the paragraph preceding (scalarell:norm). The trace pairing against an inverse different generator recovers the alternating polarization, and a principal E has norm one on a generator. Put O=Z₃[ζ]. Write K′=T₃P and D′=T₃E². The residual K′/λ identifies with P[λ], using division by λ, and has rational generators Pᵢ−P∞ for tᵢ=x,y,0,1 with their sum zero. Indeed their triples are principal and a function with divisor supported on the ramification points is a deck eigenfunction, hence a rational function of t times a power of W. This gives just the displayed relation modulo three. The four labels give the sum-zero model in F₃⁴ by projecting off the constant vector. In the basis

    e=(1,1,−1,−1),   f₁=(1,−1,0,0),   f₂=(0,0,1,−1)

the residual Gram matrix is diag(−1,1,1). In fact the pairing is invariant under the four-label permutations by continuation in the universal family and hence proportional to dot product. The integral Eisenstein determinant is −1 by unimodularity and signature (2,1), determining this scalar. Lift the basis orthogonally over O by Gram–Schmidt, writing K′=Oe ⊥ F₀. The two norms on F₀ are 1 modulo 3 because they are in Z₃ and are 1 modulo λ. Choose orthonormal generators on D′ using the two copies of E.

We need the *actual* zero compression modulo λ² for Galois on F₀. For completeness put lᵢⱼ=[tᵢ−tⱼ]. The pairing of (g−1)/λ mod λ on P[λ] with branch generators has off-diagonal entries lᵢⱼ+[d²], up to one nonzero common factor, and row sums zero. To check the constant, the Weil pairing with Pᵢ−P∞ of a three-division cocycle is evaluation of t−tᵢ modulo cubes. It factors through λ-division since λ²=−3 and the first kernel is maximal isotropic. This is the divisor calculation in paper/scalarzero.tex, Lemma scalarzero:opposition. At the common pole use leading terms with parameter t/W, for which t has leading coefficient 1/d². To justify the substitution, move the divisor Pⱼ−P∞ off Pᵢ and P∞ by a principal divisor, evaluating by leading terms. Weil reciprocity changes this value only by a cube, since the orders of t−tᵢ are divisible by three and signs are cubes.

On the sum-zero basis the resulting pairing is the negative Laplacian on the edges lᵢⱼ plus [d²] times minus dot product. The plane off-diagonal vanishes by l₁₃−l₁₄−l₂₃+l₂₄=0. Both plane diagonals are [d²]−[xy(x−1)(y−1)]=0 as l₁₂=l₃₄=0. The column from e to the plane is

    (−2(l₁₃+l₁₄−l₂₃−l₂₄), 2(l₁₃−l₁₄+l₂₃−l₂₄))ᵗ = (−p,q)ᵗ.

Thus the plane block is identity modulo λ² and the outgoing column of the first digit is R=κ(−p,q)ᵗ for a common κ ∈ F₃×. On D′ the full action is identity modulo λ² as all nine flexes of the Fermat cubic are rational over Q(ζ), choosing a flex for the origin.

Set B=[[1,1],[1,−1]]. Inside the rational Tate space of S take the lattice

    Λ = { (m e+v/λ, Bv/λ+λw) : m∈O, v∈O² in F₀, w∈O² in D′ }.

It is integral because the Gram matrix of F₀ plus B*B is zero modulo 3. It is self-dual because the determinant of this basis change is a unit. It is Galois stable. Indeed cross terms between e and F₀ are divisible by λ, and the two plane actions agree through B modulo λ². For example a contribution λR from e changes v by λ²R and is absorbed by changing w modulo integral vectors.

We have T₃S ⊂ λ⁻¹Λ ⊂ (1/3)T₃S. The lattice λ⁻¹Λ is self-dual for three times the alternating form, since λ has norm three. Thus its quotient by T₃S defines a Galois- and deck-stable maximal isotropic subgroup of S[3]. Quotienting S gives a principally polarized fivefold A over K with polarization pulling back to three times the product polarization. Multiplication by λ identifies the quotient lattice with Λ and restores the original rational form. In this identification λ times both projections Λ→K′,D′ are genuine morphisms A→P,E². In fact their sum A→S is the descent of [−3] on S because λ²=−3.

The geometric Eisenstein Hom lattice from E to A has Hermitian form 3I₂. Indeed there is no E component in P, and the intersection of Λ with the E² space is λD′. Away from three there is no change. Equivalently the quotient S→A embeds E² because its kernel has zero intersection with E², and the polarization restricts to three times the product there. Every geometric map from E lands in that subvariety.

## 3. The cubic and descent of the identification

The geometric principally polarized A with Eisenstein action lies off the norm-one locus by §2. By [Kudla–Rapoport, §§4–5, Theorem 5.1(iii)](https://arxiv.org/pdf/1203.1272#page=5) it is the polarized intermediate Jacobian of a smooth cyclic cubic threefold, respecting the action. This uses only the image theorem on complex coarse moduli. One can identify the relevant algebraically closed fields with C after extending constants, and descend geometric existence back to the algebraic closure of K by finite type, or apply the theorem directly to an embedding of the algebraic closure of K in C. For the latter argument existence of a geometric cubic and an isomorphism with its Fano Albanese is an algebraic finite-type condition around the witness, by spreading out all varieties, maps, inverses, actions, polarizations and the Albanese identification and specializing to a closed point over the algebraic closure.

Here is the descent argument, following paper/repeatedhecke.tex, “Recovering the threefold”. For every geometric theta divisor translate its unique singular point to zero and take its projective tangent cone in P(T₀A). This construction is invariant under translation of theta, hence descends to K. It gives the smooth threefold Y by the [tangent cone theorem, Corollary 28](https://perso.imj-prg.fr/wp-content/uploads/debarre-pub/AV.pdf#page=13). The identification respects the original projective action. In the Fano Albanese the theta divisor is the difference image, and differentiating the differences along the diagonal places the projectivized tangent planes of the Fano surface in this cone. They identify with the original lines by the tangent bundle theorem, as in paper/cyclicbridge.tex, “Recovering the surface”. This projective identification is natural and unique, since a projectivity fixing every such line setwise fixes the general point of the threefold (several lines pass through it), hence is identity. In particular it commutes with Galois upon forming the Fano Albanese of the recovered Y.

The two deck eigenspaces over K give coordinates in which the action is projectively z ↦ ζz. Smoothness rules out a nontrivial weight of the equation, which would give a common factor z. The coefficient of z³ is nonzero by smoothness. Thus we can write

    Y: F(X₀,X₁,X₂,X₃)=z³,     X: F=0

over K with X smooth.

A geometric polarized isomorphism A→Alb S(Y) inducing this projective identification exists by composing the original period isomorphism with the one induced by the projective identification of threefolds. Any ambiguity is a polarized automorphism with scalar tangent map. It preserves one embedded elliptic subvariety because it preserves its tangent line, so the tangent scalar is a sixth root of unity. A scalar of order three, up to inversion, would agree with the deck on its four-dimensional majority space. The connected kernel of the difference would give a pure majority abelian fourfold. Such a fourfold is geometrically isogenous to E⁴, since its rational homology is an Eisenstein space with complex structure given by the same embedding on all factors. This contradicts §1. Thus the ambiguity is at most ±1. The identification preserves the deck since two order-three lifts of its projective action cannot differ by −1.

To remove a possible Galois sign, on M=Λ/λΛ use coordinates (w,m,v). The action is upper unitriangular in these three blocks. Indeed the outgoing column from m changes w by −BR, and the change of m from v is integral. All other changes on these diagonal blocks vanish on reduction. Every such matrix has cube one. For Alb S(Y) the residual action is Weyl-valued by paper/mastergeo.tex, Lemma fano:residual. The scalar −I is absent by the argument following Lemma definitepair:model in paper/definitepair.tex. If a conjugate identification differed by −1, cubing the corresponding negative unipotent would give −I, impossible. Thus the identification is over K.

## 4. Exact line group and projected mark

The fixed bottom plane U of w's is isotropic. The middle e has norm −1 on U⊥/U and the pairing between w and v is −wᵗBv. The image sends the middle lift e to e+r with

    r=−BR.

In particular r ranges over U because p,q are independent. For an orthogonal action trivial on these three graded spaces this already forces the full group of order 27. To see it, normalize the middle norm to one by common rescaling, use dual top coordinates and choose an isotropic top lift. Matrices are

    (w,m,v) ↦ (w+r m+Dv, m−rᵗv, v),    D+Dᵗ=−rrᵗ.

The kernel for r=0 has order three, and the commutator of independent movements gives the nonzero alternating matrix r′rᵗ−r(r′)ᵗ. The group is nonabelian of exponent three. By faithfulness and Proposition definitepair:sylow this is H₃ in a suitable line marking. The same argument works after any extension retaining independence. In particular it has no fixed line, by the label formula in Lemma definitepair:model.

Let η be the marking cocycle of paper/mastergeo.tex, Lemma fano:residual. Its projection to U* is an invertible alternating transform of r. Here is a direct check matching paper/scalarassembly.tex, “The residual and first-digit actions”. The first kernel pairing is proportional to the line form by the monodromy calculation following Lemma fano:residual. In the rotation model take bottom basis z,u and middle lift (1,−1,0). The rotation by (1,−1,0) and the cyclic permutation have middle movements z,−u, while their mark pairings with z,u give the columns (0,−1)ᵗ,(−1,0)ᵗ. This proves the alternating statement on generators modulo commutators. Both projections are homomorphisms. Changing the basis of U acts dually on U*, and rescaling the middle or the pairing only changes the common factor.

Write V for the top v-coordinate of η in the original graph. Pairing against w gives −BV. Thus −BV is a nonzero multiple of J(−BR), with J=[[0,1],[−1,0]]. As BᵗB=−I modulo three,

    V ∝ JR ∝ (q,p)ᵗ.

The two morphisms of §2 send (w,m,v) on the first kernel to (0,v) in K′/λ and Bv in D′/λ. Consequently they send η to a zero-middle skew Picard row and two scalar classes spanning p,q. In the Picard row the evaluation against f₁,f₂ has the same factor on both coordinates by their equal norms. The middle is evaluated against e. This proves the claimed row as a cohomology class, prior to establishing its Kummer membership.

## 5. A point and one twist

Over L there is a point of X. Here is the elementary C₁ argument. On the smooth base curve choose a k-point O and bound all poles of the coefficients of F by a fixed effective divisor D. Seek the four variables in H⁰(nO). Vanishing is imposed in H⁰(3nO+D). For large n, Riemann–Roch gives 4(n+1−g)>3n+deg D+1−g. Over algebraically closed k, fewer homogeneous cubics than variables have a common nonzero solution, by the projective dimension theorem. This proof works likewise over the algebraic closure of Q(ζ,b) in place of k.

More generally suppose we have an X-point represented by a vector a over an overfield where p,q remain independent. On the tangent plane at a, the quadratic term descends to a binary quadratic on directions modulo a. It has a projective zero after a trivial or quadratic extension. Take a lift v₀ independent of a. Then

    F(sa+tv₀)=t³F(v₀).

The number T=F(v₀) is nonzero since otherwise the line lies on X and is fixed over that extension, impossible by §4 and restriction–norm. We get a rational line [sa+tv₀:t] on Y_T: F=T z³.

The very same T applies on all three factors. Indeed identifying Y_T with Y uses z ↦ ∛T z. Identifying the two elliptic factors with E and the Picard curve with C_{d²} uses Z ↦ ∛T Z and W ↦ ∛T W respectively, for E_T and C_{d²/T}. The two morphisms therefore twist together and the first-kernel identifications are unchanged. The rational Fano point kills the Albanese torsor class. By Lemma fano:residual its marking η hence belongs to the λ-Kummer image. Applying the morphisms and §4 now gives the two conclusions of the proposition. A common sign can be changed by negating a point.

## 6. Scope

This is a simultaneous first-layer existence result and gives no specific formula for T. The graph and its cubic are defined over the arithmetic ordering field K. The geometric proof by dimension gives no prime-to-three bound for enlarging the **constant field**. The existence of an L′-point with [L′:L]≤2 cannot by itself be read as arithmetic descent over K, or as a result for all specializations. Nor is the converse from the two factor Kummer tests back to the complete graph asserted here.
