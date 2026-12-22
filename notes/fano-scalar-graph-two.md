# No degree (2,2) graph in the scalar Picard model

Continue fano-scalar-genus-two.md. Suppose the actual image normalization $B$ has genus at most one, both $a,b$ of degree two, and the period is nonconstant and not in a rational complex geodesic. The degree-two result gives a graph $a=f(b)$ with $f$ Möbius. We exclude it below. Thus a case still open must satisfy either $m,n\ge3$, or after taking a quotient by the hyperelliptic involution it must be a rational graph of degree at least two in one direction, with two or four residual branch points.

## 1. A forced contact

By the strict inequality and the last counting argument of fano-scalar-picard-22.md §§3–4 the graph must meet at least one of $13|24,14|23$ with exceptional orders. Indeed the two lines $D_{12},D_{34}$ have total degree $2d-M$, where $M$ is the total multiplicity of the four cusps. Every cusp of multiplicity not divisible by three lies on one of these lines with the two orders summing to at least three. A type $12|34$ exceptional point costs at least two on the same two lines. Thus if all noncuspidal points of exceptional order were of this last type, one would have $2d\ge3c+2e'$, impossible.

The indicated contacts force either $b=0,a^3=-1$ or $b=\infty,a^3=1$. Inverting $b$ while replacing $a$ by its negative interchanges the conditions and preserves the square class of the graph equation. We may multiply $a$ by a cube root of unity. Hence
\[
                a=(ub-1)/(vb+1),\qquad u+v\ne0.
\]
Let $P=(1+vb)^3$, $Q=(-1+ub)^3$. The residual branch polynomial, with a square factored off, is
\[
        H=(1-b^3)G,\qquad G=(P+Q)^2/b^2-b(P-Q)^2 .
\]
It has at most four odd-order roots, including infinity if applicable.

## 2. Reduced one-parameter cases

If $u^3=v^3$, the degree of $H$ is eight, so $H,H'$ have a gcd of degree at least two. A direct calculation with coefficients of the degree zero and one subresultants shows that this requires $v=0$. In fact, when $u=v$ the joint gcd of the coefficients in $\C[v]$ is $v^{22}$ up to a unit. In the other cases put $u=\zeta^2 v_0,\ v=\zeta v_0$, choosing the primitive root. The joint gcd is $v_0^{22}$.

Hence $u^3\ne v^3$, so $H$ has degree ten. If $G$ has a root on $1-b^3=0$, then $P Q$ vanishes there. We may replace $a$ by $1/a$ (the square class is unchanged), and rotate $b$, to arrange $u=1$. Now the coefficients of the three subresultants of indices zero, one and two must vanish, since $\deg\gcd(H,H')\ge3$. Their joint gcd is
\[
                  (v+1)^{23}(v^3-1)^5
\]
up to a unit, impossible again.

## 3. The remaining case

Three odd-order roots are supplied by $1-b^3$. Therefore the degree-seven polynomial $G$ has at most one odd-order root. Set
\[
 r=(v-u)/(v+u),\qquad s=(v+u)^{-3/2},\qquad t^2=(v+u)b .
\]
In particular $rs(r^2+3)\ne0$. Up to a nonzero factor $G$ becomes $T(t)T(-t)$ for
\[
 T=12+12rt^2+(1+3r^2)t^4+
        st(8+12rt^2+6(1+r^2)t^4+(r^3+3r)t^6).
\]
The factors have no common root, since $P,Q$ have none and $T(0)\ne0$. Thus $T$ also has at most one odd-order root. It follows that the subresultants of $T,T'$ of indices zero, one and two all vanish.

Here are exact polynomial-arithmetic checks for the preceding assertions. For a polynomial $F$ in $z$ write $S_j(F)$ for the $j$-th subresultant with $F_z$. All gcds may be taken monic. The following pseudocode uses only Euclidean and determinant arithmetic over the rationals or the indicated quadratic extension.

~~~
for choice in [(q,q), (zeta^2*q,zeta*q), (1,q)]:
    H0 = specialize(H, (u,v)=choice)   # degree eight, eight, ten
    n  = degree(H0,b)
    U  = [coefficient(S_j(H0),b,i) for 0 <= j < (n-4)/2, 0 <= i <= j]
    output(gcd(U, variable=q))
# q^22, q^22, (q+1)^23*(q^3-1)^5

for i in [0,1,2]:
    h[i] = coefficient(S_2(T),t,2-i) / (r^2*(r^2+3)^2*s^(3+(i mod 2)))
    h[i] = rewrite_as_polynomial_in_x(h[i],x=s^2)
U = coefficient(S_1(T),t,1)
U = rewrite_as_polynomial_in_x(U/s^(degree(U,s) mod 2),x=s^2)
L = [resultant(h[j],h[(j+1) mod 3],x) for j in [0,1,2]]
L.append(resultant(h[1],U,x))
output(gcd(L,variable=r))
# up to a unit, r^5 * (r^2+3)^2 * (3r^2+1)^2
~~~

The only remaining possibility is $3r^2+1=0$. Modulo this factor $h[1]/x=-60162048 r x+36700160$ and $h[0]/x=-302776320 r x^2-775880704 x/3-573440000r/9$. Their resultant is $-901974752179274372874240r$, nonzero. This rules out $x=s^2\ne0$ and completes the exclusion.
