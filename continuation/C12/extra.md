# C12. Remaining secondary readings with a noncommuting first action

Continue [secondary.md](secondary.md) with $U\ne\gamma$. Retain the same geometric hypotheses, one-polynomial prime-value conjecture up to two successive uses, and finite mixed three-primary Sha on the terminal twist over the final positive field. As in that note suppose $cw$ is first Selmer and a particular correction (196) exists. Throughout use copies of all the required old probes, including copies with assigned preseed fourth Galois action for the calculations below.

## 1. The case $\beta=\kappa_0=0$ away from the projector

We prove stopping under these further conditions:
$$
         U,\gamma\text{ independent},\qquad
         \beta=\kappa_0=0,\qquad \alpha+l\ne0 .                     \tag{222}
$$
In particular the additional negative test is absent since its first condition requires $U\in\langle\gamma\rangle$.

Apply the signed basis change $I+\lambda H$ of [third.md](third.md) §1 with the given $\alpha$. The $w,d$ and $w,r$ entries of $J$ change by $-\alpha b,-\alpha(U+\gamma)$. With $a_*=\alpha+l\ne0$ the new data are therefore
$$
     j_1=0,\qquad j_2=a_*(\gamma-U),\qquad
                  C_2=P N_2+\lambda a_*(-\psi d+c r).
$$
Indeed $\rho=l-\alpha$ by $\kappa_0=0$, where $\rho$ denotes the coefficient in (194), and the projector change absorbs $-\alpha\psi w-\alpha c r$ from (195).

Let $S$ kill $w$ and exchange $d,r$ with coefficient $-a_*$. Use an integral lift of the matrix in the signed basis, and set $P_*=P+\lambda S$. It commutes with the action through $\lambda^2$. On the positive group we can choose the global third cohomology lifts to satisfy
$$
         C_3=P_*N_3+\lambda^2 H_*(w+d),\qquad
             dH_*=a_*(\gamma-U)\cup\psi .                           \tag{223}
$$
This is (203) with $H_w=H_d=H_*,H_r=0$, and follows also by direct substitution using $N_d=-N_e-N_t$ in the second digit. A primitive exists from (203) at the seed, and its old value may be used unchanged on the split family. The different choices of equal primitives remove only bottom classes. The lifts can be averaged in their prescribed signs. In particular $C_2=P_*N_2$ exactly at the second level. We do not require the lifted $P_*$ to be self-adjoint.

Choose preseed elements $g,h$ with $(b,\psi,\gamma,U)$ respectively $(0,0,1,0),(0,0,0,1)$, and take $q=[g,h]$. Independence in (222) and full rotations give these elements, by sign separation. In the mixed action
$$
      \rho(q)=1+\lambda^3 R+O(\lambda^4),\qquad R_{wr}=-a_*\ne0 .    \tag{224}
$$
Indeed the first matrices apart from their scalar terms are $\operatorname{diag}(-1,1,0)$ and $\operatorname{diag}(0,0,1)$. They commute. The third coefficient of the commutator is $[B_g,J_h]+[J_g,B_h]$ in the off-block terms, using the difference of the two matrix products. Its $w,r$ entry is $a_*+a_*=-a_*$. No same-order first-matrix carry affects it, since the matrices can be lifted diagonally before putting all corrections into $J$. The opposite $r,w$ entry is the same by the order-three polarization identity.

As in [third.md](third.md) §2 take two old good split probes above $q$, with slopes $1,0$ respectively. For the preparatory first class $T$ prescribe opposite inertias on $r$ there, using the scalar graph $\tau r$, and zero at the other split places. This uses a negative scalar, realized by (178). The costs vanish against every old positive label and against the prescribed slopes by the same graph calculation. In particular $T$ is first Selmer at the retained inert places as well. We have $PT=0$ and $e\cdot T=0$.

At either probe $P_*$ commutes with the action through $\lambda^3$, and its first commutator at the next level is $[P,R]$. The torsion comparison of (218) applies to $P_*$ locally. For a probe slope $a$ the $r$ reading in (223) has no contribution from $H_*$, and the term from $P_*$ on the bottom is zero on $r$. The entire local bottom reading on $r$, modulo the scalar graph, is therefore
$$
                            a([P,R]e)_r .
$$
This coefficient is nonzero at slope one by (224) and $e=-w-d$. At a fresh switch the upper is zero and the first action is scalar. The local subtraction gives zero on $r$ again, since $P_*$ commutes through level three there by $j_1=j_2=0$ on the branch group and scalar first action. This also applies at the retained inert scalar sites, which have zero upper. At the other old split sites $T=0$. Thus the two probes give $\Phi_{C_2}(T)\ne0$. This calculation requires no independence of a boundary $H_r$ reading.

Replace $N_2$ by $N_2+\lambda sT$, leaving $C_2$ unchanged, as in (207). Since $PT=0$, the identity $C_2=P_*N_2$ persists and $s$ can be chosen to make the CT pairing zero. The lower comparison is unchanged. For the terminal step use (208) with one partner $Z$ on $\langle d,r\rangle$. The boundary $d$ reading of $C_3$ is $H_*$ by (203), whose alternating part is nonzero by $U\ne\gamma$. The $r$ reading is zero. Thus §4 of secondary.md gives (209) using $H_*$ on the positive scalar inertia differences and the independent third $r$ reading of $N_3$ on the negative differences. Apply (201) and §5 there, proving the stopping assertion.

## 2. Enlarging the projector test

Assume (215) instead. In (216) one can replace the $k_d$ test by the following slightly larger one:
$$
              k_d(g)\ne 0\quad\text{for some }
                                  g\in\ker(b,\psi,\gamma).          \tag{225}
$$
There is no condition on $U(g)$. Indeed at the paired probes of slopes one and zero the nonscalar first matrix is then $\operatorname{diag}(0,0,U(g))$ in the $w,d,r$ basis. We still have $X=aDe$, and all lifts of these local first values can be represented through the required precision by torsion Kummers plus bottom local Kummers, since the tame scalar inertia is primitive. The comparison (218) remains valid modulo the first graph $DM$ in place of the scalar graph. Both $d,t=d-w$ directions have $D m=\tau m$. Hence the preparatory $T$ on $t$ and its projection, and the terminal probing assignments on $d$, are still local Kummers. Pairing with these assignments kills the full graph by isotropy. For the primary cost of $T$ against $PT$ the comparison still gives zero since the two blocks split through the third action level. Every old scalar cost cancels by the same two-probe choice. All remaining arguments of [third.md](third.md) §§3–4 now apply unchanged.

Combining (222), (225) and the earlier tests gives the following consequence when $U,\gamma$ are independent. If a stopping proof by these tests has not applied, then in some signed orthogonal lift
$$
   [P,\rho]=0\bmod\lambda^3,\quad P N_2\text{ second Selmer},\qquad
      k_d\in\langle\gamma\rangle,\quad k_r\in\langle b,\psi\rangle.   \tag{226}
$$
Indeed the absence of $T_r$ permits the entire (200) argument. Outside (200) use (222) or the basis normalization (215). Then (225) and (216), with their signs, give (226). Changing the lifted basis by $1+\lambda^2 H'$ with a signed skew-adjoint $w,d$ off-block coefficient $H'_{wd}=u$ changes $k_d,k_r$ by $u\gamma,-u b$, respectively, by direct computation of $[B,H']$. This can normalize $k_d=0$. It does not change the projection on second Selmer.
