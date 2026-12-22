# C12. Conditional stopping with a first invariant line and no negative commutant

Use the inputs of [extended.md](extended.md), including the common geometric hypotheses, full rotations, $\epsilon=+1$, the single-polynomial rational prime-value conjecture and finite mixed three-primary Sha on the final positive field. Allow two successive uses of that conjecture. In the notation of that note suppose now
$$
               \delta=-1,\quad G=b,\quad V=0,\quad U\ne\gamma .     \tag{184}
$$
Reversing $t,\gamma$ handles $G=-b$ with $U\ne-\gamma$. For the case $U=\gamma$ see [C25/axis-partners.md](../C25/axis-partners.md) and [C25/defect-partner.md](../C25/defect-partner.md).

Let $w=e+t,\ d=e-t,\ D_*= \langle d,r\rangle$. The norms are all $-1$ and the signs on $w,d,r$ are $-,-,+$. Write $P_w$ for orthogonal projection onto $w$. The additional sufficient condition in this note is
$$
 \boxed{\quad [P_w,J_g]e\ne0\quad\text{for some }g\in
                             \ker(b,\psi,\gamma,U).\quad}           \tag{185}
$$
Here $J_g$ is the second digit of the untwisted action in [C25/second.md](../C25/second.md). This condition can be tested on the fixed data before choosing the seed. It is independent of lift and scalar twist on the indicated kernel. If in the seed constructed below $cw$ is not a mixed first Selmer class, (185) is unnecessary.

**Conclusion.** Under these assumptions the primary radical modulo torsion of the mixed first Selmer can be made exactly the line of the mark, and the actual lower comparison is solvable. Thus the original mark is Kummer. We make no assertion here that (185) is automatic.

## 1. Fixed tests and partners

The mixed derivative and upper are
$$
 \begin{split}
 D w&=(\tau-\gamma)w,\qquad
 Dd=(\tau+\gamma)d+b r,\qquad Dr=b d+(\tau+U)r,\\
 X&=-cw-cd+\psi r .
 \end{split}                                                       \tag{186}
$$
The only proper nonzero signed invariant subspaces are $w,D_*$. Indeed the $b$-axis kills $w$ and exchanges $d,r$, and is among the available first matrices by the sign decomposition. A signed invariant line is therefore $w$, and its perpendicular gives the unique invariant plane. An operator commuting with this $b$-matrix independently scales its three distinct eigenlines. The sign-preserving part consists of independently scaling $w,D_*$, and its sign-reversing part is a multiple of the exchange of $d,r$ killing $w$. The latter fails to commute with the other first matrices by $U\ne\gamma$. Thus there is no negative commutant.

Consequently [extended.md](extended.md) §§1–3 apply, using [C25/commutator.md](../C25/commutator.md) at height three, which only requires the negative commutant to vanish. The possible additional positive test (176) is $cw$ up to the mark. The possible negative one occurs only if $U\in\langle\gamma\rangle$, and is
$$
                              T_r=-\psi d+c r .
$$
Indeed these follow from the two directions $t,r$ in (176), using the signs of the entries. Write $f_w,f_r\in\{0,1\}$ for actual membership of these two tests, using $f_r=0$ if it is not a possible test. Each membership is stable under the subsequent allowed constant extensions, and both first spaces on the old labels are described by these tests, torsions, and the mark, as in §2 of that note.

If $f_w=1$ we construct a positive partner $Y$ pairing nontrivially with $cw$. On the kernel in (185) the first action is scalar. Subtract the scalar part of the second action, leaving a skew-adjoint matrix as in [C25/second.md](../C25/second.md) §2. Write $j_1,j_2$ for the $w,d$ and $w,r$ entries there. Since $e=-w-d$, we have
$$
                  [P_w,J_g]e=-j_1 w-j_1d-j_2 r .                  \tag{187}
$$
In particular its $D_*$-projection is nonzero. Retain two split probes at this same preseed Frobenius, of slopes one and zero. Prescribe $\tau m,-\tau m$ there for $Y$, with $m\in D_*$ reading this projection. Normalize the two local inertias equally, or rescale the second prescription to compensate for the two tame units. The old scalar costs cancel by the common fixed evaluations and $c=a_q\tau$. The primary value on $P_w X=-cw$ is nonzero by (69)–(70) of that reference, with $P_w$ as the commuting operator. In detail at a probe the upper is $a_q D e$. The second bottom of the compatible mixed lift is $a_q J e$ modulo the local first graph. Project this lift by $P_w$, which commutes with the first matrices, and compare with the actual torsion lift of $a_q D P_w e$. The discrepancy is $a_q[P_w,J]e$ modulo the same graph. Only the first of the two probes contributes. The argument uses the positive row of the primary pairing, so there is no restriction of $m$ to the directions perpendicular to $e$.

If $f_r=1$, construct a negative partner $Z$ for $T_r$ by the commutator probes of [extended.md](extended.md) §4. This too can be done on $D_*$ alone. In fact the map $L_r$ of (60)–(61) of [C25/commutator.md](../C25/commutator.md), for $U=l\gamma,\ l\ne1$, satisfies
$$
        L_r e=r,\qquad L_r r=-d,\qquad L_r t=-l r,
$$
with zero on the elliptic pair. Its image lies in $D_*$, and hence so do the readings (62). For a direct check use the section with only $b$ and only $\gamma$ nonzero, both with $\psi=0$. Since $B_b$ exchanges $d,r$, one finds
$$
 [B_b,B_\gamma]d=(1-l)r,\qquad [B_b,B_\gamma]r=(l-1)d.
$$
Therefore the second reading in (62) at this pair is
$L_r[B_b,B_\gamma]e-[B_b,B_\gamma]r=2(1-l)d$,
which is nonzero. The first reading vanishes for these two lifts. Use a slope-one commutator probe and inertia vector a multiple of $d$. All fixed label costs vanish there, as in (180). Use probes disjoint from the positive partner.

In either sign the local assignments just made have all the necessary scalar orthogonality conditions. The primary contributions at terminal switches against the two fixed tests are zero by [extended.md](extended.md) §4, including the $W_r$ prescription of that note when needed. Additional partner assignments made below always use identical triples with untouched zero copies, preserving these costs and primary values.

## 2. A coupled old place

Keep the notation $\mathcal V,\mathcal H,P,Q$ of [extended.md](extended.md) §3. First suppose some split local Kummer summand of $\mathcal H$ is not preserved by $P_w$. This property can be tested at the old positive completions before the last quadratic choice. The retained good inert sites have scalar graphs. Every other old nonsplit exceptional completion becomes a split site with its original positive completion. One may first make that quadratic choice, reserving enough inert sites, then take as many identical copies at a coupled split site as desired and repeat the final quadratic choice with the required $n$. In keeping split copies at a place already split, the completion does not change.

Include all partners required by §1. Follow the triple prescription of [extended.md](extended.md) §4 with the whole $M$, and add one more triple and a zero copy for each partner at a coupled split site. At these three copies put an identical local mixed Kummer vector whose $w$-projection fails the local condition, with all other partners zero. After comparing triples with zero copies, a matrix multiplying a partner in an enlarged fixed class must commute with every $B$, as in (181). It is zero across signs. Within a sign it scales the two blocks separately, and the coupled triple forces the two scalars equal. Hence (181) holds exactly with
$$
                     a=3+2f_w,\quad b_*=1+2f_r,\quad
                     n=3+2f_w-2f_r .                               \tag{188}
$$
For (183), all other signed subspaces lose unbounded dimension at the spanning probes. For $w,D_*$ the two pure intersections have at most half the corresponding ambient dimension at every place by isotropy and nondegeneracy, and strictly less at each coupled copy. Indeed equality for one block would make its pure intersection Lagrangian there and force all projections onto that block to lie in it by orthogonality, implying splitting. Thus (183) holds in all required cases. For (163) there is no nonzero commuting sign-reversing operator, so the quadratic rank proof remains valid. Now [extended.md](extended.md) §§5–6 give the result, using (175) for the lower comparison.

## 3. Separate old blocks

Now suppose all old local mixed Kummer spaces split into their $w,D_*$ parts. In particular $f_w=1$. Preserve those completions on all further changes of constants. The only fresh bad places are good scalar graphs with block-preserving first action, so splitting persists. In this case prescribe each partner of §1 entirely inside $D_*$. Make the triples of [extended.md](extended.md) §4 with $m$ running through the basis of $D_*$ rather than all of $M$. A matrix from $D_*$ to $M$ commuting with the first action is a multiple of the natural inclusion, since it can be extended by zero on $w$. In particular there are no cross-sign copies. The partners therefore add just themselves to the fixed spaces, with no $w$ projection.

If $f_r=1$, use $Y,Z$ from §1. The resulting fixed dimensions on $w$ are $2,0$ and on $D_*$ are $3,3$. Indeed the initial positive classes on $D_*$ are $Dd,X_{D_*}$, the initial negative classes there are $Dr,T_r$, and one partner was added in each sign. Take $n=3$. The simultaneous incidence argument below attains these dimensions. Their two primary pairs are nonzero by §1, and the lower comparison follows by (175) just as in the coupled case.

Suppose henceforth $f_r=0$. The positive partner $Y$ adds one positive class in $D_*$. To match the resulting dimension three there in the negative sign, we need two more negative classes in addition to $Dr$. We construct both with scalar values along $r$, so their $e$-projection is zero. They may require a second positive pair on $w$, which will be handled at the same time.

Choose a split probe type with
$$
                     b=\psi=0,\qquad U-\gamma\ne0.
$$
Require also $U+\gamma\ne0$ unless $U=-\gamma$ as characters. This is possible by signs and (184), since a vector space cannot be the union of two proper subspaces. This is a third-axis probe when $\gamma\ne0$, or a kernel probe otherwise. Use slope zero. Its graph is diagonal, with lines $\tau-\gamma,\tau+\gamma,\tau+U$ on $w,d,r$. The third line differs from the second, and agrees with the first precisely in the exceptional choice $U=-\gamma$. Put
$$
                            \nu=1_{U=-\gamma}.
$$
On a pair of identical copies prescribe the negative scalar tuple $z_1$ by $\pm(\tau+U)$, zero elsewhere. Use a separate pair later for $z_2$, of the same form. Both pairs are disjoint from every other dedicated or detecting probe, including the triples of §3. We have
$$
 z_i r\in\mathcal H,\qquad z_i d\notin\mathcal H,\qquad
                  z_i w\in\mathcal H\ \Longleftrightarrow\ \nu=1.   \tag{189}
$$
The two opposite copies make every old scalar cost zero. The two labels are independent modulo the old ones by the independent copies and untouched zero copies. Their only fixed-space additions will be $z_i r$ on the negative side, and, if $\nu=1$, $z_i w$ on the positive side.

## 4. Preparing the first scalar and the variable entries

Implement a first switch by (178) retaining $z_1$ in the negative scalar space, without imposing any minimality requirement at that step. Use enough retained inert sites for the eventual $n$, and preserve the remaining prescribed local copies. This makes $z_1$ a genuine global negative character and $z_1 r$ a negative first Selmer class, also $z_1 w$ a positive one if $\nu=1$. At new primes of this first switch the first graph is scalar, as required for all of these assertions. Use the procedure of [C25/defect-partner.md](../C25/defect-partner.md) §2 with $z_1$ in place of its extra scalar. The following details explain why a single variable suffices for the two entries here.

Return to the same degree-nine nodal line at the value of the first specialization, normalizing the input there as zero. Its rational normalization, the boundary fields and the first labels persist. Form a new family of [split.md](split.md) including $z_1$ in $F_0$, so $\mathcal L$ is enlarged by that one negative scalar. The fixed fields used in this step may be taken elementary over $K$ except for $N_t$. Indeed we no longer require a negative test or a third lift, since every negative first class in the target spaces below will have $e$-projection in $\langle b\rangle$. The commuting positive test $P_wX$ uses the projected mixed second lift, without an auxiliary primitive. One can keep the old elementary labels throughout, including all the first characters. By the untouched probes and (189), $z_1$ is independent modulo these labels and $c,\tau$. Thus the commutator proof of (155) still holds. If desired, all unneeded old elementary labels may be dropped for this step.

For $m=r$ and, when present, $m=w$, choose a global second cohomology lift $L_m$ of $z_1m$, using local liftability and the Brauer injection as in the cited note. At the finitely many retained inert sites choose it locally actual by weak approximation on the bottom characters, and average in the correct sign. Take its varying lift by the permutation formula (121) of that note. In coordinate $m$, the only nonzero upper coordinate, use weights $\rho_i^{z_1}=z_1(g_i)$ with the signed crossed extension; the other coordinates are unchanged. At the reference branch the corresponding defect is
$$
    D_{i,m}=(L_m)_{\text{bottom},m}+\rho_i^{z_1}\tau
             -\kappa\sum_{j\ne i}(\rho_j^{z_1}-\rho_i^{z_1})
                                  u_j\big|_{u=r_i} .                 \tag{190}
$$
It is additive there. The difference $D_{i,r}-D_{i,w}$, when both occur, is the restriction of an additive character over $F$, since both upper cocycles vanish over $F$ and the angular terms are identical. By varying the label of another member of a separated cluster at fixed sign, old boundary and $\psi$, the $z_1$-reading varies freely. Thus by the same separated inertia comparisons as (122), $D_{i,r}$ is independent modulo restrictions from $F$ of the old two readings $d_i,Z_i$ in (157). This independence persists after killing $d_i$ and making the last transitive norm deformation. Indeed the killing extension has degree three with character $d_i$, and the final extension has no cyclic cubic subfield over it. Normalized weights pull back without change, exactly as in [split.md](split.md) §4.

Perform the final quadratic choice with $n=3+2\nu$, keeping the old split places split with their completions and the compared auxiliary inertia readings split. The enlarged old labels include $z_1$. They meet the conditions off $S$ as in §3 of [extended.md](extended.md), since the negative scalar condition is unrestricted at the retained inert sites and the positive fixed data vanish there. In the terminal incidence problem require also $z_2\in G$ and the components of $Y$ in the indicated sides of (178). Their supports are disjoint and all old costs still vanish. Ensure $z_2\notin G_0^-$ by adding good split detection places with its prescribed value zero as in (123) of the cited note. This is possible since an old character with that prescribed nonzero tuple is nonzero, there are only finitely many, and imposing zero at a new place could introduce no new character ramified there.

The enlarged fixed spaces are now precisely
$$
 \begin{array}{c|c|c}
 &\text{positive}&\text{negative}\\ \hline
 w& Dw,\ cw,\quad z_1 w,z_2w\ \text{if }\nu=1&0\\
 D_*& Dd,\ X_{D_*},\ Y&Dr,\ z_1r,\ z_2r .
 \end{array}                                                       \tag{191}
$$
To verify this, the triples for $Y$ first force its coefficient map to be a multiple of inclusion or zero as in §3. At the dedicated copies compare to untouched zero copies with identical old data. The respective differences of the old $z_1$ or the new $z_2$ scalar force precisely the restrictions in (189). These allowed classes meet all local conditions individually, including at the first preparatory switches and all final switches. After subtracting them one obtains the original fixed-label test with $f_w=1,\ f_r=0$. The old nonmembership of $T_r$ if relevant persists at an old place, since new switch graphs are scalar. This proves the table, including independence.

## 5. Simultaneous incidence on the two blocks

For both cases of §3 the fixed $w$ dimensions have difference $d_0=n-1$, and the $D_*$ dimensions are $3,3$. We include the joint estimate to specify precisely where the first-derivative condition is used. In the notation of [extended.md](extended.md) §4 let $p=\dim P', q=\dim Q'$. In the scalar quotient $(Q')^\perp/P'$ of dimension $2N-p-q$, the image of the intersection of the pure $w$ Kummer Lagrangian with $(Q')^\perp$ has dimension $N-q-d_0$. Indeed its dimension before dividing by $P'$ is $N-q+b_w$ by the symplectic annihilator formula, where $a_w,b_w$ are the two fixed dimensions on $w$. Quotienting removes $a_w$, and $a_w-b_w=d_0$. The dimension of $G/P'$ is $N+d_0-p$, complementary to this. A uniformly random choice is transverse with probability at least
$$
              \prod_{j\ge1}(1-3^{-j})
                \ \ge\ \frac{16}{27}\left(1-\frac1{18}\right)>\frac12
$$
by counting complements, as after (119) of [C25/axis-partners.md](../C25/axis-partners.md). Transversality gives both minimal $w$ spaces.

For $D_*$, the full-support computation (182) applies with one coordinate of each sign, the product Lagrangian $\mathcal H_{D_*}$ and the two fixed dimensions equal to three. The one quadratic equation has arbitrarily large rank, since on a split $b$-axis graph it is a nonzero scalar times $m_d^2-m_r^2$. Each proper signed line loses an arbitrarily large dimension at these same copies since $B_b$ exchanges $d,r$. Thus the expected nonzero excess vectors in the positive quotient are at most $1+o(1)$. The two $D_*$ spaces are simultaneously minimal with probability at least $1/2-o(1)$. The two block events therefore intersect. Choose such a $G$ and implement it using (178).

## 6. Two primary entries with the same adjustable reading

In case (191) the primary entry $\langle cw,Y\rangle$ is nonzero by §1. If $\nu=1$, the entries of $cw$ with both $z_i w$ vanish. At their nonzero prescribed old sites $c=\psi=0$, so $X=0$ there and the local first graph is block-preserving. Thus the second lift projected by $P_w$ is locally actual. At all other old sites the $z_i$ vanish except possibly at good unramified sites, retained inert sites and preparatory switches. At the latter two types $X=0$ and the graph is scalar, and at good unramified sites one uses unramified local lifts. At terminal switches the same zero-upper scalar-graph argument applies.

We can make
$$
           \langle z_1 r,z_2 r\rangle\ne0,\qquad
           \langle z_1 w,z_2 w\rangle\ne0\quad(\nu=1)               \tag{192}
$$
simultaneously. As in (125) of [C25/defect-partner.md](../C25/defect-partner.md), write $n_i,n_*$ for the prescribed and residual inertias of the scalar representing $z_2$. The differences $n_i-n_*$ at the main switches are determined by the basis coordinates of $z_2$ modulo $G\cap G_0^-$, and some main difference is nonzero. The contribution from the switches to the $m$-entry is, up to a fixed nonzero unit,
$$
                  \sum_i (n_i-n_*)D_{i,m}(\operatorname{Frob}_i).
$$
Indeed $z_1$ vanishes locally at the switches. The multiple of the local scalar graph in the lift pairs to zero and only (190) remains, by reciprocity with the normalized single root factor over the root field. The signed conjugate terms double the contributions. The other local costs are fixed by the old prescriptions.

At a main switch with nonzero difference vary $D_{i,r}(\operatorname{Frob}_i)$ alone, keeping the angular $Z_i$ and the scalar source matrix prescriptions fixed. When $\nu=1$, require in addition a fixed evaluation of $D_{i,r}-D_{i,w}$ at **every** prescribed switch. This is possible by first choosing any extensions of the old evaluations to this character over $F$, then varying the independent reading of (190). In the successive scalar-source construction all these extra characters have fixed finite fields, so the private inertias away from their ramification still give the required independent matrix entries. At the residual switch the corresponding sums are forced by reciprocity. Both entries of (192), when required, are now affine functions of the same single element of $\mathbf F_3$, each with nonzero slope. At most two of the three choices are excluded. Realize one of the remaining choices with the single-prime specialization.

In the positive sign the pair $cw,Y$ is therefore nondegenerate, and when $\nu=1$ the extra two-dimensional summand is nondegenerate as well after eliminating any pairings with $Y$ by adding multiples of $cw$. The negative sign has the pair on $r$. Thus the primary radical modulo torsion is exactly $X$. The negative $e$-projection lies in $\langle b\rangle$ by (191), giving the lower comparison by (146) of [compare.md](compare.md). This finishes the remaining case of (184) under (185).

## 7. Explicit arithmetic criterion in the ordered Picard family

Assume the ordered curve identification in [firstdigit.md](firstdigit.md) §2. Use (79)–(80) of [exceptions.md](exceptions.md). The data $G=b\ne0,\ V=0$ already imply the common quadratic field $F$ of the two ordered pairs, $u/x=a=\alpha^3,\ N_{F/\mathbf Q}\alpha=1$, and $(x-y)/(u-v)=h^3$ for $h\in\mathbf Q^\times$. Exclude the slice $a=-1$ as there. We do not assume (81). Take
$$
 \begin{split}
 t&=\alpha+\alpha^{-1},\quad \Delta=t^2-4,\quad
      \Gamma=\frac{1+\alpha^3}{1+h^3},\\
 M_0&=1+h^3+(1-t)(\zeta h+\zeta^2 h^2),\\
 L_0&=4-t-\frac{2h(t-1)^2}{(h+1)^2},\qquad
 R_0=\frac{L_0-\sqrt{-3\Delta}}{L_0+\sqrt{-3\Delta}},
 \end{split}
$$
with the square root $(\zeta-\zeta^2)(\alpha-\alpha^{-1})$. Then
$$
 \begin{split}
 U-\gamma&=[\Gamma]=\left[\frac{t-1}{(t+2)(1+h^3)}\right],\\
 \gamma&=-\left[\frac{1+h^6-h^3(t^3-3t)}{(1+h^3)^2}\right].
 \end{split}
$$
These follow from (80), using $(1+\alpha)^3=\alpha(1+\alpha)(t+2)$. For (185) to fail it is necessary and sufficient that both
$$
        [\overline M_0/M_0]\in\langle b,\psi\rangle,\qquad
             [R_0]\in\langle\gamma,U\rangle                         \tag{193}
$$
hold, with conjugation on $M_0$ inverting $\zeta$. These are ordinary additive cube-class tests over the ordered positive field. In particular for $F\ne\mathbf Q(\zeta)$ the second condition says precisely that $R_0$ is a cube in $\mathbf Q(\sqrt{-3\Delta})$. Indeed inverting $\alpha$ and fixing $\zeta$ inverts this ratio and fixes the rational representatives of $\gamma,U$. The degree-two norm then descends the cube condition. Its nonrational case is equivalently $s^3-3s=R_0+1/R_0$ for some $s\in\mathbf Q$, by (77) of [C25/descent.md](../C25/descent.md).

Here is a proof of (193). Work on the kernel of $b,\psi,\gamma,U$, where the first action is scalar. Use additive $\phi(z)=[(1-\zeta^2z)/(1-\zeta z)]$, $z_0=[\zeta]$. Write $m=P_x-P_u,\ n=P_y-P_v$, so $d=m-n,\ r=m+n$. The $r$-direction for the reordered tuple $x,u,y,v$ in (73) of [C25/second.md](../C25/second.md) is $w$. Its first formula computes $\beta(m,Jw)$, up to a common nonzero normalization. In that formula the two arguments of $\phi$ have cubes
$$
          \frac{y-x}{y-u}=(h/\alpha)^3\Gamma,\qquad
                           \frac{v-x}{v-u}=\Gamma^{-1}.
$$
They admit the choices $s Z,1/Z$ with $s=h/\alpha,\ Z^3=\Gamma$. Thus the reading is
$$
                   A_m=\phi(s Z)-\phi(Z).
$$
Swapping both pairs sends $\alpha$ to $1/\alpha$ and replaces $m,w$ by $n,-w$; denote the resulting reading by $A_m^*$. Hence the $d,r$ readings are $A_m+A_m^*, A_m-A_m^*$. The vanishing of both is precisely the failure of (185) by skew-adjointness on the kernel and (187).

A norm computation removes $Z$ without imposing $[\Gamma]=0$. Put
$$
 \begin{split}
 A&=(\alpha+\zeta)(\alpha+\zeta^2),\quad
 B=(\alpha+\zeta^2)(h+1),\quad C=(h+\zeta)(h+1),\\
 H(z)&=A+Bz+Cz^2,\qquad S(z)=\frac{-\alpha+hz}{1-z}.
 \end{split}
$$
Then $H(\zeta Z)=S(Z)H(Z)$, by the three coefficient equations and $Z^3=\Gamma$. Exponentiating $A_m$ in cube classes gives the ratio $S(\zeta^2 Z)/S(\zeta Z)$, equal to $\prod_{i=0}^2 H(\zeta^i Z)/H(\zeta^2 Z)^3$. Expanding the norm gives
$$
 \frac{A^3+B^3\Gamma+C^3\Gamma^2-3ABC\Gamma}{A^3}
 =
 \frac{-3(1-\zeta)(h-\zeta\alpha)(h-\zeta^2\alpha)^2}
 {(\alpha+\zeta)^2(\alpha+\zeta^2)(h+\zeta)(h+\zeta^2)^2}.
$$
The excluded degeneracies ensure nonzero denominators and norm. Since $-3(1-\zeta)=\zeta^2(1-\zeta)^3$, we obtain
$$
              A_m=2z_0-\phi(\alpha/h)-\phi(-1/\alpha)+\phi(-1/h).
$$
Using $\phi(1/z)=z_0-\phi(z)$ yields
$$
 \begin{split}
 A_m+A_m^*&=\phi(h/\alpha)+\phi(h\alpha)+\phi(-h)
                         =[\overline M_0/M_0],\\
 A_m-A_m^*&=\phi(h/\alpha)-\phi(h\alpha)+\phi(-\alpha)-\phi(-1/\alpha)
                         =[R_0].
 \end{split}
$$
For the last identity multiply the ratios with numerators
$2+2h^2+ht-h\sqrt{-3\Delta}$ and $4-t-\sqrt{-3\Delta}$, and conjugate denominators. The two additive signs are positive and negative, respectively. Restriction to the stated kernel kills precisely the span of its defining characters. This proves (193). The formulas are also valid as computations of these particular off-block readings when $U=\gamma$, without asserting the absence of the negative commutant.

The finite-field script [invariant_check.py](invariant_check.py) checks the displayed norm identity on 258,282 inputs and the two ordered second-action readings on 7,056 specializations with scalar first action, using the independent slot formulas of [C25/picard_check.py](../C25/picard_check.py).
