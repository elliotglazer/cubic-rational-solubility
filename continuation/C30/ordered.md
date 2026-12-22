# Ordered axes over the Eisenstein field and a synchronized tangent test

C30, 22 December 2026. References are labels in the cubic snapshot 8983a79. The argument extends the case reduction subject to the indicated geometric inputs of the snapshot. It gives no effective list of the finite exceptions.

## Missing row and conclusion

Let $X/\mathbf Q$ be smooth locally soluble and let the intrinsic minority dimension be 2. Let $E=\mathbf Q(\zeta)$, $\lambda=\zeta-\zeta^2$. Assume the pure threefold has three **distinct** one-dimensional Sylow characters. Suppose $G_E$ preserves each axis and a negative element exchanges axes 2 and 3. This is not the hypothesis of either `cmaxes:qcases` or `cmaxesgenus:cases`. In the former all three axes descend individually to $\mathbf Q$. In the latter the positive group has an irreducible plane. Here there is no positive element exchanging the two axes.

Under the geometric period, lattice and arithmetic forms arguments of `cmaxesgenus.tex`, for each fixed pure polarized lattice the surfaces in this row satisfy one of the following.

* There is a rational point.
* The two exchanged axes have the same first-kernel line, with common degree $3,12,21$. One has the three-collinear-Eckardt reduction of `cmaxesgenus:cases` (i), already over $E$.
* There are only finitely many classes up to isomorphism over extensions of degree prime to three.

The last assertion is nonuniform. To let the polarized lattice vary one may add the bound of `uniformgluing:bound` (weak Bombieri–Lang in arbitrary dimension in that proof) or the separate uniform endomorphism-ring hypothesis in `finiteness.tex`. Neither gives answer bits. The argument below does not use an arithmetic parity theorem or Tate–Shafarevich finiteness.

## Which geometric steps survive

Use $M=m_2=m_3$ for the common axis degree and $M_0=m_1$ for the singleton degree in this paragraph. Equality and the fact that only axes 2 and 3 can coincide in a pattern of exactly two coincident reductions follow from the **negative** exchange. The proofs in the first three subsections of `cmaxesgenus.tex` use these permutation facts and positive monomiality, not the existence of a *positive* exchange. In particular the saturated pair calculation, the determinant identity at primes away from three, and the projectors at those primes still apply. For the initial singularity assertion, if the pure three-space on reduction is nondegenerate, its orthogonal complement is binary. A nontrivial three-Sylow then has order three and Jordan block of length three on the ternary space, giving a point by `definitepair:sylow`. All individual reductions are isotropic in the absence of a point by `axis:point`. In the common-line case with $S=I$, the three-character calculation in `scalarell:three` forces $(m_i/3)=(0,1,1)\bmod 3$, with the last two exchanged. For the remaining cases use the displayed Gram matrices and the proof by squared difference in `cmaxesgenus.tex`. The special case $M/3=1\bmod3$ with common pair line reduces to Eckardt by the indicated norm test. The replacement uses only $G_E$-stable isotropic subgroups on the discriminant summands, because each positive action is scalar. This gives the assertion over $E$.

Outside that case the remaining rows I–III in `cmaxesgenus.tex` are available. Mark by *diagonal* units with the same product restrictions and no permutation. This marking is rational over $E$. All the estimates for the norm-one cover $Y$ there are unchanged, and the fixed-point term $f$ vanishes. Indeed after determinant normalization the permutation sign equals the determinant by the calculation preceding the off-diagonal congruence. Thus there is no determinant-negative quotient to take. Arithmetic forms at a fixed geometric class use only the first-column and last-diagonal comparisons at the end of that file, unchanged here.

For clarity, the strict inequality for genus $>1$ is $\mathrm{vol}(X_*)>c+2e/3$ with the normalized cusp and elliptic counts there. It suffices to reevaluate the four former exceptions.

| $(S,M,M_0,D)$ | Area | $c$ at most | $e$ at most | Conclusion |
|---|---:|---:|---:|---|
| $(A,3,9,1)$ | $2/3$ | $2/9$ | $0$ | strict |
| $(H_3,6,3,1)$ | $2/3$ | $1/3$ | $0$ | strict |
| $(H_3,3,18,6)$ | $1/3$ | $0$ | $1/3$ | strict |
| $(H_3,3,9,1)$ | $2/3$ | $2/9$ | $2/3$ | equality possible |

In the third row one uses $R_6=2$ and the halving from the singleton orientation at two in the first exceptional row of the second group. The last row is addressed directly below, without needing the ordered period chart.

## The residual $(H_3,3,9,1)$ calculation

Here both elliptic eigencurves of `cmaxesell.tex` are defined over $E$. There is **no** $\tau$ interchanging them in $G_E$, so neither an equality of two unoriented Kummer lines nor the original comparison of conjugate columns suffices.

Use the scalar normalization over $E$ at the start of that file with $\sigma=1$, so $\xi\xi_1=1$ and $\omega=1$. This normalization is only of representations in the period calculation. The integral involution $j$ on $W^\circ$ is defined over $E$, and $\lambda$ carries its connected eigencurves $D_+,D_-$ to each other by dual degree-three isogenies up to sign. In the bases $1,\lambda$ of `cmaxesell:matrix` their Tate matrices are
$$
 T_\pm=\begin{pmatrix}a\pm c&3(\pm d-b)\\ b\pm d&a\mp c\end{pmatrix},
 \qquad c,d\in 3\mathbf Z_3,\qquad r=a+b\lambda .
$$
In particular both mod-three matrices are lower unipotent with the **same** entry $b$. The line of the isogeny kernel is generated by the second basis vector. The alternating forms in the two bases have the same orientation, also equal to that on the reference $E_*:y^2+y=x^3$ in its Eisenstein basis. Indeed the opposite gluing of $v=(w_2-w_3)/2$ of norm $3/2$, followed by division of the form by three, gives $c_1=-1/2=1\bmod3$. On $(x,\pm u\bar x)$ with $u\bar u=1$, the trace form has coefficient $2c_1$. Dividing by the degree two of the restricted polarization gives $c_1$ on both curves. This is the sign calculation in `cmaxesnine:parameter` (iii), independent of any interchange.

### An oriented first digit

Write the tangent models with a nonzero kernel point $Q=(0,0)$ as
$$
 y^2+a_1xy+a_3y=x^3,\qquad A=a_1^3/a_3,\qquad s=A-27.
$$
Discard finitely many degenerate parameters throughout. Duality replaces $s$ by $s'=729/s$, by the Vélu computation in `cmaxesell.tex`. To see the direction of the first digit, scale $a_1$ to 3 and write $a_3=1-h^3$ where $h^3=s/A$. With $S_h=1+h+h^2$ a nonkernel point of order three is
$$
 R(h)=(-S_h,(1-\zeta h) S_h).
$$
The addition law gives $R(\zeta^2 h)=R(h)+Q$. Indeed the slope to $Q$ is $-(1-\zeta h)$, giving abscissa $-(1+\zeta^2h+\zeta h^2)$ and the asserted ordinate. The tangent slope at $R$ is $\lambda(h-\zeta^2)$ since $2y+3x+a_3=-\lambda h S_h$. Thus the tangent quotient
$$
 -\frac{f_R(Q)}{f_Q(R)}=1-\frac{\lambda(h-\zeta^2)x(R)}{y(R)}=\zeta
$$
fixes the Weil orientation on both curves (or its common inverse with the reverse convention). Consequently the character of $s/A$ is read with the same sign from $e_3((g-1)R,R)$ on both. In the Tate bases this last pairing depends only on $b$ and the square of the first coordinate, equal to one. This proves equality of **classes**
$$
 [s/A]=[s'/(s'+27)]=[27/A]\quad\text{in } E^\times/E^{\times3}.
$$
Therefore $s=27X^3$ for some $X\in E$.

### Synchronizing the two columns

Take $Y^3=1+X^3$, $L=E(Y)$. On $D_+$ take $h=X/Y$, and on $D_-$ take $h'=1/Y$ as obtained by $(X',Y')=(1/X,Y/X)$. On both curves the points are already in the common normalization $a_1=3$. Holding $Y$ fixed and replacing $X$ by $\zeta^iX$ leaves the second point unchanged and cycles the three possible first points modulo sign outside the kernel. There is therefore a choice of $X$ for which the two columns coincide up to sign in the fixed Tate bases. Make this choice before defining $q=(1+X)^3/(1+X^3)$. We have $L=E(\sqrt[3]q)$. This phase selection replaces precisely the missing use of $\tau$.

Both $T_\pm$ reduce to the identity on $G_L$. By `cmaxesell:congr` and `cmfour:ratio`, $r\equiv1\bmod3$ implies $\xi=1$ there, since the three cube roots differ modulo three. Hence also $\xi_1=1$, and `cmaxesell:long` gives $\bar r\equiv \rho_3\bmod9$ on $G_L$.

For a three-torsion column $p$ pair $((T_\pm-1)/3)p$ with $p$ using the Weil pairing. By the tangent descent formula in `cmaxesell.tex` these are the two tangent self-evaluations. The sum cancels the $c,d$ terms exactly by our choice of columns. The remaining scalar matrix contribution pairs to zero, and the lower-left term is the negative of the corresponding one for $\rho_3$. Its contribution uses only the square of the first component, again one. Thus the product of the two tangent classes is the power $-2$ of the reference class $[1/\lambda]$, using $R_*=(-1,\zeta)$.

Explicitly the self-evaluation at $R(h)$ has class $[1/(\lambda h S_h)]$, by the derivative at the tangent. For $h=X/Y$ this is $[(Y-X)/(\lambda X)]$. For $h'=1/Y$ it is $[(Y-1)/\lambda]$. With $U=(1+X)/Y$,
$$
 \frac{(Y-X)(Y-1)}X=\frac{(U-1)^3}{U^3-1},
 \qquad
 \left[\frac{(Y-X)(Y-1)}{\lambda^2 X}\right]=[\lambda^2].
$$
It follows that $[q-1]=[3]$ over $L$, since $U^3=q$ and $\lambda^2=-3$. Kummer theory over $E$ gives
$$
 q-1=3t^3 q^j,\qquad t\in E,\quad j=0,1,-1 .
$$

### The three resulting curves

Use $q=(X+1)^2/(X^2-X+1)$.

* For $j=0$, $t^3=X/(X^2-X+1)$. The four branch points of the cubic cover of the $X$-line give genus two.
* For $j=-1$, $t^3=X(X+1)^2/(X^2-X+1)^2$. There are five branch points, including infinity, giving genus three.
* For $j=1$, $t^3=X/(X+1)^2$. With $T=t(X+1)$ this is $X^2+X=T^3$, the reference $E_*$. It has rank zero over $E$ by the $c=1$ descent of `cmaxesell:fermat` and the degree-three isogeny there.

Faltings for the first two and rank zero for the third give finitely many parameters $X$, hence finitely many $j(D_+)$. The bounded isogeny and Torelli argument immediately after `cmaxesell:matrix` gives geometric finiteness, and the arithmetic forms argument in `cmaxesgenus.tex` gives the assertion up to prime-to-three isomorphism. Independently, if one accepts the intrinsic ordered period chart in C10 §1, its parameter lies on the Fermat cubic over $E$, giving another proof of finiteness in this last row.

## Tests and limits

`check.py` checks the order-three, addition, tangent orientation and phase identities over 21 split residue fields in both primitive-root conventions. It passed 3,930 torsion tests and 3,690 Fermat tests. These check signs, not geometry or global arithmetic. Most of the period argument and the existence of the comparison lattices are inputs from the cited labels. The proof has no implication that a finite exceptional surface is soluble. The next separate problem is to determine the arithmetic of the collinear-Eckardt replacement when the third positive direction is present.
