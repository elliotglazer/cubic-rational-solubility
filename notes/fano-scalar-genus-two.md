# The scalar Picard surface (2,2). Classification through degree two in either coordinate

Research note, 22 December 2026. Use the coordinates of fano-scalar-picard-22.md. Over the complex numbers put
\[
 a^3=x-y,\qquad b^3=x(y-1)/(y(x-1)).
\]
Work with curves whose generic point has distinct five labels, and exclude
$x-y=\pm1$ and $x+y=1$, since the latter symmetries give the extra elliptic factor. Write
\[
 Z^2=(1-b^3)((1+a^3)^2-b^3(1-a^3)^2).
 \tag{1}
\]
Here $Z=(1-b^3)(x+y-1)$, and $x,y$ are recovered from $a,b,Z$ on the open set. If either $a$ or $b$ is constant, the other is a parameter on a smooth genus-two hyperelliptic curve, so there is no low-genus moving family. The possible constant exceptions amount to coincident labels, the excluded reflections, or coordinate points at infinity. In particular $b^3=1$ cannot occur at the generic point.

**Proposition.** Let $B$ be the normalization of the image of a nonconstant such curve of genus at most one in (1). Both $m=\deg a$ and $n=\deg b$ on $B$ are at least two. If $m=2$ or $n=2$, the image is invariant under $Z\mapsto-Z$. Consequently either
$b=f(a)$ with $m=2$ or $a=f(b)$ with $n=2$ for some rational function $f$. The actual quadratic cover is the one obtained by substituting $f$ in (1) and requires only two or four branch points. In particular a degree-two projection that is birational on the image in the $(a,b)$-plane and has another coordinate of odd degree gives no such case.

## 1. Extremal elliptic surfaces

We use the two genus-two quotients of the family
\[
 \mathcal C_t:\quad Y^2=X^6+2\frac{1+t}{1-t}X^3+1,\qquad q=4t/(1-t).
\]
The first comes from $r=X+1/X,\ s=Y(X+1)/X^2$, so
$s^2=(r+2)(r^3-3r+2(1+t)/(1-t))$. Put
$U=q/(r+2), V=q s/(r+2)^2$. Then
\[
 E_t:\quad V^2=U^3+(q-3U)^2.
\]
The other uses $X\mapsto-X,\ t\mapsto1/t$. The involutions are $(X,Y)\mapsto(1/X,\pm Y/X^3)$, differing by the hyperelliptic involution. Thus the two maps from the genus-two Jacobian to the elliptic curves give an isogeny with kernel killed by two. Indeed applying the two pullback-pushforward operators and adding gives multiplication by two.

Over $\C(t)$ the discriminant is a nonzero constant times $q^3(q+4)$ (up to powers of the Weierstrass scaling) and the fourth invariant is linear in $q$ and nonzero at $q=0,-4$. Thus the fibres at $t=0,\infty,1$ are respectively $I_3,I_1,IV^*$. At $t=1$ multiply the two Weierstrass coordinates by powers two and three of $1-t$, giving minimal discriminant valuation eight and fourth-invariant valuation three. We use the Kodaira table and the Hodge and rank formulas in Schütt--Shioda, [Elliptic surfaces](https://arxiv.org/pdf/0907.0298), Sections 4, 6 and 7, in particular Corollary 6.13.

Over $\C(b)$ with $t=b^3$ these fibres become $I_9,I_3,3IV^*$. The Euler number is 36, $\chi=3$ and $h^{1,1}=30$. The zero section, a fibre and the remaining reducible-fibre components already have rank $2+8+2+18=30$. Thus the elliptic Mordell--Weil rank is zero. The torsion has order at most three by the order-three additive monodromy, whose difference from the identity has determinant three on the rank-two integral homology.

For the other fibration put
\[
        t=a^6,\qquad r_0^3=(1+a^3)/(1-a^3),\qquad L=\C(a,r_0).
\]
The covering of the $a$-line has genus four by the six branch points. The fibres over $L$ are three $I_{18}$ and three $I_6$, since the cubic ramification at $t=1$ gives good reduction. Here $\chi=6$, $h^{1,1}=68$ and $2+3\cdot17+3\cdot5=68$. Again the rank is zero. The same statements apply to $E_{1/t}$ because $b\mapsto1/b$ or $(a,r_0)\mapsto(1/a,-r_0)$ gives the alternate parameter.

We need the exponent of the torsion over $L$. Let $A,B$ be positive meridians of $\infty,0$ respectively, oriented and based so that their product is conjugate to the inverse meridian at 1. In an integral homology basis their matrices are
\[
 A=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
 B=\begin{pmatrix}1&0\\-3&1\end{pmatrix}
\]
up to simultaneous change in orientation. Indeed they are positive transvections of lengths 1 and 3. The trace of the product is $2-3j^2=-1$ with $j$ the intersection of primitive vanishing vectors, so the vectors form an integral basis. The word $A^2B^2$ lies in the subgroup for $L$. Each of $A,B$ multiplies $a$ by a primitive sixth root, with opposite exponents. Either therefore sends $r_0$ to a cube root of unity divided by $r_0$. Its square fixes $r_0$. Since
\[
             A^2B^2-1=\begin{pmatrix}-12&2\\-6&0\end{pmatrix},
\]
the fixed torsion in $(\Q/\Z)^2$ is contained in $(\tfrac16\Z/\Z)\oplus(\tfrac12\Z/\Z)$.

## 2. Rational divisor classes on the two fibres

For the projection to $b$ use $X=a,Y=Z/(1-b^3)$ in $\mathcal C_{b^3}$. For projection to $a$ pass to $L$ and use $X=-b/r_0,Y=Z/(1+a^3)$ in $\mathcal C_{a^6}$. In either genus-two curve over its **original** parameter field, write $P,P'$ for the two rational points of the coordinate zero, and $Q,Q'$ for those at infinity. Put $K=P+P'=Q+Q'$ for its canonical class. All four are totally ramified for the cyclic degree-three quotient by coordinate rotation, whose genus is zero by Riemann--Hurwitz. Thus all four point differences are killed by three. The degree-one class $H=2P-P'$ has $2H=K$. With $p=P-H,\ q_0=Q-H$, the four differences with $H$ are $\pm p,\pm q_0$. These are four distinct elements of order three by injectivity of the Abel map. Hence $p,q_0$ generate a group of order nine. By Section 1 this is the entire odd part of the rational Jacobian group, and every rational class has finite order after subtracting its degree times $H$.

For projection to $b$ there is no rational two-torsion. The Weierstrass points are transitive. Indeed their cubed coordinates solve a quadratic with discriminant a square times $b^3$, and over $\C(\sqrt b)$ one obtains the two noncube values $-(1\pm b^{3/2})/(1\mp b^{3/2})$, as seen at a simple zero. Two-torsion corresponds to even subsets of the six labels modulo complementation, every nonzero class represented uniquely by a pair.

For projection to $a$ the six branch points comprise three fixed points $W_i$ with $b^3=1$ and a three-cycle with $b^3=r_0^6$. Thus the three rational differences between the fixed points give the entire rational two-torsion. Equivalently the nonzero classes are $W_i-H$, since $2W_i=K$ and all three displayed classes are distinct. To check nonzero here, rotation fixes $H$ and permutes the $W_i$, and the Abel map is injective. There is no rational point of order four. Each nonzero rational two-torsion difference remains nonzero on the first elliptic quotient after passing to $L$. Indeed the three fixed labels have distinct images there because inversion $X\mapsto1/X$ sends each to the other triple. A rational point of order four would therefore give elliptic torsion of order four over $L$, excluded above.

It follows that the only rational points on each genus-two fibre are $P,P',Q,Q'$ and in the second case also the three $W_i$. Here is the detail. If a point has class $H+\epsilon$ with $\epsilon$ in the three-part, rotation fixes it, hence it is in the four-point list. For a nonzero two-part it has class $W_i+\epsilon$. If $\epsilon\ne0$ this would give a degree-three function with divisor $3R-3W_i$, impossible at a Weierstrass point since $h^0(3W_i)=h^0(2W_i)=2$. All listed points are boundary, proving the exclusion of a degree-one coordinate.

## 3. Degree two

Every degree-two class other than $K$ has a unique effective representative. With trivial two-part, the eight nonzero three-parts give precisely the sums of two of $P,P',Q,Q'$ (allowing repetition). With nontrivial two-part, the classes $K+(W_i-H)$ are sums of two fixed Weierstrass points. Adding any of $\pm p,\pm q_0$ to each gives again split representatives. This leaves only the twelve possibilities
\[
                 P+Q+W_i-H
\]
with the two signs of $P$ and the two signs of $Q$ allowed, and only for projection to $a$.

Rotate $b$ so that $W_i=(1,0)$, and write the curve as
\[
           v^2=(1-b^3)(1-A^2b^3),\qquad
           A=\pm\frac{1-a^3}{1+a^3}.
\]
Choose the sign of $v$ so that $P=(0,1)$, and that of $A$ so that $v/b^3=A$ at $Q$. The class in question is $Q+W_i+P'-P$. Consider the function
\[
          \frac{v+A b^3+(1-A)b^2-1}{b(b-1)}.
\]
It has precisely three simple poles at $Q,W_i,P'$ and one zero at $P$. The other zeros give the indicated degree-two divisor. Subtracting the square of $A b^3+(1-A)b^2-1$ from $v^2$ and cancelling the known factors gives
\[
                2A b^2+(A+1)b+2=0.
\]
Its discriminant is $A^2-14A+1$, with six simple zeros as a function of $a$ and only even poles. Hence the normalization has genus two. This also excludes those twelve classes.

The remaining degree-two case is the canonical class, whose divisors are exactly the hyperelliptic pairs. This proves the proposition. It does not exclude general rational graphs with two or four residual branch points and does not bound both degrees on arbitrary low-genus curves.
