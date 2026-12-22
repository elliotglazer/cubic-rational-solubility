# Mixed divisor tests on the additive tangent curve

This note concerns the two residual readings at the end of [the tangent construction](tangent.md). There are explicit mixed divisors at $a=24$ and $a=1/3$. An obstruction at $a=9/10$ extends to every rational $a$ with $v_3(a)=2$. All three cubics have rational points. The argument uses no rank or finiteness hypothesis and concerns the specified construction only.

## The test

Put $\ell^2=-3$, $\zeta=(-1+\ell)/2$, $K=\mathbf Q(\zeta)$, and let $\sim$ denote equality modulo cubes. For rational $a\ne 0,\pm3$ write
$$
\begin{gathered}
 H=a^2+27,\quad D=2aH,\quad h_0=(a^2-9)/H,\quad
 \Theta=(a+3\ell)/(a-3\ell),\\
 p=(a^2-9)^3/D^2,\quad q=18(a^2+3)/D,\quad
 A_0=ax+3,\quad A_1=(a+3)x-3(a-1),\\
 A_2=(3-a)x-3(a+1),\qquad H_a(x)=ax(x^2-9)+27(x^2-1).
\end{gathered}
$$
The smooth model of the parameter curve and the relevant readings are
$$
  p^2 v^3=\frac{A_0A_1A_2}{x^2-1},\qquad
  T\sim D^2 a^2 H_a(x),\quad
  U=2(x^2-1),\quad W=\frac{A_2(x+1)}{A_1(x-1)}.
$$
Use the open set where the scalar and the two readings are defined and nonzero and $x^2+3\ne0$, allowing $v=0$. The first reading on $E(B)$ with equation $Y(Y+B)=X^3$ is the ordinate class, regularized at torsion points. Denote its image over a field $L$ containing $\zeta$ by $K_L(B)$. For $F_T$ use the Jacobian of
$$
         T X^3=(z-r_1)(z-r_2)/z,\qquad
         r_1=(1+a/3)^3,\quad r_2=(1-a/3)^3.
$$
Its two raw readings on a degree-zero divisor use $z$ and $(z-r_1)/(z-r_2)$, regularized at their zeros and poles. Write $I_L(T)$ for this joint image. These are the first Kummer maps for the deck difference. As usual a rational Jacobian point is represented by a rational divisor since the curve has a rational point at infinity.

In additive notation on cube classes the mixed test asks for
$$
       ([U],-[W])\in I_L(T)+
                   K_L(T)\times\big(K_L(T)+K_L(T/D)\big).
$$
Our negative result even allows the first component to be arbitrary. The known classes $[T],[D]$ may be added freely throughout. The pure tests and their separate obstructions are discussed in C15, \texttt{tangent-obstruction.md}, Sections 1--9. The rotation and the norm argument below use that analysis.

Here are two elementary facts on this curve. Both $[D]\in K_L(T)$ and $[\Theta]\in K_L(T/D)$ hold. To see this set
$$
\begin{gathered}
  h=(a-3)^3/D,\quad j=(a+3)^3/D,\quad
  M=p^2v^3+Dq,\quad A=-3Dpv,\\
  L_1=(a-3)(M-3Dj),\qquad N=(a+3)(M+3Dh),\\
  S=DM^3-A^3=L_1^3+N^3,\quad \Lambda=\zeta N+\zeta^2 L_1 .
\end{gathered}
$$
Then $T\sim DS$ and $\overline\Lambda/\Lambda\sim\Theta$, where the bar acts on the coefficients. Indeed on substituting for $p^2 v^3$ the latter ratio is $\Theta((x-\ell)/(x+\ell))^3$ as a rational function. The points
$$
     (DMA,DA^3)\in E(DS),\qquad
     \left(-\frac S{L_1+N},\frac{S\Lambda}{L_1+N}\right)\in E(S)
$$
give the two classes, using $1/(DS)\sim D$ at $v=0$. Equivalently the identities hold on the whole good locus by specialization of the finite étale division maps.

## A mixed divisor that works

Take $x=-3/a,\ v=0$. Normalize the scalar by $M^3$ so that $T=D^2$. At this point
$$
      U_0=-2(a^2-9)/a^2,\qquad W_0=(3-a)/(3+a).
$$
The parameter $v$ is a uniformizer here. The point lies on the boundary of some auxiliary affine formulas, and the good elliptic and Jacobian classes extend by properness. In particular the auxiliary pair on the genus-two curve specializes to twice the branch point at $z=0$, since both roots of the auxiliary quadratic tend to one.

If $a=3b^3$ for rational $b\ne0,\pm1$ then take
$$
                    z=2(a^2-9)/9,\qquad X=-1/(18 b^2).
$$
Direct substitution gives the curve equation and
$$
        \frac{z-r_1}{z-r_2}=W_0^{-1},\qquad
        \frac z{U_0}=-a^2/9=(-b^2)^3.
$$
At infinity the raw first function has regularized value $T$ since $z/X^3$ tends to $T$. The second has value one. Thus the divisor of the indicated point minus infinity has the target pair up to the first-component correction $[T]$ supplied by elliptic torsion.

For $a=24$ this is $z=126,\ X=-1/72$. The two sides of the curve equation equal $-67^2/2$. Its second reading is $-9/7$ and its first is $126/T$. At seven this first reading has valuation one and $D,T$ are units. Every elliptic reading on either factor has valuation divisible by three there. This is a genuinely mixed solution. In particular it is compatible with the failure of the separate elliptic and pure second-coordinate tests.

For clarity, the original cubic in these coordinates is
$$
 D X^3+D^2Y^3+Z^3-h_0V^3+
       \frac D4((a^2-9)V-(a^2+3)Z)XY=0 .
$$
For $a=24$ it has the point $(0,-1/2412,1,1)$, and for $a=9/10$ it has $(206,20,-927,-927)$. In each case the two markings $D,\Theta$ are independent over $K$ by their valuations at the two primes over $67$ or $103$, respectively. The class of $h_0$ is independent from $D$ by the valuation at seven.

### A quadratic divisor in a third soluble example

For $a=1/3$ we have $D=(2/3)^3\cdot61$, $h_0=-20/61$. A rational point of the displayed Hesse equation is $(0,81/244,11,-16)$. Again use $v=0,\ x=-3/a$. The targets are $U_0=160,\ W_0^{-1}=5/4$. Rescale by
$$
                   Z=(9/2)^3z,\qquad X'=2X .
$$
The curve becomes $61^2(X')^3=(Z-125)(Z-64)/Z$. Let
$$
           X'=\frac{23+3\sqrt{601}}{366},\qquad
           Z=\frac{11200}{81}+\frac{8480}{27}X'.
$$
Reduction modulo $549(X')^2-69X'-20=0$ verifies the equation. Take the point plus its quadratic conjugate minus twice infinity. The two norms are
$$
       N Z=\frac{1280000}{61}=\frac{20\cdot40^3}{61},
       \qquad N\left(\frac{Z-125}{Z-64}\right)
                =-\frac{78125}{131072}=\frac54\left(\frac{-25}{32}\right)^3.
$$
The first reading is $NZ/(61^2)^2$, of class $160/T$. Thus adding elliptic torsion $[T]$ gives the exact required pair. The first surface coordinate has valuations nonzero modulo three at two and five, where both elliptic parameters have valuations divisible by three. Hence this solution also genuinely uses the mixed class.

## The obstruction at valuation two

**Theorem.** Suppose $v_3(a)=2$. For every number field $L\supset K$ with $3\nmid[L:K]$ and every good parameter point over $L$,
$$
          [W]\notin \operatorname{pr}_2 I_L(T)+K_L(T)+K_L(T/D).
$$
Consequently no specialization over an extension of $\mathbf Q$ of degree prime to three passes the mixed test. Indeed adjoining $\zeta$ preserves the prime-to-three property over $K$.

For a finite completion write $\langle u,w\rangle$ for the local invariant of the cubic Hilbert symbol, using the fixed $\zeta$. The local first image $K_L(B)$ is isotropic by local duality for the degree-three isogeny, whose dual is its negative after the polarization. At each completion the torsion image contains $[B]$. We also have
$$
          D=\Theta(1+\Theta)(a-3\ell)^3,\qquad
          \langle\Theta,D\rangle=\langle\Theta,T\rangle=0
$$
by the Steinberg relation and the actual point on $E(T/D)$. Thus any contribution from the second elliptic is orthogonal at every place.

### The first elliptic away from three

At a finite place away from three where $\Theta$ has nonzero valuation, $[D]$ equals $[\Theta]$ or $2[\Theta]$ by the same factorization, since units congruent to one are cubes. The point on $E(T)$ then gives orthogonality of $K_L(T)$ to $\Theta$.

When $\Theta$ is a unit which is not a cube, $\Theta+1$ can only be a nonunit if its residue is $-1$, which would make $\Theta$ a cube. Thus the valuation of $D$ is divisible by three. We have the identities
$$
\begin{split}
 H_a(x)&=\tfrac12(a-3\ell)\big((x+\ell)^3+\Theta(x-\ell)^3\big),\\
       D^2a^2(a-3\ell)/2&=D\Theta\, a^3(a-3\ell)^3 .
\end{split}
$$
The parenthesis is a norm from the unramified cubic extension, so $T$ has valuation divisible by three. All first readings on $E(T)$ then have valuation divisible by three, directly by comparing $Y$ and $Y+T$ in their product. They too pair trivially with $\Theta$. This proves that every global $s_1\in K_L(T)$ satisfies
$$
                    \sum_{w\mid3}\langle\Theta,s_1\rangle_w=0
$$
by global reciprocity.

### The surface projection at three

Let $L_w$ be any completion over three and write $\operatorname{ord}(3)=1$. Put $B=TD$ modulo cubes. Then
$$
                     \operatorname{pr}_2 I_{L_w}(T)\subset K_{L_w}(B).
$$
This is also the projection in V5. Here is a direct argument. Both $r_i$ are unit cubes and $h'=r_1-r_2=D/27$ has order two. At a point over a finite extension of $L_w$, let $z'=(z-r_1)/(z-r_2)$. The curve equation reads
$$
                (T/(h')^2)X^3=\frac{z'}{(1-z')(r_1-r_2z')}.
$$
If $\operatorname{ord}(1-z')\le0$, the last factor in the denominator is $r_2(1-z')$ times a cube, since their ratio differs from one by a term of order at least two. If $\operatorname{ord}(1-z')>3/2$, $z'$ is a cube. Otherwise set
$$
          z''=1-(1-z')\sqrt{1+h'/(r_2(1-z'))}
$$
using the square root reducing to one. Then $z''-z'$ has order two and $z'$ is a unit, so $z''\sim z'$. Moreover $r_2(1-z'')^2=(1-z')(r_1-r_2z')$. Taking $z''=z'$ in the first case, we obtain $z''(1-z'')\sim T/(h')^2\sim B$. Hence the ordinate $-Bz''$ gives the point on $E(B)$ required up to a torsion reading. One may move a divisor representative off all exceptional fibres by Riemann--Roch. Tracing the elliptic points gives the inclusion for any rational divisor class. This proof imposes no condition on the first surface coordinate.

### A depth comparison for elliptic readings

Write $U_\delta$ for the units differing from one by terms of order at least $\delta>0$. Two units of depths adding to more than $3/2$ pair trivially. Indeed if the units are $1+c,1+d$, apply Steinberg to $-c(1+d)$ and $-c$. The remaining symbol contains $1+cd/(1+c)$, a cube since its depth is $>3/2$. The last cube assertion follows from the convergent logarithm and exponential on units of depth $>1/2$ after division of the logarithm by three.

Here is a comparison valid over any finite extension containing $\zeta$. Suppose a class $\theta$ kills $2,B$, all units of depth strictly greater than $m>0$, and the first readings on $E(B')$. If $B'/B\in U_\delta$ with $\delta>2m$, then $\theta$ kills all first readings on $E(B)$. For an ordinate with $X\ne0$ let $Z=2Y+B$, $j_0=\operatorname{ord}(Z/B)$, allowing $j_0=\infty$. If $j_0>m$, use $Y=-B(1-Z/B)/2$. Otherwise keep $X$ fixed and replace $Z$ by the nearby square root of $Z^2+B'^2-B^2$. Its ratio to $Z$ has depth at least $\delta-2j_0>0$. Thus each of $Y$ and $-Y-B$ changes by a term of order at least
$$
            \operatorname{ord}(B)+\min(\delta,\delta-j_0)
                       >\operatorname{ord}(B)+m.
$$
At least one of the old ordinates has order at most $\operatorname{ord}(B)$. Its class is unchanged for pairing with $\theta$, and the two classes are inverses by their product. This proves the comparison, including the regularized torsion values by $\theta$ killing $B$.

### Applying the comparison to the second projection

We claim that $\Theta$ kills $K_{L_w}(TD)$ for every $w\mid3$. First $\Theta$ belongs to the first image on $E(1)$ over $K_3=\mathbf Q_3(\zeta)$. Here is the usual local proof. Rational readings over $\mathbf Q_3$ are trivial. If $Y(Y+1)=X^3$ with $\operatorname{ord}(Y)\ne0$, the order is a multiple of three and the smaller factor or the ratio of the two factors gives the result. If $Y\equiv -1\bmod3$ apply the same argument to $-Y-1$, and if $Y\equiv1\bmod3$ then $Y(Y+1)\equiv2\bmod9$ is impossible. The invariant part of the image over $K_3$ is therefore zero by trace. The full image has dimension two by local duality, since the local cube group has dimension four. This is exactly the anti-invariant dimension, so it contains $\Theta$. Restriction gives the claim for $K_{L_w}(1)$.

Write $a=9b_0$ with $b_0$ a rational three-adic unit. Using the second family of the tangent construction, put
$$
          t=-\frac{p^2v^3}{Dq},\qquad
          G=\frac{27pt}{q^2(1-t)^3},\qquad B=1-G.
$$
For $t\ne1$ this gives $G=A^3/(D M^3)$ and $T\sim D^2B$, hence $B\sim TD$. At $t=1$ take $B=TD$ instead. Directly
$$
\begin{gathered}
 \operatorname{ord}(p)=-4,\quad \operatorname{ord}(q)=-2,\quad
 D=2\cdot3^5 b_0(1+3b_0^2)\sim9b_0,\qquad Dq\sim2,\\
      t\sim D^2/2\sim (3/2)b_0^2,\qquad D\sim 4t^2\quad(t\ne0).
\end{gathered}
$$
Indeed $2(1+3b_0^2)\equiv-1\bmod9$ is a cube. At $t=0$, when $\operatorname{ord}(t)\ne0$, or when $t$ is a unit with $\operatorname{ord}(1-t)<1/2$, we have $\operatorname{ord}(G)>3/2$. Thus $B$ is a cube and the preceding argument on $E(1)$ applies.

For the remaining cases put
$$
      r=\operatorname{ord}(1-t)\ge1/2,\quad
      c=\min(r,1),\qquad m=\max(1-r,1/3),
$$
allowing $r=\infty$. Since $t$ is a unit with the displayed class, the absolute ramification index is divisible by three. Hence $\Theta$ kills $2$ by restriction from $K_3$. We already know that $\Theta$ kills $B$. The class of $D$ has a representative in $U_c$ by $D\sim4t^2$.

There is also a representative of $\Theta$ of depth at least
$$
                        \min(1/2+c,7/6)=3/2-m.
$$
Indeed $-2t/b_0^2$ is in $U_c$ and has class $3$, so choose $\xi$ with $3/\xi^3=-2t/b_0^2$. Then $\pi=\ell/\xi$ has order $1/6$ and $\pi^3=-\ell(3/\xi^3)$. After multiplying by $-1$, a cube, $\Theta$ has an expansion $1+b_1\ell+b_2\ell^2+O(\ell^3)$ with $b_i\in\mathbf Z_3$. Divide it by $(1+d_1\pi+d_2\pi^2)^3$ with $d_i\in\{0,\pm1\}$ and $d_1^3\equiv-b_1,\ d_2^3\equiv b_2\bmod3$. The cross terms have order at least $7/6$, and replacing $\pi^3$ by $-\ell$ costs at least $1/2+c$. This proves the asserted depth. In particular $\Theta$ kills every unit of depth $>m$.

If $1/2\le r\le2/3$, take $B'=1$. Then $\operatorname{ord}(B'/B-1)=3(1-r)>2m$. If $r>2/3$, take $B'=BD'$ where $D'\sim D$ lies in $U_c$. Now $c>2m$ and $B'\sim T/D$, so the genuine point on the second elliptic gives the needed orthogonality. The depth comparison in both cases proves that $\Theta$ kills $K_{L_w}(TD)$, and hence the second reading of every surface divisor.

### The prescribed value has a nonzero wild sum

Put $\omega=(3-a)/(3+a)$. For every completion $L_w$ over three we have
$$
     \langle\Theta,W\rangle_w
          =[L_w:K_3]\,\langle\Theta,\omega\rangle_{K_3}.
$$
To see this, rotate $x$ by $\sigma x=(x-3)/(x+1)$ if necessary. This order-three map permutes $1,-1,\infty$ and preserves $v$ on the curve. Its effect is
$$
        W(\sigma x)/W(x)=p^2\left(v(x-1)/A_2\right)^3\sim D^2 ,
$$
which has zero pairing. At $v=0$ and $x=-3/a$ the asserted formula follows immediately from $W=\omega$. At other points where a displayed factor vanishes one may use the regularized ratio, or continuity on the smooth curve. Thus we may assume either $\operatorname{ord}(x)<0$ or $x$ integral with residue different from $\pm1$. Then
$$
        W=\frac{1-(a/3)(x+3)/(x-1)}{1+(a/3)(x-3)/(x+1)}
                \in U_1 .
$$
If the absolute ramification index $e$ is divisible by three, $\Theta$ has a representative of depth $>1/2$. Indeed the leading term of $-\Theta-1$ has order $1/2$, and one can cancel it by a cube $(1+c_1)^3$ with $\operatorname{ord}(c_1)=1/6$ by perfection of the residue field. This proves the formula in this case since both sides vanish.

For $3\nmid e$ the parameter equation forces $\operatorname{ord}(x)\le-1$. Otherwise each of the three factors in
$$
 p^2v^3=27(1+ax/3)
       \left(1+(a/3)(x-3)/(x+1)\right)
       \left(1-(a/3)(x+3)/(x-1)\right)
$$
is a unit after removing $27$. But $\operatorname{ord}(27/p^2)=11$ is not a multiple of three in the integral value group after multiplication by $e$. This contradiction proves the bound. Thus $W/\omega$ has depth at least two and is a cube, as required.

Finally $\omega\equiv4$ or $7\bmod9$ is a nonzero power of $2$ modulo cubes over $\mathbf Q_3$. The class of $\Theta$ differs from $\zeta$ or $\zeta^{-1}$ by a unit of depth at least $3/2$. Indeed replace $b_0$ by its sign modulo three in $(3b_0+\ell)/(3b_0-\ell)$, and remove the resulting minus sign. The deeper unit pairs trivially with $\omega$. The symbol $\langle\zeta,2\rangle_{K_3}$ is nonzero by reciprocity over $K$. Its only other possible contribution is the prime over two, where $\zeta$ reduces to a noncube in the residue field of order four and $2$ is a uniformizer. We obtain
$$
        \sum_{w\mid3}\langle\Theta,W\rangle_w
                =[L:K]\langle\Theta,\omega\rangle_{K_3}\ne0 .
$$
The three permitted contributions on the right of the proposed test all have zero sum there. This proves the theorem.

## What bounded multisections can achieve

For fixed $a$ with $v_3(a)=2$, consider the incidence problem over $K$ of choosing a parameter and a Jacobian point with the two elliptic corrections above. One may use a finite-type incidence variety by pulling back the finite first-division torsors to the product of the four abelian schemes and including the identifications of the corresponding cube torsors. Equivalently, on each open divisor chart one includes cube roots of the two ratios measuring equality of the prescribed and actual readings. The theorem shows that every closed point of the good incidence problem has degree divisible by three.

The index, meaning the gcd of the closed point degrees, is exactly three. Indeed set
$$
          w_1=(x-1)/(x+1),\qquad w_2=A_2/A_1.
$$
The identities
$$
\begin{gathered}
          w_1(1-w_1)=U/(x+1)^3,\\
          w_2(1-w_2)=U p^2 v^3/A_1^3,\\
          W=w_2/w_1
\end{gathered}
$$
follow by multiplication and the parameter equation. On the cubic cover
$$
                             R^3=T/U
$$
the first target is elliptic torsion and the ordinates $-T w_1$ and $-(T/D)w_2$ give the second target up to $[D]$, since $p\sim D$. This supplies a section of the incidence problem after this base change, with zero surface term if desired. At the $K$-rational parameter $v=0,x=-3/a$ the extension has degree exactly three by the theorem. Here $w_1=1/\omega$ and $w_2=1$, so the second ordinate is simply the distinguished point of ordinate $-T/D$. The generic cubic cover itself has degree three since $T/U$ has a simple zero where $H_a(x)=0$, away from ramification of $v$ over $x$. The latter follows from $p^2v^3=-216$ there.

It follows that a finite multisection of degree prime to three over a quotient with an available point of degree prime to three cannot give this test, whenever the section meets the good finite flat locus. The same conclusion holds if the available point is smooth on an integral quotient with a dense good open, even if it is on the boundary. To see this, pass to its residue field and take a curve through that point with smooth germ there and generic point in the open. In local étale coordinates one can take a line in a direction where the first nonzero homogeneous term of an equation cutting out the bad locus is nonzero, and then take the component through the point. On the smooth projective model of the curve, Riemann--Roch moves the point to a divisor supported in the open. Explicitly, choose an effective divisor of large degree supported there and use the complete linear system of its sum with the point to avoid the finitely many omitted points. Subtracting the chosen divisor gives a degree-one zero-cycle on the open. Taking its inverse image in the good multisection and pushing to the incidence problem would contradict the index computation. In dimension zero one uses the available point directly.

In particular a section over a rational base, even after a generically finite auxiliary change of degree prime to three, cannot solve this test for these $a$. A multisection over the original parameter curve is also excluded at any degree prime to three since that curve has a smooth rational point. The same argument rules out a construction valid on a nonempty open of the rational $a$-line with such a section, by specializing away from finitely many exceptional values to one of infinitely many $a$ of valuation two. Cubic extensions do give bounded sections, but the needed descent loses its prime-to-three hypothesis. This argument is specific to the tangent curve and its prescribed pair. It does not exclude other twists or other ways to realize the original marking.
