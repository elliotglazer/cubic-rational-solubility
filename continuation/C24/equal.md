# The fixed projection at equal elliptic indices

This refines C24/n1.md §7 and C24/toric.md when there is at least one tame place of ramification of $d$ where $\theta=0$. Throughout this note the no-inert case is intended, so this place is sign-split. Use the non-elementary alternatives of C16/additive.md with $n_0=v_3(a)=1$ or $n_0\ge6,\ 3\mid n_0$, and $d=0$ at three. All the first lifts have $s=0$ literally, using C22/universal.md §4 and the prescribed local Kummers. The conclusion here is simultaneous subspace selection. Transport of the projected row and final norm is not inferred from dimension counts.

## 1. Targets and tame copies

Use all negative choices at tame ramification of $d$, except for many positive copies of the chosen ramification with $\theta=0$. Keep many negative copies of the same place. Hence
$$
  A=\langle\theta\rangle,\qquad B_0=\langle\tau,d,L\rangle,\qquad
  A\subset D_1\cap D_2.
$$
The two signs at the same prime impose $B_0\cap K_1=\langle\tau,d\rangle$, $B_0\cap K_2=\langle\tau-d\rangle$ and $B_0^2\cap K_F=\langle\tau t,dt,(\tau+d)e\rangle$ after the auxiliary good split exclusion of $L$. We again require $L,d$ independent. The two opposite signs force $\tau,d$ independent and exclude $\tau\in U_z+\langle d,L\rangle$ on every intermediate assignment. Use the local $s=0$ lifts of C16 with $T=1$ at ordinary and toric $d=0$ tame places. At split toric places with nonzero $\theta$, the lower mark can be changed from $-\theta$ to zero using $h+k b^*$ unramified as in the saturated-line argument. At ordinary good places the prescribed unramified classes can be lifted unramified. All further scalar graph sites have $d=L=\theta=0$.

Set $R_F=A^2\cap D_F$ and $r=\dim R_F$. For $n_0\ge6$ there is tame ramification of $\theta$. A negative copy excludes $\theta e$. For $n_0=1$ the wild diagonal and a wild place retaining $\theta$ allow at most $\theta(t+k_3 e)$. Thus $r\le1$, and its value is determined by ordinary local tests on this one proposed row. Include fixed split copies at each rational prime (degree two when the rational prime is nonsplit), ensuring that further split unramified extensions there cannot introduce an exclusion. All degree completions in this proof at the originally prescribed tame primes can be made split, since both total degrees used below are even. The intended dimensions are
$$
\begin{array}{c|c|c}
 & \text{additive}&\text{odd}\\\hline
 E_1&\langle\theta,\gamma\rangle&\langle\tau,d\rangle\\
 E_2&\langle\theta\rangle&\langle\tau-d\rangle\\
 F & R_F+\langle\delta\rangle\ (r=1),\quad 0\ (r=0)
  &\langle\tau t,dt,(\tau+d)e\rangle .
\end{array}                                                        \tag{1}
$$
In particular no extra odd direction is imposed. With $h=1+r_2+l$ and the notation of C24/toric.md the required indices are
$$
                  k_1=k_2=h,\qquad k_F-2h=3-2r.                  \tag{2}
$$

## 2. Wild profiles

For $n_0\ge6$, take two copies of $\mathbf Q_3$ with $T=1,\ X_2=0$, possible since $d=\theta=0$ there. Add the degree-27 fillers of C24/c24dim.tex with zero mark. Set the number of $\pi^2$ copies minus the number of $\pi$ copies equal to $3-2r$, giving $k_F-2k_1=3-2r$ by the table there. Use many equal pairs of the two nontrivial fillers and pad by $T=1$ copies to a multiple of six in the total number of degree-27 copies. Increase the count by more multiples of six to obtain the feasible signature $r_2=k_1-l-1$. This works since a $T=1$ filler contributes 13 to $k_1-l$ but $27/2$ to $N/2$. Take many unmarked split toric places killing $\theta$ for rank-one savings, as in C24/n1.md. Take enough padding after fixing all growing tame multiplicities. This degree is $2\bmod6$.

For $n_0=1$, start at the rational wild field with $T=9$ and the true $s=0$ local Kummer, then restrict this datum to one more wild field
$$
    C_{3,f}=\mathbf Q_3(\sqrt[3]3)\cdot\mathbf Q_3^{\mathrm{ur},f},
              \qquad f=3\ \ (r=0),\qquad f=1\ \ (r=1).
$$
Here $f$ denotes the unramified degree. The rational odd elliptic dimension is one with $K(9)=\langle3\rangle$, hence the additive dimension is one with line $\theta$. The rational odd surface dimension is three. Indeed the same two-zone comparison as C16/additive.md §9 puts the two readings in a diagonal modulo $\langle\tau\rangle$ in the positive field. The odd surface contains both axes of $\tau$ by torsion. Over the sign extension the orthogonal of the two axes, modulo those axes, has the diagonal restriction. The full Kummer is isotropic for the residual metric with coefficients $(-1,1)$, so both coordinates are in $\tau^\perp$. The resulting upper bound over the sign extension is
$$
       \{x(t+k_3e): x\in\tau^\perp\}+\langle\tau t,\tau e\rangle .
$$
Its dimension is exactly the Lagrangian dimension, since $\tau\ne0$. It is therefore equality and descends on each sign. In the rational odd space $\tau^\perp$ imposes no condition on the odd coordinate, giving dimension $2+1=3$. The additive space is precisely $\theta(t+k_3 e)$. The odd-dimensional local mark construction on the common supported direction gives an $h$ adjustment by $\theta$, as used for the asserted local profile.

On $C_{3,f}$, $T=9$ becomes a cube and the odd dimensions are $k_1=k_2=f+1,\ k_F=3f+1$. For the elliptic dimension extend the computation of C16/additive.md §8.1. Write $\pi^3=3$. The possible unit grades are one, two and four, of residue dimension $f$ each. Small roots of $Y(Y+1)=(\pi x)^3$ yield all of grade four, since
$$
          (1+Y)/(1+\pi x)^3\equiv1-\pi^4 x\bmod\pi^5 .
$$
All nonunit cases lie in that grade at worst. If the two factors are units and $2Y+1$ is a unit, then $Y$ is its Teichmüller representative modulo $\pi^3$, since the product is a cube, Teichmüller modulo $\pi^3$, and the derivative is a unit. If $u=2Y+1$ has positive valuation then $1-u^2\sim4$ forces $v(u)=2$ and coefficient $\pm1$ in that grade, just as for $f=1$. Thus only one additional dimension occurs, and it does occur by restriction of the rational residue-degree-one example. The surface count follows from the full diagonal at the now trivial scalar. In particular its additive diagonal still contains the required $\theta$ vector.

Add $J$ copies of $P=\mathbf Q_3(\zeta_9,i)$ with $T=1,\theta=s=0$, each giving $(k_1,k_2,k_F)=(7,7,14)$. The total degrees are $N=10+12J$ for $r=0$ and $N=4+12J$ for $r=1$. Each is prime to three. In both cases $r_2=k_1-l-1$ is feasible and
$$
       N-2r_2=2\quad(r=0),\qquad N-2r_2=0\quad(r=1).
$$
Direct substitution gives (2) since the rational copy contributes one to $k_F-2k_1$ and the other nonsplit copy contributes $f-1$. Use $8J+O(1)$ negative and $J+O(1)$ positive copies at the chosen **split** rational ramification of $d$. This fits the available $12J+O(1)$ degree and supplies all growing estimates below.

## 3. Avoidance and primary witness

In the reduced odd space $E=A^\perp/B_0$, write $v=n-h-3,\ w=h-1$. The dimension of $E$ is $v+w$. The two elliptic inputs have dimensions
$$
                \dim L_1=k_1-2=w-1,\qquad \dim L_2=k_2-1=w.
$$
Take a random complementary graph to $L_2$, at cost less than $1/6$ to miss $L_1$. The additive surface input of C24/n1.md §3 has dimension $2n-k_F-3-r=2v+r$. The rank-one estimates can be taken with margin 30. For $n_0\ge6$ this is precisely the unmarked toric, paired wild and negative split-copy argument of C24/n1.md §6, last paragraph. For $n_0=1$, the copies of $P$ save seven on each axis, cost seven on the wild diagonal and save seven on its opposite. Each negative tame split copy saves one on either diagonal. Thus even the wild diagonal has $J+O(1)$ savings. For any nonzero combination of a surface witness's two coordinates, requiring the combination to lie in $D_1$ loses at least one dimension on each negative split copy if the $e$ coefficient is nonzero. A pure $t$ coefficient loses at the unmarked split toric or split wild copies. The bounded corrections through restriction by $B_0^2$ and projection modulo $A^2$ cost at most four.

The estimates of C24/negative.md §3, with $r\le1$, therefore give (1) and both coordinates of $\delta$ when present are independent modulo $H\cap D_1$. Choose the last hyperplane killing $\theta$, with $\gamma$-value one and witness values $(1,0)$. Use C22/three-prime.tex or the pivot argument with this hyperplane. Its numerical conditions still hold since the many negative copies save one each on the common odd $z$ obstruction and $n-2h\ge-1$. In the original two-prime formulation the last vector is $\gamma\in D_1$. The two elliptic odd spaces meet in $\langle\tau-d\rangle$, excluded from the $e$ projection by the negative ramification. Hence $U_z=0$ on the final graph.

The commutator with readings $(d,\tau,\theta)=(1,1,0),(0,0,1)$ preserves the old $y$ reading because $s=0$. It varies each of $b_1(\theta,\gamma)$ and, if needed, the surface entry on the fixed $\theta$ direction with the same nonzero coefficient up to units, by the calculation of C16/additive.md §§3,9. At most two forbidden values arise. This gives a nonsingular additive first elliptic primary form, the single additive radical $\langle-\theta\rangle$ on the second elliptic and zero additive radical on the surface. This calculation uses the local and global change-of-cochain hypotheses in those sections. In particular it does not assert the projected-row transport on the basis of an exterior product with the zero class $s$.
