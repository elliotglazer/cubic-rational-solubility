# A positive index adjustment and a reduction of the middle tests

This is a conditional supplement to [C14's graph](../C14/result.md), §§2,7,8, and the [two ordered points](two-points.md). Use $d_E=\dim A_E-\dim B_E$, $d_B=\dim B_P-\dim A_P$ globally, and the local adjusted excess $\Delta=d_B-d_E$ away from three and $\Delta=d_B-d_E-[D_0:\mathbf Q_3]$ at three, in the notation of the threefold calculations.

## Both signs at a nonsplit place

Suppose $\rho$ ramifies at a tame prime of $\mathbf Q$ nonsplit in the cyclotomic sign. As in C14 §8 take an unramified extension of degree nine. It kills the additive line characters $\alpha,\beta$ and preserves the nonsplit sign and the ramification of $\rho$. Then the three choices of scalar give the following table.

| $\tau$ | $D$ | $E_0$ | $\Pi=\Xi$ | $d_E$ | $d_B$ | $\Delta$ |
|---|---|---|---|---:|---:|---:|
| $0$ | $U$ | $U^*$ | $FU$ | $0$ | $1$ | $1$ |
| $\rho$ | $0$ | $U^*$ | $0$ | $-1$ | $-1$ | $0$ |
| $-\rho$ | $0$ | $0$ | $0$ | $-1$ | $-2$ | $-1$ |

Here $U$ is the one-dimensional additive cohomology and $U^*$ the one-dimensional odd cohomology. In particular all three rows have **no plane defect or additional plane input**. Take $y=0$, zero local comparison and the fixed line.

The first row follows immediately from $\texttt{scalaraway:all}$. The scalar is good at $\tau=0$, so $D$ is the unramified line, all of $U$, and $\Pi$ contains $FU$. The first torsion row $t_e=(\rho,0)$ supplies the entire middle $U^*$, so $L_B=U^*\oplus FU$. At the other two scalars, $\tau\ne0$ gives $D=0$. The opposite torsion rows give the full pure odd plane as $\alpha=0$. By duality $\Pi=0$. If $\tau=\rho$, then $t_e=(-\rho,0)$ gives the whole middle. For $\tau=-\rho$ the middle vanishes by C14 §8, using the inertia splitting and the vanishing of unramified odd classes. Subtracting the first-kernel dimensions one and two gives the table.

## Combining with the cyclotomic unit places

Suppose there are two deep ordered pairs at three as in [unit.md](unit.md). Take $n$ copies with $l=9$ of its negative unit adjustment. Each has $\Delta=-1$ and one missing scalar direction on the external axis with no new plane input. Take $n$ copies of the first row of the tame table. These supplementary places together have
$$
               \sum\Delta=0,\qquad z=n,\quad X=0,\quad P=0 .
$$
Here $P$ denotes the image of the projected plane modulo $FD$ and $X$ the image there of the pure plane. The last two equalities refer only to the supplementary summands. The full direct sums at the tame places have every middle cost zero, and the negative unit places also have zero cost on their available plane. All line characters vanish at these places. The fourth constant precaution is automatic with the displayed degrees.

Choose enough zero-excess large places of $\texttt{alocal:donors}$ to make the adjusted elliptic sum large. Use one or two, according as $n$ is even or odd, of degrees odd multiples of $27$. This gives odd supplementary degree at three before even split fillers of degree $54$. At the tame prime use zero or one copy of the middle row of the table to make the number of degree-nine copies odd, followed by neutral sign-split copies of degree $18$. The choices at the other places and common-degree approximation are as in $\texttt{scalardonors.tex:394–465}$. When the retained places and other supplementary sites have zero total excess as there, the final two indices can both be zero by equal negative decrements. This presupposes an odd common supplementary degree divisible by $27$ and the odd parts of the other filler degrees, beyond original copies of total degree prime to three. It does not require the number $n$ to be odd.

## Which gauges can be removed

Suppose the mixed graph with $j=0$ of $\texttt{aone:zerogroups}$ is attained and the paired scalar points of [paired-terminal.md](paired-terminal.md) are available. The paired scalar input with the two ordered first divisions of [two-points.md](two-points.md) fixes $Y,Z$ in the common frame, with $W$ fixed up to a multiple of $\tau$ on the sign group. This multiple is covered by $t_g$ at split sites and killed by sign projection at nonsplit sites. Thus a missing $gD$ summand on an additional donor does not affect the $W$ comparison. On these donors use the two actual scalar points locally divisible to the required depth, with $y=\alpha=\beta=Y=W=Z=0$. No scalar $Y$ gauges are needed.

Write $H$ for the realized global additive image and $J_0=H^\perp$ for the odd image, injective on the retained set. Let $\mathcal U=H\cap E_0^\perp$. The mixed graph with $j=0$ has $J_0\cap E_0=0$ by independence of its plane projections. Thus
$$
         \dim\mathcal U=\dim H-\dim E_0=p-z,
$$
where $p=\dim P$ and $z=\operatorname{codim}_{FD}(FD\cap\Pi)$. In fact $\dim H=\dim(U/D)$, while $\dim E_0=\dim(U/D)-p+z$ follows from the zero threefold index, the size of $\Pi$ and the duality of $H,J_0$. The tests $\alpha,\beta$ are automatic and paid, respectively, as in $\texttt{aone:mixed}$.

Moreover **one further test is free** when $f\beta$ is locally projected at all sites and its cost $C(f\beta)$ pairs nontrivially with $\mathcal U$. It suffices that $f\beta$ is projected, $\alpha,\beta$ are independent and the mixed first spaces hold. Indeed if that cost were annihilated by $\mathcal U$, it would belong to $J_0+E_0$ by duality, giving a global first $B_P$ row above $f\beta$, excluded by the displayed mixed first spaces. The cost kills $\alpha,\beta$ under the hypothesis of C14 §2 that they kill $G$. Add a multiple of $\lambda^2 f\beta$ to the scalar plane and the same amount to the threefold plane at the last letter. This does not change either lower letter or the middle differential. The local target for the last middle changes by the same multiple of $C(f\beta)$ modulo $E_0$. The scalar modification is genuine because both additive classes are genuine in the paired construction. Alternatively its omission on the scalar changes the residual mark only by a coboundary, by [C14's scalar audit](../C14/scalar-audit.md), §2. Subsequent mixed adjustments against $w$ still use the same nonzero charge, since the two-letter trial $V_2$ is unchanged.

In particular at $p-z=3$ no middle-gauge commutators are needed, and for $j=0$ there is no private alternating block. This conclusion is conditional on the graph and its stated costs. Numerically $n=p-3$ extra unit places can provide the required count when the other defects vanish. There is an additional geometric rank requirement. The section map of C14 §7 must be onto $Z$ on $P_0$, with nonzero $\beta$ on its residual one-dimensional kernel. If the external axis is $f$ and the projection from $P_0$ to the $f$-coordinate in $U/D$ is injective, this map can be chosen arbitrarily by specifying the donor $D$ components of the section there. If the external axis is $g$, only the $g$-coordinate is available, so its rank must be at least $p-3$ and the kernel condition must be checked separately. The count alone cannot establish it. Also nonzero $\rho$ does not guarantee a nonsplit ramified tame prime. Finally, even when both requirements hold one must still select the terminal primes preserving the elementary first spaces.
