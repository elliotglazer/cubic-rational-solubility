# C20. A tame obstruction to descending the cubic point

This continues [multisection.md](multisection.md) and [descent.md](descent.md). No Sha assumption is used. The obstruction concerns the full fivefold mark. It does not by itself exclude simultaneous realization of just the two projections.

## 1. The Brauer calculation

Suppose a smooth cubic surface over a number field has line image with **normal** Sylow H₃, in the sense of paper/definitepair.tex. Then its Brauer group modulo constants is zero.

In the rotation notation of Lemma definitepair:model, write D for the geometric Picard group, R=H⊥ for the root lattice (H anticanonical), Λ_d=R* and z₀=r_{(1,1,1)} for the central rotation. A cocycle on H₃ with values in D takes values in R since the degree is a homomorphism to Z. If a is its value on z₀, commutation gives

    (g−1)a ∈ (z₀−1)R=λ_d R       for every g∈H₃.

Use R=O_d³+Z h₀, h₀=(1,1,1)/λ_d and O_d=Z[ζ_d]. Modulo λ_d O_d³ the image of λ_d R is the constant line. Testing the rotation (1,−1,0) shows that the coefficient of h₀ in a vanishes modulo three. Thus a∈O_d³. Testing the cycle (123) now says that its three residues sum to zero, since their consecutive differences agree. This is exactly a∈λ_d Λ_d. As D projects onto Λ_d, subtract a coboundary to make a zero. Then the cocycle takes values in the z₀-fixed part of R, which is zero. This proves H¹(H₃,D)=0.

For a full group G with normal Sylow H₃, one has D^{H₃}=ZH by the central rotation. Inflation–restriction therefore gives H¹(G,D)=0.

By geometric rationality and Hochschild–Serre, the vanishing in the normal case proves the assertion there. In particular for all the examples of descent.md the Brauer–Manin condition is equivalent to local solubility at every place. We make no claim that these local points exist.

## 2. A local criterion in the ordered graph

Use the arithmetic graph over a local field K of residue characteristic different from three, containing ζ, with all labels ordered over K. Assume this is obtained by base change from the smooth cubic and full H₃ marking of multisection.md or descent.md over its ordering field. Assume the radical equations there and that d is a cube in K. Assume

    v(x)>0,   v(y−1)>0,    v(x) ≠ 0 mod 3

with normalized valuation v. Then v(y−1)≡−v(x) modulo three. Write π for the scalar of arithmetic Frobenius on the Eisenstein Tate line of the Fermat elliptic E₁, λ=ζ−ζ² and O=Z₃[ζ]. Thus π≡1 mod λ². Write bars for the conjugate in O. Set

    Δ=(π̄−π)/λ³ mod λ.

The quotient is integral since π≡1 modulo 3. Then

    X(K) is nonempty   if and only if   Δ=0.              (3)

The necessity holds after every extension of K of degree prime to three. In the criterion and proof the graph identification is over K up to a harmless common deck twist, which is absorbed in the choice of the scalar parameter of Y. The proof works with any of the allowed integral gluing phases from descent.md.

### Reduction of the factors

Write K′=T₃P, D′=T₃E₁² and T for the glued Tate lattice in rational coordinates, denoted Λ in multisection.md. On P take the equation W³=t(t−1)(t−x)(t−y), absorbing the cube d². The curve acquires reduction of compact type with three elliptic components. Indeed the stable marked line has the main component and the two tails with coordinates t/x and (t−1)/(y−1). On the main component one obtains the normalization of W³=t²(t−1)², which is w³=t(t−1) via w=t(t−1)/W, with the opposite deck. On the tails divide W by ∛(x²) and ∛((y−1)²) respectively. Both equations reduce to w³=v(v−1) in their own coordinates with the original deck. The joining points are totally ramified on both sides, so the graph upstairs is a tree. For the tame normalization statement see [Bouw–Wewers, Proposition 4.5, Corollary 4.6 and §5](https://arxiv.org/pdf/1211.4459#page=19). It is harmless to enlarge the auxiliary splitting extension further for normalization. For the equivariant identification on rational Tate spaces use [Computing the Weil representation of a superelliptic curve, Proposition 1.5](https://arxiv.org/pdf/2304.08329#page=4) and duality. The model w³=v(v−1) with its deck is the scalar Fermat model over K as in notes/fano-scalar-monodromy.md §2. In the dyadic case the corresponding smooth model comparison is also given by that change of variables since ζ−ζ² is a unit.

The radicals of x and y−1 generate the same totally ramified cyclic cubic extension, because x(y−1) is a cube. Choose an arithmetic Frobenius lift Φ fixing them and choose a tame generator with operator R. Inertia acts trivially on D′ and the main component, and by the two different nontrivial cube roots on the two tails. Frobenius acts as π on the tails and on D′ and as π̄ on the main component, by the opposite deck. Thus on the rational space of T,

    R³=1,       Φ=π I + (π̄−π) P₀,

where P₀ projects onto the main elliptic line along all other summands. In particular R,Φ commute.

On K′ the operator (R−1)/λ is integral by rationality of the branch classes and has three eigenvalues distinct modulo λ. Its spectral idempotents therefore preserve K′. The first digit in the basis e,f₁,f₂ has zero diagonal and plane block, and off-diagonal column r=κ(−p(τ),q(τ)) as in multisection.md §2 for the chosen tame generator τ. Both entries are nonzero. Its kernel is the plane direction c=Jr with J=[[0,1],[−1,0]]. Choose a generator c̃ of the main line in K′ reducing to c. The equality

    (Φ−1)T ⊂ λT

follows from π≡1 mod λ² and (π̄−π)P₀T ⊂ λ²K′ ⊂ λT. Thus Φ acts trivially on the 27 lines by faithfulness and its marking value is zero.

### Inertia and the Frobenius discrepancy

Write M=T/λT in graph coordinates (w,m,v), and N=R−1 on M. The rank of N is two and that of N² is one. Indeed the orthogonal unipotent form of §4 of multisection.md has nonzero movement −Br, with N² sending the dual top onto the line Z=⟨Br⟩. Its N-image is spanned by Z and a vector with nonzero middle entry, since the line action is conjugate in H₃ to the rotation with support two. Alternatively the rank bound follows from the rank two of R−1 on the rational space. All its kernel vectors have top in ⟨c⟩. The mark η(τ) has top a nonzero multiple of c. It belongs to ker N after choosing a cocycle representative. Indeed η(τ) is killed by N² by its top, so Nη(τ) lies in Z, and adding a coboundary removes it. Rescale c̃ and c by one common nonzero factor as necessary.

Lift η(τ) to an R-fixed x₀∈T. Explicitly write c̃=λa e+f with f in the plane, and take

    x₀=(c̃/λ, Bf/λ+λw).

Here B may be any chosen lift of the gluing. Both this reduction and η(τ) are R-fixed and have the same top, hence differ only by a bottom vector, which w corrects. On M,

    (Φ−1)x₀/λ = Δ (λ c̃,0) = Δ (−Bc,0,0).             (4)

The two bottom directions Bc,Br are independent since r has two nonzero coordinates over F₃ and c=Jr. In particular (4) is nonzero modulo Z if Δ≠0.

For a scalar twist the two operators become R_a=ζ^a R and Φ_b=ζ^b Φ, with a,b∈F₃. The possible pairs are unrestricted by tame Kummer theory and the chosen Frobenius lift. The full mark is in the λ-Kummer image precisely when one can solve in V/T, with V=T⊗Q₃,

    (R_a−1)Y = x₀/λ,       (Φ_b−1)Y = 0.                (5)

Here V/T is the 3-primary torsion of the twist in geometric coordinates. To justify this test, every Kummer image at the place comes from a rational point of 3-power order. The group of local points has an open pro-residue-characteristic subgroup on which multiplication by three and λ are invertible, using a sufficiently small deck-stable formal group neighborhood. Thus the 3-part of the finite quotient lifts uniquely to 3-primary torsion and suffices modulo λ. Taking a λ-division of that torsion point gives (5), with any coboundary absorbed in the choice of Y. Conversely a solution gives a rational λY and the specified Kummer class. No omitted inertia operator occurs since the inertia actions on this torsion and on the mark factor through the same tame cubic quotient, including after twisting.

For a=0 the first equation fails: its left side on V pairs trivially with every pure invariant vector, while the nonzero top of x₀ pairs nontrivially modulo λ with the bottom plane. For a≠0 a particular inertia solution is

    Y₀=x₀/(λ(ζ^a−1)).

Put B_a=(V/T)^{R_a}. Then

    B_a / (its maximal divisible subgroup) = ker N / Z,

with the quotient realized by the λ-torsion in B_a. To verify this, the O[C₃]-module T is the direct sum of one regular module and two trivial lines. A lift h₀ with N²h₀ nonzero on reduction generates a saturated regular summand, since h₀,Rh₀,R²h₀ are independent on reduction. The quotient is rationally and integrally trivial. Splitting follows directly: the norm-zero elements of the regular module are the differences (R−1)u, so one can correct any lifts of a basis of the quotient to be fixed. After the twist the regular module is again regular up to rescaling its three generators. It contributes a divisible line of invariants with λ-torsion Z. The two trivial lines become nontrivial scalars and each contributes exactly one λ-torsion dimension. This proves the assertion.

The operator Φ_b is identity on this finite quotient by its action on M. It follows that the image of (Φ_b−1)Y₀ in the quotient cannot be corrected by varying the inertia solution. This discrepancy is λ-torsion. By (4) its class corresponds, up to a nonzero common factor, to

    −Δ Bc + ((ζ^b−1)/λ) η(τ)    in ker N / Z,

with Bc denoting the bottom vector. The second vector has nonzero top, the first is independent of Z. Thus both Δ=0 and b=0 are necessary. If these conditions hold, the remaining discrepancy can be removed on the divisible line since Φ−1 acts there by the nonzero scalar π−1. This proves the Kummer criterion.

A solution of (5) kills the Fano Albanese torsor, hence gives a point of X by paper/mastergeo.tex, Lemma fano:point. Conversely a point of X gives a line on a scalar twist over at most a quadratic extension by the tangent-direction argument there. Over any extension of degree prime to three the two collision depths still have nonzero residues, and π is replaced by π^f with f the residue degree. Thus Δ is replaced by fΔ. The obstruction therefore persists over the quadratic extension, proving (3).

## 3. Arithmetic failure at 19

For K=Q₁₉ the Fermat elliptic has 27 points in the residue field, by summing the 19 elementary cube tests on X³+Y³=1 and adding the three points at infinity. Thus π+π̄=−7 and ππ̄=19. This gives

    (π̄−π)²=−27=λ⁶.

In particular Δ≠0. Apply this to the cyclic quartics of descent.md. Impose the additional congruences

    j ≡ 915 mod 19²,       j ≡ 0 mod 61.

There are infinitely many such rational j arbitrarily close to zero, for example 915/(1+n·19²·61) as n tends to infinity. At r≡9 mod 19, Hensel lifting gives r≡85 mod 361 and

    b ≡ 285,     s ≡ 322,      1+s³ ≡ 247      mod 361.

Thus v(b)=v(1+s³)=1. Since

    x(x−(1+s³)) = (bs/c)³,

the discriminant Y²=(1+s³)²+4(bs/c)³ is a square in Q₁₉ by Hensel. Both x and (1+s³)−x=1−y have positive valuation, one of valuation one and the other of valuation two. Indeed their sum has valuation one and their product valuation three. Thus F embeds in Q₁₉, and (3) shows that **X(Q₁₉) is empty**. There are infinitely many distinct geometric cubic classes of this kind by the argument in descent.md.

This also obstructs a prime-to-three descent for the **generic cubic itself** over K₀=Q(ζ,b)(u,s) of multisection.md. Embed K₀ in Q₁₉ by taking algebraically independent b,s sufficiently close to the preceding values. The polynomial equation for x is x(x−(1+s³))=b³s³/(1−b³), and the same unit-square test supplies its roots with the same collision depths. Then y=x−s³ and u=(y−1)/y. This is an embedding since b,s are independent and the chosen root realizes the quadratic relation of the generic field. Explicitly the discriminant (1+s³)²+4b³s³/(1−b³) has a simple pole at b=1 over Q(ζ,s), so the quadratic is irreducible. The local test applies unchanged, using only that d is a cube locally, which holds by Hensel since 1−b³ is a principal unit. If an extension of K₀ of degree prime to three supplied a point, one field factor after tensoring with Q₁₉ would have degree prime to three. This contradicts (3). Thus the enlargement of constants in the geometric proof entails a genuine arithmetic issue.

No conclusion of this last paragraph is drawn for the two projected Kummer tests alone. In fact at this local obstruction place p and q are proportional, and the two projected tests can be realized on a common nontrivial T in their line. The scalar class of T comes from elliptic torsion. For the Picard row take a linear combination of the two torsion axes giving (q,p) via the diagonal −[T]. Its middle vanishes by orthogonality to the movement (−p,q). This is a concrete reason to keep the full graph comparison.

## 4. The remaining tame primes for exact opposition

We can remove the collision assumption in §2. Retain the local ordered setting, including the cube d. If either p or q is ramified, then after interchanging x,y if necessary one is in the collision of §2. If both are unramified, **X(K) is nonempty**.

Indeed the valuations of x, y−1 are opposite modulo three, and likewise for y, x−1. If x has negative valuation and y is integral, one of y,y−1 has valuation zero, forcing both valuations of x,x−1 to be multiples of three. If both x,y have negative valuation, the smaller is a multiple of three by x−y unless the two are equal, when their sum is also a multiple of three. This deals with nonintegral labels. For integral labels, any valuation not divisible by three forces a collision of x with zero and y with one, or the exchanged case. If p,q are both unramified, the four cross differences all have valuation divisible by three by these same two product conditions and the two character equations.

In the unramified case take the stable marked line, whose component charts have centers at labels and scales of valuation divisible by three. One obtains them by separating the clusters of the four finite labels, first scaling their diameter to one. In every chart the generic valuation of the quartic polynomial is a sum of multiples of three, since a linear factor there has valuation the minimum of the scale and the difference of the centers. Thus normalization has reduced special fibre. The tame normalization theorem cited in §2 gives semistable reduction over the ground field, as the marked line is split and all component multiplicities are one. If no strict cluster contains three finite labels, all its internal nodes separate two labels from the rest. They are totally ramified on the cyclic cover because the exponent sum on that side is two. The cover graph is a tree, so the Jacobian has good reduction. The definite factor also has good reduction and the graph is isogenous to their product. In this case the unramified marking is automatically Kummer. Indeed inertia is trivial on T and Φ−1 is invertible on V since the local group has finite 3-primary torsion.

If a triple cluster occurs, the two character classes p,q actually vanish locally. By a double transposition preserving the partition, put the outer label at 1 and normalize the other distinguished point to 0. The new affine slope or its inverse is ±1 or ±(x−y), a cube. The product cube equations are preserved, and p,q change by a signed permutation, as can be checked on (12)(34) and (13)(24). In these coordinates both x,y have positive valuation, so the two products force both to be cubes and likewise for x−1,y−1 by Hensel. This proves the vanishing.

For completeness the unipotent monodromy in this case causes no additional test. On the rational Tate space the semistable inertia operator 1+N₀ has N₀²=0 and N₀ is skew-adjoint. Its image is isotropic inside the mixed three-space since inertia fixes the pure pair, hence has Eisenstein rank at most one. On M a skew-adjoint endomorphism has even rank because the symmetric form is nonsingular and the characteristic is odd. Therefore inertia is trivial on M and on the lines. The marking is unramified. If N₀ is nonzero let n be a primitive generator in T of its rational image. The reduction of n is isotropic in the perpendicular to the fixed bottom plane, so lies in the bottom plane, since the middle norm is nonzero. The top component of η(Φ) is zero because p=q=0. Thus η(Φ) lifts to an element of n⊥∩T, using unimodularity to adjust the lift by a multiple of λ. This is the inertia-fixed subspace. The map Φ−1 is invertible on its rational span since again the 3-primary local torsion is finite. Solving the Frobenius equation there proves Kummer membership. The case N₀=0 already has the same proof as good reduction. This finishes all tame places in the ordered setting.

In the quartic family of descent.md the only possible tame ramification of p or q occurs over 19. In fact the collision above requires a nonzero valuation of b, which has numerator and denominator of norm 76 up to sign. At 2 both have valuation one since the quadratic field is unramified there, so b is a unit. At 19, Δ≠0 persists by the residue-degree computation of §2 as the ordering field has two-power degree. Thus the tame local condition here is exactly unramifiedness of p,q at 19. For example j=0 has s³ ≡11 at r≡9 mod 19, hence 1+s³ is a unit. The roots determining x and 1−y have valuations zero and three in some order, giving the unramified case. The conjugate prime follows by the label symmetry. All j ≡ 0 mod 19·61 in the family meet these same tame conditions.

For the passage from the ordered field to the original local field use [Alexeev–Schreieder, Theorem 1.2](https://arxiv.org/pdf/2609.15930#page=2). The degree of each completion of the ordering extension is a power of two.

An exact parameter criterion at 19 follows as well. Use the place of Q(r) with r≡9 mod 19. If s is not a unit, collision of x with 0 and y with 1 is impossible since that would give s³≡−1. For unit s put n=v₁₉(1+s³), with v₁₉(19)=1. The two roots x,1−y have product of valuation three. For n=0 their valuations are 0 and 3, for n=1 they are 1 and 2, and for n≥2 both are 3/2. In the last case the discriminant has valuation three and the completion of the ordering field has ramification index two, so the normalized valuations of the roots are three. Thus the only insoluble case is **v₁₉(1+s³)=1**. This local criterion extends to the whole family of descent.md satisfying the 61-congruence, and wild.md shows that the same criterion decides existence of a Brauer–Manin family there.
