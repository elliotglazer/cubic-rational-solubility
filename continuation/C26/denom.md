# The denominator of exact three-adic valuation two

Use the assumptions, notation and normalization of C26/discriminant.md and C26/rm.md. Suppose $v_3(u)=-2$ and $1-4u^3$ is a three-adic square. Thus $1/u=-a^2$ for $a=3b$ with $b\in\mathbf Z_3^\times$. Write $H_a$ for the last model of rm.md. Its scalar normalization is trivial by the same formula, valid for $v_3(a)\ge1$. Write $v=v_3$ with $v(3)=1$ on all extensions.

**Proposition.** For any finite extension $K/\mathbf Q_3$ of degree prime to three, with value group $\Gamma$, local Kummer solubility of the line mark on normalized scalar $T$ requires
$$
                           v(T)\in2+3\Gamma .
$$
Both $T=9$ and $T=18$ work already over $\mathbf Q_3$. This excludes every norm-one scalar of C26/rm.md at this denominator, including after auxiliary global extensions of degree prime to three in the sense below.

## Excluding valuation zero

This part uses only the equation and the implication from paper/fano.tex, Lemma fano:point. We show that the cyclic threefold
$$
                    H_a(X,H,r,z)=t S^3
$$
for a unit $t\in K^\times$ has no line over any finite extension of $K$ of degree prime to three. A Kummer mark would give a point of its Fano Albanese torsor and therefore a line over some such extension, by the self-intersection argument of fano:point. This also excludes every scalar of valuation in $3\Gamma$, by rescaling $S$.

Absorb that extension into $K$ and put $Z=z+bH$. Denote the changed cubic by $F$. Record the following facts about its coefficients, where the four indices refer to $X,H,r,Z$.
$$
 \begin{array}{ll}
 \bar F=-X^3+H(X^2-Z^2),&v(c_{0003})=v(c_{0300})=1,\\
 v(c_{2001})\ge2,&v(c_{0030})=2.
 \end{array}
$$
Every coefficient involving $r$ has valuation at least two. In the terms quadratic in $r$ only $Hr^2$ can have valuation below three. These facts follow by inserting $a=3b$ in the expansions of `deepcoeff.py` and translating. For clarity, before translation the binary part at $X=r=0$ modulo nine is
$$
                 32 b^2 H^3+16 b H^2 z+2H z^2+(57/4)b^3 z^3.
$$
At $z=-bH$ the first three terms sum to $18b^2 H^3$; the last has valuation one. All assertions here hold for every three-adic unit $b$.

The projection of a hypothetical line onto $(X,H,Z,S)$ is a line, since the pure $r$ vector is not on the threefold. Choose a basis of that projected vector space integral and independent on reduction, and pull it back to the original line with its $r$-coordinates possibly nonintegral. Those two coordinates have valuation greater than $-2/3$. Otherwise a value strictly below $-2/3$ would make $c_{0030}r^3$ the unique term of smallest valuation in the equation for the corresponding vector, while equality is impossible since the ramification index is prime to three. Thus on reduction all $r$ terms disappear, and the projected line lies on
$$
                    H(X-Z)(X+Z)=(X+\sqrt[3]{\bar t}\, S)^3.
$$
The four displayed linear coordinates are independent. The only geometric lines on this cubic are the three on which the right-hand linear form vanishes together with one left-hand factor. Indeed if the right-hand form did not vanish identically, all three other linear forms on the line would have to be proportional to it by equality of the binary products. This would not give a line.

In each case below we use coordinates which are independent on the reduced line as parameters. The basis change is integral invertible, so the two coefficients of the linear form $r$ still have valuation greater than $-2/3$. Write $\delta$ for the maximum of zero and the negatives of these valuations. In particular $\delta<2/3$. Coefficients after substituting $r$ in terms linear in $r$ have valuation at least $2-\delta>1$; terms quadratic in $r$ have valuation at least $2-2\delta>2/3$. The mixed coefficients of the pure $r^3$ term have valuation at least $3-3\delta>1$.

1. Suppose $H=0$ on the reduced line. Use parameters $X,Z$, with $H=h_1 X+h_2 Z$, $S=s_1 X+s_2 Z$, $r=r_1 X+r_2 Z$. Both $h_i$ and $s_2$ have positive valuation. The two mixed coefficients of $H(X^2-Z^2)$ are $h_2,-h_1$. All other contributions to the two mixed coefficients have valuation greater than $2/3$, by the preceding bounds and divisibility by three of all corrections to the reduced polynomial and the mixed coefficients of $tS^3$. Hence $v(h_i)>2/3$. In fact $v(h_2)>1$: in the $X^2Z$ coefficient the only pure cubic correction without a factor of $H$ has coefficient $c_{2001}$ of valuation at least two. The only potentially low term quadratic in $r$ has a factor of $H$, and the $X^2Z$ coefficient of $tS^3$ contains $3s_2$. All these contributions now have valuation strictly above one.

   At $X=0,Z=1$, the valuation of $F$ is therefore
   $$
                  \min\{1,\ 2+3v(r_2)\}.
   $$
   The two candidate valuations cannot be equal because $-1/3\notin\Gamma$. Neither belongs to $3\Gamma$, contradicting the equation.

2. Suppose $Z=\epsilon X$ on the reduced line, $\epsilon=\pm1$. Use parameters $X,H$, with $Z=(\epsilon+d_1)X+d_2 H$, $S=s_1 X+s_2 H$, $r=r_1 X+r_2 H$. Both $d_i$ have positive valuation. The mixed coefficients of $H(X^2-Z^2)$ are $-d_1(2\epsilon+d_1)$ and $-2d_2(\epsilon+d_1)$. All other contributions have valuation greater than $2/3$, so $v(d_1),v(d_2)>2/3$.

   At $X=0,H=1$, the term in $Z^2$ now has valuation greater than one, as do all corrections involving $Z$ but not $r$. The same minimum formula holds, using $c_{0300}$ in place of $c_{0003}$. Indeed if $v(r_2)<0$, the pure cubic in $r_2$ dominates the terms of lower positive $r$-degree; otherwise those terms have valuation at least two. This yields the same contradiction.

## Excluding the other valuation

We may adjoin $\zeta$ at degree at most two. This field contains $D$. As in cmaxesdeep, $[P]=0$ since $v(P+1)=5/2$, and $[q]=[9]$. The pure projection on either of the exchanged axes has label $\pm[q]$ on the curve $y^2+c y=x^3$ with $[c]=[qT]$, by notes/h3-descent §1. These are actual projection tests, using the adjoint of the primitive axis embedding. If $v(T)\in1+3\Gamma$, then $v(c)\in3\Gamma$, so by scaling take $c$ a unit. Every tangent Kummer value for this curve has valuation in $3\Gamma$. Indeed if $v(y)>0$, then $v(y+c)=0$ and the equation forces the assertion; if $v(y)<0$, then $2v(y)=3v(x)$. The points of the support of the tangent function give only units by their local leading coefficients. This is incompatible with the label $\pm[q]$. Since $\Gamma/3\Gamma$ has order three with generator the class of one, the necessity follows.

## Actual choices

One may work directly over $\mathbf Q_3$. Take a point $(0,h,1,-b)$ of $H_a=0$, solving for $h\equiv0\bmod3$. The derivative with respect to $H$ is a unit, so Hensel applies. Use tangent vectors
$$
                 (x,mx+l,0,1),\qquad
                 m=-\partial_X H_a/\partial_H H_a,\quad
                 l=-\partial_z H_a/\partial_H H_a
$$
at that point. Write the quadratic coefficient as $A x^2+Lx+C$. Then $v(A)=1,v(L)=2,v(C)\ge4$. On setting $x=3s$ and dividing by 27 the two residue roots are simple, and the lifted cubic values are $\pm9,\pm18\bmod81$ in some order. Hence they have cube classes $[9],[18]$ and the tangent construction of fano:first gives the assertion.

Here is a finite arithmetic certificate for these congruences. Run `python3 -B denomcheck.py`. It uses the integral coefficient polynomials in $b$ from `deepcoeff.py`, enumerates all 486 units modulo 729, lifts $h$ to this precision by Newton steps, and verifies the three valuations and the two simple roots $s\bmod27$. At this precision the two cubic values are determined modulo 81, as the actual coordinates depend only on $h,m,l\bmod81$ and $3s\bmod81$. This verifies the claims for all units, with no search assumption.

In a global quadratic extension $L/k'$ with $[k':\mathbf Q]$ prime to three, a norm-one scalar cannot satisfy this local condition everywhere above three. Choose a place of $k'$ above three of degree prime to three. If nonsplit in $L$ the valuation of the scalar there is zero. If split the two valuations are opposites, so cannot both lie in $2+3\Gamma$. The same argument applies to norm a cube.

## Exact classification over the two base completions

For $K=\mathbf Q_3$ or $\mathbf Q_3(\zeta)$, the admissible normalized classes are precisely
$$
                              [9],\quad [18],\quad [36].
$$
In particular all of them descend to $\mathbf Q_3$. The valuation necessity above still has the broader scope there stated.

**Necessity.** Work over $K=\mathbf Q_3(\zeta)$. By the pure projection used above and negation if necessary, $[q]$ is a tangent Kummer value on $y(y+qT)=x^3$. Hence
$$
                              T=9V^3-U^3
$$
for some $U,V\in K$. Indeed substitute $y=qU^3,\ y+qT=q^{-1}V_0^3$ and use $[q^{-2}]=[9]$. At the points of support the same expression holds by allowing one variable zero, and the identity point has label zero. Choose a representative with $v(T)=2$. The two summands cannot have equal finite valuations since $2\notin3\Gamma$. Thus $V$ is a unit and $v(U)\ge1$, giving $T=9V^3(1-3r^3)$ for an integral $r$. Reduction modulo the maximal ideal gives $r\equiv0,1,-1$, so $r^3\equiv0,1,-1\bmod 3$. Units congruent to one modulo nine are cubes by the three-adic logarithm. The three classes listed follow, and are distinct even after the quadratic extension.

**Sufficiency of the third class.** Repeat the tangent construction for the point $(0,h,1,b)$, with the sign of the fourth coordinate reversed from the earlier calculation. Use the same notation $A,L,C$ for the quadratic, and let $f(x)=H_a(x,mx+l,0,1)$, a polynomial with integral coefficients. Put $s=-L/(2A)$. Then
$$
 v(A)=1,\quad v(L)\ge2,\quad v(L^2-4AC)\ge5,\quad
 f(s)\equiv\pm36\bmod81,\quad v(f'(s))\ge3,\quad v(f''(s))\ge1 .
$$
The companion certificate `python3 -B denomore.py` verifies these congruences for all 486 classes of units $b\bmod729$ using the identical coefficient and Hensel precision. In particular division by $A$ still determines $s\bmod81$. In an extension of degree at most two a root is $s+\delta$ with $v(\delta)\ge3/2$, and the last two derivative bounds give $v(f(s+\delta)-f(s))\ge4$. Thus the resulting tangent scalar has class $[36]$ in that extension. Its line gives a point on the corresponding Albanese torsor. Restriction followed by corestriction kills no three-torsion in a quadratic extension, so this proves the Kummer assertion already over $\mathbf Q_3$. The argument does not assert a rational tangent direction over that field.
