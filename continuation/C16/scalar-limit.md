# The branch labels at 103 and a limit on scalar tests

This is a refinement of [the two-slope test](tangent-910.md) and a separate completeness argument for the scalar functions used in that proof. The special parameter is $a=9/10$. Use $K=\mathbf Q(\zeta)$, let $Y$ be the smooth projective parameter curve
$$
 v^3=c\prod_{j=0}^4(x-b_j)^{e_j},\quad
 c=\frac{a(9-a^2)}{p^2},\quad
 (b_j)=(-10/3,-1/13,19/7,1,-1),\quad
 (e_j)=(1,1,1,-1,-1)
$$
and keep the earlier $T,D,w,U,W,B'$.

## 1. The exact branch obstruction

In the hypotheses of the two-slope test, drop the one-place condition at $103$ but keep its ramification condition there. For each place above $103$, $x$ reduces to one of the following six values. Modulo $\langle D\rangle$ the local classes are given by the table, with entries multiples of $[\omega]$, $\omega=7/13$.
$$
\begin{array}{c|rrrrrr}
  x\bmod\mathfrak p &\infty &1&-1& b_0& b_1& b_2\\ \hline
 [U] &0&0&0&0&0&0\\
 [W] &1&1&1&1&1&1\\
 [w] &0&0&0&-1&-1&-1\\
 [B']&1&-1&0&0&-1&1
\end{array}                                                     \tag{1}
$$
The entries are read after restriction, so they remain valid when the residue degree kills $\omega$.

Here is a quick verification. Rotation $\sigma x=(x-3)/(x+1)$ cycles the first three columns in the order written, and the last three in the order $b_0,b_2,b_1$. It preserves $[U]$, changes $[W]$ by $2[D]$, changes $[w]$ by $[U]$, and multiplies $B'$ by $W$. It is enough to check the two columns $\infty,b_0$. In the first case the leading term of the parameter equation gives $x\sim1/c$ and hence $U\sim2/c^2$. At $b_0$ we have $U\sim182/9$, $w\sim1/\omega$. The ratio $(2/c^2)/(182/9)$ is of class $D$. In both cases $W\sim\omega$. The two values of $B'$ reduce to $-39/2$ and $-381/14$, respectively. In $\mathbf F_{103}$, raising $\omega,-39/2,-381/14,182/9$ to the power $34$ gives $56,56,1,1$. This proves (1).

Put
$$
       z_\nu=\operatorname{inv}_\nu(\kappa(\omega)\cup r),
             \qquad j_\nu=\text{last row of (1) at }\nu .
$$
The first two ordinary reciprocity calculations in the two-slope test give $\sum_{\nu\mid103} z_\nu=0$, since $r$ is on the line of $D$. The last one now shows that a genuine mark requires
$$
                          \sum_{\nu\mid103} j_\nu z_\nu\ne0.        \tag{2}
$$
In particular the obstruction holds whenever a single last-row value occurs at all places with residue degree prime to three. This includes every rational specialization $f=v(x^2-1)$ with $v_{103}(f)\le1$, subject to the other conditions of the two-slope test. Indeed $p^2f^3$ then has strictly negative order and the defining polynomial in $x$ is integral at $103$ with unit leading coefficient, forcing $v(x)<0$. This observation requires neither irreducibility at $103$ nor any control of the number of places over it.

The unresolved case is real for the degree-seven map. If $v_{103}(f)\ge2$ and $f\ne0$ is rational, then $p^2f^3$ is in the maximal ideal. The degree-seven polynomial reduces, up to a unit, to one copy each of the factors at $b_0,b_1,b_2$ and two copies each at $1,-1$. The three simple zeros lift to rational local roots and already give all three last-row values. This is not a counterexample to the desired vanishing of (2) for actual points.

## 2. All 3-torsion on the auxiliary curve over the sign field

Write $\sigma_0$ for $v\mapsto\zeta v$ on $Y$. There are six totally ramified points $P_j$ and $P_\infty$ of the map to the $x$-line. The Riemann--Hurwitz formula gives genus four. On $J_Y=\operatorname{Jac}(Y)$ one has $1+\sigma_0+\sigma_0^2=0$, since norm to the line is trivial on degree-zero classes. Thus $\lambda_0=1-\sigma_0$ has geometric kernel of order $3^4$ by $\lambda_0^2=-3\sigma_0$.

The classes $P_j-P_\infty$ span this kernel. They have order dividing three by the functions $x-b_j$. Their only relation modulo three is the vector $(e_j)$ from $v$, since any function supported in divisor on the six fixed points is an eigenfunction of $\sigma_0$ and therefore is $v^j$ times a function of $x$. Its orders at the finite branch points are proportional modulo three to the indicated vector.

In fact
$$
                          J_Y(K)[3]=J_Y[\lambda_0].                 \tag{3}
$$
To prove this, for a rational divisor class $M$ evaluate $x-b_i$ on it modulo cubes, using regularized values at its zero and pole. This is well defined by Weil reciprocity, since its divisor is three times $P_i-P_\infty$. Evaluation kills $\lambda_0 M$ since $x-b_i$ is invariant and the divisor can be moved off the branch points. All rational classes have rational divisor representatives because $P_\infty$ is rational.

At either prime of $K$ over $103$ we have $v(c)=4\equiv1\bmod3$, and all $b_j-b_i$ for distinct $i,j$ are units. At $P_\infty$ the regularized value of $x-b_i$ is $1/c$, using $1/v$ as uniformizer. At $P_i$ its regularized value has order $-e_i v(c)$ by the equation, using $v$ or $1/v$ as uniformizer. Consequently, for a class $\sum_j t_j(P_j-P_\infty)$ the valuation of the $i$th test is
$$
                              \sum_j t_j-e_i t_i\pmod3.
$$
If the class is $\lambda_0 M$ all five tests vanish. This forces the coefficient vector to be proportional to $(e_j)$, so the class is zero. Applied to any $M\in J_Y(K)[3]$ this proves (3).

## 3. Completeness for functions unramified away from the scalar divisor

Consider a **fixed** function $C\in K(Y)^\times$ whose orders are divisible by three at all closed points of $Y$ outside the zeros of $H_a(x)$. This is the natural condition for allowing arbitrary specialization without new ramified primes over the good parameter locus. The argument below treats exactly this class of functions.

There is a single closed point $P_H$ above the roots of $H_a$, with residue field $K(\sqrt[3]{\Theta},\sqrt[3]D)$. Indeed the norm expression for $H_a$ gives the first cubic, and $p^2v^3=-216$ at that root gives the second, with the two classes independent by their two valuation vectors over $103$. The scalar $T=D^2a^2H_a(x)$ has order one there and its only pole has order nine. Dividing by an appropriate power of $T$ therefore reduces the problem to $\operatorname{div}C=3M$.

By (3) the class of $M$ is a combination of the five branch differences. After dividing by the corresponding product of $x-b_j$ the function is constant times a cube. One may take the principal divisor witnessing this reduction over $K$, for example by the one-dimensional space of sections of a trivial degree-zero line bundle. Thus modulo constants, $T$ and cubes, all these functions form a four-dimensional space with basis
$$
                              w,\quad U,\quad W,\quad B'.          \tag{4}
$$
Indeed $w,U$ give both pole factors $x\pm1$, then $B'$ gives $x-b_1$, and $W$ gives $x-b_2$. The relation from $v$ eliminates $x-b_0$. The same eigenfunction argument proving the single relation on the branch classes proves independence.

At $P_H$ the classes of $U,W,B'$ are zero, using $U\sim D$, $W=((x+3)/(x-3))^3$ and $B'=(x-3)^3/U$. The class of $w$ does not come from a constant. Otherwise it would come from a constant already over $K(\sqrt[3]\Theta)$, since the kernel on adjoining $\sqrt[3]D$ is generated by $D$. But the cyclic permutation of $x$ there changes $[w]$ by $[U]=[D]\ne0$. This contradiction proves the assertion.

It follows that any test of this type, with a constant value modulo cubes at $P_H$ after dividing by its scalar power, must omit $w$ in (4). If its value modulo $\langle D\rangle$ at $103$ must further be independent of the three branches in each rotation orbit, then (1) forces it to omit $B'$ as well. The remaining $U,W$ have proportional orders separately at the two toric slopes. Thus no additional test in this class simultaneously distinguishes the required $w$ orders at the toric places and avoids the $103$ weights. This leaves open cochain comparisons, functions depending on the specialized arithmetic field, and tests with different support.


## 4. Uniform form for every tangent parameter with noncube $D$

The calculation of (3) has a stronger proof that uses no local reduction. Let the base be any characteristic-zero field containing $\zeta$, and take
$$
 b_0=-3/a,\qquad b_1=\frac{3(a-1)}{a+3},\qquad
 b_2=\frac{3(a+1)}{3-a},\quad b_3=1,\quad b_4=-1,\qquad
 c=\frac{a(9-a^2)}{p^2}.
$$
Assume all six points are distinct, the parameters are defined and $D$ is not a cube. Then (3) holds over this base. Consequently the same four functions (4), using the general $B'=-9 A_1/(2a(x+1))$, give the complete list in Section 3 whenever $D,\Theta$ are independent. This applies also to the two rotated covers when those hypotheses hold.

Indeed the argument giving the geometric first kernel and its basis applies unchanged. Besides $\sigma_0$ we have a commuting order-three automorphism $\rho$ sending $x$ to $(x-3)/(x+1)$ and fixing $v$. Its invariance on the right side follows by substitution. The four functions (4) have divisors divisible by three and their divided divisors give a basis of the first kernel, by the branch relations. On these functions modulo constants and cubes,
$$
             \rho^*w=wU,\qquad \rho^*B'=B'W,\qquad
             \rho^*U=U,\qquad \rho^*W=W.
$$
The fixed subspace on the first kernel is therefore exactly the span of the divided divisors $M_U,M_W$ of $U,W$.

Any nonzero subspace of the first kernel arising as $\lambda_0 J_Y(K)[3]$ is $\rho$-stable and has a nonzero fixed element, since $(\rho-1)^3=0$ on it. But the following two tests exclude this. Write $F_i=x-b_i$ and evaluate on divided divisors modulo cubes as in Section 2. First
$$
 \begin{split}
 F_0(M_U)&=c^2(b_0^2-1)=\frac{(9-a^2)^3}{p^4}\sim D^{-1},\\
 F_0(M_W)&=\frac{(b_2-b_0)(b_4-b_0)}{(b_1-b_0)(b_3-b_0)}=1.
 \end{split}
$$
The second test is
$$
 F_4(M_W)=
     \frac{b_2+1}{b_1+1}\,
        \frac{c(1+b_0)(1+b_1)(1+b_2)}{4}
       =-\frac{(a+3)^3}{p^2}\sim D .
$$
For this last formula use $M_W=P_2-P_1-P_3+P_4$ and the leading coefficient of $x+1$ at $P_4$ in the uniformizer $1/v$. The two nonzero classes $[D]$ and $-[D]$ force the fixed combination to vanish. This proves the uniform assertion.

In fact, over such a base every rational 3-primary torsion point is already in the first kernel. Otherwise a power of $\lambda_0$ would give a rational point killed by $\lambda_0^2$ but not by $\lambda_0$, contradicting (3).
