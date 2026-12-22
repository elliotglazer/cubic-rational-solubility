# A third-neighbor variation and a length-five test

Proof for audit, 22 December 2026. Retain the notation and hypotheses of fano-grid-scalar, including the old repetition, with
$$
                   t=0,\qquad \theta_3\ne0 .
$$
The column $b_{3,Z_3}$ may be inner. Assume the ordinary marked controls, the existing secondary controls, and fano-jet-general for the gauge-normalized classes on the first three lattices. Under these hypotheses we get the point conclusion provided
$$
                      dZ\notin\operatorname{rad}\mathcal C_D .    \tag{1}
$$
Here nonmembership includes failure of the Selmer condition. This is the old test of fano-grid-shared. Some parts below hold without (1) and the remaining issue is made explicit.

## 1. The ordinary target, no growth

Use no common free pair, so $\Sigma_{A_2}=0$ modulo gauge. We arrange $\dim C$ even. Write $\Delta=\dim R_*-\dim Q_*$, with $R_*,Q_*$ as in fano-grid-scalar §3; this is an even integer. We want
$$
   \operatorname{rad}\mathcal C_C=0,\qquad
   \operatorname{rad}\mathcal C_D=\langle dH\rangle\oplus R' Z ,
                    \qquad \dim R'=r\ \text{even}.                \tag{2}
$$
If $\Delta<0$, (1) and (5) of that note give $r=0$ and there is nothing further to do. Thus assume $\Delta\ge0$. We will use $m+b$ odd and
$$
                              r=\Delta+2.
$$
This is one more than the generic target in that note. Here is a way of imposing the extra direction without inserting a new pure $H$ radical.

Include among the inert blocks an extra triple on one axis with identical ray and prescribed old data. Take a character $q$ supported to order one on that triple, locally zero on all original old places and zero on the other inert sites. 

Take another disjoint matching triple. Thus $q\in W_0$, independent of $d$, and $qH,qZ$ are admissible. The pure middle witness with equal opposite residues at one site of each of the two triples, in the direction of that axis, is admissible with all other residues zero and zero original localizations, by the ray condition. The normalized fixed block (2) of fano-grid-scalar gives
$$
     \mathcal C_D(qH,Y_0)\ne0,\qquad
     \mathcal C_D(eZ,Y_0)=0
        \quad\text{for all pure } eZ ,
$$
where $Y_0$ denotes this witness. These assertions persist under the split observations and all the allowed terminal wedges, since the second column on $Z$ is scalar, the second mixed columns vanish on every new split site, and all the middle and plane wedges act separately.

Write $L$ for the row map of fano-grid-scalar §3. After the marked row has been made zero we have
$$
             L(q)(q)=0,\qquad
             L(d)(q)=0\quad\text{when }d\in R .
$$
Indeed compare the cross entries $\mathcal C_D(qZ,qH)$ and $\mathcal C_D(qH,qZ)$, or $\mathcal C_D(dZ,qH)$ and $\mathcal C_D(dH,qZ)$ respectively. Their differences have no global correction because the plane first digit is scalar. At the original places $q$ vanishes. At all fresh split sites $\delta=0$. At the inert supports the difference is the common unit times $\delta(\mathrm{Fr})$ times the product of the two normalized scalar readings, as in fano-grid-reciprocity §6. Only the triple contributes and its three contributions coincide. The first comparison gives twice the tested value by alternation; in the second the subtracted entry is zero because $dH$ is radical. This proves both assertions.

We can therefore prescribe $\omega(-,q)$, with $\omega(d,-)=0$, to make the entire $q$ column of $L$ zero. Indeed the evaluation then only asks for an arbitrary functional of $R$ vanishing on $R\cap\langle d,q\rangle$. Use all remaining variations on $W/\langle d,q\rangle$.

For clarity let $s'=\dim(R\cap\langle d,q\rangle)$ and let $i'$ be the nullity of the row map there. We have $i'\le1$ by (1), since if $d\in R$ its row is nonzero. After eliminating these fixed rows, the remaining rectangular variation is on the image of $R$ modulo $d,q$ against the annihilator of the fixed rows in $Q/\langle d,q\rangle$. The row dimension minus the column dimension is
$$
                (\dim R-s')-(\dim Q-2-s'+i')=\Delta+2-i'\ge1.
$$
The same projective union bound as in fano-grid-scalar §3 gives full column rank with probability at least one half. Thus $\dim R'=\Delta+2$ as required.

There are no other necessary pure plane candidates. For a radical vector whose $H$ coefficient belongs to $\langle d,q\rangle$, the witness $Y_0$ forces the $q$ coefficient to vanish, leaving just a pure $Z$ term modulo $dH$. All other vectors have rank one or two modulo $\langle d,q\rangle$ and the incidence estimate from fano-grid-scalar §3 applies verbatim (a change of one in these codimensions costs only bounded factors). The full rank against the middle on every line except $Z$ is retained. Finally $\dim D=5(m+b)$ is odd, so simultaneous negative completion on $C,D$ proves (2). It does not require any simultaneous nonsingularity on the opposite grade of $J_3$.

## 2. The first nontrivial lift on the third lattice

Use the finite notation of fano-grid-finite. Since $\ker f_2=0$, $g_2$ is surjective. Every $e\in R'$ gives finite elements
$$
           eZ=f_2 a_e,\qquad a_e=g_2 b_e,\qquad eZ=-3b_e .
$$
Here $a_e$ is unique and killed by three. As in fano-grid-scalar §5, the cut on ordinary $H_3$ gives a positive first class $Y_e$ on $J_3$ with $Z_3$ coordinate $e$ and finite image $s b_e$. There is no surviving positive third-neighbor middle term since its column from the plane is zero, the inert cuts kill every trivial character obeying those local conditions, and the ordinary split preparations on the middle are invertible. Thus any two positive classes with that same coordinate differ by pure $H_3$. Every such difference pairs trivially with $Y_{e'}$ for $e'\in R'$ by adjunction, since $\bar s$ kills $H_3$. Restrict all choices of $Y_e$ to the annihilator of the pure $H_3$ space. The transferred lifts belong to this annihilator. Within it the pairing is well defined and equals
$$
    \mathcal C_{A_3}(Y_e,Y_{e'})
         =\pm\langle b_e,-3b_{e'}\rangle
         =\pm\langle a_e,a_{e'}\rangle.                             \tag{3}
$$
Indeed the differences are then also in the annihilator, so pair trivially against one another.

The first digit $\theta_3$ supplies the literal block $Z_3\to H_3$ on this plane, zero on the first two neighboring lattices. Use the ordinary recorded observations of fano-grid-height §7 and fano-grid-reciprocity §4. To verify their scope, the two earlier plane blocks are scalar on the line-and-sign kernel. $\theta_3$ is nonzero on this kernel, by its negative sign. After projection away from the full middle block and onto the correct sign, subtracting the common scalar first digit gives exactly the required nilpotent block. Record its values on a spanning list of scalar readings of the pre-observation $W$, using enough zero-output triangular observations before the terminal adjustments. Adjusted readings detect the full scalar space on the gauge complement: over the split field any missed character is scalar times the first-digit character $c$, which is removed by the gauge, and there is no negative inflation from the rotations.

The resulting commutator of a recorded element with an ordinary scalar reading supplies an arbitrary elementary wedge on the $Z_3$ projections, with no earlier ordinary change. In particular it pairs a $Z_3$ reading on $Y_e$ with another such reading, and it has zero contribution against every pure $H_3$. This leaves the above annihilator unchanged. The marked relative entries on $J_1$ are unchanged, since the recorded blocks there are zero, including on its relaxed scalar system. Thus (3) can be made nonsingular on $R'$, of even dimension. This conclusion survives the secondary changes on the earlier lattices by preserving both the third ordinary matrix and the $Z_3$ projection as in fano-grid-scalar §5. During the temporary gauge change of fano-omitted-axis §11 the same projection argument applies to every $e$ rather than only to $d$.

For the finite consequence, $f_2(A_2[3])=\ker g_2\cap f_2 A_2$ by the opposite composite identity. Thus $\dim A_2[3]\le r+1$ by (2). It is even by the perfect alternating form, so equality with $r$ is forced by (3). The $a_e$ span $A_2[3]$ and their restriction is nonsingular, forcing $3A_2=0$. In particular
$$
                       9B_1=0,\qquad A_2=\{a_e:e\in R'\}.        \tag{4}
$$
The first assertion uses $p:B_1\to A_2$ and the reverse map $p^*$ with composite $-3$.

## 3. The remaining tests

Use the complete secondary preparation of fano-grid-finite §2, justified as for fano-grid-scalar §5. It applies because (2) has no pure $H$ direction other than $dH$ and the pure $Z$ part never enlarges that projection. Obtain
$$
              g_1 X=x,\qquad X\in3B_1,\qquad x\in9A_1.
$$
Here $X$ is the actual finite image of the two-layer lift preserving the original bottom coefficient. In particular $x$ admits a length-five Selmer lift. One can arrange that this lift reduces to the actual two-layer cocycle $X$: choose a preimage under $-3$ in $B_1$, and then a preimage under $f_1$ since $B_1=\ker g_1\oplus f_1 A_1$ and $\ker g_1$ is killed by three. Adjust Selmer lifts by divisions of rational points and coboundaries. This is compatible with the indicated grades since the composition from that preimage to $B_1$ is a power of $\lambda$ of odd degree three.

For $W\in B_1$ use $pW=a_e$ in (4). Its length-four projection is
$$
               g_1(-3W)=g_1p^*pW=m_2 f_2 pW=m_2(eZ)=e v,          \tag{5}
$$
in the finite group, with $m_2:B_2\to A_1$ the reverse neighbor map. This uses the integral equality of the common multiplication maps. On actual first-layer cocycles $m_2(eZ)=ev$ literally in the chosen bases. The latter is automatically Selmer for **all** $e\in R'$ even if no $W$ gives that $e$.

The length-five obstruction of the chosen lift against $ev$ in (5) is therefore, up to a common unit,
$$
                          \langle X,W\rangle_{B_1}.
$$
Indeed if the finite lift is $a\in A_1$ with $\lambda^3a=X$, pair $a$ against $\lambda^3W$ and use adjunction three times. It suffices to kill the length-five obstruction against $ev$ on $R'$. By (1), $R'$ has zero intersection with $\langle d\rangle$.

Apply fano-jet-general with $n=5$, splitting field just $K=k(\mu_3)$ for the residual modules of $J_1,J_2,J_3$, and the initial gauge inertia for its $\delta$ (distinct from our diagonal discrepancy). In all three modules the gauge complements have zero reading there. The old data include the elementary rotation field, so each new split site fixes every line. In the notation of formula (1) there the changes on the indicated tests are the alternating tensors
$$
                           \pm d\wedge e .
$$
Here the coefficient form pairs $u,v$ nontrivially, and the middle coordinate is orthogonal to $v$. Restriction to $G_K$ is faithful on the scalar characters. These tensors are consequently independent on a basis of $R'$.

In using the lower-output provision of that result impose the following:

1. Preserve all first Selmer spaces and ordinary matrices above, including (3) on the third lattice, by retaining their gauge complements and their ordinary pairing values. This uses boundedly many earlier outputs. The old projection of (3) is literal on gauge complements: its fixed representatives in the pure plane remain in the annihilator of the pure $H_3$ space, and the latter is unchanged by the projected scalar inverse.
2. Keep the lower errors of the length-five lift zero, and on every old place retain its two-layer localization up to scalar transport. This last request only concerns finitely many local first corrections. In the path calculation of fano-jet-general §6, those coordinates have degree at most two, and could equally be imposed in addition to the ordinary local Kummer equations. More explicitly, specify only the $v$-coefficient of the kernel layer there, measured as a residual local character difference. It is a well-defined coordinate after imposing the residual and degree-two equations: the differential in that coordinate is fixed since $x_v=0$, and the change of scalar transport has zero $v$ entry. Use a linear extension to the projected cochains at the first error grade as for the other old local equations. This has bounded degree below the length-five output. It is zero at the origin.

For completeness, the second condition also preserves the transfer to the original fivefold, even after use of omitted-axis sites earlier. Let $X_{\rm new}$ denote the two-layer reduction of the new lift. By fano-omitted-axis §9 the difference between its transfer and the transfer from $X$ is a bottom character $\nu z_0$, with $\nu$ an ordinary character of $k$. By condition 2 this character is zero locally at all old sites. At a fresh site the older transfer vanishes on Frobenius: it equals $\eta$ modulo a residual coboundary, and this prime splits the line field. The new bottom character satisfies the scalar graph since the new first Kummer on the original lattice has scalar first digit there in the bottom column, with no off-line entry. 

Indeed the new Frobenii read gauge inertia on the old representation through that digit. The new local class is pure bottom at an everywhere line-split prime, so its inertia determines a pure bottom torsion point by scalar inertia and its Frobenius reading is exactly the corresponding digit. Use the scalar inverse in fano-jet-general §2, with the ordinary sign included among its finite modules. The zero-old-localization condition and this graph force $\nu=0$: the graph on the raw source readings is invertible and the old correction has zero old projection against this strict system. Equivalently apply the residue continuation to the scalar system with zero old local condition. Its old space vanishes by the scalar class-group choice at the old set, and its new space is the same.

With these lower requirements the length-five tests are killed simultaneously. By (4)–(5), preserved by condition 1, they exhaust all pairings against $B_1$ of the new two-layer lift. It is therefore globally Kummer, giving the original point conclusion by the preceding transfer.

**Boundary.** When $dZ$ is forced the tests $d\wedge e$ miss the possible length-five functional against $dv$. Neither the finite comparison nor the ordinary jets here supply that functional. In this situation the extra-column parity step in §1 also needs reconsideration, since $i'$ there need not be bounded by one. The note does not assert a solution in the forced case.
