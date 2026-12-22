# The mixed (3,9) H3 case over the full two-sign group

Proof draft, 22 December. Retain the permutation of the two axes even at the final Chebotarev step. This is crucial. The method below does not use a parity choice or a high-precision packet. The aim is
\[
     \mathrm{Sel}(M\chi)=0,\qquad
     \eta\text{ lifts to length two}.
\]
The lift then has Weil--Châtelet image in $\Sha(J^\chi)[3]$. **This alone does not show $\eta$ is Kummer.** The opposite vanishing gives an injection $\lambda:\Sha(J^\chi)\to\Sha(J)$ at three with image $3\Sha(J)$ by duality, not vanishing of the opposite three-torsion. A further stopping argument is required.

## 1. Group and conventions

Use $T=\chi T_3 J$ and $M=T/\lambda=J[\lambda]$, as in basejoint and affineswitch. The residual symmetric form $\langle,\rangle$ is $G$-invariant; $M'=M\chi$ is the Tate dual. The scalar twisting convention is $\sigma_3=1+\lambda\bmod\lambda^2$, $\sigma_3^{b(g)}R(g)$ for a Kummer character $b$ in $\chi$. The signs $\chi$ (cyclotomic), $\sigma$ (axis permutation) are independent. Use $L/k$ splitting the lines and both signs, $G$ its group. Keep both signs by taking the disjoint quadratic base change in basejoint:main. The line cocycle $x=\eta$ is inflated from $G$.

Here are the exact group facts needed. On $M=U^*\oplus\mathbf F_3\oplus U$, $\dim U=2$, use the orthogonal flag $U\subset U^\perp$ and form $2h(u)+t^2$ up to scale. The Sylow $H_3$ acts by
\[
   (h,t,u)\longmapsto
            (h,t+h(a),u-ta-\tfrac12h(a)a+Ah),
\]
where $a\in U$, $A:U^*\to U$ skew, with all 27 choices. There is a sign involution $s$ above $(\chi,\sigma)=(-,+)$ acting by $(-,+,-)$ on these three coordinates. An involution $r$ above $(+,-)$ acts on $U$ with determinant $-1$, permuting two distinct projective lines. The upper of $x$ on $H_3$ is a nonsingular skew map $Ja$. The reductions of the three pure axes span the three distinct directions $w_1,w_2,w_3$ of the mixed (3,9) calculation, where $w_1$ is fixed projectively and $r$ swaps the other two directions. The dual pairing labels of the upper are proportional to $\psi,\psi+\alpha,\psi-\alpha$. For verification one can use h3-mixed-terminal §1. In particular $s$ negates both upper labels, and $r$ has order two, so its determinant on $U$ is $-1$. The middle character at $s$ is positive by conjugation on $a$; choose the orthogonal splitting equivariantly for the two-group. These hypotheses hold after the disjoint base change. Extra kernel of order prime to three splitting the finite data makes no difference.

Consequences:

* $H^1(G,M')=0$. Indeed on $H_3$ the upper of any cocycle is a skew map on $a$, by taking the cyclic norm at each element. Subtract a multiple of $x$ to kill it. The middle, a scalar homomorphism, can be removed by an upper coboundary. The remaining lower is a linear map on $a$ modulo the scalar map from the middle coboundary. For $M$ all these spaces are fixed by $s$ and for $M'$ they have opposite sign. Also $H^1(G,M)$ is spanned by $x$ and the surviving linear combinations of $w_iw_i^\dagger x$. Indeed the three symmetric squares span all symmetric maps, and $J^{-1}$ is skew. The surviving combinations are realized by actual self-adjoint endomorphisms commuting with the twist, summing the two products on the exchanged axes with equal coefficients. This uses primitive unit-normalized Tate generators of the three elliptic curves and their adjoints, not division by the polarization degrees. The group statement also gives that *every* inflated class is Selmer whenever $x$ is.
* $\operatorname{Hom}_G(M,M')=0$. The centralizer of the positive Sylow consists of scalars and the lower maps $U^*\to U$. Indeed preserve the fixed flag and commute with the first subdiagonals. They force a common scalar on all three grades and the two possible first-subdiagonal corrections have to satisfy $v h(a)=-b(h)a$ for all $h,a$, hence vanish. All these operators commute with $s$.
* If $P\in\operatorname{End}_G(M)$ and $P^\dagger x$ is a coboundary, then $P=0$. The scalar is zero by projection to $U^*$, then $P^\dagger J$ is scalar by the lower cohomology computation. The resulting possible nonzero skew map $U^*\to U$ is excluded by $\det(r|U)=-1$. This is where passing to the field splitting the axes would lose the proof.

## 2. Killing the opposite residual Selmer

Start with any twist where $x$ is Selmer, supplied by basejoint:main. Write $A=\mathrm{Sel}(M)$, $B=\mathrm{Sel}(M')$. All twisting sites in this step have Frobenius $s$ on $L$, so the localization of $x$ is zero in cohomology there. Old twists stay locally identified. At a new such prime the old conditions are unramified of dimensions $1,4$, and after any nonzero scalar ramification they are transverse to the old ones of dimensions $4,1$ respectively. Indeed inertia on the twisted three-primary torsion fixes just the first kernel and the Kummer formula on those points has injective inertia reading. In $M$ that reading is the full minus space of $s$, i.e. the upper plus the lower.

For a set of $n$ such primes let $a,b$ denote the ranks of the two old localizations. If $a=n$ then new $B$ equals the old kernel of localization, and new $A$ has inertia image of dimension $4n-b$ in $(U^*\oplus U)^n$. The first assertion follows by reciprocity against old $A$, the second by reciprocity against old $B$ and Poitou--Tate: the full relaxed inertia image is exactly the annihilator of $B$, and the $A$ freedom solves all the prescribed unramified readings. If $a=b=0$ this latter argument does **not** give the full inertia image for new $A$. Use the dimension lower bound $4n-b-(n-a)$ in general by imposing the missing equations. Also new $B$ has dimension at most $\dim B-b+n-a$.

Here is a way to start with a large reserve avoiding that loss on individual top directions. Insert $N$ primes with all old readings zero and trivial values on the old additive ray space $H^1(\Gamma_{k,S},\mathbf F_3)$. Choose the simultaneous scalar with residue one at all these primes, zero locally on $S$, unramified elsewhere, by Poitou--Tate. The new top inertia image in $(U^*)^N$ has dimension at least $N$. The span of all top cocycle readings on $\Gamma_L$ therefore has dimension at least $N$ in the sense that the space of maps $e_y^{\rm up}:\Gamma_L\to U^*$ as $y$ varies has this dimension. For each eigenline of $r$ on $U^*$ we will need many independent maps in that projection as well. We give the strengthening below rather than assume the missing equations were general.

At a cutting step with $B\ne0$ choose **two** primes. For a selected nonzero $z\in B$ the restriction to $\Gamma_L$ is nonzero by Section 1. Its image is $H_3$-stable and meets the bottom nontrivially. Thus we can take $F_1$ with image $s$ having nonzero $z$ localization by varying a lift by $\Gamma_L$ (the bottom of $M'$ is $s$-fixed). Choose $F_2$ to cancel its additive ray readings, for instance by using inverse. The readings of $A$ on the pair must be independent. Each can be changed, preserving the additive ray conditions, by commutators $[g,h]$ with $g$ over the Sylow and $h\in\Gamma_L$. The middle readings of these commutators are exactly evaluations $e_y^{\rm up}(h)(a)$, and span the space dual to the top maps on $\Gamma_L$. The first choice can be made nonzero without losing the $z$ test: in the affine parameter space of commutator changes the two forbidden proper affine subspaces cannot cover. Then make the second independent. This only requires at least two independent top maps. Use the same scalar criterion as before. Thus $B$ drops by $b\ge1$, and the old $A$ surviving loses at most two dimensions, with new top residues of dimension at least $4-b$ and dimension at least $2-b$ in **each** chosen eigenprojection. They are independent of old unramified top maps.

For clarity the total dimension of the space of top maps in this process never drops by more than $\max(0,b-2)$ at one step. From the initial $N$ plus the original $d=\dim B$ there are at most $N+d$ total units of $b$ to remove, and $b\le8$, so the drop from the initial dimension $N$ is at most $3(N+d)/4$. This ensures all steps can indeed be performed. Once $B=0$, obtain arbitrarily many top maps in both sign projections by individual new negative primes, still with additive readings zero. On any such step one can prescribe the middle functional of the old $A$ to be any specified nonzero linear functional on its top maps, extended by zero on the kernel of the top, by the same commutators. Start from an involution above $s$ on all data, where middle localization is zero. Then $a=1$, $B=0$ persists, old $A$ loses just that functional, and both new independent top inertia coordinates are free.

To make both projected dimensions grow without bound, if both are already large nothing is required. Otherwise let their dimensions be $r_1,r_2$, and the total projected dimension $R$ much larger than either requested threshold by taking $N$ large initially. If $r_1$ is small, $r_2$ is large. Choose the functional to leave the first projected space unchanged, possible since $R>r_1$ by choosing a functional nonzero on its kernel. Thus its dimension rises by one by the new inertia, while the second loses at most one and gains at least one. Continue as necessary.

After this preparation there is an arbitrarily large linear subspace $A_0\subset A$ such that $e_y:\Gamma_L\to M$ is surjective for every nonzero $y\in A_0$. Indeed choose successive vectors independent on both projected top spaces, avoiding the union of two proper subspaces at each step. The image of each nonzero combination projects to both $r$-eigenspaces, hence onto the full top by equivariance. The two unipotent subdiagonals then fill the rest.

## 3. The first old equations

Enlarge $S$ as for affineswitch, including all the preceding support, arranging trivial $S$-class groups modulo three over $k,L$. Keep ordinary unramified conditions at any added good places. Use twelve new split primes indexed by $i$, and take as $m_i$ two copies of each member of an affine basis of $M$. At the new primes we seek a scalar twist $b$ of residue one, and a cocycle lifting $x$ through length two with inertia $-\lambda m_i$. We temporarily leave its unramified reading free at these primes. At $S$ use the original scalar twist up to local cubes and impose the old Kummer conditions.

Let $V$ be the maximal elementary abelian three-quotient unramified outside $S$ of $\Gamma_L$. A reference $F_i\in V$ will be realized as a Frobenius at a chosen place over each split prime. We take $e_y$ on $V$ for $y\in A$. For each such $y$ let
\[
                  d\Theta_y=\langle x\cup y\rangle
\]
over the old $S$-group, with trivial coefficients, choosing representatives and primitives linearly. The cup vanishes at split-sign places by local duality, at nonsplit places by the trivial-coefficient $H^2$, and hence globally by the class-group condition. The restriction $\theta_y$ of $\Theta_y$ to $\Gamma_L$ belongs to $V^*$. For an inflated $y=P_0 x$ take the inflated primitive $-\langle x,P_0x\rangle/2$, using the self-adjoint representative from Section 1.

The first equations on the references are
\[
 \begin{split}
 \sum_i z(F_i)&=0  &&(z\in H^1(\Gamma_{k,S},\mathbf F_3)),\\
 \sum_i \left(\theta_y(F_i)+\langle m_i,e_y(F_i)\rangle\right)
                  &=-B_x(y) &&(y\in A).
 \end{split} \tag{1}
\]
Here $B_x$ is the old first lifting obstruction, zero on inflated tests by the alternating Cassels--Tate pairing and self-adjointness. The first equation is exactly the scalar condition. The second is necessary and sufficient for the relaxed lift, by Poitou--Tate with the fresh unramified freedom on $M'$ and its dual. Here is the cochain verification, taking the local invariant on a cup as unramified reading times residue minus residue times unramified reading.

Take a cochain $X_*$ lifting $x$, zero on its splitting subgroup. Write $d_R X_*=\lambda C$ and let old local Kummer lifts be $X_*+\lambda e_v$, so $d e_v=-C$. For $dW_y=\langle C\cup y\rangle$ the obstruction is the sum of the invariants of $W_y+\langle e_v\cup y\rangle$, the usual compact-support computation. On twisting, $C$ changes to $C+b\cup x$, and $W_y$ to $W_y-b\cup\Theta_y$. At an old place with $b=d c_v$ change $e_v$ by $-c_v x$. The combined difference is a coboundary. At a new split prime with $x=0$ literally, the new $e_v$ has residue $-m_i$; the two added terms give exactly the summand in (1). All unramified local conditions outside the specified places are unchanged. Equivalently this is the usual proof of the first obstruction test with prescribed fresh inertia. The formula does not depend on the choice of the primitive because of the scalar equation.

## 4. Solving (1) with surjectivity

The system is consistent. In a relation on its left sides subtract two block entries to give $\langle m_i-m_j,e_y\rangle=0$ on $V$ for all $i,j$. Hence $e_y=0$, the test is inflated, and the right side is zero.

We require in addition
\[
       A\longrightarrow M^{12},\qquad
       t\longmapsto (e_t(F_i))_i \quad\text{surjective}.                 \tag{2}
\]
Take a uniformly random solution of (1). For nonzero $\ell=(\ell_i)\in M^{12}$ the map
\[
            (F_i)\longmapsto\left(t\mapsto
                       \sum_i\langle\ell_i,e_t(F_i)\rangle\right)
\]
is surjective onto $A_0^*$ even on the homogeneous solution space. Otherwise for a nonzero $t\in A_0$, a $y\in A$ and an old additive character $z$ we have identically on $V$, for each $i$,
\[
          \langle \ell_i,e_t\rangle
                         =\theta_y+\langle m_i,e_y\rangle+z .
\]
Taking differences shows $e_y=P e_t$ for a linear operator $P$ on $M$, since the centre differences span. Both restrictions are equivariant and $e_t$ is onto, so $P$ commutes with $G$. Moreover $\theta_y=\langle c,e_t\rangle-z$ for some $c$. Conjugating the primitive gives
\[
    \theta_y(g h g^{-1})-\theta_y(h)=-\langle x(g),g e_y(h)\rangle,
                          \qquad h\in\Gamma_L .
\]
Consequently $P^\dagger x$ is a coboundary. Section 1 forces $P=0$, and then $c=0$ since $M^G=0$. Returning to the equalities forces all $\ell_i=0$. This proves the claimed surjectivity. The probability that any nonzero $\ell$ kills all readings is therefore less than $3^{60-\dim A_0}$, so (2) can be imposed.

Condition (2) has an immediate consequence. On the final twist there is no opposite Selmer class. Indeed an opposite class has zero pairing by reciprocity with every old $t\in A$ at the new primes collectively, and its residues are therefore zero by (2). All old local conditions for residual classes are unchanged, hence it belongs to old $B=0$. This uses no invertibility hypothesis on the new local graphs.

## 5. The fresh local graph constraints

Use the scalar source construction of affineswitch. For the twelve references choose old columns with all translates pairwise orthogonal, using the private-prime enlargement there if needed. The modified references have the same readings on all old data. At the private primes keep unramified local conditions, including on the scalar. The first equation of (1) must still hold on the enlarged additive space to insist that the scalar be *zero* there. This stronger demand is not necessary. Instead, keep the old scalar locally zero at the original $S$ and **unramified** at the private primes. All uses of the first equation of (1) then involve only the original additive tests. The $M'$-correction likewise has ordinary unramified condition at the private primes.

For clarity, this last qualification can be avoided altogether by choosing the old columns without orthogonality, as explained at the end. We detail the version with private primes here. Choose regular corestriction cocycles $B_i$ as in affineswitch: each has residue the standard basis vector at its distinguished prime, zero at the others and old local class given by its column. Map to the affine module
\[
  \mathcal D=\chi\otimes(\mathbf F_3\oplus M),\qquad
     g(a,p)=\chi(g)(a,g p+a x(g)),
\]
sending the identity basis vector to $(1,m_i)$ and extending equivariantly. Denote the sum of these projected cocycles by $(b_*,U_*)$. Choose an old scalar $b_0$, unramified off the enlarged old set, so that $b=b_0+b_*$ has the required old local properties. This is possible exactly by the first equation of (1). The choice depends only on the old columns: apply that equation to obtain one scalar at a provisional realization of the primes, and subtract the source scalar. The same $b_0$ works for every realization, since the old local classes are fixed.

Likewise every relaxed lift has the form
\[
               X=X_0+\lambda(b_* x-U_*),
\]
where $X_0$ is a cocycle through length two for the twist by $b_0$ reducing to $x$, unramified outside the enlarged old set. Indeed $d(b_* x-U_*)=-b_*\cup x$, and the residues cancel on subtraction. It suffices to fix one such $X_0$ from (1). The combined expression has the correct old conditions for every realization: a change of regular representatives at old places by a coboundary with projected primitive $(a,p)$ changes $b_*$ by $d a$ and $b_* x-U_*$ by $-a x-dp$, exactly the scalar transport and a division change there. The cochains $b_0,X_0/\lambda$ restrict to characters on $\Gamma_L$ on the enlarged old set, so their fresh Frobenius readings are fixed before any mutual symbols are varied. The original first-digit matrix $f$ on $\Gamma_L$ is additive too.

Write $X_0(F_i)=\lambda\xi_i$. Use $C_{ij,g}$ for the unprojected symbol, with
\[
                    C_{ji,g^{-1}}=\chi(g)C_{ij,g}.
\]
The local Kummer equation at $i$ is the vanishing of
\[
 R_i=\xi_i+\big(f(F_i)+b_0(F_i)\big)m_i
                  +\sum_{j,g} C_{ij,g}\chi(g)(m_i-g*m_j),
                 \qquad g*m_j=g m_j+x(g).
\]
In fact $X(\tau_i)=-\lambda m_i$ and the graph operator modulo $\lambda$ is $f(F_i)+b(F_i)$, by affineswitch:graph, now retaining the scalar reading. The self readings need not be prescribed. By the finite-colouring argument in affineswitch:duplicate we can first observe a self reading per type modulo scalar identity, then prescribe **all** cross entries. In detail, take arbitrarily many candidates for each type, with the cross readings chosen so every pattern occurs in any positive-density subsets by that lemma. Pass to the most frequent self reading in each pool and then realize the desired cross pattern in these subsets. Scalar self readings at the identity do not affect $R_i$.

Here is the rank calculation. A tuple $(l_i)$ annihilating all cross movements must satisfy
\[
     \langle\chi(g)l_i-g l_j,\ m_i-g*m_j\rangle=0
                              \qquad(i\ne j,\ g\in G).
\]
For $g=1$ the affine spanning property gives $l_i=B m_i+c$ with $B$ skew. Indeed subtract the equations at a base point from those between the other points; on the basis differences this is skewness, and pairing against the basis determines every remaining value. For any $g$ the resulting expression is separately affine-linear in the two centres since the quadratic terms vanish by skewness. By the two copies of every centre it therefore vanishes identically. The mixed coefficient is $\chi(g)B g-g B$, so $B=0$ by Section 1. What remains is precisely $l_i=c$ constant, $c\in(M\chi)^G$.

These last equations hold automatically. For any such $c$ take the global three-Kummer class of the corresponding rational first-kernel torsion point on $J_b^\chi$, using the same full twist as $X$. The reduction of this Kummer class at every new prime has inertia $c$ up to a common sign: on the first nontrivial scalar layer $(R_b(\tau_i)-1)/\lambda=1$. Pair the two global length-two classes by the Weil pairing. At every old place they are Kummer and have zero invariant. At a new prime subtract from $X$ the local Kummer with the same inertia. The difference is unramified, supported in the bottom layer, with reading $\lambda R_i$. Thus global reciprocity gives precisely $\sum_i\langle R_i,c\rangle=0$ for every $c$ in the remaining annihilator. We can therefore kill all the $R_i$ simultaneously.

This yields the genuine two-layer lift on the chosen twist. Section 4 gives opposite Selmer zero on the same twist, and the issue of stopping is as explained in the introduction.

## 6. No private enlargement is actually needed

One can instead use arbitrary old scalar columns $h_i$ giving the required evaluations, without insisting they be pairwise orthogonal. The scalar reciprocity formula for the two cross readings acquires a constant term depending only on the two chosen columns and their translates. Their **changes** still satisfy exactly the displayed signed exchange, and one reading remains freely prescribable by the earlier prime's private inertia. The finite-colouring argument still applies to these translated affine spaces, since we prescribe only cross entries, one orientation per edge, and never require that a self reading have any specified value. All old arguments now use just the original $S$. This variant avoids any condition at a private auxiliary prime.
