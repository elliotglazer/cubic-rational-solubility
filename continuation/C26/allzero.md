# An extra middle condition excludes the second upper direction

> **Rank qualification.** The local and primary calculations alone do not prove the rank-eight alternative. Read [the correction and residual alternatives](../C26/rankeight.md) and [the rank model in §6](../C10/allzero.md) before using any passage from a Selmer lift to a point. The higher-rank implications require the stated extra rank input.

This is the matrix and lifting part of the construction discussed with C10. It uses odd.md, fiveprimary.md and the local calculations C10/denomeighteen.md, with the same geometric and analytic inputs. It concerns the denominator branch with numerator $-1$, over $k=\mathbf Q$, with normalized scalar $18$ at three. Assume at least three active rational poles and select three distinct ones $v_0,v_1,v_2$, with
$$
          R_{v_i}=(p_{v_i}-1)/3\ne0\pmod 3\qquad(i=1,2).
$$
Use **zero scalar class at every active pole**. The pole counts in the further return calculation of C10/allzero.md are for precisely three poles. The first and primary construction here allows additional active poles. No power of a prime outside the input supports is made to satisfy any moving Frobenius constraint.

## 1. Conditions

Take the parameter and five outputs of five.md, including a nonzero unramified $V$ at $v_0$, and inputs close to $a=d$ giving $V=-\psi$ at every other active pole and at three. The notation $V$ refers to the sign-$s$ ratio class of five.md, $V_0=U^\perp$ to the three-dimensional submodule of $M$, and $s=\chi\sigma$. At each active pole order the axes with $\psi=\alpha$, and use $c,F$ of C10/stopping.md with $\alpha(c)=1,\alpha(F)=0$. Use $u_0$ for an unramified generator in the distinguished marked condition at three. Use the selected and private references of fiveprimary.md. In addition to the prescribed $\sigma$ class $\xi$ with $\xi_{v_0}=\alpha$, impose the following classes, with all unlisted **old** values zero:
$$
\begin{array}{c|c|c}
 \text{class}&\text{sign}&\text{nonzero old reading}\\ \hline
 d_1,d_2&\sigma&\alpha\text{ at }v_1,v_2\text{ respectively}\\
 r&s&\alpha\text{ at }v_1\\
 \gamma&s&u_0\text{ at }3\\
 \tau&\chi&\alpha\text{ at }v_2 .
\end{array}                                                       \tag{1}
$$
All five have the selected graphs and are unramified elsewhere. The prescribed $d_i$ vanish at the two negative outputs, and $\tau$ vanishes at the three positive outputs. The remaining output conditions on these classes are automatic by the signs. Use the usual $\xi$ with the forced nonzero norm-output value and zero at the negative linear output.

Here are the simultaneous prescription checks. For each $s$-class the selected references detect the old dual space modulo $h_\sigma$, and the old pairing with this private class is zero. For each $\sigma$-class the omitted dual line is $\psi$, with old pairings zero. For $\tau$ the omitted dual line is $h_0$, again orthogonal. Thus we may choose main selected inertia vectors and lift with the specified old data by Poitou–Tate, exactly as in fiveprimary.md §2. Use further identity references to keep independent inertia vectors on each sign, and to make the two independent pairs of adjustments for lifting $d_1,d_2$ through $V_0$ as in odd.md §4. The same two primitive characters $D_s,D_\chi$ of that argument work for both lifts. We may use different reference primes for each change, prescribing zero for the other class on the relevant inertia. Preserve independence on separate, further identity references killing the two primitives.

The two $s$ columns and three $\sigma$ rows on the selected matrix are compatible. Indeed for any one of each the old local pairings vanish pointwise, and outside the old and selected sets the preselected classes are unramified. Reciprocity is exactly equality of the two required entries on every column-row intersection, by the transpose convention for the variable changes. Independent columns and rows suffice for extension to a matrix. This argument may also be made after eliminating the auxiliary pivots of five.md §4, choosing the eliminated residues by their equations. The norm-output evaluations of $d_i$ are zero by reciprocity with $V$, as in odd.md §2. The negative linear-output values may be set to zero on both, as their restrictions are independent on the line kernel by their selected inertias. All choices are compatible with the simultaneous choices for $\xi,h_\sigma$. There is no restriction on the other selected sign matrix except the one $\tau$ column.

## 2. First systems

Use $L_{M,s}, L_{M,\sigma}$ for the scalar middle local conditions and their Selmers, as in odd.md. We can realize
$$
\begin{array}{c|c|c}
  &s&\sigma\\ \hline
 E_1 &\langle\psi,r,\gamma\rangle&\langle d_1,d_2\rangle\\
 M\text{ middle} &\langle\psi,r\rangle&\langle d_1,d_2\rangle .
\end{array}                                                       \tag{2}
$$
To verify this, after the prescribed columns the invisible candidates in sign $s$ are the combinations of $\psi,r,\gamma,V$, and in sign $\sigma$ the combinations of $\xi,h_\sigma,d_1,d_2$. This follows by subtracting the prescribed columns and using the spanning references in the same way as in fiveprimary.md §§2–3. The $v_0$ restriction excludes $V$ from both $s$-systems. At three the middle uses the zero marked $s$-space, excluding $\gamma$, while the distinguished uses the unramified line. The negative-output conditions exclude both $\xi,h_\sigma$, and $d_i$ pass both systems. The available matrix increments range over all maps from the selected residue space modulo the two prescribed columns to the annihilator of the three prescribed rows. With the Euler differences $1,0$ in (2) these are two square events, so admit simultaneous success by five.md §5.

The marked pure inverse $s$ of the pair is zero by its containment in the middle and the zero conditions at all active places. In the relaxed opposite inverse $\sigma$-system with unramified outputs, the relaxed middle has dimension at most four and contains $d_1,d_2,\xi,h_\sigma$, so these form a basis. Its active conditions leave only $h_\sigma$ in the relaxed inverse. The mixed surface here has separate first conditions on both coordinates. At the active zero-scalar places this follows by the integral inertia projectors and both mixed slopes nonzero in C10/stopping.md. At three this is C10/denomeighteen.md, and elsewhere use the common scalar graphs or the good unramified conditions. In particular its two first-coordinate systems are exactly those of $E_1$.

On the $\chi$-matrix the aimed-for dimensions on the pre-output systems $B^0,W^0$ of fiveprimary.md are one and four. For the former invisible kernel the $\chi$-coordinate is a combination of $\alpha,\tau$. At all active places it is ramified-line. A companion $s$-coordinate must be ramified-line there, with a fixed proportionality to that $\chi$-reading by the good exchanged axis. At three it is zero by the pure pair condition. It passes the full middle condition at all remaining places and at the outputs. Thus it is a combination of $\psi,r$. Comparison at $v_0,v_1,v_2$ forces the $\tau$ and $r$ coefficients zero, leaving only the projected pair mark. This is why $r$ and $\tau$ were placed at distinct poles. For $W^0$ the four invisible classes are the two $d_i$ and the two classes $\alpha,\tau$ on the other coordinate. In particular $\alpha$ now passes since no pole has negative scalar.

The invisible cokernels are respectively of dimensions two and four. On the dual coordinate of sign 1 only the old $h_0$ is possible, as in fiveprimary.md §3. Subtracting it leaves the relaxed inverse $h_\sigma$ on the pair, and the three distinguished classes on the mixed row. The two Euler differences on the pre-output systems are $-1,0$ as in odd.md. Hence these again give two simultaneous square successes. All three positive-output equations of fiveprimary.md §4 apply unchanged: the $\tau$ column already has zero designated reading at $v_0$, and $\alpha$ is inflated. We obtain
$$
\begin{array}{c|c|c}
 &\text{marked}&\text{opposite}\\ \hline
 B&\langle\eta_B,T_B,H\rangle&0\\
 W& e_2\langle\psi,r,\gamma\rangle&
               e_2\langle d_1,d_2\rangle+
                  e_1\langle m,\alpha,\tau\rangle,
 \qquad m=t+\alpha .
\end{array}                                                       \tag{3}
$$
Containment (4) of fiveprimary.md is unchanged, in particular every inverse lower test can be taken fixed before the analytic search modulo the actual pair torsion and witness.

The argument excluding the extra upper below uses the marked $E_1$ class $\psi$ being Kummer. We first impose the primary equations which ensure this, without presupposing any restriction on the top.

## 3. Primary choices before excluding the extra upper

Lift both $d_i$ to original first classes $C_i$ valued in $V_0$ by odd.md §§4–5. The pre-output opposite of $B^0$ has dimension two with the same private basis, so the Poitou calculation there is unchanged. To arrange the positive-output evaluations of the lifts, take $k_i$ on the line kernel with $d_j(k_i)=\delta_{ij}$. Then commutation against a sign-kernel element with $\alpha=0$ and arbitrary $\psi$ supplies the required lower $\chi$ adjustment for just $C_i$.

Impose zero primary pairing of $\eta$ against every original lower inverse class by fiveprimary.md §5. As in odd.md, the second commutator slot there is required to kill both $d_i$, not restricting any lower variation since their sign $\sigma$ differs from $s,\chi$. In this step use only the following actual Kummers for the directions removed from the variation. Pair torsion and $H$ are already actual, and the projected mark on $B$ is Kummer by the dimensions (3), rank parity and finiteness, as in five.md. The lower $w_1\psi$ has zero pairing with $\eta$ by adjunction and alternation on the distinguished axis, **even before** proving that it is Kummer. Together with the projected pair mark this accounts for both inflated directions. In particular
$$
              \operatorname{CT}_{E_1}(\psi,r)
              =\operatorname{CT}_{E_1}(\psi,\gamma)=0
$$
by the distinguished adjoint giving a nonzero multiple of $\psi$ on $\eta$.

Independently impose
$$
       \operatorname{CT}_{E_1}(r,\gamma)\ne0,
       \qquad \operatorname{CT}_{E_1}^{\rm opp}(d_1,d_2)\ne0.       \tag{4}
$$
The fixed primitive argument of C10/denomeighteen.md §5 applies on both signs. The alternating forms of their commutator variations are $r\wedge\gamma$ and $d_1\wedge d_2$ on the sign kernel. They are independent on the line kernel by the prescribed inertia vectors and the distinct signs. Such commutators preserve all previous primary equations, since those each involve $\alpha$ or $\psi$. They also preserve the output equations on $C_i$ for the same reason. For any additional alternating entry on the two $d_i$ whose difference from a fixed unit multiple of the second entry in (4) is independent of these variations, both can be kept nonzero. There are at most two forbidden values in $\mathbf F_3$. This applies to the restriction to $(Z-Y)d_i$ of C10/allzero.md since its scalar first slope is the same up to a nonzero norm factor.

Finally impose $\operatorname{CT}_J(\eta,C_i)=0$ for both classes by the triple commutators of odd.md §5. The same $k_i$ as above allow independent variations, preserving (4) and every earlier prescription. All extra primitives on sign squares have trivial character, and their commuting variations impose no further abelianized ray conditions, by the argument there.

The two primary radicals of $E_1$ are now $\langle\psi\rangle,0$. The usual finiteness, parity and first-kernel count give exactly these point spaces and rank one. In particular $\psi$ is Kummer. For the mixed row the marked primary agrees with the distinguished on the $e_2$-axis up to a unit, and similarly for the opposite restriction to the two $d_i$. This uses the identical first action digit and local second comparison. At three the opposite $d_i$ vanish, and on the marked side only $\gamma$ has a local value, so alternating entries have no local difference. At active and fresh split places the second comparison is that of the diagonal first-kernel torsion lifts, with zero off-diagonal Frobenius at active places and vanishing off-diagonal through order two at line-split probes since $\psi=0$. Equivalently the diagonal comparison at a fresh place uses the derivative beyond first order on $e_2$ agreeing with the pure axis through order two, by the same pure and mixed congruences of notes/h3-mixed-terminal.md §4 and C10/stopping.md. On good unramified loci use unramified comparisons. The mixed opposite $e_1$ entry for $\alpha,\tau$ is linked to the imposed lower equation, and nonzero by C10/allzero.md. We use the detailed local and pairing checks of that note for the full mixed conclusion.

## 4. Exclusion of the apparent second upper

The pair coordinates of any original upper class are in (3). At $v_0$ the unramified good reading excludes $H$. The torsion has upper coordinates $(\psi,m)$ in sum and difference, while the mark has $(\psi,\alpha)$, up to a common normalization. Hence any second upper would yield a first Selmer class with upper $(0,t)$, or equivalently with neighbor image $Q(0,t)$ in the notation of secondlocal.md.

Work with the middle coordinate obtained by pairing against $q_C$ in $M$. Its displacement lies on $\alpha u-\psi z$. Thus for a literal first cocycle of upper $(0,t)$, a fixed nonzero normalization of this middle cochain $\kappa$ satisfies
$$
                            d\kappa=-\psi\cup t .                 \tag{5}
$$
The sign of $\kappa$ is $\sigma$. Take a sign-equivariant choice of upper section for the cocycle and use the same signs for the products. Formula (5) also follows by evaluating the displacement of $g^{-1}q_C$ on the upper of the cocycle at the second argument, since the action on $U$ itself is by signs. It is enough to perform the additive calculation on the sign kernel.

Take a distinguished Kummer lift through length two of the literal first class $\psi$. Its second cochain $h$ satisfies
$$
                           dh=-(t-\alpha)\cup\psi .
$$
The Heisenberg central coordinate gives a fixed primitive $\mu$ of $\alpha\cup\psi$ on the sign kernel, factoring through the line field. Indeed the group is the Heisenberg extension on these two independent coordinates. It has the usual upper unitriangular coordinates and the third entry with suitable sign has the stated differential. Consequently
$$
                       z=\kappa+h-t\psi-\mu                        \tag{6}
$$
is additive there, with $t\psi$ the pointwise product. One may either descend to the $\sigma$ sign or pair over the sign field and divide by its degree. At a place split on the lines, $\mu$ vanishes. An equivariant primitive on the sign subgroup can be taken by averaging a primitive over the sign complement, preserving that property.

Pair (6) with the global class $r$. Its local value at three is zero, as are its values at all old places other than $v_1$. At the outputs the same holds by the signs and unramifiedness. At a selected place $\alpha=\psi=0$ and the lines split. Here $h$ belongs to the scalar graph since its first reduction is zero. The same is true of $\kappa$. Indeed in the first local Kummer graph on $M$ the adjoint applied to $q_C$ has scalar first digit, since the three pure axes have the same action there on their full lattices, with common first digit $t$. Pairing the graph with $q_C$ gives exactly the scalar graph on the middle row. Thus the local cup with $r$ vanishes. At remaining good places all the cochains may be taken unramified.

At $v_1$, $t=0$, and hence $\kappa$ belongs to the ordinary middle plane, the ramified line $\langle\alpha\rangle$. In detail an upper which is zero as a local class is literally zero on the subgroup splitting the signs, and the local representative then lies in $V_0$. The line action of $F$ is trivial, so $\mu(F)=0$. But $h(F)\ne0$: the first class $\psi=\alpha$ is the negative of the first slope $-\alpha$ on the distinguished curve. Use the negative of the first-kernel torsion lift. Its second reading on $F$ is a unit multiple of $R_{v_1}$ by the pure Frobenius calculation of C10/stopping.md, since the scalar class is zero and $F$ fixes the coefficient cube root. Any change by an opposite local first Kummer belongs to the ramified line and has zero $F$-reading. Hence $z(F)\ne0$. Its cup with $r=\alpha$ has nonzero local invariant. The conjugate copies give the same invariant by equivariance and the sign product $s\sigma=\chi$. This contradicts global reciprocity.

It follows that the original upper has just the one line of $\eta$. By (2), every zero-top class is a sum of a lower class and the two lifts $C_i$. All three kinds of primary tests against $\eta$ have been killed in §3, including alternation on its own line. Thus it has a length-two Selmer lift on this very scalar. Higher lifting and the return to the original lattice require further arguments.
