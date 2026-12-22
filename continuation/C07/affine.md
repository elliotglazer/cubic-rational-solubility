# C07. Preselecting many soluble H labels and varying the mixed obstruction quadratically

This is a proposed new route for the remaining reversed CM case. The first observations remove two constraints that previously appeared linked. One can realize an entire Boolean family of sign labels of the first cubic by a single ordinary Kummer calculation per label. The second variation of the mixed obstruction on that family can be prescribed at its private primes. There is no need in this calculation to prescribe a nonabelian condition on the *last* cubic prime. Application still requires simultaneous local preparations, scalar ranks, and lower comparisons. We give the conditional hypotheses and limitations explicitly.

Use [C08/result.md](../C08/result.md), [C08/spin.md](../C08/spin.md), [C08/inertspin.md](../C08/inertspin.md) and paper/reversebridge.tex for notation. Use additive cube classes except for specified representatives. Let K=k(j), j²=−3, ζ=(−1+j)/2, with K/k quadratic. Let w,γ be independent ordinary characters. Put E_*=L_w L_γ, the bicyclic extension. Take norm-one representatives C,D of γ,w−γ in K; this is possible by rescaling by suitable cubes since the classes are anti-invariant, or by taking a quotient of conjugates. Write

    A=D t³,    A′=C D̄ v³,    B=C(tv)³=AA′,
    H=Im A,    P=Im A′,    G=Im B,    R=N(t)³ P,
    c=[H/P],   M=[GHP],   M₀=M+U,     T=M−u.

Here Im(a+bj)=b. The inputs t and v have independent projective directions over k. The aim is to preselect the t family, take v last with P a *single* prime apart from fixed support, and retain many possible G. Each member of the family uses one twist c throughout.

## 1. Exact characterization of the label of H

For any h∈k× put μ=[−2h/3], and write y for the ordinary class restricting to −[D] over K. Then

    [H(t)]=[h] for some t∈K×
       ⇔   y is λ-Kummer on E(μ) in the notation of reversebridge,    (1)

with the usual harmless treatment of the flex locus for the converse at split local places. Here λ:E(μ)→E(μ)^χ has ordinary kernel, so the point used on the right is a point of E(μ)^χ. In the global application y is nonzero and μ is nonzero. In fact every λ-Kummer representative of y then has infinite order.

Indeed write H(t)=h z₀³. In the model of reversebridge:model take

    l₀=D t³/j,   l₁=−D̄ t̄³/j,   l₂=−2H(t),   Z=N(t) z₀.

Their sum is zero, the product is (−2h/3) Z³, and conjugation exchanges l₀ and l₁ and fixes l₂,Z. This exchange acts as negation with origin the flex l₂=0. The boundary [l₀/l₁]=[D/D̄]=−[D] is the desired one. Conversely at a nonflex choose homogeneous coordinates with this descent and Z≠0. Then j l₀/D has cube class fixed by the involution. Invariants are restrictions of k cube classes by corestriction and degree two. Thus j l₀=r D t³ with r∈k× and t∈K×. Substitution gives [H(t)]=[h]. There is a more intrinsic version: the smooth genus-one curve H(t)=h z₀³ in two k coordinates of t and one of z₀ is a degree-three cover of E(μ)^χ by these formulas. Over a splitting field, the two independent linear coordinates of t are t and t̄. The displayed map cubes these coordinates and z₀ and uses their product for Z. They cannot all vanish, and the only generic deck choices multiply the three coordinates by cube roots of unity whose product is one, modulo a common cube root. The deck transformations have no fixed point. In particular the covering is étale and gives local inverse branches at the flexes too. Nonzero y excludes the origin; the other two flexes on E(μ)^χ are exchanged over K/k. More generally E(μ)^χ(k)[3]=0 because the λ-kernel is sign and the ordinary quotient direction has extension class μ≠0 over K. This proves the infinite-order assertion. Once one point exists, multiples nP with n≡1 mod 3 all have the same first boundary. The preceding converse gives infinitely many t directions since the map is finite.

A convenient Weierstrass description on rescaling H(t) to h is

    D t³=a+jh,     r=N(t),     a²=r³−3h².                             (2)

This is the target of the covering, birationally. Indeed Z/l₂ and (l₀−l₁)/(j l₂) are fixed nonzero scalar multiples of r and a respectively after the scaling. At a completion with γ=0, c=0 normalize C=1 by absorbing cube roots locally and normalize H=P=h. Then A′=b+jh, b²=N(v)³−3h², and

    M=[a+b].                                                        (3)

These two points on (2) have opposite ordinary first boundaries. Formula (3) makes explicit a local constraint if v is to be shared by several t choices.

## 2. A family preserving the first Kummer calculation

Take a nonzero sign class μ_* with the two scalar Selmer groups

    X(μ_*)=⟨μ_*⟩,          Y(μ_*)=⟨y⟩.                             (4)

As throughout, X denotes the sign and Y the ordinary side; the notation in (4) denotes global groups. Impose the elliptic 3-primary finiteness assumption of (E) over k. Then y is Kummer. Indeed the opposite kernel on Sha is zero because its entire Selmer group is torsion Kummer. The forward kernel on Sha has dimension at most one, and its order is a square by the adjoint isogeny comparison of finite 3-primary Sha orders. Thus both kernels vanish.

At arbitrarily many new split degree-one good places p_i choose private sign elements d_i with valuation one, unramified elsewhere, zero in all old local classes and at every other p_j. Require all old ordinary Selmer classes there to vanish, and μ_*(p_i) nonzero unramified. One can use principal generators near one at the old places. The nonzero μ_* reading is a sign prescription over K independent of the ordinarily prescribed ray of k. In any simultaneous application the extra splitting requirements on sign characters must not force μ_* to vanish. Later places are taken over distinct rational primes. Require at least w=γ=u=U=0 there.

For x_i∈{0,1}, put

    μ_x=μ_*+Σ x_i d_i,              [H_x]=[−3/2]+μ_x.

Then (4) holds for μ_x in place of μ_*. At each active place the ordinary condition, viewed over the split field, is the line μ_*+d_i, transverse to the ramified line d_i because the μ_* value is nonzero unramified. Pair any candidate ordinary Selmer class with d_i. All places away from p_i have zero invariant by construction, so the class must vanish at p_i. This removes that place and proves equality of the ordinary groups, since the old y still qualifies. The Euler index has not changed; sign torsion μ_x supplies the one-dimensional sign group. The hypotheses at μ_* therefore give (1) for every x, in fact with infinitely many representatives. The same scalar argument works also with coefficient −1. Only the Boolean choices will be used below.

### Controlling the second Kummer classes

Let the old set include all the bad sites of the base label and characters. Suppose at each step we have a primitive π_i for d_i∪y on k, zero at all old places and all the other private places, unramified off the old set and p_i. This can be done by the relative norm construction of C08/spin.md under the ray assumptions in §4 below. Opposite sign conventions for the primitive may be corrected throughout by negation. Then one can choose the ordinary first representatives P_x∈E(μ_x)^χ(k) so that their **local classes modulo 3** agree at all old sites under identifications by the near-one cube roots of μ_x/μ_*.

Here are the details. Pick a global actual three-division cocycle for the base representative P_*, with its first coordinate y. The three-division extension has class μ, by reversebridge:model and ρ^{-1}=1+λ on the three-torsion; thus the sign second entry has differential ±μ∪y. The change ±Σ x_i π_i of that second entry gives a global lift of y. At active p_i the first coordinate is zero and the second coordinate is a character. The allowed actual three-division second entries for first coordinate zero are the sign line μ_*+d_i, by the isogeny sequence. An arbitrary multiple of d_i corrects the local entry into that line, since the two lines are transverse. The correction affects no other prescribed site. All inactive and other good unramified conditions are automatic. The local old comparisons of the literal cocycles use multiplicatively chosen roots of the d_i. With a different local embedding at an old place the relative primitive there is the root offset times y as in C08/result.md, exactly the corresponding change of the 3-torsion basis. This is what is meant by zero there after transport.

The resulting lift is global three-Selmer. Since both λ-kernels on Sha vanish, so does the three-kernel by factorization. Hence this is the three-division class of an actual rational P_x. Its local point class modulo 3 agrees with that of P_* as asserted. The same argument works with any independently selected base lift, assuming the local transports above.

## 3. Places where common directions can be prescribed

At a split good place p of absolute degree one and residue characteristic p₀≠3, suppose y=0 and μ_x is nonzero for every x. This includes the p_i. The local group E(μ_x)^χ(k_p)[3^∞] is exactly the kernel of λ, of order three. Indeed the quotient direction in E[3] has nonzero extension μ_x and any cyclic order-nine subgroup stable under λ would require a square root of −3 modulo nine. More explicitly the finite local 3-primary group is cyclic since its three-torsion has rank one; an endomorphism of that group acts by an integer. The relation λ²=−3 excludes exponent ≥9. Thus the point P_x has zero 3-primary component at p, since its λ boundary is zero. Its projective multiples nP_x with n≡1 mod 3 can approach the origin and fill an open subgroup there. First annihilate the finite prime-to-three quotient modulo a sufficiently small formal subgroup, then use the nonzero logarithm of the resulting point in k_p=Q_{p₀}. Integer multiples are dense in a nonzero open subgroup. This can be done simultaneously at any fixed finite list of such places with distinct underlying rational primes. One first multiplies by a common integer prime to three bringing every point into its formal subgroup at these places. Subsequent multipliers use ordinary CRT and the separate rational primes. Other required local congruences on n at these same primes must be included before asserting full independence. Multipliers n≡1 modulo a high power of three preserve the other 3-adic point classes.

In particular at each such place we can choose t_x near an H-root. Its class [H_x] determines the possible leading values. In an affine projective coordinate with this simple root, H itself is a uniformizing parameter, so arbitrary sufficiently small nonzero values of the required cube class are available. To see that the chosen P_x multiples suffice, work on the covering in §1, use a local inverse branch at a selected preimage of the origin (the H-root), and take targets in the image of that branch within the open formal subgroup. Each local target has three local preimages; the global lift of the resulting rational point may differ by a global deck transformation only when such a transformation is defined over k. Here the deck transformation t↦ζt on K considered as a k-space is defined over k, has order three, and preserves N(t) and H(t). It preserves the conic ratios and both input polynomials as well as G. Thus the local freedom to choose the inverse branch can be used for these quantities independently. When tracking actual Z coordinates in the paired points, the product of the two t factors in the original conic variables also transforms; this last offset needs to be followed in the lower comparison and is not assumed invisible.

For example choose P(v) a local unit with [H_*]−[P(v)] nonzero unramified at each p_i. The cubic for P splits there, so a desired unit class is attainable at large p_i. Use H(t_x) small at every such place by the preceding argument, with its value in the prescribed class. Then G reduces to Re(A)·P(v), with Re(A) a unit cube under the norm-one coefficient hypothesis and primitive projective normalization. Thus M₀=T=c there, the unramified structure at inactive sites and the line c_*+d_i at active sites. All inactive choices can be given positive valuation divisible by three for H. For a fixed additional common scalar cut where [H_*] is prescribed unramified nonzero after the fixed shift to μ_*, one may instead arrange G much smaller than H by the choice of v direction, so c=0 and M=G−H. This requires matching the H-root approximations to higher precision across t choices, including leading digits when they enter the ratio. At such a place all μ_x coincide, and the common local choices above allow this.

At split good p with y nonzero, μ_x fixed nonzero and y locally Kummer, an analogous argument approaches the unique local 3-primary point representing the required y. It is one of the two nonidentity flexes. This argument only supplies a neighborhood of that flex; it does not supply arbitrary other residue classes of points.

## 4. Private primes with arbitrarily prescribed mixed readings

This section concerns the branch and its fixed sign tests only. Let
$\mathcal X=\langle a_1,\ldots,a_D\rangle$ be any fixed space of independent sign classes. Require that they vanish at a distinguished old inert good prime $\mathfrak h$ where $w=\gamma=0$, $u=U=0$, and $\mu_*$ is ramified. One may use a prime in the fixed support of $H_*$. The old splitting requirements imposed below must be unramified at $\mathfrak h$. This is automatic for additional ordinary abelian cubic tests there, by inertness. Write $S$ for the old set including $\mathfrak h$.

**Private prime claim.** For any given strictly upper triangular array of vectors $v_{ij}\in\mathbf F_3^D$, one may impose all of the following simultaneously, for the stated finite number of indices.

* The $p_i,d_i$ of §2 exist, with every $a_l$ trivial at $p_i$, and $\mu_*(p_i)\ne0$. All $p_i$ split $E_*K$, with $u=U=0$ there.
* There are sign primitives $\pi_i^0(w),\pi_i^0=\pi_i^0(\gamma)$ for $d_i\cup w,d_i\cup\gamma$, respectively. They have the near-one normalization at $S$ after transport by the root offsets, and are zero at every $p_j$ for $j\ne i$. At $\mathfrak h$ the normalization is after restriction to $K$, which suffices by degree two.
* For each $a=a_l$ there are ordinary cochains $R_{i,a},U_{i,a}$ with
  $$
        dR_{i,a}=a\cup d_i,\qquad
        dU_{i,a}=a\cup\pi_i^0+R_{i,a}\cup\gamma.                 \tag{4a}
  $$
  At old places over $K$ away from $\mathfrak h$ one has $R_{i,a}=-j_i a$ with $j_i$ the root offset in the transport of $d_i$. At $p_j,\ j>i$, one has $R_{i,a}=0$ and
  $$
                 U_{i,a_l}(\operatorname{Frob}_{p_j})=(v_{ij})_l.
                                                                    \tag{4b}
  $$
  The entries need only be unramified at earlier $p_j$ for $j<i$. All displayed cochains are unramified off $S\cup\{p_i\}$, and at $\mathfrak h$.

Here all the cochains on the right of (4a) have the coefficient conventions of C08/spin.md. We distinguish $U_{i,a}$, an ordinary cochain, from the fixed frame character $U$. No auxiliary prime carrying extra ramification of a primitive is used.

### The ray condition

Use $W=E_*(\sqrt[3]{a_l}:1\le l\le D)$ and its Galois closure $WK$, choosing one cube root for each basis element. At step $j$, choose a degree-one prime of $W$ above $p_j$ with a generator $\alpha_j$ subject to
$$
 \alpha_j\simeq1\quad\text{above } S\setminus\{\mathfrak h\},\qquad
 N_{W/E_*}\alpha_j\simeq1\quad\text{above all earlier }p_i.         \tag{5}
$$
The first condition is arbitrary fixed sufficiently high precision. For the second, congruence modulo the primes suffices. This is a single ray quotient over $W$. In the idelic description its local unit subgroup above each $p_i$ is the kernel of the product of the residue maps separately for each prime of $E_*$ below. It contains the local principal units. Trivial Artin class in the quotient is exactly the existence of a generator as in (5). Every conjugate of this quotient is imposed. Put $d_j=N_{W/k}\alpha_j$, using the same letter for its class. Its principal ideal is $p_j$. At $\mathfrak h$ the units of $k_{\mathfrak h}$ are cubes because the residue size is $2\bmod3$.

Apply the weighted roots of C08/spin.md (3) to the norm of $\alpha_j$ to $L_\gamma(\sqrt[3]a)$, using the same roots on the intermediate $L_\gamma$ for every $a$. Explicitly the indices $(m,n)$ transform by
$$
      (m,n)\mapsto (m+\gamma_g,\chi_g n+a_g).
$$
With $A_{mn}$ the Kummer exponent cochains of the conjugates, one takes
$$
 d_j=\sum A_{mn},\quad \Pi_j=\sum m A_{mn},\quad
 R_{j,a}=-\sum n A_{mn},\quad V_{j,a}=-\sum mn A_{mn},\quad
 \pi_j^0=\Pi_j-\gamma d_j,\quad U_{j,a}=V_{j,a}-R_{j,a}\gamma .
$$
These satisfy (4a). For $w$ use the analogous single weighted index on $L_w$. The first part of (5) gives the old transport formulas, and its second part gives $d_j=\pi_j^0=\pi_j^0(w)=0$ at the earlier private primes. The entries at $\mathfrak h$ are unramified because the defining elements are units and the extensions in the weights are unramified there. The two sign primitives at that prime restrict to zero on $K$ since $w=\gamma=0$ there and an unramified sign cocycle evaluates to zero on a squared inert Frobenius. At all other good places the ramification assertion follows from the same unit calculation.

### Independence of the readings

Take a common finite Galois extension containing the indicated conjugate ray fields, the old splitting data, the Kummer field of $\mu_*$, and all entries of (4a) and the two sign primitives at prior steps. These finite cochains factor through finite extensions by continuity. Start the Frobenius prescription at $p_j$ with an inertia element at $\mathfrak h$ giving nonzero $\mu_*$. It acts trivially on everything else just listed, since (5) has no modulus there. In particular the simultaneous prescriptions on earlier cochains start at zero.

For each $i<j$, let $h_i$ be inertia at $p_i$ with $d_i(h_i)=1$. It fixes $WK$ and has zero readings on all other $d_{i'}$. Take $g$ over $E_*K$ giving $a_l(g)=1$, the other $a$'s zero, and all $d_{i'}(g)=0$. These exist by the private valuations and the independence of signs from ordinary characters over $K$. Take $\sigma$ over $K$ with $\gamma(\sigma)=1$ and all $a,d_{i'}$ zero. The element
$$
                            [[g,h_i],\sigma]                        \tag{6}
$$
alters $U_{i,a_l}$ by a unit and no other $U$ in the array. Indeed $[g,h_i]$ has an $R$ entry equal to a unit precisely at $(i,l)$, by the determinant of $a,d_i$. All its sign primitive readings vanish because $g,h_i$ fix $E_*$. On the subgroup generated by this commutator and $\sigma$, the first summand of $dU$ is zero, so its new commutator has the asserted reading by the determinant of $R,\gamma$. All $R$, all lower readings, and all abelian conditions over $K$ are unchanged by (6).

There is a point of ray compatibility here. Asking $\alpha_j$ itself to be close to one above all earlier $p_i$ would prevent this argument. With (5), already $[g,h_i]$ acts trivially on every conjugate ray field in question. To check it, work over one conjugate of $W$. The two inertia elements $g h_i g^{-1}$ and $h_i$ are inertia at primes over the **same** prime of $E_*$, because $g$ fixes $E_*$. They act through local units with identical residues under the identifications with $k_{p_i}$, by functoriality of the local Artin map and complete splitting in $WK$. Their product with opposite exponents is killed by exactly the residue product subgroup of (5). This works for each conjugate. Hence (6) also fixes their compositum. The same argument permits ordinary rays over $E_*$ and $k$. Multiplying the initial Frobenius element by powers of (6) therefore prescribes the entire array in (4b). The indicated readings are characters at $p_j$ since their lower entries vanish there. Conjugating the Frobenius does not alter the specified $U$-entries, by (4a) and those same vanishing entries. Chebotarev yields arbitrarily many such split primes of absolute degree one. This proves the claim.

## 5. A quadratic obstruction on the Boolean cube

The next assertion is conditional on a baseline branch calculation. Fix **one** value $P=P(v)$, an $S$-unit apart from good inert factors, and put
$$
        c_*=[H_*/P],\qquad c_x=c_*+\sum_i x_i d_i,\qquad x_i\in\{0,1\}.
$$
Require $c_*(p_i)$ nonzero unramified at each private prime. Assume a global second Selmer lift $(-w,-\gamma;p_*,q_*)$ for $c_*$ as in C08/spin.md, with all prescribed comparisons on $S$. Require the old local data at $S$ to be transported under the same near-one changes of cube roots. Assume $z=(-w,-\gamma)$ actual Kummer for each $c_x$, and assume that the first copies of $\mathcal X$ are everywhere allowed opposite classes and detect the obstruction to actuality of the second lift as in that note. The pure branch calculation concerns no omitted-axis or paired constraints outside $S$.

Then each $c_x$ has a second Selmer lift with $p_x,q_x$ affine in $x$. Its extra obstruction $J_x\in\mathcal X^\vee$, under a common normalization, has the form
$$
           J_x=J_0+\sum_i x_i L_i+\epsilon\sum_{i<j}x_i x_j v_{ij},
                \qquad \epsilon\in\mathbf F_3^\times .              \tag{7}
$$
The vector $J_0$ and coefficients $L_i$ can depend on $P$. The mixed coefficients (4b) were fixed before choosing $P$.

Indeed set $\pi_i=\pi_i^0+m_i d_i$ and $q_x=q_*+\sum x_i\pi_i$, with $m_i$ chosen to put $q_*+\pi_i$ on the ramified line $c_*+d_i$ at $p_i$. This is possible since at $p_i$ the line of $d_i$ is transverse to it. The same applies independently to $p_x$ using $\pi_i^0(w)$ and the sign of its differential. At each $p_i$, all other changes vanish, so these adjustments work simultaneously on the entire Boolean family. The other local conditions follow from (5), from unramifiedness, and from inertness of the remaining fresh factors of $P$. At those factors $w=\gamma=0$ is required, so all unramified sign changes vanish after restriction to $K$. At every private prime the two new entries are automatically on the required line for lower matching when $T=M_0=c_x$ and all old top classes vanish. At old places the changes agree with the transport of the reference lift. This proves the first assertion.

For the second assertion use the notation of C08/spin.md (1)–(4), restricting to $K$. The local third entry $b_{x,v}$ pairs against $a\in\mathcal X$ in the expression
$$
     J_x(a)=\sum_v\operatorname{inv}_v(a\cup(b_x-b_{x,v})),\qquad
     db_x=-\operatorname{carry}(\gamma)-\xi\cup\gamma
                          -c_x^2\cup\gamma-c_x\cup q_x.              \tag{8}
$$
A fixed nonzero factor in the first formula is immaterial. The local solutions exist by the local second Selmer hypotheses and the global cochain solutions by Brauer injectivity. For any $i<j$ hold all other coordinates fixed and take the mixed difference of (8) at the four corners in $i,j$. Write $B$ for the mixed difference of $b_x$. Then
$$
         dB=(d_i d_j)\cup\gamma-d_i\cup\pi_j-d_j\cup\pi_i.
$$
By (4a), with $R=R_{i,a}$, $U'=U_{i,a}+m_iR_{i,a}$, a global two-cocycle is
$$
 a\cup B-R\cup\pi_j-a\cup(d_j\pi_i)
                  +U'\cup d_j-R\cup(d_j\gamma).                    \tag{9}
$$
This is the identity in C08/spin.md (4). The pointwise products in parentheses are essential.

At $S\setminus\{\mathfrak h\}$, local reindexing changes $b_v$ by $-j q_v+j^2\gamma$ with $j$ the total offset. Its mixed difference is $-j_i j_j\gamma$, which makes the local expression (9) zero using $R=-j_i a$, $d_j=0$, $\pi_j=j_j\gamma$. At $\mathfrak h$, unramifiedness of the changes and $a=0$ suffice. At private primes other than $p_i,p_j$, all terms are zero or unramified and $a=0$. At $p_i$ one has $a=d_j=\pi_j=0$. At $p_j$ one has $a=R=0$, so the only term is $U_{i,a}\cup d_j$ independently of both corrections $m_i,m_j$. At fresh inert factors of $P$ the terms vanish after restriction, and every remaining good term is unramified, including any fresh factor of $G$. Thus reciprocity gives the mixed difference $\epsilon v_{ij}$, with a common nonzero factor from the two split places and valuation one. This is independent of every fixed coordinate. Subtracting all the mixed terms leaves a function with zero mixed differences, hence an affine function by telescoping on the Boolean cube. This proves (7).

### A finite family sufficient for every possible affine part

Choose $2N$ private primes and set the mixed coefficients to zero except at disjoint pairs $(2i-1,2i)$. Their $N$ vectors can be chosen so that each nonzero linear functional on $\mathbf F_3^D$ is nonzero on at least $N/2$ vectors, with $N=O(D+1)$. For example take independent uniform vectors. A fixed functional is nonzero with probability $2/3$, and Hoeffding and the union bound give failure probability at most $3^D\exp(-N/18)$. Increase $N$ if necessary to have
$$
                  3^D(\sqrt7/4)^{N/2}<1.
$$
For a nontrivial additive character of the output, average over the independent Boolean pairs. On each pair with nonzero quadratic coefficient the four values of the phase are cube roots of unity and cannot all be equal, regardless of the linear terms. The modulus of the mean is at most $\sqrt7/4$. The full Fourier coefficient therefore has modulus at most $(\sqrt7/4)^{N/2}$. Fourier inversion shows **every** value occurs for every choice of the affine part. In particular some $x$ has $J_x=0$. The family has size $2^{O(D+1)}$, independently of $P$ and all the individual self-pairing terms. Taking $N$ a little larger gives a positive lower bound close to $3^{-D}$ for the proportion of zeros.

This uses the full family of lifts with the same affine part and the same fixed test space. If subsequent choices of representatives of $H_x$ change its acceptable lower lifts by new affine terms, they must be controlled uniformly across the family. In particular (7) by itself does not suffice when only an arbitrary small subset survives a test involving $G$.

## 6. Prescribing the old three-division classes for the first scalar family

There is an additional way of choosing the baseline $\mu_*$. In particular its local three-division classes need not be left to chance. Here the sign and ordinary scalar hypotheses before the last split prime are made precise. This preparation concerns the $H$ calculation, prior to any simultaneous preparation for $P,G$.

Let $y=\gamma-w$, $L=L_y$. Prescribe old local labels $\mu_v$ and actual three-division classes of $P_v\in E(\mu_v)^\chi(k_v)$ with first coordinate $y_v$. In a basis for the three-torsion with sign second coordinate $\pi$, use $d\pi=\mu\cup y$; the change of sign on a basis vector if necessary fixes this convention. Assume

1. $S$ contains the primes over three, all ramification of the fixed frame, of $y,w,\gamma$, and all the prescribed local data. The ray sum $\sum_{v\in S}\operatorname{inv}_v(\mu_v\cup w)=0$ holds. This is the same as the $H$-sum of C08/result.md, since $\mu=[-2/3]+[H]$ and the constant contributes zero by reciprocity.
2. With the local $\mu_v$ conditions at $S$ and unramified ones elsewhere the scalar groups are $X_{\rm pre}=\langle\delta\rangle,\ Y_{\rm pre}=\langle y\rangle$, where $\delta$ is independent of the sign classes $u,U$ and any other signs required to vanish at the last prime. At the places where the specified three-division class must be retained, $\delta_v=0$. An intended source of $\delta$ is a private split marker with the same local line as $\mu_v$, and trivial localization at the critical old places.
3. The old set contains an inert prime $\mathfrak h$ as in §4. Any other conditions at the new prime $h$ imposed below are compatible with these ray and sign prescriptions.

Then one can choose a global $\mu_*$ with these local labels, ramified outside $S$ at just one new simple split prime $h$, with $u=U=w=\gamma=0$ there. The groups for $\mu_*$ are as in (4). Under the same finiteness assumption the point $P_*$ can be made to have all the required local three-division classes.

### The local norm calculation

At each place write $a=\mu_v$. The local actual three-division cocycle is $(y,\pi)$ for the two-generator module with action
$$
              (Y,Z)\longmapsto(Y,\chi_g Z-a_gY).
$$
Choose a local root for $a$ in writing the cochains. Put $\Pi=\pi+ya$, so $d\Pi=-y\cup a$. Consider the induced Kummer module on the three embeddings of $L$, indexed by $m\mapsto m+y_g$, with sign twist. Its three moments are $a=\sum A_m,\ \Pi=\sum m A_m,\ V=\sum m^2 A_m$. This is an invertible linear change in characteristic three. The cochain conditions for these to be the moments of a cocycle are exactly
$$
       da=0,\qquad d\Pi=-y\cup a,\qquad
       dV=y\cup\Pi-y^2\cup a.                                      \tag{10}
$$
To see that the last equation can be solved, the cup product of the actual three-division cocycle with itself under the Weil pairing is, up to a unit,
$$
     F=y\cup\pi-(\pi+ya)\cup y.
$$
It has zero class by local isotropy of the point image. Direct expansion gives
$$
              F-d(y\Pi)=-y\cup\Pi+y^2\cup a .
$$
Thus (10) is soluble. By Shapiro and local Kummer theory, the result is the cocycle of an element $\alpha_v\in(L\otimes k_v)^\times$, with the cube roots of its components chosen accordingly. Changing roots is precisely the coboundary ambiguity. In particular $[N\alpha_v]=a$, and the norm primitive $\Pi-ya$ realizes the desired second entry. This explains why the condition on the local point, beyond the ordinary first class, is sufficient for prescribing the old norm data.

### Globalization and correction

By a ray class over $L$ choose a generator $\alpha$ locally in the specified cube classes, whose divisor away from $S$ consists of one degree-one prime above $h$. More explicitly prescribe its valuations over $S$ and a small multiplicative neighborhood of each $\alpha_v$ by approximation, then put the remaining prime in the resulting ray class. One may change each local target by cubes freely before fixing the ray. Since $K/k$ is quadratic, this allows the prime to split in $K$: one may vary a local unit or valuation representing the nontrivial quadratic norm coset at a nonsplit place, without changing a cube class. At the inert place $\mathfrak h$ one can change a valuation by three on one factor since $y=0$ there. Such a change leaves the labels and primitive classes unchanged. Equivalently tune the restriction of the prescribed ray class to $LK/L$ by that cube. Include its conductor in the ray.

The prime splits $L/k$, and its value on $w$ is zero by reciprocity with $N_{L/k}\alpha$ and the first assumption. It therefore splits $\gamma$ as well. For the additional sign evaluations, over $LK$ their Kummer extensions have the inverse eigensign under the involution, whereas the ray over $L$ is abelian over $L$. They are independent of this ray subject only to linear dependencies of the signs. Thus one can require $u=U=0,\ \delta(h)\ne0$. In this argument take the ray over $L$ with conjugate-stable modulus and apply Chebotarev at a specified lift. Conjugating the lift preserves splitting and nonvanishing of the sign readings.

Write $\mu_*=[N\alpha]$. The sign change of condition at $h$ kills $\delta$, since the new line is ramified. A sign class in the new group can have its valuation there removed by a multiple of $\mu_*$; the remaining unramified class belongs to the old group and is zero at $h$. Thus $X(\mu_*)=\langle\mu_*\rangle$. The split line change preserves the index and $y$ survives, proving (4). The norm construction yields a global primitive with all prescribed local three-division classes. At $h$ it is a sign character since $y=0$, and it can be moved to the ramified line of $\mu_*$ by a single multiple of $\delta$ because $\delta(h)$ is nonzero unramified. This change is allowed at every old site and is zero where the exact old classes were requested. No extra places occur. The resulting lift is globally three-Selmer, hence actual by §2.

For precision about identifications, at an old place the global component roots may differ from the local ones by a vector of exponents. Its zeroth moment is the offset between roots of the norms. Transporting the basis by that offset removes the corresponding multiple of $y$ in $\pi$. Its first moment changes $\Pi$ only by a sign coboundary after this transport. This is also immediate by projecting the induced-module coboundary in (10). The construction specifies local three-division **classes**, as needed here. For comparisons across the Boolean family one can keep the same cocycle representative initially and the multiplicative component roots in §4.

### A check on local deck transformations

For $D=1$ the degree-three cover of §1 has the rational origin $t=1,z_0=0$. Its dual kernel on $E(\mu)^\chi$ is the sign line. Globally this is the unique stable line when $\mu\ne0$, since over $K$ the three-torsion extension is then nonsplit. Thus the cover with this origin is the ordinary-kernel isogeny $E(\mu)\to E(\mu)^\chi$, by uniqueness of a quotient by the dual kernel. For general $D$ the identification over a splitting field is obtained by multiplying $t$ by a cube root of $D$ and its other component by the inverse root. The twisting action is translation by the corresponding ordinary kernel point. These identifications commute with a change $h\mapsto h e^3$ and $t\mapsto e t$ over a local field. One can see this either in the homogeneous formulas, or by descent from the universal equation with $h$ indeterminate. Two isomorphisms of the covers fixing the origin and inducing the same base identification agree, since a deck translation fixing the origin is trivial.

Choose an actual global three-division $V_x$ of $P_x$ with the specified literal cocycle. The first isogeny applied to $V_x$ in the appropriate dual order gives the point on the translated degree-three cover above $P_x$. Where the transported literal cocycles agree, $V_x-V_*$ is local rational, so the difference of these covering points belongs to the image of the dual isogeny on local rational points. If $\mu_v\ne0$, that image meets the ordinary kernel trivially, since the boundary of its nonzero kernel generator is $\pm\mu_v$. This removes deck ambiguity on comparing nearby representatives in this case. More explicitly, choose a small neighborhood on which the local inverse branch through the old point differs from it by points of the open dual-isogeny image. Then no other branch is in that coset. When $\mu_v=0$ this last argument gives no restriction on deck translations; the local lower comparison must allow for them.

## 7. Synchronizing an extra Kummer digit before the branch calculation

The local class modulo three in §2 is sometimes not enough. The following refinement prescribes the next isogeny class **relative to the baseline** on a subset of the Boolean family that still suffices for every branch affine part. C08 independently suggested the same extra comparison.

Choose a fixed set $V\subset S$ disjoint from $\mathfrak h$, typically among the three-adic places. Write $Y_v=Y(\mu_{*,v})$ and $X_v=Y_v^\perp$ for the local scalar conditions. Let $\mathcal A$ consist of the global sign classes with the usual $X$-conditions away from $V$, unrestricted at $V$. The local pairing map
$$
             \mathcal A\longrightarrow
                  \big(\bigoplus_{v\in V}Y_v\big)^\vee
$$
has kernel $\langle\mu_*\rangle$ and image the annihilator of the localization of $\langle y\rangle$, by Poitou–Tate and (4). Select the complement $\mathcal A'$ consisting of those classes vanishing at $\mathfrak h$; the local sign group there is one-dimensional and $\mu_*$ spans it. Use §4 with a basis of $\mathcal X+\mathcal A'$ in place of the previous basis. In particular all its classes vanish at the private primes. No disjointness between $\mathcal X$ and $\mathcal A'$ is required.

The weighted constructions of (4a) and (4b) apply also with $\gamma$ replaced by $y=\gamma-w$. One can prescribe both arrays independently. Indeed in (6) choose $\sigma$ to read $(\gamma,y)=(1,0)$ or $(0,1)$, with all signs zero as before. This is possible because the two ordinary characters are independent. For either array take a basis adapted to its own tests, or extend the desired linear functional on that subspace to their sum. The $R$-reading in the determinant is the same for both arrays. The argument with the norm subgroup in (5) is unchanged.

### The extra cochain

Use the actual class of $P_x$ in §2 with first entry $y$ and sign entry
$$
           \pi_x=\pi_*+\sum_i x_i(\pi_i^0(y)+m_i' d_i).
$$
The constants $m_i'$ correct the private lines on the **scalar** curve. They need not agree with the branch corrections. Lift the actual three-division cocycle through the preceding ordinary-kernel isogeny, namely to $E(\mu_x)[3\lambda]$. Over $K$ choose $T_E,R_0,S_0$ with $\lambda S_0=R_0,\lambda R_0=T_E$, so $3S_0=-T_E$. With $\lambda$ oriented as in C07/result.md §4.3, the twisted action gives
$$
 gR_0-R_0=\mu_g T_E,\qquad
 gS_0-S_0=\mu_gR_0+(\kappa_g-\mu_g^2)T_E,
$$
where $\kappa$ is fixed, independent of the twist. This follows from $\rho^{-m}=1+m\lambda-m^2\lambda^2\bmod\lambda^3$. Write the new lift in coordinates $-\widehat y S_0+\pi_x R_0+b_xT_E$, with the top sign chosen consistently with $d\pi_x=\mu_x\cup y$. Then
$$
      db_x=-\operatorname{carry}(y)+\kappa\cup y
                         -\mu_x^2\cup y-\mu_x\cup\pi_x.              \tag{11}
$$
Any common reversal of the ordinary boundary basis changes the corresponding signs consistently. In particular the mixed formula is (8) with $\mu_x,y,\pi_x$ replacing $c_x,\gamma,q_x$. The global actual lift exists by taking a further division of the actual point. One may choose its projection to be the prescribed literal cocycle, since any required coboundary can be lifted geometrically.

At $V$ use the actual reference points on the transported curves and the near-one changes of basis of §2. Their literal three-division projections agree with the global projections. The difference between the global and reference last coordinates is an ordinary class $b_x-b_{x,v}\in Y_v$. Indeed the two actual Kummer points have the same three-division class, so their difference is three times a local point, and any ambiguity from the choice of a rational three-torsion element is also an ordinary Kummer boundary. Equivalently compare the chosen three-divisions directly: their difference is local rational and the last displacement is its ordinary boundary. At a place outside $V$ of $S$, choose the same transported reference actual lift when available. The exact old cochain transport is available from (5) at all places except $\mathfrak h$, where each test vanishes. The invariant at an old site outside $V$ is zero because the test belongs to $X_v$. At other good unramified places choose unramified local actual lifts for the transported three-division class, with no contribution. Tests vanish at all private places.

Thus for $a\in\mathcal A'$ the value
$$
       J_x^H(a)=\sum_{v\in V}\operatorname{inv}_v
                                \big(a\cup(b_x-b_{x,v})\big)
$$
is the sum over all sites for this choice of local comparisons. One can work over $K$ and divide by two throughout. At old places the reindexing by the root offset $j$ changes $b_v$ by $-j\pi_v+j^2y$, directly from $\rho^j$ on the three generators. Equations (9) and (11) now prove (7) for $J^H$ as well, with independently prescribed mixed coefficients. In this computation the actual points may be chosen separately at each vertex. There is no imposed dependence of their three-isogeny divisions on the Boolean coordinates.

### Order of the choices

Prescribe the disjoint pair code of §5 in the direct sum $\mathcal X^\vee\oplus(\mathcal A')^\vee$. The $H$-part is independent of the future choice of $P$. Retain exactly the vertices with $J_x^H=0$. By the preceding duality the tuple of discrepancies on $V$ belongs to the span of the single localization of $y$. Multiplying $P_x$ by $1+3m$ adds $m y$ to that last coordinate, since $3S_0=-T_E$, and leaves the first two entries unchanged. Choose $m$ to remove this simultaneous discrepancy. Consequently the transported covering points can be made to agree with those of the baseline modulo the next isogeny on $V$. In terms of $P_x$ their differences lie in the image of $3\lambda:E(\mu_*)\to E(\mu_*)^\chi$ at each such place. Further multipliers $n\equiv1\bmod9$ preserve this extra class and can still meet the prime-to-three formal requirements of §3.

For any later value of $P$ satisfying the branch hypotheses, some retained vertex has $J_x=0$. Indeed (7) for the full branch family, with its actual affine part, and the fixed $H$-part are a single instance of the simultaneous Fourier estimate in §5. The branch class and affine lift at a vertex of that full family are defined by $c_x$ and the global second cochains. They do not require that a representative of $H_x$ already realize the desired other local data. Even if these ancillary data are only chosen at retained vertices, the argument applies provided the branch hypotheses themselves hold on the full cube. In particular only the retained vertices need be used as groups of forms in a subsequent simultaneous roughness sieve.

The assertion here gives no independent prescription of the last coordinates of the baseline itself. Those coordinates can instead be observed once the initial $H_*$ point is fixed. The local application below uses just this relative form.

## 8. Two wild cubic completions with complementary scalar indices

Let $F_b=\mathbf Q_3(\pi)$ with $\pi^3=3(1+b\pi)$ and $b=\pm1$. This use of $b$ is unrelated to the real coordinate of (3). Put $v=1+b\pi,\ E=F_b(j)$, and take $c=\gamma=0$ locally. Assume $w$ is a ramified rational character
$$
    D=\zeta^\sigma\beta^r,\quad \beta=(1+3j)/(1-3j),\quad
         \sigma=\pm1,\quad r\in\mathbf F_3 ,
$$
with any consistent local normalization of $C,D$. As in §1 normalize both imaginary parts to
$$
                   h=-m/(2v),\qquad
          m=\begin{cases}1&b=-1,\\16&b=1.\end{cases}               \tag{12}
$$
Thus $\mu_H=[-2h/3]=[m]$ because $3v=\pi^3$. Write $u=[3^2\,4^e]$ and $U=[-9]$, with $e$ arbitrary. The following dimensions are attained with a common $P(v)$ direction on the retained family of §7.

| $b$ | $d_X(\mu_H)$ | $d_X(0)$ | $\dim P_X$ | $\dim P_Y$ | $d_X(M_0)$ | $d_X(T)$ |
| --- | --- | --- | --- | --- | --- | --- |
| $-1$ | 1 | 1 | 3 | 3 | 2 | 1 |
| $+1$ | 1 | 1 | 3 | 3 | 1 | 2 |

Here $P_X,P_Y$ are the pure first projections at $c=0$. Each completion has scalar sign-minus-ordinary Euler contribution $-1/2$ to the $e$ and $H$ calculations. The other two contributions are opposite, with absolute value $1/2$. [C27/wild_unit.md](../C27/wild_unit.md) gives the independent projection argument, including $P_X$ equal to all units, $P_Y=Y(0)$ and $P_X^\perp$ the unramified line. This excludes no rational $w$, since the rational $w$'s already lie in $Y(0)$ by restriction from $\mathbf Q_3$.

### The two branches and their scalar images

Write $A=a+jh$, $A'=-a'+jh$. Solutions of
$$
                [a+jh]=[a'+jh]=[D]\quad\text{over }E              \tag{13}
$$
include two different small branches. Precisely one has $v_\pi(a)=3$ and one has $v_\pi(a)=4$. In each case the digits through grade six are fixed. Take $a$ on the valuation-three branch, $a'$ on the other. Then $M=[a-a']$ is a unit class, and $d_X(M_0),d_X(T)$ are as in the table even allowing every variation of the last unit digit of $M$.

Here are reproducible finite details. Use [wild3.py](wild3.py) with $\mathtt{python3\ -c\ 'import\ wild3;wild3.verify()'}$ in the present directory. Its short output is [wild3.txt](wild3.txt). In $E$ take $\theta=j/\pi$, so
$$
          \pi=-\theta^2/(1+b\theta^2),\qquad
          3=-\theta^6/(1+b\theta^2)^2 .
$$
The unit cubes modulo $\theta^{10}$ are the cubes of all units with digits at exponents zero through four, giving 18 different residues. Indeed terms of higher grade in the input affect a cube only from grade ten on, and all grade-ten principal units are cubes by logarithm and exponential. For $a$ integral the term $a+jh$ has either valuation $0,2$ or $3$ in $E$. The middle value is excluded by the cube class. Thus seven digits of $a$ over $F_b$ suffice to classify (13). Exhausting these gives exactly the two solutions modulo $\pi^7$ printed for each of the twelve profiles. Negative valuations are irrelevant for this construction since we start with the chosen local integral points. Each lift of either solution is valid. The norm condition in (13) automatically produces the $r=N(t)$ in (2).

For the scalar check divide $a-a'$ by $-\pi^3$, which does not change its class. The first four digits of this unit are fixed and the last, of grade four, is allowed to vary arbitrarily. Since $[9]=[v]$, the scalar unit labels are $M_0=[(a-a')v]$, $T=[(a-a')v^{-1}4^{-e}]$. The code checks all three last digits and all three rational unit classes. It uses C08/cubic3.py with the indicated polynomial, enumerating the possible classes of $H$ at $[H(1+H)]=t$. For completeness, over $F_b$ all units of depth five are cubes. It suffices to enumerate integral $H$'s with $1+H$ a unit and $0\le v_\pi(H)\le7$, using five unit digits. Higher valuations reproduce the same classes modulo three from valuations 5,6,7. Interchange $H,-1-H$ and inversion preserve the label up to cubes and cover the remaining cases. Flex values are included by the same near-flex calculation.

### Preservation of the needed precision

Translate (2) by $r=\pi+\pi^2 X,\ a=\pi^3 Y$. The integral equation becomes
$$
 Y^2=X^3+(\pi^2/v)X^2+(\pi/v)X+
                       (1-h^2/v)/\pi^3.                            \tag{14}
$$
The last coefficient is integral by (12), with reduction 0 for $b=-1$ and 1 for $b=1$. The chosen point with $v_\pi(a)=3$ is nonsingular in the reduction. Prescribe its class modulo 3 by §6. After multiplying global points by an even integer congruent to one modulo 9, all local representatives lie on the nonsingular subgroup $E_0$. To see this directly, the double at a singular reduction has slope of valuation $1-v_\pi(Y)$ by (14). If that valuation is zero the double has a different $X$-residue and is nonsingular; if it is negative the double is formal. A point with $Y=0$ doubles to the origin. The nonsingular reduction group is additive of order three. Consequently points in $E_0$ agreeing modulo 3 agree on nonsingular reduction, and have the indicated unit $Y$-residue.

Write $E_i$ for the formal filtration for $i\ge1$. We have $[3]E_1\subseteq E_4$. In the odd formal parameter $-X/Y$, the linear term of multiplication by three is $3z$, the degree-three coefficient is divisible by $\pi$ since the reduction is additive, and the even terms vanish. At $b=-1$ also $[3]E_0\subseteq E_4$: the point with $r=\pi/v,\ a=3/(2v)$ is of order three by (2) or the tangent criterion, and gives a nonzero nonsingular reduction in (14). It generates $E_0/E_1$. At $b=1$, $[9]E_0\subseteq E_4$ suffices. Here $\mu_H\ne0$ and the ordinary image has dimension $4-1=3$, equal to the dimension of $E(\mu_H)^\chi(F_b)/3$, since its three-torsion is zero. Thus the image of the ordinary-kernel isogeny on local points is exactly $3E(\mu_H)^\chi(F_b)$. Section 7 therefore gives equality modulo nine on the retained family. In using divisibility modulo three or nine within $E_0$, one may take the dividing point in $E_0$, since the quotient by $E_0$ has exponent dividing two.

Translation of an integral nonsingular point of (14) by a formal point of parameter $z$ changes $Y$ by
$$
                \pm(3X^2+2(\pi^2/v)X+\pi/v)z+O(z^2)
$$
with integral higher coefficients, by the invariant differential or the addition law. Consequently a difference in $E_4$ gives $a-a_{\rm ref}\in\pi^8\mathcal O_{F_b}$. This proves that every $a$ in the retained family has identical first eight digits. A common $a'$ may be chosen in the other ball of (13); its free digit of grade seven can ensure any required last unit digit of $M$. The scalar labels are now identical throughout. These choices persist on open sets of the common second input. A prescribed first point at $b=-1$ needs only §6, while $b=1$ uses the additional synchronization of §7.

### Lower condition

The first paired ratio is $-(a'-jh)/(a-jh)$. With $q^3=(a'-jh)/(a-jh)$, its right hand side differs from one at $E$-grade three. Thus $v_\theta(q-1)=1$. Both $q-\zeta$ and $\zeta q-1$ have valuation one, so the inverse slope and the conjugate product in C08/mwlocal.md §3 are units. This gives $k_*\in P_X$, including root offsets. The branch triple for $(-w,0)$ with zero lower entries is available by restriction of C27/fixedbranch.md §1 at $\mathbf Q_3$; the omitted-axis point can be zero. The pure first correction by $P_X$ is allowed with zero second entry since $c=0$. This proves local compatibility. For matching the previously specified lower data throughout the family, $q^3$ changes by a factor in $1+\theta^{13}\mathcal O_E$ since the numerator is fixed and $a$ changes by $\pi^8$. Hence $q$ may be transported by a factor of depth seven. The logarithmic derivative of the fractional linear slope has valuation $3-1-1=1$, so the slope changes by a factor of depth at least eight. Its norm is then a sign unit of grade at least four in $F_b$. This last estimate alone leaves the grade-four offset potentially nonzero; if an exact comparison of slopes is needed, the reciprocal roots and the admissible local changes must be tracked, beyond local membership in $P_X$.

### A stronger precision check

In fact §7 gives the needed higher precision at **both** signs. Use it at both completions when comparing the lower slopes. At $b=1$, $[3]E_0\subset E_3$. The assertion holds on $E_1$ already. At an integral nonsingular point with $Y$ a unit, the tangent slope $s$ in (14) satisfies $s^2\equiv\pi^2/v\bmod\pi^3$, since $4Y^2v\equiv1\bmod\pi$. Hence $X(2P)-X(P)=s^2-\pi^2/v-3X$ has valuation at least three. The numerator $Y(2P)-Y(P)$ is a unit. The addition $2P+P$ is therefore in $E_3$, including the vertical case. Thus $[9]E_0\subset E_6$.

At $b=-1$ use instead the source of the isogeny. Its model is $Y^2=X^3+16$ since $\mu_H=0$. Translate $X$ by $-1+\pi$; the coefficients of degrees $2,1,0$ have valuations $3,3,5$. At a point with singular reduction the translated $X$ has valuation at least two (valuation one would give cubic valuation three), and $Y$ has valuation at least three. The derivative of the right hand side has valuation exactly three. As for (14), doubling maps this point into the nonsingular subgroup. The translated model is minimal since its discriminant has valuation nine. The ordinary kernel generator $(0,4)$ before translation reduces to a nonidentity smooth point, hence generates the nonsingular subgroup modulo its formal subgroup. The isogeny on that immediate source formal subgroup has image in $E_3$: its differential multiplier has valuation two, and the odd power series has integral coefficients. For the multiplier one may start with the usual rational three-isogeny with multiplier one and target $Y^2=X^3-432$. Its change to (2) divides $X,Y$ by the second and third powers of $2\pi$, and its change to (14) divides by the corresponding powers of $\pi$, giving the asserted valuation. The target is minimal since the final discriminant has valuation $27-24=3$. Because the kernel generates the source smooth quotient, the entire source nonsingular subgroup maps into $E_3$. For a difference in $E_0$ belonging to the image of $3\lambda$ we may double first to put the preimage in that source nonsingular subgroup and then remove the factor two in the filtration, whose successive quotients have order three. Thus such differences lie in $E_6$ here as well.

Consequently the strengthened synchronization gives $a-a_{\rm ref}\in\pi^{10}\mathcal O_{F_b}$. In the slope calculation the change of the cube has grade at least $20-3=17$, the transported cube root changes at grade at least eleven, and the slope at grade at least twelve. These are cubes. Coherent transported root choices give identical slope classes, with any separate choices of deck offsets handled by the original transport. This also leaves the normalized point ratios arbitrarily within the finite precision needed for the displayed local calculations.

At these places the extra matching also controls the choice of deck at $b=-1$. Indeed equality of the last coordinates of §7, after removal of the single common multiple of $y$, puts the differences of the chosen local three-divisions in the image of $\lambda$. Hence the differences of the chosen points on the degree-three cover belong to $3E(\mu_H)(F_b)$ after identification with the untwisted cover. The ordinary kernel generator is not in this subgroup: at $b=-1$ it generates the nonzero additive reduction on the source, and at $b=1$ its nonzero isogeny boundary $\mu_H$ already excludes it. To see that the close inverse branch belongs to the desired coset, at $b=-1$ the image $\lambda E_1$ equals $E_3$. Indeed the multiplier has valuation two and for this assertion one can first use the formal logarithm on $E_2$ to get $\lambda E_2=E_4$, then the index of the full image is $3^3$ by the ordinary Kummer dimension. The source smooth subgroup has the same image on three-primary quotients as the full source, because its component quotient has exponent dividing two. Since $E_0/E_3$ has order $3^3$, the inclusion previously proved has to be equality on the target smooth subgroup. The same logarithm gives $3 E_3=E_6$. Thus every base difference in $E_6$ has a preimage in $3E_1$, within the same near-point inverse branch, and no other deck translate can be in this coset. At $b=1$ one may simply use §6 and local injectivity on a small formal ball, or the fact that the image of $3E$ covers the required difference by the last-coordinate comparison itself and the generator is excluded. In particular the apparent multiplication of the inverse-slope norm by a power of $M$ on an untracked change $q\mapsto\zeta q$ must not be silently dropped.

In fact the formal argument just given at $b=-1$ applies unchanged at $b=1$. The source $Y^2=X^3+16\cdot16^2$ scales by the unit 4 to $Y^2=X^3+1$; translating by $-1$ gives coefficients $-3,3,0$. The same valuation test at a singular point puts its double on the smooth subgroup, the kernel generator $(0,1)$ is smooth and nonzero in the reduction, and the multiplier still has valuation two. This gives $\lambda E_1=E_3$ and the close-branch assertion at both signs.
