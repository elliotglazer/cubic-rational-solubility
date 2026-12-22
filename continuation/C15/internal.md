# Removing the internal-$g$ defect from a signed quadratic tangent at three

**General version.** Section 6 gives a shorter proof for all unequal unit-coefficient spaces over both $K,K(i)$, without any descent of the initial comparison. It uses §§2–4 only for the pure trial transfer, torsion entries and unramified restriction, and the root-line calculation of C29/border.md §6. The explicit smooth-point computation below is an independent verification of the norm step for the signed cases.

Use the internal orientation of wild.md, with two deep gaps at least six in the integral $\lambda$-valuation, $\alpha=\rho=0,\ \beta\ne0$ spanning the unramified line $U$, and all finite differences cubes at $K=\mathbf Q_3(\zeta)$. Here $e,g$ span the two inner axes. Write $H=K(i)$, $i^2=-1$. Suppose the old comparison comes from the original quadratic direction field $D_0$ with $H=D_0 K$, before taking the sign extension. Explicitly, we require that the scalar class $C$ and the odd cochains $y,Y$ in aone:compare are invariant **in cube coordinates** under the involution fixing $D_0$. This is the restriction of the odd character condition since $\alpha=0$ and $Y$ is an odd character here. The involution sends $\lambda$ to $-\lambda$ and $i$ to $si$, $s=1$ or $-1$. We also require the pure two-letter assertion in wild.md on the inner $g$ direction over $H$ and its unramified cubic extension. Its proof there uses the gap estimates on inertia and the common scalar inner coefficient, which are unchanged by this extension.

Suppose $D=\mathscr D_H(C)\ne D'=\mathscr D_H(-C)$ and the first spaces of wild.md apply. The old comparison can be replaced by one at $C=0$, with $y=Y=Z=W=0$, preserving the local invariant in aone:four for $\beta$. At $C=0$ all axes have the same first space. This claim concerns the change of the local fourth value. It does not impose the scalar coefficient in the original tangent construction. For coefficients with $D=D'$ the preceding method of wild.md already requires no missing $f$-axis argument.

## 1. Which odd characters occur

The scalar class $C$ is a unit, since it pairs trivially with the unramified $\beta$. The first space on the threefold is $eD\oplus gD\oplus fD'$. Thus after division of the two-letter trial with zero first letter, $y\in D\cap D'$ and $Y\in D$. We use the following finite facts over $H$, checked by internal_check.py using the exact scalar enumeration of checks/scalar-plane.py.

In every signed unit case with $D\ne D'$ one has
$$
           C=[1+3A],\quad 0\ne\bar A\in\mathbf F_9,\qquad
           D\cap D'=\langle C,U\rangle,\qquad
           (D\cap D')^+=\langle C\rangle .
$$
Here $+$ denotes the fixed part in cube coordinates. In particular $y$ is a multiple of $\tau=\pm C$. For $s=1$ there are six exceptional coefficients. Three have $D^+=\langle C\rangle$, and three have $D=\mathcal U_2$, the full image of units of depth at least two. For the latter three the map
$$
                     w\longmapsto w+(\bar A-1)w^3               \tag{1}
$$
is bijective on $\mathbf F_9$. For $s=-1$ there are two exceptional coefficients. One has $D^+=\langle C\rangle$. In the remaining case $C$ is already defined over $K$, and the part of $D^+$ fixed by $\operatorname{Gal}(H/K)$ is exactly $\langle C\rangle$. The script tests all unit coefficients in the signed fixed spaces before imposing $D\ne D'$. Its only inputs are the first scalar spaces and the two conjugations.

## 2. Killing the extra $Y$ on the fourth test

Let $F/H$ be the unramified cubic extension. If $D=\mathcal U_2$ and (1) is bijective then
$$
                    D=N_{F/H}\mathscr D_F(C).                    \tag{2}
$$
Here norm means the norm on cube classes. The inclusion from right to left is local Kummer transfer. To see surjectivity, use $z^3=(1+3A)t(t-1)$, residue $x=a^3$ with $a\notin\mathbf F_3$, and $z=[a(a-1)]$ using Teichmüller lifts in the unramified subfield. The derivative in $t$ is a unit, so there is a lift with $t=[x](1+3b)$ and
$$
          \bar b=-\frac{\bar A(x-1)+a^2-a}{2x-1}
                  =w+(\bar A-1)w^3,\qquad w=\frac{a-1}{a+1}.
$$
Indeed $[x]-1-[x-1]=3([a]^2-[a])\bmod9$, by cubing $[a]-1$, which gives precisely the indicated extra term. Modulo cubes the depth-two digit of the norm is $\operatorname{Tr}_{\mathbf F_{729}/\mathbf F_9}(\bar b)$. The trace of $w$ can be arbitrary since only $\mathbf F_3$ is excluded and each trace fibre has 81 elements. Equation (1) now supplies the entire depth-two digit. The remaining line is given by the unramified line of $F$ whose norm is the unramified line of $H$. In last-unit coordinates this follows by transitivity of residue trace, taking a digit with nonzero absolute trace. Unit coefficients have this line in their scalar first spaces by unit evaluations and local duality. This proves (2).

For $Y_0\in D$, let $N_\beta(Y_0)$ denote the change of aone:four under adding $\lambda$ times a pure two-letter $gY_0$ trial on the threefold and a matching scalar trial. Up to the fixed sign this is exactly the pairing of $\beta$ with the third $g$ difference of the two continuations, as in the final paragraph of wild.md. Here $\alpha=0$, the bottom $g$ against the top change contributes a cup of two scalar first classes, and the remaining top test is $-g\beta$. Local isotropy and purity make this a well-defined linear functional.

Under (2) this functional is zero on all $D$. Take an actual matched two-letter trial above a norm preimage over $F$, continue it, and corestrict both towers. The first two $g$ columns agree with the scalar and the third $g$ difference transfers by the ordinary character corestriction. In detail, the lower plane discrepancies vanish, the lower middle is zero, and the only possible second action entry on the leading $g$-term contributing to the third $g$-term is the scalar entry since $D_{gg}=0$. Equivalently take the sum over cosets using the same coset representatives and the same divisions in the two Kummer transfers. The cup with $\beta$ is then zero by restriction of $\beta$ to $F$. In the last $s=-1$ case the functional vanishes on the anti-invariant part for $H/K$ instead, by equivariance of the signed data over $K$, invariance of $\beta$ and invariance of the local Brauer invariant. The spaces on both scalar and Picard towers are preserved since $C$ is from $K$.

We may therefore remove the extra part of $Y$ by a matched two-letter trial with no change of fourth invariant. This leaves $y=a\tau,\ Y=b_0\tau$ for some $a,b_0\in\mathbf F_3$.

## 3. The two torsion contributions are units

On the sign group write the threefold action as $q_C R$, with scalar $q_C$, and $R=I+\lambda^2 R_2+\lambda^3 R_3\bmod\lambda^4$, since the first normalized digit vanishes. The last two displayed coefficients are characters. We use that the entries $(R_3)_{gf},(R_3)_{gg}$ are units **as cube classes**, meaning valuation zero modulo three. It suffices to check this over $K$. At the coefficient zero the scalar expansion is $q_0=1+\lambda^2q_2+\lambda^3q_3\bmod\lambda^4$, and the first condition is $D_*^3$, $D_*=\langle[\zeta],U\rangle$. Use orthogonal lifts as in the graph and the common norm-one normalization. The two classes $j/\lambda^2$, $j=f,g$, are rational over $K$. Their two-letter Kummers have first column $q_2 j+R_2j$ and second column $q_3 j+R_3j$.

Pair each with the pure two-letter $g\beta$ trial. Only its $g$-coordinate contributes. For $j=g$ subtract the scalar pairing with the corresponding $q_2+\lambda q_3$, since $(R_2)_{gg}=0$. This shows $\beta$ annihilates $(R_3)_{gg}$. For $j=f$, the first $g$-coordinate is a multiple of $\beta$. Subtract the corresponding multiple of the scalar $\beta$ lift from the $g$-coordinate. Its second letter pairs trivially with $\beta$ by the local order-one isotropy identity, equivalently the alternating form $S_0$ of C29/wild.md §1. This shows $\beta$ annihilates $(R_3)_{gf}$ also. Since $\beta$ is nonzero unramified, both assertions about valuation follow. Orthogonality here needs no first-order change of the plane metric, since the two plane signs agree and the $g$-trial is pure.

## 4. The unramified restriction argument

Restrict the old towers to $F$, where $\beta=0$. For the edge in aone:unramchange the top readings of $X_v$ on inertia are already unit characters. The middle is immaterial since $x_\beta$ has zero middle and $\alpha=0$. Only the bottom $g$ remains to check. In the notation of aone:four this is, up to the reduced unit and orientation, the fourth $g$ difference of the threefold and the scalar, since $\eta_d=0$.

First remove the second $f,g$ terms by subtracting $\lambda$ times the corresponding divided first-kernel torsions. This does not change the bottom $g$ by a nonunit. Indeed the second normalized entries from $f,g$ to the plane vanish on $F$ because the only off-diagonal one is a multiple of $\beta$. The change at the fourth $g$ letter is a combination of the two units of §3 by direct division of $q_C R-1$ by $\lambda$. A second middle correction is allowed. The remaining scalar and threefold towers are divisible twice by $\lambda$ since their displayed first two letters are zero. Their divided first planes agree. Pair the divided two-letter threefold Kummer with a pure two-letter $g$ trial over a generator of the **new** unramified line at $F$, and subtract the scalar pairing with its divided $g$ coordinate. The first action on this axis is scalar and decoupled. The order-one identity shows the remaining second $g$ difference is annihilated by this unramified generator, hence is a unit too.

For $C=0$ one has a comparison with $y=Y=Z=W=0$: over $\mathbf Q_3$ the additive scalar and plane spaces are full, the opposite first middle contains $e\beta$, and the second plane letters of an actual lift over $e\beta$ are additive characters. Subtract pure plane first Kummers to clear them, and multiply by $\lambda$. This is the argument of C18/paired-delta.md. The preceding restriction calculation applies with zero torsion adjustments. Therefore the difference of the two $X_v$'s has unit top and unit bottom $g$ on inertia over $F$. The edge of $[x_\beta\cup\Delta X_v]$ is zero by exactly the proof of aone:unramchange: the action on the paired bottom $g$ adds only a multiple of the top $f$, and a unit has zero class in inertia coinvariants. This comparison does not divide an invariant by three. It proves the stated preservation of the local fourth value.

The scope of §§1–4 is the signed quadratic-direction case at $K(i)$. The $K$ argument and the coefficients with nonzero first digit are treated separately in C29/border.md §§5–6. The next argument allows the remaining coefficients without a signed descent of the original comparison.

## 5. Two successive restrictions remove the sign hypothesis for depth-two coefficients

Keep $H=K(i)$ and all the local arithmetic hypotheses of the introduction except for the old descent of $C,y,Y$. Write $C=[1+3A]+dU_0$, where $A$ is a Teichmüller lift from $\mathbf F_9$, $d\in\mathbf F_3$, and $U_0=[1+3\lambda]$. This covers all coefficient classes without first unit digit. Assume $D\ne D'$. If $A\ne0$, the same enumeration in internal_check.py gives $D\cap D'=\langle C,U_0\rangle$. Hence $y$ is a multiple of $\tau$ **after unramified cubic restriction**. This is all that §4 needs. The remaining issue is the contribution of $Y$.

Write $c(Y)$ for the third $g$ difference over a matched pure trial as in §2. It is a character and is well-defined modulo $D$ by local Kummer isotropy. This also follows by subtracting matched second letters and adding pure two-letter trials multiplied by $\lambda$ when the scalar second letters change. We prove that $c(Y)$ is a unit. In $F/H$ unramified cubic, the class $U_0$ disappears, so the scalar is isomorphic to the twist by $1+3A$. Use that isomorphism on the two towers. A common change of frame acts identically on the first two $g$ letters and leaves their third difference unchanged. In particular to check the valuation of $c(Y)$ it suffices to pair the restricted difference with a generator $U_F$ of the **new** unramified line. This does not assert injectivity on Brauer groups.

The involution $\iota$ fixing the unramified subfield and negating $\lambda$ now preserves the coefficient on $F$ and the signed comparison data. Thus $Y|_F$ splits into its two eigenspaces in cube coordinates. The anti-invariant summand contributes zero to the pairing with $U_F$. Indeed the two $g$ entries three and one have the same sign and the unramified class $U_F$ is anti-invariant in cube coordinates. The Hilbert invariant under $\iota$ is negated in those coordinates, so two anti-invariant inputs pair to zero. Equivalently the ordinary pairing of an additive test against an additive third difference is zero after descent and restriction. This argument uses only the transformed coefficient, not descent of $Y$ itself.

The invariant summand of $Y|_F$ is a unit with zero first digit, and its depth-two digit is in $\mathbf F_9$, since $Y$ was defined over $H$ and $\iota$ preserves $H$. Every such class is a norm from $\mathscr D_{F'}(C)$, with $F'/F$ another unramified cubic. To see this, repeat the smooth-point calculation of §2 in $F'$ with $w$ of arbitrary trace down to $\mathbf F_{729}$. The image of (1) on $\mathbf F_{729}$ contains $\mathbf F_9$, including when it fails to be surjective. Indeed if $1-\bar A$ is zero or a nonsquare in $\mathbf F_9$, then it has no nonzero square root in the odd-degree extension and the map is invertible. Otherwise, writing $b^2=1-\bar A,\ b\in\mathbf F_9^\times$, multiplication by $b$ identifies its image with the absolute trace kernel, since
$$
                      b(w+(\bar A-1)w^3)=bw-(bw)^3.
$$
Every $\mathbf F_9$-constant has zero absolute trace in $\mathbf F_{729}$, by the relative degree three. The remaining last-unit line is again supplied by norm of a last-unit generator. This proves the norm assertion. The corestriction of matched pure trials from $F'$ as in §2 now annihilates $U_F$ since it becomes zero on $F'$. The pure trial over $F'$ uses the same inner disk argument of wild.md, valid under unramified extension. Both parts of $Y|_F$ therefore have third difference a unit. The valuation of a restricted class is unchanged, and this proves the assertion about $c(Y)$ over $H$.

Consequently $Y$ can be removed by the matched pure trial without changing the fourth invariant. In §4 the extra $U_0$-part of $y$ is already zero over $F$, and the same proof applies. If $A=0$, $C$ is one of the two nonzero unramified coefficients; the restriction and corestriction argument from $K$ for $x_\beta$ in C29/border.md §5 applies. Alternatively one can first average the old comparison over $\operatorname{Gal}(H/K)$. Choose the representative of that involution in $G_K$ killing the unramified $\beta,\tau$. The two comparisons have the same residual mark. The class of their difference at the next letter is anti-invariant since the square of the representative is inner and its mark value is zero. Pairing with invariant $x_\beta$ gives zero. Averaging therefore preserves the fourth test and makes $y$ invariant. In this case $(D\cap D')^{\operatorname{Gal}(H/K)}=U$, checked in internal_check.py, so the same proof goes through with $y|_F=0$.

Combining this with C29/border.md §6.1 covers every unit $C$ with distinct $D,D'$ at the internal depth-six comparison at $K(i)$, under the indicated first-space and pure inner two-letter input. No extra lower-point parameter or global twist is used by this local replacement.

## 6. Unified norm argument

In this section $H=K$ or $K(i)$, $F/H$ is unramified cubic, and $D_L=\mathscr D_L(C)$ for an unramified field $L$ above $H$. Retain the first spaces and pure inner two-letter lifts over these fields, and assume $\beta\ne0$ unramified, $\alpha=\rho=0$. No old signed descent is required. The script internal_check.py verifies that for each unit $C\notin U$ with $D_H\ne\mathscr D_H(-C)$, one has $D_H\cap\mathscr D_H(-C)=\langle C,U\rangle$. For $C\in U$ with unequal spaces, the fixed part of that intersection over $K$ is $U$. There are two unequal coefficients over $K$ and 182 over $K(i)$. Thus $y|_F$ is a multiple of $\tau|_F$, after the averaging in §5 in the case $C\in U$.

The norm observation in this paragraph is due to C29. For any unramified cubic $L'/L$, local Kummer duality and the projection formula give
$$
                     N_{L'/L}D_{L'}=(\operatorname{res}^{-1}D_{L'})^\perp .
$$
If $C$ has nonzero first unit digit, $D_L$ projects onto the entire first digit with kernel the unramified line, as in C29/border.md §6.1. Hence $\operatorname{res}^{-1}D_{L'}=D_L$, by subtracting a class with the same first digit and using injectivity of restriction on the second residue digit. Thus all of $D_L$ is a norm. If $C$ has zero first digit, the first digits of $D_L$ span the root line of $t^2=1+\bar c_2$, or zero if there is no nonzero root, where $C=[1+\lambda^2 c_2+\cdots]$. This follows directly by lifting at the critical residue as in C29/border.md §6.2. That line is unchanged in an odd-degree residue extension. It follows that
$$
         \operatorname{res}^{-1}D_{L'}\subset D_L+\mathcal U_2(L),
       \qquad N_{L'/L}D_{L'}\supset D_L\cap\mathcal U_2(L).
$$
Indeed valuation is unchanged, and after subtracting a matching first digit only units of depth two remain. Their space $\mathcal U_2(L)$ is Lagrangian by the same root calculation and dimension for the coefficient $4=1-\lambda^2$.

With nonzero first digit apply the norm assertion at $L=H,L'=F$. Every $Y$ can be removed without changing the fourth invariant by the pure trial transfer in §2. With zero first digit apply it at $L=F$ and $L'/F$ unramified cubic. Over $F$ the coefficient is invariant under the signed involution of §5. The fixed part of $Y|_F$ in cube coordinates has depth at least two and hence is a norm. Its opposite part contributes zero against $U_F$ by equivariance. This proves unit valuation of $c(Y)$ over $H$, exactly as in §5, so again $Y$ may be removed. Now apply the torsion and restriction argument of §§3–4. This covers all the unequal first spaces by one method. There is no inference that a zero invariant after degree-three restriction alone forces the original invariant to be zero.
