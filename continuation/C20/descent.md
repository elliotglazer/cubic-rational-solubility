# C20. Arithmetic realization of the ordering signs, including infinitely many cyclic quartics

This continues [multisection.md](multisection.md) on the project snapshot 8983a79. The last example of notes/fano-scalar-ordering.md survives **full gluing and cubic realization over Q**. A single finite-field calculation works for an infinite subfamily. No local or global solubility or Sha hypothesis enters this assertion. The arithmetic point problem is still open here.

## 1. General ordering descent

Use the notation of §§1–4 of multisection.md, replacing the transcendental parameters by distinct labels (x,y,0,1,∞) over a finite Galois extension F/k of two-power degree in characteristic zero, containing ζ. Suppose

* x−y and h=x(y−1)/(y(x−1)) are cubes in F.
* The characters p=[x/y], q=[x/(x−1)] are independent in F×/F×³.
* For each g of G=Gal(F/k) an affine transformation t ↦ a_g g(t)+b_g takes the finite labels tᵢ to t_{π_g(i)}, for an action π preserving the partition 12|34. In particular these transformations compose by the cocycle rule.
* The Jacobian P=P_{d²} of W³=d²t(t−1)(t−x)(t−y), with d=y(x−1), has no geometric equianharmonic elliptic factor.

Write χ for the cyclotomic sign, ε for the parity of π, and δ for the sign of its permutation of the two pairs. Put R_g for its signed permutation on f₁,f₂, B=[[1,1],[1,−1]] and R′_g=B R_g B⁻¹. This last matrix is again an integral signed permutation. On R_g the axis-permutation character is δ and the product of the two signs is ε. On R′_g these two characters are **interchanged**, as is seen on the generators (12),(34),(13)(24). Both determinants are εδ.

**Proposition.** The graph construction has a model over k giving a smooth cubic X/k. Its line image over F is H₃. Over k the action on the three associated graded pieces of the first kernel of its cyclic threefold Albanese, from bottom to top, is

    χ ε R′,       ε δ,       χ ε R.                         (1)

The geometric pure Hom lattice is 3I₂. Its mixed part is isogenous to P, whose polarization can be principalized as in the graph construction over k. On the positive ordering group the definite representation is scalar and the elementary lengths are (2,2). If P is geometrically simple, this is the m=3 case of the project.

**Curve and definite factor.** The slope a_g is t_{π_g(4)}−t_{π_g(3)}, hence a cube. The identity

    a_g² g(d)=(t_{π_g(2)}−t_{π_g(3)})(t_{π_g(1)}−t_{π_g(4)})

has right side either d or h d. Thus d²a_g⁴/g(d)² is a cube. The affine action lifts on W by multiplication of g(W) by a cube root of this factor. The multiplicative defects are a 2-cocycle with values in μ₃, acted on through χ. It is a coboundary since |G| is prime to three, by averaging. This gives a genuine curve descent and hence P/k. The deck action is carried to its χ-power. Take D/k to be the twist of E₁² by the signed permutations χR′, using E₁: X³+Y³=Z³ with flex [1:−1:0]. These are polarized automorphisms commuting with the deck. Write S=P×D.

**A basis through λ².** In this paragraph use χT₃P and χT₃D so that reduction modulo λ is the actual first kernel, by dividing by λ. On χT₃P the residual matrices are δ on e and R on the plane. On χT₃D the plane matrix is R′ through λ² with semilinear coefficients. Indeed on E₁[λ] complex conjugation negates the generator given by [1:−ζ:0], and E₁[3] is rational over Q(ζ). One can use a generator of T₃E₁ fixed by conjugation, by averaging a lift, then use the two identical copies.

Choose orthogonal lifts on the Picard side as in §2 of multisection.md. The plane blocks modulo λ² give a semilinear representation, since both cross terms are divisible by λ. It factors through G by the zero compression over F. It preserves the plane metric modulo λ², which is I. For this last statement the Weil multiplier on the alternating form is the 3-adic cyclotomic character, while conjugation of the inverse different generator contributes χ, so their quotient is one modulo 3. Write the plane block as (I+λC_g)R_g. The matrices C_g are symmetric over F₃ and form a cocycle for Z ↦ χ(g)R_g Z R_g⁻¹, by λ̄=−λ. Again averaging kills the cocycle. Changing the plane basis by I+λC for the corresponding symmetric C gives the constant blocks R_g, preserving the metric modulo λ². One can lift these changes integrally and perform Gram–Schmidt again with no change through λ².

**Quotient.** Now take exactly the graph Λ of multisection.md, using B. Stability follows from BR=R′B and the two-plane congruences. Twisting a lattice by an overall sign does not change stability. In ordinary untwisted Tate coordinates the quotient A=S/H has lattice λ⁻¹Λ and principal polarization pulling back to three times that of S. The argument of §3 there recovers Y: F₀=z³ and X: F₀=0 over k. The two eigenspaces are defined over k even when ζ is not, since Galois conjugates the eigenvalue and deck generator together. The polarized isomorphism A→Alb S(Y) has ambiguity at most a sign and descends over F as before.

**The sign over k.** It is useful to keep the unnormalized signs explicit. With the ordinary action on T₃S one has A[λ]=Λ/λΛ equivariantly, since the quotient lattice is λ⁻¹Λ and division by λ identifies A[λ] with λ⁻²Λ/λ⁻¹Λ, with λ²=−3 rational. In ordinary coordinates the Picard plane, middle and definite plane act modulo λ by χR, χδ, χR′. The factors of λ and 1/λ in Λ give the following three diagonal blocks on A[λ] in order w,m,v:

    R′,       χ δ,       R.                                  (2)

The sign relating this action to the Weyl-valued action of Alb S(Y) is χε. To see this, use the residual Hermitian normalization of multisection.md. It is minus the rotation form ( , )_d of paper/definitepair.tex, by monodromy and determinant as in paper/scalarell.tex just before (scalarell:norm). Thus all root reflections have square norm (−2=1) and trivial spinor norm. The spinor norm of −I is the determinant −1. For the action (2) the paired bottom and top contribute det R=εδ, and the middle of norm −1 contributes χδ, making χε.

For clarity, the spinor calculation needs only the following elementary facts. The spinor norm of a product of reflections is the product of their vector norms modulo squares. It is well-defined as follows. A product giving identity has even length by determinant. In the Clifford algebra for the quadratic norm the product of its vectors then commutes with every vector by the reflection formula. The even part of the center is scalar, seen by expanding in the ordered monomials in an orthogonal basis. Multiplying by the reversed product gives a square. Every orthogonal map factors into reflections by successively fixing orthogonal basis vectors, using the difference or the sum of two vectors of the same nonzero norm, at least one of which has nonzero norm. The unipotent part here has odd order and contributes nothing. On a hyperbolic pair, negating both entries has spinor norm −1 by the determinant of its Gram matrix. This proves the determinant formula on the paired planes, since elementary matrices have order three and these together with a single-coordinate negation generate GL₂(F₃).

Consequently Alb S(Y) is the quadratic twist A^{χε}. Multiplying (2) by this common sign gives (1). This is also consistent with using χT₃J for the graph in paper/scalarassembly.tex. Over F the sign is trivial and §4 of multisection.md proves the H₃ assertion. No arithmetic theorem about cubic points is needed.

## 2. The three choices and the signed case

With the mixed and definite factors and this choice of e fixed, every graph is represented, after an automorphism of the polarized D over F, by

    B_Z=(I+λZ) B,      Z=Zᵗ over F₃.

Indeed the residual anti-isometries are one orbit under O₂(F₃), all signed permutations because an element of norm one in this plane is a coordinate vector up to sign. The condition at the next digit is exactly symmetry of Z. The kernel of reduction of the polarized Eisenstein automorphism group of E₁² consists of the diagonal cube roots. To see this, a column of norm one over the Eisenstein integers has a single unit entry. The kernel therefore changes Z by arbitrary diagonal matrices. This leaves precisely the three values of Z₁₂ up to these target automorphisms.

The action on Z is Z ↦ χ(g)R′_g Z (R′_g)⁻¹, so on its off-diagonal entry it is χδ. Every invariant off-diagonal entry has a stable representative with zero diagonal. For the signed involution taking x to 1−y over Q(ζ)/Q, π=(12)(34), δ=ε=1, R=R′=−I and χ=−1 on conjugation. Only the zero entry survives. Formula (1) is identity on all three pieces, so the entire arithmetic line image is H₃. In this case one can take t ↦ 1−t, W ↦ W in the curve descent since d=−yȳ. The literal quotient A is twisted by χ to give the Albanese.

This is a classification of the gluings with the named factors up to target automorphisms. Extra automorphisms of special mixed factors can further identify classes. It supplies arithmetic models, and does not itself produce any arithmetic points.

## 3. Infinitely many realized, genuinely arithmetic examples

Take the cyclic quartic construction of notes/fano-scalar-ordering.md and put

    r=√5,   b=(r−9)/(r+9),   c=12/(r+9),    C=31r/108,
    s=((1+r)/2)·(1+jr)/(1−jr),    Y²=1+s⁶+2Cs³,
    x=(1+s³+Y)/2,    y=(1−s³+Y)/2.

Here j is any rational number divisible by 61 in Z₆₁ and sufficiently close to zero in R. We have b³+c³=1, C=(1+b³)/(1−b³), d=y(x−1)=(s/c)³ and x(y−1)=b³d. Thus the opposition character is identically zero over F=Q(ζ,r,Y).

The conjugate of s is −1/s, so Y²/s³ is anti-invariant and a nonzero rational multiple of r. The norm of Y² from Q(r) is 5 times a nonzero rational square, hence nonsquare over Q and over Q(ζ). Taking Y real gives a totally real cyclic quartic with generator γ sending r to −r and Y to Y/s³, since γ²(Y)=−Y. The extension F/Q is its compositum with Q(ζ), of degree eight. Take γ fixing ζ. On labels, γ(x)=(x−1)/s³ and γ(y)=x/s³, so the affine action t ↦ x−s³γ(t) realizes π_γ=(1423). Ordinary complex conjugation has trivial label action. The transformations compose because they induce the asserted permutations and an affine map is determined by two labels.

At a place over 61 choose r ≡ 35, Y ≡ 24. These simple roots lift for all the specified j, and ζ is in Q₆₁. Here

    (s,x,y,d) ≡ (18,31,55,3),    x/y ≡ 5,    5²⁰ ≠ 1 mod 61.

This proves distinctness of the labels and p≠0. We have γp=−q and γq=p, so independence follows because −1 is not a square in F₃.

### Certificate of absolute simplicity

At the same place P=P_{d²} has good reduction. Its Frobenius traces in degrees 1,2,3 are respectively 3,129,−534. Its characteristic polynomial is

    f(T)=T⁶−3T⁵−60T⁴+367T³−3660T²−11163T+226981.

Here we use the usual curve zeta-function identity for Frobenius on the Jacobian, with the point at infinity included. See [Point Counting on Picard Curves, Theorem 5.1.1](https://www.ub.edu/tn/notes/vol14-corg3.pdf#page=110). The exact computation is in [ordering.py](ordering.py), with [log](ordering.txt), using only integer arithmetic. To reproduce the counts, enumerate the monic irreducibles g of degree e dividing n for n=1,2,3. For e=2,3 this means testing for no root over F₆₁. At each of its e roots the cubic right side is zero, a nonzero cube or a noncube according to the same test in F₆₁ on

    (d^{2e} g(0)g(1)g(x)g(y))^{n/e}.

Indeed this is its norm and the norm identifies the two cyclic quotients modulo cubes. The respective contributions to the trace are 0,−2,1 per root. The three traces determine f by Newton identities and reciprocal symmetry.

The polynomial f is irreducible modulo 47. Moreover in F₄₇[T]/f, writing a for T, none of the five elements a^(47^i−1), 1≤i≤5, has a positive power of exponent at most 1800 equal to one. The script tests irreducibility by the Frobenius and gcd criterion and tests the powers directly. A quotient of two distinct conjugates in characteristic zero has degree at most 6·5=30. If it were a root of unity of order m, then φ(m)≤30, hence m≤1800 by φ(m)²≥m/2, which follows prime by prime. Reducing the quotient at 47 contradicts the order checks. Thus every positive power of Frobenius still has six distinct conjugates over Q₄₇ and acts irreducibly on the rational 47-adic Tate module. Any geometric abelian subvariety would be defined over a finite extension and give an invariant subspace for such a power. This proves geometric simplicity for the reduction and for the characteristic-zero P by good reduction, or directly by restricting its 47-adic representation to that place.

### What the examples give

All assumptions of §1 now hold. These data produce smooth cubic surfaces X/Q with m=3, pure Hom lattice 3I₂, lengths (2,2), exact zero opposition over the ordering field, and a scalar definite action on the positive Sylow. On the labels R_γ=[[0,1],[−1,0]], with ε_γ=δ_γ=−1. By (1) the image on the graded pieces is cyclic of order four. Complex conjugation on them equals the square of γ. The kernel in the line group is the order-27 unipotent radical already obtained over F. It follows that the full line group is H₃ ⋊ C₄, of order 108. Indeed a lift of a generator of the order-four image has order four times a power of three and taking the odd part out gives a complement. In particular it is essential here to distinguish scalar action after passing to the Sylow field from scalar action over Q(ζ) itself.

There are infinitely many geometric cubic classes. The ordered differences x−y=s³ run through infinitely many values. From the geometric polarized cyclic Albanese with its deck one recovers the maximal pure part intrinsically and takes its polarized orthogonal complement. The latter has lattice K₀=Oe ⊥ λF₀ at three in the normalization of multisection.md, unchanged away from three up to a unit. Its discriminant is free of rank two over O/λ². Quotient by the subgroup killed by λ in this discriminant gives the original principal P. This is intrinsic since K₀ enlarges to Oe ⊥ F₀ and the latter is exactly the inverse image of that subgroup. The Torelli theorem then recovers the Picard curve with deck up to the harmless Jacobian sign. Taking the quotient by the deck distinguishes the singleton and gives the four other branch labels up to finitely many orderings and normalization. Thus only finitely many values of x−y can arise from a fixed polarized cyclic Albanese. A geometric projective equivalence of cubic surfaces induces a deck-equivariant isomorphism of their cyclic threefolds by rescaling z and hence of these Albaneses.

This rules out a finiteness or nonrealization argument for this arithmetic class based only on these geometric, group, and radical hypotheses. It says nothing about whether infinitely many of the examples have a Brauer–Manin family. Passing to the geometric function field in multisection.md gave the degree-two existence statement there. For these arithmetic examples no such assertion about points or twists is inferred.
