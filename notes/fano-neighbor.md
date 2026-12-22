# The defect of a stable isotropic subspace after inert switches

Working calculation, 21 December 2026. This supplies a formula and a fixed primary-pairing contribution. It does not assert that the transfer to a height-minimal lattice preserves the Kummer problem. See fano-independent.md and fano-interpolation.md for the underlying setup.

## 1. Normalizing the two-layer representation

Assume the line action is a 3-group $S$ and $\chi$ is independent. Put $O=\mathbf Z_3[\zeta]$, $\lambda=\zeta-\zeta^2$, and normalize the CM lattice as
$$
      T=T_3(J)\otimes\chi,\qquad T/\lambda T=M=J[\lambda].
$$
This convention identifies $m$ in the residue space with $\lambda^{-1}m$ on the actual Tate lattice. The extra sign on $T$ compensates the action on $\lambda^{-1}$. The principal polarization gives a perfect Hermitian form on $T$, modulo a unit. The alternating Tate form is obtained by composing with a generator of the inverse different and the trace. The Hermitian multiplier after accounting for conjugation is $1$ modulo $3$.

Suppose $U\subset M$ is totally isotropic, of dimension $d$, and stable under the line action and all the first digits from the line and sign kernel. Write $L=U^\perp$, $Q=M/L=U^\vee$, $R=M/U$, where the vee on a vector space is the ordinary linear dual. Take integral hyperbolic lifts and write coordinates in order $U,W,U^\vee$ with $W$ a lift of $L/U$. These lifts exist by unimodularity and Hensel lifting at the odd prime. One may use a basis with Gram matrix in $\mathbf Z_3$.

There is a choice with **all** first digits preserving $U$. Indeed $O/(\lambda^2)=\mathbf F_3[\lambda]/(\lambda^2)$, with conjugation negating $\lambda$. Write the semilinear matrices as
$$
           (1+\lambda F_g)\rho(g)\pmod{\lambda^2}.
$$
The $F_g$ are a cocycle for the self-adjoint matrices with action $\chi(g)\operatorname{Ad}(\rho(g))$. Modulo the subspace of self-adjoint matrices preserving $U$, this cocycle inflates from $S\times\langle\chi\rangle$. The central negative involution makes its first cohomology zero. A change of basis by $1+\lambda C$ therefore achieves the assertion. It can be made an exact isometry by lifting $C$ self-adjointly and using the Cayley transform $(1+\lambda C/2)(1-\lambda C/2)^{-1}$.

Set
$$
\begin{array}{ll}
T_0=U+W+\lambda U^\vee, & T_1=\lambda^{-1} U+W+U^\vee,\\
T'=\lambda^{-1}U+W+\lambda U^\vee .
\end{array}
$$
The symbols on the right now refer to the chosen lifted summands. Stability follows from the preceding gauge. The original and neighboring lattices $T,T'$ are selfdual, and $T_0,T_1$ are dual to each other. Thus these lattices, with unchanged prime-to-three parts, give isogenies
$$
     J\xrightarrow{u}D=J/U\xleftarrow{v}J',
    \qquad D^\vee\xrightarrow{\hat u}J,\quad
    D^\vee\xrightarrow{\hat v}J'.
$$
All maps are the identity on the ambient rational Tate space. The neighboring principal polarization is obtained by transporting the original rational polarization. It is integral at all primes and principal by the selfdual lattice condition. Positivity holds by transport. In particular $u\hat u=v\hat v$. The kernel is
$$
 K=(T_1/T_0)\otimes\chi= U\oplus U^\vee\chi .
$$
The summands are the kernels of $\hat v,\hat u$, respectively, and the maps to $\ker u,\ker v$ are the two projections. This split assertion holds without a restriction on $d$. The alternating Cartier pairing of the symmetric isogeny $u\hat u$ is hyperbolic for this decomposition. The summands are isotropic because the two factorizations pass through principally polarized varieties. Their cross pairing is the usual evaluation up to sign.

The new residue $M'=J'[\lambda]$ has middle $W=L/U$ split off and a possibly nontrivial extension of $U\chi$ by $U^\vee\chi$. The extension is measured by the skew block from the **second** digit of the original action on $U$. Indeed in the new basis the old $U$ to $U^\vee$ block is divided by $\lambda^2$, and both blocks from $U$ to $W$ and $W$ to $U^\vee$ are divided by $\lambda$. The latter vanish modulo $\lambda$ by the gauge. Isometry gives skewness after identifying the source and target by the diagonal action. If $d=1$, the extension therefore splits.

## 2. Exact unrestricted defect

Write $A,B$ for the two Selmers on $M,M\chi$, respectively, and use lower case for dimensions. Give $A_Q,A_R$ the projected local conditions from $A$, and $B_U,B_L$ the pulled-back conditions from $B$. The latter two are honest subspaces of $B$ because the central sign gives $H^0((M/U)\chi)=H^0((M/L)\chi)=0$. The former two need **not** be images of global classes of $A$. Put $s_X=\dim X^S$ and $s=s_M$.

Keep the ramified split place of fano-interpolation.md. The torsion Kummers $T_B$ of $B$ have dimension $s$. Their intersections with $B_U,B_L$ have dimensions $s_U,s_L$. Indeed their inertia readings there are the vectors themselves, and conversely the first-digit gauge shows that the Kummer cocycle of any such invariant vector in $U,L$ takes its values there. This follows by using its lift in the constant subring of the dual numbers.

Define
$$
 {\cal D}_U=\dim(B_U/(B_U\cap T_B))+
 \dim(B_L/(B_L\cap T_B))-\dim(B/T_B).
$$
This is the dimension lost by a strategy pairing $U$-valued classes exclusively against classes with nonzero image in $Q\chi$. It must be corrected by any existing pairing within the forbidden block and possibly also by a correction for adjusted evaluations, discussed below.

At a place $w$ write $\ell_X(w)$ for the dimension of the positive local condition on $X$ (projected for $Q,R$, pulled back for $U$), and $s_X(w)$ for its fixed dimension locally. We use ordinary degree-zero invariants, including at infinity. By the Greenberg–Wiles formula with the exact dual conditions,
$$
 {\cal D}_U=a_Q+a_R-a_M-s_Q-s_R-s_U-s_L+2s
      -\sum_w\! \left(\ell_Q+\ell_R-\ell_M
                  -s_Q(w)-s_R(w)+s_M(w)\right).                  \tag{1}
$$
Indeed $a_Q-b_U=s_Q+\sum(\ell_Q-s_Q(w))$ and likewise for $R,L$ and for $M,M$, since the opposite invariant dimensions are zero.

Assume old places, including archimedean and all above three, split on $\chi$. At such a place
$$
 \ell_R=\ell_M-\ell_U+s_R(w)-s_M(w)+s_U(w),\quad
 \ell_Q+\ell_U=s_Q(w)+s_U(w)+d\,d_w
$$
by exactness and local duality. Here $d_w=[k_w:\mathbf Q_3]$ above three, $-2$ at a complex place, and zero otherwise. The old contribution with the negative sign in (1) is therefore
$$
 2\Delta_u,\qquad
     \Delta_u=\sum_{\rm old}\big(\ell_U(w)-s_U(w)\big).
$$
We used $\sum d_w=0$. Unramified good local conditions outside the old set contribute zero. A new inert place with splitting of the line action and scalar ramification contributes zero as well: all three positive local conditions are zero and the fixed dimensions add. A new inert place with line Frobenius $g$ and scalar ramification contributes
$$
                    c_U(g)=\dim Q^g+\dim R^g-\dim M^g.          \tag{2}
$$
For $U=\langle z\rangle$ and a support-one rotation this is one. Such a switch must be counted, even though it kills extra inflations in the positive sign.

## 3. The fixed alternating block

At each place take the local Kummer condition for $u^\chi\hat u^\chi$ in
$$
 H^1(k_w,K\chi)= H^1(k_w,U\chi)\oplus H^1(k_w,Q).
$$
It is maximal isotropic for the *symmetric* hyperbolic pairing from the alternating Cartier pairing and local cup product. Its projections to the two coordinates are the local conditions of $u^\chi,v^\chi$. Its intersections with the coordinates are the conditions of $\hat v^\chi,\hat u^\chi$, respectively. These facts follow immediately by factoring the isogeny in the two orders, or by interpreting a local Kummer condition as the kernel of the map to the Weil–Châtelet group. Thus with $\mathcal L$ denoting these local conditions, the Kummer relation induces an isomorphism
$$
 E_w=\mathcal L_{u^\chi}/\mathcal L_{\hat v^\chi}
     \ \simeq\ F_w=\mathcal L_{v^\chi}/\mathcal L_{\hat u^\chi}.
$$
The spaces $E_w,F_w$ are perfect duals by local duality. The displayed isomorphism is alternating, by the isotropy just noted. Give $E=\bigoplus_w E_w$ the resulting symplectic structure.

**Claim.** The actual primary Cassels–Tate form on $B_U$ is, up to sign, the pullback of this structure by localization $B_U\to E$.

Indeed let $x,y$ be two $u^\chi$-Selmer cocycles. Their images in the Weil–Châtelet group of $J^\chi$ are the classes used in the primary pairing. For the first of them there is a global cochain lift through $\hat u^\chi$ which is already a cocycle, namely $(x,0)$ in $K\chi$. At each place one can use a locally Kummer lift $(x_w,y'_w)$ through the same projection. By changing by a coboundary if needed take $x_w$ to be exactly the restriction of $x$. In the usual isogeny Cassels–Tate formula the global correction term is zero because the global lift has zero differential, and the local terms are the cup pairings of $y'_w$ with $y_w$, up to the sign convention. This is exactly the stated graph form. Equivalently apply [Morgan–Smith, Definition 3.2 and Proposition 3.3](https://arxiv.org/pdf/2103.08530#page=11) to the two factorizations with their Kummer conditions.

Let $a'=\dim\operatorname{Sel}_{v^\chi}(J'^\chi)$, with coefficients $Q$. By Poitou–Tate for the nested conditions on $U\chi$, the annihilator of the image of $B_U$ in $E$ is the image of $\operatorname{Sel}_{v^\chi}$ in $\bigoplus F_w$. Its kernel is $\operatorname{Sel}_{\hat u^\chi}$ of dimension $a_Q$. Consequently
$$
        \operatorname{rank} C_B|_{B_U}\ \ge\ \dim E-2(a'-a_Q).   \tag{3}
$$
There is equality if $a'=a_Q$, in which case the image is all of $E$.

At old split places $\dim E_w=\ell_U(w)+\ell_v(w)-\dim H^1(k_w,U)$, where $\ell_v$ is the $v$-Kummer dimension. Write $\Delta_v$ for the same old sum as $\Delta_u$, with $v$ and its kernel in place of $u,U$. Then
$$
                  \dim E\ \ge\ \Delta_u+\Delta_v.
$$
For a stable line $U$ this is equality when all fresh support primes are inert and the unused primes are good. At such an inert place the pulled-back $u^\chi$ condition is full and the $v^\chi$ condition is zero. For the latter assertion the $U$ summand of $M'\chi$ maps onto the corresponding new rational $\lambda$-torsion of $D^\chi$. More explicitly $D[\lambda]$ is $U\chi\oplus R$ by the gauge, and $M'\chi=U\oplus Q\oplus W\chi$ there. Under $v^\chi$ the $U$ summand maps identically to $U$, which is all the local three-primary torsion of $D^\chi$ by scalar inertia and unipotence. The other good primes have the unramified Kummer condition and $K$ splits.

Combining (1)–(3), the dimension shortage against the $U$-part after allowing this *existing* block, before any adjustment for modified readings, is at most
$$
 a_Q+a_R-a_M-s_Q-s_R-s_U-s_L+2s
    +\sum_{\rm inert}c_U(g)+\Delta_u-\Delta_v+2(a'-a_Q).        \tag{4}
$$
Specifically the left side bounded here is $\mathcal D_U-\operatorname{rank} C_B|_{B_U}$. A nonpositive value is a dimension test only. It does not itself prove that all complementary entries can be varied.

## 4. An exact finite isogeny invariant, including bad places

There is no need to assume good reduction, to disregard Tamagawa factors or to make a semistable base change. Fix the **old** twist, before adding inert support. For any 3-power isogeny $\phi:X\to Y$ over the fixed field set
$$
 d(\phi)=\sum_w\log_3
    \frac{\#\operatorname{coker}(\phi:X(k_w)\to Y(k_w))}
         {\#\ker(\phi:X(k_w)\to Y(k_w))}.
$$
At good primes away from three the summands vanish. These indices are multiplicative in exact compositions and their sum is zero on a self-isogeny. For the latter, choose one invariant volume form over $k$ and the Haar measures it defines. The change of variable formula at each place gives the local ratio as the inverse normalized absolute value of the determinant on the tangent space. The product formula gives the assertion, with the complex absolute value squared.

Consequently there is a well-defined integer function $h$ on the $k$-isomorphism classes 3-isogenous to $J$ such that
$$
                         h(X)-h(Y)=d(\phi).
$$
Normalize it to vanish on $J$. Independence of a path follows by appending a return isogeny of 3-power degree, obtained by factoring multiplication by a sufficiently large power of three. The function has finite range by the finiteness theorem for the isogeny class over a number field. This uses only finiteness of isomorphism classes of abelian varieties, with no finiteness assertion about compatible CM or polarization choices. On the old twist all the local indices of $u,v$ outside the old set vanish, so
$$
                  \Delta_u-\Delta_v=h(J)-h(J').                  \tag{5}
$$
For this equality take the old set to include all primes of bad reduction and all above three and infinity. New twists are cubes at those sites. Their local conditions there are the same, though their *global* index functions need not be the same. Thus a positive **height part** of (4) for an admissible neighbor is strictly decreased in the sense of an actual descent step on a finite set. This remains true when the entire positive contribution comes from bad old places.

There is a serious qualification. The comparison isogeny $\psi=\lambda:J\to J'^\chi$ sends the marked cocycle in $M$ to its projection in $Q\subset M'\chi$. The reverse map $\lambda:J'^\chi\to J$ sends the residue only to $U$ and their composite is $-3$. Hence a Kummer result for the projected cocycle shows only that the original class in $\Sha(J)$ lies in $\ker\psi$. If $U=\langle z\rangle$, for pure rotations even the projection is zero, while for an actual permutation the image is the permutation character in the $Q$-direction. A nonzero projected cocycle in a Selmer group cannot by itself justify injectivity on $\Sha(J)[\lambda]$. One must control its possible Mordell–Weil preimage. Equation (5) by itself does **not** authorize this replacement of the original problem.

## 5. Adjusted readings and line cases

Write $\widetilde B_Z$ for the subspace of $B$ whose **adjusted** readings in fano-interpolation §1 are all in $Z$, for $Z=U,L$. It contains $B_Z+T_B$. The size of the discrepancy satisfies
$$
 e_Z=\dim\widetilde B_Z-\dim(B_Z+T_B)
 \le \dim\left((M/Z)^S\cap
       \bigcap_{\rm inert}\operatorname{im}\big[M^g\to M/Z\big]\right)
                 -(s-s_Z).                                     \tag{6}
$$
Indeed projecting the adjusted-evaluation criterion to $M/Z$ shows the restricted cocycle to be $f(-)\bar w$ there. By equivariance and the presence of the scalar base inertia, $\bar w$ is invariant. The kernel of this map to $\bar w$ is exactly $B_Z$, since an inflation to $(M/Z)\chi$ has trivial cohomology by the central sign. The torsion image has dimension $s-s_Z$. At a fresh inert place the inertia evaluation of an actual cocycle lies in $M^g$, whereas the first digit on inertia is a nonzero scalar, proving the constraint. For the adjusted defect add $e_U+e_L$ to (4). This is an upper bound since including further classes in the fixed block cannot reduce its rank.

Here are numerical tests for $U=\langle z\rangle$. In the table each column $X$ displays $s_X$, $\dim H^1(S,X)$, and the maximum dimension after requiring vanishing on all support-one rotations. These are computed by the same multiplication-table method as fano-independent.mjs, simply projecting the linear matrices to the appropriate quotient. For $Q$ this keeps only the top coordinate. For $R$ delete the bottom row and column.

| group | $M$ | $Q$ | $R$ |
|---|---|---|---|
| $C_9$ | 1,1,1 | 1,1,1 | 1,1,1 |
| $P$ | 1,3,2 | 1,2,1 | 1,3,1 |
| $B$ | 1,2,2 | 1,2,2 | 1,2,2 |
| $V$ | 1,5,2 | 1,3,0 | 3,8,2 |
| $H$ | 2,4,4 | 1,2,2 | 1,2,2 |

The $A$-groups of $M,Q,R$ and $\operatorname{Sel}_{v^\chi}$ can simultaneously be cut to inflations using inert primes with line Frobenius $1$. Indeed the positive local conditions become zero there, including the one for $v^\chi$ by §3. Every class restricting nontrivially to the line and sign kernel is detected by an inert element with trivial line action as in fano-independent §3. At any support-one inert switch the same four local conditions also become zero. No other good local conditions change. Thus sufficient such switches cut the groups to subspaces of the last entries of the table. Formula (2) counts each switch even if extra primes were added to meet the ray condition.

For $P$ use one pair of inverse support-one elements. Then $a_Q=a_R=a'=1$ by the nonzero projections of $\eta$, and $1\le a_M\le2$. Both $e_U,e_L$ vanish by (6), since the invariant middle sum in $R$ cannot lift to a vector fixed by that axis and a pole cannot be so lifted either. Therefore (4) gives
$$
                    2-a_M + h(J)-h(J').
$$
For $C_9$ the same three dimensions and $a_M$ are one, with no support-one primes. Formula (4) gives $-1+h(J)-h(J')$ and (6) costs at most two more. For $V$ taking two representatives on each of three axes gives $a_Q=a'=0$, $a_R\le2$, $a_M\ge1$, $e_U=e_L=0$ and thus an upper bound $4-a_M+h(J)-h(J')$. The counts here record remaining issues, not a claim that the resulting bounds are always nonpositive.
