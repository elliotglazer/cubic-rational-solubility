# C21. The norm–trace pencil for the moving plane

Snapshot 8983a79, 22 December 2026. Compare C17/result.md §§3–4, C07/result.md §1, notes/reverse-pencil.md, notes/diagonal-binary.md, paper/negativeinterface.tex and paper/decision.tex. This argument starts directly with an equation. It does not require a proof of the geometric classification, a list of exceptional surfaces, fivefold descent or finiteness for abelian fivefolds.

## Scope of the combined notes

The initial implication below is strengthened in [exceptional.md](exceptional.md), [primary.md](primary.md), [normic.md](normic.md) and [commutator.md](commutator.md). The last note summarizes the improved sign tests. The matching-primary case uses an additional project prime theorem and ordinary Schinzel for two degree-nine polynomials. A separate unconditional part at the end of this file gives the single-field interpolation, with its precise remaining rank gap.

## A conditional surface implication

Let $D/\mathbf Q$ be a cubic field. Write $\delta$ for its discriminant sign, i.e. the quadratic character of the permutation on its three embeddings, possibly trivial. Take a separable cubic $H(s)\in\mathbf Q[s]$ with $G(s)=H(s)-1$ separable. Assume both cubics irreducible for now. Use $h,g$ for their discriminant signs and $\chi$ for the mod-three cyclotomic character. Write $t=-\operatorname{Tr}(u)/3$. Consider
$$
 X:\quad N_D(u)+t^3 H(z/t)=0,\qquad (u,z)\in D\oplus\mathbf Q .
$$
Use the homogeneous extension at $t=0$. This is C17's surviving family when $H(s)=ps^3+s+r$. The argument applies also to any separable $H,G=H-1$ as above. Smoothness of X follows directly. At $t=0$ vanishing of the z-derivative would force $z=0$, hence one zero coordinate and two opposite nonzero ones on the split norm, with nonzero gradient. At $t\ne0$, singularity would require the three pairwise products of coordinates equal and $H'=0$. Two zero coordinates would give a repeated H-root, and three equal coordinates a repeated G-root.

Assume
$$
 \delta\ne h,\qquad \chi\delta\ne g.                                      \tag{1}
$$
Assume the three-primary Tate–Shafarevich groups of elliptic curves over $\mathbf Q$ are finite, as in (E) of paper/decision.tex. Assume in addition Schinzel's hypothesis for pairs of irreducible integral univariate cubics with positive leading coefficients and no common fixed prime divisor of their product. The only pairs needed are the two cubics above after a common rational affine substitution and separate nonzero rational scaling. Then **every everywhere locally soluble $X$ has a rational point**, giving a decision under these two arithmetic inputs by the elementary parallel searches of paper/decision.tex. In particular for fixed $G,H$ this gives the implication for all discriminant signs except at most two. See [exceptional.md](exceptional.md) for a further pairing argument when the second sign agrees, and a local criterion for the first sign. The two signs include, respectively, a possible invisible first Selmer test from the roots of H and an invisible dual test from the roots of G. Schinzel's hypothesis is a genuine additional assumption.

### The elliptic curve and its two modules

Set $a=H(s)\ne0,1$. Its plane section $z=st$ is the curve
$$
 C_a(D):\quad N_D(u)=a(\operatorname{Tr}(u)/3)^3 .
$$
In split coordinates $z_i$, the split curve $E_a$ has three coordinate flexes $P_i$, given by $z_i=0,\ \sum z_j=0$. Give it origin one of them. Smoothness follows from the partial derivatives. A cyclic permutation is translation by a point of order three, since its eigenvectors on the plane either have zero sum with all coordinates nonzero or all entries equal, so none is on the curve. A transposition fixing the origin is negation. Thus $A_a=\operatorname{Jac} C_a(D)$ is the quadratic twist of $E_a$ by $\delta$, and the isogeny $\phi:A_a\to A'_a$ killing the differences of those flexes has kernel $V=\mathbf F_3(\delta)$. Its dual $\nu$ has kernel $V^*=\mathbf F_3(\chi\delta)$ by the Weil pairing. Label the three embeddings by $\mathbf F_3$, with Galois action $i\mapsto\delta(\sigma)i+w(\sigma)$. This defines a fixed nonzero
$w\in H^1(\mathbf Q,V)$ independently of $a$. By taking the origin flex, its image in $H^1(\mathbf Q,A_a)$ is the class of $C_a(D)$ up to sign. A field point is equivalent to the $\phi$-Kummer condition on w there. This includes local fields.

Here are two torsion boundaries with the conventions left free up to a common nonzero factor.

* If $\delta=1$, the $\nu$-boundary of a nonzero rational coordinate flex on $E_a$ is $[a]$. With $O=P_3$, use $f=-a z_1/z_3$ with divisor $3(P_1)-3(O)$. At O in $z_1=1$, the local parameter $T=\sum z_i/3$ gives $z_3=-aT^3+\cdots$, so f has leading coefficient one. Evaluating at $P_2$ gives a. This is the usual function for dual-isogeny descent, since [3] pulls its divisor back to three times a principal divisor and the resulting character on ternary division is pairing with $P_1-O$.
* If $\delta=\chi$, the $\phi$-boundary from $A'_a[\nu](\mathbf Q)$ is $[1-a]$. Over $K=\mathbf Q(\zeta_3)$, use $z_i=T+\zeta^i x+\zeta^{-i}y$ with $i=0,1,2$. The equation becomes $x^3+y^3+(1-a)T^3=3Txy$. The three coordinate flexes have $T=0$. A fourth flex $R=(x,y,T)=(0,-\sqrt[3]{1-a},1)$ lies above a nonzero element of the quotient kernel, and the three choices of the radical are permuted transitively by the cycle on the $z_i$. Thus its division cocycle is the radical character on $G_K$. The target kernel is rational over $\mathbf Q$ by its sign, and restriction to K is injective in three-primary cohomology.

### Local modifications

Fix a finite set S including the infinite place, $2,3$, all primes ramified in the three root fields, all primes of nonintegrality, nonunit leading coefficient, discriminant or resultant of G,H, and all primes $\le 7$. At each finite old place choose a point of X with $t\ne0$ on a smooth fibre. This is possible by smooth local density on the surface. Fix an open ball of parameters there preserving both local Kummer subgroups. For example, split the finite division data in small étale charts, continue a finite set of points representing each local quotient along with their lifts, and use perfect duality of the two local images to see that the resulting inclusions must be equalities. The class w belongs to the primary subgroup. The real place has zero cohomology.

Outside S at good reduction of both curves take unramified conditions. For s integral there, with $a$ or $1-a$ in the maximal ideal, use the following table. The conditions at an auxiliary or final new prime do not depend on the nonzero order of vanishing or on the residual unit.
$$
\begin{array}{c|cc}
 &\phi&\nu\\\hline
 H(s)\equiv0&0& H^1(\mathbf Q_q,V^*)\\
 G(s)\equiv0&H^1(\mathbf Q_q,V)&0 .
\end{array}                                                               \tag{2}
$$
Over the extension of degree dividing four killing the twist and containing $\zeta_3$, reduction at H is a triangle. Its three flexes reduce to smooth points of different components, still distinct on the resolution, and the isogeny is quotient by a component subgroup. In Tate uniformization this enlarges the period lattice with no change to the multiplicative coordinate, hence is surjective on points. At G the reduction is nodal at $(1,1,1)$ with the three flexes in the identity torus. Killing their subgroup cubes the torus parameter and the dual has the previous surjectivity property. Use local duality and descend vanishing by restriction and transfer through degrees prime to three. These arguments also prove (2) over finite extensions of the completions. For a pole of s replace $T=\sum z_i/3$ by $T'/s$ in independent variables $z_1,z_2,T$. Reduction is $-z_1z_2(z_1+z_2)=\operatorname{lc}(H)T'^3$, smooth. Thus poles outside S cause no change.

Write $U,U^*$ for the finite Selmer spaces on $V,V^*$ with the old local choices and unramified conditions elsewhere, modified by (2) as primes are selected. At an H-prime with $\delta(q)=-1$ and at a G-prime with $(\chi\delta)(q)=-1$ the table already agrees with unramified conditions. Indeed on the zero side the unramified subspace has dimension zero and the opposite conditions follow by duality. At every other H-prime the primary condition drops one dimension. At every other G-prime the dual condition drops one dimension.

### Cutting the two groups before specializing

Start with $w\in U$. If $U^*\ne0$, choose a nonzero y in it and a fresh prime splitting G and the sign fields with nonzero unramified reading of y. Impose $G(s)$ of valuation one there. This drops $U^*$ by one, preserving U by the global Euler difference or by reciprocity paired against y. Repeat to reach $U^*=0$. Next for $x\in U\setminus\langle w\rangle$, choose a fresh prime splitting H,D and the sign fields with nonzero reading of x, and impose $H(s)$ of valuation one. This drops U by one retaining w, preserving $U^*=0$ by the same reasoning. Repeat to obtain $U=\langle w\rangle$.

For clarity, over the compositum of the quadratic sign fields restriction on $H^1$ is injective. The restricted classes are homomorphisms transforming under their respective signs. In the first step y can be read nontrivially on the kernel of the root character of G because those signs differ by (1). In the second step x can be read on the joint kernel of the rotation characters of H and D since their signs are $h,\delta$, and x, of sign $\delta$, is not proportional to w. In each case use Chebotarev on that finite extension. At the chosen primes there is a simple root of the desired polynomial, giving the local valuation prescription. The argument allows all previously imposed ramification on the classes being tested.

### The two remaining primes

We can force the residual prime of H to have sign $\delta=-1$ if $\delta\ne1$, and that of G to have $\chi\delta=-1$ if $\chi\delta\ne1$. To see this, take $s$ in a rational arithmetic progression matching all local balls, with denominators supported on S. After clearing fixed powers at the specified primes from each of H and G, the signs of their two individual prospective prime values are fixed by the congruences at the conductors and by the real sign. If the required sign of one output is wrong, insert one extra good prime with a root of that polynomial and negative value of that output character and require order one there. Such a prime exists because the stabilizer of a root has index three, so cannot lie in the kernel of a nontrivial quadratic character. This prime changes neither Selmer structure by (2). The new fixed factor flips exactly that output sign. The progression can always be refined with positive step by the Chinese remainder theorem, preserving all signs and balls at the original places. More explicitly, if $s=b+cN$, choose c divisible enough at every prescribed prime after clearing denominators that the coefficients of $N^i$ for $i>0$, after dividing out the local content, vanish modulo the conductor and the prime. The normalized constant is a unit there. Away from the prescribed places c is a unit and the two nonzero reductions have at most six roots between them, fewer than the residue field size. Adjust the overall signs for $N\to+\infty$.

Now apply the stated Schinzel input to the two normalized polynomials. Their large prime values are distinct by the unit resultant away from S. Each gives exactly one fresh prime of valuation one. For $\delta\ne1,\chi$, both are harmless and the actual Selmers have dimensions $(1,0)$.

If $\delta=1$, the new H-prime is necessarily split in D. Indeed $a=H(s)$ is a local norm from D wherever the fibre has a point, so the cyclic algebra $(D,a)$ vanishes locally there. The old choices and all other primes give such points, since w satisfies the primary conditions there. Reciprocity gives vanishing at the remaining H-prime, where order one and unramifiedness imply splitting. Thus w remains, and the dual Selmer grows by exactly one (by the Euler difference), spanned by the torsion boundary $[a]$ of fresh valuation one. The dimensions are $(1,1)$.

If $\delta=\chi$, the new G-prime adds one dimension to the primary group while the dual stays zero. The new class is $[1-a]$, the torsion boundary independent of w by its fresh valuation. The dimensions are $(2,0)$.

In all cases the dual Sha kernel is zero and the primary Sha kernel has dimension at most one. Finiteness and the perfect alternating Cassels–Tate pairings give square group orders and equal image orders for the two adjoint isogenies. Their kernel orders therefore have square ratio. The primary kernel is trivial and w is Kummer. This gives a rational point on the **single** section selected above. No auxiliary geometric class list enters this conclusion.

## Removing the simultaneous prime assumption for local solubility and the Euler difference

We retain (1) and begin just after the two abstract spaces over $\mathbf Q$ have been cut to $(1,0)$. This part is unconditional. For each sufficiently large odd prime $n\ne3$, one can choose a **single** number field L of degree n with an everywhere locally soluble specialization, all old finite places split with the prescribed points, both fresh support primes of degree one, and
$$
 \dim\operatorname{Sel}_{\phi} A_a - \dim\operatorname{Sel}_{\nu} A'_a
   =1+\mathbf 1_{\delta=\chi}-\mathbf 1_{\delta=1}.                    \tag{3}
$$
Here a is $H(\theta)$ for one primitive element $\theta\in L$. L can be disjoint from any fixed finite extension by choosing n large enough. This result controls the difference. It does not bound the individual dimensions.

### The replication obstruction and its correction

Require L totally real and replicate the old conditions and fixed test primes at n split factors. At every other place begin with unramified conditions. Put $c=\dim V^{G_\mathbf Q}-\dim(V^*)^{G_\mathbf Q}=\mathbf 1_{\delta=1}-\mathbf 1_{\delta=\chi}$. This is unchanged over L. The local Euler contributions at every specified prime and at infinity scale by n. At unramified-condition primes away from three the contribution is zero, since the dimension of coinvariants of Frobenius equals that of its invariants. Thus Greenberg–Wiles gives the initial difference
$$
             c+n(1-c)=1+(n-1)(1-c).
$$
For instance in the generic sign case a simple replication has at least n primary classes. Disjointness of the extension from all old data cannot remedy this.

At $(n-1)(1-c)$ further distinct primes splitting D and H choose one split local factor with H of order one and all other factors in good reduction. At these primes w is zero, so they preserve w. Each drops the difference by one, leaving it equal to one. These are legitimate simultaneous local demands, as the primes are arbitrarily large and a single cubic root lifts to an arbitrarily small open set of exact valuation. Choose distinct parameters on all the split factors. This choice may be made before constructing L.

### Simultaneous specialization

Apply the elementary interpolation of C12/support.md §4 to H and G. Here are details to specify which field is used and the compatibility at the two output primes.

Let $f_i=H,G$, let $\alpha_i$ be one of its roots and put $L_i=\mathbf Q(\alpha_i)$. Enlarge S for all fixed bad primes of interpolation, which can be done before any Selmer cut. At the extra good primes used in the cuts and correction retain the prescriptions above. At each selected prime take $P_v(T)=\prod_{j=1}^n(T-s_{v,j})$ with the split local choices, including repetitions realized by arbitrarily close **distinct** parameters. At one additional large prime use an Eisenstein polynomial with all its root evaluations $P_v(\alpha_i)$ units there, choosing the prime so that $\alpha_i$ are units; no new support is introduced. At infinity choose a monic polynomial of n distinct real roots.

For the prospective output prime of H, if $\delta\ne1$, require negative sign under $\delta$. For G, if $\chi\delta\ne1$, require negative sign under $\chi\delta$. The relevant sign is now specified on an absolute degree-one prime of $L_i$, through its ideal norm to $\mathbf Q$. The ray class determined by the old generators $P_v(\alpha_i)$ fixes that sign. If it is incorrect, insert one extra large prime, with a simple root of $f_i$ and the requisite negative sign, exactly as in the fixed-field proof above. At just one local factor specialize $f_i$ to order one, with the other factors units for both outputs. This flips the sign forced by the ray class. Indeed the extra fixed ideal at $L_i$ is a prime of norm that rational prime, and the character was already unramified there. The other output is unaffected. All these changes contribute zero to the Euler difference.

Choose $r_i\in L_i$ close to $P_v(\alpha_i)$ at every specified finite place, with ideal the exact prescribed orders times one degree-one prime, distinct even below, and with $r_i/Y$ close to $P_\infty(\alpha_i)$ at the archimedean places for an arbitrarily large common Y. This uses the fixed-field prime-element theorem in the form of paper/normprimes.tex, discussion of normprimes:eq2 (only trivial additional Frobenius data). For the exact analytic input see also [W. Kai, Theorem 3.1.1](https://arxiv.org/pdf/2209.11816), with the fractional ideal of the prescribed orders, fixed modulus and a small scaled convex box in the archimedean algebra of each cubic root field. The box can avoid every coordinate hyperplane. Primes of residue degree greater than one have negligible contribution since each possible ideal of norm comparable with $Y^3$ has boundedly many generators in such a box by the unit lattice, and there are $O(Y^{3/2})$ such higher-degree primes. This also allows distinct rational primes below the outputs. Only L itself needs to be totally real. The prescribed sign of the fresh prime is automatic by the preceding ray calculation.

Interpolate $P(\alpha_i)=r_i$ by a polynomial of degree n close to $P_v$ at the finite places and, after dividing by Y, close to $P_\infty$. Indeed the Chinese remainder map on coefficients of degree $<6$ is invertible, integral with integral inverse away from S. Add a multiple of the monic normalization of HG, choosing the remaining coefficients in a translated lattice by approximation. The finite congruences cost a fixed lattice mesh and a bounded error at infinity before division by Y. The polynomial is Eisenstein at the added prime, so any root $\theta$ gives the field L just specified.

At each unspecified prime q the normalized local valuations of $f_i$ on the homogeneous pair $(\theta:1)$ are nonnegative. The sum over its completions, weighted by residue degrees and in integer normalized valuations, equals the order of the binary resultant of P and $f_i$ provided P is primitive at q. Indeed the product of the primitive local linear root factors gives the primitive minimal polynomial up to a unit, by the Gauss norm. This resultant is a unit away from the corresponding output prime and has order one there by the root evaluation. P is primitive at q since a nontrivial common factor would divide both resultants. Thus precisely one prime of L, of residue degree one, contributes to each output. A pole of $\theta$ away from the specified places contributes neither. These are exactly the two new positions of (2), with signs as desired.

If $\delta=1$ the H-prime splits in $DL/L$ by reciprocity of $(DL/L,a)$ as before; here $DL/L$ is cyclic of degree three, and all other places are locally soluble. The new H-prime contributes $-1$ to the difference. If $\delta=\chi$ the fresh G-prime contributes $+1$. Otherwise both are harmless, proving (3) and local solubility. The embedded w remains nonzero by restriction and transfer. The indicated torsion boundaries remain independent by the fresh valuations. Consequently if the dual Selmer dimension is exactly $\mathbf1_{\delta=1}$, the square-order argument applies under the **additional** elliptic finiteness over L, giving a point over L and then solubility over $\mathbf Q$ by [Alexeev–Schreieder, Theorem 1.2](https://arxiv.org/pdf/2609.15930v3).

### Exact remaining arithmetic in this replacement

For the symmetrically replicated conditions before adding the correction primes, Shapiro identifies the two groups over L with the two original groups plus those on $V\otimes I_L, V^*\otimes I_L$, where $I_L=\ker(\mathbf F_3[\operatorname{Hom}(L,\overline{\mathbf Q})]\to\mathbf F_3)$. The splitting by the constant vector is valid because n is prime to three. It preserves all local conditions since at the old split places they are literally replicated, and the other conditions are unramified (locally Shapiro carries unramified classes to the unramified classes by restriction to inertia and Mackey, also where L ramifies). This shows precisely why ordinary disjointness does not exclude new classes.

At the asymmetric H-primes the primary space only shrinks. Its restriction from the old line of w survives. Before the last two primes, after balancing the difference, the dual space has dimension zero **if and only if** the old augmented dual is zero and the $(n-1)(1-c)$ selected evaluations are independent on the augmented primary. Indeed the latter starts with dimension $(n-1)(1-c)$ plus the augmented dual dimension. Thus these are missing rank assertions on the *chosen field*, even though its degree, all old decomposition data, all support evaluations and the desired Euler characteristic are already arranged. In the case $\delta=1$, vanishing before the terminal H-prime suffices. Such vanishing is not proved by the specialization. The same issue persists if one adjusts the number of G-primes and compensates by more H-primes. The project’s U and Kummer tests over the original field do not test these augmentation modules.
