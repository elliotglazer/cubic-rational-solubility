# C21. A direct plane lift without the norm-plane prime theorem

This replaces [normic.md](normic.md) and the primary artificial character in [primary.md](primary.md) wherever $J\not\simeq G$. It also removes their use in [secondary.md](secondary.md). The arithmetic inputs here are only (E) for elliptic curves over $\mathbf Q$ and **ordinary Schinzel for pairs of degree-three and degree-nine polynomials** with the usual positivity and no fixed prime divisor of the product. The norm-plane theorem NP is unnecessary. The case $J\simeq G,\ h=\delta$ is treated separately in [plane.md](plane.md) and C30/plane.md.

## The elementary plane

Suppose $h=\delta$ and the H-root class $b_H$ satisfies the primary local conditions on all old choices being used. At every other prime outside the enlarged bad set it satisfies them automatically, by the simple-root test at H and the local table at G and good places. Write $H=p\prod(s-t_i)$, let $L=\mathbf Q(t_0)$, and choose $d\in L^\times$ of norm p. This exists. Over $K=\mathbf Q(\zeta_3,\sqrt\delta)$ the H extension is cyclic, and $b_H$ being local Kummer means $C_{H(s)}(L)$ locally soluble. A point with nonzero trace exists by smooth local density. Hence $H(s)$ and $p=H(s)/N(s-t_0)$ are local norms at the prescribed places. At other places p is an unramified unit norm. Apply the cyclic Hasse norm theorem over K to get an element in KL of norm p to K. Its norm to L has norm $p^{[K:\mathbf Q]}$ to $\mathbf Q$. Use also the rational scalar p of norm $p^3$ and Bézout. The choice of d can be found by enumeration.

In fact if $D\simeq L$, local solubility already suffices without any arithmetic input. Take $d'$ of norm p with nonzero trace, put $s=(3+\operatorname{Tr}(t_0d'))/\operatorname{Tr}d'$, and $u=(s-t_0)d'$. Then $\operatorname{Tr}u=3,\ N_Du=H(s)$. To ensure nonzero trace vary $d'=dz^3/Nz$ with $z\in L^\times$, a dominant map to the norm surface since it is an isogeny on the two-dimensional torus after translation.

Write $d_i$ for the conjugates of d. Use coordinates $Z_i$ of an element of L. The pencil
$$
            \mathcal P_s:\quad
            \sum_i d_i(s-t_i)Z_i^3=3Z_0 Z_1 Z_2                     \tag{15}
$$
is defined over $\mathbf Q$. A point gives
$$
              X_i=d_i(s-t_i)Z_i^3/(Z_0Z_1Z_2),\qquad
              \prod X_i=H(s),\quad \sum X_i=3.
$$
Intrinsically the homogeneous map $X_i=d_i(s-t_i) Z_i^3$ gives a degree-three étale cover of $C_a(L)$ on every smooth member. Indeed it is the quotient by the projective diagonal action $Z_i\mapsto\zeta^i Z_i$, which has no fixed points there. The pullback on Jacobians kills the differences of the three coordinate flexes because $X_i/X_j$ pulls back to a constant times a cube. Thus this pullback is exactly $\phi$ up to the unique identification of its target with the quotient, and the cover on Jacobians is $\nu$. In particular (15) represents a class $\beta$ on $A'$ killed by three, with $\nu\beta$ the image of $b_H$, up to sign. The deck group is $V^*$ with sign $\chi h$, since reindexing by translations changes only a projective scalar, while a reflection inverts the generator.

Twist the ambient plane by any $k\in H^1(\mathbf Q,V^*)$ acting through this diagonal group. The pencil map
$$
              s=\frac{3Z_0Z_1Z_2+\sum_i d_i t_i Z_i^3}
                         {\sum_i d_i Z_i^3}
$$
is invariant and descends. The twisted fibres represent $\beta+k$ with the sign of k chosen accordingly. A rational point on a smooth fibre of any such twist forces $b_H$ to be primary Kummer. The plane itself may initially be a Severi–Brauer surface.

Here are the geometric members. At $s=t_i$ the cubic has one absent cube term. It is geometrically integral, being primitive linear in $Z_i$ with the other two nonzero cube coefficients, and is nodal. At a G-root r put $U_i^3=d_i(r-t_i)$, choosing $\prod U_i=1$. The cubic factors as the three lines
$$
                       \sum_i \zeta^{ji}U_iZ_i=0,\qquad j=0,1,2.
$$
The pencil has no common factor, already by these distinct members. Its only other members are smooth, including the Fermat member at infinity. These assertions follow also by differentiating (15). The two pullbacks of H and G on the plane have degree nine. The first is irreducible by the orbit of the nodal cubics. The second is irreducible if the three lines at a chosen G-root form a transitive orbit over its root field.

Over the sign fields and a fixed G-root, the rotation character of the latter lines is, up to a fixed nonzero factor, $p_r$ of commutator.md, plus the twisting character k. Indeed the phases $e_{\sigma,i}$ for the $U_i$ sum to zero. Every zero-sum triple over $\mathbf F_3$ is affine in i, and its slope is $-\sum i e_{\sigma,i}$. Reindexing the H-roots by translation changes no slope. A diagonal translation contributes its own slope. This proves the formula. If $J\not\simeq G$, the commutator of that note has $p_r\ne0$ and annihilates **all** scalar characters over the sign field, including k. Thus the lines are transitive for every twist. Moreover their rotation can be prescribed independently of any finite collection of scalar characters on elements fixing G and the sign fields, by multiplying by a power of that commutator.

## Realizing the primary plane for $J\not\simeq G$

Assume $w,b_H$ independent. Pass the necessary finite test $\mathcal B(b_H,w)=0$ of primary.md on the chosen old parameters. Include all bad coefficients of (15) and d at the outset, taking good parameter values at any added ordinary primes. Perform the primary and dual cuts of the earlier notes, retaining
$$
                       U=\langle w,b_H\rangle,\qquad
                       U^*\subseteq\langle b_G\rangle
$$
where the latter is zero unless the sign matches. At each prescribed place take a local class $k_v\in H^1(\mathbf Q_v,V^*)$ whose image on $A'$ cancels $\beta_v$. It exists since $b_H$ is primary Kummer. Such a choice is constant on a small ball. At good primes where a good section has been imposed, (15) has good reduction and a point by Lang and Hensel. At a fresh H-prime $\beta$ is locally trivial because the dual condition is full. At a fresh G-prime it need not be trivial, but the local lifting class can simply be included among the $k_v$.

The two sums of $k_v$ against $b_H,w$ vanish. Indeed they compute the old alternating self-pairing and the accepting pairing, up to a common nonzero scalar. For precision, the class of (15) is represented over K by the radical lift of $b_H$ used in primary.md. To see this directly, let $U_i^3=d_i(s-t_i)$, $M=\prod U_i$, and set $Y_i=U_i Z_i$. Then $\sum Y_i^3=3Y_0Y_1Y_2/M$, the homogeneous coordinates of $E_{1-a}$ used in C30/brauer.md §2. Transport of a conjugate by the chosen identification permutes the tuple by the H rotation and multiplies it by the inverse radical phases. Equivalently take the preimage of the origin $[1:-1:0]$ under this identification. The comparison of this point with its conjugates is the ternary lift $b_H R-p_\sigma Q'$ up to sign and a coboundary, by the computation in the next paragraph. Hence the local sums agree with the old test without any assumption of a pre-existing rational specialization.

Here is an alternative verification of that last identification which fixes any coordinate ambiguity. In the coordinates of C30/brauer.md §2 the translated point for a local point $X\in C_a(L)$ is $P=[Y_0:Y_1:Y_2]$ with $Y_i^3=X_i,\ \prod Y_i=M$. Its ternary boundary $F(b_H;X)$ is an actual Kummer cocycle. The difference from the prescribed radical lift $F(b_H;d_i(s-t_i))$ is the weighted phase class of $Z_i^3=X_i/(d_i(s-t_i))$, with $\prod Z_i=1$. The three preimages of X in (15) are precisely such triples modulo a common cube root of unity. Their Galois displacement under the deck group is the slope of the phase triple, namely the same weighted difference up to the fixed sign. Thus its image represents $\beta_v$, which proves the claimed old comparison. This also verifies that at every unprescribed good place the relevant local sums vanish as in primary.md.

As in plane.md §3, choose k with these localizations, unramified outside them except at one large private H-prime splitting H,D and the signs. The two vanished sums are exactly the Poitou–Tate relations after allowing that prime. The new H-test adds a dual generator, leaving U unchanged. There $\beta+k$ is locally trivial by the full dual condition. Elsewhere off the prescribed set and this prime choose any good section. The unramified k is then locally dual Kummer and $\beta$ is trivial. Thus the ambient plane splits by Brauer–Hasse–Noether. New bad primes of its rational coordinates can be prescribed at those good values without altering the groups.

Now eliminate every unwanted dual class by a G-prime **admitting a line of the twisted pencil over its residue field**. For a dual class y outside the span of the possible matching $b_G$, first restrict over the sign fields and choose an element fixing G with nonzero y-reading. This is possible by the same independence argument as in result.md. Adjust the element by the commutator above to make its line rotation at r zero, preserving the y-reading. Chebotarev gives a suitable large prime. The G-test of valuation one there lowers the dual dimension and leaves U unchanged. The plane has a local point for that test, since a rational smooth point of the split triangle away from the finite base lifts at nearby parameters by Hensel. Repeat as necessary. The order of choices matters: the plane twist is fixed before doing these late dual cuts.

If a distinguished dual $b_G$ remains with $J\not\simeq H$, use its commutator detector now. Its H-prime is always accessible on the plane. If $J\simeq H$, take the special treatment below. Otherwise the final two degree-nine prime values are obtained by the line and sign procedure of plane.md §5. Where a negative sign is required, its availability for the first pullback follows from odd degree, and likewise for the second. For $\delta=1$, the last H-prime preserves both primary classes by norm reciprocity for w and an H-root for $b_H$; it adds the dual torsion line. For $\delta=\chi$ the last G-prime adds the primary torsion line. All these statements use the exact same order-one and harmless-sign argument as result.md. The final plane point makes $b_H$ primary Kummer. The dual Sha kernel has even dimension, zero or two, and the primary kernel has dimension at most one. Thus w is Kummer by (E).

When a special dual detector was inserted *before* this plane construction, retain it throughout. The late G-primes can be required to annihilate it. Indeed one may eliminate a generator y while annihilating a prescribed retained subspace by requiring nonzero y on the kernel of that subspace and the G rotation. The only extra relation upon restriction is the matching $b_G$, which is already retained. The commutator still permits the line condition independently.


## The dual coincidence with no need for NP

Suppose $g=\chi\delta$, $J\simeq H$ and $b_G$ survives. Then $\delta=1,\ g=\chi$. Use the notation and the old-place alternative of secondary.md §§1–2, written there as a class $\beta_{\rm old}$ from the lines on $A$. There are three possibilities.

* If that alternative gives a dual detector, keep it. If $b_H$ is active use the primary plane above, since $J\simeq H$ and $h=\delta=1$ then imply $J\not\simeq G$. In the absence of an extra primary line the ordinary cubic-pair procedure already suffices.
* If the selected $\beta_{\rm old}$ is locally trivial and $b_H$ survives independently, the first branch of secondary.md §5 applies directly with the raw binary pair. The controls give $\eta(w)=0,\ \eta(b_H)\ne0$. That branch uses neither an artificial character nor NP.
* It remains that the primary space is only $\langle w\rangle$, while the dual space is $\langle b_G\rangle$. In this case the construction in the following paragraph replaces the second branch of secondary.md §5 altogether.

For the last case use the **line plane of $\beta_{\rm old}$**. This is exactly the geometry of plane.md §1 with H and G interchanged. It is available since $J\simeq H$ and $A$ is split as the quadratic twist has trivial sign. No alternate old test on $\gamma$ is needed. The chosen $\beta_{\rm old}$ is locally trivial off the old set by secondary.md, and at the old parameters by the hypothesis of this branch. Twist this plane by the cyclic class w. It still has all the prescribed local points because w is locally primary Kummer. At an additional unprescribed good prime choose a good section. The plane therefore splits. The action of w is independent of the H rotation since D and H are nonisomorphic, the equal case being solved directly above. It follows from the action on the nine triangle lines that the H pullback is irreducible of degree nine. The G pullback consists of three conjugate geometrically integral nodal cubics, hence is again irreducible of degree nine. Apply the line procedure to these two outputs. The last H-prime preserves w by norm reciprocity and gives the dual torsion line $[a]$; the G-prime is harmless. The rational plane point makes $b_G$ dual Kummer, so the dual Sha kernel is zero and the primary kernel has dimension at most one. This proves the desired consequence without NP.

In all the preceding cases the affine plane descent by w is used only in the last branch where its localizations satisfy the required conditions. No field extension of higher degree is used for the final specialization.
