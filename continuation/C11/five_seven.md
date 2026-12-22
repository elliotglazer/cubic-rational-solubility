# C11 · Two signed families in every remaining degree

Provisional, 22 December 2026. Continue with the geometrically branched case in §1 of `five_branch.md` and the numerical list left by `five_b8.md`. Assume $d=\deg s=5$ and $g(\Gamma)\le1$. The rational form is defined over $\mathbf Q$, with $E=\mathbf Q(\zeta)$ used for the calculations. A rational point is unnecessary. The exclusions below remove 295 of the 833 systems with $9\le k\le17$.

## 1. Odd roots on a disc

Write $R(s;g,h)$ for the discriminant up to a square in $\overline{\mathbf Q}(s)$ of the prescribed quintic in $Z$. As before it can have at most ten odd-order roots or poles on the geometric $s$-line. Specialize to the split place $7,\ \zeta\mapsto2$ and work over an algebraically closed valued extension. On any closed disc with coordinate $x=(s-\sigma)/c$, $c\ne0$, normalize any rational function to Gauss norm one and take its reduction. An odd-order root or pole of this reduction in a direction gives at least one actual odd-order root or pole in that direction. More precisely, the total number there, with multiplicities counted modulo two, has parity the order of the reduction. To see this, factor numerator and denominator into primitive linear forms in the homogeneous coordinate $x$ before reducing. This works at infinity as well. In particular on an open residue disc with even total order, a lower bound of five improves to six.

Suppose $b(s)$ has Gauss norm less than one on the unit disc, but $b(\sigma)$ has absolute value at least one or is infinite. Move towards $\sigma$ through concentric closed discs, stopping at the first radius $|c|$ where the Gauss norm equals one. This exists at a positive radius strictly less than one, by factoring numerator and denominator. Even if the limiting norm is exactly one, it is constant sufficiently close to $\sigma$. The incoming slope at this crossing is nonzero. In the new coordinate the reduction $\bar b(x)$ is nonconstant and $\bar b(\infty)=0$, since the highest dominant degree of the numerator is smaller than that of the denominator when entering the crossing from larger radii.

If the reduced discriminant up to squares in this chart is $T(\bar b(x))$ with $T$ of $m\ge4$ odd-order values on $\mathbf P^1$, the pullback has at least $m$ odd-order values. Indeed quotient out any Frobenius factor, which has odd degree. For a separable map of degree $r$, the bound by Riemann–Hurwitz is
$$
                      mr-2(2r-2)\ge m
$$
since ramification of index $e$ loses at most $2(e-1)$ in the odd count, with wild different at least $e-1$. All but at most one of these directions are finite, and thus inside the original open residue disc. If $0$ is not an odd-order value of $T$ the full count is inside it. In applications with a homogeneous binary form of even degree the quotient $h/g$ suffices, even when the leading reductions of $g,h$ have common roots.

## 2. Family A

Use the representatives in `five_b8.md`, §1, with $a=0$ and arbitrary $\rho$. In the scripts A denotes $\rho=1$, D denotes $\rho=\zeta$, and the third phase follows by conjugating at fixed $s$. Thus $m=1,\ H=1-e-v,\ (A,B,\theta)=(2,2,1),\ (p_+,p_-)=(-1,0)$. Write
$$
  g=(s-1)U,\quad h=(s+1)V,\quad U=C_+,\quad V=C_-,\quad
                   f_\pm=s^{-H}g,\ s^{-H}h .
$$
Here $U,V$ have degree at most $j\le4$. From the leading coefficient of the numerator at $O$ one has $s^{H+1}C=2(h-g)$. Indeed for the auxiliary normalization $f_+=sg,\ f_-=sh$ the coefficient of $W$ is $(h-g)/(2s)$, and $W^2$ has leading term $4s^3 Z^9$. In particular $U(0)+V(0)=0$ when $j=4$ since then $H\ge0$. If $j<4$ multiply both by $s$ to achieve this same condition without changing $h/g$. For primitive $\rho$, put $s_0=-(1+2\rho)/3$. The two opposite abscissae $p=-\rho(s+1),q=-\rho^{-1}(s-1)$ coincide there with opposite nonzero ordinates. The numerator coefficients are regular there by `five_b7.md`, §1. Hence its $W$ coefficient vanishes there, so $g(s_0)=h(s_0)$.

At $s=1$ the actual contact $b=B-(3-\theta)$ vanishes. The section $\widehat{-P}$ there meets $A_-$, so $C_-(1)\ne0$. At $s=-1$ similarly $C_+(-1)\ne0$. Thus $\alpha=h/g$ has a pole at $1$ and a zero at $-1$.

To compute the universal norm, use $f_\pm=sg,sh$ for the auxiliary normalization and write
$$
  D_Z=(Z^2+\delta Z+\delta^2)(Z-p)(Z-q),\quad
  A_{\rm num}=B_{\rm num}W_0+(Z^2+\delta Z+\delta^2)(c_0+c_1Z+c_2Z^2).
$$
The constant term, then the two evaluations at $p,q$, determine the three coefficients, as in `five_b8.md`. Put $L=1$ for $\rho=1$ and $L=3s+1+2\rho$ otherwise. Use the polynomial table
$$
       P_\rho=-4L^2(A_{\rm num}^2-FB_{\rm num}^2)/D_Z .
$$
It is quadratic in $g,h$, with degree in $s$ at most eight before substitution. For a proposed curve $L^2M=P_\rho$ since the power $e+h_{\rm int}-3-2H=0$ in the norm formula, with $h_{\rm int}$ the intersection number. It suffices to verify this on the 24 integer fibres $2,\ldots,25$ by the norm bound $\deg_s M\le 2i+5+e+h_{\rm int}$ and $i,j\le4$, before any common multiplication by $s$. The auxiliary jet solutions are unique at these fibres by the distinct abscissae. This is the table check in `verify_seven.py`. Divide the discriminant by $(s^2-1)^6 L^2$ up to scalars to get $R$, binary of degree 16, of $s$-degree at most 16 for A and 30 for D.

## 3. Family B

Use $a=1$, any $\rho$, coded B and C for $\rho=1,\zeta$. Here $m=0,\ H=1-e-v$. The two possibilities for $(A,B,\theta)$ are $(1,2,1)$ and $(3,1,2)$, with $(p_+,p_-)=(0,1),(-1,1)$ respectively. Write $f=-g+h f_1$ with $f_1$ as in §4 of `five_b7.md`, so
$$
    g=-C,\qquad s h=(s-1)f_-+g(s-1),\qquad
               \rho s h=(s+1)f_++g(s+1).
$$
The last equality holds by interpolation of the marked restrictions from the same 24 fibres after clearing powers of $s$. In particular $h$ is regular away from zero. At zero, the coefficient $B_{\rm num}=D(f_+-f_-)/(2s^3)$ has order at least $-2$ by the $H_O$ bound of `five_b7.md`, §1. Hence
$$
              f_+-f_-=s h\left(\rho/(s+1)-1/(s-1)\right)
$$
has positive order and $h$ is regular. In both cases $\deg h\le i\le4$ since $i=j+A+B-4-H$. Again $b=0$ forces $C_-(1),C_+(-1)\ne0$. Thus $h(1),h(-1)\ne0$, so $\alpha=h/g$ is nonzero at both signs, allowing poles.

* In the first case, $i=4$ implies $H=-1$ and hence $g(0)=0$ from the marked equations. For $i<4$ we may multiply both $g,h$ by $s$.
* In the second case the marked equations additionally give $\rho h(1)=2g(1),\ h(-1)=2g(-1)$.

This leaves the union of a mode with $g(0)=0$ and one with $g(0)\ne0$ and both sign constraints. The universal table $Q_\rho$ and discriminant factor $R$ are those of `five_b7.md`, §4. In this normalization $M=s^{2H}Q_\rho$. The same interpolation check on 24 fibres suffices after clearing the at most two powers of $s$, with $Q_\rho$ of $s$-degree at most eight before substitution. The residual binary degree is 16 and the $s$-degree at most 24.

## 4. The finite check

Reduce a primitive pair over $E$ at $7$ under the linear conditions above. If the first polynomial vanishes identically in reduction, $\bar\alpha=\infty$ and the finite odd-part degrees in A,B,C,D are respectively $8,12,11,18$. Otherwise make the first polynomial monic. For the B conditions note that an initially nonzero $g(0)$ may become zero, in which case use mode 1. The check takes the binary polynomial $R(s;g,h)$ after substitution, allowing any common factors, and rejects if the finite odd part has degree greater than ten. A zero polynomial would be retained and checked separately, and none occurs.

| Family | mode | tests | surviving ratios and counts |
|---|---:|---:|---|
| A | 0 | 6,725,201 | $0$ and $1$, 400 each |
| D | 3 | 960,743 | $1$, 400 |
| B | 1 | 6,722,800 | $0$, 400 |
| C | 1 | 6,722,800 | $0$, 400 |
| B | 2 | 823,543 | $0$, 49 |
| C | 2 | 823,543 | $0$, 49 |

The scripts are `seven.cpp` and `seven_odd.h` with `verify_seven.py`. The $s$-degree is at most 110 after substitution. Evaluate at 37 points in distinct cubic orbits in $\mathbf F_7[T]/(T^3-2)$, inverting the 111-dimensional linear interpolation matrix once. The byte accumulator is safe since $37\cdot6<256$. The early rejection for degree $d$ uses $\deg\gcd(F,F')\ge\lceil(d-10)/2\rceil$ as necessary. The exact odd part is computed recursively using the odd part of $G=\gcd(F,F')$ and the squarefree $F/G$, cancelling their common roots twice. When $F'=0$ first take the seventh root. The verifier independently recomposes every survivor by dense arithmetic.

## 5. Excluding all lifts

For A near ratio one take $b=\alpha-1$ at both signs. The actual values force the crossings of §1. The two binary forms $R(1;1,t),R(-1;1,t)$ each have eight odd values modulo 7. Thus at least seven odd roots lie inside each sign disc. For D near one the counts are eight and four, but at $-1$ the incoming ratio one is not an odd value (the evaluation is $2$ modulo 7), so at least $7+4>10$ roots result. For A near ratio zero use $b=\alpha$ at $1$. For A near infinity use $b=1/\alpha$ at $-1$. In either case the seven inside this one disc add to six other odd directions of the original Gauss reduction away from $0,\pm1,\infty$.

For B and C near ratio zero take $b=\alpha/(s-\sigma)$ at each $\sigma=\pm1$. This has Gauss norm less than one but a pole at $\sigma$. The terms of $R(s;1,t)$ in $(s-\sigma,t)$ below total degree six vanish identically. Thus in the new chart, after dividing by $(s-\sigma)^6$ and substituting $t=(s-\sigma)b$, the reduction is a polynomial of degree six in $\bar b$ with six simple roots including zero. The exact Taylor and residual checks are in the log. At least five odd directions inside the sign disc result. The total order in each sign disc in the original reduction is even, since $R(s;1,0)$ has order eight there and any common factors contribute a multiple of sixteen. Hence at least six odd roots lie in each sign disc. This excludes every lift.

These computations leave 538 systems on 38 signed vectors, five of them with $k=9$. For an independent run in a clean copy of this directory, with Python assertions enabled and clang++ available, run the following in order.

```sh
python3 -B verify_branch.py
python3 -B verify_seven.py
```

The first step builds the three programs used in constructing the list. The second regenerates the list if the disposable file branch_cases.dat is absent, builds the modulo-seven search and checks the survivors. A fresh directory avoids relying on a previously cached list. The [replay](verify_seven.txt) used a regenerated list. The result is independent of any choices of coordinates at other primes.
