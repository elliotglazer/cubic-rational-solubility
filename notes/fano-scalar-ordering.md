# Exact scalar opposition and the ordering sign

This supplements paper/scalarzero.tex. It treats only the indicated first-digit equations, not existence of a marked cubic surface with prescribed coordinates or local solubility.

## 1. A larger ordering subgroup where exact zero is impossible

Let the Galois group over $k=\mathbf Q(\zeta)$ on the four finite labels preserve the unordered partition $12|34$. Suppose over its ordering field
\[
 s^3=x-y,\qquad u^3=x(y-1),\qquad v^3=y(x-1)
\]
with distinct labels $(x,y,0,1,\infty)$. As in scalarzero set $b=u/v,\ c=s/v$, so that $b^3+c^3=1$ and $bc\ne0$. The two simple permutations $(12),(34)$ send $(b^3,c^3)$ to $(b^{-3},-c^3/b^3)$, whereas $(13)(24)$ fixes this pair. Thus the subgroup of even permutations preserves both elements. If all permutations in the Galois image are even, the two elements are cubes in $k$, since the ordering field has degree a power of two. This is impossible by the nine-flex calculation over $k$ in scalarzero. In particular, this extends the last paragraph there from $\{1,(12)(34)\}$ to the whole Klein four.

In the residual basis $e=(1,1,-1,-1),e_1=(1,-1,0,0),e_2=(0,0,1,-1)$, the signed permutation on $(e_1,e_2)$ has product of its two signs equal to the parity of the permutation on the four labels. Multiplication by a common sign does not affect this. Thus one can test the criterion directly on the residual definite plane after the gluing identification.

More generally, if the parity field is quadratic with involution $\sigma$, the two cubes descend as cubes to that field. Choose $b$ with $b^\sigma=1/b$ (automatic for any root, since $\sigma$ fixes $\mu_3$ and has order two). Likewise $c^\sigma=-c/b$ up to a cube root of unity. Rescaling $b$ makes the latter identity exact while retaining the former. Then
\[
       w=(1-b)/c,\qquad z=(1+b)/c,\qquad
       w\in k^\times,\qquad z^\sigma=-z,\qquad
       w^3+3wz^2=4.
\]
Consequently $z\ne0$ in the genuinely varying case where $b^3\ne b^{-3}$. When $z=0$, $b=-1$ gives $c^3=2$, impossible over a quadratic extension of $k$. The parity field is necessarily determined by the square class of $(4-w^3)/(3w)$ in $k$.

## 2. A cyclic quartic example that survives all first-digit equations

Set $r=\sqrt5,\ w=3/2,\ z=r/6,\ b=(z-w)/(z+w),\ c=2/(z+w)$.
Then $b^3+c^3=1$ and $r\mapsto-r$ takes $(b,c)$ to $(b^{-1},-c/b)$.
Put
\[
 s=(1+r)/2,\qquad C=(1+b^3)/(1-b^3)=31r/108,\qquad
 Y^2=1+s^6+2Cs^3=139r s^3/54.
\]
Since $s^3=2+r$ has norm $-1$, the norm of the last expression is $5(139/54)^2$, nonsquare in $\mathbf Q$ or $k$. The extension adjoining $r,Y$ is cyclic quartic over either base, with generator
\[
             \gamma(r)=-r,\qquad \gamma(s)=-1/s,\qquad
             \gamma(Y)=Y/s^3.
\]
Indeed the conjugate of $Y^2$ is $Y^2/s^6$ and $\gamma^2(Y)=-Y$. Define
\[
 x=(1+s^3+Y)/2,\qquad y=(1-s^3+Y)/2,\qquad
 v=s/c,\qquad u=bv .
\]
Direct substitution gives the three cube equations and five distinct labels. There is no identity $x+y=1$ or $x-y=\pm1$. On these labels
\[
       \gamma(x)=(x-1)/(x-y),\qquad\gamma(y)=x/(x-y),
\]
as required for a four-cycle permuting the two pairs. Modulo cubes $p=[x/y],\ q=[x/(x-1)]$ satisfy $\gamma p=-q,\ \gamma q=p$. In fact the first follows immediately, and
$\gamma(x)/(\gamma(x)-1)=(x-1)/(y-1)$ has class $p$. These are independent classes, since $\gamma^2=-1$ on their span and $p\ne0$. For the latter reduce at $61$ with $r=35,\ Y=24$, where $x/y=5$ (namely $62/(-12)$) and $5^{20}\not\equiv1\bmod61$.

There are infinitely many distinct such ordered configurations even with fixed $r,b,c$. Replace $s$ by
\[
        s_j=s\,\frac{1+jr}{1-jr}
\]
for rational $j$ near zero outside the finite degenerate set, keeping $Y_j^2=1+s_j^6+2Cs_j^3$. Then $s_j$ has norm $-1$ and $Y_j^2/s_j^3$ is a nonzero rational multiple of $r$. The same cyclic quartic and marking calculations apply, with the field now potentially varying. Taking $j$ divisible by $61$ with denominator a $61$-adic unit preserves the noncube test. Therefore a finiteness proof for arbitrary ordering signs cannot use just the radical equations, the full-rank shift and their Galois transformation laws. No assertion about the full gluing at other primes, the cubic surface obtained by Torelli or its arithmetic is implicit.
