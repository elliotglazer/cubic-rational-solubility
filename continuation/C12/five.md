# C12. A hidden degree-five elliptic factor

Use the ordered Picard identification and notation of [invariant.md](invariant.md) §7. In particular $a=\alpha^3,\ t=\alpha+\alpha^{-1}$, and after rescaling the line the four labels are
$$
  x=a-h^3,\qquad y=a(1-ah^3),\qquad u=ax,\qquad v=y/a .
$$
The scalar of the Picard equation can be arbitrary. Write $s=h+1/h$. Suppose
$$
                     t=\frac{4s-7}{s-4}.                         \tag{219}
$$
We exclude the same degeneracies as in that note. In particular, $a\ne\pm1$, all finite roots are distinct and nonzero, $h\ne0,\pm1$, and $\alpha$ is nonreal of norm one. On this locus both (193) readings vanish identically, and the mixed threefold already has an elliptic factor with residual axis $w=e+t_{\rm vec}$, where $t_{\rm vec}=P_u-P_v$ denotes the vector, distinct from the parameter $t$.

## 1. The two cube identities

Use $M_0,L_0,R_0$ of (193) and $D_0=(s-4)\sqrt{-3(t^2-4)}/3$. Then
$$
      M_0=\frac{s-1}{s-4}(h+\zeta)^3,\qquad
      R_0=\left(\frac{3+D_0}{3-D_0}\right)^3 .
$$
Indeed $1+h^3=h(h+1)(s-1)$, $1-t=-3(s-1)/(s-4)$, giving the first identity. Also
$$
  D_0^2=9-4(s-1)^2,\qquad
  \frac{(s-4)L_0}{3}=-9\,\frac{(s-1)^2-3}{(s-1)^2-9}.
$$
The second identity follows by taking the difference and sum with $D_0$ and simplifying. Thus both ratios are cubes before adjoining any rotation fields.

## 2. The degree-five map

Put
$$
    m=\frac{x+u+y+v}{4},\quad b_*=\frac{x+u-y-v}{6},\quad T=(T_{\rm old}-m)/b_* .
$$
Here $b_*=(a^2-1)(1+h^3)/6$ is nonzero. Let $P,Q$ be the monic quadratics with the normalized images of $x,u$ and $y,v$, respectively, as roots. Put
$$
 r=\frac{a-1}{a+1},\qquad z=\frac{1-h^3}{1+h^3},\qquad
 A=-\frac{9(s-1)^2rz}{2(5s-11)(s+1)},\qquad
 C=A\,\frac{10s^2-11s-26}{3(2s+1)(s-2)},\qquad
 D=8A\,\frac{(2s+1)(s-2)}{(s-1)^2}.
$$
All displayed denominators and $D$ are nonzero. Indeed at $s=11/5$ we would have $t=-1,\ a=1$. Since $s$ is real with $|s|>2$ and $|t|<2$, (219) gives $2<s<5/2$.

There is a polynomial identity
$$
       P(T)(T-A+1)^3-Q(T)(T-A-1)^3=D(T-C)^3 .                    \tag{220}
$$
For verification, the sums of the pairs are $3,-3$, and the differences are $-3(r+z),3(z-r)$. Hence $P,Q$ have constant coefficients $9(1-(r+z)^2)/4,\ 9(1-(r-z)^2)/4$. Substitute
$$
  r^2=\frac{(2s+1)(5s-11)^2}{27(2s-5)(s-1)^2},\quad
  z^2=\frac{(s-2)(s+1)^2}{(s+2)(s-1)^2},\quad
  A^2=\frac{3(2s+1)(s-2)}{4(2s-5)(s+2)}
$$
from $a+a^{-1}=t^3-3t$ and (219). The coefficients at degrees $5,4$ cancel. The remaining coefficients in descending order reduce to $6A-9rz=D,\ -3CD,\ 3C^2D,\ -C^3D$. This proves (220).

In normalized coordinates let the Picard equation be $Y^3=a_*P Q$. Define
$$
        X=\frac{P(T)(T-A+1)^3}{Q(T)(T-A-1)^3},\qquad
        Z=\frac{Y(T-A+1)(T-C)}{Q(T)(T-A-1)^2}.
$$
Then $Z^3=(a_*/D)X(X-1)$ by (220). This is a map to a smooth elliptic curve with its usual zero at infinity. The numerator and denominator of $X$ have no common root. Such a root would require a simple quadratic root on one side and a triple term on the other side. The difference would vanish simply, contradicting (220). Thus $X$ has degree five on the $T$-line. Both projections to the base lines have degree three, so the map of curves has degree five. It respects the order-three deck actions.

On the elliptic curve take the ramification divisor class from $X=0$ minus that from $X=\infty$. Its pullback is the class
$$
        P_x+P_u-P_y-P_v=w .
$$
Indeed the extra zero and pole fibres from the displayed cube factors are full fibres of the degree-three $T$-projection, hence linearly equivalent. This argument also accommodates a cube factor at a quadratic root by adding multiplicities. The induced pullback on Jacobians has composite with its adjoint equal to $[5]$, and is injective. Otherwise it would factor through a nontrivial elliptic isogeny of degree dividing five, giving a degree-one map from the genus-three curve to an elliptic curve. The pulled-back polarization has degree five in the sense of the Hermitian norm. In particular the orthogonal projector is integral at three, commutes with Galois over the ordered field, and reduces to $P_w$. The orthogonal summand and the projector persist under arbitrary deck twists.

## 3. Scope

Examples on (219) include $(t,h)=(-10/11,2/3),\,(-8/13,4/5),\,(-17/22,5/7),\,(-16/23,3/4),\,(-31/26,3/5)$. For these, vanishing through higher off-block tests has a geometric explanation. They do not give examples of the case with geometrically simple mixed factor. No converse to (219) from (193) is claimed. Deciding whether the simultaneous cube conditions always force such an elliptic factor remains open here.
