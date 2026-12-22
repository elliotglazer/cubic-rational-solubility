# Unequal scalar conditions and a degree-seven completion

This is a local construction for the outstanding a=2, ramified w₃ case in C07, after the obstruction in C27 `uniform.md` and `split.md`. It uses the notation of C08 `branch.md` and `spin.md`, `paper/reverseconic.tex`, `paper/reverselower.tex`, and C27 `local-branches.md`. It is independent of the prime and Sha hypotheses. No assertion of global realizability is made.

## 1. Construction and local dimensions

Let F=Q₃(s) with s⁷=3. Put E=F(ζ), π=2ζ+1, θ²=−s choosing θ⁷=π, so θ¹⁴=−3 and E/F has involution θ↦−θ. Write v for the integral valuation of E. Set u=9·4^j locally up to cubes, j=0,1,2, and U=[9]. Let W=ζ^b β^r with b=±1, r arbitrary mod three, β=(1+3π)/(1−3π). This represents every ordinary cubic character w from Q₃ ramifying at three, up to the chosen generator.

Choose h=±1, and set

    A=h·4^j θ⁴,   V=−1+θ⁴,    ℓ=A(1+V³)/(1+A V³),    C=1−ℓ.

Here A is an auxiliary scalar of class u since θ²⁸=9. It is not the coefficient called A in reverseconic. We take ℓ as the conic parameter called m there. For λ=0,1,2 put

    d_λ=1+λθ³,      B_λ=W·(bar d_λ/d_λ)³,      H=(ℓ²−1)/(1+ℓ B_λ).

The ratio B_λ has norm one and class w, so may be used as B_* in reverseconic:inverse. Indeed if a coefficient of class u+w has conjugate ratio differing from B_λ by a norm-one cube, the cube root is also norm one by μ₃(F)=1, and Hilbert 90 gives the coefficient change. As v(B_λ−1)=7 and v(ℓ)=16,

    [H]=[bar H]=c=[C],     γ=0,    M=c+[ℓ],    T=M−u.

The first equality follows by comparing −H with C, whose quotient is (1+ℓ)/(1+ℓ B_λ), equal to one through grade 21. The other equalities are the conic identities. More precisely

    ℓ ≡ h θ¹⁶ + θ²⁰  modulo valuation above 21.

This follows by expanding 1+V³=θ¹²(1−θ⁶+θ¹⁰). The companion point is explicit. Take H_T=V³ C. Then [H_T]=c and

    1+V³ C = ℓ/A,     [H_T(1+H_T)]=c+[ℓ]−u=T.

Thus the actual paired and companion constraints hold. The omitted class is γ=0. Also w∈Y(c), so the branch class z=(−w,0) holds. Below we verify this last assertion and the following dimensions. The symbols X,Y denote sign and ordinary scalar images respectively, with X₀,Y₀ at label M₀=M+U.

| local condition | sign | ordinary |
|---|---:|---:|
| E(c) | 3 | 5 |
| E(−c) | 3 | 5 |
| sum of the two | 4 | 6 |
| pure first branch projection P | 6 | 6 |
| companion h=1 | 4 | 4 |
| companion h=−1 | 5 | 3 |
| omitted | 5 | 3 |

In particular w∈Y(c) and w∉Y(−c). The equality of the dimensions of the two scalar conditions hides a genuine difference of their spaces. The sign branch is larger than their sum.

The linear ray symbols at three do not require a cancellation with another such place. For x=1+ℓ,y=−1+ℓ the classes are −c,c and both pair trivially with w by depth 16+7>21. The contribution of D=2 uses global reciprocity exactly as in C07 §4.3. For the norm ray the γ−c term is sign, so its pairings with u,U vanish by conjugation, and its pairing with w again vanishes by depth. The class of ℓ²−1 is zero. The valuation of ℓ over F is eight, even. These checks concern just the contributions of this completion.

## 2. Verification of the dimensions

Grades in this section are the leading grades of an echelon basis over F₃ for the indicated subspace of E^×/E^{×3}. The valuation quotient has grade zero. The sign and ordinary dimensions count even and odd grades respectively since E/F is ramified with residue field F₃, the involution acts by parity, and these invariant subspaces are semisimple. Each W(t) has dimension eight over E by the λ²=−3 isogeny index.

For c or −c use the representative R=C or C⁻¹. One point has H the root near ζ of H²+H+R=0, Z=1 in the twist. Seven further points use the following construction. For a parameter P take H near P³ solving

    H(1+H) = R P³(1+P)³,       Z=−P(1+P).

Use P=1+θ^i with i=2,1, then P=−1+θ^i with i=2,3,5,6,7, in that order. The roots lift by Hensel. For P near 1 the error valuation 14 is greater than twice the derivative valuation 3i, and for P near −1 the derivative is a unit. The formula (5) in `uniform.md` verifies the leading grades. For the companion use P=−1+θ^i for 1≤i≤7 and the torsion class. For h=−1 add a root near 1+θ² of H²+H+T=0, where the representative T=C(1+V³ C)/θ¹² has depth four and residue coefficient −1. For the omitted axis use its torsion class and the roots H=−1+x, x small, x(1−x)=(Cℓ/θ¹⁴) θ^(3i) for 0≤i≤6. Here Cℓ/θ¹⁴ has valuation two and is a representative of M₀.

The results of multiplication and cube elimination in `profile7.py` are

    W(c), W(−c)     7,8,11,16,17,19,20,21   each
    W(c)+W(−c)      7,8,10,11,13,16,17,19,20,21
    W(T), h=1       4,7,10,13,16,19,20,21
    W(T), h=−1      2,4,7,10,13,16,20,21
    W(M₀)           0,2,5,8,11,14,17,20.

All single scalar groups reach dimension eight. The restricted classes of ζ against the listed basis of W(c) reduce to zero. In full detail the expression for −[ζ] for h=1 is (2,0,1,0,2,2,2,2) in the given order, and for h=−1 it is (2,0,1,0,1,2,1,2). In W(−c) a nonzero residue at grade 13 remains after reduction. Both scalar groups contain the unramified line (grade 21), so these statements apply to w as asserted.

For completeness the calculation of P uses the middle obstruction of `local-branches.md`. It also works with unequal spaces. On their intersection choose representatives of a common scalar y on both twists and take the class of f_R(P_+)f_R(P_−) on D=E(α), α³=C, modulo restriction of W(c)+W(−c). Changing either representative by λ times a point gives exactly the indicated ambiguity. After killing the restriction by such points, the remaining common middle character is a multiple of c, removable by changing a geometric λ³ division by S. Thus the kernel is the second branch projection. Its codimension in the intersection measures the excess of the pure first condition over the scalar sum by local duality.

The D-uniformizer is (α−1)/θ⁵. In D the restricted scalar sum has grades 31,34,40,43,49,59,61,62,63. The six relations on the sixteen displayed scalar generators give a basis of the intersection. The obstruction values from those relations give two further grades 10 and 52. Both are even, so this is entirely sign excess. Indeed the obstruction from an ordinary y has sign value, and conversely, since it is a middle coefficient along T after the top coefficient on R₀ in a 3-division. This also follows by conjugating the tangent pair. The ranks give the displayed table.

Put L_X=X(c)+X(−c). The sum L_X+X₀ has exactly the seven leading grades

    0,2,8,10,14,16,20.

The union of the two lists already gives this many. Neither the classes in L_X nor any combination of them with X₀ can have grade four: to eliminate grades zero and two one cannot use the two leading generators of X₀, and the others start at eight. Thus the missing quotient is one-dimensional and is detected by any class of grade four. Even P_X+X₀ has that codimension. Indeed the only possible nonzero ordinary intersection of Y₀ with Y(c)∩Y(−c) is the line of grade 17, which belongs to both scalar groups since their ordinary grades 17,19,21 exhaust the high ordinary filtration. Its middle obstruction is zero by `profile7.txt`. The class can be represented by 1−hθ¹⁷−θ²¹. The element U=[θ] pairs nontrivially with this line. Its grade-17 term is orthogonal by the Steinberg relation, while 1−θ²¹ is a nonzero unramified character. Thus the torsion column (U,c) would adjust the missing quotient if q′ were free.

## 3. A third-coordinate identity at γ=0

Use the conventions of C07 §2, C08 `spin.md`, and `local-branches.md`. Suppose more generally that w=w_−−w_+ with w_±∈Y(±c). Take points on the two twists whose λ³ divisions U_± have displacements

    w_± S+r_± R₀+p_± T_E,

where T_E is the ordinary CM torsion generator and λS=R₀. Apply h_D to (−U_−,U_+). On the three indices i=0,±1 the identities

    ρ^i S=S−iR₀−i²T_E,        ρ^i R₀=R₀−iT_E

are exact, since ρ=(λ−1)/2 and 3S=−T_E. Thus the displacement modulo diagonal R₀ is

    −w M₁ + (r_−+r_+)L₁ + (p_+−p_−)e₁ − (w_−+w_+)e₂,

using V₁=−S in M₁ of C08. In particular q′=0, p=r_−+r_+, and the third e₂ coefficient is b_v=−(w_−+w_+). Here and only here b_v denotes the local cochain in C08's third-coordinate test. For the present profile take w_−=0, w_+=−w. Hence **b_v=w**. The calculation is over E. It descends to F by the sign convention or by taking the quadratic trace divided by two, since the coefficients w,0,w to be retained already descend. If an opposite convention on all CM torsion generators is used one must make the same change in the third-coordinate basis.

Adding any member of L_X to p is possible without changing q′ or b_v. Indeed apply h_D to opposite λ² divisions with the chosen scalar displacements in the two factors. Their images have only an L₁ term and a free e₁ term, the diagonal R₀ being killed. Equivalently use the pure part of the unquotiented triple and C08's radical identity. An omitted-axis lower correction by X₀ is possible since γ=0. This leaves exactly the one-dimensional quotient computed above for the actual paired lower equation. The following adjustment removes that quotient without using (U,c).

## 4. Varying the paired lower entry

Keep a compatible root convention across the three local choices λ. More explicitly take α³=C with the involution fixing α, extend the bar involution to D in that way and use

    g_λ³=(1+ℓ)/(1+ℓ B_λ),      v(g_λ−1)≥9,     q_λ=α g_λ.

The root g_λ is available and unique at that depth by the cube map on principal units. Then q_λ³=−H. On the other paired point take 1/bar q_λ, since its tangent ratio is 1/bar H. Any fixed initial offset by a power of ζ may be transported throughout the three choices.

The changes of k_* are characters, since the labels, top characters and differential are identical. Upon restriction to D the scalar top c vanishes. Thus the actual second paired entries are the scalar Kummer values of the two λ inverses. Formula (C) and the preceding inverse in `local-branches.md` give their product as

    a(q_λ)/a(bar q_λ),            a(q)=(q−ζ)/(ζq−1).                 (12)

There is no need to split M±w for this computation. The ratios a(q) do not involve the Z coordinate. From the choice d_λ=1+λθ³, the difference between two distinct B_λ has valuation nine with leading digit proportional to the parameter difference. Thus the corresponding difference in g_λ has valuation 16+9−14=11 with anti-invariant leading digit. For q=q_λ we have v(q−1)=16/3. The exact identity

    a(q′)/a(q)−1=(ζ²−1)(q′−q)/((ζq′−1)(q−ζ))

shows that the change in the numerator of (12) has valuation 7+11−32/3=22/3, measured over E. In the denominator the leading change is opposite, since the leading digit of Δg is anti-invariant while α is fixed and both q−1 and bar q−1 have leading term α−1. Hence (12) changes at precisely integral D-grade 22. A fixed initial ζ offset gives the same leading difference, since v(ζ−1)>16/3.

By (4) in `uniform.md`, a unit in E restricts at grade 22 precisely at input grade four, up to the kernel ⟨c⟩ of depth 16. For nonzero valuation the restricted grade would be 10, as can be seen by comparing (C−1)/θ¹⁵ with ((α−1)/θ⁵)³. Thus the three changes of k_* are pairwise distinct in the missing quotient by L_X+X₀. This proves the following local conclusion:

*Given a fixed compatible choice of initial paired root offsets across these three alternatives, one can choose λ so that p+b₀+k_*+wc=0 for actual local lifts, retaining q′=0 and b_v=w.*

Indeed p and the branch top may be fixed throughout the alternatives since their local classes are unchanged. The discrepancy is a sign character by reversebridge:cochains. Its sole quotient value is killed by one λ, and §3 supplies the two actual lower corrections. This argument is local. A global application must ensure that the root offset changes used in comparing searches are as stated, or compensate the offsets through a global comparison. The existence of a local scalar choice separately for each offset is not a simultaneous global prescription.

## 5. Reproducibility and limits

The inputs and operations are in `seventh.py`, `profile7.py`, `lower7.py` and `extensions.py`. Run `python3 profile7.py` and `python3 lower7.py` in this directory. The grade elimination is the elementary cube test in `local-branches.md`, with residue three and cutoffs 21 and 63 respectively. The base precision is 3¹⁸, or 252 θ-grades. The scalar equations are checked beyond grade 80, with derivative valuations at most seven in the Hensel steps, and all tangent evaluations use integral ratios after removing the indicated powers of a uniformizer. The D-grade pivot calculation is needed just once per h since the three values of j give identical classes C. The secondary lower variation has the direct leading-term proof in §4. The saved `lower7.txt` checks both signs h and b with j=r=0 and all three λ values. Its final rows use only the first three eliminated coordinates. The displayed residual grade 31 need not vanish since the raw geometric branch point in that illustrative check has not been projected to the sign component.

The missing global issues include the enlarged sign Selmer spaces and the secondary comparison of C08, local offset control in moving searches, and any necessary analytic prime and finiteness inputs. The present calculation alone does not supply a global point.
