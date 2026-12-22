# A permutation block for the stable three-layer line

Conditional proof for independent audit, 22 December 2026. Read with [fano-coupled.md](fano-coupled.md), [fano-coupled-signs.md](fano-coupled-signs.md), [fano-coupled-third.md](fano-coupled-third.md), [fano-grid-third.md](fano-grid-third.md) §§4–6 and [fano-secondary-brauer.md](fano-secondary-brauer.md) §§1–3.

## 1. Statement

Keep the four signs for the full Sylow, the first-digit gauge, full middle algebra, the three-layer stable integral line and the nonsplit third arrow of fano-coupled-third §1. Keep all its geometric, arithmetic, finiteness and prior interpolation inputs. **Drop** its second-diagonal-difference condition. Suppose instead that
$$
 N(m)=\beta(m,z)z\quad\text{on the two-layer module}
$$
has a self-adjoint CM-linear lift $\Pi$ commuting with the action through $\lambda^3$. For example this holds when the character on the lifted line times its conjugate is the Hermitian multiplier through $\lambda^3$, by taking $m\mapsto H(m,z)z$ in a consistent linearity convention. Use the disjoint preparation of fano-secondary-brauer §1 to carry this test over the field of the initial adelic data, including the associated finite Brauer tests from the outset.

**Claim.** These hypotheses still give the rational point. The middle algebra, the stable line, the third arrow and the lifting of $N$ are real assumptions. In particular a vanishing second diagonal difference over the splitting kernel alone need not imply the asserted lifting of $N$.

Retain the notation $L_i,R_i,\mathcal L_i,\mathcal Q_i$ of fano-coupled-third. Write $p$ for the permutation cocycle with coefficients $\alpha$ and $\theta=pz=N\eta$. In particular $p$ is zero over $G_L$, and $p(g)\ne0$ for $g$ over the three-cycle. The test $(*)$ will mean fano-coupled (7). When it holds we allow a positive secondary kernel of three vectors
$$
                          \eta,\quad \theta',\quad \omega .
$$
Here $\theta'$ is $\theta$ corrected by positive middle partners if needed. The purpose of $\omega$ is to give a nonzero *third* entry against $\theta'$. This avoids having to separate a negative pole from its bottom counterpart, which was the reason for the second diagonal difference in the earlier argument. We carry out the more precise control only when $(*)$ holds.

## 2. The relative tests

Take one finite set of initially pointed places as in fano-secondary-brauer. After adding the axis and scalar places, parity places and the other finite preparation data of fano-coupled, call the resulting fixed set $S$ the old places. Thus the three axis places are **not** in the pointed set. Keep them protected. When needed enlarge $S$ before any growth to impose the scalar class-group and localization conditions and unramifiedness of all the initial representations. The following relaxations refer only to these fixed sets, never to the fresh split sites.

* On the ordinary grades use also $\widetilde A,\widetilde B$, relaxed at the pointed places, or at all of $S$ **except** the protected axes and scalar sites and any other imposed auxiliary sites. Use the first convention for $\widetilde A$. For $\widetilde B$ it suffices to retain ordinary conditions wherever $N$ carries local two-layer Kummer lifts of $\eta$ to Kummer lifts of $\theta$. This includes the protected axes, good split scalar places and any extra good support places with a geometric fixed line or a line orbit of degree prime to three and unramified original data. A verification is below.
* On $R_i$ use also $\mathcal Q_i^{\rm rel}$ with the projected conditions relaxed at **all** of $S$. The test against these classes pairs with a lower class $y\in\mathcal L_i$ equipped with local trivializations in $L_i$ at $S$. That is, if the chosen cocycle is $dr_v$ there, supply the zero-cochains $r_v$ as part of the data. We call this a relative lower class.

The pointed lift test for $\eta$ is precisely a primary row on $\widetilde A$, with the specified geometric local lifts at the pointed places and usual Kummer freedom elsewhere, by the relative duality argument of fano-secondary-brauer §4. Its entries on $A$ are the ordinary primary row. A zero row on the relaxation gives an actual global two-layer Selmer lift $X_\eta$ with the indicated local lifts modulo coboundaries in the kernel layer. The split switch formula applies to this row, since all old choices are transported. The earlier scalar and rotation marker argument sets the whole row to zero: the relaxed systems still have the protected axes. Their invisible inflations are the same as in fano-coupled §2. Here we use this stronger assertion only in case $(*)$, so that both $\eta,\theta$ are ordinary and the two fixed values are already zero. Killing the bottom row in the larger space still kills the ordinary bottom row, and hence the ordinary $\theta$ row by $(*)$. See also the compatibility check in §4 below.

At a fresh good scalar support place with $\eta$ trivial in local cohomology, every locally Kummer two-layer lift of $\eta$ is itself a coboundary. The quotient of local points by three comes entirely from their three-primary torsion, which scalar inertia confines to the first layer. Its map under the first Kummer projection is injective since a locally divisible point there would itself be zero. This argument includes the negative parity places with two-power Frobenius. Since $N$ is equivariant, it preserves coboundaries. At unramified good places it preserves the unramified condition. This justifies the earlier convention for $\widetilde B$.

For relative lower $y$ use the following enlargement $\Psi_i^{\rm rel}$ of fano-coupled-third (3). Lift $y$ within the **two-layer lifted perpendicular** of the line, with ordinary projected-kernel freedom at all new split sites, unramified freedom elsewhere outside $S$, and prescribe the coboundary of a lift of each $r_v$ at $S$ up to a coboundary in the kernel layer. Test the obstruction against $\mathcal Q_i^{\rm rel}$. Indeed the lower coefficient is paired perfectly with the quotient in the opposite layer. At the new split sites the pulled-back first Kummer group on the lower submodule is exactly dual to the projected opposite Kummer condition on the quotient. The local two-layer lift within the perpendicular exists there by dividing a lower torsion point, since that perpendicular is stable modulo $\lambda^3$. Thus Poitou–Tate gives the claimed vanishing criterion for the relative row. The alternating sign of the test may be normalized to agree with (3) on actual classes.

Equivalently, when tested against a projected actual class use actual lifts on that side, and the relative prescription on the lower side. More generally for a quotient class without any local condition at $S$, the projected-lift cochain formula uses the lower trivializations to supply the old terms. For example if a global two-layer cochain lifting the quotient class has defect $K$, and at an old place the lower cocycle is $dr_v$, the local trivialization of the paired defect there is $K\cup r_v$. This follows from the Leibniz identity with $dK=0$. The two formulations agree by integration by parts. The primary switch formula again uses the same residual cup primitive since all local prescriptions at old places are transported with the same trivializations. In particular, imposing the row zero on relative lower $y$ gives both ordinary radical membership and an actual two-layer lift in the lower submodule with the prescribed old trivializations.

Here are two consequences needed in place of the old-zero scalar requirement of fano-coupled-third (4).

1. If a tested lower $y$ has the entire relative row zero, then for **any** opposite radical bottom $x$ the secondary entry in that formula is just its weighted $w$ sum. In fact the projected layer $\bar X$ of any lift of $x$ satisfies precisely the relaxed quotient conditions: outside $S$ use the three-layer stable line. At $S$ there is no condition to check. In the relative cup formula, the local discrepancy cochain paired with $dr_v$ has the same contribution as the projected defect paired with $r_v$, since $d(\ell_v\cup r_v)=K_v\cup r_v-\ell_v\cup dr_v$. This is why arbitrary old scalar data of $x$ are allowed here.
2. Let $Y$ be the relative two-layer lower lift supplied by a zero row. Its entry against **any** opposite primary bottom $x$, meaning $\operatorname{CT}(Y,\lambda x)$ with the inclusion into the kernel layer, is the same weighted sum up to sign even if $x$ is not radical. To see this, lift $Y$ as a cochain within the three-layer perpendicular, so the global differential is still lower and cups identically to zero with $x$. At old places use the prescribed coboundaries in that perpendicular. At a split site the discrepancy when dividing a lower point three times and projecting to the top is the dual of the off-line column $w$. Indeed pair the action on a lift of a lower vector against the action on $z$ using the similitude, and take the coefficient of $\lambda^3$ in the perpendicular discrepancy. Lower terms vanish in the off-line column. This gives the transpose of $w$ paired with the residual lower vector up to a fixed normalization unit. An added first-layer Kummer correction contributes no such term, since the perpendicular is stable through $\lambda^3$. As all terms outside these sites are unramified, this proves the assertion.

All chosen relative lower classes below are obtained with the specified zero data at $S$. Their later additions with zero old output use the natural induced trivializations. In particular, whenever an actual induced source has old cohomology zero, its image is trivialized using the image of its old zero-cochain, not by an unrelated local choice.

## 3. The special homogeneous middle class

This section constructs $\omega$ and checks the outcome for a scalar two-layer lift of $\theta$. Begin with the ordinary singular growth of fano-coupled-third §4, omitting all $\nu$ insertions. Thus in each grade there are $m$ new top and bottom directions with common scalar readings, a corresponding $m$-space of middle classes in each grade and the two nonsingular local $w$ matrices in that section. Require $m$ even and large. Add any pure middle growth for size and parity before the operation below. In what follows the sites **preceding the special operation** include these growth sites.

### 3a. The operator and the gauge link

Use $g=p_0$ for the matrix of the positive three-cycle, $J=g-1$ in the group algebra. On the ordinary modules its image belongs to the middle. Choose a word $P_m$ acting as the pure middle projector on both ordinary grades. Choose another word $S_1$ acting as identity on $M_+$, and on $M_-$ acting as identity on both outer coordinates and $\operatorname{diag}(0,1,1)$ on $E_-$. On its third-digit extension from $\gamma$ into $R_-$ require the $w$ arrow to have nonzero first middle coordinate. In the same extension set the first middle coordinate of the extra arrow of $P_m$ to zero. These choices are possible by fano-coupled-third §3, which used no $\nu$ for the $w$ condition. In this paragraph the identity and projector assertions on the ordinary grades are literal, not just on the composition factors.

Set
$$
     Q=\begin{pmatrix}1&-P_m\\0&1\end{pmatrix},\qquad
     S_0=\operatorname{diag}(S_1,1),\qquad T_0=Q^{-1}S_0 .
$$
Use the singular paired system of fano-interpolation §12 with $T_0$ in its lower-left corner. All effective test types $h_j$ in that system are zero. Use three further physical design vertices, each with the gauge type $h_0$ of first digit one and $w(h_0)=0$. Take the normalized antisymmetrized old axis inertia reading for $h_0$. We make one modification to the regular **constant** matrix in this construction.

The new vertices have constant zero among themselves, hence full matrix identity after first digits. Use the vector $\ell=(1,1,-1)^t$ on them, so $\ell^t\ell=0$ and $\ell^t\mathbf1=1$. Link them into the two designated lower coordinates by the column
$$
                        \binom{J}{J}\ell^t                         \tag{12}
$$
and include the required adjoint links. To specify the placement precisely, first do the word linearization of fano-interpolation §12 with constant endpoints, retaining the original coordinates untouched by congruence. Do the antidiagonal realization of §6 there. Use (12) in those **original antidiagonals** in the active copy only. Thus before the final doubling its two raw rows at each original pair are the displayed row and its negative; the transpose contributes with the resulting factor two in pair coordinates. No link is made to the auxiliary padding copies. Use triples of extra uncoupled gauge vertices if more padding is needed. The type sum is unchanged modulo three. The gauge vector of signed units is killed by this constant matrix: on the added column use $J_\chi=0$, and on the reversed column use cancellation of the two antidiagonal rows. Hence the exact self-block rule still holds. Now do the physical doubling and elimination of the unknown self blocks as in §5 there. All computations on the diagonal copies are the designated ones, and one may take the discarded sizes large enough also for all the coefficient systems used below.

On either ordinary grade the Schur correction through the extra vertices is zero by $\ell^t\ell=0$. The only additional input into the active system is $-(Jr,Jr)^t$ on the designated lower equations where $r=R_{h_0}$ on the old data. Applying $Q$ gives $(0,-Jr)^t$. The first slot is zero since $P_m$ fixes the image of $J$. Thus all old classes continue. The new upper homogeneous parameter is one pure middle coordinate of negative grade. The new lower one is in positive grade, namely
$$
                      Q^*(e_1,0)^t=(e_1,-e_1)^t.
$$
This uses the paired adjoint and the equality on the selected ordinary modules. The contribution back to the gauges is zero by the sum of the two entries, and the other lower coordinates of the old solution can be taken zero. All old outputs are zero, including the output on the added vertices, by the triple count. All the arguments apply also to the submodules, projected modules and their local relaxations. On a scalar system the active system is invertible and adds no parameter. In particular the scalar reading spaces already existed before this operation.

Write $\omega$ for the positive homogeneous class. It has coefficients in $L_+$ and nonzero independent middle readings. It has a stronger property than old local vanishing. The actual global class is the sum of the corestrictions of the physical scalar sources tensored by their lower residues. Before applying the augmentation to get the corestriction, retain the induced cocycle
$$
             \mathfrak b\in Z^1(k,\mathbf F_3[\Gamma]\otimes L_+)
                 \quad\text{with}\quad
                   \mathrm{aug}\,\mathfrak b=\omega .           \tag{13}
$$
At every old place and preceding growth place this cocycle is locally zero in cohomology. Indeed, upstairs the total sum of old columns with their actual residues is zero **before** applying the signed norm or augmentation. In each raw pair the types are identical because $h_j=0$ and the homogeneous residues are opposite. The auxiliary diagonal responses of this homogeneous class are zero in §6 there, and the new gauge responses are zero by the preceding calculation. The physical doubling simply repeats the contributions. At a new split place its inertia value in (13) is $e_1^{\rm reg}\otimes m_\omega(q)$, with the identity label of the regular module, by using the distinguished place for the scalar source.

### 3b. Two weighted sums

For every ordinary opposite bottom or relaxed opposite bottom class $b$ used with the protected axes, the weighted sum in fano-coupled-third (4) against $\omega$ is zero. Indeed the class has no contribution through the new homogeneous direction: on actual scalar coefficients $J=0$. At the active raw pairs its antidiagonal input is zero. Its diagonal term has no effect since the two opposite residues of $\omega$ have identical $w$ labels. The added gauges and the other auxiliary diagonals have $w=0$. There were no earlier local residues of $\omega$.

In contrast, consider **any scalar two-layer lift of $\theta$** on the resulting twist, required to be Kummer at the new split sites. Write it as $(p+\lambda b)z$. Here $b$ need not be a cocycle. With $a$ the scalar first digit of this twist on the line, the identity is
$$
             d b=-a\cup p,\qquad
        \mathfrak c=\binom{b-pa}{a},\qquad
        \rho_{\rm f}(j)=
            \begin{pmatrix}\gamma(j)&-p(j)\chi(j)\\0&\chi(j)\end{pmatrix}.
                                                                  \tag{14}
$$
The product $pa$ is pointwise. The column $\mathfrak c$ is a cocycle for the displayed representation by differentiating this product. At a new split place, $p=0$ and
$$
                 \mathfrak c=(m_q,1)^t\,a
$$
there for a scalar $m_q$. This is because the two-layer class is locally a coboundary, and its value on a scalar inertia is pure bottom, so the reduction of the vector giving the coboundary is exactly $m_q z$.

We claim that at the new sites of the special operation
$$
              \sum_q m_q\,\beta(w(\operatorname{Fr}_q),m_\omega(q))
                            \ne0 .                                \tag{15}
$$
This is the reason for linking an antidiagonal to the additional gauge. The ordinary opposite bottom characters do not have the off-diagonal entry in (14).

Here are the full equations. Solve for $\mathfrak c$ by subtracting all actual scalar sources with vector residues $(m_q,1)$. The remainder is an old class on the coefficient module in (14). No restriction on this old class is necessary. The ordinary interpolation equation on those coefficients is
$$
     (P^0_{\rm f}+\operatorname{diag}a_{h_j})\binom{m}{\mathbf1}
                         =R_{\rm f}(x+Z_{\rm f}(m,\mathbf1)/2).
                                                                  \tag{16}
$$
Here $j$ indexes actual physical sites, $a_{h_j}$ is the pre-operation scalar digit, and $P^0$ includes the scalar unit as in fano-interpolation §3. This is the same source calculation there, applicable because (14) splits over $L$ and the local equation is precisely the scalar graph on both coordinates. In particular we do not treat the unknown $m_q$ as arbitrary inertia choices.

Taking the upper component of (16), the regular constant links in (12) are the **only** off-diagonal contribution in the retained array on the prescribed vector $\mathbf1$. Indeed that vector is on the doubled diagonal subspace and has zero projection on every raw antidiagonal. The diagonal couplings in §6 of fano-interpolation are scalar identity multiples, and the gauge vertices also have zero ordinary constant among themselves. The off-diagonal of (12) acting on $\mathbf1$ is $-p(g)(1,1)^t$ in the two designated antidiagonals. The rest of the equations are the ordinary scalar $\gamma$ operator. Their raw antidiagonal inputs from the right side of (16) vanish since paired types are identical. The coupling to the unknown gauge responses is zero since $J_\gamma=0$. Thus the effective upper response of $m$ is
$$
                      (p(g),p(g))^t ,
$$
since $P_m$ acts as zero and $S_1$ as identity on the scalar. Its effective lower response is zero. The separate padding pairs used only for physical doubling have a common unknown self color, which may add equal terms in their diagonal systems. They have no links to this array and come in a multiple of three copies, with zero $w$ types. The discarded antidiagonals from the physical doubling are also zero: their inputs and their components of $\mathbf1$ are zero and the scalar matrices there are invertible. All statements are independent of the unspecified old input on the right side of (16).

Now use the single-insertion calculation of fano-coupled-third §4 with the scalar upper response just obtained and the lower homogeneous row of $\omega$. Unspecified diagonal responses again cancel against opposite homogeneous residues at identical types. Precisely, the sum in (15) is a fixed nonzero multiple of
$$
                 (e_1^t,0) Q
                    \,(\partial T_0)\,(p(g),p(g))^t ,           \tag{17}
$$
where the left side of the insertion is evaluated on $R_-$, the right on $\gamma$, and the meaning of the leading row is $(e_1^t,0)Q$ in the residual pairing. In $\partial T_0$ the $P_m$ insertion has zero tested first middle coordinate by choice, whereas the $S_1$ insertion has nonzero first coordinate. Hence (17) is nonzero. This proves (15).

The same construction with negative $J$ in (12) reverses this value. We need only that it is nonzero.

### 3c. Carrying the weighted sums through the markers

There are two subsequent operations before making the second and third pairing calculations: the ordinary marker preparation, and the terminal neutral commutator switch. These are the operations of fano-higher §§4–5 as modified in §4 below. We give the persistence details here because the scalar lift need not exist until *after* making the primary matrix choices.

In the marker preparation make three identical complete copies, as in fano-coupled-third §4. Only one group of designated sites needs to be used for testing, except for the gauge, where the three selectors have coefficients $1,1,-1$. Include the digit and $w$ labels in the types. Use a strictly separate family of copies for the scalar marker differences used with $p_0$ in the terminal commutators. In those copies use only types supported at places **preceding** the special operation. Indeed the special operation acts identically on the old scalar spaces with no extra kernel parameter. For both the projected poles and the bottom readings, the spaces of scalar restrictions agreeing with old ones are continued by the same scalar graph, including on their sum. This follows by applying the operator to the scalar bottom or quotient. Thus the previous localization already separates the required restricted characters, and the digit words in those gadgets can be made with the preceding types as well. The three-axis correction on the simultaneous scalar readings is unchanged. We need the support restriction only for these permutation commutators. The marker differences used with rotations are purely middle in the ordinary grades.

The resulting continuation of $\omega$ has zero response on the **entire** separate permutation marker family. Indeed it vanishes at every preceding site. On the other copies it has identical responses in the identical triples. This assertion uses vanishing of the effective old output, the formula $m=P^{-1}R x$ on original old inputs, and the duplicated and padding calculation. The induced presentation (13) continues with zero cohomology at every preceding site. In fact the newly added induced sources have old output zero before augmentation by the identical triples. At each of their own split sites their inertia still has the identity label. Every ordinary weighted sum with a bottom and a chosen homogeneous middle vector continues unchanged by the triple cancellation. At the terminal operation these ordinary representatives are literally retained with residue zero, hence there are no further terms in the sums. In particular (13) is still the same induced presentation after that operation.

For (15) track the two-dimensional system (14), writing the residue vector as $(m,\mathbf1)$ at *all* the new sites at each step. The old conditions on this system may be arbitrary, except that at all sites of the special operation and marker preparation the graph equation is required for the resulting class. The following checks concern the top component $m$, with the lower component of the source vector already known to be $\mathbf1$.

* At the marker preparation there is no off-diagonal contribution of the regular constants on $\mathbf1$ in the retained array: every nonscalar word block is between antidiagonals, even when the two types in a pair are distinct. The other constant blocks in that array are scalar. The unknown padding diagonal may contribute a common term in the separate repeated padding equations, which cancels as in §3b. The old output of $(0,\mathbf1)$ is zero already on the regular array by the balance of the types. With no later modification, the scalar $\gamma$ system on $m$ therefore has ordinary zero effective output, for *any* old input vector on (14). More explicitly its input row is the upper component of $R_{\rm f}$ on that vector, which is linear in each type. In fano-interpolation §6 the antidiagonal measurements are in the source slots only of the inverse word gadget, its source-source block is zero, and the diagonal outputs repeat three times. This proves zero output also for this more general input. In particular the $m$ responses are identical in repeated copies. Nothing here requires $b$ by itself to be a global character.

* At the terminal operation let $B,C$ denote the gauge and commutator rows of fano-higher §5. Its retained regular constants are scalar and its inverse on the prescribed components is the same scalar array as there. The row $C$ on the ordinary scalar is zero because the commutator letters have positive sign. On (14) applied to $(m,\mathbf1)$ it is still zero, since each $[g,\delta]$ uses a **difference** of marker inertias, so that $a(\delta)=0$. The marker-marker commutators contribute no regular column. Thus the only possible unramified output in the upper component at the previous sites comes from transposing a commutator difference on $(0,1)$ in (14). Such a term is proportional to $p(g)$ by the displayed action, and is therefore supported on the separate permutation markers. The output in the lower component is zero. This can also be read directly from the terminal types: $b_{\rm gauge}$ occurs three times with total self-contraction zero, $d_{\rm comm}$ occurs once before doubling, and the cross contraction is one. The unramified output on the earlier sites has no feedback on either inertia selector. The physical padding contributions cancel as above.

* The resulting extra input $l$ in the scalar preparation equations is consequently confined to the separate permutation family. The scalar inverse sends it into that family only. Its old upper output is supported before the special operation because every type in that family is supported there. Indeed with $a'$ the old input plus the half-output, the explicit response is the sum of the ordinary response to the upper component of $R_{\rm f}a'$ and the scalar inverse applied to $l$ (and the harmless common padding term). The former part still has zero old output and identical responses in triples, for arbitrary $a'$. The latter part makes no contribution to (15), since $\omega$ is zero on that family. It adds no unramified correction at any of the special operation sites. At the terminal sites the residue of $\omega$ is zero.

It follows that the special-site equations (16) still apply there with some old input, and the value (15), now summed over all sites outside $S$, remains nonzero. The use of the two-dimensional system is important: it is not legitimate simply to assume that a scalar lift existed before the terminal switch.

### 3d. The third pairing supplied by (15)

Suppose $\theta$ admits the scalar two-layer Selmer lift $X_\theta$ just considered, and $\omega$ admits a two-layer lower Selmer lift $X_\omega$ with the relative prescription of §2. Then
$$
                     \operatorname{CT}(X_\theta,X_\omega)\ne0 . \tag{18}
$$
Here and below the Cassels–Tate notation on two lifts uses the ordinary alternating $3$-pairing obstruction through the $9$-torsion on the negative variety, as in fano-grid-third §5.

To verify this define $w$ on the whole absolute group as the first projective discrepancy of the chosen lift of $z$. Concretely subtract the line multiple from $R(g)z$, divide the remainder by $\lambda^3$, project modulo $z$ and divide by the residual line scalar $\alpha(g)$. The result is a cocycle with coefficients $\chi\alpha R_+$, unchanged by the scalar twist. Its value at a split Frobenius is exactly the one used in (15). Take a four-layer cochain lifting $X_\theta$ within the integral line. The discrepancy of its differential outside that line starts at order $\lambda^3$, with coefficient $w\cup p$ by the definition. After dividing the differential by $\lambda^2$, its line part cups to zero against the perpendicular $X_\omega$. Its remaining part pairs only against the residual $\omega$. Thus the global three-cocycle is, up to a common nonzero factor,
$$
                       \beta(w\cup p\cup\omega).
$$
This calculation does not require the square norm of the chosen lift of $z$ to vanish identically.

For (13) define a linear map to $\alpha L_+$ by
$$
                D(e_g^{\rm reg}\otimes m)=-p(g)m .
$$
The action on the source is the diagonal action. The cocycle rule gives
$D(hv)=hD(v)-p(h)h\,\mathrm{aug}(v)$, where the two occurrences of $h$ act in the appropriate targets. Hence $d(D\mathfrak b)=p\cup\omega$ and a global primitive is $-\beta(w\cup D\mathfrak b)$. At an old site write $\mathfrak b=dr$ with the induced trivialization. There $D\mathfrak b=d(Dr)-p\cup\mathrm{aug}(r)$. The primitive therefore agrees modulo a coboundary with $\beta(w\cup p\cup\mathrm{aug}(r))$, precisely the local trivialization obtained by integrating the lift discrepancy against the prescribed coboundary for $X_\omega$. In this calculation a change of the lower zero-cochain in its kernel layer has no effect since the projected defect already lies in the last layer. There is thus no old contribution.

At each added split site $p=0$, and $D\mathfrak b$ is unramified by the identity label. The primitive has zero invariant there. For $X_\theta$ a local Kummer four-layer lift can be taken to be the differential of a scalar multiple of $z$ whose reduction is $m_q z$: the downstairs cocycle is the coboundary with value $(p+\lambda b)z$ and the local scalar inertia reads $m_q$. Its discrepancy outside the line starts at order $\lambda^3$ and after division the local invariant against $X_\omega$ is exactly the summand of (15), up to a uniform nonzero factor. Everywhere else the computation is unramified. This proves (18).

## 4. Simultaneous control with the relaxed quotient

Use the preparation mechanism of fano-higher §§2.2–2.3 and fano-coupled §7 with the actual ordinary systems and both relaxations of §2. All gauges use the same normalized axis reading $R_0$. We explain the two changes needed to allow a quotient test without any axis condition.

On the *entire* local spaces of the quotient $R_i$ the initial gauge takes values in $E_i$ because inertia at an axis is fixed by that rotation. On the common kernel of the adjusted readings $\widehat R_h=R_h-f_hR_0$ its value is invariant in $R_{-i}$, by fano-higher §2.3 applied to this quotient. This is zero or belongs to the line of $u=e_1+e_2+e_3$. On the intersection of that common kernel with the image of the full local spaces of $M_i$ the initial gauge is zero. Indeed the three axis readings have to agree there in the quotient, while in $M_i$ their middle coordinates must be orthogonal to the three respective axes. Use arbitrary middle-valued linear combinations of adjusted readings to make the resulting gauge on $R_i$ take only invariant values and vanish on the image of the full local spaces of $M_i$. To see the factorization, extend its required value on the sum of that image and the common kernel linearly, then extend to the entire space with image in the invariant line. Its difference from $R_0$ factors through the adjusted readings. Realize this correction first in the word algebra on $M_i$, with only middle output and zero column on the bottom. It gives exactly the old bottom gauge of fano-coupled and its sign supplement on $M_i$, with the same restriction to $L_i$.

The only possible nonzero invariant $u$ in $R_{-i}$ gives a special projected class $t_u$: divide a lift of this vector in the projected two-layer module and take its connecting cocycle in $R_i$. Its restriction to $G_L$ is $f(g)u$ in the quotient. It belongs to $\mathcal Q_i^{\rm rel}$ and lifts globally one layer further in the projected system. Indeed the three-layer quotient by the stable line allows the same formula $d\widetilde u/\lambda$ with the appropriate sign. At a fresh split site use a lift in the ordinary module to get the required projected Kummer condition (division of the residual torsion), and elsewhere outside $S$ the condition is unramified. Consequently its test against every relative lower class is zero. This construction applies on every resulting twist. It is invisible to all adjusted readings, but has nonzero gauge when present.

Modulo this one possible class and inflations, the global relaxed quotient classes admit **all** independent middle marker readings. In fact if all adjusted readings vanish, the scalar localization hypothesis over $L$ gives the restriction $f(g)v$ there, with $v$ the invariant gauge value as above. Subtract the connecting class when necessary to get an inflation. We may take complements to the connecting line in the kernel of the new gauge. This retains all projected ordinary images and all inflations. Pure middle measurements can be prescribed simultaneously here and on the full modules, with the latter factoring through their projections. Conversely on the ordinary systems including the two axis-preserving relaxations, the invisible projected classes are the usual projected inflations by the axis test. The scalar marker claims for these systems follow exactly as in fano-coupled §7, including the support choice of §3c. In the scalar marker *differences* the two grades are independent. The preparation uses as many disjoint identical marker sets as required.

For the terminal commutators use
$$
            [p_0,\delta_{\rm scal}],\qquad
            [r_{e_j},\delta_{\rm mid}],\qquad
            [\delta,\delta'] ,
$$
with powers and products and with the marker differences just described. The gauge in each full local system is $P$-invariant, including the quotient and its dual submodule. Thus the proof of neutrality in fano-higher §5 applies on each pair: both gauge-commutator contractions vanish on the full spaces by invariance and disjointness, and the self-contraction vanishes from the triples. We require the resulting commutator row to vanish on the selected representatives. It already vanishes on projected quotients, because $p_0$ fixes the outer coordinates and rotations are trivial on middle modulo bottom. In the ordinary systems choose the rotation coefficients with zero total bottom displacement as specified below. Hence all the representatives in the gauge complements and the chosen lower classes are continued literally, with zero residue at every terminal site. For the connecting class use the new connecting class, whose test still vanishes. No quotient Selmer dimension has changed. The chosen lower trivializations at $S$ are retained, in particular those from (13).

Now consider any additional inflations in $\mathcal Q_i^{\rm rel}$. In an inflated quotient cocycle the linear top character on the rotations vanishes: commutation of two rotations with vectors $v,v'$ forces $v q(v')=v'q(v)$ on that character. Thus only the plus grade can have a permutation top, removable by $\bar\eta$. The rest restrict on $P$ to middle cocycles. Their rotation value is a linear map $D:\mathbf F_3^3\to E$ satisfying the permutation relation, and is defined modulo scalar multiples of identity by the coboundary of $h$. If the map is zero modulo this ambiguity, only a cyclic permutation cocycle remains, a coboundary on the regular cyclic module $E$. Restriction to $P$ detects cohomology.

For a fixed mobile functional on the projected classes take the three rotation commutators with middle outputs $m_j$ times that functional, satisfying
$$
                         \sum_j e_j\cdot m_j=0 .
$$
This gives exactly zero total displacement in the ordinary systems. Its increments against the extra inflations are, up to units, the functionals $\sum_j D(e_j)\cdot m_j$ on their rotation maps. Their common annihilator is precisely the scalar identity ambiguity. The same commutators also supply the $\eta$ entries through its middle rotation matrix $\operatorname{diag}(-1,1,0)$. **For independence of this last test**, a middle cocycle with top zero must have a rotation matrix commuting with $p_0$, since its permutation value is middle and fixed by the rotations. A nonzero multiple of the displayed diagonal does not commute with $p_0$, even after adding a scalar. Thus all the inflated entries against mobile vectors can be set as required. These changes do not affect ordinary bottom rows.

The remaining changes by commutators of two pure middle markers are unrestricted alternating changes on the quotient by inflations and the connecting line. On the relative test $\Psi_i^{\rm rel}(b,y)$ use the projections of $b,y$ into that quotient. There is no incompatibility between the following prescriptions.

1. In case $(*)$ zero the pointed row of $\eta$ on $\widetilde A$. Otherwise zero its ordinary row.
2. Prescribe the remaining ordinary middle entries modulo the bottom and fixed inflations.
3. For any of the selected homogeneous lower vectors $y$ which are being made ordinary radical vectors, zero their entire rows $\Psi_i^{\rm rel}(-,y)$.

Indeed against $\bar\eta$ and other projected actual classes the last values are already the corresponding primary values by the relative formula. Restrictions to two chosen ordinary partners are alternating by the same formula. For the remaining inflated tests use the independent rotation functionals. For the connecting line the assertion holds automatically. On complementary mobile vectors prescribe the missing entries freely by extending an alternating form. The pointed row on the axis-preserving relaxation only needs the scalar and rotation operations: its fixed inflation tests are the ordinary ones, and it has no increment from two mobile markers. Even if an additional projected class here belongs also to the larger quotient test, the pointed requirement specifies a value against $\bar\eta$ only. That projected class cannot be a new inflation modulo ordinary projected inflations, by its protected axis conditions. Thus there is no conflict.

For clarity, the scalar permutation operation used *first* in this order kills the bottom part of the chosen $\eta$ row exactly as in fano-coupled §8. The fixed $\theta$ entry when present vanishes by the original Brauer argument, since the pointed lift locally is an actual Kummer lift. In the pointed case $(*)$ guarantees the ordinary $\theta$ row is then zero. In the other case, if $\theta$ occurs it can still be kept nonzero as a row by that same argument. The simultaneous scalar alternating changes of the next section leave all these inflation rows unchanged. Every choice is of coefficients in one final commutator product; unspecified increments are computed before the remaining coefficients are chosen.

## 5. The ordinary matrices without outer asymmetry

Write $K_i$ for the bottom kernel against the lower subspace of pole zero in $S_i$, modulo torsion. Write $H_i$ for the pole image. The system with $m$ homogeneous scalar pairs has
$$
                 X_i\subset K_i,\qquad
                 \dim K_i=m+O(1),\qquad
                 \dim H_i=m+O(1).
$$
As in fano-coupled-third §6, this uses the zero projected first-lift discrepancy of the bottom at all fresh sites (the line is preserved through three layers). Explicitly one may lift a bottom cocycle by an arbitrary cochain in the two-layer line. Its defect there has identically zero pairing against a lower cocycle. At a new split site the Kummer comparison for the bottom is also in the lifted line, obtained by dividing bottom torsion. At an old place there is no contribution if the scalar is locally zero and continued with that condition, or if the lower argument is supplied with a trivialization in the lower module. This proves both the $X_i$ assertion and that all the homogeneous middle partners pair to zero against every bottom, including the special $\omega$. The upper dimension bounds follow by counting the projected and bottom parameters in the growth, independently of how many *pure* middle parameters were added. All statements concern representatives in the chosen gauges. In particular the old-data test $(*)$ persists as in fano-coupled §6.

At the stage when the $\eta$ row has been fixed, decompose
$$
          K_i=X_i\oplus K_i^{\rm old}\oplus \Theta_i ,
$$
where $\Theta_i$ is the possible line of $\theta$ and $K_i^{\rm old}$ uses zero new homogeneous scalar parameters. This decomposition is available by ordinary scalar projection before growth, and $K_i^{\rm old}$ has bounded dimension. Its restrictions to $G_L$ are independent modulo the restrictions of $X_i$. Indeed the latter have private effective antidiagonal readings at the growth sites, zero on the old scalar continuations. The only possible invisible bottom line was removed. The same $m$ scalar directions occur as the restrictions of a subspace $H_i^0\subset H_i$.

Allow alternating scalar changes on the restricted scalar sum, as in fano-coupled §8. Make the following two choices.

* On $X_i\times H_i^0$ make the matrix invertible. Its symmetric part need not be known: the determinant polynomial in freely chosen skew entries has the determinant of an alternating matrix for top homogeneous part, nonzero since $m$ is even. Every variable has degree at most two, so a nonzero evaluation exists over $\mathbf F_3$.
* On $K_i^{\rm old}\times H_i^0$ make the rows independent modulo the restriction of the possible fixed $\theta$ row. Here the two restricted scalar spaces are disjoint and $m$ is arbitrarily large. There is no effect on the preceding block. If that fixed row is zero on $H_i^0$ but nonzero somewhere else, it is nevertheless excluded from any row dependence involving $K_i^{\rm old}$ by this very choice.

Let the resulting kernel of the entire bottom against $S_i$ be
$$
             U_i,\quad\text{and also }\ \langle\theta\rangle
                      \text{ on the plus side if }(*) .
$$
That is, take a complement $U_i$ to the indicated extra line when there is one. Then $U_i$ projects injectively to $X_i$, and $d_i=\dim U_i$ is bounded independently of $m$. The injection follows from the second choice and the first bounds the dimension by $\dim K_i^{\rm old}+1$. No attempt to prescribe the $d_i$ is necessary. In particular, no asymmetry or unused pole is needed.

The weighted sum of §2 pairs $U_i$ with the opposite homogeneous space $Y_{-i}^0$ with rank $d_i$. Indeed on $X_i$ it is the nonsingular matrix of fano-coupled-third §4. On the old scalar continuation it is zero: in the designated growth blocks the latter has no antidiagonal input and its equal diagonal responses cancel against opposite homogeneous residues at identical types. In different growth blocks the homogeneous residues do not overlap. At the special operation the earlier homogeneous partners have zero preceding axis input, so there is again no retained antidiagonal response; the auxiliary diagonal types have $w=0$. The subsequent triple and terminal operations preserve the sum as in §3c. Restriction to a possible inflated scalar $p$ gives zero at all split sites. This proves the rank claim.

Choose $Y_{-i}\subset Y_{-i}^0$ of dimension $d_i$ dual to $U_i$ for that sum. If needed also choose one further independent vector $y^*_{-i}$ from $Y_{-i}^0$ annihilating $U_i$. Use the same decision $e=0$ or $1$ on inclusion of this extra vector in both grades. Set
$$
              W_i=Y_i\oplus(\mathbf F_3 y^*_i)^{e},\qquad
              q=d_++d_-+e .
$$
Choose $e$ so that $q$ has the parity of $\dim(B/T_B)$. The two ordinary dimensions modulo torsion have opposite parity by the initial preparation. Both the repeated growth and the special block preserve that difference modulo two (the latter adds one middle class in each grade). Thus the following desired radicals modulo torsion have the correct parities:
$$
\begin{array}{c|cc}
        & + & -\\ \hline
 (*)\ \mathrm{false} & \eta,\ U_+,\ W_+ & U_-,\ W_-\\
 (*)\ \mathrm{true} & \eta,\theta,\omega,\ U_+,\ W_+ & U_-,\ W_- .
\end{array}                                                       \tag{19}
$$
In particular we did not have to know the parity of a rectangular scalar rank before making the growth.

The freely chosen mobile entries of §4 now give exactly (19) and the zero relative rows on $W_\pm$ and also $\omega$ when used. For the elementary matrix argument, the proposed nonbottom radical vectors pair to zero with every bottom, and are independent modulo the bottom and fixed inflations by their distinct effective readings. Zero their remaining rows. In the quotient by the specified radical, the bottom pairs injectively into the dual of the whole quotient. Split off the nonsingular part of its restriction to itself, and pair its residual radical with complementary columns by that injection. On the remaining even-dimensional quotient use the unrestricted middle changes to make a nonsingular alternating form. This is the matrix completion in fano-coupled §8.

## 6. Lifts and the lower entries

Choose two-layer Selmer lifts of all the positive vectors of (19). Use the pointed $X_\eta$ when $(*)$ is true, and in that case also use the prescribed relative lower lift $X_\omega$. Use relative lower lifts on $W_+$ as well. For a negative residual Selmer class $b$ write
$$
                      H(X,b)=\operatorname{CT}(X,\lambda b),
$$
where the inclusion $\lambda b$ into the two-layer negative variety is understood. Its restriction against negative radical vectors gives $C_2$ and is independent of the lift. For elements of the ordinary negative grade we always work modulo torsion using its gauge complement.

By §2 the blocks
$$
                    C_2(U_+,Y_-),\quad C_2(Y_+,U_-)
$$
are invertible. Each analogous entry involving an extra $y^*$ on the middle side is zero. Also $C_2(\theta,W_-)=0$ when used, since its permutation residue is zero at split sites. In case $(*)$ we have the stronger vanishing $H(X_\omega,b)=0$ on the **entire negative bottom** by §2 and §3b–c.

We shall arrange
$$
\begin{split}
 H(X_\eta,B)&=0,\qquad H(X_\omega,B)=0\quad\text{when }\omega
                   \text{ is used},\\
 C_2(W_+,W_-)&=0\quad\text{except for }
                 C_2(y_+^*,y_-^*)=1\text{ if }e=1 .              \tag{20}
\end{split}
$$
In the first line the $\eta$ condition is always imposed. Preserve also the just specified fixed blocks and $C_2(\theta,U_-)$ when present. The nonsingular blocks will make the secondary rank exactly $q$; there is no condition on $C_2(U_+,U_-)$. In case $(*)$ let $\theta'=\theta+y_0$ with $y_0\in Y_+$ uniquely making its row zero against $U_-$. The combination is chosen before the switches, using the fixed entries. Its row against $W_-$ then vanishes by (20). Put $X_{\theta'}=X_\theta+X_{y_0}$. We shall simultaneously arrange
$$
 \operatorname{CT}(X_\eta,X_\omega)=0,\qquad
 \operatorname{CT}(X_\eta,X_{\theta'})=0,\qquad
 \operatorname{CT}(X_{\theta'},X_\omega)\ne0 .                   \tag{21}
$$
The third-layer conditions in (21) are omitted when $(*)$ fails.

There is an exceptional lift issue in (21). With the literal original residual representatives, choose
$$
                       X_\theta=N X_\eta+\lambda d .             \tag{22}
$$
Here $d$ is a negative cocycle in $\widetilde B$, since off the relaxed set $N X_\eta$ already satisfies the local conditions; use the first-layer preimage property at each such place. Its cohomology class modulo the actual $B$ is the one to be considered. If zero, take $d=0$. If nonzero but attainable modulo $B$ by a bottom class, take a bottom representative. In the remaining case the projection of $d$ modulo bottom is independent of the projections of $B$. In either of the last two cases take the chosen gauge complement by torsion subtraction, and make any cohomological equality literal by changing the lift by a coboundary in its kernel. When $d$ is bottom, including zero, $X_\theta$ is a scalar lift so (18) applies. When $d=0$ the second value in (21) with $\theta'=\theta$ is initially zero by the pointed comparison of fano-secondary-brauer §§1–3. At a fresh site with a fixed line the same fresh local argument works: take the difference from that line as the local coboundary for $\eta$, lift it further by coboundaries, and the discrepancy term in (1) of that note uses only unramified residual line data. A prime-to-three orbit is handled by restriction and corestriction.

## 7. The final simultaneous switches

Use the regular directions of fano-secondary and fano-grid-third, on a finite Galois field $L'/k$ splitting $L$ and the chosen literal positive residual representatives in (19). It is permissible to enlarge the old set for the class group at this stage. Include the old lifts and all negative representatives and tests, including $d$ when used, in separate fixed finite Chebotarev data. Do **not** require the negative representatives to split over $L'$. Every gauge inertia used in $\delta_0$ fixes $L'$ and is at a split place there: its actual reading is zero on each chosen representative separately, and hence the Frobenius reading is also zero by the transverse graph. These gauge inertias still have their normalized scalar action. The marker differences of the opposite grade used for measurements annihilate every chosen positive representative and so belong to $G_{L'}$.

One may use the normalized formula of fano-grid-third (5). For a positive lift $X$ of $x$ write $X(\delta_0)=\lambda v_X$ and subtract a coboundary to normalize to zero there. This is possible by the scalar first digit one. The normalized residual representative is
$$
                            x'=x-(\rho-1)v_X .
$$
This is still split by $L'$. Normalize linearly on lifts. On $X_\omega$ and on other lower lifts we may use lower changes, since their values are in the two-layer perpendicular. In (22) we may use $v_\theta=Nv_\eta$, since $d$ has zero reading on the gauge. In particular the normalized pair still satisfies the same literal identity and $x'_\theta=Nx'_\eta$. All the new affine lifts, with the convention of fano-grid-third (5), are Kummer locally, and the scalar change of frame on the old places is accounted for by the prism argument there. We need the pointed vanishing only at the original twist. On a bottom vector in $U_+$, the projection of $v_X$ is invariant under $P$ in $R_-$. Indeed it reads on the gauge the class $\bar X\in\mathcal Q_-^{\rm rel}$ from §2, and the gauge on that system has invariant image, including on the new connecting class. Thus for positive-sign $g$ the normalized $x'(g)$ is still bottom-valued.

The ordinary dimensions and representatives modulo torsion persist throughout the binary direction families for the same reason as in fano-coupled-third §7. The fixed gauges retain their torsion readings. Impose unchanged primary forms on the gauge complements; these are linear conditions on the binary choices by the primary switch formula. All ordinary first-layer negative tests below use literal cocycles vanishing on the gauge.

### Secondary values

The available second differences for $H(X,b)$ are
$$
            \beta\big(x'(g),b(h)\big),\qquad
                g\text{ of positive sign},\quad h\in G_{L'} ,     \tag{23}
$$
up to one common unit, by fano-secondary (5). They vanish on the specified fixed blocks $U_+\times W_-$ and $W_+\times U_-$ by the bottom assertion above, and on $\theta$ against $U_-,W_-$ when present. They vanish on $X_\omega$ against the entire bottom. To preserve the fixed entries it only remains to impose linear zero changes outside the span, as explained below.

For the row of $X_\eta$ against the negative bottom use $g$ over $p_0$ and negative scalar readings on $h$. The top is $p(g)$ regardless of the normalization. Arbitrary linear functionals on that bottom are available since there is no surviving negative inflation. Next take the sum over the two axis rotations with respective opposite middle outputs $e_1,-e_2$ times a chosen functional modulo bottom. The middle terms of $(\rho-1)v_\eta$ cancel and the remaining value is nonzero. These operations give the entire row. Against negative pure middle readings use $g\in G_L$ with positive middle marker readings separating $\omega,W_+$ as desired. This changes no row of $\eta$ and gives the whole row of $X_\omega$ modulo bottom, and every required $W_+\times W_-$ entry. In particular (20) can be prescribed.

### Third values with independent cubic coefficients

For two normalized positive lifts the available third differences are
$$
        \beta\big(x'(g),y'(g')\big)-
          \beta\big(x'(g'),y'(g)\big),
           \qquad g,g'\text{ of positive sign},                    \tag{24}
$$
up to a common unit by fano-grid-third (6). They affect no preceding second difference test. When $y_0\ne0$ the three values (21) have independent such coefficients. Indeed combine a rotation for which the normalized $\eta$ has nonzero middle coordinate with a pure middle reading of $\omega$ or of $y_0$ on $G_L$, vanishing on the other. Such a rotation exists since the two axis values of $\eta$ have opposite coefficients and a normalization adds the same coefficient to each. The normalized $\eta$ is still zero on $G_L$. Finally use two independent middle readings on $G_L$ for $y_0$ and $\omega$, zero on the other respectively and with nonzero pairing. They affect only the last entry. The positive marker differences allow these readings, since the new classes have independent mobile projections.

Suppose now that $\theta'=\theta$. There is always the cubic control of the first entry in (21), using $\omega$. The other two cubic tensors are identically zero: one uses the symmetry of $N$ in (24), the other that $N$ has image bottom and $\omega$ is lower. To describe their second differences, consider the part $N X_\eta$ of (22). For its pairing with $X_\eta$ there is no mixed quadratic term by fano-grid-third §6, including when $N X_\eta$ is not itself Selmer. For its pairing with $X_\omega$ there is likewise no mixed quadratic term. Here is a direct check. Take four-layer cochain lifts of $X_\eta,X_\omega$, the latter reducing into the perpendicular modulo $\lambda^2$. Use $\Pi\widetilde X_\eta$ for the corresponding part of the first lift. In
$$
                       E_9(d(\Pi\widetilde X_\eta)
                                       \cup\widetilde X_\omega)
$$
the derivative of $\widetilde X_\eta$ is divisible by $\lambda^2$ and the other factor is killed by $\Pi$ modulo $\lambda^2$, so the term moving $\Pi$ across vanishes. The other term uses $R(g)\Pi R(g)^{-1}-\Pi$, divisible by $\lambda^3$, hence depends only on the fixed residual cocycles and the fixed discrepancy. Its mixed difference is zero. This calculation applies to relative mixed invariants as well: use the transport prism on the *combined* Selmer pairing as in fano-grid-third §§5–6. At old places the fixed discrepancy term has no mixed prism since the residual action and cocycles are constant in the directions. At private places only one direction contributes and all mixed primitives vanish there. Equivalently perform the mixed calculation in $\mu_9$ and use invariance of the local invariant under inclusion of $\mu_3$. No local Kummer lift is needed for the separated summand $N X_\eta$.

Consequently the two relevant quadratic readings are (23) with $b=d$, for $X_\eta$ and $X_\omega$ respectively, up to the signs obtained by interchanging the two slots of the alternating pairing.

* When $d=0$ both mixed readings vanish. Retain their initial values, zero and nonzero respectively by the pointed comparison and (18).
* When $d$ is bottom but nonzero modulo $B$, retain the last value, nonzero by (18). For the other entry use the permutation against a negative scalar marker distinguishing $d$ from the ordinary negative bottom. This is possible by the injective restricted scalar test on the relaxed negative bottom. It may change the row against negative classes outside the bottom, but these entries can all be reset by the rotation tests without further change on $d$.
* Otherwise the mobile projection of $d$ is independent modulo the mobile projections of $B$. Use pure negative middle marker differences isolating this additional functional. Together with the two rotations for $\eta$ and a positive $G_L$ marker for $\omega$ they give both remaining entries, independently of the preceding ordinary rows.

Thus all the required nonzero or zero targets of (21) are attainable in the mixed spans, or already correct at the origin and preserved.

### Joint extraction

For completeness, use the mixed coefficient selection of fano-secondary §§5–6 and fano-grid-third §6 on these finite lists. Second differences are prescribed by a conjugated private inertia of an earlier direction commuted with $h\in G_{L'}$, third differences by a pair of conjugated private inertias of earlier directions. In each later choice include balancing sites of the old gauge Frobenius, with total count zero modulo three, to remove the common primitive readings. The corresponding evaluations are exactly (23) and (24) on their assigned slots. These commutators leave old data fixed and have zero value on earlier regular directions. In particular the cubic-target commutators induce no mixed coefficient on the quadratic-target list: in that primitive evaluation the old negative cocycle reads zero on both private inertias. Include prescribed zero mixed coefficients on all unneeded pairs for the quadratic list. Do not require any control of quadratic coefficients on outputs with independent cubic terms.

In more detail, the output coordinates not assigned to the cubic list have degree at most two on binary choices by the preceding formulas. Every second difference is in the stated joint span, and every specified value in that span can occur on disjoint diagonal arrays. All linear projections annihilating the span can be retained at their initial values by linear zero conditions, together with the unchanged primary tests. Choose many disjoint diagonal pairs in two direction blocks for each basis vector of the quadratic output, and diagonal triples across three blocks for each independent cubic output. A Fourier character involving a cubic output has mean tending to zero by three block differences: on a nonzero diagonal a positive fixed proportion of independent binary differences is nonzero in all three inputs, giving exponential decay of the product of the corresponding absolute means. A character involving only a nonzero quadratic output and lower conditions is handled by two differences. The probability of satisfying all linear zero conditions stays bounded below independently of the sizes by applying the binary cube nonzero polynomial bound to $\prod_j(1-\ell_j^2)$, nonzero at zero. Fourier inversion therefore gives one binary choice simultaneously realizing the targets. This includes the entries prescribed unchanged. The argument does not require independent control of any unknown pure one-direction coefficients.

## 8. Passing from the matrices to the point

Use $U,V$ for the finite three-primary Tate–Shafarevich groups on the positive and negative varieties. Let $r_A,r_B$ be the dimensions of the images of the two primary radicals. By fano-coupled §10, $r_A\equiv r_B\bmod2$. The secondary pairing factors through those two images. Its rank $q$ gives $r_B=q$. In the first row of (19) this forces $r_A=q$, so the zero row of $\eta$ means that $\eta$ is Kummer.

In the second row the kernel in the positive radical is spanned by $\eta,\theta',\omega$. Its image therefore has dimension $r_A-q\in\{0,2\}$. For an element in this kernel its two-layer lift in $V[3]$ is orthogonal to the radical of the restricted pairing on $V[\lambda]$. By adding an element of $V[\lambda]$ one can make it orthogonal to all of $V[\lambda]$: divide by the radical and use nondegeneracy of the resulting alternating pairing. Lifts with this property define an alternating pairing on the image of the kernel since changing a lift by $V[\lambda]$ then pairs trivially with every other such lift. Indeed $\lambda$ carries the lift to the given element of $U$ up to the fixed sign. A zero image in $U$ means the lift itself belongs to $V[\lambda]$. The prescribed lifts of $\eta,\omega$ already have the orthogonality property by (20). Correcting the lift of $\theta'$ does not change any values in (21). Thus (21) makes this image two-dimensional with nondegenerate alternating pairing, and $\eta$ pairs to zero with its generators. Its image is zero. The Kummer condition follows, and the Fano and surface arguments give the point subject to the hypotheses in §1.
