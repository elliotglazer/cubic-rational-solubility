# The zero first elliptic entry is impossible at valuation two

This completes the $s\ne0$ conclusion of [the rank argument](tangent-rank.md) **without any local degree restriction**. We keep the hypotheses of [the mixed obstruction](../C09/mixed-obstruction.md) and use its notation. In particular $v_3(a)=2$. All local fields in this note are finite extensions of $K_3=\mathbf Q_3(\zeta)$, and $w(3)=1$ throughout. Let $U_{\ge b}$ and $U_{>b}$ denote principal units of depth at least $b$ and greater than $b$ respectively, for $b>0$.

**Local assertion.** Put $B=TD$ modulo cubes and take a completion $L$ over three, with no restriction on its ramification. Suppose a genuine two-layer Kummer on $F_T$ has upper $rt$ with $r\in K_L(T)$, where $t$ denotes the first marked axis. Its lower $e$ entry $b_e$ is a scalar character, since the first action digit is diagonal. Then
$$
                       \langle\Theta,b_e\rangle_L=0 .
$$
In particular the local conclusion also applies to a two-layer lift of the indicated upper obtained by shortening a three-layer Kummer on $J$.

## 1. Reductions

By V5 the first $t$ reading puts $r\in K_L(1/T)$ as well. The mixed-obstruction note proves $\Theta$ kills $D,T$ and $K_L(B)$. If $r$ is a multiple of $[T]$, subtract the matching $t$ torsion lift. Its lower $e$ entry is a multiple of $\theta$ by V2, up to a multiple of $[T]$ from the lower basis, hence harmless. The remaining lower is a first Kummer with second reading in $K_L(B)$. This proves the assertion in this case, including whenever the integral valuation of $T$ is prime to three by the V5 intersection formula.

If $B$ is a cube, identify the scalar with $T_0=D^2$ by scaling $X$. On the first axes this changes neither reading, and a lower basis change can add only a multiple of $r$ to the entry being tested. Corestrict $r$ to $K_3$. It lies in $K_{K_3}(T_0)\cap K_{K_3}(1/T_0)=\langle[D]\rangle$ by compatibility with trace of elliptic points and $w(T_0)=10$. In particular $\Theta$ kills $r$ over $L$. Now corestrict the surface two-layer Kummer in the $T_0$ model as well. All cocycle values lie in the submodule with upper $e$ zero. On this submodule the lower $e$ projection is equivariant with scalar target, by diagonality of the first action digit. Thus its corestriction is the corresponding projection on the traced Kummer. The preceding torsion argument on $K_3$ and the projection formula prove the desired vanishing.

It remains to consider $B$ noncube with $T$ of integral valuation divisible by three. Use the notation $t_*$ for the scalar called $t$ in the depth calculation of the mixed-obstruction note. That calculation gives
$$
  h=w(1-t_*)\ge\tfrac12,\qquad
  m=\max(1-h,\tfrac13),\qquad \tfrac13\le m\le\tfrac12 .
$$
The absolute ramification index is divisible by three, $D$ is a unit class represented at depth $\ge\min(h,1)$, and $\Theta$ kills $2$ and $U_{>m}$, in addition to the classes already listed. It kills $U_{\ge1/2}$ also when $m=1/2$, since the absolute ramification index is divisible by six and a leading term of depth $1/2$ can be removed by a cube of a principal unit of depth $1/6$. The same observations hold in any finite extension.

We also have $\langle\Theta,r\rangle_L=0$. For $h\le2/3$ the class $B$ has a representative of depth $3(1-h)=3m>2m$, and $1/T\sim D/B$. Apply the elliptic comparison of the mixed-obstruction note to $E(1/T)$ and $E(D)$. The latter contains the first reading $\Theta$ by the genuine point at the reference scalar $D^2$. For $h>2/3$ the class $D$ has depth $>2m$, so the same comparison works on $E(T)$ against $E(T/D)$, which contains the reading $\Theta$ at the given parameter. This proves the auxiliary vanishing. In particular the choice of lower basis will not matter.

## 2. Descent of deep-unit errors

We record an elementary estimate for $M=L(\gamma)$ with $\gamma^3=B$ a unit representative, $[M:L]=3$. Let $\sigma$ generate its Galois group. In the unramified case put $l=0$. In the ramified case put $l=w(\sigma\varpi/\varpi-1)$ for a uniformizer $\varpi$ of $M$.

For $x\in M$,
$$
        w(\sigma x-x)\ge w(x)+l .
$$
Moreover for $x\notin L$ one has
$$
        w(\sigma x-x)=\max_{z\in L}w(x-z)+l .
$$
Indeed in the ramified case expand in $\varpi$ with fixed residue representatives. At a best approximation the first exponent is prime to three, since otherwise the leading term could be removed over $L$. This gives equality by the binomial expansion, including for negative exponents. In the unramified case the first residue at a best approximation is outside the base residue field. In particular $l\le1/2$ by applying the inequality to $\gamma$. If $[B]$ has a representative of depth $\ge b$ for $0<b\le3/2$, then
$$
                            l\le1/2-b/3 .
$$
Indeed take that representative, so $w(\gamma-1)\ge b/3$ and $w(\sigma\gamma-\gamma)=1/2$.

Suppose $A\in L^\times$ has class over $M$ represented by a unit of depth strictly greater than
$$
                    c_*=\min(m+2l,\,1+m/3).
$$
Then $[A]\in\langle[B]\rangle+U_{>m}$ over $L$. To see this, write $A=x^3(1+u)$ over $M$ with $w(u)>c_*$. The quotient $(\sigma x/x)^3$ differs from one by a term of depth $>c_*+l$. For a unit whose distance to the nearest cube root of unity has valuation $j$, the valuation after cubing and subtracting one is $\min(3j,1+j)$, by the distances between the three roots. Hence for a suitable $i$ we have
$$
         w\big(\sigma(x/\gamma^i)/(x/\gamma^i)-1\big)>l+m/3 .
$$
Use the best approximation equality to find $z\in L^\times$ such that $x/(\gamma^i z)$ differs from one to depth $>m/3$. Its cube differs from one to depth $>m$, proving the claim.

We will apply this to errors of depth $\ge7/6$, and occasionally of depth $\ge3/2-p$ with $0\le p\le1/2$ and $[B]$ represented at depth $\ge2p$ if $p>0$. Both are strictly deeper than $c_*$. For the first bound use $1+m/3<7/6$ unless $m=1/2$, when $B$ has depth at least $3/2$ and $l=0$. For the second use $m+2l\le m+1-4p/3$ when $p>0$. For $p=0$ the first bound suffices.


## 3. The near testing function

Use [the 3-torsion construction](tangent-mark.md), Section 2. Its polynomial identity and Hensel proof apply at $w(\delta)=2$, since $\delta/\ell^3$ still has positive valuation, with $\ell^2=-3$. We give the details needed to fix the comparison. Divide $Z,r_i,T$ by $C=(\sqrt{r_1}+\sqrt{r_2})^2/4$ using square roots near one, so $C$ is a cube of depth at least two in the sense $w(C-1)\ge2$. The roots in these new coordinates are $(1\pm\delta)^2$ with $4\delta=D/(27C)$ of depth two. Scale $X$ to take $T$ a unit. Put
$$
 \begin{gathered}
     (s')^3=-16\delta^2/T\sim1/B,\quad
     u=X/s',\qquad Y=2Z-TX^3-2(1+\delta^2),\\
     y=Y/(4\delta),\qquad y_0=(Z-1-\delta^2)/(2\delta).
 \end{gathered}
$$
Then
$$
  y^2=(1-4u^3)(1-4\delta^2u^3),\qquad
  y_0^2=1-4Zu^3,\qquad y=y_0+4\delta u^3.
$$
Our function in $M$ is
$$
 \begin{aligned}
 f&=y-R(u),\\
 R(u)&=\ell(r_0+r'_1u)+\delta r'_2u^2+4\delta r'_3u^3,\\
     w(r_0+1),w(r'_1-2)&\ge3/2,\qquad
       w(r'_2)=0,\qquad w(r'_3-1)\ge1/2 .
 \end{aligned}
$$
Here $f(y+R)=-4Q(u)^3$ and the divided divisor of $f$ is the 3-torsion test with top on the $e$ axis. The top assertion can first be made over $K_3$ at scalar one, where $d\ne0$ and the two characters in the first matrix digit are distinct. Passing to any extension and applying the cubic twist changes the variable $X$ and its normalizing $s'$ by the same factor, preserving the test and its geometric top even if $d$ becomes zero.

Use also the limiting elliptic
$$
                y_N^2=1-4u_N^3,\qquad f_N=y_N-\ell(2u_N-1).
$$
Its model over $L$ is $E(V)$ with $V=T/(16\delta^2)\sim B$, using $Y_E=V(y_N-1)/2$ and $X_E=-V^{2/3}u_N$. In particular choosing $u_N=u$ or $u_N=uZ^{1/3}$ with $Z^{1/3}$ in the field of the point gives $X_E$ there, by compatible choices of roots. The function $f_N$ tests a 3-torsion with nonzero top since its divided divisor is $(1,\ell)$ minus the origin, and the point is not deck-fixed. Its regularized value at the origin is $2/V$ up to a cube, by the leading term of the ordinate.

Represent the surface point by a difference of two effective degree-two divisors, with all support away from a fixed finite exceptional set, including zeros and poles of the functions used below. This is possible since $\operatorname{Sym}^2$ maps birationally to the Jacobian after a translation, and every nonempty Zariski open on this abelian variety over a local field has rational points. Apply this to the intersection of the open and its translate by the prescribed class. Thus each support point $P$ lies over $L'$ of degree one or two over $L$. Put $M'=ML'$. All depth estimates use the common normalization $w(3)=1$.

We assign to $P$ a point $P_N$ of this elliptic over $L'$ such that the class of $(y_N-1)/(y_N+1)$ agrees with the surface $e$ reading
$$
                       (y_0-1)/(y_0+1)
$$
at $P$. At the elliptic origin the ratio has value one. This ratio represents the negative of the elliptic ordinate class, by the equation. We will prove at the same time that in $M'$,
$$
 \frac{f(P)}{f_N(P_N)}
   \in Z^{-1}\cdot\langle 2,T,D\rangle
              \cdot U_{\ge1/2}(L')\cdot U_{>c_*}(M')
                           \pmod{M'^{\times3}}.                     \tag{1}
$$
The exponent of $Z$ in this formula is uniform across support points.

## 4. The pointwise comparison

Write $k=w(Z-1-\delta^2)$.

**Far points.** Suppose $k\le0$. Take the elliptic origin. The two roots differ to depth two so the surface $e$ reading is trivial. Put $j=|w(Z)|$, so $w(X^3)=-j$. If $w(Z)\le0$ use $y-R$, and otherwise use $y+R$. The respective leading expressions are
$$
         \frac{Y+TX^3}{4\delta}
            =\frac{2(Z-1-\delta^2)}{4\delta},\qquad
         \frac{Y-TX^3}{4\delta}
            =\frac{2(1+\delta^2-(1-\delta^2)^2/Z)}{4\delta}.
$$
In the indicated ranges these have valuation $-2-j$. The cubic-coefficient error from $r'_3-1$ is a relative factor of depth at least $1/2$ over $L'$. After including it, the relative errors from the linear and quadratic terms are of depths at least $7/6+2j/3$ and $4/3+j/3$, respectively, since $w(u)=(-4-j)/3$. The constant term is deeper. The leading expressions are, up to powers of $2,D$ and cubes, $Z-1$ and $(Z-1)/Z$, respectively. Also $(Z-1)^2\sim TZ$ in this range. For the second case replace the evaluation of $y+R$ by its inverse times $-4$, up to cubes. The resulting classes in both cases equal $-[Z]$ up to $2,T,D$ and the permitted error groups. This proves (1).

**Intermediate points.** Suppose $0<k\le3/2$. Put $u_N=u$, and take the square root $y_N$ with $y_N/y_0$ near one. In fact
$$
        y_N^2=\frac{y_0^2+Z-1}{Z},\qquad
        w(y_0)=k-2,\qquad w(u)=(2k-4)/3 .
$$
We have $w(y_N/y_0-1)\ge k$. In particular the two ratios representing the $e$ readings agree up to a unit of depth at least two, hence up to a cube. Set
$$
       a_0=\frac{y_0+4\delta(1-r'_3)u^3}{y_N}\in L' .
$$
Then $w(a_0-1)\ge k$. Also $a_0/\sqrt{Z}$ differs from one to depth at least $\min(k+1/2,4-k)$ by the square root formula and the cubic-coefficient bound. Thus $a_0$ has class $-[Z]$ up to a unit of depth at least $1/2$ over $L'$.

We have $w(f_N)=k-2$. In $f-a_0 f_N$ the difference in the linear term relative to $f_N$ has depth at least $7/6-k/3+k$, by the bound on $a_0-1$ and the coefficient error. The quadratic term gives $4/3+k/3$ and the constant error has depth at least $1/2+k-(k-2)$. This proves (1).

**Near points.** Suppose $k>3/2$. Then $Z$ is a cube and we choose the root with $w(Z^{1/3}-1)\ge\min(k,4)-1$. Set $u_N=uZ^{1/3}$ and $y_N=y_0$. The $e$ readings now agree exactly.

If $k<2$, the denominator $f_N$ again has valuation $k-2$. The relative linear error has depth at least $7/6-k/3+k-1>7/6$. The cubic coefficient gives at least $1/2+k$, and the other bounds are immediate as in the intermediate case. This proves (1).

Finally for $k\ge2$ put $p=\min(w(y_0),1/2)$. Both $u,u_N$ are integral. Choose the sign in $y_N\mp\ell(2u_N-1)$ giving valuation $\le p$. This is possible since for $w(y_0)>0$ the relation $4u_N^3=1-y_0^2$ gives $u_N\equiv1$ in the residue field. Choose the corresponding sign for $y\mp R$. The absolute difference has valuation $\ge3/2$ by $w(Z^{1/3}-1)\ge1$ and the coefficient bounds. Thus the relative error has depth at least $3/2-p$. If $p>0$ the same equation $4u_N^3=1-y_0^2$ shows that $B$ over $L'$ is represented at depth $\ge2p$, since $u_N^3\sim B$ and $w(4-1)=1$. This depth bound descends to $L$ by norm, because $[L':L]$ is prime to three. Section 2 now gives $3/2-p>c_*$. Switching the signs simultaneously inverts the ratio modulo cubes by the two polynomial identities with constant $-4$. This proves (1) in the last range too.

## 5. Conclusion

Sum the associated elliptic points with the same signs and traces as the original divisor. Their first reading is zero since the original surface upper has zero $e$ entry. Hence the elliptic two-layer Kummer shortens to an actual first reading on $E(V)$, killed by $\Theta$ by Section 1. On restriction to $M$ the evaluation of $f_N$ is a nonzero scalar times this first reading. The evaluation of $f$ is a nonzero scalar times $b_e$ plus a scalar multiple of $r$, by the three-Weil evaluation rule and the diagonal top-to-bottom pairing of V2, as detailed in the earlier 3-torsion construction. Equality of the two nonzero scalars is not required here.

Take the product of the comparisons (1) with norms $M'/M$ and signs. All base factors other than $Z$ are killed by $\Theta$ over $L$ after taking norms. The product of the $Z$ terms is, up to sign and orientation, the first $t$ reading $r$, also killed by $\Theta$. Norms of the remaining errors from $M'$ are still of depth $>c_*$ over $M$. Therefore a nonzero multiple of $b_e$ plus classes killed by $\Theta$ restricts to $M$ as a unit of depth $>c_*$. Section 2 proves the local assertion since $\Theta$ kills both $B$ and $U_{>m}$.

Now repeat the last wild-sum step of [the rank argument](tangent-rank.md) with this assertion in place of the torsion subtraction at each place over three. If $s=0$, the $z$ coefficient of the genuine correction is the sum of two elliptic first readings and the surface lower treated here. Its wild pairing sum is zero, contradicting the nonzero sum for $W$ in the mixed-obstruction note. Hence $s\ne0$ globally, and all three stated rank lower bounds hold when $T,D$ are independent. This is a necessary condition on the tangent scalar, not a proof of genuine marks on such scalars.
