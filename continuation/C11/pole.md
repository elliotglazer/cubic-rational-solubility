# C11 · A local dichotomy toward a pole

Provisional calculation, 22 December 2026. This argument needs only the signed equation, not the elliptic isogeny. Use the signs of `result.md`, so $D=1+3u^2$, $S=Y/D^3$, $w=9uz^3/D^2$ and
$$
 H=w-1,\quad
 N(S-1)=H^3+3H^2+9w/D,\qquad
 \operatorname{Tr}(S-1)=3H-9w/D.
$$
Use $v(3)=1$ and write $R=z/u$, $\delta=1/(3u^2)$. Then $w=R^3/(1+\delta)^2$, $1/D=\delta/(1+\delta)$, $t=(1+\delta)/R$.

## 1. An obstruction on arbitrary tame Gauss annuli

At a Gauss valuation over a finite tamely ramified extension of $\mathbf Q_3$ with annular parameter $x$, **if $v(u)<-1$ then $v(R-1)\ne1/3$**. Both inequalities are strict. The signed square equation is taken in its original rational form, so $S-1=A+\lambda B$ with $A,B$ in the ground field. No assertion of algebraic independence of $\lambda$ from the completed field is needed.

Indeed suppose $v(R-1)=1/3$. For tame ramification index $e$ and uniformizer $\pi$ the radius must be $v(x)=a/(eb)$ with $\gcd(a,b)=1$ and $3\mid b$. Write $T=\overline{x^b/\pi^a}$. The leading monomial of $R-1$ is $x^k\pi^m$ times a rational residue in $T$, with $3ka+3mb=eb$. Therefore
$$
          \overline{(R-1)^3/3}=cT^i G^3,\qquad
          i=3k/b,\quad ia\equiv e\pmod3,\quad c\ne0 .
$$
This has exponent prime to three. In particular $1+cT^iG^3$ cannot be a square by its simple zeros at finite nonzero points over the algebraic closure. Now $v(\delta)>1$ gives $H\sim(R-1)^3$. The norm above has leading term $H^2(H+3)$ of value three, and the trace has valuation at least two. Thus $3B^2\sim H^2(H+3)$ and $1+\overline{H/3}$ must be a square. This contradiction proves the obstruction.

## 2. A simple pole with a full inverse disc

Suppose a simple pole of $u$ is rational over a finite unramified $K/\mathbf Q_3$ and the inverse coordinate $1/u$ parametrizes an analytic disc at the pole out to and slightly beyond $v(u)=-1/2$. Thus we can take Gauss valuations with parameter $u$ throughout $a=v(u)\le-1/2$ and slightly above. This is a size hypothesis on a disc, not a consequence of simplicity alone. Meromorphic functions can be used at these valuations.

At $a=-1/2$, put $T=\overline{3u^2}$. There are just two possibilities.

* If $v(w)=0$, then $\bar R=1+1/T$, $\bar t=1$. At the pole $R$ is a unit with residue one. The pole order of $z$ is one.
* If $v(w)<0$, then either $z$ has odd pole order at least three, or it has pole order one and the value of $t$ at the pole has positive odd valuation.

First, $v(w)>0$ is impossible at this Gauss valuation because the extension by $\lambda$ is unramified quadratic with residual square class $-T$. The trace of $S$ would be a unit and its norm of positive valuation. If $v(w)=0$ we have
$$
                   W=\bar w=\frac{T^2}{(1+T)^2}\bar R^3 .
$$
This is separable nonconstant by differentiation, so $v(H)=0$. The signed square test gives $W=1+TC^2$ for a rational $C$. To see it directly, $3B^2\sim H^3$ and $T$ represents the normalized class of three up to squares.

Set $T=\tau^2$ and $M=\tau C(\tau^2)$. The divisor of $T^2/(1+T)^2$ in the $\tau$ coordinate has support of size three. Over $\infty,\pm\sqrt{-1}$ of the separable nonconstant rational function $M$, every ramification index outside that support is divisible by three by $1+M^2=W$. The different bound gives $2\deg M-2\ge3\deg M-3$. Hence $M$ is an odd fractional linear function, either $c\tau$ or $c/\tau$. For $(1+M^2)(1+T)^2/T^2$ to be a cube, the order at $T=0$ forces $c/\tau$ and that at $T=-1$ forces $c^2=1$. This gives the asserted $\bar R$.

## 3. Propagating to the actual pole

For $-1<a<-1/2$ let $l=v(\delta)=-1-2a\in(0,1)$. Then
$$
                        3v(R-1)\ne l .
$$
Indeed if equality held then the residue of $(R-1)^3/\delta$ would be $T_0^i G^3$ up to scalar for the residue parameter $T_0$ at this radius, with $3\nmid i$. To check this, write $a=h/b$ in lowest terms and use a leading monomial $3^m u^k$ for $R-1$. The $u$-exponent of the quotient is $3k+2$, divisible by $b$, and $i=(3k+2)/b$. Thus $\overline{H/\delta}=1+cT_0^iG^3$ is nonzero and nonsquare. But $H^3$ strictly dominates the norm since $3l<1+2l,2+l$, and the squared trace has larger value. This forces $H/\delta$ to have square residue since $\delta^3/3$ is a square. This proves the claim.

In the first case of §2, $R-1\sim\delta$ just below $a=-1/2$ by the leading monomial at $T=\infty$, so $3v(R-1)>l$ throughout this interval. In the second case $3v(R-1)<l$ throughout. At $a=-1$ the value group is integral, so $v(R-1)$ is at least one in the first case and at most zero in the second. Section 1 now propagates the comparison with $1/3$ all the way down to $a\to-\infty$.

In the first case the value of $R$ at the pole is therefore a unit congruent to one. In the second case, if $R$ has a pole then its order must be even by the leading cubic term of the signed square equation at infinity. This gives odd pole order at least three for $z$. If $R$ instead has finite value $r$ then $v(r-1)\le0$ by the preceding comparison. The limiting signed square equation requires
$$
            (1-r^3)^2(1-4r^3)\in-3K^2 .
$$
For integral $r$ with residue different from one this is impossible since $K$ is unramified. If $v(r)<0$, the same relation makes $9v(r)$ odd. Thus $t=1/r$ at the pole has positive odd valuation. This possibility is real for the limiting equation itself. For instance $r=1/3$ gives $(1-4r^3)/(-3)=-23/81$, which is a square over $\mathbf Q_3$ by Hensel lifting.
