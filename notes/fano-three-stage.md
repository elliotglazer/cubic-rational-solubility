# Three-stage variation over the rational endomorphism algebra

Draft for checking, 22 December 2026. This is a continuation of [fano-order-adaptive](fano-order-adaptive.md) (OA), using the same FO, FM, FA and FW abbreviations. It gives an alternative to the separate-factor lattice argument when the rational representation is proper. The point is that one need not choose self-dual neighbours with split actions. One can make a **late variation of the packet square** with the earlier cross terms held fixed. The freedom remaining after imposing linearly many scalar equations on quadratically many parameters suffices. The Schur form on the old coordinates is then programmable over the actual rational algebra, up to fixed powers of three.

This note is conditional on the simultaneous long marked lift and regular-packet input in §1, and on the rank input in §§8–9. It does not establish either input. In particular just one odd parity, aggregated over all factors, would not justify a conclusion for a proper algebra.

## 1. Input, rational coordinates and the criterion

Assume the usual nontrivial quadratic sign. Write $T$ for the sign-positive Tate lattice of the Fano calculation, $e$ for its alternating Weil pairing, $\lambda^2=-3$, $\bar\lambda=-\lambda$, and $\mathcal O=\mathbf Z_3[\lambda]$. The other sign is $T\chi$. Set
$$
 B=\operatorname{End}_{G_k,\mathcal O}(T)\otimes\mathbf Q_3,\qquad
 A=\operatorname{End}_{B}(T_{\mathbf Q_3}).
$$
Here and below the second endomorphisms are only required to be $\mathbf Q_3$-linear. Thus $A$ includes the semilinear part. The action of the order $D$ of FO on the positive lattice spans $A$ over $\mathbf Q_3$. Indeed adjoining the CM scalar to the Galois algebra preserves semisimplicity: a stable subspace has a Galois complement by semisimplicity, and the equivariant projection can be averaged under deck conjugation. The double centralizer calculation applies. This rational algebra acts faithfully since a linear and a conjugate-linear operator over the ramified quadratic scalar extension cannot be equal unless they are zero. Both algebras are stable under the adjoint for $e$. On $D$ this is $\varepsilon\circ\dagger$ of FO. These algebras do not change under scalar twists.

Use the fixed-row matrix of FM. Pass to **rational positive coordinates** by multiplying a column of negative sign by $\lambda$, leaving the positive ones unchanged. Write $D_a=\operatorname{diag}(\lambda^{a_i})$, $a_i=0,1$ respectively. The resulting form
$$
                 D_a^\dagger C D_a/\lambda
$$
is alternating over $\mathbf Q_3$ whenever $C$ is Hermitian and satisfies the sign rule of FM. A kernel computation in one set of coordinates is a kernel computation in the other, up to the single layer in $D_a$. For a complete packet with both signs the positive coordinate space is $T$ over $\mathbf Z_3$, by taking a fixed $\mathcal O$-basis and the same basis multiplied by $\lambda$. This is precisely evaluation of the one regular cochain on the positive lattice, since
$$
                    \lambda d_- v=d_+(\lambda v).
$$
In these coordinates the actual packet square from OA §3 is the alternating form $e(v,Ww)$ with $W^*=W$ over the order. We use a common unit normalization of the invariant. On equal signs this is the coefficient-of-$\lambda$ form of the Hermitian calculation. Multiplying one argument by $\lambda$ gives the opposite-sign calculation. For an even order $b$, $W=\lambda^b V$ with $V$ an ordinary symmetric matrix on packet indices gives $\lambda^b$ times the perfect alternating form $e(v,Vw)$.

Use the following preparation for any fixed, arbitrarily large finite depth, then arbitrarily large even multiplicity $N$.

* There is an actual marked positive lift $X$ through the depth, with residual inflation $\eta$ nonzero modulo torsion and a spanning frame as in fano-stopping §4. Otherwise the already Kummer case is immediate.
* There are $N$ complete packets over the order, with zero target in FO (free higher unramified readings) through the same depth, evaluated to give the corresponding actual lifting columns. The complement in the combined residual Selmers modulo torsion has bounded dimension $c$ independent of depth and multiplicity. OA §1 is the proposed bounded-loss argument for this part.
* Use the inertial packet probes of OA §4: the difference probes read the packet coordinates and are zero for $X$ at first affine order. Use the endpoint and lifting calculations of FM and FA for the actual systems and the order, with an enlarged common residual splitting field.

The stopping criterion is the following. In a successively wider gap in the nonpacket pivot orders after the first stage we obtain a bounded-dimensional positive rational space $H$ with a limiting $B$-module structure and a primitive vector $x$ given by $X$. Suppose in every resulting limit there is a $B$-balanced alternating form on $H$ with radical $U$ containing $Bx$. Here $B$-balanced means $\omega(bv,w)=\omega(v,b^*w)$. Suppose either

1. $U=Bx$ and every element of $B$ is self-adjoint, or
2. on the final twists there are at least $\dim_{\mathbf Q_3} U$ independent Kummers modulo torsion in the combined signs, in rational dimension.

Then the mark is Kummer on a finite twist (using the finite Sha assumption in case 1). In case 2 it suffices that the indicated lower bound hold for all the later switches of the first-stage twist. The limit language is just a way to avoid non-effective constants in saturations: the proof uses arbitrarily high **finite** precision, a subsequence in bounded dimension, and then one sufficiently large finite member. One can specify the desired form directly at any precision where all the splittings have already been controlled.


## 2. Orders, probes, and the first stage

Orders in the proof are $\lambda$-orders. Choose an even $d$ tending to infinity and take $R=10^{c+4}d$. Choose an even $b>10R$ with no nonpacket pivot orders in $[b-2R,2b+2R]$ on the prepared twist. The preparation depth is taken large enough for $c+1$ disjoint such intervals and at least the upper endpoint of the last plus $4R$. Only boundedly many nonpacket pivots can occur. The preparation includes *all* the packet lifts beyond these orders. Up to precision $b+R$ we can neglect the old lower pivots. At a perturbation of order $b$ their elimination costs an error of order at least $2b-(b-2R)$, and their solutions are zero modulo $\lambda^{2R}$ when solving through $b+R$. The same applies to the Hermitian transpose estimates of FM §4 on the high block: the initial lifts have length exceeding $2b$, so all differences of interest there are Hermitian to our precision. The fixed-row matrix may be used throughout.

Denote the initial high nonpacket columns by $H_0$, the packets by $P$. Use the ordinary FM weights. We may and do take all packet probes to be zero at the indicated weights on $H_0$. For weight zero subtract the corresponding linear combinations of the actual packet lifts. For weight one first choose the literally inflated representative and then subtract $\lambda$ times the appropriate opposite-sign packet lifts from the first correction. In both cases use the actual high lifts. These changes are harmless and preserve $X$ by the equal-centre hypothesis. They work also on transported packet probes, since the underlying difference words act trivially on $T$ through the first two layers, are in the residual kernel, and the difference readings therefore transform by the corresponding linear action. Thus the packet-only probes for adjusting $W$ have zero mixed leading term. A weight-zero complement altered in this way is still a complement: the packet probes are the identity there on the packet subspace and zero on inflations plus torsion. A torsion Kummer has constant inertia values on the identity difference words.

Use a single FW family with all relevant arities $2j+1$ for $b\le j\le b+R$. Include all the finite endpoint lists used in the proof before the extraction, allowing independent labels at each arity. One can include all needed lists for all possible gap choices and finite coordinate changes. Use OA §§2–4, including the finite cochain normalizations there. We will ask also for normalizations on the actual columns over a fixed set of distinguishing elements for unrestricted residual cocycles. All earlier cochain outputs through each arity use the degree bounds of FM, so are unchanged upon restricting to that isolated arity through the preceding grade. The total range used is below $2b$. In this range the raw changes to the high square and $W$ are additive in the integer parameters. One may make all choices modulo a sufficiently large common power of three. All constraints on these changes are imposed *in the additive groups before digit extraction*. The top symbols of $W$ on isolated arities use the sharper relative evaluation of OA §4. We only use isolated genuine old lifts in computing them.

For the first collection of labels program the regular square
$$
                         W=\lambda^b V
$$
through $b+R$, where $V$ is a symmetric integral matrix on the packet multiplicities, acting by scalars on $T$. The sign symmetry is correct since $b$ is even. Simultaneously impose that the entire packet block against $X$ stays zero to that precision. Indeed its first adjustable coefficient at arity $2j+1$ is of order $j+1$, and the spanning frame gives arbitrary values on this coefficient in the permitted sign on each packet, by using a frame difference for the first endpoint and a pure packet probe last. The reversed term is zero. The pure packet pairs adjust $W$ at order $j$ without changing those first $X$ values. Thus the successive linear equations on $W$ and this column are onto in the stated orders. The argument is triangular and starts with an arbitrary symmetric $V$. In these equations no bound independent of $N$ on the number of entries is needed.

In addition keep the direct $H_0$ square fixed through $b+R$. This costs bounded index on the possible $V$ since $\dim H_0\le c$, with $b,R$ fixed before $N$. In detail take the additive subgroup of parameters and $V$ satisfying the preceding equations, projecting onto all symmetric matrices to the required precision. The index after the additional conditions is bounded by the order of their target. The reductions modulo three of permissible $V$ thus have bounded codimension. Such a space contains an invertible matrix for large $N$: the forms $(u,v)\mapsto\operatorname{Tr}_{\mathbf F_{3^N}/\mathbf F_3}(a u v)$ give an $N$-space of symmetric matrices with every nonzero member nonsingular. Fix this first collection of parameters with one such $V$.

Write $V_0$ for the perfect alternating matrix on the positive packet coordinates, so the packet square is $\lambda^b V_0$. In the following displays we equally use the graded Hermitian coordinates and their equivalent positive forms, keeping the same letters for couplings. Any change of order due to converting coordinates is at most a fixed few layers and is covered by margins of $d$. On the graded lattice the inverse likewise has order at least $-b$. Write the old packet-by-$H_0$ rectangle as $F_0$, of order at least $b$, with $X$ column zero. Consequently the effective high matrix on $H_0$ still has $X$ in its kernel to the indicated precision. In calculating the effective matrix one subtracts the usual Schur term with inverse $(\lambda^b V_0)^{-1}$. This is an integral elimination because all cross entries have order at least $b$.

Let $p=b+10^{j+1}d$, $0\le j\le c$, and put
$$
               r=p+2d,\qquad m=2(p-b)+r .
$$
Choose $j$ so that the effective matrix on $H_0$ has no pivot in
$$
                         [p-4d,m+4d].
$$
The intervals are disjoint, lie below $b+R$, and there are at most $c$ pivots. Denote the high part by $H$ and the earlier pivots by $L$. The $X$ column can be included literally in $H$ to all used precisions because its entire effective row and column vanish to our working precision. In the original high coordinates adjusted by the packet elimination it still has no packet component to those precisions.

The $H$ basis in the quotient of $H_0$ is chosen by signs with the indicated inflation weights. For this use **the old projection to $H_0$**, not the full column after adding the initial Schur correction in $P$. This is allowed since the next variation will hold the packet square fixed and its cross transmission uses the original $H_0$ columns. Linear combinations of inflated columns may acquire a $\lambda$ times non-inflated first correction under the high basis change. They still have zero packet probe readings at the indicated weights. Joint separation follows from FM §5 on these actual initial lifts, including their specified first corrections. All finite basis changes can be made after extraction by evaluating the already obtained additive matrices on the chosen columns.


## 3. The second collection. Many cross labels with zero Schur cost

With new labels of arities starting at $2p+1$, keep $W$ unchanged through $b+R$. The change in the packet-by-$H_0$ rectangle is $\lambda^p F$, with $F$ integral in graded coordinates. For each weight-one input it has an extra factor $\lambda$. In every packet direction we can prescribe any linear combination of a bounded separating list of readings of FM §5 as its first divided symbol on $H$. Coefficients of this linear combination are common to the two effective signs. We may take a list of length bounded in terms of $c$ by selecting coordinates that suffice to separate both spaces. Indeed use the corresponding endpoint as first endpoint and a packet probe last, and impose zero change on $W$ by the triangular packet-only adjustment. This adjustment has zero leading cross symbol at both weights as explained in §2. All leading data can be read as ordinary linear functions of the new integer parameters reduced modulo three. The permitted parameter group projects onto all these multiplicity coefficients before the next conditions.

On $H_0$ keep the **linear** part of the effective variation zero through $b+R$:
$$
       \Delta H_{\rm direct}
          -(\lambda^p F)^* (\lambda^b V_0)^{-1} F_0
          - F_0^*(\lambda^b V_0)^{-1} (\lambda^p F)=0.              \tag{1}
$$
Here this formula is in graded Hermitian convention, suppressing the corresponding coordinate transformations. This again costs bounded codimension in the leading parameters. In addition require
$$
                (\lambda^p F)^*(\lambda^b V_0)^{-1}(\lambda^p F)=0
                            \pmod{\lambda^{b+R}}                   \tag{2}
$$
on $H_0$, **including** its $L$ part. This is a homogeneous quadratic condition on the finite additive parameter group remaining after the linear conditions. It leaves positive density bounded below independently of $N$. Here is a proof that does not require independence of its coefficients.

Express the finite group as a product of cyclic three-groups of bounded exponent, and use independent ternary digits of the cyclic coordinates. Each scalar output equation modulo $3^a$ can be tested by a polynomial in these digits over $\mathbf F_3$ of degree bounded solely in terms of $a$. Indeed for any integer polynomial $Q$ of degree at most two, the digit of $Q$ in position $j$ is $\binom{Q}{3^j}\bmod3$, including for negative values by the binomial identity in formal series. Substituting the digit variables gives an integer-valued rational polynomial of degree at most $2\cdot3^j$. Its Newton expansion has integral coefficients and total binomial degree at most that bound. On the digit set only factors of individual binomial degrees zero, one and two survive. Reduction gives the asserted degree bound. For a zero test multiply one minus the square of the digit over all needed digits and equations. The resulting indicator is one at zero and has bounded degree. A nonzero polynomial function on a ternary cube of degree $\le D$ has density at least $3^{-D}$ on its support: put it in individual degrees at most two and use induction on a variable of positive leading degree. There are boundedly many scalar equations of bounded exponent in (2), as claimed.

Thus we may still require any event on the leading multiplicity coefficients whose failure probability for uniform, independent coefficients tends to zero as $N$ grows. Conditioning first on the bounded-index subgroup and then on (2) costs only bounded factors. This remains valid for fixed, arbitrarily large $d,b,R$.

Define $U=V_0^{-1}F|_H$ in positive coordinates, with no power $\lambda^{p-b}$ included. The sign transformations give integral entries for $F$ here. To see this, use the effective signs of FM §5. A column in sign $s$ and weight $w$ is divided by an extra factor of three on passing to the **normalized** map $U'$ exactly if $s=-,w=1$. Indeed with $a_+=0,a_-=1$ and effective sign $s'=(-1)^w s$, the exponent $a_s+w-a_{s'}$ is either zero or two. Keep the harmless unit sign from $\lambda^2=-3$. Equivalently write $U'=U L^{-1}$ with $L$ a diagonal matrix of entries $1$ and $-3$. This normalization is used only to read mod-three rank, and is undone in the final positive coordinates.

After ordering effective signs plus then minus at the input and output, the reduction has block shape
$$
               U'\bmod 3 =
                    \begin{pmatrix} U_+&0\\ *&U_- \end{pmatrix}.   \tag{3}
$$
Indeed $b,p$ are both even. At the leading graded order an input of one effective sign pairs with a packet index in the **opposite** sign. After applying the inverse unit coupling and the positive coordinate change this gives the diagonal blocks displayed. A higher same-sign coefficient can also enter the lower left, but the upper right then acquires a factor $\lambda^2$. In a fixed basis of $T$ reducing to a basis of $M$ the diagonal blocks have rows, in copies of the five-space, of the form
$$
                  (U_s)_i = \sum_{j=1}^{l} u_{ij} R_{j,s}.         \tag{4}
$$
Here $R_{j,s}$ are the separating maps, absorbing the fixed invertible identifications, signs, and the minus on weight-one readings. The common invertible change by $V^{-1}$ on the multiplicity indices preserves uniformity of the $u_{ij}$. Each family $R_{j,s}$ has zero common kernel. In particular (3) has full column rank with probability tending to one. The $X$ column, of positive sign and weight one, has zero plus coordinates mod three; its minus coordinates can simultaneously be required to span the five-space, by including the spanning frame in the list. No independence is required of the unlabelled lower-left block.

## 4. The last collection. Linear variation after measuring the crosses

Use new labels of arities starting at $2(r-a)+1$, where $a$ is a fixed even integer large enough for the denominator inclusion below. In particular take $d\gg a$. Write $E=\operatorname{End}_{\mathbf Z_3}(T)$ and let
$$
              \operatorname{pr}:E_{\mathbf Q_3}\longrightarrow A
$$
be the projection orthogonal for the ordinary trace pairing. It exists since the trace pairing on the semisimple rational algebra in a faithful representation is nondegenerate, and it commutes with $*$. It is applied blockwise to matrices on packets. Choose $a$ so $\lambda^a\operatorname{pr}(E)\subset D$. The same $a$ works for arbitrary multiplicity. For the last labels impose
$$
              \Delta W=\lambda^r \operatorname{pr}(Z),
                     \qquad Z^*=Z,\quad Z\in\operatorname{Mat}_N(E)
                                                                    \tag{5}
$$
through $b+R$. Before the other conditions every such $Z$ is possible by triangular programming. The shift by $a$ is made in the arity, not by assuming that the order is saturated.

Require to the same working precision:

* no change in the direct nonpacket square or in the entire packet-by-$H_0$ rectangle;
* the change of the packet square kills $(\lambda^b V_0)^{-1}F_0$.

The last condition uses the **first** collection's rectangle only. These are linear conditions with target of logarithmic size at most $C N$, where $C$ may depend on the fixed precision and $c$, not on $N$. The reductions of allowed $Z$ therefore have codimension at most $C N$ in the full self-adjoint matrix space. Most importantly, this subspace can be fixed **before** choosing the second collection. In (5) one may similarly work with the projection from all alternating forms via multiplication by the perfect $e$.

The only effective change through order $m+d$ in positive coordinates is
$$
                -\lambda^m U^t e\operatorname{pr}(Z)U              \tag{6}
$$
on $H$, and the same calculation on $H_0$ before restriction. The sign can be absorbed into $Z$. In fact the first derivative of the inverse gives the term with the matching powers $\lambda^{2(p-b)+r}$. In positive coordinates the inverse of the alternating matrix is skew, accounting for the displayed sign. The exact inverse identity shows that both occurrences of $F_0$ disappear by the last linear condition. The term quadratic in (5) has extra order at least $r-b-2a$, which is more than $d$ even allowing for coordinate changes. Equation (2) has already killed the quadratic from the second collection alone. The order of the change on $H_0$ is at least $m-a-O(1)$, so eliminating $L$ gives an error of order at least $2(m-a-O(1))-(p-4d)>m+d$. Prior eliminations and all additive estimates take place well within $b+R$. These computations use genuine simultaneous outputs, not a claim that the third family may be applied on a new twist whose packet lifts survived through $r$.


## 5. Compression despite the linear restrictions

Here is the elementary probability assertion used for (6). Identify $eZ$ with an arbitrary alternating matrix on the $N$ copies of $T$, and let $\mathscr L$ be any fixed subspace of these matrices modulo three of codimension $\le C N$. With probability tending to one in (4),
$$
                     K\longmapsto (U')^t K U',
                 \qquad K\in\mathscr L                              \tag{7}
$$
is onto all alternating matrices on the bounded input. The lower left block of (3) can be completely arbitrary and depend on all parameters.

To prove this, fix a nonzero alternating dual matrix $Y$. If its plus-plus block is nonzero, use only the plus-plus output block of $U'Y(U')^t$. If that block of $Y$ vanishes but the mixed block is nonzero, use the plus-minus output block instead. If only the minus-minus block is nonzero use that output block. In all three cases the selected block is $U_s Y_{st} U_t^t$, independent of the unknown block in (3). There is a pair of scalar component coordinates in the five-spaces for which
$$
       M_{ab}=\big(R_{a,s} Y_{st} R_{b,t}^t\big)_{ij}
$$
is a nonzero matrix on the reading labels by joint separation. Use the indicated first component on the first half of the packet copies and second component on the other half. Take alternating tests supported only between those two coordinate lists. Intersecting with $\mathscr L$ imposes at most $C N$ linear conditions on the resulting $(N/2)$-square matrices $D'$. Orthogonality to $Y$ on that intersection is the simultaneous vanishing of the bilinear expressions with matrices $D'\otimes M$ on the independent ternary variables in the two halves. Its probability is
$$
             \mathop{\rm avg}_{D'}3^{-\operatorname{rank}(D')
                                            \operatorname{rank}(M)},
$$
by finite character orthogonality. This tends to zero: for instance matrices of rank at most $N/8$ are products of two rectangular matrices and number at most $3^{N^2/8+O(N)}$, compared with at least $3^{N^2/4-CN}$ in the intersection. There are boundedly many $Y$. This proves (7), including after the conditioning in §3. It is valid for **every** subsequent choice of the previously undetermined lower-left block, because the tested coordinates never use it.

We record the rational version. Suppose the input has a $B$-action, $U$ is exactly $B$-linear, and (7) holds. Let $\Omega$ be the space of $B$-balanced alternating forms on this input, and $\Omega'$ the dual balanced alternating tensors, in coordinates
$$
              bY=Y(b^*)^t\qquad(b\in B).
$$
The two spaces are perfectly paired over $\mathbf Q_3$ by trace. One verification is to project the ordinary alternating tensors to the balanced tensors by the symmetric trace separability idempotent of $B$. Over a splitting field on a matrix block this idempotent is $\sum E_{ij}\otimes E_{ji}/n$, with $n$ the block size, and one sums over blocks. It is symmetric, invariant under the simultaneous involution, and descends. Apply the involution on the second factor for the $B$-balanced projection. The two projections on forms and on tensors are transpose to each other and preserve alternation. This proves the claim also for permuted simple factors.

Let $\Lambda'$ be the lattice of such $Y$ with $L Y L^t$ integral, where $U'=UL^{-1}$ is the normalization of §3. The map
$$
             Z\longmapsto U^t e\operatorname{pr}(Z) U              \tag{8}
$$
on the allowable lattice attains every member of $\Omega$ integral on $\Lambda'$ under trace, to any fixed working precision. Indeed $UYU^t e$ commutes with $B$ for $Y\in\Omega'$, by $B$-linearity and the tensor relation. Consequently
$$
 \operatorname{Tr}\big(\operatorname{pr}(Z) UY U^t e\big)
      =\operatorname{Tr}\big(Z UY U^t e\big)
      =\operatorname{Tr}\big(eZ U'(L Y L^t)(U')^t\big).             \tag{9}
$$
For $Y\in\Lambda'$ this is integral. A primitive $Y$ in this lattice has $L Y L^t$ nonzero modulo three: otherwise division by three is still allowed. By (7) the last expression can be nonzero modulo three for every such primitive dual vector. Thus (8) surjects onto the dual lattice by Nakayama. More explicitly, take integral lifts of an admissible basis modulo three, with associated parameters obeying the original finite constraints. Their integral span still obeys those constraints with parameters taken modulo the working exponent. This is all that is needed to invoke the lattice statement. The appearance of $\operatorname{pr}(E)$ rather than $A\cap E$ is useful here: the normalized dual matrix may be tested by a full integral matrix, without assuming trace saturation at three.


## 6. Why the algebra acts on the bounded high space

We give details since the choice of a late variation is of little use if the actual class columns are not compatible with the rational algebra. Work with any fixed integral order $B_{\rm int}\subset B$ acting on $T$, stable by adjoint and containing the identity. Integral equivariant Tate maps in this order act on both CM systems and preserve global and local Kummer conditions, by the integral Tate theorem and functoriality. They still do so after scalar twisting. Only a fixed $\mathbf Z_3$-basis and its finite multiplication table need be considered.

On the original $P\oplus H_0$ columns there is an action of $B_{\rm int}$ to precision at least $b$. To see this, apply the operators to the actual original lifts through $2b$, and express the resulting solutions modulo torsion by the original coordinates. Earlier pivots of orders $\le b-2R$ force their own coordinates to vanish through $b+2R$. Thus the action on the high basis is well defined through $b$, respects products, and is integral. This argument can also be made over $K$ and then resolved into signs by the idempotents of the quadratic group; the action commutes with the semilinear descent, and the $\mathcal O$-scalars carry their usual signs. In positive coordinates it is integral up to the fixed one-layer basis change. The packet action is exactly the action on the arguments of the regular columns. In particular the packet submodule is stable, though an arbitrarily chosen old complement need not be stable.

On an **isolated** set of labels of arities at least $2q+1$, with $q=b$ or $p$, the continued original high columns are true solutions through $q$. Their action identities just described persist through at least $2R$. In fact include the finite cochain normalization of OA §2 at the distinguishing elements in the word output, for a basis of all the high columns and torsion representatives. A coboundary used in an initial identity may be continued by the same element of the coefficient module, using the new action. Include its values at these elements also. Through $2R$ the values retain the initial identities, since their support degree is below $2b+1$. The difference of two continued representatives in such an action identity has first possible nonzero coefficient an unrestricted residual cocycle satisfying the fresh graphs and vanishing at the distinguishing elements. This is impossible by OA §2. This proves the statement for the isolated variations and, to the same low precision, for their combination. If torsion representatives are needed, take compatible divisions of the fixed first-kernel rational torsion; the scalar references exclude higher rational torsion. These representatives have the same degree bound from the action formula, or one can use the exact torsion columns in FM.

Consequently the high forms in those isolated variations are $B_{\rm int}$-balanced to precision $q+2R-O(1)$, taking $R$ a little smaller in this assertion if necessary. Here one uses $q+2R<2b$. In detail, on columns solving through $q$ the two expressions in FM (2) agree. Replacing a column by another whose difference from it is zero through $2R$ costs at least $q+2R$ in the expression with the opposing defect. A prescribed coboundary can also be replaced by an actual coboundary at the full precision, which contributes zero using the other expression, as does an exact torsion column. The same reasoning applies to the local lifts since both agree with the global representative through $q$. Moving an operator between slots now uses ordinary adjunction, transporting the local choices by that operator; these transported choices still satisfy the Kummer condition. The true Hermitian and fixed-row expressions agree in this range, by FM §4. Subtraction of the initial high form gives the same assertion for the variation itself. In particular it applies to the **entire second collection in isolation**, even though in the actual combined calculation the earlier packets already have nonzero obstructions at $b$.

For the first collection, division by the packet pivot of order $b$ therefore gives the following facts to precision $R$.

1. The graph of the Schur elimination on the old quotient by $P$ is stable, up to this precision. Indeed it is characterized by orthogonality to the stable packet space, and the divided packet block is invertible. The effective form is balanced (before division at its actual orders).
2. The $H$ part of this graph is stable to precision at least $2d$. To see this apply an operator to the graph lift of a high coordinate. Its form row still vanishes through $m+4d$ by the previous estimates, so its component in the earlier $L$ pivots is divisible at least by $\lambda^{m+4d-(p-4d)}$. The old lower pivots already omitted are negligible by §2. In particular the action on $H$ respects composition to growing precision, and agrees with the actual action on the middle range of the first switched Selmer group.
3. On the quotient of the original high space by $P$, the second variation's cross map is well defined since its packet square is zero. The isolated calculation with $q=p$ proves the $B_{\rm int}$-linearity of $U$ to precision tending to infinity after division by $\lambda^p$. Here the perfect packet form $V_0$ is balanced and $p$ is even. Restriction to $H$ uses item 2. One need not divide by any final high pivot.

Take a sequence $d\to\infty$ if necessary. Pass to a subsequence with fixed dimensions, signs, weights and marked coordinate in the bounded space $H$, and with the integral action matrices convergent there. Their limit is an exact $\mathbf Q_3$-algebra action of $B$ in positive coordinates, with its graded integral realization obtained by undoing the sign scaling. The vector $x$ is the fixed coordinate of $X$. The maps $U$ have increasing targets but can now be replaced by exactly $B$-linear maps $U^\circ$ differing to precision tending to infinity, uniformly on all coordinates. Indeed use the trace separability element $\sum a_i\otimes b_i$ of $B$ to set
$$
                    U^\circ=\sum_i a_i U b_i .
$$
Its denominators are bounded independently of the number of packets and it fixes intertwining maps. Approximate intertwining gives the assertion. The normalization in (3) changes at most two layers, and (7) is unaffected. There is no need for a quantitative rate of convergence: any subsequent fixed accuracy can be used by taking a sufficiently late member. Equation (9) applies to $U^\circ$. Its replacement by $U$ in (6) is harmless to any such fixed accuracy, accounting also for the fixed denominator in $\operatorname{pr}$.

In particular $Bx$ is a regular copy of $B$. Indeed $U^\circ x$ consists of vectors in $\lambda T$ whose quotients by $\lambda$ span $T$ over $\mathcal O$: their reductions span $M$ by (3)–(4) in the effective minus sign. All elements of $B$ act $\mathcal O$-linearly on the rational lattice. Thus an element annihilating $x$ vanishes on $T$.


## 7. From rational forms to actual stopping

Use the form in the criterion, multiplying by a fixed power of three if necessary to make it integral on $\Lambda'$. Choose the last parameters by (8)–(9) so that the divided form in (6) is this form to any desired **fixed** accuracy. The high first-stage matrix has order at least $m+4d$. The effective matrix therefore has, after division by $\lambda^m$ and the sign transformation, this prescribed form to the fixed accuracy, which can tend slowly to infinity along the selected subsequence. All nonradical elementary divisors of the fixed form are bounded. Choose a fixed precision margin $h$ larger than their orders, the sign-coordinate costs, and at least ten further layers. Use output precision $m+h+3$ or higher. Then:

* The marked coordinate itself gives a solution through $m+h+2$. Its original packet correction from the first stage is zero; its new correction is of order at least $p-b$. Corrections through earlier pivots have order tending to infinity by the gap. Its first two layers agree with the continued initial ones.
* Every solution through $m+h$, modulo actual torsion, has high coordinates within any prescribed fixed accuracy of the radical in the positive rational coordinates, after passing from a negative solution to a positive one by multiplication by $\lambda$. Increase $h$ in advance for the prescribed accuracy. Its packet coordinates are the initial graph coordinates to growing precision, since the changes to that graph have orders at least $p-b$ and $r-b-a$. In the $L$ and earlier low coordinates all further corrections are zero to growing precision.

These statements also follow directly by lifting to the graded Hermitian lattice. The sign transformations cost at most one power in either argument. Inverting a pivot of order $j$ in the error direction costs only that order, and all discarded pivots have orders separated from the final target by a growing margin. The actual solutions in this calculation are solutions of the full FM equations. Torsion columns can be retained with zero coefficients when building a solution: the rows dual to genuine torsion vanish in the true Hermitian form. On restoring earlier and packet coordinates the fixed-row calculation agrees with that form to the indicated accuracy. More explicitly the prior lowering corrections from the original small pivots are negligible, and on the initial high columns the fixed-row discrepancy is of order at least $2b$. Alternatively the unit-pivot-removed equations are equivalent to their full Hermitian form by an invertible row transformation. The small-pivot correction applied to a row error of size $b+j$ in a column of pivot order $j$ costs at most $b$ additional precision in the product, giving $2b$. Thus no deleted row is needed for an asserted lift without restoration.

In case 2 the long residual image modulo torsion has dimension at most $\dim U$. Indeed take the $\mathbf Q_3(\mu_3)$-span of $D_a U$ in graded coordinates. Its dimension is $\dim U$. Saturate its integral lattice before reducing: by elementary divisors the asserted proximity already puts every residual solution in the reduction of this lattice. On the negative sign divide back the one layer used above, taking that loss into account. The two signs give complementary eigenspaces after reduction. The ordinary global Kummers modulo torsion inject in these high images, with the combined rational dimension as in the criterion. Thus all the high residual images are Kummer, including $\eta$.

In case 1 write a high tester in sign $s$, $a_s=0,1$ for $+,-$. In positive coordinates it is close to $Qx$ with $Q\in B$, after the sign scaling by $\lambda^{a_s}$. Set
$$
                       \Pi=\lambda^{1-a_s}Q .
$$
This operator is integral on the original $T$. In fact the positive packet map $U^\circ$ applied to the scaled tester is integral in $\lambda^{a_s}T^N$, since $U$ is integral as a graded map before the sign change. For the negative sign, the original column in the several graded basis coordinates is multiplied by $\lambda$ before this identification. Approximation does not affect the divisibility. Thus $Q U^\circ x$ has the same divisibility. The quotients by $\lambda$ of the components of $U^\circ x$ span $T$ by §6, proving the integrality claim.

In particular denominators of $Q$ as an operator are bounded by a single layer; in any fixed order basis of $B$ this costs only a fixed further amount. The congruence on high coordinates therefore implies, modulo torsion Kummers,
$$
                 \lambda y=\Pi X_2
                         \quad\text{through two layers}.          \tag{10}
$$
For clarity, apply the action comparison of §6 to a common fixed denominator times $Q$, then use the graded integral action of $\Pi$ itself on the **old** high cochains. Multiplication by $\lambda$ changes the sign. The action of $\Pi$ is integral, commutes with the appropriate signed Galois actions and can be included directly in the comparison: take finite bases of the integral lattices of the homogeneous operators of both signs. Their action matrices agree to growing precision with the corresponding rational linear combinations, after the fixed denominator loss. This last assertion follows by multiplying the cochain identities by the common denominator and comparing the free high coordinates, where division loses only the fixed precision. On recovery of the actual classes any omitted torsion terms are global Kummers. The first-stage graph is stable and the later graph changes vanish through two layers. The low-precision normalizations in §6 apply to the combined family, proving (10) on the final twist. The stopping proof needs (10) in the Weil–Châtelet group, so global Kummer terms do not matter.

As every $Q$ is self-adjoint in case 1, $\Pi$ has adjoint sign $(-1)^{1-a_s}$. This is exactly the sign required in fano-stopping §4: a negative tester is used at an even extension order, and a positive tester at an odd one. That criterion, with the marked lift through $m+h+2$ and all high testers through $m+h$, proves $\eta$ Kummer using finite Sha.


## 8. A rank and parity test for commutative self-adjoint fields

Assume $B=\prod_i B_i$ with finite field extensions of $\mathbf Q_3$ and identity adjoint. Let $h_i=\dim_{B_i} H_i$ in the limiting module of §6. If every $h_i$ is odd, criterion 1 holds: $Bx$ takes one dimension in each factor and the trace of a nondegenerate alternating $B_i$-form on the quotient gives the required balanced form. Here is a way to detect the parity **without** requiring the integral order to be maximal or its factor lattices self-dual.

Use the actual twist after the first collection alone. Write $A_0$ for the sign variety whose $3^n$-torsion is the positive system at length $2n$, and $G=\Sha(A_0/k)[3^\infty]$. With $T=\chi T_3J$ this is $J^\chi$. Put $n=p/2$. The ordinary $3$-primary strings in $G$ have no lengths in a window of radius $d$ about $n$, for sufficiently large $d$. Indeed the full first-stage FM pivots omit $[p-4d,m+4d]$. Through the corresponding levels the non-torsion matrix computes the Selmers modulo the actual torsion Kummers. To justify injectivity here, if a combination is a coboundary modulo a torsion Kummer, absorb that torsion Kummer in the true torsion columns. Its residual non-torsion coefficients vanish by the residual basis property. Dividing a coboundary that starts in order one by $\lambda$ gives a coboundary plus at most a torsion Kummer, by lifting its residual invariant. Iterate; the non-torsion coefficients vanish in every layer. Surjectivity is the triangular argument of FM §2. It follows by counting modulo $3^j$ near $j=n$ that the lengths of these positive Selmers modulo torsion vary linearly with slope $\dim_{\mathbf Q_3}H$ there. Indeed short pivots contribute their fixed lengths, and a free graded column contributes $j$ on passing to the positive coordinates, of either sign. In the Kummer exact sequence the same length is
$$
             j\operatorname{rank} A_0(k)
                       +\operatorname{length}_{\mathbf Z_3} G[3^j].
$$
A constant slope forces the claimed gap in $G$.

For $t$ tending to infinity sufficiently slowly, $t<d/4$, take
$$
      S=\operatorname{im}\big(\operatorname{Sel}_{3^n}(A_0)
                          \to\operatorname{Sel}_{3^t}(A_0)\big)
                          \big/\text{torsion Kummers}.
$$
By the gap, $S$ is the free high coordinate module over $\mathbf Z_3/3^t$, of rank $\dim H$, with the action of $B_{\rm int}$ given by §6, since all short coordinates disappear on projection. It fits into the exact sequence
$$
       0\longrightarrow F/3^t
         \longrightarrow S
         \longrightarrow 3^{n-t}G[3^n]\longrightarrow0,            \tag{11}
$$
where $F$ is the completed free Mordell–Weil group. Use $O=B_{\rm int}$ and $\widetilde O=\prod_i O_{B_i}$, and take $u$ fixed with $3^u\widetilde O\subset O$. Write $e_i$ for the rational idempotents.

For a finite $O$-module $M$ the natural maps
$$
              M\longrightarrow\widetilde O\otimes_O M
                 \longrightarrow M,\qquad
             y\mapsto 1\otimes y,\quad a\otimes y\mapsto(3^u a)y
$$
have both composites $3^u$. They commute with the maps defining the last term of (11). The middle module $\widetilde G=\widetilde O\otimes_O G$ has an alternating pairing obtained by pullback under the second map. It is $\widetilde O$-balanced: on pure tensors it evaluates the original pairing of $x$ with $(3^{2u}ab)y$, since the original pairing is balanced by the integral action. Its radical is killed by $3^{2u}$. In fact a radical element $\sum a_j\otimes x_j$ pairs to zero with all $1\otimes y$, whence $\sum(3^{2u}a_j)x_j=0$ by perfectness of the original Cassels–Tate pairing. This implies the assertion in the tensor product.

After quotient by the radical, the elementary divisors of each $O_{B_i}$-part occur in equal pairs. To see this represent the perfect balanced alternating pairing as an $O_{B_i}$-valued linking pairing with values $B_i/O_{B_i}$ by trace and a generator of the codifferent. It is alternating since the original pairing of $b x$ with $x$ is zero for all $b$ by self-adjointness and odd residue characteristic. Split off a longest generator and a dual generator pairing to the same order, then take the orthogonal complement. The passage to this quotient and the comparisons with $G$ shift **ordinary** lengths by bounded amounts only. Here is a useful elementary justification: if maps of finite three-groups have composites $3^v$, then for sorted ordinary elementary lengths padded by zeros their differences are at most $v$. Indeed the image $3^v G$ is a subquotient of the other group, and a subquotient has no larger sorted elementary lengths, by subgroup duality and the generator counts of powers for quotients. Apply in both directions. A quotient by a subgroup killed by $3^v$ also admits the reverse map by $3^v$. Thus for large $d$ the corresponding gaps still contain a window of unbounded width about $n$. A cyclic $O_{B_i}$-summand of uniformizer length $a$ has ordinary lengths differing by at most one, by writing $a=e_i' j+r$, $0\le r<e_i'$ with $e_i'$ the ramification degree. Consequently its ordinary lengths are all on the same side of this gap. The number of long ordinary strings of $e_i\widetilde G$ equals
$$
                          [B_i:\mathbf Q_3]\, 2s_i                 \tag{12}
$$
for some integer $s_i$; quotienting by the bounded radical does not change that count.

For precision we verify the comparison by factors. On $S$ the image of $3^u e_i$ has length $t[B_i:\mathbf Q_3] h_i+O(1)$. Use the limiting action matrices of §6, taking $t$ slowly enough for agreement to precision $t$; the fixed rational projection has exactly the asserted rank. On $F/3^t$ the corresponding length is $t[B_i:\mathbf Q_3] r_i+O(1)$ with $r_i=\dim_{B_i} e_i F_{\mathbf Q_3}$. The error is uniform despite changing twists since $(3^u e_i)F$ lies between $3^u$ times the saturated image lattice and that lattice. The lengths of these operator images in (11) are additive up to bounded error: the discrepancy in the kernel term is killed by $3^u$ since $(3^u e_i)^2=3^u(3^u e_i)$, and its number of generators is bounded by $\dim H$. In the last term the two maps above compare this operator image with $e_i 3^{n-t}\widetilde G[3^n]$ up to bounded error. Indeed the operator maps to $3^u e_i$ on the other module, and both composites are bounded powers of three. The number of generators on both sides is bounded by (11) and the ordinary string comparison at the gap. By (12) that latter image has length $t[B_i:\mathbf Q_3]\,2s_i$. Hence
$$
                              h_i = r_i + 2s_i                     \tag{13}
$$
for sufficiently large members, dividing by $t$ and using integrality. The rational rank $r_i$ may equally be read on the opposite sign via the isogeny $\lambda$. This proves the parity comparison.

For example when $B=\mathbf Q_3^q$ and the factors come from actual abelian factors, odd rank parity on each of the $q$ factors of the first-stage twist is enough. If a factor has even parity and two independent actual points on **every** later twist, one may instead put it in case 2 with a two-dimensional radical there, taking one dimension on each odd factor which retains odd parity. This does require those independent points or another rank lower bound. A single nonzero Kummer in an even-parity factor on every final twist also suffices when even rank parity is known there.

## 9. Limits of this argument

The three-stage compression does not by itself force the right parities. It accepts any proper algebra satisfying the criterion in §1, and an adjoint acting nontrivially is permitted in case 2. In the self-adjoint case a missing odd parity is a substantive additional condition: one cannot use the odd total if an even-dimensional factor of $H$ must carry a specified vector. Neither the packet interpolation hypotheses nor the parity requirements have been verified here for all possible line groups. Cases with trivial cyclotomic sign would need a different reduction of the positive coordinates.


