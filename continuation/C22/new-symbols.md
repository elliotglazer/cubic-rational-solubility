# Two families of symbols and their wild limitation

Use $K=\mathbf Q(\zeta),\ \delta=\zeta-\zeta^2,\ U=u^3,\ T=s^3$ and
$$
                  w^3=\frac{(U-T)(UT-1)}{U(1+T)^2}.
$$
Work over the open set of label-units.md, where every factor of (1) of that note is a unit. Write $\{a,b\}=[a]\cup[b]$. Each of the symbols below has zero residue on every divisor of this open set. The individual functions in the first slot are allowed extra zeros. The same residue calculations show zero local evaluation at any tame specialization where all the original factors are units and both new entries are defined and nonzero. We then evaluate at three and find a common limitation.

## 1. The elliptic quotients

For $j=0,\pm1$ write
$$
 v_j=\zeta^j u+\zeta^{-j}/u,\quad X_j=\frac{T v_j+1}{(1+T)w},
 \quad Y_j=-\frac{s(v_j+T)}{(1+T)w},\quad
 D_j=\frac{(v_j-1)(1-T)}{\delta(v_j+1)(1+T)} .
$$
By C29/mordell.md, $X_j^3+Y_j^3=T-1$, also immediate by expansion. The symbols are
$$
                \{X_j+\zeta^i,D_j\},\quad \{Y_j-s\zeta^i,D_j\}.
                                                               \tag{1}
$$
Indeed $v_j=\pm1$ implies $u^6=1$, so $D_j$ is a unit. At a zero of either first slot, $X_j=-\zeta^a,\ Y_j=s\zeta^b$ for some $a,b$. The equality $a=b$ would force $X_j+Y_j/s=0$, which cannot occur. Hence
$$
                    D_j=-\frac{X_j+Y_j/s}{\delta(X_j-Y_j/s)}
                      =\frac{\zeta^{b-a}-1}{\delta(1+\zeta^{b-a})}
                      =\pm1 .
$$

## 2. A quadratic factorization

Put $F=(U-T)/(1+T)$ and $c=\zeta^{i+j}$ with $i+j\ne0\bmod3$. Consider
$$
 A_{ij}=1+\frac{\zeta^j F}{u w (u-\zeta^i)},\qquad
 B_{ij}=\frac{c(1+w)(T-1)}{\delta w},\qquad
                          \{A_{ij},B_{ij}\}.                    \tag{2}
$$
The second slot is a unit. On a zero of the first, put $x=\zeta^{-i}u,\ h=x-1$, so $w=-c F/(x h)$. Cubing gives
$$
 F^2=h^3(1+F-x^3),\qquad
 F=-r h^2(x-r),\quad r=\zeta\ \text{or}\ \zeta^2 .
$$
The two latter roots follow by their sum and product. Write $g=x^2-x+r,\ f=x^2-rx+r$. Then
$$
 w=\frac{c r h(x-r)}x,\qquad
 T=\frac{x^3-F}{1+F}=r\frac fg,\qquad T-1=(r-1)\frac{h(x-r)}g .
$$
The cancellation in the middle formula is valid since $1+F=(1+U)/(1+T)\ne0$. Now $1+w=(cr/x)g$ if $c=r$, and $1+w=(cr/x)f$ if $c=r^2$. Thus $B_{ij}$ is $r(r-1)/\delta$ times $1$ or $T$, a cube in either case.

## 3. The obstruction at three

Extend label-units.md §4 to all even $k\ge12$, setting
$$
              u=\frac{1+\epsilon\delta^7}{1-\epsilon\delta^7},
              \qquad s=1+\delta^k,\qquad\epsilon=\pm1.
$$
There $w=\delta^6(1+O_5)$, $F=-\epsilon\delta^9(1+O_5)$, $T=1-\delta^{k+2}(1+O_5)$, using $O_a$ for valuation at least $a$ on the $\delta$-scale. As before all old unit classes are identical for both signs, and all eighteen extra symbols of label-units.md §4 vanish. The target at three is $\epsilon$ independently of $k$.

For the first family with $j\ne0$,
$$
 v_j=-1+2j\epsilon\delta^8+O_{14},\quad
 X_j=j\epsilon\delta^2+O_6,\quad Y_j=-j\epsilon\delta^2+O_6,
 \qquad [D_j]=(k-7)[\delta].
$$
Both first slots have the class of $\zeta^i(1+j\epsilon\delta^2+ij\epsilon\delta^3)$. Since $4=1-\delta^2,\ [\delta]=-[3]$ and $\operatorname{inv}([1+c\delta^3]\cup[3])=\bar c$, the two evaluations of (1) are
$$
                          -ij\epsilon(k-1) \bmod3 .
$$
At $j=0$ the arguments themselves are unchanged by inverting $u$.

For (2) with $i\ne0$, $1-\zeta^i=-\delta(i+\delta)/2$ gives
$$
 A_{ij}=1-\epsilon i\delta^2+\epsilon i(i+j)\delta^3+O_4,\qquad
 [B_{ij}]=(i+j)[\zeta]+(k-5)[\delta].
$$
Since $\operatorname{inv}([\zeta]\cup[4])=1$, the evaluation is
$$
                        -i(i+j)\epsilon(k-1) \bmod3 .
$$
For $i=0$, $F/(u w(u-1))$ equals $-\delta^{-4}/2$ up to relative depth five, so again both classes are independent of $\epsilon$.

In particular at $k=16$ **neither family distinguishes the two signs**. This is an exact obstruction to a local symbol identity in the enlarged span even before comparison with the tame requirements. It does not exclude a more general Brauer class, a global arithmetic condition on the labels, or a different normalization that changes other local requirements.
