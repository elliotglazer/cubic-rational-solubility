# A single three-adic congruence in the two-pole variant

This is a conditional comparison for the variant over $\mathbf Q$ where there are two active places, both of scalar class zero. It also applies whenever the inputs below hold. [C10/denomeighteen.md](../C10/denomeighteen.md) gives the local planes, and [C26/odd.md](../C26/odd.md) §6 gives a related construction with an additional negative-scalar place. I do not deduce the two-pole global inputs from that construction.

## 1. Inputs

Write $P_1=i_1^\dagger:J\to E_1$ for the distinguished elliptic adjoint. On the signed curves write
$$
             E\xrightarrow{\phi} E'\xrightarrow{\widehat\phi} E
$$
for the two successive first isogenies, normalized so the composites are multiplication by $-3$. The kernels have signs $s=\chi\sigma,\sigma$ respectively. The marked first Kummer space is $E'/\phi E$ and the opposite is $E/\widehat\phi E'$. Locally at three the signs are $1,\chi$, respectively.

Assume the distinguished marked and opposite first systems are $\langle\psi\rangle,0$, with $\psi$ Kummer. Suppose the original marked $\eta$ has a length-two Selmer lift $X_2$, with $P_1\eta=\psi$ in fixed coordinates. Assume an opposite first test $i_1d_\sigma$ is everywhere original Kummer locally and belongs to the primary radical. Require that $d_\sigma$ itself be ordinary opposite elliptic locally away from three, with value $\alpha=[9]$ at three, in the convention after restriction to $F=\mathbf Q_3(\zeta)$. This is the local profile of the exceptional class in C26/odd.md §6. At three take $[T]=[18]$, with $\psi_3=0$. The local first spaces of the distinguished elliptic curve, in the order marked and opposite, are
$$
              \langle u_{\rm nr}\rangle,\qquad \langle[2]\rangle
$$
by the signs of the plane $A$ in C10/denomeighteen.md. Thus $d_{\sigma,3}$ lies outside the ordinary opposite line. Moreover $P_1L_{J,3}=0$ on the marked first condition. This follows also from adjunction, because $i_1d_\sigma$ is locally Kummer and $\langle u_{\rm nr}\rangle$ pairs nontrivially with the valuation class $[9]$.

## 2. Local computation

In this section write $M=E'(\mathbf Q_3)^{\wedge}_3$, $L=E(\mathbf Q_3)^{\wedge}_3$ for the pro-three completions. Both have free rank one by the local formal group. Then
$$
      M\simeq\mathbf Z_3,\qquad L_{\rm tors}=E[\phi](\mathbf Q_3),
       \qquad \phi L=3M,\qquad
       \widehat\phi M\xrightarrow{\ \sim\ }L/L_{\rm tors}.        \tag{1}
$$
Indeed the generator of $E[\phi]$ has nonzero opposite connecting class $t-\alpha=[2]$, by the distinguished first action digit. One may equivalently use the nonzero torsion reading on the short parameter $T/(2q)$, whose doubled parameter has class $[2]$. Since $E'[\widehat\phi]$ has nontrivial local sign, a rational point of order three on $E'$ would map to such a generator and make its connecting class zero. This proves $M$ torsion-free, and all torsion of $L$ is therefore the first-kernel subgroup. The index-three equalities on the two first spaces now give (1).

Consequently the marked elliptic length-three local Kummer group is
$$
                       M/3\phi L=M/9M.
$$
Its transition to length two is induced by $\widehat\phi$ into $L/3L$. Its kernel is $3M/9M$, and the bottom inclusion of $M/\phi L$ into this group is multiplication by $-3$, up to the orientation of the isogenies. These assertions follow directly from (1). The target of the transition has an extra torsion class, which never occurs for a point coming from length three.

## 3. The congruence

Choose a global marked point $P\in E'(\mathbf Q)$ giving $\psi$, viewed locally in $M$. Its class modulo $9M$ is independent of the choice. In fact the opposite first system zero gives $\widehat\phi E'(\mathbf Q)=E(\mathbf Q)$ modulo completion and hence $\phi E(\mathbf Q)=3E'(\mathbf Q)$ modulo completion. All global points map into $3M$ at three, by the vanishing of $\psi_3$. The first systems also imply that $P_1X_2$ is exactly the global second Kummer continuation of $\psi$. The difference has zero first reduction and lies in the opposite bottom system, which is zero.

Choose any local length-three Kummer continuation $X_{3,3}$ of $X_2$ at three. Represent $P_1X_{3,3}$ by $Q\in M/9M$. It is independent of this continuation because any change is the bottom inclusion of a marked local Kummer and $P_1L_{J,3}=0$. Both $P,Q$ belong to $3M$ modulo $9M$. Then
$$
       \operatorname{CT}_{2,J}(\eta,i_1d_\sigma)=0
                        \quad\Longleftrightarrow\quad
                         P=Q\pmod{9M}.                          \tag{2}
$$

For the proof use the cochain argument of [bottom.md](bottom.md) §3 with $P_1$ and the global length-three Kummer continuation $Y_3$ given by $P$. On coefficients the primitive adjoint is surjective on the first layer, so one can project a global length-three cochain lifting $X_2$ literally onto $Y_3$. Its divided differential pairs trivially with $i_1d_\sigma$. At every place the remaining local term is the first reading of $(Y_3-P_1X_{3,v})/\lambda^2$ paired with $d_{\sigma,v}$, taking matched reductions. This reading is ordinary by local Kummer exactness. All terms away from three vanish. At three it is exactly $\pm(P-Q)/3\bmod 3M$ by (1), and the valuation class detects the unique marked line. This proves (2). If $i_1d_\sigma$ spans the entire opposite primary radical, (2) is precisely the length-three lift test. One must still justify any further return from length three.

The right side of (2) uses the actual global point for this same twist. Knowing its class $\psi$ at the first level and the elliptic rank does not yet evaluate this congruence. In particular the conic point of [C26/quadratic.md](../C26/quadratic.md) lies on the exchanged pair and cannot serve as $P$.
