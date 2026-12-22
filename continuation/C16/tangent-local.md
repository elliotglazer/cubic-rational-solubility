# A wild obstruction to the tangent test, including mixed corrections

This limits the sufficient test of [C09/tangent](../C09/tangent.md), whose two final corrections were checked in [the audit](tangent-audit.md). The obstruction is to that test. It does not imply absence of a rational point, a failure of the conditional additive theorem, or even failure of the original mark on the same scalar when other lifts are allowed.

## Proposition

Let $a\in\mathbf Q^\times$ satisfy
$$
           n=v_3(a)\ge6,\qquad 3\mid n,\qquad
           D=2a(a^2+27)\notin\mathbf Q_3^{\times 3}.
$$
Thus $D$ is a noncube **unit class**. On every nondegenerate tangent specialization over every field of degree prime to three, the first missing coefficient cannot be removed using the first elliptic plus any surface $t$ reading, even allowing a simultaneous $e$ component.

## Computation

Use the notations
$$
 p=(a^2-9)^3/D^2,\quad U=2(x^2-1),\quad
 z=\frac{x(x^2-9)}{x^2-1},\qquad Y=\frac{az}{3}.
$$
Here $z$ is the rotation quotient, not the coordinate on the genus-two curve. The cover identity, obtained by expanding $A_0 A_1 A_2$, gives
$$
  p^2(v/3)^3=1-a^2+(1-a^2/9)Y,\qquad
  T\sim D^2a^2(x^2-1)(az+27).
$$
Also $U\sim 2(z^2+27)$ by $z^2+27=(x^2+3)^3/(x^2-1)^2$. Use additive valuations $w(3)=1$ in a local field $L/\mathbf Q_3$ of degree prime to three, with ramification index $e$. The normalized integral valuation is $ew$. Each number field of degree prime to three admits such a completion, by the sum of local degrees. This also applies after adjoining $\zeta_3$.

Write $D=3^{n+3}D_0$ with $D_0$ a rational unit. The left side of the first identity has class $D_0^{-1}$ since $p\sim D$. Choose its rational sign so $D_0^{-1}\equiv1\bmod 3$. Since $D$ is a noncube in $\mathbf Q_3$ and rational units congruent to one modulo nine are cubes, the depth of $D_0^{-1}-1$ is exactly 1 after this sign choice. We use the following elementary fact. If a local unit cube $s$ satisfies $w(s-1)\le1$ and $w(s-1)>0$, its integral depth $ew(s-1)$ is divisible by three. Indeed its cube root has residue one, and for $u$ of positive valuation the only way $w(3u+3u^2+u^3)\le1$ is $w(u)\le1/3$, with the minimum uniquely at $u^3$.

It follows that $w(Y)\le1$. Otherwise the right side of the first identity would be 1 to depth strictly bigger than one, and its ratio with the chosen rational unit would be a cube of integral depth $e$, impossible. If $0<w(Y)<1$, the same ratio has depth $w(Y)$, forcing $ew(Y)\equiv0\bmod3$. If $w(Y)<0$, the valuation of the right side is $w(Y)$, again giving that congruence. It holds trivially for $w(Y)=0$. In particular
$$
   ew(Y)\equiv0\pmod3\quad\text{or}\quad w(Y)=1.
$$

Now $w(z)=1+w(Y)-n<0$, and $w(az+27)=1+w(Y)$ since $w(Y)\le1$. Thus
$$
 \begin{aligned}
      ew(U)&\equiv2e(1+w(Y)-n)
                   \equiv 2e(1+w(Y))\not\equiv0\pmod3,\\
      ew(T)&\equiv 2en+2e(1+w(Y)-n)+e(1+w(Y))
                   \equiv0\pmod3 .
 \end{aligned}
$$
The nonvanishing uses $3\nmid e$, also in the exceptional case $w(Y)=1$. In the audit the correction on $b$ is $\epsilon\kappa(U)$ modulo $d,\tau$, and both of the latter have zero valuation modulo three.

Every first odd elliptic reading on $E(T)$ has zero valuation modulo three, by rescaling to $T$ a unit and considering $Y_0(Y_0+T)=X_0^3$. For $w(Y_0)>0$ the other factor is a unit. For $w(Y_0)<0$ the two valuations agree. The exceptional torsion readings are unit classes as well.

Likewise let $r_1=(1+a/3)^3,\ r_2=(1-a/3)^3$, both units. On
$$
                 T X_0^3=(Z-r_1)(Z-r_2)/Z
$$
the valuation of the right side equals $-w(Z)$ when $w(Z)>0$, and $w(Z)$ when $w(Z)<0$. Thus the $Z$ reading is always a unit class, also for every closed point over any finite extension of $L$ in its own integral valuation. The regularized values at zero and infinity are $r_1r_2/T$ and $T$, both units after rescaling. Norms send unit classes to unit classes. The rational branch point at infinity identifies the local Jacobian with divisor classes represented by local degree-zero divisors, so every first $t$ reading is covered. No constraint on the other entry is needed.

The map $g$ sends the surface $t$ coordinate to $b$ and $e$ to $z$ on reduction. The two true scalar sources for $b$ are therefore the repeated elliptic and the surface $t$ reading. Neither in sum nor individually can they remove the calculated correction. This proves the proposition.

## Locally soluble example

Take $a=729/4$. Then
$$
   a^2+27=\frac{27\cdot19699}{16},\qquad
   D=3^9\frac{19699}{32},\qquad
   D/3^9\equiv5\pmod9.
$$
The integer 19699 is prime by trial division through 140 and $9345^3\equiv3\bmod19699$. Hence [the local criterion](additive-index.md) gives points everywhere. The character $\theta$ is nonzero because the two factors $a\pm3\ell$ have disjoint ramification at 19699 with multiplicity one. Also $v_3(h_0)=-1$ gives independence of $\mathscr L,d$. Thus this lies in the non-elementary range of the tangent problem.
