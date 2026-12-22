# Fixed-precision stopping across an isogeny in the proper-order case

Proof draft, 22 December 2026. Inputs are the parity of the two separate factors (the fourfold and the elliptic curve), the original marked lifting theorem, its simultaneous compatibility with the single regular-order packets, and the matrix/word variation of fano-jet-matrix (FM), fano-jet-words (FW), fano-jet-stop (FS). The argument below addresses a separate issue: ordinary residual stopping does not suffice to transfer a mark through an isogeny whose degree is divisible by three. We will prescribe the stopping equations to an arbitrarily large **fixed** precision, using only a single order $b$ for all packets. The method uses the finite-group character sum at all required grades together.

## 1. A simultaneous integral lattice

Use the coefficient convention of FS. Write $T$ for the starting self-dual lattice of the Fano variety, with CM integers $\mathcal O=\mathbf Z_3[\mu_3]$ and $\lambda^2=-3$, and assume the rational orthogonal decomposition $T_F=W\oplus E$ of fano-grid-algebra. Assume that the rational Galois order on the sign field $K=k(\mu_3)\ne k$ spans $\operatorname{End}_F(W)\oplus F$ and each factor is stable under the full semilinear group. Here $F=\mathbf Q_3(\mu_3)$. These assumptions are unchanged by scalar twisting. The two summands come from abelian factors. We require no assumption that the 3-adic integral order splits, or that the residual representation on a new lattice is constant.

Put $L_i=T\cap i$ for $i=W,E$, with Hermitian dual lattice $L_i^\#$. Orthogonal projection of $T$ to $i$ is exactly $L_i^\#$: a functional on the primitive submodule $L_i$ extends to $T$ and is represented there by self-duality. Hence $T/(L_W\oplus L_E)$ maps isomorphically to either $L_i^\#/L_i$.


Each quotient is therefore cyclic of length $2r$, since on the rank-one factor the norm of a primitive generator is rational over $\mathbf Q_3$. On both factors put
$$
                  T_i=L_i+\lambda^r L_i^\# .
$$
The lattices are stable and self-dual by the cyclic discriminant pairing. They can be realized simultaneously by an isogeny changing the lattice at three only, with a polarization prime to three on each factor: scale the combined target lattice to contain $T$ by $3^{-a}$, take the finite quotient with that new lattice, and use $3^{2a}$ times the original polarization, maximal isotropic on this quotient kernel. The rational projectors are integral at three, so restriction to the connected abelian subvarieties gives the two indicated lattices, with perfect pairings at three. Equivalently use the prime-to-three localized isogeny category. Scalar twists commute with all these rational maps.

There are equivariant maps, shifting sign by $\chi^r$,
$$
 f:T\longrightarrow T_W\oplus T_E,\qquad
 g:T_W\oplus T_E\longrightarrow T,\qquad f=g=\lambda^r
$$
in the rational space. For $g$ this uses $\lambda^r T_i\subset L_i$. Both coordinate maps $f_i$ are nonzero modulo $\lambda$: for $r>0$ this is clear in the cyclic quotient from $\operatorname{pr}_i T=L_i^\#$, and for $r=0$ they are projections onto the summands. These maps preserve the local Kummer conditions at every precision. One may multiply them by prime-to-three denominators to use genuine maps and then invert those factors at the given precision. In particular
$$
                           g f=\lambda^{2r}.
$$


## 2. Input and primitivity

Put $q=2r+1$. The required conclusion is actual Kummer membership of the original mark. If a length-$q$ Selmer lift $X$ on $T$ has $fX$ Kummer on the split lattice at length $q$, the conclusion follows at once: $\lambda^{2r}X$ in the length-$q$ group is Kummer by $g$, and this is the inclusion of the residual mark. The preimage of the Kummer condition under an inclusion of torsion modules is the Kummer condition, since membership is vanishing of the Weil–Châtelet image. This works locally or globally and with all sign shifts.

Set $R=q+4$ and fix an odd $b\ge R+6$ large enough for the saturated action of the regular order in both factors, as below. We use the following input.

* Both $T_i$ have odd combined residual Selmer dimension modulo torsion. Throughout the operations these parities remain unchanged.
* For a common large fixed depth $N$ we have a genuine marked lift $X_N$ on $T$ with first two layers as in the affine construction. In particular one has good scalar inertia elements $\delta_j$ acting by $\sigma$ with residual value zero and
$$
                 X_2(\delta_j)=\lambda c_j,\qquad
             \langle c_j-c_1\rangle=T/\lambda T .               \tag{1}
$$
The affine origin, common unit and common translation are immaterial in (1). For the Fano scalar references one can use all the line centres, since line differences generate by fano-ambient §2.
* There are arbitrarily many copies of order-$b$ packets (FS §1) **on the split lattice**, with simultaneous choices of all pairs of invertible leading inverse couplings on both signs in each factor. Their complement in the direct sum of residual Selmers modulo torsion has dimension bounded by $c$ independent of multiplicity and $N$. We need only $N$ sufficiently large in terms of $c,b,R$. We do not need a packet of any other order.


For clarity on the packet input, one regular order acts simultaneously on $T,T_W,T_E$. Use a splitting field containing the residual fields of all three lattices and of the order. The two factor projections of its linear part span $\operatorname{End}_F(W)\oplus F$ jointly over $F$. A sufficiently high $\lambda$-power of the product of the two integral matrix rings is consequently in that linear order. The same is true upon multiplying with the formal semilinear symbol. As in fano-jet-order §7 the two signs are separated on reduction by the linear and semilinear parts since two is invertible. Thus a single list of off-diagonal blocks on the regular packets can prescribe any direct-product coupling separately in all four places, after division by $\lambda^b$. One takes the transpose-related opposite blocks. There is no divided-action assertion on $T$. All the losses to obtain nonsingular paired blocks can be made common over these finitely many factors and signs by intersection on the multiplicity space, followed by taking a nonsingular complement for its dot product. The bounded-loss and simultaneous marked lift assumptions are the same as FS and fano-jet-interleave with these lists.

Consider $Y_i=f_iX_N$ in a factor. Either its residual is nonzero modulo torsion, or its residual cohomology class is zero. Indeed its actual residual value is zero on every $\delta_j$, and a nonzero torsion Kummer has a nonzero value there, since scalar inertia excludes rational primary torsion above the first kernel and reads the corresponding first-kernel point up to a unit. In the second case subtract a coboundary $\partial a_i$ to kill the residual cocycle and write $Y_i-\partial a_i=\lambda Z_i$ with $Z_i$ of length $N-1$ in the appropriate sign. This is again Selmer by the preimage property. The values of its residual on $\delta_j$, up to a common translation, are the reductions of $f_i c_j$. These are not constant by (1) and §1, so this residual is nonzero modulo torsion.


In fact **(1) is unnecessary**. For later applications where the centres do not span, if the residual of $Y_i$ is a torsion Kummer subtract a compatible torsion lift plus a coboundary, divide by $\lambda$ and repeat, up to $q$ times. The same preimage argument applies each time. Either it becomes nonzero modulo torsion before the last division or the original $Y_i$ is Kummer through $q$ up to a term divisible by $\lambda^q$. In the latter case only continuation of this fact through $q$ is needed, and no terminal prescription on that factor is needed. This also deals with a residual which is zero in cohomology. We state the rest allowing either version.

In the active case obtain a primitive column $Z_i$ of length at least $N-q$. If its residual is an inflation modulo torsion, subtract a compatible torsion lift so that the residual is literally inflated (choosing a representative via a coboundary). We thus have
$$
                f_i X_N=\lambda^{a_i} Z_i+\text{torsion Kummers}
                                 +\text{coboundary},            \tag{2}
$$
where $a_i<q$, the signs are understood, and only the range of precision defined on both sides is used. In the inactive case $a_i=q$ and the first term is absent through length $q$. The torsion Kummers in this display are genuine global ones, possibly with shifts by $\lambda$.


## 3. Choice of the simultaneous gap and of lifts

Take a common odd integer $\ell=2p-b$, $p>b+2R+5$, with no pivot order in
$$
                    [\ell-R,\ell+2R]
$$
in either factor after eliminating the packets. This is possible by the ordinary successive Hermitian elimination of FS §2 since there are at most $c$ remaining pivot coordinates in both factors combined. For example take the first $c+1$ candidates with $p=b+2R+6+(2R+2)j$, $0\le j\le c$. They have disjoint intervals, so it suffices that $N-q$ be larger than the largest upper endpoint by $2R$. All these choices precede the final switches. Work to precision $\ell+R$ for the matrix, with the initial lifts as deep as needed for the gap.

In each active factor denote the order-$b$ packet block by $P$, the other pivots of order below $\ell-R$ by $L_0$, and the remaining high coordinates by $H$. We use congruence coordinates at zero. The high matrix vanishes through $\ell+2R$. The high space is odd-dimensional by parity and even-rank losses at all pivot orders. The columns $Z_i$ can themselves be used for the distinguished high columns up to accuracy $q$ in the following sense. Removing a pivot of order $l<\ell-R$ from a solution through $N-q$ changes it only by $O(\lambda^{N-q-l})$ in these coordinates. One can therefore take the lift in the high space with the same reduction through $q$ and the same first two layers. This works also when dropping actual torsion columns, with any discarded torsion contribution recorded in (2). Use a sign-homogeneous basis among the other high columns and give each weight $w=1$ if chosen from the inflated subspace modulo torsion, $w=0$ on a complement, as in FM §5. Include the distinguished vertex in the corresponding part. The effective signs are $\chi^w s$ as there.


## 4. Preserving the comparison through $q$

Use the switches of FM §§5–7 for all actual coefficient modules simultaneously, with the same old references, scalar changes and fresh sites. The enlarged residual splitting field may be used throughout. Distinct A-level identifications in the following paragraph are made on the common finite family of all potential fresh sites. There is no requirement of equality of cochains at high levels.

All lower outputs of binary degree below $2p+1$ retain their values at zero under FW. In particular $X$ on the original lattice and each distinguished column have an actual continuation through $q$ with the same low equations. Use for $X$ the residual representative $\eta$; because $\eta$ is inflated, its scalar-reference inertias read zero and its residual continuation is literally unchanged. The pivot substitution on the factors differs from that at zero by $O(\lambda^p)$ and cannot affect these levels. Use the actual torsion cochains given at every twist by the same rational first-kernel points. The residual action is fixed. Use the same constant zero-cochain for the coboundary in (2), applying the changed action to it.

To check (2) after switching one may use the normalization of fano-order-adaptive §2. Fix finitely many elements distinguishing the unrestricted **cocycles** on the old residual quotient in either sign of either factor, unramified away from the whole old set (before the terminal switches). Lift them to the common allowed group so that all the regular source cochains at potentially new sites read zero. Indeed the fresh inertia and its conjugates map onto the regular module of that site, and read zero in the old group and in the sources of all other sites; this permits each independent adjustment. Include among the lower outputs evaluation of the low cochains at these fixed elements, retaining their values at zero. This has support strictly below $2p+1$, by the raw cochain bounds in FM. The actual torsion representatives satisfy the same bound: their formula is obtained from the action on a numerator with just one $\lambda$ denominator, so through $q$ it uses degree at most $q+1$.


The difference in (2) after switching is a cocycle with all fresh ordinary local conditions, since $f_i$ is an isogeny-category map and all local Kummer images are functorial. A first nonzero digit would be an unrestricted residual cocycle with the fresh graphs and zero on the distinguishing elements. To see it must vanish, subtract its fresh regular-source terms matching the inertia. What remains is an old cocycle, zero on the same elements and therefore identically zero. The fresh graph equations now have zero old input, so invertibility implies all subtracted terms were zero as well. When passing to the first nonzero digit, use the preimage property of the fresh condition under inclusion of lower torsion. This proves (2) through $q$ as required, including on an inactive factor. The same argument could be used for $X\bmod\lambda$ by adding distinguishing elements for $T$.

## 5. Terminal parameters and direct terms

Use one family of paths as in FM §6, all ending at packet probes for the order-$b$ block, with the $R$ different arities
$$
                        2(p+j)+1,\qquad 0\le j<R.
$$
The first endpoints use one fixed finite list jointly separating both effective-sign spaces of each active factor as in FM §5. One can take at most the total number of old high coordinates on the two factors by choosing successively separating readings. The last probes are independent multiplicity directions on both halves of each repeated packet type, killing reverse terms on all the nonpacket coordinates in **both** factors with their indicated weights. Imposing these boundedly many zero conditions and taking mutually dual complements retains arbitrarily many directions. The probes themselves can be the same in the two factors; separation of the outputs on those factors will come from the independent choices of the two leading inverse coupling matrices.


Use FW through raw grade $\ell+R-1<2p$. The largest arity is below twice the smallest. Parameter changes of the fixed-row matrices $C$ are additive through this grade; by FM §4 this uses agreement of $M$ and $B$ through $p-1$. Impose
$$
                  \Delta C_{L_0+H,L_0+H}=0\bmod\lambda^{\ell+R}          \tag{3}
$$
in both active factors. This costs a subgroup of bounded index in the integer parameters since the size of this output is bounded independently of the multiplicities. We can impose (3) separately on every arity, so their parameter groups remain independent. Equating repeated path parameters to implement the chosen probe combinations is done before this restriction. No earlier output of degree below the smallest arity costs any index.

On $H$ let $D_w=\operatorname{diag}(\lambda^{w_i})$. In a given factor the change from zero takes the form
$$
                   \Delta C_{P,H}=\lambda^p U D_w,\qquad
                       U=\sum_{j=0}^{R-1} U^{(j)} ,
$$
where these are additive functions of the retained parameters, $U^{(j)}$ uses only arity $2(p+j)+1$ and is divisible by $\lambda^j$. This identity is used for $U$ modulo $\lambda^R$, requiring raw grade at most $p+R<\ell+R$. The leading value of $\lambda^{-j}U^{(j)}$ is exactly FM (5) with the reverse term absent, the indicated sign for weight one, and the packet-row sign $\chi^{p+j+1}$ times the effective sign of the input. Indeed on the isolated family these are its first possible changes, and the full raw contributions add after extraction. Thus we need no formula for any of the higher terms in these additive functions.


## 6. Elimination through the larger precision

Write the initial packet block as $\lambda^b A$, with $A$ a skew-Hermitian unit matrix since $b$ is odd. In Schur elimination use the initial inverse: replacing the new inverse by it in the correction costs order at least $3p-2b\ge\ell+R$. The error in transposing the cross entries has order at least $p+b$ on the packet and high blocks by FM §4, producing a Schur error of order at least $2p\ge\ell+R$. No such accuracy on the low transposes is needed. All changes to the $L_0+H$ matrix after (3) have order at least $\ell$. The second elimination against $L_0$ gives error of order at least $2\ell-(\ell-R)=\ell+R$ on $H$. Hence the effective high equation is
$$
         \lambda^\ell D_w^\dagger\, F\,D_w,\qquad
         F=(-1)^{p+1} U^\dagger A^{-1}U \bmod\lambda^R.             \tag{4}
$$
Both eliminations are integral. Solutions through $\ell+R$ have their low coordinates zero modulo $\lambda^R$, and the packet ones zero modulo $\lambda^{p-b}$, hence in particular through $q$. This follows by solving first for the low coordinates after packet elimination and then back-substituting.

The output group for $F$ consists of skew-Hermitian matrices modulo $\lambda^R$ with
$$
                           F_{ij}=s'_i s'_j \bar F_{ij},            \tag{5}
$$
where the effective signs $s'_i$ are interpreted as numbers $\pm1$. This is exact for (4), by parity of the fixed-row matrices, the sign rule for $A^{-1}$, and the two weights. Equivalently the successive graded pieces are arbitrary alternating forms on each effective sign for even grades and arbitrary symmetric cross forms between the two effective signs for odd grades. The chosen digits can be lifted respecting these rules, by taking diagonal entries zero and the corresponding signed transpose.


## 7. Realizing all the high digits at once

Consider the direct product $\mathcal F$ of the output groups (5) in all active factors. We claim that (4) attains every element of $\mathcal F$ simultaneously for sufficiently many packet multiplicities. The integer parameters may be taken modulo a sufficiently high power of three to account for every additive map under consideration, including (3), and then restricted to the indicated subgroups. FW supplies words for those integer residues. We use additive characters of this **finite group**, not a digit-by-digit assumption that higher carries vanish.

Take a nontrivial character $\psi$ of $\mathcal F$. Let $j$ be the largest grade such that $\psi$ is nontrivial on the subgroup divisible by $\lambda^j$ (in its ambient matrix space). It induces a nonzero $\mathbf F_3$-linear functional on that graded piece after a fixed identification of third roots of unity with $\mathbf F_3$. Consider the multiplicative polar
$$
               (u,v)\longmapsto
    \psi\bigl(F(u+v)-F(u)-F(v)\bigr).
$$
This is a bicharacter since $U$ is additive. Restrict $u$ to arity $2p+1$ and $v$ to arity $2(p+j)+1$. For $j=0$ they are two independent arguments in the same parameter group. On these two arguments the product has order at least $j$, so only the leading readings of both can enter. The graded value in each factor is, up to the same nonzero normalization,
$$
                 X^{\rm t}\bar A_0^{-1}Y
                    +(-1)^j Y^{\rm t}\bar A_0^{-1}X ,               \tag{6}
$$
where $\bar A_0$ denotes reduction of $A$ and $X,Y$ are the reductions of $U^{(0)}(u), \lambda^{-j}U^{(j)}(v)$. Indeed the inverse leading matrix is alternating. Equivalently, with $D=X^{\rm t}\bar A_0^{-1}Y$, (6) is $D-(-1)^j D^{\rm t}$.


Before (3), take $u$ supported on one half of a packet pair, $v$ on the corresponding other half. For a given packet sign the possible $D$ entries, viewed as a simultaneous matrix in both factors and signs, are
$$
                         R_a^{\rm t} B R_d ,
$$
where $R_a,R_d$ are the choices of readings and $B$ is the inverse leading coupling up to the fixed perfect form identifications. The two effective input signs agree if $j$ is even and differ if $j$ is odd, by the row-sign rule of §5. Vary the invertible couplings, keeping all but one factor and one sign fixed. Their differences span every matrix on the selected factor and sign, since $I$ and $I+e_{ij}$ are invertible even for $i=j$ over $\mathbf F_3$. This works also on a one-dimensional factor. Thus the span of all these contributions isolates each factor and sign. As the vector readings jointly separate the effective-sign space in that factor, their scalar components span its full dual. Taking all $a,d$ now gives all coordinate products. Applying the transpose operation in (6) spans the claimed alternating or cross forms. One orientation of the cross block is already sufficient for odd $j$.

For the chosen nonzero functional there must therefore be a type and pair of readings giving a nonzero polar entry. Repeating that pair on mutually dual multiplicity directions gives a diagonal submatrix with that same nonzero entry on the diagonal and zero between different pairs. Its size goes to infinity. The bounded-index restrictions in (3) lose at most bounded codimension on reduction modulo three, so the polar still has unbounded rank. This argument works for $j=0$ by using opposite packet halves for the two arguments. It is uniform in the character, since the dimension and precision of $\mathcal F$ are bounded independently of the multiplicities.


Thus the radical of the full bicharacter has index going to infinity. The squared absolute value of the average of $\psi(F)$ is bounded by the reciprocal of this index: expand the square, substitute the difference of the arguments, and apply ordinary character orthogonality in the other argument. Fourier inversion on the bounded group $\mathcal F$ now gives the claim.

## 8. Stopping at the chosen precision

In each active factor let $e$ be the distinguished coordinate. On its effective sign, if the dimension is odd take a constant integral alternating form $F_0$ with kernel $e$, nonsingular on all other directions and on the other sign. If the dimension is even, take kernel $\langle e,u\rangle$ on this sign and kernel $\langle v\rangle$ on the other, with nonsingular complements. In this latter case also choose a symmetric cross form $F_1$ pairing $u,v$ with unit coefficient and zero elsewhere. Use $F_1=0$ in the former case. These forms can all be taken in standard $0,\pm1$ coordinates. Prescribe the whole value of (4) equal to
$$
                              F_0+\lambda F_1\bmod\lambda^R .
$$
This is allowed by §7. The distinguished row and column are exactly zero at this precision, and on the complement the inverse costs at most one $\lambda$.

Any actual high solution through $\ell+R$ satisfies
$$
              D_w^\dagger (F_0+\lambda F_1)D_w y=0\bmod\lambda^R.
$$
Removing the left weighting, inverting the complement, and removing the right weighting cost at most three grades together. Hence every coordinate other than $e$ in $y$ vanishes modulo $\lambda^{R-3}$. The earlier low and packet coordinates are zero through $q$ by §6. The same conclusion holds in the original fixed basis through $q$ after the fixed congruences and the varying unit-pivot substitution, whose coefficients vary only at order at least $p$. This is a statement about actual solutions modulo the discarded torsion.


By parity and finiteness there exists, in each active factor on this **final** twist, an actual global Kummer class nonzero modulo torsion at the residual level. Indeed the ordinary residual images modulo torsion at successive lengths decrease by even ranks on the two signs together, by the alternating and cross forms. Equivalently use the rank parity calculation of fano-prym-parity §1. Apply the preceding bound to a high lift of this Kummer class. Its distinguished coefficient must be a unit. The sign is the distinguished sign, and that same-sign coefficient uses only even powers of $\lambda$, so the unit is invertible already as a scalar at the required precision over $k$. Alternatively restrict to $K$, invert the $\mathcal O$ unit there and descend Kummer membership by restriction and norm of index two.

It follows that the continued distinguished column is itself a global Kummer through $q$. Indeed in the cochain presentation a linear combination of its column with an output-free actual torsion column represents precisely the high solution at those levels, since all other coefficients are zero there. Actual torsion classes are already Kummer, so the unit coefficient suffices. Applying (2) through $q$ on both factors and then §1 gives the original $\eta$ Kummer. No assertion that a residual Kummer on a neighbouring lattice pulls back without loss is used.

### Scope

All terminal steps above use a bounded precision and the indicated joint extraction of FW. The geometric second-point proposal of fano-geometric-companion is unnecessary if the parity choices in fano-prym-parity apply. The geometric mark is needed on the original variety only. In particular this calculation avoids applying the initial quadratic or Brauer comparison to the projected marks.


## 9. More than two simple components

The argument through §8 works verbatim with a fixed finite product $\prod_i\operatorname{End}_F(W_i)$, provided all $W_i$ are nondegenerate and individually Galois stable, all have odd separate parity, and each admits a stable self-dual CM lattice $T_i$ for the indicated Hermitian form. Take one common $r$ large enough in both directions, using the fact that multiplication by $\lambda^r$ changes sign by $\chi^r$. There is no need to take a minimal denominator on each factor, since we can use the repeated division version of §2. The gap counts the sum of all the residual complements and the terminal Gauss sum uses the product of the fixed finite output groups. The independent choices of inverse couplings still isolate a single desired factor in the polar. In particular a single bound $q=2r+1$ works throughout.

One sufficient lattice condition is that the positive group (over the sign field) act by a pro-three group on each space. Indeed start with any stable integral lattice $L$ in a factor, obtained by taking a sufficiently deep scalar multiple of the intersection with $T$. If $L^\#/L\ne0$, then
$$
             (L^\#\cap\lambda^{-1} L)/L
$$
has a nonzero fixed subspace for the positive group, since its image is a finite three-group in characteristic three. The space is stable by the whole group; the fixed subspace therefore admits a line stable by the sign quotient of order two. For a lift $x$ of its generator we have $\mathcal H(x,x)\in\lambda^{-1}\mathcal O\cap\mathbf Q_3=\mathbf Z_3$, and all pairings of $x$ with $L$ are integral. Thus $L+\mathcal O x$ is again stable and integral and the discriminant length drops by two. Iterate. The result is a stable self-dual lattice. This sufficient condition is not needed for the two-component case of §1.

