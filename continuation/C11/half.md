# C11 · Two surviving reductions at $v(y)=3/2$

Provisional continuation of `additive.md`, 22 December 2026. Assume the additive unramified elliptic hypotheses there, $d=5$, and keep $U=u/(3^j\xi)$, $V=z/(3^k\xi)$, $w=UV^3/D^2$ as normalized in (1) there. Put $h=y/x$ and take the lower direction of the central valuation, writing $v(y)=3q<5/2$. Then
$$
                x\sim h^2,\qquad y\sim h^3,\qquad v(h)=q.
$$
The notation $a\sim b$ means $v(a-b)>v(b)$. I obtain the following further necessary conditions.

* $U-1\sim h^2/3$ for $1/2<q<5/6$, and no pole of $u$ occurs with $3/2<v(y)\le3$.
* At $q=1/2$ set $T=\overline{h^2/3}$. There are just two possibilities left by the present argument:
$$
 (\bar U,\bar V)=(1+T,1)\quad\text{or}\quad
                  ((1+T)^{-2},1+T).                              \tag{1}
$$
In both cases $\bar w=1+T$. This is not yet an exclusion of either case.

## 1. Two tools for the annulus

For $q<5/6$ we can use $h$ itself as annular coordinate over $\mathbf Q_3$. Indeed substituting $x=h^2 X$ into the equation and dividing by $h^6$ gives a simple root $X\sim1$ by Hensel, since $v(\alpha/h^2),v(\beta/h^4),v(\gamma/h^6)>0$. This works uniformly on each closed subannulus. Thus for $q=a/b$ in lowest terms the residual field is $\mathbf F_3(T_q)$ with $T_q=\overline{h^b/3^a}$. The value group is $\tfrac1b\mathbf Z$.

We use the usual elementary Gauss rules. On a closed annulus a meromorphic function has continuous piecewise affine valuation. At a given radius one divides by a monomial of the right valuation and reduces. The two adjoining leading monomials come from taking the leading term at zero or infinity of this rational residue in $T_q$. At a nonzero finite geometric direction the order of a reduced function is the number of zeros minus poles in that open disc, counted with multiplicities. This last statement uses the geometric parameter $h/3^q$ after extending constants, so $T_q$ becomes its $b$th power, including any inseparable multiplicity. These facts follow by writing a quotient of Laurent series. Extremal terms of least valuation give the adjacent slopes. At a fixed nonzero direction one may translate the scaled coordinate to that direction, then use the ordinary Newton polygon on the open unit disc for numerator and denominator. Thus a nonconstant residue of degree $m$ costs at least $bm$ in total degree for a normalized function of value zero. The global slope relative to $q$ for a function $L$ equals the number of zeros minus poles of $L$ with $v(y)>3q$ on an interval avoiding the finitely many divisor radii, by the norm argument of `additive.md`, §3.

**Square test.** Write $H=w-1$, $S=Y/D^3$. Suppose $v(u)\ge0$, $0\le l=v(H)<2/3$. By the signed norm and trace identities (3) of `result.md`,
$$
   \operatorname{Nm}(S-1)\sim H^3,\qquad
   v(\operatorname{Tr}(S-1))>3l/2 .
$$
Writing $S-1=A_*+\lambda B_*$ over the ground field gives $3B_*^2\sim H^3$. In particular if $M=h^2/3$ or $3/h^2$ and $v(M)=l$, then $\overline{H/M}$ is a square in the ground residue field, since $M^3/3$ is a square.

Suppose a normalization with $w=U_* V_*^3/D^2$ has $U_*-1\sim M$ and $0<v(M)<2/3$. Here $U_*,V_*$ may both be the negatives of $U,V$. If coming from one side $3v(V_*-1)>v(M)$, the inequality cannot first turn to equality while $U_*-1\sim M$. In fact equality is possible only at rational $q=a/b$ with $3\nmid b$. Then
$$
 \overline{(V_*-1)^3/M}=T_q^i G(T_q)^3,\quad 3\nmid i,
$$
because the $h$-exponent in the quotient is $\pm2$ modulo three. Thus $\overline{H/M}=1+T_q^i G^3$, since the other terms in expanding the cube have higher valuation. This is not a square. The nonconstant function $T_q^i G^3$ takes the value $-1$ at some nonzero finite point and has nonzero derivative there by logarithmic differentiation. This proves the test. It also applies at a potential turn of $U_*-1$ whenever the residue of $(U_*-1)/M$ remains one.

## 2. The endpoint $q=3/5$ and the continuation to $q=1/2$

Starting at $q=2/3$ we have $U-1\sim M=h^2/3$ and $v(V-1)\ge1/3$ by `additive.md`. For $3/5<q<2/3$ the preceding test gives $3v(V-1)>v(M)$. At $q=3/5$ this is still strict by the value group. Let $R=\overline{(U-1)/M}$ there. It is a square by the test, and $R(0)=1$ by the adjacent monomial. The residue
$$
                   \overline{(U-1)^5/3}=T_q^2 R^5
$$
has degree at most five by the value and residue indices over $\mathbf Q_3(U-1)$. It is nonconstant by its order at zero. Each finite nonzero zero or pole of $R$ would give an order at least ten in absolute value, so $R=1$.

No pole of $u$ occurs at this radius. One would cost all five poles, since the denominator of $v(h)$ is five. The monomial reduction of $(U-1)$ after scaling forces at least the same number of zeros of $(U-1)$ at this radius, by the open-disc rule of §1. But the slope two just on the larger-$q$ side forces at least two more zeros of $(U-1)$ there, impossible. There is no other possible radius of poles between $1/2$ and $2/3$ by the denominator bound. Thus $v(U-1)$ is concave. Below $3/5$ any first turn of $2q-1$ would have to be to $n+kq$ with $3\le k\le5$, $n$ integral. Equating the two shows there is no such turn strictly between $1/2$ and $3/5$. Concavity for $v(U-1-x/3)$ gives the same monomial through the open interval as in `additive.md`. Hence $3v(V-1)>2q-1$ throughout by §1. In particular $v(U-1)=0$, $v(V-1)\ge0$ at $q=1/2$.

## 3. A finite rational-function test

At $q=1/2$, put $A=\bar U$, $B=\bar V$. The preceding monomials give $A=1+T+O(T^2)$ and $B(0)=1$. The index bound gives $m=\deg A\le2$. The square test at $l=0$ now gives
$$
                     AB^3=1+T C(T)^2,qquad C(0)=1 .            \tag{2}
$$
In particular $AB^3$ cannot be constant, since $A'(0)=1$. Over $\overline{\mathbf F}_3$ set $T=\tau^2$, $R=\tau C(\tau^2)$. This is separable by its derivative at zero. For the three values $\infty,\pm\sqrt{-1}$ every ramification index of $R$ outside the support of $\operatorname{div}(A(\tau^2))$ is divisible by three. This follows from the orders of $1+R^2$, which at poles are twice the pole orders. The different at any such point has at least the full ramification index. At each exceptional point it has at least that index minus one. Thus
$$
              2\deg R-2\ \ge\ 3\deg R-4m,\qquad \deg R\le4m-2 .
$$
The script `half.py` enumerates the coprime numerator and denominator of $A$ with constant terms one and the indicated linear coefficient of $A$, then the coprime numerator and denominator of $C$ with constant terms one and these bounds. It tests that the two polynomials of the reduced fraction $(1+TC^2)/A$ are supported in degrees divisible by three. This is equivalent to a cube over $\mathbf F_3$. Its output in `half.log` has eleven triples.

## 4. Directions requiring poles

Here is a useful geometric check independent of the finite enumeration. At any $q<5/6$ with $v(u)\ge0$, consider a nonzero finite geometric direction. If that open disc has no pole of $u$, then $v(u)\ge0$ throughout it by the maximum principle. On such a disc $w$ cannot take the value
$$
                   w_c=4+\theta/3
$$
if $v(w-w_c)<5/6$ at the boundary. Here $\theta$ is a root of the target cubic in $x$ with $A=6$, $B=9$ (the letters in this definition are the original elliptic coefficients). In particular $v(\theta)=5/3$ and $v(w_c-1)=2/3$.

To verify this, put
$$
 F_D(w)=\tfrac14(1+(9/D-3)w)^2-w^3 .
$$
It is a square by the equation for $S$. For $D=1$, $F_1(4+x/3)$ is $-1/27$ times the indicated target cubic by `result.md`. The coefficients of $t,t^2,t^3$ in $F_1(w_c+t)$ have valuations $5/3,1,0$, since the derivative of the cubic at $\theta$ has valuation $11/3$. For $w$ integral, $v(F_D(w)-F_1(w))\ge3$ whenever $v(u)\ge0$. Thus at $v(t)=5/6$ the reduced equation after scaling is $Y_1^2=c_1 X_1-X_1^3$ with $c_1\ne0$, smooth elliptic. If $w=w_c$ at a point of the disc, follow the concentric discs about it outwards. The valuation of $w-w_c$ starts above $5/6$ and falls below that value. At a crossing with nonzero incoming slope the residue after scaling is nonconstant, by the Laurent-series or Newton-polygon calculation. The reduced equation then gives a nonconstant map from a rational residue line to a smooth elliptic curve. This is impossible, including for an inseparable map by factoring Frobenius. We can freely extend constants for this argument.

Consequently every nonzero finite root of $C$ in (2) costs at least two poles of $u$, one in each of its two geometric directions. Indeed $\bar w=1+TC^2$ and the open-disc rule forces $w-w_c$ to have a zero there. These directions do not coincide with the finite poles of $A$, since their orders in $A$ have absolute value at most two and $AB^3$ is a unit there. The finite poles of $A$ themselves cost twice their total multiplicity. Thus we require
$$
  2\deg(\operatorname{den} A)+
  2\#\{\text{distinct roots of }\operatorname{num} C\}\le5 .
$$
This excludes six triples, leaving the two of (1) and the following three, displayed as $(A,B,C)$:
$$
\begin{array}{ccc}
 (1+T^2)/(1+T)^2 & 1 & 1/(1+T)\\
 (1+T)^2/(1-T)^2 & 1 & 1/(1-T)\\
 (1-T)/(1+T) & (1+T)/(1-T)&1/(1-T).
\end{array}                                                        \tag{3}
$$

## 5. Returning toward $q=0$ excludes (3)

Use $U_*=U,V_*=V$ in the first two rows and $U_*=-U,V_*=-V$ in the last. Write $L=U_*-1$. As $q$ drops just below $1/2$, the leading terms at $T=\infty$ give
$$
                L\sim M=3/h^2,\qquad 3v(V_*-1)>v(M)=1-2q .
$$
There are already at least two poles of $u$ at $q=1/2$, so for $0<q<1/2$ any pole has $q=1/3$ by the denominator bound. The slope of $v(L)$ is at most three by the same two poles and is at least $-5$.

Consider a first departure from the two displayed conditions at a $q=a/b$ strictly between $1/6$ and $1/2$. It has to occur at a rational radius by the Gauss rules. Put $R=\overline{L/M}$. Its value at zero is one by the incoming monomial. If $R=1$, §1 rules out equality for $V_*$ and the same monomials continue. If $R$ is nonconstant then $b\le5$. Indeed any finite nonzero zero or pole of $R$ needs at least $b$ zeros or poles of $L$ by the open-disc rule. The expression
$$
                  \overline{L^b/3^{b-2a}}=T_q^{-2}R^b
$$
has degree at most five. This also holds for even $b$, since with $g=\gcd(2,b)$ the residue expression is the $g$th power of the generator of the residue field of $\mathbf Q_3(L)$ and the value-group index is $g$. The generator is transcendental by its order at zero. Now $b\ge3$, so $R$ cannot be a square by the order at any finite nonzero zero or pole. Consequently $3v(V_*-1)=v(M)$ by the square test, and $3\mid b-2a$. The only possibility in this interval with $3\le b\le5$ is $q=1/5$.

At $1/5$ there is no pole of $u$ and hence $R$ is a polynomial, necessarily $1+cT_q$ with $c=\pm1$ by the degree bound. The square test gives
$$
                1+T_q(c+G^3)\ \text{a square}
$$
where $G=\overline{(V_*-1)/h}$. Indeed $h^3/M=h^5/3$. The simple-root argument of §1 forces $c+G^3=0$. The zero of $R$ requires all five zeros of $L$ at $q=1/5$, by the open-disc rule. Its slope just above that radius was $-2$, hence there are exactly two poles with $q>1/5$. In particular there are no poles for $0<q<1/2$. The slope just below $1/5$ is three and $v(L)=3q$ down to $q=0$.

In this exceptional transition only, replace
$$
          U_*\longmapsto U_* /(1+ch)^3,\qquad
          V_*\longmapsto V_* (1+ch).
$$
The product is unchanged. At $q=1/5$ the new $L/M$ has residue one and $3v(V_*-1)>v(M)$ by $G=-c$. The new $L$ is integral for $0<q<1/5$ and has no poles there, since the above coordinate has $v(h)>0$. Its valuation is concave there, with each linear segment $n+mq$ for integers $n,m$. Any such segment has intercept $n\ge0$ by concavity and integrality approaching zero. Thus the first turn from $1-2q$ as $q$ decreases can only be at $1/(m+2)$ with $m\ge4$, hence at or below $1/6$. Nor can the residue differ from the monomial at an interior radius without a turn, since there are no poles. The square test of §1 prevents any earlier equality of $3v(V_*-1)$ with $v(M)$.

We arrive in all cases at $q=1/6$ with $v(L)=2/3$ and $3v(V_*-1)>2/3$, the inequality being strict since the group is $\tfrac16\mathbf Z$. At valuation $2/3$ the earlier square test no longer applies directly. However we do not need it. The residue
$$
                R=\overline{L/M}=\overline{(w-1)/M}
$$
is a polynomial with $R(0)=1$, since the disc directions have no poles of $L$ (a pole of $u$ here would have degree at least six). Over extended constants use $t=h/3^{1/6}$. The residue of $(w-w_c)/3^{2/3}$ is
$$
                   t^{-2} R(t^6)-c_2,\qquad c_2\ne0 .
$$
It has a nonzero finite zero, since $R(t^6)-c_2t^2$ has constant coefficient one and nonzero quadratic coefficient. This direction has no pole of $u$, contradicting §4. This excludes all of (3), proving (1).

The finite checks are in `half.py` and `half.log`. The argument at the last radius deliberately uses the good elliptic chart, since the extra norm term has the same valuation as $H^3$ there.
