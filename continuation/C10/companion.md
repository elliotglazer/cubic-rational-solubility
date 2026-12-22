# C10. Independence of the off-diagonal test for a companion class

This note gives the linear calculation for C26/offdiag.md, under the standing hypotheses of C10/primary.md and C26/test.md, with the full labelled probes of C10/angular.md. The test concerns an auxiliary **first** class on $M\chi$, while the marked precision rises from odd $n\ge3$ to even $n+1$. It is used only when the negative-ordering component of the ordinary opposite pair discrepancy is itself Selmer.

Use the primary lift $X_2$, its preparatory modification $X'_2$, and all subsequent pullbacks as in C26/test.md, preserving the separated primary probe, the original three-row collision probe and the later labelled probes. Over the parameter curve write
$$
 W_2=(p_B X_3-Z_{B,3})/\lambda,\quad
 W_1=W_2\bmod\lambda,\quad
 \Pi(e_-y+e_+b)=e_-y .
$$
Here $p_B$ is the adjoint onto the exchanged pair and $i_B$ its adjoint inclusion. The signs on $e_-,e_+$ in the opposite first module are $\sigma,1$. An auxiliary global two-layer lift $U_2$ of $\Pi W_1$ is constructed by the off-diagonal primitives in C26/offdiag.md. On the line kernel, where the two pure axes have identical actions, put
$$
             i_B U_2-i_B\Pi W_2=\lambda D .
$$
One uses the basis over the line field identifying these elliptic curves, in which $\Pi$ is the ordinary sum projection. Thus $D$ is a first class on $M$ over the line field. Only the angular coefficients of $D$ will be used.

**Claim.** At the boundary after splitting the regularized classes of $X_n$, the extra character from $i_B U_2$ cannot be a sum of an ordinary companion ray test and one common additive character over the line field. More precisely, writing $d_i^{U}$ for this extra regularized character in the sense of C26/offdiag.md, there are no equivariant angular coefficients $h_i\in M\chi$ and no additive vector character $\nu$ over the line field satisfying
$$
                          d_i^{U}=r_{h,i}+\nu                   \tag{1}
$$
on every root field. Here $r$ is (1) of C26/transfer.md. The sign convention on $D$ or on the angular brackets is immaterial to noncontainment.

## 1. Angular coefficients and their defect of equivariance

Write $z=z_0$, $p=z^*$, and $g=n(a,C)s$ in the coordinates of primary.md §1, with $s$ in the sign complement. Use $\Psi(g)=p(a)$, a nonzero multiple of $\psi$. The difference $D$ comes from the first preparatory line, since the off-diagonal primitives require only the first pair class $W_1$; use their normalized pullbacks at all subsequent stages. Over the line field write its angular coefficients as $D_i$, so that
$$
                   D=D_0+\sum_i D_i[1-t/\xi_i]
$$
on that line. The constant term will not matter. Describe the residues of $W_1$ in first-pair coordinates on the same line. Above a primary label $j$ represented by $g_j$, and preparatory coefficient $m_i\in M$ as in C26/test.md §1, these residues are
$$
           w_i=w_j^0+p_Bm_i,\qquad w_j^0=-p_B(g_jp).
                                                               \tag{2}
$$
This is the pair center calculation of C26/test.md §4, before applying $i_B$. The $m_i$ transform by $M$, since the factor $\chi$ on the opposite first class is cancelled by the angular Kummer sign. In particular $w_i$ transform by the corresponding untwisted first pair action.

There is a fixed nonzero skew matrix $J$ on the two pair coordinates, such that
$$
              D_{gi}=\chi(g)g D_i+\Psi(g)i_B J w_{gi}.          \tag{3}
$$
Indeed the through-length-two opposite action in this basis has first digit a common scalar plus a nonzero multiple of $\Psi(g)H$, before the diagonal action $\operatorname{diag}(\sigma(g),1)$, where $H$ interchanges the two coordinates. The commutator $H\Pi-\Pi H$ is a nonzero skew matrix, and the two lines have equal norm in the product pairing for the sum and difference basis. Equivalently the off-diagonal primitives have differential given by this commutator times $\Psi$ cupped with $W_1$. Evaluate their conjugation on a geometric inertia element at $i$. On geometric inertia $\Psi=0$ and $W_1$ has value $w_i$. The conjugated inertia has value $\chi(g)w_{gi}$. The new term before division by the conjugated inertia sign is $\Psi(g)i_B J\operatorname{diag}(\sigma(g),1)w_i$, giving (3). One may absorb a fixed unit in $J$. This calculation uses the commutator of the projection with the **off-diagonal** digit only, so no term from the common twisting scalar occurs.

We can always take
$$
                       D_i=\Psi(g_i)i_B J w_i                  \tag{4}
$$
for a representative $g_i$ sending a chosen label in each preparatory orbit to $i$. Equivalently, any difference from this expression is an ordinary equivariant family of coefficients of sign $M\chi$ and can be put into $h$. Formula (4) satisfies (3), because $J$ anticommutes with the nontrivial ordering sign and $\Psi$ has sign $\chi\sigma$. The fields of the preparatory labels contain the line field. In particular on the type-zero labels over the primary line we may take
$$
               D_j^0=\Psi(g_j)i_B J w_j^0 .
$$
This is independent of the chosen lift of the primary label, since its stabilizer is $\langle r\rangle$ with $\Psi(r)=0$. It takes values on the line of $u$, since $p_B p$ has only the difference coordinate. In using (4) make the reference preparatory label of each type lie above the reference primary label. The remaining ambiguity in (4) is still absorbed by the arbitrary $h$.

## 2. Descent of a proposed relation

At each split boundary in the claim the class $X_3$ is a coboundary. For $n=3$ this follows from the regularized splitting, and at larger $n$ it follows by reduction. The actual pair Kummer is zero there by primary.md §10. It follows that $W_2$ is the Kummer of first-kernel torsion locally, exactly as in C26/test.md §4. On the line kernel the same holds after applying $\Pi$ because the axes are identically twisted, and after applying $i_B$. Its contribution to the regularized character is zero. Consequently (1) is equivalent on these fields to
$$
                         r_{D-h,i}=\nu'                        \tag{5}
$$
with a common additive character, absorbing $D_0$. The coefficients $D-h$ need only be equivariant **over the line field**. This weaker equivariance suffices for all descents until the first preparatory step.

Here are details of this last point. At a deformation with only symmetric within-block extensions, equivariance over the line field makes the weights constant on the blocks whose old labels contain that field. A separated-probe comparison of two clusters differing at just one label forces equality also across the types over an old root, when (5) holds. In passing through the deformation that kills $d_j$ from a length-$j$ class, (5) descends first to its splitting field, then becomes an identity of the form
$$
                      r_{\ell,i}-\nu'=P_i d_{j,i}              \tag{6}
$$
on the preparatory root fields, as in C26/test.md (5). The pre-probe comparisons there imply the same matrix $P_j$ for every label, since any pair of fixed labels can be tested by varying the coefficient at a third root through five independent differences. No equivariance on the whole line group is needed to obtain a common linear map. For $j\ge3$, $D$ was pulled back from the first preparatory line, so its coefficients do not change under individual replacements at the $j$-th preparatory step. Hence the relation on differences
$$
                    \ell_i-\ell_i'=P_j(m_i-m_i')
$$
makes $P_j$ equivariant for the indicated coefficient signs by conjugating every comparison and using that the differences span $M$. Alternatively one can work over the line field alone. On passing to the preceding line the regularization of a coefficient $P_jm_i$ agrees with $P_j$ of the previous angular regularization: over $\Gamma_L$ the derivative $B$ commutes with $P_j$, since a nonzero equivariant matrix must be an endomorphism on $M$ up to a common twist, and these endomorphisms are spanned by actual axis products and the identity. Thus (6) has the form of C10/angular.md §7 on the preceding line. That lemma kills $P_j$ for $j\ge3$: the full label changes in the preceding $d_{j-1}$-splitting leave the descended angular coefficients unchanged, and the new regularized inertia differences span $M$. This restores (5) on that preceding line. Iterate to the splitting of $d_2$.

Parameter changes taking new successful inputs to zero do not affect these arguments. In the normalized angular classes the base change subtracts a constant, and the first digit $B$ changes by the scalar Kummer of the new base ratio. Equivalently the combination $B+[T(t)/T(0)]\operatorname{id}$ is independent of the base. Thus a relation modulo one common character can always be read again in the original probe coordinates. The original probe completions are retained through later constant extensions by the single-copy prescriptions.

## 3. The matrix at the first preparatory step

At this stage write $\ell_i=D_i-h_i$, including the descended ordinary $h_i$. The same argument through (6) gives a common linear map $P$ with
$$
               \ell_i-\ell_i'=P(m_i-m_i')                       \tag{7}
$$
for labels over one primary root. This time $P$ need not be equivariant. Conjugate (7) using (2)–(3). The differences span $M$, giving
$$
     P-\chi(g)g P g^{-1}=\Psi(g)K,\qquad K=i_B Jp_B.              \tag{8}
$$
The map $K$ is nonzero skew from the upper plane to the lower, killing the middle and lower: the pair inclusion has image $U$, and its adjoint is onto. Hence it is a nonzero multiple of $h\mapsto h(u)z-h(z)u$, where here $h$ denotes an upper vector.

Equation (8) uniquely determines $P$. Up to a nonzero scalar it is
$$
                     N_u(h,t,v)=(0,h(u),-t u).
$$
Indeed for a positive element of displacement $a$,
$$
              (N_u-gN_ug^{-1})(h,t,v)
                    =(0,0,h(u)a-h(a)u),
$$
which is $\Psi(g)$ times the indicated skew map. A sign element conjugates $N_u$ to $\chi(g)N_u$. The difference of any two solutions lies in $\operatorname{Hom}_G(M,M\chi)=0$, by notes/h3-twosigns §1. If the normalization in (8) has the opposite sign, only the nonzero multiplier changes.

This $P$ also commutes with $B$ over $\Gamma_L$. Indeed each of the three pure axes has exactly the same Tate character over that field, since their coefficient ratios are split by the line characters. They act by this same scalar on $q_C=(w_1+w_2+w_3)/\lambda$ as well. The first digit of the common scalar subtracted from $B$ thus kills the whole middle and lower $U^\perp$. By self-adjointness its image is in $U$. Both products of this difference with $N_u$ vanish. This verifies the commutation needed in subtracting the preparatory regularization, without presuming equivariance of $P$.

Subtract $P m_i$ as in (7). The resulting coefficients are the same as the type-zero ones and descend to the primary roots:
$$
              L_j=D_j^0-\chi(g_j)g_j h_0,\qquad
                           h_0\in\langle p,z\rangle .            \tag{9}
$$
In taking the type-zero coefficients, use the type over $L$ times the primary root field. There is just one type-zero orbit over the single primary orbit. The weight $h_0$ there is initially arbitrary, since the preparatory label field contains $L$. But over a fixed primary root the two choices of line embedding give the same $L_j$ by (7), with both $D_j^0$ and $m_i=0$ unchanged. Thus $h_0$ is fixed under $r=(+,-)$, giving the plane in (9). The identity on the primary fields with $L$ adjoined is
$$
                         r_{L,j}=\nu'+P d_{2,j}^{\rm old}.       \tag{10}
$$
This follows by the commutation just verified and the absence of a cyclic cubic subextension in the symmetric block over each old labelled field. No further equivariance of $L_j$ over $k$ has been used.

## 4. Two incompatible inertia readings

At the separated primary probe of primary.md §9, the inertia of $d_{2,j}^{\rm old}$ on a cluster is minus the sum of the nine affine centers
$$
                         m_j^0=x(g_j)+g_j p .
$$
The inertia of the angular regularization is the sum of the $L_j$ on that cluster. Here and below the two sums can both be scaled by the same nonzero local normalization. Thus comparing two clusters in (10) differing in just one of the six labels over a single original root gives
$$
                         L_j+Pm_j^0
       \quad\text{independent of that choice of label}.          \tag{11}
$$
Take the label change to be multiplication by a nonidentity central element. In (9) the term $D_j^0$ does not change. In $Pm_j^0$ there is a nonzero change on the $u$-line: $x$ has nonzero middle at the center, the center changes any linear vector by a lower vector only, and $P$ is a nonzero multiple of $N_u$. Equation (11) forces the $p$-coefficient $c$ of $h_0$ to be **nonzero**, because $z$ is fixed by the center.

Return to the separate three-row collision probe of primary.md §6, in the original parameter coordinate. The common scale of differences inside each cluster has valuation zero modulo three, except for the three roots in the distinguished row $I$ whose mutual distances have one additional valuation. The readings of $r_{L,j}$ on inertia are therefore zero outside $I$, and on $I$ are $\sum_{j\in I} L_j$. Likewise the readings of $d_{2,j}^{\rm old}$ are zero outside $I$ and on $I$ are minus the sum of the corresponding $m_j^0$. All constant data of the primary lift and the old first digit are unramified there. Comparing a root in $I$ and a root outside $I$ in (10) consequently gives
$$
                   \sum_{j\in I}(L_j+Pm_j^0)=0.                 \tag{12}
$$
Take the lower $z$-coordinate. Every $D_j^0$ and every $Pm_j^0$ has zero in that coordinate. The $z$-part of $h_0$ contributes a constant three times. The $p$-part of $h_0$, however, contributes
$$
                         \frac{c}{2}\sum_{j\in I}\Psi(g_j)^2
                         \ne0.
$$
Indeed the lower $z$-coordinate of $\chi(g_j)g_jp$ is $-\Psi(g_j)^2/2$ by the flag formula and skewness of the central coordinate. The three values of $\Psi$ on a row are exactly the three elements of $\mathbf F_3$, by primary.md §6. This contradicts (12), proving the claim.

The nonzero quadratic sum in the last step is the use of the row-collision geometry suggested by C26. In particular it would be insufficient to argue only that the $D_j^0$ depend on the cyclotomic label. That dependence can be cancelled by the non-equivariant matrix $N_u$ in (8).
