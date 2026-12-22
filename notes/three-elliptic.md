# Simultaneous first-isogeny Selmer targets for three related cubic twists

21 December 2026. Proposed arithmetic lemma for the smaller Weyl group strategy. This note assumes the indicated field, old Selmer classes, and freedom to use the described auxiliary primes. It does not establish the geometric hypotheses, an isogeny comparison to the ambient lattice, or a result for arbitrary surfaces.

## 1. Statement

Let $k$ be a number field, $\chi$ its nontrivial mod-three cyclotomic character and $\epsilon$ a second independent quadratic character. Use additive notation for characters valued in $\mathbf F_3$-modules and Kummer cube classes, and write a quadratic character also for its one-dimensional module over $\mathbf F_3$. Let $L/k$ be cyclic of degree three, with generator $\sigma$. Let $E/k$ be a $j=0$ elliptic curve with CM isogeny $\lambda:E\to E^\chi$ having kernel $\epsilon$. Put
$$
 E_\pm=(E^\chi)_{\pm a}/L
$$
for the two cubic twists of $E^\chi$ by $a,-a$ in $H^1(L,\chi)=L^\times/L^{\times3}$. Assume the three conjugates of $a$ are independent. On all curves we will use a common additional cubic twist $t\in k^\times/k^{\times3}$, restricted to $L$ where appropriate.

Write $A,B$ for the Selmer groups of $\lambda$ and its dual on $E$, and $C_\pm,D_\pm$ for those on $E_\pm$. Their coefficient modules are respectively
$$
 \epsilon,\quad\epsilon\chi,\quad
 \epsilon\chi|_L,\quad\epsilon|_L .
$$
The groups vary with the common twist; the Galois modules stay fixed. Write $\kappa$ for primary dimension minus dual dimension on any one curve. Assume at the starting twist, absorbed into $E$:
* all three $\kappa$ are zero;
* $0\ne c\in H^1(k,\epsilon)$ belongs to $A$, and $0\ne\gamma\in H^1(k,\epsilon\chi)$ restricts into both $C_\pm$;
* the restriction of $c$ does not belong to either $D_\pm$.

Restriction to $L$ on these two one-dimensional nontrivial character modules is injective by inflation-restriction, since neither becomes trivial there. We write $c,\gamma$ for the restrictions as well. Given a finite set of old places to protect, including $2,3,\infty$, all bad reduction and ramification, and the supports of the Kummer classes, there is a common cubic twist trivial locally at those places with
$$
 A=\langle c\rangle,\quad B=0,\qquad
 C_+=C_-=\langle\gamma\rangle,\quad D_+=D_-=0. \tag{1}
$$
The two $C$ groups need not be stable under $\operatorname{Gal}(L/k)$. That is one reason a plain assertion about detecting arbitrary classes by inert primes of $L$ would not suffice.

A sufficient old exclusion for the last hypothesis is a place split on $\chi,\epsilon$ and in $L$ where $c$ is ramified, $E$ has good reduction after undoing a ramified cubic twist, and $a$ is a noncube unit at at least one place above it. Indeed the two Kummer lines there differ from the line of $E$ by nonzero local slope shifts. This is the situation sought at a transverse $\Gamma_2$ marking with nontrivial unramified line rotation. The lemma uses the actual exclusion, irrespective of the way it is obtained.

## 2. Prime choices and the local moves

At a new prime $q$ of good reduction away from 3, all three old local conditions are unramified. After ramifying the common twist, the inertia-fixed 3-primary torsion on each curve equals the $\lambda$ kernel. This follows from the nontrivial CM scalar of order three acting on the Tate module. Local Kummer classes can be computed on the rational 3-primary torsion because the other parts are uniquely 3-divisible. They therefore come from dividing a rational target $\lambda$-torsion point on the $\lambda^2$-torsion. The new unramified intersection is zero, and all inertia directions allowed by the module occur. This also holds for the dual. At a split-sign place with both characters $+1$ the new local condition is a line represented in the pair of coordinates (tame inertia, Frobenius) by $(v,dv)$ for a slope $d$. Over the three places of $L$ above a completely split such prime the three slopes for either one of $E_\pm$ are
$$
 d_i=d_0\pm e\,a_i,\qquad e\ne0, \tag{2}
$$
where $a_i$ are the values on the three conjugate local Frobenius elements. Indeed on $E[3]$ a cubic twist adds a nonzero common scalar times its Kummer character to the upper triangular extension coordinate since $\zeta_3-1$ is a uniformizer of the CM ring. The common twist supplies the same nonzero inertia denominator and the same numerator shift at all three places. Formula (2) is needed only up to a nonzero factor and a common summand.

Use the following prime types with the additional twist ramified, always of valuation one modulo three on $k$.

| name | $\chi$ | $\epsilon$ | split in $L$ | $\Delta\kappa_E$ | $\Delta\kappa_{E_\pm}$ |
|---|---|---|---|---:|---:|
| $P$ | $-1$ | $+1$ | yes | $-1$ | $+3$ |
| $N$ | $-1$ | $-1$ | yes | $+1$ | $-3$ |
| $N_0$ | $-1$ | $-1$ | inert | $+1$ | $-1$ |
| $Q$ | $+1$ | $+1$ | yes | $0$ | $0$ |

At $P$ the new local conditions on $A,D_\pm$ are zero; at $N,N_0$ they are zero on $B,C_\pm$. The table follows from local dimensions by the Greenberg–Wiles formula. We will also use the direct Poitou–Tate comparison: if a formerly unrestricted unramified condition is dropped to zero, the group loses precisely the rank of the old evaluation map. The dual group gains the complementary dimension. At $Q$ the local lines change transversely. If old evaluations of one group surject onto the old local conditions, its opposite group gets no new classes: reciprocity against the old evaluations forces every possible new opposite class to have zero new ramified residues. If the old opposite group was zero it remains zero. The dimension of the surjecting group therefore stays fixed. These are instances of [Poitou–Tate comparison](https://wstein.org/misc/sagedays18_papers/howard-the_heegner_point_kolyvagin_system.pdf#page=6).

Here are the precise Chebotarev freedoms. For primes split in $L$, choose a place above the prime. For classes with a coefficient character trivial on the specified Frobenius, evaluations at the three places are, up to a fixed reordering, given by
$$
 z\longmapsto \big(f(z),f(\sigma z),f(\sigma^2 z)\big) \tag{3}
$$
where $f$ is an arbitrary linear functional on the finite space generated by the desired classes and conjugates in $H^1(L,\epsilon\chi)$, or $H^1(L,\epsilon)$. To see this, choose a lift of $\sigma$ fixing both quadratic fields and take the places by conjugation. On the common kernel of both signs over $L$, restrictions of independent classes of one sign are independent characters by inflation-restriction of degree prime to three. Their joint evaluation image is the full vector space. The three nontrivial sign types $\epsilon,\epsilon\chi,\chi$ over $L$ are independent in the evaluation problem by the character decomposition under the two involutions. This both supplies (3) and allows arbitrary simultaneous $a_i$ at $Q$. The restrictions from $k$ are treated as part of the same spaces. The prescription on the exponent-three ray field of $k$ is independent over $L$, since its sign type is trivial. Thus a prime split in $L$ may always be required to have trivial class in that ray quotient. We use a sufficiently deep modulus for the old places, enlarged every time a prime must be protected. The cube ray condition produces a multiplier with precisely the designated valuations modulo three, a cube at the protected places. Multiple primes can be prescribed using the product ray class.

The same independence permits the $N_0$ choices in pairs with inverse ray classes, prescribing the two inverse nontrivial projections to $L$ if $L$ occurs in the ray field. The ray field may be enlarged to include $L$ throughout. In particular one may ask for $\gamma(F)\ne0$ over $k$ at the first prime. At either prime $\gamma(F^3)=0$, since $\epsilon\chi(F)=+1$. Hence its restriction remains in both $C_\pm$.

## 3. Accumulating a large supply of independent places

First apply one $P$ with $c(F)=0$, and two $N_0$ as above. At the latter places $c$ is automatically zero locally. At $P$ the old $\gamma$ is automatically zero locally over $L$. This preserves the required primary classes, sets all three Euler differences to 1, and excludes $\gamma$ from $B$ by the first $N_0$. Protect all these primes for the remainder.

Apply further $P$ primes with $c(F)=0$ until $A=\langle c\rangle$ and $D_+=D_-=0$. Each unnecessary class in $A$ can be detected by (3) since it is independent from $c$ even over $L$. Each nonzero class from a $D$ group is independent from $c$ by the old exclusion, so can likewise be detected. None of the three groups can grow at such a move, and one may target a single class at a time. Thereafter add as many more $P$ primes as needed. Let $n$ denote the total number of further $P$ primes, beyond the first paragraph of this section. Then
$$
 \dim B=n,\qquad \dim C_\pm=3n+1 .
$$
In the finite collection of all these cohomology groups the subspace $B$ embeds, by restriction, in $H^1(L,\epsilon\chi)/\langle\gamma\rangle$ since $\gamma$ was excluded from $B$. The cyclic permutation acts trivially on this image.

Use the operator $N_\sigma=\sigma-1$ on $H^1(L,\epsilon\chi)/\langle\gamma\rangle$, with $N_\sigma^3=0$ and $N_\sigma^2=1+\sigma+\sigma^2$. Put $V_\pm=C_\pm/\langle\gamma\rangle$ and
$$
 r_j(V)=\dim(V\cap\ker N_\sigma^j),\quad j=1,2 .
$$
The lack of stability of $V$ under the cyclic action causes no problem for this definition. The ambient space for each step can be taken finite by adjoining all conjugates in question.

For the extra $P$ primes after the $D$ groups vanish, all three new independent inertia coordinates occur in each $C$ group, by the dimension jump and the zero old inertia. The subsequent $P$ moves have nested conditions, so jointly one gets a surjection to all these triples of inertia coordinates. Inertia coordinates at conjugate places are identified by conjugation. Applying $N_\sigma^2$ sums the triple on each such orbit. Consequently
$$
 3n-r_2(V_\pm)\ \ge n-O(1),
$$
where the constant is independent of the number of extra primes. Take $n\ge4$ sufficiently large that this difference is at least 6 on both sides.

## 4. Converting short cyclic orbits into long ones

Apply primes $Q$ with $c(F)=\gamma(F)=0$ and not all three $a_i$ equal. Always require a nonzero old $B$ evaluation and surjective old $C_\pm$ evaluations onto the three unramified coordinates of each sign. The old opposite groups stay at their targets by reciprocity as explained in §2 (the sole $A$ generator is zero at this prime). Thus all dimensions in §3 remain the same and all designated classes survive. The embedded space $B$ in the quotient can change, but it stays injected and fixed by the cyclic action.

At such a prime, take a class in a new $V$ and examine its local triples of inertia and Frobenius values using a global representative. These values are unchanged by adjusting the representative by $\gamma$. If the class is in $\ker N_\sigma$, both local triples are constant. The slopes (2) are not all equal, so those triples must both be zero. In particular every new such class lies in the old group and has old evaluation zero. If the class is in $\ker N_\sigma^2$, both triples have sum zero. Writing the inertia tuple as $(v_1,v_2,v_3)$, we have
$$
 \sum_i v_i=0,\qquad \sum_i a_i v_i=0.
$$
Thus any new inertia lies in a line. A class with zero inertia has zero Frobenius values also, by transversality. Therefore if the old $\ker N_\sigma^2$ part evaluated with rank $e$ at this prime, the new $r_2$ is at most $r_2-e+1$. The new $r_1$ is at most the old $r_1$ minus the corresponding old evaluation rank.

Here is a simultaneous choice argument.
* First kill $r_1$ on both signs. In each nonempty $\ker N_\sigma^2$ part select a nonzero element, choosing it in $\ker N_\sigma$ if possible. Require a nonzero $f$ value on each such vector and on one nonzero element of $B$. These are at most three homogeneous nonzero tests. At least $2/9$ of all $f$ satisfy them: one nonzero condition leaves $2/3$, and each further condition can discard at most $2/9$ of the original space since it cuts the first nonzero condition by an independent hyperplane or is redundant. Thus positive $r_2$ cannot grow and positive $r_1$ drops.
* Once $r_1=0$, target a sign with $r_2\ge2$. Choose independent $u,v\in V\cap\ker N_\sigma^2$ there. Then $N_\sigma u,N_\sigma v$ are independent fixed vectors. Require $f(N_\sigma u)\ne0$, a nonzero test on $B$, and for the other sign if its $r_2>0$ a nonzero $f(N_\sigma u')$ for one such nonzero $u'$. These are all in the fixed space and again leave at least $2/9$. Since $u,v$ are independent modulo that fixed space, we may also require the two rows $(f(u),f(v))$ and $(f(N_\sigma u),f(N_\sigma v))$ to be independent, still leaving at least $4/27$. The old evaluation rank on the targeted short part is now two. Thus its $r_2$ drops, and the other remains at most its former value or one, whichever is greater.

In each step the simultaneous surjectivity requirements remove at most
$$
 13\cdot3^{-(3n-r_2(V_+))}+13\cdot3^{-(3n-r_2(V_-))}
$$
of the space of choices. Indeed a proper image of (3) lies in one of the 13 vector planes. Each equation is $f$ vanishing on the image of $V$ under a nonzero polynomial in $N_\sigma$ of degree at most two. Its kernel is contained in $\ker N_\sigma^2$ since $N_\sigma^3=0$. This bound is smaller than $4/27$ with the chosen large $n$ and stays so throughout. All the choices are permitted by §2. Finitely many conversions thus give, simultaneously,
$$
 r_1(V_+)=r_1(V_-)=0,\qquad
 r_2(V_+),r_2(V_-)\le1. \tag{4}
$$

## 5. The final simultaneous evaluations

The following linear assertion is useful in its own right. Let $H$ be a finite-dimensional $\mathbf F_3$-space with $N^3=0$, let $B\subset\ker N$ have dimension $n\ge4$, and let $V_+,V_-\subset H$ each have dimension $3n$ and satisfy (4) with this $N$. There is a map $f:H\to\mathbf F_3^n$ restricting to an isomorphism on $B$ such that both maps
$$
 V_\pm\longrightarrow(\mathbf F_3^n)^3,\qquad
 z\longmapsto (f(z),f(Nz),f(N^2z))
$$
are isomorphisms.

Fix any isomorphism on $B$ and extend it uniformly at random. For either $V$ the following successive estimates suffice.
1. Expose $f$ on $\ker N$. The image $N^2 V$ has dimension at least $3n-1$. Failure of $fN^2$ to have rank $n$ on $V$ has probability at most $\tfrac12 3^{-2n+1}$. Indeed, for each line of nonzero functionals on the target, vanishing on $N^2V$ is impossible if its prescribed values on $B\cap N^2V$ do not vanish. More directly, if $r=\dim(B\cap N^2V)$ then at most $(3^{n-r}-1)/2$ functional lines can meet the prescribed vanishing, and each has probability $3^{-\dim N^2V+r}$. Also require $f(Nu)\ne0$ if $V\cap\ker N^2$ is a line generated by $u$. This costs at most $3^{-n}$, since $Nu\ne0$ is fixed by $1+N$ and its value is either prescribed nonzero or uniform.
2. On success put $V'=\ker(fN^2|_V)$, of dimension $2n$. Now expose $f$ on $\ker N^2$. The image of $NV'$ modulo $\ker N$ has dimension at least $2n-1$. The random part of $f$ on this image yields rank $n$ for $fN|_{V'}$ except with probability at most $\tfrac12 3^{-n+1}$, by the same functional union bound.
3. On success $V''=\ker(fN|_{V'})$ has dimension $n$ and intersects $\ker N^2$ trivially by the condition on $Nu$. Thus $f|_{V''}$ is a uniform square matrix, invertible with probability $\prod_{i=1}^n(1-3^{-i})\ge(2/3)(1-\sum_{i\ge2}3^{-i})=5/9$.

Multiplying the conditional bounds (or using their union bound before the last step) gives success probability at least
$$
 \left(1-\tfrac12 3^{-2n+1}-3^{-n}-\tfrac12 3^{-n+1}\right)\frac59>\frac12 .
$$
Success for both signs therefore occurs for some common $f$.

Apply this assertion to the finite space generated by $B,V_\pm$ and their conjugates in the quotient by $\gamma$, using $N=N_\sigma$. The $n$ coordinates of the resulting $f$ prescribe $n$ new primes of type $N$ in the notation of §2, with $\gamma(F)=0$ on each, by (3). The change from $1,N_\sigma,N_\sigma^2$ to $1,\sigma,\sigma^2$ is invertible. Choose all primes for the pre-change spaces and make one common twist supported at them modulo cubes. On $B$ the new condition is zero and the imposed evaluations are an isomorphism. On each $C_\pm$ the new condition is zero and the evaluations are an isomorphism modulo $\gamma$. Consequently the new $B$ is zero and the new $C_\pm$ are precisely the designated lines. The table gives the other three groups, proving (1).

This argument concerns isogeny Selmer groups only. Under finiteness of the relevant 3-primary Tate–Shafarevich groups the surviving primary classes are Kummer, by the square-order argument for dual isogenies of elliptic curves. It makes no conclusion about kernels of different auxiliary isogenies without a further local comparison.

## 6. Variant preserving the marked affine data at every new prime

For the application to the full rotation group impose the following additional hypotheses.
* $\gamma$ is excluded from $B$ already at an old place. This replaces the use of the first $N_0$ prime to exclude it.
* Over $L$ the line rotations form the full $\mathbf F_3^3$ given by the three conjugates of $a$, with the sign $\chi$ acting by simultaneous inversion. Write $\mathcal R$ for the five-dimensional root quotient. In the basis below the prescribed affine cocycle $b$ takes values in $V=\epsilon\chi\mathcal R$ and the top coordinate of $b$ is $\gamma$ up to nonzero scalar.

Then the construction in §§1–5 can be made with the **additional conditions**
$$
 c(F)=\gamma(F)=0,\qquad b(F)=0 \tag{5}
$$
on each selected Frobenius, including both $N_0$ primes. In particular all three classes vanish in local cohomology there. These requirements do not mean that an arbitrary prior choice of cocycle representative evaluates to zero on every conjugate Frobenius.

Here is the module calculation underlying this assertion. In the internal Eisenstein ring write $\lambda_{\rm int}=\sqrt{-3}$, distinct from the isogeny on $E$, and choose coordinates for the root lattice and its dual as
$$
 R=\mathcal O^3+\mathbf Z_3\lambda_{\rm int}^{-1}(1,1,1),\qquad
 \Lambda=\mathcal O^3+\lambda_{\rm int}^{-1}\{u\in\mathcal O^3:\sum u_i\equiv0\bmod\lambda_{\rm int}\}.
$$
The second formula follows from the ordinary trace pairing for the $A_2^3$ sublattice, whose dual is $\lambda_{\rm int}^{-1}\mathcal O^3$, by the orthogonality to the glue vector. In $R/3\Lambda$ use the basis
$$
 h=\lambda_{\rm int}^{-1}(1,1,1),\qquad e_1,e_2,e_3,\qquad
 z=\lambda_{\rm int} e_1=\lambda_{\rm int} e_2=\lambda_{\rm int} e_3.
$$
The equality of the last three classes follows from $3\Lambda$, and their common class is nonzero by the sum-of-residues condition. The five displayed vectors span and the index gives dimension five. A basic rotation on coordinate $i$ sends $h$ to $h+c_1e_i+c_2 z$, and $e_i$ to $e_i+c_1 z$ for a fixed nonzero $c_1$, because $(\zeta_3-1)/\lambda_{\rm int}$ is a unit. It fixes the other $e_j$ and $z$. The simultaneous inversion acts by negative conjugation, so it fixes $h,z$ and negates each $e_i$. With $D_{\rm rot}$ the rotation group, this gives
$$
 [D_{\rm rot},V]=\langle e_1,e_2,e_3,z\rangle,\qquad
 V/[D_{\rm rot},V]=\epsilon\chi .
$$

Let $H$ be the kernel over $L$ of the two signs and the rotations. After restriction to $H$, all the auxiliary classes in §2 of types $\epsilon,\epsilon\chi$ are ordinary additive characters and $b$ is an additive map. The restrictions of a basis of either sign type remain independent, even jointly with prescribed rotation data: restriction past the signs is injective by the prime-to-three index, and the only possible further kernel factors through a rotation module of type $\chi$. That module has no homomorphism to either of the other nontrivial sign types. The exponent-three ray characters restricted from $k$ are of trivial type. In particular $\gamma|_H$ is onto. Thus $b(H)$ contains a vector with nonzero $h$ coordinate. It is rotation-stable by conjugation. Applying one and two rotation differences shows that $b(H)$ contains $z$ and every $e_i$, hence equals $V$.

Now impose on $H$ vanishing of all the sign characters under consideration and of the ray characters. The image under $b$ still contains $[D_{\rm rot},V]$: commutators of any lift of a rotation in the common sign kernel over $L$ with an element of $H$ lie in the new kernel and have precisely the corresponding difference as $b$ value. This proves the required independence **apart from** the prescribed $h$ coordinate. In choosing any Frobenius, impose zero on $c,\gamma$ (including literal zero on the inactive sign if desired) first, with the remaining tests in §§2–5. For the two $N_0$ primes this is allowed by the initial exclusion of $\gamma$ from $B$. The image just proved then adjusts the remaining coordinates of $b$ to zero without disturbing any of those tests, by multiplication on the left by an element of $H$. This applies also for Frobenius outside $G_L$. These commutator operations control only the stated finite data. A separate ancillary extension must be checked for further intersections if additional splitting is required.

One possible old local pattern for the simultaneous exclusions is $\chi=\epsilon=+1$ at a prime inert in $L$, with a nonzero rotation sum (so $a$ is a noncube unit over $L$), $c$ ramified, and $\gamma$ nonzero unramified over $k$. If $E$ has the nontrivial ramified CM line generated by $c$, then $\gamma\notin B$, its restriction is zero locally over $L$, and $c$ stays ramified over $L$ and misses both shifted lines there as in §1. Existence of such old marked geometry is separate from the switching lemma.

## 7. Two-dimensional rotation image

The targets (1) with the extra requirements (5) still follow when the rotation image is
$$
   D_{\rm rot}=\{(d_1,d_2,d_3)\in\mathbf F_3^3:\textstyle\sum d_i=0\}
$$
and the line action also contains the pure cyclic permutation $p$ and simultaneous inversion as in §6. In fact, if a lift of the permutation has rotation part $d$ and the inversion has no permutation part, conjugating the lift by inversion shows $2d\in D_{\rm rot}$, so the pure permutation occurs. Here use coordinates in which inversion has no rotation part, achievable by conjugation since two is invertible.

The new quotient of $V$ by the rotation differences has two coordinates, the first $\gamma$ as before and the second
$$
 \delta=\sum_i b_{e_i}\in H^1(k,\epsilon).
$$
Indeed the rotation differences span the augmentation plane of the $e_i$, together with $z$. Inversion acts with the specified signs, and the permutation fixes both quotient coordinates. For this case replace the old exclusions by
$$
 \gamma\notin B,\quad
 A\cap\langle c,\delta\rangle=\langle c\rangle,\quad
 D_\pm\cap\langle c,\delta\rangle=0
 \quad\text{(with restriction to $L$ for the last equality)}. \tag{6}
$$
Assume $\gamma\ne0$ and $c\ne0$ as before. These exclusions are to hold at protected old places. Prescribe $\delta(F)=0$ throughout alongside $c,\gamma$. At a $P$ move the extra restriction still allows detection of each unwanted class by (6). At $Q,N$ the prescribed tests in the other sign are independent of both $c,\delta$, and nonconstant rotations at $Q$ are available. For the commutator argument in §6 one no longer needs $b(H)=V$: a single element with nonzero $h$ coordinate suffices. Applying two rotation differences for $d=(0,1,-1)$ produces a nonzero multiple of $z$, since $d\cdot d=2$. Applying one difference for each $d$ now gives the whole augmentation plane modulo $z$. As in §6 these differences are available within the common kernel of all prescribed additive characters. The remaining coordinates of $b$ can therefore be adjusted to zero. This proves the assertion conditional on (6).

Here is a sufficient local realization of (6). Take two old places with both signs trivial, where the marked section and local cubic twist have the tame cuspidal form of prym-affine.md. Assume that $c$ has nonzero inertia, $b$ is unramified there and at either Frobenius $g$ one has
$$
 b(g)=u(g-1)\ell\quad\text{modulo }(g-1)\mathcal R,\qquad
 u\in\mathbf F_3^\times,\quad \ell\in\Lambda\setminus R.
$$
This formula follows from dividing the inertia-determined $\lambda$-torsion class represented by $\lambda\ell$, exactly as in the local computation of prym-affine.md. Write $\ell=\lambda_{\rm int}^{-1}w$ with $\bar w$ in the augmentation plane and nonconstant modulo $\lambda_{\rm int}$. At a place with pure permutation Frobenius $g=p$, the vector $(p-1)\bar w$ is a nonzero constant vector, giving a nonzero unramified $\gamma$. Since the old Kummer line of $E$ is ramified it excludes $\gamma$ from $B$. At a place with pure rotation $g$ of vector $d=(0,1,-1)$, one has $\delta(g)$ equal to a nonzero scalar times $d\cdot\bar w\ne0$: the augmentation plane modulo the constants has a nondegenerate one-dimensional pairing. This excludes $\delta$ from $A$. The place splits in $L$, and the three $D_\pm$ Kummer lines have distinct slopes by (2). Yet the local image of any combination of $c,\delta$ is the same at all three places over it. It must be zero to belong to $D_\pm$, and $c,\delta$ are locally independent by inertia. This proves (6). As in §6 one must arrange the marked local data separately.
