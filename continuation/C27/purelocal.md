# The constant branch removes the dependent cubic detector at d=−2

This is a supplementary argument to C07 `pure.md` and C21 `pencil.tex`. It concerns the reversed frame over Q with d=−2, U=−9, R₀=d³−U=1. It uses the local and global calculations on a single elliptic section in C07 §§1–2 of `pure.md`, including the ordinary/sign isogeny conventions. The new observation removes the coincident-root-field difficulty when [u]=[U]. It also simplifies the [u]=0 case and some independent cases. No conclusion below removes the prime-pair assumption.

## Claim

Assume local solubility of the surface, finiteness of the 3-primary Tate–Shafarevich groups of the elliptic curves used over Q, and ordinary Schinzel for pairs of irreducible polynomials over Q with no fixed prime divisor of their product, positive leading signs and the usual removal of contents. When [uU] is nontrivial over Q₃, the surface has a rational point. The required polynomial degrees are

* 3 and 3 if [u]≠0,
* 2 and 3 if [u]=0.

In particular **[u]=[U] requires only the cubic pair**. If [uU]=0 globally the surface has a point without assumptions, as below. Thus all dependent [u] cases in this frame are covered by the indicated hypotheses. The independent cases with [uU] trivial at three remain covered, under the stronger elliptic commutator argument and the same cubic-pair prime hypothesis, by C07 `pure.md`.

## Sections and the old place at three

Write w for the ordinary character and D for its cyclic cubic algebra. The split w=0 case and the case unramified away from three already have a point by C27 §1. Use the section parameter s=Z/x₀ and

    a=H(s)=−(1+s³/u)/8,     G(s)=a−1=−(s³+9u)/(8u).

Then Nη=a(Tr η/3)³ is the twisted plane section, for a≠0,1. The split curve E_a has the rational order-three translation Q from cyclic permutation. Use φ for the quotient by Q and ν for the dual. The section class is the image of ±w under inclusion of this ordinary kernel. The ν-boundary of Q is ±[a]. These are the isogenies of C07 `pure.md`. If [uU]=0 globally then s³=uU is possible and a=1 gives η=1, hence a point on the surface. Otherwise G is irreducible.

At three take s=0. The curve a=−1/8 is smooth and **every** ordinary local cubic character is φ-Kummer there. Indeed its twist is the branch of C27 §1. The trace and norm representatives there give points for the split algebra, the unramified field, and all three ramified cyclic cubic fields. Thus the local φ condition is full and by local duality the ν condition is zero. This remains true in a sufficiently small open parameter ball. One direct proof is to choose a point for each of two independent twists, then use smoothness and the implicit function theorem. Equivalently use local constancy of the isogeny Kummer conditions.

In particular the possible fixed dual class b_G=[uU] of the G-root field is excluded at three whenever [uU]₃≠0. At [u]=[U], taking the representative u=−9 gives H=(s³−9)/72, G=(s³−81)/72. Even though the two cubic root fields coincide, b_G=[81]=[3] is nonzero at three, so no detector for this class is required.

There is a second sufficient local test. At any finite q unramified in D with v_q(uU) nonzero mod three, the same choice s=0 works to exclude b_G: the unramified line is in the φ condition by C27 §1, and the class b_G pairs nontrivially with it. This includes q=2. Likewise w_q(uU)≠0 at any place excludes the class in every locally soluble parameter ball, since w is itself in the φ condition. Either test may replace the nontriviality assumption at three.

## The two cuts and specialization

Choose the other old places and smooth soluble local section balls as in C07 `pure.md` §2, including all bad constants, resultants, small primes, and character conductors. Local solubility gives these balls since the surface is smooth and the domain of smooth sections is dense in its local points. Prescribe unramified conditions away from the old places. Call the resulting ordinary and sign scalar Selmer spaces Y and X.

First kill X. For each nonzero class x∈X, it is independent of b_G by the preceding obstruction, also over K=Q(ζ) by degree two restriction. Choose a fresh good prime split in K at which G has a root and x has nonzero unramified reading, using Chebotarev on the two Kummer extensions. Prescribe G of valuation one there. The new ν condition is zero and the φ condition is full. The dual dimension drops by one and no new primary class can arise, since its possible new ramification would contradict reciprocity against x. The existing ordinary classes persist. Repeat to X=0.

Next kill Y down to ⟨w⟩. For a class independent of w choose a good prime split in K and w, with an H-root and nonzero reading of the chosen class. Its reading is freely available because the ordinary classes and [−u] have opposite involution signs over K. This also applies if [u]=0. Prescribe H of valuation one there. At such a prime the φ condition is zero and the ν condition is full. Reciprocity against the removed primary class prevents any dual growth. These steps are exactly the ordinary isogeny switches of C07, so we end with (dim Y,dim X)=(1,0).

When H is irreducible, use the variable s. When [u]=0 take A rational with A³=−u and use instead

    s=A+1/t.

The homogeneous coordinates (S,T)=(At+1,t) make S−AT identically one. Thus

    T³ H(S/T)=−(3A²t²+3At+1)/(8u),
    T³ G(S/T)=−((At+1)³+9u t³)/(8u).

The first is irreducible quadratic by its discriminant −3A² and the second irreducible cubic by the invertible fractional-linear substitution and G(A)=−1. All section balls may be shrunk away from s=A and transferred to t; in particular s=0 corresponds to t=−1/A. In the displayed substitution the factor T³ only clears denominators, and outside the prescribed primes t=0 modulo a prime poses no issue since the two numerators are units there. This removes the separate linear-prime output. An incidental pole is an ordinary unramified place of the pencil, as in C07 §1.

Take a rational affine progression in the chosen variable meeting the finitely many prescribed balls, clearing denominators supported at these places. At those primes refine so the output valuations are fixed and the normalized constant terms are units. At all other primes the product excludes at most six residue classes, all small primes having been included. Hence after removing fixed contents and choosing leading signs there is no fixed prime divisor. Require the remaining G-prime inert in K. Its sign is fixed by the residue modulo three after normalization, the prescribed valuations and the real sign. As in C07 §4, if necessary include a further large inert G-root prime of valuation one before the final progression, using local primitivity there. Such primes exist since cubes are bijective modulo primes congruent to two mod three, and the G-root is different from the pole of the fractional-linear substitution. This new content reverses the required quadratic sign and does not change either Selmer condition. All choices at the earlier primes, the real direction and the previously prescribed content are retained.

Ordinary Schinzel now supplies one new H-prime and one new inert G-prime, distinct by the resultant. The G-prime leaves the two conditions unchanged. The new H-prime splits w. Indeed w pairs trivially with [a] everywhere else, by local points giving the norm condition at old places, and by unramifiedness at other places including poles. Reciprocity and valuation one at the new H-prime force the assertion. The φ condition there decreases to zero but preserves w. The ν condition increases from the unramified condition to full, adding at most one dimension. The rational torsion boundary [a] has fresh valuation one and attains that dimension. Thus the actual scalar groups are Y=⟨w⟩, X=⟨[a]⟩.

The dual Sha kernel is zero. The primary kernel has dimension at most one and has square order by adjointness of φ,ν on the two finite 3-primary Sha groups with their perfect alternating pairings, as in C27 §4. Therefore it vanishes. The chosen section has a point and gives a point on the surface.

## Scope

The specialization relies on precisely the stated prime-pair hypothesis, in addition to elliptic finiteness and the ordinary elliptic pencil local calculations from the draft. It does not assert an unconditional Hasse principle. No higher-dimensional abelian Sha hypothesis, degree-nine specialization or commutator detector is used in this argument.
