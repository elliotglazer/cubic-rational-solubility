# Inert H,P terminals for the fixed independent γ branch

This is a variant of [fixedbranch.md](fixedbranch.md). It removes all four H,P columns from the sign rank test, while preserving the possibility of the actual branch argument. It does not eliminate those columns from the ordinary rank test. The adjustment of the indices to the unknown inert factors of the third cubic G is also a separate question.

## 1. Local schedule

Assume the d=−2, h=0, U=−9 reversed frame with v₃(u)=2 modulo three and ramified w₃. In the degree formula below let f≥1 be prime to three. Take a totally imaginary k with

    f+6 copies of Q₃,    f copies of F=Q₃(∛3),        [k:ℚ]=4f+6.

As before, polynomial approximation realizes these completions and any fixed compatible non-three data. At three take c=γ=0, small m in any desired class M at the rational copies, and M=[1+∛3] at the cubic copies. At split old places use the same tests as in [fixedbranch.md](fixedbranch.md). The scalar signs at ±c agree. At the four fresh H,P primes require **unramified primes inert in K/k**, with trivial w,γ. The sign evaluations of u,U then vanish automatically and every unramified sign class is zero. Both H,P pairs have the requisite even quadratic product after C08's local cube scaling. All earlier local preparations are preserved by that scaling.

At these four primes c is ramified and T=M₀=±c as classes. Over the split unramified quadratic extension all scalar spaces are the given ramified line and both branch coordinates are on this line by the torsion comparison at U=0. Descent through degree two gives the full sign space and zero ordinary space on each scalar copy. Likewise all sign pairs are allowed on the branch and the ordinary branch condition is zero. Indeed the line of c is invariant under inversion of ζ as a cube class, so has no ordinary component. The same facts follow from the unramified and ramified local dimensions. Hence there are **zero sign slots, four ordinary slots** for each of the three scalar pairs. The ordinary tests in the joint lower comparison are automatically unramified at these primes and required to vanish there. No sign columns Δ are needed to force this.

## 2. Branch ranks

The scalar index before these four primes is −1−(f+6)/2+f/2=−4, moving to zero afterwards. The pure sign index is higher by 2(f+6), the pure ordinary index higher than the opposite scalar index by 2f. Make the preterminal scalar cuts to

    X_e=0,         Y_e=P₀+⟨γ⟩,         dim P₀=3,

with P₀ vanishing at the three-adic places. The necessary terminal evaluations on P₀ have rank three. As in C08 [branch.md](../C08/branch.md), prescribe the two H and P sums equal and nonzero, and their respective first columns independent modulo that common sum. Ordinary characters independent modulo w,γ can take these values at two inert primes subject to the same product as at two split primes, by disjointness from the quadratic extension. This describes the scalar rank assumptions. No simultaneous assertion on other axes is made here.

The final scalar groups are X_e=⟨c⟩, Y_e=⟨γ⟩. Every old sign class is automatically zero locally at the four inert outputs, and the new possible sign valuations have dimension at most one by ordinary evaluation rank three. Ordinary ramification is impossible there. The same local annihilator argument as in [fixedbranch.md](fixedbranch.md) then gives

    X₁=𝓧+⟨c⟩,       dim 𝓧=2(f+6),      dim Y₁=1+2f,

where 𝓧 is the entire preterminal pure sign group. It is fixed throughout these changes. Restriction to the f+6 rational completions gives an isomorphism from 𝓧 onto the sum of the pure sign modulo scalar quotients, since it has zero scalar kernel and the dimensions agree. The corresponding ordinary quotient is exactly the sum over the f cubic completions. The primary pairings thus have ranks 2(f+6) and 2f. The second projections are supplied by (U,c) and z=(−w,−γ), respectively. The two opposite torsion classes imply that the sign kernel on Sha has dimension exactly 2(f+6) with nondegenerate pairing. The pure ordinary class (γ,0) is Kummer by the scalar calculation as before. The ordinary kernel on Sha has dimension at least 2f and at most 1+2f. Under finite 3-primary Sha on the respective varieties the comparison of square orders with the opposite kernel gives dimension exactly 2f. Vanishing of the primary z row suffices for z Kummer.

The old constants and fixed-test comparison continue to use C08 [result.md](../C08/result.md). Its relative primitives use the odd-degree extension E=L_wL_γ in which all four output primes split. The auxiliary 3-ray comparison is unchanged by imposing inert quadratic Frobenius at both primes of each input. One can keep it unchanged under the commutator variations. At the changing output primes the fixed tests vanish. The status of moving second-coordinate tests ramified at G is unchanged and is not settled here.

## 3. Changes in the mixed comparison

Use the cochain equations and the fixed-product Frobenius input of C08 [spin.md](../C08/spin.md), assuming the scalar cuts, fixed tests and z row just described. The comparison for the actual branch carries over with the following modifications.

1. The extension W=EK(∛a : a∈𝓧) is still fixed before the rows. At each H₀ prime the Frobenius on W is a reflection of order two. Indeed w,γ vanish and the remaining 3-vector space has inversion action. Each selected prime of W over this terminal prime therefore has residue degree two. Matching lifts in the invariant ray field over W gives a near-one generator of the ratio of matched lifted divisors. More precisely one can equally match just the full Frobenius at a prime of the input field. Its **square** gives the equality of ray classes for the corresponding primes of W. In the norm down to k each such ratio contributes the square of the base prime ratio. Squaring the generator once more therefore supplies exponent e=4≡1 modulo three on H_i/H₀ after the norm-unit adjustment. The latter uses sufficiently deep unit detection as in C08, with [W:k]=2·3^r. If a further square is needed to clear the factor two, use fourth powers to retain the prescribed residue of e. The detection depth may be raised at will since W is fixed.

2. The inactive baseline terminals are cleared by the matched principal quotient generators over k exactly as before. At the active terminals all sign pairs are admitted, so the Δ corrections to put p,q on the proper lines can be omitted. The mixed differential uses the same weighted roots on E and on the degree-nine subfield L_γ k(∛a) of W. Its cochains remain over k. At a P terminal the classes a,t and the sign cochain π are locally zero when unramified, using normalized representatives or restriction to K. The ordinary R is zero at the baseline by the near-one prescription. All local comparisons may be read over K, where the Frobenius at an inert k-prime is the square of its k-Frobenius.

3. To change a prescribed U_{i,a} in C08 (5), use exactly the triple commutator of that note. On sign and lower coordinates its readings vanish. It is invisible on every E-ray field used for the column. Its change in U is an ordinary central coordinate, so multiplying the inert Frobenius by this commutator changes the squared Frobenius reading by twice the selected unit. This also follows immediately from dU=a∪π+R∪γ on the commutator and its products with the inert Frobenius, since a,π,R,γ vanish on the commutator. Conjugacy of the squared reading is harmless at the places where those four entries vanish on the square. The commutator is still over the input field L_{w+γ}; its effect on the required product in the abelianization there is zero.

These facts use no joint distribution on G sites. They permit the finite comparison with 3^{2(f+6)} rows including the baseline and two columns, assuming the indicated full Frobenius input. Its size is large even for f=1. The conclusion is the actual branch at the old places and H,P outputs. Constructing this grid together with the scalar selection on G remains open.

## 4. Omitted and companion indices

Write s for the number of fresh inert G factors. At each rational completion let (a,b)=(d_X(M+U),d_X(M−u)). The possible pairs are

    (0,1), (1,1), (1,2), (2,0), (2,1).

In fact M₀−T=u+U has valuation one modulo three. The table follows from C07 §4.1. At each cubic completion the pair is (1,1) by C08 [donor.md](../C08/donor.md). The final indices, without any further old inert adjustments, are

    I₀ = Σ a − f + s,          I_T = Σ b − f + s.                     (1)

For any fixed upper bound B on s, choose f≥3B+12 prime to three. An explicit prescription attaining I₀=s−B, I_T=2+s−B is given next. It is important here that the required upper bound B can be held independent of f under the comparable-exponent angular treatment in [products.md](products.md).

Put x=B+4. Use x copies of (2,0), f−B−2x copies of (1,1), and the remaining B+6+x copies of (0,1). This gives f+6 total rational contributions, with sums (f−B,f−B+2) as required. The lower bound on f ensures all multiplicities are nonnegative. If s were known, adding B−s old inert test primes with c=0 and M ramified would make the final indices exactly 0 and 2. Each such place adds one to both scalar indices and keeps all branch groups unchanged.

There is an elementary switch for a known pool of such places. Take a good inert prime splitting E. In the notation of C08 [selectors.md](../C08/selectors.md) §8 let g=v(G) be 4 if A_i≠C_i and 5 if A_i=C_i. Let h=v(H) be 3 if B_i≠1 and 2 if B_i=1. Always g>h, so P has valuation h, c=0 and M has valuation g−h modulo three. This valuation is nonzero except when A_i=C_i and B_i=1. To realize these orders use angular perturbations of the s-input at precision four, cancelling the leading digit exactly on equality, and giving the next digit a nonzero value there. Alter t at precisions two and three using the b multiplier. The c multiplier has precision four and does not affect those choices. All base units are cubes at such a prime, and the simple angular roots exist because E splits there. This implements the same sparse removal gate with c constantly zero.

Each nonhit in this gate costs one in (1). Thus freely increasing the number of duplicate sites would also require increasing f. A uniform comparison between that number and all field-dependent lower constants has not been proved. In particular this observation alone does not justify choosing the inert index correction after seeing the factorization. The other ordinary mixed rank and moving-lower issues also remain.
