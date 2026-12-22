# C20. Cube gaps over each nonsplit quadratic ordering at three

This extends [cube-pair.md](cube-pair.md) to a quadratic ordering over Q₃, including the shortest crossed-pair depth v(λ)=1, v(gap)=3. We retain the same manuscript finiteness and normprimes:product inputs and proposed [C23/nu.md](../C23/nu.md) arithmetic without additional Schinzel.

## 1. Statement and local point

Use the cyclic quartic hypotheses and tame criterion of cube-pair.md §1, except for the local hypotheses at three. Suppose 3 splits in k₁. At one place suppose the two quantities x and Z=1−y are conjugate in a quadratic extension L/Q₃. Put K=Q₃(ζ), H=KL and λ=ζ−ζ², with v(λ)=1. Suppose

    v(x)=v(Z)=n≥3,        all finite label differences are cubes in H.

Then X(Q) is nonempty under the stated arithmetic inputs.

Since H/K is unramified, the depth n is an integer divisible by three. The line action over H is central unramified. Indeed the formula of wild-short.md before §1 is a product of V(α),V(γ),V(αγ) where α³=x/y, γ³=Z/(1−x). For n≥6 each V is one in depth at least three. For n=3 the first two arguments have depth one, and their leading residues after division by λ are opposite: x+Z lies in Q₃ and has even depth. Thus α+γ has depth at least two. The joint first two V values have product one in depth at least three by the determinant or expansion of V, and the third term has the same property. We use the actual local comparison of wild-short.md with coefficient one over H. Thus X(Q₃) is nonempty, and by restriction and averaging we have the signed comparison over Q₃ on the same common coefficient.

## 2. First conditions at the shortest depth

Write C for the class of the common coefficient and S_C for the scalar first image. Use the directions g,i,j of valuation-pair.md §1, with e=i+j and u=i−j. For each of the fields H and H times the unramified cubic we need

    L_mix=g S_{−C} ⊕ i S_C ⊕ j S_C.                       (1)

For coefficient one we need this only on H. For C=[3] or [9] we prove it even when the error from replacing two nearby factors by duplicate factors is too large to be a cube.

For C of valuation a equal to 1 or 2 modulo three take λ^a as representative. If the residue degree is f, the scalar first space has dimension f+1. It has one valuation direction from the coefficient, and all f directions in the leading unit grade 3−a from small solutions of λ^a t(t−1)=z³ with z of depth one. Here and below a statement about leading grades means the image in that grade of the subgroup of that depth. The remaining higher grades of a chosen representative need not be prescribed.

The two internal disks give the two pure S_C columns. For instance put T=xt with the above small t. The external factors are constant modulo cubes, as v(T)>3 and [y]=0. The gap squared is a cube. This gives the unit directions, and the valuation directions are available by division of each first-kernel point since r=0. These two pure columns force the entire projections to lie in them by self-orthogonality and equality of their half dimensions. To obtain the remaining g projection take T of depth a. In

    λ^a T(T−x)(T−1)(T−y)=z³

set T=λ^a t and z=λ^a z₀. After dividing by λ^{3a} the residual equation is t²=z₀³. Each nonzero t residue is possible with a suitable z₀, and the derivative in t is a unit. The g evaluation is −C−2[(T−1)(T−y)] in cube notation. The unit factor has leading term −2T in grade a since [y]=0 and y reduces to one. Thus, after removing the coefficient, the resulting g projection has all f directions in grade a. We must check that it is the *same* space as S_{−C}, since matching leading grades alone would not suffice. If n≥6, duplication or the argument of cube-pair.md §2 gives this at once. At n=3 the class of the external factor equals twice [1−T], since the correction from Z after removing y has depth at least 3+a. Write

    D₁=T−x/2,                  D₂=T−1+Z/2.

Then D₁−D₂ is one up to a cube congruent to one in depth three, since [1−x]=[1−Z]=0. For a=1 both products T(T−x) and (T−1)(T−y) are the corresponding squares times cubes by the depth 2(3−a)>3. Thus D₁/(D₁−D₂) is a scalar parameter for the inverse coefficient and gives the exact g evaluation. For a=2 we use a different argument: every unit class in grade two on the g projection is pure grade two **modulo the last line N**. Since g times the coefficient belongs to the image and the projection is isotropic, its units in the second step have zero Hilbert pairing with C. This cuts out codimension one on the second step because N pairs nontrivially with a valuation prime to three. The scalar first S_{−C} has its f unit generators in this same subspace, so the two subspaces agree by dimension. This proves (1) for both nonzero coefficients, including n=3.

For C=0 over H, all first entries are units modulo cubes, by the valuation argument in wild-short.md §1. In particular each pure last-line column belongs to the image by self-duality. On H=K the scalar space has basis [ζ],N. On H=K(I) with I²=−1, an additional generator has grade two with nonzero trace-zero coefficient as in wild-isolated.md §2. Use T=−ζ on the scalar curve, and a noncritical unit point for the extra generator if needed. In each internal disk, substitute these parameters in the rescaled mixed equation. For the outer direction substitute the scalar parameter directly and square its scalar ordinate. At the critical parameter −ζ the relative error is of depth at least three and its third-grade residue has trace zero. Indeed it is an F₃-linear combination of the depth-three residues of x,Z, both having trace zero since [1−x]=[1−Z]=0. Thus this point exists on the mixed equation as well. At the noncritical parameter use the unit derivative to adjust the parameter in depth at least three: the limiting polynomial is a unit times t(t−1) in the internal disk and its square in the outer region. The evaluations agree with the indicated pure column modulo N in each case. The already available N columns remove all errors, and dimensions give (1).

## 3. Signs, index and graph

Let D₃ be the unramified cubic over Q₃. Use one D₃, one Q₃, and the remaining degree over H in a degree-sixteen prescription at the first place over three. Use only H at the other. Write χ for the cyclotomic sign, κ for the sign of L and φ for the unramified quadratic sign. Thus the three possibilities are κ=χ,φ,χφ. They remain so over D₃. On the latter completion the lines split after adjoining H because the center was unramified. Use the zero comparison there, with coefficient 3 when κ=χ or χφ, and coefficient 9 when κ=φ. Elsewhere above three take coefficient one. The old invariant sums vanish by the same proof as in cube-pair.md §2. The tame prescriptions, field disjointness, class-group auxiliaries and direct private places are those of that note.

On Q₃ and D₃ the scalar A and mixed B plane conditions of (1) select κ eigenspaces in cube notation, because their additive sign is ν=χκ. The mixed middle selects the invariant subspace. We have

    D_v=S_C^κ,           L_v=e S_C^1 ⊕ u S_C^κ ⊕ g S_{−C}^κ.

Write h for the scalar invariant first-kernel dimension, equal to one for κ=χ and zero otherwise. The mixed dimension of invariants is 2h. The following table gives dimensions of the actual first images, before subtracting those invariants.

| κ | c on D₃ | D₃ scalar | D₃ mixed | Q₃ scalar | Q₃ mixed | h |
|---|---:|---:|---:|---:|---:|---:|
| χ | 3 | 3 | 4 | 2 | 4 | 1 |
| φ | 9 | 3 | 7 | 1 | 2 | 0 |
| χφ | 3 | 3 | 4 | 0 | 0 | 0 |

For the two independent signs split the residue field over its degree-three subfield into the positive and negative parts for the unramified involution. In grade one the full sign is χ times the residue action and in grade two it is the residue action. Therefore for κ=χφ the three-dimensional part in the first grade with negative residue sign contributes, and for κ=φ the corresponding part in grade two contributes. In each case the inverse coefficient has zero κ dimension. The middle has the invariant valuation direction plus the three positive residue directions in grade two if present. For κ=χ the residue degree on D₃K is three with no second involution, and all of grade one contributes on the plane. For Q₃ the coefficient is trivial, giving [ζ],N of sign χ, and if applicable the extra grade-two class of sign φ. This proves the table.

At D₃ the whole scalar condition has dimension three and Π=Ξ=uD_v, so exactly three inputs are missing on g. All other three-adic sites are direct. Subtract the invariant dimensions locally, subtract (2,6) for the two nonsplit degrees against the archimedean contribution, and include the global kernels (0,−1). This gives the baselines

    (1,−3) for κ=χ or χφ,        (2,2) for κ=φ.

In the first two cases add two good primes of signs χ=ν negative with uniformizer scalar and one of signs χ negative, ν positive, giving (2,2). These are the pure involution choices of two-sign-criterion.md §4. Thus in all cases the first group graph and terminal verification in cube-pair.md §§3–5 apply verbatim. In particular the three γ_a there are any basis of the dual to the exceptional scalar space extended by zero on its chosen local complement, and no independence from a nonzero ρ is needed. The movement vanishes on every completion above three. This proves the conditional assertion.

## 4. Detecting these hypotheses

Use the parameter notation of crossed.md §1, with v₃(w)=0, s≡−1 at the zero of b and k=v₃(b)>0. Put

    d=−bs/c_original,       ℓ=v₃(1+s³),         t=2ℓ−3k.

Assume t>0 and choose θ²=−d. The two roots x,Z have sum 1+s³ and product d³. They have v-depth 3k, and may be written

    x=θ³δ,          Z=−θ³δ⁻¹,         δ−δ⁻¹=(1+s³)/θ³.

Take the simple root δ≡1, so v(δ−1)=t. When −d is nonsquare we get L=Q₃(θ). For t>3 both gaps are cubes. When k≥2 all external differences are cubes too. When k=1, κ=χφ implies both depth-three residues of x,Z have trace zero since θ/λ reduces to a nonzero multiple of I, again giving all differences cubes. The case k=1,κ=χ is excluded from this last assertion.

For three examples take w=a/b₀ and write

    z=R/U,      R²=D,        s=(f+R)/h · (N+J R)/(N−J R).

| κ | a | b₀ | D | U | f | h | J | N |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| φ | 173 | 110 | 8435653 | 19030 | 2898 | −193 | 22149 | 1 |
| χφ | 181 | 142 | 333245797 | 25702 | 17634 | 4721 | 534 | 1 |
| χ | 4 | 29407 | 8476779960709 | 29407 | 58810 | 2910897 | 22835749250 | 100212766488000001 |

They have (k,ℓ,t)=(2,5,4),(1,4,5),(5,10,5), respectively. The leading residue of d/3^k is that of (1−w)/3^k since (z−w)/2 and 1−w agree at that leading grade. This gives the signs in the table. In the first two rows w>1 and at the positive root z<w, so the discriminant is positive for either sign of s by the two expressions for it. In the last row s is positive at that root. All rows have the 97 certificate of deep-pair.md §8, and the tame support of b away from 2,3 is contained in the odd primes dividing b₀³−a³. The latter assertion follows by comparing (z/w)²−1=4(1−w³)/(3w³) at a place with z/w reducing to one. See [nonsplit_cube_check.py](nonsplit_cube_check.py) and [nonsplit_cube_check.txt](nonsplit_cube_check.txt).
