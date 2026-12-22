# Split trace coordinates and the marked elliptic row

Proposed argument, 21 December 2026. This treats the split-axis cyclic cubic in [cyclic-hesse.md](cyclic-hesse.md). It uses the Brauer–Manin hypothesis on the *original* surface, the finiteness of the 3-primary Tate–Shafarevich groups below, and the twist comparison in [trace-elliptic.md](trace-elliptic.md). This note concerns the elliptic and lattice stages, not the general Prym conclusion.

## 1. Split axes and the marking

Assume $k$ does not contain $\mu_3$, the three Hesse axes are defined over $k$, and the surface $X$ has a Brauer–Manin adelic point. In the notation of cyclic-hesse the permutation is trivial, so the abelian threefold is $T=E_0\times E_1\times E_2$, three cubic twists of the companion Jacobian $E$. Let $\mathscr R\subset\mathbf F_3^3$ be the subgroup of relative exponents **in the three trace coordinates**, i.e. the exponents in (3) of cyclic-hesse up to a common sign. We may assume the three projections $d_i$ of $\mathscr R$ are nonzero and pairwise distinct. If two agree, two of the original axis exponents agree by formula (3) in cyclic-hesse, giving a fixed flex after adjoining $\mu_3$. If some $d_i$ is identically zero, say $d_0=0$, the original axis exponents satisfy $a_2=a_0+a_1$. After adjoining $\mu_3$ the two triples
$$
             L_{0,t,u-t},\qquad L_{1,t,t+w},\qquad t\in\mathbf F_3
$$
are stable, for fixed $u\ne w$. They form six skew lines. Inside each triple both indices vary, and the criterion for $L_{0,l,v}$ to meet $L_{1,m,n}$ is $n-m=v+l$, by substitution in cyclic-hesse (2) and $\delta^3\ne1$. Contract and use the adelic points as in Weyl-prime-to-three §2. Quadratic descent is by a secant. The remaining hypothesis on the three projections implies $\dim\mathscr R\ge2$.

Retain the notation $\epsilon$ for the independent binary sign, $\chi$ for the cyclotomic sign and $\omega=\epsilon\chi$. Choose the marked binary section $B$ as in trace-elliptic §1, cyclic-lower §3 and cyclic-hesse. The finite local choices on the dual plane can also be required to realize the same evaluations as the given adelic point for the finitely many algebraic Brauer elements below. Indeed, at the finitely many relevant places move the point in a small open set preserving the evaluations, choose a transverse smooth section through its projection, and use local smoothness to retain a point on the section in this open set for all sufficiently close lines. At remaining places the evaluations are constant (zero on integral models away from a fixed finite set) and one uses the flex-tangent avoidance. Hilbert irreducibility gives full translations of the three-dimensional marked torsor in cyclic-lower §3, also over the kernel of the line data, signs and binary sign. As in assemble-P §1, we may further extend quadratically to have $\chi$ split at old places while retaining all finite data. The *specific* Brauer elements below are defined over the field where the axes split before that auxiliary extension. Evaluation sums of those elements remain zero after scalar extension. If a preceding degree-prime-to-three extension has been used to split the axes, the adelic hypothesis may be applied there: corestriction of each algebraic Brauer element and compatibility of evaluation show that the scalar extension of the original adelic point annihilates it.

Use the lattice $N\hookrightarrow T$ and the projection $F=N[\lambda]\to V_0=\ker(\mathbf F_3^3\xrightarrow{\sum}\mathbf F_3)$ of cyclic-branch-tests, incorporating the common sign $\epsilon$ on the target. Denote by $\theta$ the marked cocycle in $F$, initially globally Kummer on $N$. Its image consists of the three classes $\gamma_j$ in the common group $H^1(k,\epsilon)$ of trace-elliptic §2. Their differences $\gamma_j-\gamma_{j-1}$ are the companion class $c$ up to a common sign, and their sum is zero. These identities again follow first over the linear kernel by the displayed tritangent formula there, then globally since the independent negative sign kills inflation. By full affine image,
$$
          H=\langle c,\gamma_0\rangle=\langle\gamma_0,\gamma_1,\gamma_2\rangle
                    \subset H^1(k,\epsilon)
$$
has dimension two. The three $\gamma_j$ and $c$ represent its four lines. At the initial parameter $c$ belongs to the primary group for $E$ and each $\gamma_j$ to the primary group for $E_j$. Here primary means the $\lambda$-Selmer group of character $\epsilon$, and dual the opposite group of character $\omega$.

Over the linear kernel the affine projection of $\theta$ may be prescribed arbitrarily subject to the two evaluations in $H$. After setting those evaluations one may still change the bottom coordinate without changing any of the scalar evaluations of either sign or any abelian ray character: use the commutator of a nonconstant rotation with a translation whose plane component is not orthogonal to it. The available full affine image and the shear formula of cyclic-branch-tests §1 prove this assertion even when the shear image is only one-dimensional. In particular the only scalar inflations from the marked group are $H$ on the primary sign and none on the opposite sign. At the new primes below require $\theta$ literally zero on Frobenius, with zero evaluations on $H$.

## 2. The Brauer comparison for a possible extra companion class

Write $\rho$ for the deck action on the plane section or its Jacobian, using the corresponding pushforward action on divisor classes of $X$, and put $\lambda=\rho-\rho^2$. Let $M$ be the geometric Picard classes orthogonal to the hyperplane $\mathcal H_X$. The deck action has $1+\rho+\rho^2=0$ on $M$. Indeed the 27 lines span the geometric Picard space over the rationals and each orbit triple has sum $\mathcal H_X$ by its tangent plane. Thus $\lambda^2=-3$ there.

For each axis take the integral difference
$$
               D_j^X=[L_{j,1,0}]-\rho[L_{j,0,0}]\in M .
$$
Its restriction to the section is the $D_j$ of cyclic-hesse §2. Moreover $sD_j^X=\chi(s)\rho^{d_j(s)}D_j^X$ for the appropriate relative coordinate $d_j$. This formula already holds in the geometric Picard lattice. For example use $[L_{j,\ell,0}]-\mathcal H_X/3$ in the tritangent calculation: their sum over $\ell$ vanishes and so does their sum over the three deck rotations. Taking the indicated differences gives exactly the same formula as for $D_j$.

Consequently
$$
      b_j(s)=s(D_j^X/\lambda)-D_j^X/\lambda
                      =\frac{\rho^{d_j(s)}-1}{\lambda}\,D_j^X
$$
is an integral cocycle in $M$, with order dividing three in cohomology. Its image in $H^1(k,\operatorname{Pic}\bar X)$ lifts to an algebraic Brauer element by the Hochschild–Serre sequence over a number field. This is one of the elements protected in §1.

On the section choose $f$ with $\lambda f=D_j$. Under the $\lambda$-torsion identification, $\gamma_j$ is represented by $\rho^{-d_j(s)}s f-f$. Viewed in $H^1(k,E)$, the class is therefore the negative of the restriction of $b_j$: indeed
$$
           s f-f=(\rho^{d_j(s)}-1)f+\gamma_j(s)
$$
since rotations act trivially on $E[\lambda]$. This argument passes to the image in $H^1(k,\operatorname{Pic}\bar B)$ without choosing a rational point on $B$.

If $\gamma_j$ belongs to the initial companion Selmer group, its Weil–Châtelet image lies in $\Sha(E)$. The equality of the Cassels–Tate pairing and the Brauer evaluation on a genus-one torsor, for instance [Colliot-Thélène and Poonen, §2.6](https://math.mit.edu/~poonen/papers/shafamily.pdf#page=7), now yields
$$
                    {\rm CT}_{E,\mathrm{initial}}(c,\gamma_j)=0 .
$$
The sign of $c$ as the class of $B$ is immaterial. By linearity the same holds against every initial companion class in $H$. This explains the use of the Brauer hypothesis here.

## 3. Simultaneously giving all four elliptic curves dimension three

The primary-minus-dual Euler difference starts at zero on each curve after the indicated quadratic choice. As in three-elliptic §2 the contributions at good places off three vanish, and the split old places, places over three, and complex places give total zero. All character modules have no global invariants. At good primes $q$ away from the old set introduce a common cubic twist with valuation one modulo three and a local cube at previous places. These moves are realized by the ray prescription of three-elliptic §2, using the independent signs. In this split-axis case rotations have cyclotomic character and hence no common quotient with a trivial exponent-three ray character. The scalar evaluations of signs $\epsilon,\omega$ and their joint functionals are independent of the rotation and ray choices. The commutator in §1 fixes the remaining bottom coordinate. All chosen primes can be arbitrarily large.

At a prime of type $N_0$, with $\chi=\epsilon=-1$, the primary conditions enlarge to full and the opposite conditions become strict on every curve. At a prime of type $P_0$, with $\chi=-1,\epsilon=1$, the roles reverse. At split $Q$ primes with $\chi=\epsilon=1$, each new condition is transverse to unramified, with slope $s$ on $E$ and $s+u d_i$ on $E_i$, with $u\ne0$ common. This includes the opposite conditions with their corresponding normalization. We will use only the primary slopes at $Q$.

Use $N_0$ moves to kill the four dual groups one at a time, since there are no dual inflations. Continue to $n$ such moves, with $n\ge500$ large. Now all four primary groups have dimension $n$. They still contain their indicated marked classes. Their intersections with $H$ have not changed from the beginning: all the scalar classes of $H$ vanish locally at each added place. These intersections have dimension one or two. Denote the primary groups by $A_i$, including a companion index $*$, and write $B_i$ for their images in the common quotient by $H$.

Throughout the following split moves require a nonzero old evaluation on every primary and hold the marked classes locally zero. This is possible by choosing a common evaluation functional on the spaces modulo $H$. It keeps the four dual groups zero and the four dimensions unchanged by reciprocity and Euler. Use $d_*=0$.

First bound the intersections in the quotient. At a prime with $d_i\ne d_j$, any new class common to $B_i,B_j$ is represented by classes in $A_i,A_j$ whose difference in $H$ vanishes locally. The common localization must be zero by the distinct slopes. Thus the new intersection is contained in the old intersection cut by the evaluation hyperplane. Require detection on every old intersection of dimension at least four whenever the slopes differ, in addition to the above four requirements. This is possible since the excluded proportion is at most $6\cdot3^{-4}+4\cdot3^{-(n-2)}$. When the slopes agree the intersection grows at most one: on each space the subspace of new classes unramified at the prime consists of old classes with zero evaluation, and the same assertion holds on the intersection using the common inertia. Cycle through all elements of $\mathscr R$ repeatedly. For each pair, two thirds of the elements have distinct slopes by hypothesis. As long as the intersection dimension stays at least four it decreases by at least one third of the cycle length per complete cycle. After it first drops below four it never exceeds three plus twice the cycle length, by the same estimate between any two times and the two partial cycles. Thus after sufficiently many cycles all six intersection dimensions are at most $57$.

Next choose a trace rotation $d$ with all three entries distinct. Such a vector exists since three proper hyperplanes cannot cover $\mathscr R$ over $\mathbf F_3$ (they have a common zero). Choose also $d'$ with at least two nonzero entries as specified in §4. Make 64 further moves with $d$, then 24 with $d'$. In each run require, on each of the four groups, a nonzero evaluation on the subspace modulo $H$ unramified at all earlier primes of that run. This is possible throughout since $n\ge500$. Indeed at a new prime the subgroup unramified at all places of the run so far is exactly the preceding such subgroup cut by the old evaluation. Consequently the inertia map on that run has full rank equal to the length of the run at the end of the run. In the second run the first rank can lose at most one per move by intersection with the old subspace. In the end every $B_i$ has inertia-map ranks at least $40,24$ on the respective runs, and the intersection dimensions are at most $145$.

Set $h_i=\dim(A_i\cap H)$ and $r=n-3$. In $B_i$ select a subspace $B_i^0$ of dimension $3-h_i$, hence one or two. Require their sums to be direct and their **joint images under each of the two inertia maps** to be direct of full dimension. Require also
$$
                 B_i\cap \sum_j B_j^0 = B_i^0 .
$$
A greedy choice does this. At every step avoid the inverse images of the previously spanned inertia spaces, each of codimension at least $24-7$. Also avoid in the current $B_i$ the sum of any other $B_j$ with all previously selected vectors. These intersections have dimension at most $145+7$ in a space of dimension at least $498$. These finitely many proper subspaces do not cover. The final displayed assertion follows by preserving it at each step.

Pass to the quotient by the sum of all selected spaces. All four remaining spaces have dimension $r$ and any pair meets in dimension at most $153$. There is a common linear map to $\mathbf F_3^r$ injective on each remaining space. Here are details because four hyperplanes can cover a ternary vector space.

Condition a uniform random linear map to be an isomorphism on two of the remaining spaces $D_1,D_2$, which is possible by choosing two isomorphisms agreeing on their intersection of dimension $t\le153$. Extend uniformly on a complement. For a third $r$-space $D$ consider the event of failure on it. An inactive line in $D$ means one contained in $D_1$ or $D_2$; it cannot be killed. For an active $j$-space $P\subset D$ (all its lines active), $1\le j\le3$, put $e=\dim(P\cap(D_1+D_2))$. The probability of killing $P$ is exactly
$$
      3^{-r(j-e)}\prod_{i<e,\ i\ge0}(3^r-3^{t+i})^{-1}.
$$
Indeed both coordinate projections of that intersection into the respective quotients by $D_1\cap D_2$ are injective, since their kernels consist of vectors in one of the two spaces. The first isomorphism determines the required independent images modulo the common subspace for the second. Each remaining vector off the sum is unrestricted. In particular the probability lies between $3^{-rj}$ and $1.001\cdot3^{-rj}$ for these bounds.

Write $N_j$ for the number of $j$-subspaces of $D$ killed. If at least one percent of the lines are inactive, then $\mathbb E N_1\le0.99\cdot1.001/2<1/2$. Otherwise more than $96$ percent of the planes are active by counting their four lines. Therefore
$$
 \mathbb E N_1\le1.001/2,\qquad
 \mathbb E N_2\ge0.96(1-3^{-r})(1-3^{1-r})/48,\qquad
 \mathbb E N_3\le1.001/11232 .
$$
The failure indicator is bounded above by $N_1-3N_2+27N_3$. This is the order-three partial Möbius sum in the lattice of subspaces of the kernel: for kernel dimension $b>0$ it equals $1+3^6{b-1\brack3}_3$ by the Gaussian binomial recurrence, and for $b=0$ it is zero. The failure probability is thus strictly below $1/2$ also in this case. Applying the bound separately to the two remaining spaces proves simultaneous existence.

Take the successive coordinate functionals of this common map as the evaluations for $r$ moves $P_0$. They vanish on $H$, and independent restrictions ensure that each drops every primary by one while the dual groups stay zero. Reach
$$
       \dim A_i=3,\qquad \dim A_i^{\rm opposite}=0,\qquad
       \operatorname{image}(A_i\bmod H)=B_i^0
                       \quad(i=*,0,1,2).                                \tag{1}
$$
The two inertia prescriptions persist since these primary groups have only shrunk. We may include arbitrarily many of the two inert types before specializing the final slice.

## 4. A local obstruction on the dual lattice

A scalar class in $H$ is obtained by applying a unique functional $m\in V_0^*$ to $\theta$. Represent $m$ by a triple modulo constants. The four indicated marked classes are obtained by the forms
$$
       l_i(v)=v_i,\qquad l_*(v)=v_1-v_0,
$$
up to the harmless common sign of $c$. They represent the four lines in $V_0^*$.

At a split ramified prime from the two final runs consider the image of $m\alpha_i$ in $F^*$ for $\alpha_i\in A_i$. Its inertia is represented by $m$ times the scalar inertia of $\alpha_i$. Its Frobenius value is obtained by multiplying by the local primary slope $s+u d_i$. A triple has Kummer image on $N^\vee$ only if it differs by a constant triple from a Kummer on $T$. Indeed $T\to N^\vee$ is the quotient by the diagonal $\lambda$-kernel and the assertion follows by taking Weil–Châtelet groups. The condition on the sum of any such terms is a linear relation. For a **single** term of unit inertia it requires
$$
                 (d_j-d_i)m_j+b d_j
                \quad\text{independent of }j
                \quad\text{for some scalar }b.                          \tag{2}
$$
This just eliminates the two adjustable constant offsets and the common slope. For multiple terms the Frobenius discrepancies add in $\mathbf F_3^3/\langle\mathbf1,d\rangle$. This quotient has dimension one for our first run, and the same elimination applies in the second.

For $d$ with three distinct entries and $i\ne*$, the expression in (2) must equal $b d_i$, so both other entries of $m$ must agree. Thus the kernel of this test is exactly the line of $l_i$. For $i=*$ the kernel is the line of $l_j$ where $d_j=0$, since $d_*=0$. Suppose $j=0$ by relabeling. Choose $d'$ with $d'_0\ne0$ and $d'_1\ne d'_2$, possible by avoiding two proper hyperplanes. It has support at least two. The first companion kernel $m=l_0$ now fails: comparing indices one and two forces $b=0$, contradicting $d'_0\ne0$.

Here is the consequence of the joint inertia prescription. Choose arbitrary lifts of bases of $B_i^0$ to $A_i$, denoted by $\alpha_{i,a}$. Suppose
$$
                  y+\sum_{i,a} m_{i,a}\alpha_{i,a}
                            = L\theta                                   \tag{3}
$$
in $H^1(k,F^*)$ with $y$ a primary class on $N^\vee$ and all $m_{i,a}\in V_0^*$, where $L$ is an equivariant linear operator from $F$ to $F^*$. At the first run $L\theta$ vanishes locally. Hence the linear combination of the tested inertia vectors on the left must vanish. Their independence over that run forces each $m_{i,a}$ through its individual test (2). In particular the three trace coefficients are multiples of the respective $l_i$. Their contributions are Kummers on $N^\vee$ also at the second run by functoriality. The second run therefore implies that every companion coefficient vanishes. We obtain
$$
              m_{*,a}=0,\qquad m_{i,a}\in\mathbf F_3 l_i
                                     \quad(i=0,1,2).                   \tag{4}
$$
No independence of the local unramified slopes from the common twisting parameter was used.

## 5. All the desired pairing rows

Use the neutral movement of trace-elliptic §5, split on $\chi$, negative on $\epsilon$, trivial rotations, modified by products of commutators of the linear kernel. It preserves the groups in (1) and the lattice Selmer groups. Impose the following primary Cassels–Tate values:
$$
  \operatorname{CT}_N(\theta,y)=0\quad(y\in\operatorname{Sel}_\lambda(N^\vee)),
  \qquad
  \operatorname{CT}_E(c,\alpha)=0\quad(\alpha\in A_*).                   \tag{5}
$$
In each of the four scalar groups prescribe in addition a nonzero value on a pair of basis vectors complementary to its marked class ($\gamma_i$ on $E_i$, $c$ on $E$). If $h_i=1$ take the two lifted vectors $\alpha_{i,a}$. If $h_i=2$ take the one lifted vector and a member $m_i\theta\in H$ with $m_i$ independent of $l_i$. Our aim is to show that every linear relation among increments has zero coefficients on these four extra values, and on (5) has starting value zero.

First take both commutator entries in the affine kernel. They cannot affect (5) or the $h_i=2$ tests. They give independent increments of the $h_i=1$ tests since all chosen vectors are independent modulo $H$, and hence independent additive characters on this kernel. This removes those coefficients from any relation.

For the remaining relation use both entries in the linear kernel. The commutator formula is the antisymmetrization of evaluation of the two indicated cocycles, up to the normalization scalar for each row. Absorb that scalar into its coefficient. Thus the annihilator is characterized by
$$
                 y+l_* \alpha+\sum_{h_i=2} a_i m_i\alpha_{i,1}
                            = L\theta
$$
for an equivariant symmetric $L:F\to F^*$. Indeed set $\theta(g)=0$ first and use full image on the other variable to obtain the factorization. Then antisymmetrize and use the independent binary inversion to remove inflation. This is the same linear argument as trace-elliptic §5. Absorb the member of $H$ in $\alpha$ into $L\theta$. Equation (4) forces all three possible trace coefficients $a_i$ zero, and for the companion it forces both the noninflated coefficients of $\alpha$ and the possible $a_*$ zero by independence of $m_*,l_*$. Hence the relation reduces to
$$
                       y+l_*\alpha=L\theta,\qquad \alpha\in H,
                         \quad L\text{ symmetric},                       \tag{6}
$$
with the original symmetric operator retained.

For clarity one must compare the **sum** of the two rows in (6), rather than trying to compare the lattice term in isolation. At the original marked twist both domains are valid: $y$ and $\alpha$ are linear in $\theta$, so locally trivial at every added place and unchanged at the old places. Initially $\theta$ is globally Kummer, and the initial companion value vanishes by §2. In the comparison formula after precisely the same coefficient normalization as for the variation, the sum of the two residual cups is the pairing of $\theta$ with $L\theta$. Use the primitive $-\langle\theta,L\theta\rangle/2$ pointwise. At a place with $\theta=\mathrm d v$ apply both linear maps to the same local trivialization $v$. The correction of the local comparison lifts cancels the primitive by the symmetric identity in trace-elliptic §5. At the old places the twist is a local cube and the ordinary Kummer conditions transport. If the rotation convention on individual factors is changed, the normalization factors must be applied to both the cup and the increment. On the common Hesse model the same cubic twist acts on all factors by the same CM generator. Thus every relation still has value zero before the final neutral adjustments. A single product of commutators realizes all desired increments.

By adjunction of $N\to E_i$, (5) gives the zero row of $\gamma_i$ in its group also. Each primary group has dimension three, an alternating form of rank two and the indicated marked radical. The opposite isogeny kernel on the finite 3-primary Tate–Shafarevich group is zero. The primary isogeny is therefore surjective on these groups by duality, and the order of its kernel is a square by the two principal polarizations. Its dimension is at least two by the pairing and at most three. Hence exactly two, with nondegenerate restricted pairing. The opposite group injects into the orthogonal complement and thus multiplication by $-3$ on that group is injective. We obtain, for $E$ and each $E_i$,
$$
             \Sha(E_i^\chi)[3^\infty]=0,\qquad
             \lambda\Sha(E_i)[3^\infty]=0 .
$$
In particular the companion has a point. On $N^\vee$ the uniformizer factors via $T^\chi$, so its primary Tate–Shafarevich group on the 3-part is killed by $\lambda$. Thus (5) implies $\theta$ globally Kummer on $N$ by perfect duality. On each of the two grades of $N,N^\vee$, multiplication by $-3$ factors through $T^\chi$ by the two successive lattice inclusions, so three kills the corresponding groups.

## 6. Rational lattice generators

Complete point groups at three. The three $E_i^\chi$ have rank one with no rational 3-torsion, and the generators are the projections $Y_i$ of a Kummer lift $Y\in N^\chi(k)$ of $\theta$. Indeed their images $\gamma_i$ generate the primary rational Kummer lines, and the opposite rational Kummer quotients vanish. Thus $T(k)$ is generated by the three $\lambda Y_i$ in their slots. The kernel condition for lifting to $N^\chi(k)$ is exactly
$$
                  \sum n_i\gamma_i=0,
$$
hence $n_i$ are all congruent modulo three. It follows that $N^\chi(k)$ is generated by $Y$ and $3e_iY$, and $N(k)=T(k)$ under the inclusion, generated by $\lambda e_iY$. Here $e_i$ denotes a coordinate projector on $T$; $3e_i$ and $\lambda e_i$ preserve the indicated lattices and descent signs. Finally $N^\vee(k)$ and $(N^\vee)^\chi(k)$ are generated by the images of the corresponding $T$ groups. Indeed the connecting class for $T\to N^\vee$ must be simultaneously Kummer on all three elliptic factors; in the primary grade the three global Kummer lines have zero intersection, in the other grade the rational Kummer groups are zero.

For later use one should distinguish integral operators from $N$ to $N^\vee$ (each $e_i$ is integral there) from operators on $N$ itself. Applying the former to the marked point and taking $\lambda$ images supplies all the dual generators. The proof above is a candidate elliptic input, conditional as stated. It does not assert that preserving these generators and pairings through all necessary further twists or implementing the final Prym argument in every smaller group is automatic.
