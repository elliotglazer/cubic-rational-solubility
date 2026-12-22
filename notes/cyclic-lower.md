# The cyclic cubic, its fixed kernel and relative movements

Research draft, 21 December 2026. This is a companion to [trace-elliptic.md](trace-elliptic.md), [prym.md](prym.md) and [vertex-slice.md](vertex-slice.md). The geometric part applies to a smooth cubic
$$
 X:\quad b T^3+G(X,Y,Z)=0
$$
with smooth plane branch cubic $C=\{G=0\}$. The special comparison with the rank-three lattice of the trace case requires its additional hypotheses. The Selmer switches and global conclusion remain separate.

## 1. The abelian surface and the three branch curves

Write $J=\operatorname{Jac}(C)$ and $H_C$ for the degree-three hyperplane class. A chosen transverse line section of $C$ supplies a triple $P_0^0,P_1^0,P_2^0$, with full $S_3$ action independent of the line field, and an everywhere locally soluble companion plane cubic, as in trace-elliptic §1. Write indices modulo three. The permutation action is $j\mapsto\epsilon(g)j+c(g)$, where $\epsilon$ is the sign. Write $O$ for a geometric flex of $C$, $\xi(g)=gO-O\in J[3]$.

The surface of ordered collinear triples $(P_0,P_1,P_2)$ is the fibre of their sum map to $\operatorname{Pic}^3(C)$ over $H_C$. Twist the index set by the given permutation action, so that the marked triple is a rational point. Subtraction of this triple makes the surface the abelian variety
$$
 B=\ker\big(\textstyle\sum:J^3\to J\big)
$$
with the twisted permutation of factors. Denote its collision curves by $\Delta_i$ where the other two points agree. In geometric coordinates $x_j=P_j-O$ with $\sum x_j=0$ these are the three elliptic copies of $J$ with slope the permutations of $(-2,1,1)$. All their intersections are at the nine common flexes, transversely with three distinct tangent directions. Blow those points up to get $A$, writing $Z$ for the sum of exceptional curves and $R_i$ for the strict transforms.

On the open of distinct triples, identify the marked binary cubic and the moving one via the unique projective map carrying their three labeled points to each other. A linear representative of this map gives a scalar ratio of the two forms, defined modulo cubes. Its reciprocal is the Kummer class $\alpha$ for the companion scaling, up to a fixed factor and choice of orientation. Its orders are one modulo three on each $R_i$ and zero elsewhere. Indeed at a generic simple collision the projective map can be represented by a matrix limiting to rank one and whose determinant vanishes to order one. The discriminant of the moving form vanishes to order two in the ordered root parameter. The discriminant of a binary cubic has determinant weight six and scalar weight four. Thus the scalar has order $(2+6)/4=2$, giving order $-2$ for its reciprocal. On the blowup the three branches give zero total residue at each exceptional curve. The normal triple cover is smooth with these disjoint branch curves, and the marked point lifts at the original twist.

Put $\Theta=\sum_j x_j^*[0]$ as a class; it is independent of the chosen flex because $\sum x_j=0$. It descends over the ground field, since the marked origin rigidifies the line bundle. Its matrix in coordinates $x_0,x_1$ for the product elliptic polarization is
$$
 \begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$
The line bundle class of the cubic root of $\sum R_i$ supplied by the cover is exactly $\Theta-Z$. Indeed the theorem of the cube gives $\sum\Delta_i=3\Theta$ in the geometric Picard group. The involution about $O$ on $C$ is induced by a projective automorphism since it preserves $3[O]$. It preserves the binary scaling class up to a geometric constant, hence preserves its root line bundle on $A$. On the discrepancy of these two roots in $\operatorname{Pic}^0(A)[3]$ that involution acts by negation, which forces equality.

Choose a smooth general slice $D$ in the class $m\Theta-b_0 Z$ through the marked point $p_0$. Here $b_0$ is a fixed positive even integer, $m$ sufficiently large and prime to three. One may take $b_0$ sufficiently large for the bounded jet conditions in the arguments below. The marked linear system is very ample on the additional blowup at $p_0$ after subtracting its exceptional line once. Each block of branch points has size $n=6m-9b_0$, divisible by six. Adjunction gives $g(D)=1+3m^2-9(b_0^2-b_0)/2$. Denote the normalized cyclic pullback by $Y$ and its projection by $\pi:Y\to D$. Use $P,Q,T,U,W$ of prym §§1–3 with this cover. Thus $T=\operatorname{Jac}(D)[3]$, and $0\to T\to W\to U\to0$.

## 2. The fixed symplectic data and an arithmetic lift

Let $M=\ker(\mathbf F_3^3\xrightarrow{\sum}\mathbf F_3)$, with the indicated permutation action. Let $H=\operatorname{diag}(J[3])\subset B[3]=J[3]\otimes M$. Write
$$
 S=B^\vee[3]=J[3]\otimes M^*\ \subset T,\qquad
 S_0=\operatorname{ann}(H)=\epsilon J[3]\subset S.
$$
Here $M^*$ is the linear dual. Injectivity is Lefschetz restriction, and the annihilator uses the Cartier pairing between $B[3]$ and $B^\vee[3]$. The restriction to $S$ of the alternating pairing on $T$ has radical precisely $S_0$. Its matrix on the two coefficient slots is $m$ times the cofactor matrix of the displayed polarization, hence modulo three a nonzero multiple of the all-ones matrix. This can also be seen by wedging with $[D]$ on the geometric product $J^2$: exceptional components make no contribution. The adjoint $T\to B[3]$ is the Albanese projection, with kernel $S^\perp$. It maps $S$ onto $H$, hence $S_0^\perp=S+S^\perp$. Every collision curve has the same image $H$ on mod-three homology. The map $B[3]\to B[3]/H$ is represented by the difference of the first two coordinates, and $B[3]/H\simeq\epsilon J[3]$.

Let $i\in U$ denote the vector with entries $0,1,-1$ on the three blocks in order. The exact equality
$$
 \Delta_1-\Delta_2=3\big(x_2^*[0]-x_1^*[0]\big)
$$
holds as line bundle classes. For example $\Delta_1$ and $\Delta_2$ are pulled back by $2x_0+x_1$ and $x_0-x_1$ respectively, and expanding by the theorem of the cube gives this identity. Write $M_O=x_2^*[0]-x_1^*[0]$. In $W$, a lift of $i$ is
$$
 f_O=\widehat R_1-\widehat R_2-\pi^*(M_O|_D),
$$
where hats mean the reduced ramification divisors on $Y$ over these blocks. Cyclic relabeling leaves this class unchanged, and a transposition negates it. To check the cyclic assertion, the change of the integral lift is a multiple of three on one block minus the total branch vector up to sign. Its line bundle change is the same combination using the individual curve and the root $\Theta-Z$ computed in §1. For instance the new integral lift $R_2-R_0$ differs by $3R_2-\sum R_i$, and $x_0^*[0]-x_2^*[0]-M_O=\Delta_2-\Theta$.

Changing $O$ to $O+h$ changes $M_O$ by $(x_2-x_1)^*h$, corresponding to $(-1,-2)h=(-1,1)h$ on three-torsion. Use this identification for $S_0$ in $T$. Consequently $F=S_0+\mathbf F_3 f_O\subset W$ is Galois-stable, with matrices
$$
 g:\ (j,r)\longmapsto
  \epsilon(g)\big(j,\; g r-j\,\xi(g)\big),
 \qquad j\in\mathbf F_3,\quad r\in J[3].
$$
In particular the lift of the block vector has a genuine arithmetic discrepancy, even though it is fixed geometrically over the slice family.

## 3. A canonical marked class in this module

There is a natural $F$-torsor of 27 points
$$
        (j,Q),\qquad 3Q=P_{j+1}^0-P_{j+2}^0,\qquad
             g(j,Q)=(gj,\epsilon(g)\,gQ).
$$
To identify the affine action, choose $Q_j$ with those triples so that
$$
 Q_{j+1}=Q_j+P_{j+2}^0-O.
$$
This is consistent since $\sum P_i^0\sim3O$. In coordinates $(j,Q-Q_j)$ the linear action is precisely that of $F$ in §2, and the cocycle is
$$
 x(g)=(c(g),\epsilon(g)\,gQ_0-Q_{c(g)}).
$$
For the linear action on the first basis vector, the difference of the second-axis shifts between $j+1$ and $j$ is $-\epsilon(g)\xi(g)$. This follows from the recurrence, using its reverse when $g$ reflects the indices.

This torsor has full translation image for a general Hilbert specialization of the marked line independently of any fixed line and cyclotomic data. Indeed over an algebraic closure the ordered triples form an open of $J^2$, and $P_1-P_2$ is a primitive surjective linear combination of the coordinates, with connected kernel. Its pullback of multiplication by three is thus connected. The ordering cover also has full $S_3$ by transitivity on ordered triples. These finite-cover conditions can be imposed simultaneously on a general line with weak approximation. When using the pencil construction to avoid reduction to flex tangents in trace-elliptic §1, choose the pencil general enough that these connected covers remain connected: inverse images of general lines under the finite normalizations of the projective dual plane are irreducible by Bertini, since the maps have surface image. The same conditions are open and independent of the finitely many local neighborhoods.

### The marked Albanese projection

At a good prime let $g$ be Frobenius fixing one label $j$. Write $p\in R_j$ for a point of that block. Under projection to $B[3]/H$, the Kummer class of $[p-p_0]$ is obtained from the single difference
$$
 - (P_{j+1}^0-P_{j+2}^0)
$$
because the two moving coordinates coincide there. The difference map is understood with its $\epsilon$ sign: the transposition of the two other labels reverses it. In particular for $\epsilon(g)=-1$ the vanishing of $x$ on this Frobenius is equivalent to vanishing of this projected Kummer class, since there is only one fixed label. This works also for a Frobenius orbit of points on the same block of degree prime to three, normalized to degree one by its inverse modulo three. The assertion concerns only the projection. The other components of $T$ still need their separate monodromy prescriptions.

For an ordinary degree-zero sum of branch points the geometric variation lies in $H$. Modulo $H$, the three block differences at a split labeling are measured by $\xi$ alone. In the map $P_1-P_2$ the three moving values are respectively zero and $\pm(3P-H_C)$ for the repeated point $P$ on the two other collisions. A third of $3P-H_C$ is $P-O$, with discrepancy $-\xi$. These elementary identities explain why the arithmetic discrepancy in §2 cannot be removed independently from the marked-point calculation.

### Agreement with the marked trace lattice

Use now the full independent rotation hypotheses, points $f_{i\ell},D_i$, lattice $N$ and cocycle $x_{\rm tr}$ of trace-elliptic §§2–3. The module $F$ with its marked class is isomorphic to $(N[\lambda],x_{\rm tr})$ with its marked class. The proof also identifies why the geometric cubic data do not give a free, independent second cocycle on $S_0$.

Let $H_0$ be the kernel of all the line, cyclotomic and sign data, without yet killing the additive coordinate $c$. Both modules are constant there and both marked classes restrict to homomorphisms. On $H_1=H_0\cap\ker c$ the character $x$ is the ordinary Kummer class of $P_1^0-P_2^0$ from §3. The two coordinates of $x_{\rm tr}$ on this subgroup are given, up to basis change, by
$$
 \partial_\lambda(f_{01}-f_{00}),\qquad
 \partial_\lambda(f_{00}-f_{10}).
$$
Indeed over this subgroup all twists and signs have been split. Write a lift in $N$ of the three marked coordinates as $(D_0,D_1,D_2,W)$ with $\lambda W=\sum D_i$. A lattice basis is given by $D_0,D_1,W$. The discrepancy on $\lambda$-division is therefore measured by their Kummer coordinates. The first two agree on $H_1$ by (2) of trace-elliptic. The first equals the displayed first coordinate since $1-\rho$ is an associate of $\lambda$. Also
$$
 \sum D_i=3D_0-\lambda(f_{10}-f_{00}),\qquad
 W=-\lambda D_0-f_{10}+f_{00}
$$
by (1) and $\lambda^2=-3$. There can be an ambiguity by a constant point of $E[\lambda]$ in the expression for $W$. It does not change the resulting character on $H_1$, as follows. The extra Kummer character of such a point is invariant under conjugation by a lift of a pure transposition of the marked binary triple fixing the line and cyclotomic data. Indeed that action on $E[\lambda]$ is by $-1$, and the same $-1$ on the Kummer coefficients cancels it. In contrast the coordinate of the actual marked cocycle in $N[\lambda]$ is negated by this conjugation by the sign action. The coordinate calculated using $f_{00}-f_{10}$ is also negated, since the line difference is unchanged by the transposition up to the common change of origin which cancels, and the target isogeny kernel has sign $\epsilon$. The ambiguity, being simultaneously invariant and negated, therefore vanishes. We used no assumption that the full companion three-torsion is split on $H_1$.

Let $Q_A,Q_B$ be the flexes of $C$ over which the surface lines $A,B$ project to flex tangents. On the field splitting the marked roots and the lines, the Kummer class of the difference of their normalized intersection points is the pairing of $\partial_3(P_1^0-P_2^0)$ with $Q_A-Q_B$ for the Weil pairing, up to a fixed unit. In fact the quotient of the two tangent functions at the marked companion flexes has divisor three times their difference, which generates the first isogeny kernel. Evaluating this quotient on the difference of the two companion points computes their isogeny descent. By the determinant identity on the marked projective line, this value is
$$
 \frac{T_{Q_A}(P_1^0)T_{Q_B}(P_2^0)}
      {T_{Q_A}(P_2^0)T_{Q_B}(P_1^0)} ,
$$
or its reciprocal, where $T_Q$ is the tangent form of $C$ at $Q$. This computes precisely the three-descent pairing on the original plane cubic, since the divisor of $T_{Q_A}/T_{Q_B}$ is $3(Q_A-Q_B)$. Equivalently this follows from the definition of the Weil pairing by functions of divisor $3D$ and Weil reciprocity. In the Fermat model of $C$ the first two flexes $Q_{01},Q_{00}$ lie on the same coordinate axis and their difference generates the three-point subgroup of differences on that axis. The third $Q_{10}$ lies on another axis. Hence the two differences span $J[3]$.

It follows that the two homomorphisms on $H_1$ have the same kernel. The same holds on $H_0$, since vanishing for either implies $c=0$: this is the top quotient of the canonical module, and on the trace side follows from (2). The full image assertion for $x$ after Hilbert specialization now gives an isomorphism by $x(h)\mapsto x_{\rm tr}(h)$ for $h\in H_0$. It is equivariant by conjugation. The two cohomology classes agree globally after this identification, since any difference is inflated from the linear data, where the independent central sign acting by negation gives zero first cohomology.

## 4. Geometric relative movement on individual pairs

Work over an algebraic closure fixing the marked triple. Put $L=\mathbf F_3[\Omega]$ where $\Omega$ is the whole branch set, retaining the marked point as degree compensation. The relative homology sequence
$$
 0\longrightarrow T\longrightarrow H_1(D,\Omega\cup\{p_0\};\mathbf F_3)
 \longrightarrow L\longrightarrow0
$$
is understood using complex comparison and the indicated degree compensation. Write $G_{\rm lin}$ for the geometric monodromy on $T$. The ordinary transvection argument in vertex-slice §9 gives the pointwise stabilizer of $S$ in the symplectic group. In detail the vanishing cycles span $S^\perp$ with radical $S_0$; choose a symplectic complement to $S_0$ in $S$ and work on its orthogonal complement in $T$, where the remaining fixed space is isotropic. The same connected graph and generation argument applies there. Independently the geometric permutation group is the product of the three internal symmetric groups, by separating arbitrary bounded jets and ordinary branch tangencies as in that note.

The relative translation kernel contains all maps
$$
 \ell\longmapsto(\ell_p-\ell_q)\, w,\qquad
 p,q\text{ in one block},\quad w\in S_0^\perp.
$$
The image of any translation on such a difference lies in $S_0^\perp$, since its Albanese projection lies in $H$ by motion on a single collision elliptic. In this section there is no claim about independent movements of the three block sums.

Here is a proof. For a transposition of $p,q$ from an ordinary tangency the linear action on $T$ is trivial. It has order two on relative homology: in a small disk containing the two points the half-twist has square a boundary twist acting trivially on relative homology, as the boundary is separating. Choose a splitting of the relative module making the half-twist a pure transposition, by averaging. Commuting it with a loop fixing $p,q$ individually and allowing arbitrary other permutations produces a translation supported on this pair. Its value up to sign is the original loop's relative displacement on $p-q$. In particular the pair-supported translation space maps onto $H$ in $B[3]$. To see this surjectivity, the incidence variety over ordered distinct $p,q$ on a fixed collision curve is an open part of a projective bundle by the jet conditions. Loops moving one point around the collision curve with the other fixed thus lift to loops after avoiding the discriminant and joining endpoints in the connected open fibres. Their homology images from that curve fill $H$.

These pair-supported values form a $G_{\rm lin}$-stable subspace of $S_0^\perp$, since the permutation data are independent. If any value is outside $S$, choose a transvection in $S^\perp$ pairing nontrivially with it. The resulting difference and its translates span $S^\perp$ by the full group, and the preceding surjectivity then gives $S+S^\perp=S_0^\perp$.

Suppose instead every such value belongs to $S$. The same commutator shows that the relative displacement on $p-q$ modulo $S$ is zero on **every** loop fixing the ordered pair, in the splitting made pure for the transposition. Equivalently the torsor of third roots of the divisor class $p-q$ modulo translation by $S$ has an invariant point. This follows directly as well by taking a third of the Abel–Jacobi integral of a relative chain. Restrict to the subfamily of curves through two fixed general points $p,q$ on the collision curve as well as $p_0$, ignoring the remaining branch marking. On the open of smooth curves the chosen invariant point modulo $S$ persists since the removed further bad loci have real codimension at least two. Fix one actual root above it. Its discrepancy is now $S$-valued.

For an ordinary nodal meridian in this linear subsystem, the discrepancy is a multiple of the vanishing cycle by Picard–Lefschetz on relative chains, since the vanishing loop avoids all three marked points. The cycle lies outside $S$ because all ordinary vanishing cycles are conjugate and they span $S^\perp$, a space not contained in $S$. Here the conclusion applies to this subsystem too: after blowing up the two points the marked system is still very ample for $m$ sufficiently large, and the ordinary tangent incidence is irreducible with generic member integral and simply nodal away from all marked points. One can first take $b_0$ large for any bounded jet conditions at the nine exceptional curves. At the imposed points the restrictions on their new exceptional lines are complete of degree one. Thus these meridians normally generate and all have zero discrepancy. The actual third root is invariant.

On the generic curve this invariant root is a genuine line bundle, by the rational marked section. Extend a divisor representing it to the projective universal incidence on the surface blown up at $p_0,p,q$. As in vertex-pro3, all vertical prime divisors are pullbacks in codimension one because the fibres there are integral, including at the generic discriminant point. This incidence is a projective bundle over the blown-up surface. Hence $E_p-E_q$ on that surface would be divisible by three, where $E_p,E_q$ are the last two exceptional curves. Intersection with $E_p$ excludes this. This proves the assertion.

## 5. What remains

The fixed summand cannot be treated as four freely variable coordinates. Its rank-two radical is paired with the same flex cocycle that occurs in the lift of $i$, and the marked base point imposes another projection constraint. The pair movements above are useful for constructing local switches, but do not by themselves handle the fixed subquotient or the old local conditions. No unconditional inference of rational solubility is made here.

## 6. Supplement on the block sums and neutral Frobenius elements

The translations on the three block sums $e_i\in L$ themselves agree: every difference is divisible by three on $A$ by §2 and all degrees agree. Their Albanese projections are zero geometrically. Indeed on one fixed collision elliptic the sum of intersections with $D$ is the class of the restriction of a fixed line bundle, independent of $D$. Hence the common translation lies in $S^\perp$. In fact its possible values fill $S^\perp$.

To verify this last assertion let $S_{\rm nd}$ be a symplectic complement to $S_0$ in $S$, and split
$$
 T=S_{\rm nd}\perp(S_0\oplus W_m\oplus S_0^*)
$$
with $W_m$ symplectic and $S_0^*$ an isotropic dual, working geometrically. The pointwise stabilizer $G_{\rm lin}$ of $S$ projects onto $\operatorname{Sp}(W_m)$. Its unipotent kernel has abelianization $S_0\otimes W_m$: in the usual upper triangular symplectic matrices the first shears are arbitrary, and their commutators fill the central symmetric maps $S_0^*\to S_0$ since the characteristic is odd. If the common translation subspace is not $S^\perp$ then it lies in $S_0$ by the same transvections as in §4.

The third-root torsor of $R_i|_D-np_0$ modulo $S$ then has action factoring through the direct product of $G_{\rm lin}$ and the internal permutations. The permutation contribution is zero by the abelianization of the symmetric groups. The geometric constancy of its Albanese projection gives a representative cocycle with values in $S^\perp/S_0=W_m$ (choose a constant division of the projected point). On the unipotent radical such a cocycle is a homomorphism $S_0\otimes W_m\to W_m$ equivariant under $\operatorname{Sp}(W_m)$. It is contraction with a vector of $S_0^*$, by absolute simplicity. Subtracting the coboundary of that vector in $T/S$ kills it. The remaining cocycle in $W_m$ factors through the symplectic group and is a coboundary by the central $-1$. Thus a root is invariant modulo $S$. As in §4, every nodal meridian has displacement a multiple of a moving vanishing cycle, hence zero if in $S$. The actual root descends. The projective incidence now forces divisibility by three of $R_i-nE_{p_0}$ on the blown-up surface. But $R_i$ meets each of the original nine exceptional lines once. This contradiction proves the assertion.

Combining with §4, the translation group contains arbitrary assignments of values in $S_0^\perp$ to the individual letters subject to the requirement that their sums on each block equal one common vector of $S^\perp$. Indeed start with a translation with that common sum and correct each block by pair-supported translations.

For example take $\chi=+1$, $\epsilon=-1$ and the identity on the ambient flex and line data. Then $S_0$ has no fixed vector, $S/S_0$ is a fixed symplectic plane, and one can take an additional fixed symplectic plane in $W_m$ with $-1$ on its complement. This gives $t=t'=4$ in prym §3. Choose six cycles on the branch letters, four over the fixed block of sizes $1,1,1,n-3$ and two exchanged-block cycles of sizes $2,2(n-1)$. The fixed first letter splits both the degree map and the constant quotient, giving $u=u'=4$. The common block-sum value may be taken in the moving fixed plane and nonzero. To justify this, its initial Albanese projection is zero: on each collision the restriction of the symmetric slice class is $n[O]$ with $O$ any flex, since the nine flexes sum to zero relative to $O$. The displacement of the sum relative to the marked origin is divisible by three compatibly with this Frobenius, using $n/3$ and the fixed flex. Pair movements then give arbitrary projected assignments on the remaining fixed directions with that sum fixed. In detail the six orbit sums form the invariants in $L$. Their block-sum subspace has dimension two, generated by the fixed block and the sum of the two exchanged blocks. After the constant quotient one block sum remains. Pair-supported translations on orbit sums span the annihilator of these two constraints, since one may put each desired displacement on a single letter in its orbit with cancellation within the blocks. This also supplies a free assignment on the degree-one direction, so the marked displacement at a fixed letter can be killed. The connecting map on $U^F$ can thus have full rank four. This is a neutral local prescription $r=r'=t=t'=u=u'=4$ for all four individual isogenies of prym §3, if the stated Frobenius data can be imposed simultaneously with the other arithmetic demands.
