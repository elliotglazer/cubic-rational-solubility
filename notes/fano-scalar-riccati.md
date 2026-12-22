# Opposite degree bounds on the scalar Picard surface

Let $B$ be a smooth connected projective complex curve of genus $g$. Assume $a,b\in\mathbf C(B)$ are nonconstant of degrees $m,n$ and
\[
(1-b^3)\big((1+a^3)^2-b^3(1-a^3)^2\big)=Z^2
\]
with $Z\ne0$. Then
\[
       n\le20m+8g-8,\qquad m\le14n+8g-8.
\]
In particular the graph alternatives of fano-scalar-genus-two, in genus at most one, have rational function degrees at most 20 or 14 according to which projection is of degree two. These claims are auxiliary. They do not rule out simultaneous unbounded $m,n$.

We use orders of differentials in a local parameter. If a nonzero polynomial with coefficients global sections of a line bundle $L$ has root $f\in\mathbf C(B)$, then $\deg f\le\deg L$. Indeed remove common zeros and homogenize to obtain a morphism to projective coefficient space. After passing to a finite splitting cover, the pullback of its hyperplane bundle is the tensor product of all the projective root line bundles by the product-of-linear-forms map. One summand has degree the cover degree times $\deg f$, and all are nonnegative.

## 1. Bounding $b$ by $a$

Set
\[
 A=\frac{1+a^3}{1-a^3},\quad \alpha=\frac{da}{a},\quad
 \omega=\tfrac23 dA/A=(A-A^{-1})\alpha.
\]
Define quadratic differentials
\[
 P=\frac{db^2}{1-b^3},\qquad Q=\frac{(db-b\omega)^2}{1-b^3/A^2},
 \qquad U=\frac{Q-A^2P}{1-A^2},\qquad V=\frac{Q-P}{b(1-A^2)}.
\]
Here $db^2$ denotes $(db)^2$, and similarly below. Thus $P=U-bV,\ Q=U-A^2bV$. Subtract the two numerator squares to get
\[
 db=L b^2+M b+N,\qquad
 L=-\frac{U}{2A\alpha},\quad M=\frac{\omega}{2},\quad N=\frac{AV}{2\alpha}.
\]
In particular $b$ is a root of
\[
 (Lz^2+Mz+N)^2-(1-z^3)(U-zV).
\]
This quartic is nonzero. The cubic and linear coefficients are $(1+A^{-2})U/2$ and $(1+A^2)V/2$. If both vanish we have $M^2\ne0$.

Take $D$ with coefficient one over $a=0,\infty$, coefficient $s=|\operatorname{ord} A|$ over $A=0,\infty$, and $\operatorname{ord}\alpha$ elsewhere. Then $L,M,N$ have poles bounded by $D$, and $U,V$ by $2D$.

* Away from $A=0,\infty,\pm1$, for $b$ a unit at least one denominator of $P,Q$ is nonvanishing. If the other vanishes it has even order because the product is square. Writing $h=bA^{-2/3}$ locally gives $Q=A^{4/3}(dh)^2/(1-h^3)$, so both are regular. For $b$ a zero of order $i$, $P,Q$ have order at least $2i-2$ and $Q-P$ has order at least $2i-1$. A pole is handled by simultaneously inverting $b,A$, or equivalently changing $(a,b)$ to $(-a,1/b)$. This replaces $P,Q$ by $-P/b,-Q/(A^2 b)$, exchanges $U,V$ and exchanges $L,N$ up to sign.
* At $A=0$ of order $s$, $\alpha$ has order $s-1$. It suffices to show $\operatorname{ord} U\ge s-1,\ \operatorname{ord}V\ge-1$. For $b$ a unit, $P$ is regular by the square condition and $Q$ has order at least $2s-2$. For $b$ a zero of order $i$, $P$ has order $2i-2$, and $Q$ has order at least
\[
               2i-2+\max(0,2s-3i)\ \ge s-1.
\]
If $3i=2s$ and the denominator vanishes, use the local formula with $h$ a unit. The denominator then has even order by the square condition. In this case of a zero of $b$, $V$ has order at least $i-2$. For $b$ a pole of order $i$, $P,Q$ have orders at least $i-2,2s+i-2$. This proves the bounds. Inversion handles $A=\infty$.
* At a zero or pole of $a$, $t=\operatorname{ord}(1-A^2)>0$, and $\alpha$ has a simple pole. Choose $A^{-2/3}=1+O(\pi^t)$ with $\pi$ a local parameter. If $b$ is a unit, let $j=\operatorname{ord}(1-b^3)$. When $j\ge t$ both $P,Q$ have order at least $t-2$ by the derivative formula, with no parity requirement. For $0<j<t$, replacing $b$ by $h=b+O(\pi^t)$ in $P$ changes numerator and denominator by relative terms of order at least $t-j$. Since $\operatorname{ord}P=j-2$ and the factor $A^{4/3}=1+O(\pi^t)$, the difference $Q-P$ has order at least $t-2$. For $j=0$ it has order at least $t-1$. Thus $U,V$ have order at least $-2$. If $b$ has a zero of order $i$, then $h=b+O(\pi^{t+i})$, so $Q-P$ has order at least $t+2i-2$. Inversion handles poles of $b$.

The divisor $D$ has degree at most $2m+6m+(2g-2+2m)$ since $\alpha$ has simple poles precisely above $a=0,\infty$. The quartic has coefficients in $K_B^{\otimes2}(2D)$. This gives the bound for $n$.

## 2. Bounding $a$ by $b$

Adjoin $y^2=b$ and put
\[
 A=\frac{1+y^3}{1-y^3},\quad \beta=\frac{db}{b},\quad
 \theta=\tfrac13 dA/A=(A-A^{-1})\beta/4,\qquad
 \kappa=(A+A^{-1})/2=(1+b^3)/(1-b^3).
\]
The product $(1+Aa^3)(1+A^{-1}a^3)$ is a square since it equals $Z^2/(1-b^3)^2$. Define
\[
 P=\frac{(da+a\theta)^2}{1+Aa^3},\quad Q=\frac{(da-a\theta)^2}{1+A^{-1}a^3},
 \qquad U=\frac{AP-A^{-1}Q}{A-A^{-1}},\qquad V=\frac{P-Q}{a(A-A^{-1})}.
\]
Changing the sign of $y$ inverts $A$ and exchanges $P,Q$, so $U,V$ descend. We have $P=U-a A^{-1}V,\ Q=U-a A V$. Subtracting and adding the numerator squares gives
\[
 \beta\, da=a^2 U+V,\qquad (da)^2+\theta^2 a^2=(1+\kappa a^3)U-a(\kappa+a^3)V.
\]
Thus $a$ satisfies the quartic
\[
 (z^2U/\beta+V/\beta)^2+\theta^2 z^2-(1+\kappa z^3)U+z(\kappa+z^3)V.
\]
It is nonzero by the cubic and linear coefficients and $\kappa,\theta^2\ne0$.

Take $D$ with coefficient one above $b=0,\infty$, coefficient $e=\operatorname{ord}(1-b^3)$ above $b^3=1$, and $\operatorname{ord}\beta$ elsewhere. The coefficients lie in $K_B^{\otimes2}(2D)$. In the verification one may invert $a$ to assume $a$ finite. This interchanges $(P,Q)$ with $(Q/(a A),AP/a)$ and sends $(U,V)$ to $(-V,-U)$, preserving the bounds used below.

* Away from $b=0,\infty$ and $b^3=1$, the local expression with $h=aA^{1/3}$ is $P=A^{-2/3}(dh)^2/(1+h^3)$, and similarly for $Q$ with $A$ inverted. For $a$ a unit the square condition again gives regularity. For $a$ a zero of order $i$, both $P,Q$ have order at least $2i-2$ and $P-Q$ has order at least $2i-1$. Thus $U,V$ are regular.
* At $b^3=1$ choose $y$ so $A$ has a zero of order $e$. Then $\beta$ has order $e-1$. For $a$ a unit, $P,Q$ have orders at least $-2,e-2$, hence $U,V$ have order at least $e-2$. If $a$ has a zero of order $i$, $P$ has order at least $2i-2$ and $Q$ order at least
\[
                 2i-2+\max(0,e-3i).
\]
When $3i=e$ and the denominator vanishes, use the unit $aA^{-1/3}$ and the square condition. This gives $U$ regular and $V$ of order at least $i+e-2$. In particular $U$ also has order at least $e-2$ if $e\le2$. For $e>2$ the stated coefficient bound only requires that both $U,V$ have order at least $-1$, since $\kappa$ has a pole of order $e$ and division by $\beta$ costs $e-1$.
* At $b=0,\infty$ work on the local cover admitting $y$. Put $t=\operatorname{ord}(A-A^{-1})$ there. The two units $A^{1/3}, A^{-1/3}$ may be chosen to agree modulo $\pi^t$, since $A$ approaches $1$ or $-1$. Their squared factors agree to that order too. For $a$ a unit the difference $P-Q$ has order at least $t-2$ by the same three cases as in part 1, applied to $j=\operatorname{ord}(1+Aa^3)$ and the two functions $aA^{1/3},aA^{-1/3}$. If $a$ has a zero of order $i$, the difference has order at least $t+2i-2$. Hence $U,V$ have order at least $-2$ upstairs and also downstairs, since quadratic differentials with pole order two have pullbacks of pole order two, and higher poles stay higher. Now $\beta$ has a simple pole, $\kappa$ is regular, and $\theta^2=b^3\beta^2/(1-b^3)^2$ has poles of order at most two.

Here $\deg D\le2n+3n+(2g-2+2n)$, giving the second bound.
