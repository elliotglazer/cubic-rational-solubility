# Exact far comparison for arbitrary uppers

Use [the two-component calculation](tangent-mark.md), Sections 2–3, and [the local rigidity hypotheses](../C09/local-rigidity.md). Thus $n=v_3(a)\ge6$ is a multiple of three, $D$ represents a rational noncube unit class, $L$ contains $\zeta_3$ with $3\nmid[L:\mathbf Q_3]$, and we take $T$ of unit depth one over $L$. All valuations satisfy $w(3)=1$. The following comparison over **any** further finite extension $M/L$ will be useful when $M=L(\sqrt[3]D)$.

**Proposition.** Let $(s_t t+s_e e,b_t t+b_e e)$ be any genuine two-layer Kummer of $F_T$ over $M$. There is a genuine two-layer Kummer $(s_t,b'_t)$ over $M$ on $E(1/T)$ with the reversed deck such that
$$
                    b_t-b'_t\ \in\ \langle s_t,s_e,\tau\rangle.       \tag{1}
$$
Here the uppers are the marked coordinates, with the elliptic first character oriented as the surface $t$ coordinate and the lower compared using the same first action digit $\tau$. In particular their difference is a character. This is an exact statement on classes modulo cubes. If $s_e$ is itself in $K_M(1/T)$ then its contribution can be absorbed in $b'_t$ by a first Kummer, as can $s_t$ and $\tau$.

## 1. Coordinates and the pointwise comparison

Normalize the two roots by dividing $Z,r_1,r_2,T$ by $C=(\sqrt{r_1}+\sqrt{r_2})^2/4$, with the square roots near one. This is a cube change since $w(C-1)\ge n$. Write $T$ for the normalized coefficient. We have
$$
   r_1=(1+\delta)^2,\quad r_2=(1-\delta)^2,\quad w(\delta)=n,
   \qquad TX^3=(Z-r_1)(Z-r_2)/Z .
$$
Take $s^3=-T$, $u=1/(sX)$, $y=(2Z-TX^3-r_1-r_2)/(TX^3)$, so
$$
 y^2=(1-4u^3)(1-4\delta^2u^3).
$$
We use the far testing function $f=y-R(u)$ where
$$
 R=\ell(r_0+r'_1 u)+\delta r'_2 u^2+4\delta r'_3 u^3,\qquad
 (r_0,r'_1)=(-1,2)+O(\delta/\ell),\quad
 w(r'_2)=0,\quad w(r'_3-1)\ge n-3/2.
$$
The limiting elliptic has $y_f^2=1-4u_f^3$, $f_E=y_f-\ell(2u_f-1)$,
$$
                  X_E=(s/T)u_f,\qquad Y_E=(y_f-1)/(2T).
$$
It is $E(1/T)$ with the reversed deck. At its point at infinity $O$ the regularized value of $f_E$ is $2T$ up to a cube. This follows from the leading term $2TY_E$.

For every point $P$ outside a finite exceptional set, defined over a finite extension $M'/M$, we will obtain an elliptic point $P_E$ over $M'$ with
$$
            Y_E(P_E)\sim Z(P),\qquad
 \frac{f(P)}{f_E(P_E)}\sim \frac{Z-r_1}{Z-r_2}.                       \tag{2}
$$
The first equivalence is over $M'$, using regularized value one at $O$, the second over $M'(s)$. Write $k=w(Z-1)$.

**The region $k\le3$.** Take
$$
                     u_f=u,\qquad y_f=y/\sqrt{1-4\delta^2u^3}
$$
with the square root near one. Then $X_E=1/(TX)$ and the point is defined over $M'$. The ratio on the right of (2) is a cube, since $n-k\ge3$. Also
$$
   \frac{y_f+1}{y_f-1}=\frac{(y_f+1)^2TX^3}{4}\sim Y_E,\qquad
   \frac{(y+1)^2TX^3}{4Z}
     =\frac{(Z-1-\delta^2)^2}{(Z-r_1)(Z-r_2)}\sim1 .
$$
For $k>0$ we have $w(u)=-2k/3$, $w(y)=w(y_f)=-k$, so $(y_f+1)/(y+1)$ differs from one to depth at least $2n-2k$. For $k\le0$ put $j=|w(Z)|$. Then $w(u)=j/3$, $w(y)\ge0$ and $w(y_f-y)\ge2n+j$. The preceding square identity gives $w(y+1)\le j$. Thus the displayed formulas prove the first equivalence in both cases.

For $k>0$ the limiting function has valuation $-k$ since $\ell(2u-1)$ has strictly larger valuation. The relative change from the cubic perturbation of $R$ has depth at least $n-k$, and the other errors are at least as deep. For $k\le0$ at least one of $y_f\pm\ell(2u-1)$ has valuation at most $1/2$. Indeed if $\bar u=1/2$ then $1-4\bar u^3\ne0$ in the residue field. The corresponding value $y\pm R$ differs by a term of valuation at least $n$. We may use either sign because the products of opposite signs are $-4$ times cubes in both models. This proves the second equivalence.

**The region $k>3$.** Take $P_E=O$. Now $Z\sim1$, proving the first equivalence. Write $a_i=w(Z-r_i)>3$. If $a_1\ge a_2$, use
$$
                     y-4\delta u^3=\frac{2Z}{Z-r_1}-1 .
$$
Its leading term is $2/(Z-r_1)$ modulo cubes. Since $w(u)=-(a_1+a_2)/3$, the relative depths of the linear, quadratic and cubic-coefficient errors in $f$ are at least
$$
             1/2+a_1/3,\qquad n-a_2/3,\qquad 2n-3/2-a_2 .
$$
Here $a_2\le n$ since the roots have distance of valuation $n$, so all three bounds exceed $3/2$. The constant error is deeper than necessary. Hence $f\sim2/(Z-r_1)$. If $a_2>a_1$ use the same calculation for $y+R$, giving $f\sim-2(Z-r_2)$. These two expressions agree over $M'(s)$ since $(Z-r_1)(Z-r_2)=TX^3 Z$ is a cube there. After division by $2T$ their common class is $(Z-r_1)/(Z-r_2)$ over that field, as required.

## 2. Passage to the Kummers

Represent a surface point by a degree-zero divisor avoiding the finite exceptional set and use the pointwise construction on its closed points. The construction is compatible with conjugation, since $P_E$ uses the prescribed near-one square root or $O$. Evaluate the first identity by norms to $M$ and the second by norms to $M(s)$ after base change, splitting the closed points if necessary. The first identity gives the same $t$ upper on the elliptic after orientation. The right hand side of the second is the raw $e$ upper, hence a fixed multiple of $s_e$ in the marked basis.

By the Weil evaluation and top assertions of the two-component calculation the left hand side reads a nonzero multiple of $b_t$ minus a nonzero multiple of $b'_t$, up to linear combinations of the two uppers. These coefficients are the same after the chosen orientation. Indeed over $L$ itself use the unramified test of Section 3 of that calculation with nonzero upper $\alpha t$. The evaluations agree modulo cubes over $L(s)$ there. Both lowers have differential $-\tau\cup\alpha$, and conjugation by an element with $\tau=1$ translates both restricted lowers by the same nonzero character $\pm\alpha$ on the kernel of $\tau$. This forces equality of the coefficients. They are geometric Weil pairings with the fixed tests, unchanged by restriction even when $\tau$ or $d$ vanishes over $M$. The difference of the lowers over $M$ therefore belongs to the span of $s_t,s_e$ after restriction to $M(s)$. The kernel is generated by $\tau$, proving (1).
