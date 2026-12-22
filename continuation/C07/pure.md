# C07. The pure-cubic commutator in the reversed elliptic pencil

This gives a conditional result for **all** rational reversed frames with d≠0 and independent u,U, including the remaining three-adic cases of C07/result.md. It takes **(E) over Q and ordinary Schinzel for pairs of degree-three polynomials**. No further prime hypothesis is needed, but the extra Schinzel assumption matters. The proof applies the method of C21/result.md and C21/exceptional.md. The new point is the pure-cubic substitution, for which the resolvent formulas with a nonzero linear term in those notes do not apply. The additional case [u]=0 in §5 uses Schinzel for a pair of degrees 2,3.

## 1. Statement and direct reduction

Take the cyclic surface of paper/reversebridge.tex over Q, K=Q(ζ), with w≠0 and d≠0, where u and U are independent in Q×/Q×³. Write R₀=d³−U≠0 and h=[R₀]. Assume everywhere local solubility. Under the two assumptions above the surface has a rational point.

For completeness the norm-coordinate change in notes/reverse-pencil.md works over Q. Let A₁,A₂ be the two conjugate coefficients, ω³=A₂/A₁, with the involution sending ω to ω⁻¹. The involution commutes with the cubic rotation. In the cubic field D of w put

    η = d x₀ + A₁ω x₁ + A₂ω⁻¹ x₂,       Tr η = 3d x₀.

The transformation to the three conjugates is invertible by the Fourier determinant. Multiplying the equation of the surface by A₁A₂ gives Nη=R₀(x₀³+Z³/u). Equivalently the section s=Z/x₀ has equation

    C_a(D) : Nη = a(Tr η/3)³,    a=H(s)=R₀(1+s³/u)/d³,   G=H−1.

The H- and G-roots are the translates ζ^i A,ζ^i B where A³=−u, B³=uU/R₀. If B can be taken rational, then a=1 gives the rational point η=1 in the norm coordinates. Otherwise both polynomials are separable and irreducible. Their cubic characters over K may be dependent. The discriminant signs of H,G are χ, while that of D is 1.

Use the elliptic curve E_a in split norm coordinates, with a coordinate flex as origin and Q the order-three translation given by the coordinate cycle. Write φ for quotient by Q, ν for its dual, and E′ for the quotient. The section class is the image of ±w under the ordinary kernel inclusion. The kernel of ν is μ₃. The dual boundary of Q is ±[a]. These are the first calculations of C21/result.md, or C07/result.md §1. Use the local table there, with H corresponding to P₀ and G to P₁. A good H-prime has zero primary condition and full dual condition. A good G-prime has full primary and zero dual. If it has χ=−1 the G conditions coincide with the unramified conditions. Other good places including poles give the unramified pair.

## 2. The scalar cuts

As in C21, prescribe a smooth section with a local point at every old place by local density. The smooth surface and the nonempty open section domain give such points by the implicit function theorem at local points. Shrink the old parameter balls to keep the Kummer groups constant. Include all primes of bad reduction of the constants, root fields and the coefficients, 2,3, the discriminants and resultant, and all small primes. Impose unramified conditions elsewhere.

Cut the abstract dual Selmer space down to a subspace of ⟨b_G⟩, where b_G is the sign-valued class [uU/R₀]. For each other class prescribe a good split G-root prime with nonzero reading of the class, possible by independence over K and Chebotarev. Then prescribe G of valuation one there. This drops one dual dimension without increasing the primary by the orthogonal switching argument. Next cut the primary down to ⟨w⟩ by H-root primes splitting w. A primary class independent of w has ordinary sign and cannot be a combination of w and the H rotation, whose sign is χ. Thus the required prime again exists. Every switch is from an unramified line to zero in the chosen direction and from its dual to the full local condition, so the selection of a nonzero old evaluation prevents growth on the other side by reciprocity.

If the dual space is zero, proceed directly to §4 without the extra prime. Otherwise we have the pair ⟨w⟩,⟨b_G⟩. We will add one place ℓ and one dual character y, using the variation between two H-roots at that place.

## 3. A pure-cubic root calculation

In this residual case the leading coefficient p=R₀/(ud³) admits a norm lift, meaning there is an element m₀ in K(B) of norm −p to K. Indeed the local Kummer assumption on b_G gives a lift to the three-division module of E_a at every old place since a local torsion boundary lifts to a ternary boundary. The module is the extension of the sign line by the ordinary line whose extension character over K is [1−a]. This follows from the Fourier flex R(M)=(0,−M,1), M³=1−a, satisfying R(ζ M)=R(M)+Q in the chosen orientation. Thus [1−a]∪b_G vanishes locally, equivalently 1−a=−p N(s−B) is a local norm. At other places −p is a unit and the extension unramified. Apply the cyclic Hasse norm theorem over K. Fix m₀ and its conjugates m_i indexed by ζ^i B, adding their exceptional places with good parameters if necessary.

For the chosen s put

    U_i³=m_i(s−ζ^i B),       M=∏U_i,        M³=1−a.

On G_K define σU_i=ζ^{e_{σ,i}} U_{i+b_σ}, σB=ζ^{b_σ} B, and p_σ=Σ i e_{σ,i}. The cocycle F_σ=b_σ R(M)−p_σQ lifts b_G. Indeed p_{στ}=p_σ+p_τ−b_τ Σ e_{σ,i}, exactly cancelling the phase on R. Rephasing the U_i changes the weighted sum by b_σ times the sum of the rephasings and cancels the change of R.

Choose ℓ large, split in K,D and K(A), with [U] nonzero on its Frobenius, avoiding the fixed exceptional sets. This is possible because [u],[U] are independent and the ordinary w has the opposite eigensign. The two choices are H of valuation one with s reducing respectively to A and ζA in one fixed embedding into Q_ℓ. These give identical local Selmer structures. The primary stays ⟨w⟩ because its local condition is decreased and w vanishes. The dual gains one dimension by orthogonal duality, giving ⟨b_G,y⟩ with y ramified at ℓ. The same y can be kept for both choices.

At either H-root t, choose the radicals of m_i(t−ζ^i B) with product 1. These units give the unramified local p-character for the corresponding nearby parameters by taking the cube root M near 1. The ratio V_i of the radicals for ζA and A satisfies

    V_i³ = ζ s_{i−1}/s_i,      ∏ V_i=1,       s_i=A−ζ^i B.

For V=V₁V₂² one obtains

    V³ = s₀s₁/s₂² = (A³−B³)/s₂³ = (dA/s₂)³/R₀.

Thus under a local σ fixing A and ζ and rotating B by one, σV/V=ζ^(−h_σ)s₂/s₀. But if p^Δ is the difference of the two weighted exponents, the definition also gives

    σV/V = ζ^{p^Δ_σ} V₂V₀²/(V₁V₂²)
          = ζ^{p^Δ_σ} V₀³ = ζ^{p^Δ_σ+1}s₂/s₀.

If σ fixes B then σV/V=ζ^(−h_σ)=ζ^(p^Δ_σ). The case of rotation by two follows by inversion. Consequently **p^Δ=−b_G−h=−[uU]** at this embedding, hence is nonzero. For h=0 it is just −b_G. This is the unramified comparison needed in C21/exceptional.md. It is essential to include the correction from reindexing the G-roots. Taking only the cube class of V³ over the full splitting field would lose the comparison when h=0. At the conjugate embedding keep the same two local rational H-roots. The reindexing of G sends i to −i up to translation, while ζ is inverted, so the two changes of sign of the weighted exponent cancel. Translation has no effect since the unweighted sum vanishes. The choices of m_i under conjugation disappear in the ratios. The two local invariant differences are therefore equal.

## 4. Terminal primes and the alternating test

Use the original degree-three pair specialization of C21/result.md, once for each chosen ℓ-branch when applicable. Explicitly substitute a rational arithmetic progression respecting the old balls and one of the two conditions at ℓ. At G require the remaining prime to have χ=−1. If necessary insert a harmless prime with a G-root and χ=−1 of valuation one to correct this sign, which is fixed by the old valuations, the character conductor and the real sign. Such primes exist by odd degree, or directly since cubes are bijective in those residue fields. Refining the progression preserves all balls. After clearing denominators, stripping the prescribed contents and choosing positive leading signs, there is no fixed prime divisor of the product. At prescribed primes the normalized constants are units and the varying coefficients can be made arbitrarily divisible. Elsewhere there are at most six excluded residues. The pair remains irreducible under the common affine substitution. Schinzel now gives exactly one new H-prime and one new G-prime, each of order one and distinct by the resultant. No test in the argument requires Frobenius control at these primes beyond the stated sign.

The final H-prime splits w by reciprocity for the cyclic norm symbol (D,a). Everywhere else the section class is locally trivial by the preserved conditions on w, and points with nonzero trace give the norm condition. At the H-prime valuation one forces splitting. The primary therefore stays ⟨w⟩, and the dual gains the torsion boundary [a], independent by its fresh valuation. In the branch without b_G this already gives a trivial dual Sha kernel.

Otherwise each specialization has dual space ⟨b_G,y,[a]⟩. For completeness here is the obstruction detecting that at least one has dual Sha kernel of dimension two. Work over K. For each completion choose a local point P_v of E_a with ν-boundary b_G and lift F_v−∂₃P_v through the ordinary kernel to a class z_v. Then

    Σ_v inv_v(z_v∪y_v)

is independent of local choices by Kummer orthogonality, and must be zero if the image of b_G in Sha(E′) comes from φ Sha(E_a). Indeed such a preimage is killed by three. A three-division representative can be adjusted by a global ternary boundary to project to b_G and is everywhere locally a ternary boundary. Its difference from F is the image of a global ordinary class, so the assertion follows by reciprocity. No finiteness over K is used here.

At the old places these terms are identical by the section balls and étale continuation. At other good places all terms are unramified, including poles where the three radical orders agree and the weighted and unweighted sums of inertia phases vanish. At the G-primes y vanishes by the local condition. At H-primes the split Tate calculation of C21/exceptional.md applies. The torsion point Q is a component point and R(M) for M near 1 is a smooth identity-component point of order three. Thus b_σ R(M) is a local ternary boundary in the identity torus and z_v can be taken to be −p_σ Q. Away from ℓ the radical units make this unramified, as is y there except at old places. At ℓ the difference from §3 pairs a nonzero unramified character with the ramified y. The two embeddings give equal nonzero contributions. The sums for the two specializations differ by a nonzero scalar.

Therefore in at least one specialization the image of b_G lies outside φ Sha(E_a). By perfect alternating Cassels–Tate duality under (E) over Q, the annihilator of the dual kernel is the image of φ. Its pairing restriction to the dual kernel is nonzero and that kernel has dimension at least two, hence exactly two by the dual torsion line and the dimension bound. In either branch the dual kernel dimension is even. The primary kernel dimension is at most one and is even by the square-order ratio for adjoint isogenies on finite 3-primary Sha. So w is Kummer and the single resulting section has a rational point.

This argument makes no use of a normalized J polynomial or of a nonzero linear coefficient of H. It applies also to d=−2, U=−9 with no condition at three beyond local solubility. It does not remove the cubic Schinzel assumption.

## 5. When u is a cube

Suppose instead that [u]=0 and [U]≠0. The same conditional conclusion holds with Schinzel for a pair of degrees 2,3. The following simpler specialization was suggested by C27. It removes the linear output and the auxiliary primary character used in the general two-factor construction of [C17/reducible.md](../C17/reducible.md) §§2–4.

Take A rational. If G is reducible we have the point in §1, so suppose it irreducible. All dual and primary cuts in §2 still work, because the H-root field is trivial over K. In the residual case the prime ℓ in §3 needs only to split K,D with [U] nonzero. Its two H-root choices remain available, and the ratio computation gives p^Δ=−[U].

Use s=A+1/t, so that in homogeneous coordinates S=A t+1,T=t. Every prescribed local ball of s contains parameters off A and can therefore be attained on an open t-ball. Then

    H(S,T)=p (3A²t²+3At+1),      G(S,T)=H(S,T)−t³.

The first polynomial is an irreducible quadratic since its discriminant is −3 times a square, and the second is an irreducible cubic by the invertible binary change of coordinates. Include the primes of the substitution in the fixed set. As in §4 take an arithmetic progression matching the t-balls, correct the G sign if necessary, and apply the degree 2,3 Schinzel assumption after normalizing the contents. The binary pair has no new common divisor because S−A T=1. There is just one terminal H-prime and one inert G-prime. The same norm reciprocity, alternating comparison and parity argument in §4 therefore apply. In particular a prescribed branch near A at ℓ causes no difficulty, since it is simply an old pole of t and has already been included in the progression.

For d=−2, R₀=1 and v₃(uU) nonzero modulo three, C27 observed that the H-root detector can even be omitted when the local calculation in [C27/result.md](../C27/result.md) applies. Taking s=0 at three gives a=−1/8 and the full ordinary condition, so the dual condition is zero, excluding b_G. The comparison above does not require that simplification.
