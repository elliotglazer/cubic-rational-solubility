# All four signs in the full Sylow argument

Supplement for audit, 21 December. Use [fano-coupled.md](fano-coupled.md) with these replacements. The argument remains conditional on its geometric, global arithmetic, digit and interpolation inputs.

## Sign dictionary

The joint group is the full Sylow $P$ as in that note, extended by a negative involution $s$. Take its matrix on $h,E,z$ to be $(\alpha(s),\epsilon\tau,\alpha(s))$, where $\epsilon=\pm1$ and either

* $\tau$ is a transposition and $\alpha=\chi$, treated there, or
* $\tau=1$ and $\alpha=1$.

These are the four choices $s,bs,1,b$ of fano-neighbors, in a compatible basis. In the second case $s$ centralizes $p_0$ and carries $r_v$ to $r_{\epsilon v}$. Put $\gamma=\chi\alpha$. The plus grade has outer simples $\alpha$, the minus grade $\gamma$. The coefficient of $z$ in the residual image of a generator is its character $\alpha$. Replace the initial factor $\chi(g)$ of §1 in the equation for $gz$ by $\alpha(g)$. As a result the transformation of $W|_{G_L}$ under conjugation is that of $E\otimes\alpha$. The third hypothesis in all cases is
$$
        W|_{G_L}\ne(a-f_E)v
         \quad\text{for every }v\in \mathrm{Hom}_\Gamma(\gamma,E)
                          = (E\otimes\gamma)^\Gamma .             \tag{1}
$$
When $\alpha=1$, this last space is zero for $\epsilon=1$, and $\langle u\rangle$ for $\epsilon=-1$. Indeed the residual three-cycle fixes just that line on $E$ and the negative involution acts there by $\epsilon$. Criterion (1) is the nonsplitting criterion on the new arrow in $D_B$. For the arrow in $D_A$ use $\mathrm{Hom}_\Gamma(\alpha,E\chi)$, the same space.

Use $A_H\subset H^1(k,\alpha)$ and $B_H\subset H^1(k,\gamma)$. Use the torsion in the grade whose bottom has character $\chi$, so when $\alpha=1$ we have
$$
                          T_A=0,\quad T_B=\langle a z\rangle .
$$
Every parity assertion made there on $\dim(A/T_A),\dim B$ now means the pair $\dim(A/T_A),\dim(B/T_B)$. The primary-radical table means the radicals modulo $T_A,T_B$ respectively. No quotient is taken in the scalar-projection equivalence (3) of that note.

## Inflation and gauges

For the axis tests in §2, the requirement for scalar projection $p$ on a cohomology class in the plus or minus grade is that $s$ act on that coefficient by the sign of the conjugation of $p_0$. In all four cases that sign is $\alpha(s)$, so the projected permutation survives exactly on the plus side. The $E$-valued remainder, after killing the axis diagonal by the coboundary of a multiple of $h$, is still a coboundary on restriction to $P$ and hence globally by transfer. Likewise the rotation sum, when it exists with the scalar character in question, maps to zero on bottom cohomology. Thus the spaces of surviving projected inflations, scalar top inflations and bottom inflation images in §2 have exactly the same description as there. For the comparison (2) on the positive side use that both classes restrict to $\mathcal C(P)$ and the test ascends by corestriction.

The sign substitutions do not change the proof of §§3–6. In §4 the comparison of $E$ and $E\chi$ is still by the different determinants at $s$, and the Arrow algebra uses (1) above. In §6 the rank-one operator $N$ still intertwines $G_k$ on the two-layer module since $\alpha^2=1$. The cohomological test $(*)$ uses $A$, including torsion if any, exactly as written. In controlling the difference of its rows, both fixed inflations again vanish literally at every split site.

The antisymmetrization in §7 kills the grade on whose bottom $s$ acts by $+1$. Thus for $\alpha=1$ the gauges read
$$
                    \ell_+=0,\qquad \ell_-=\pi_Z R_{0-}.
$$
The bottom of the nonzero gauge reads $a z$ nontrivially, and the top vanishes on both grades, by the normalized axes. Take the complement to the nonzero torsion in the **negative** grade in this case. The middle and scalar marker statements are unchanged with those representatives. The comparison of scalar readings of a top with the bottom is only needed on the positive grade. Whenever $\theta\in A$ the only possible scalar inflations relating such characters are the rotation sum, which dies in $M$, and a multiple of $p$, giving the known $\theta$. No torsion correction in that grade is necessary for $\alpha=1$.

## Secondary entry

After the bottom and top marker steps of §8 the choice of $y$ in case $(*)$ is made modulo $T_B$. Subtracting its gauge multiple of $a z$ has no effect on its top or on any primary values, and makes it vanish on the gauge inertia product. In §9 all pairing constraints, including those for the negative grade, are imposed on the selected representatives together with the automatic zero torsion rows for the **new** twist. Independence of those representatives from the new torsion follows by the nonzero reading on the gauge product, just as there. In the row constraint the two positive inflations are unchanged and the opposite cocycle has nonzero restriction in top degree. Formula (10) on $P$ therefore has the identical rank proof. The ambiguous secondary entry from changing a representative by a Kummer vector vanishes on the other side's primary radical by the ordinary lift formula. Finally the parity proof of §10 uses only radicals **in the two Tate–Shafarevich groups**, so both torsion spaces have already been removed. This gives the same Kummer conclusion for all four signs.
