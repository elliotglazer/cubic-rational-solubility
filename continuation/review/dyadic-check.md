# A valuation correction for the level-nine case

22 December 2026. This note records a gap in the proof of Proposition `cmaxesnine:dyadic` in [the original text](../../paper/cmaxesnine.tex#L306-L325). It concerns the proposition's argument. It gives no counterexample to its conclusion.

Use the paper's $t$, which is called $u$ in the [arithmetic model](../C10/result.md). Let $v=v_2$ with $v(2)=1$, $v(t)=0$, $q=(1-3t^3)^{-1}$, $h=-v(q)>0$, $D_1^2=12t^3-3$ and $\lambda^2=-3$. There is indeed a choice of $D_1$ in $\mathbf Q_2$ since $D_1^2\equiv 1\pmod8$. Work in the unramified quadratic extension $\mathbf Q_2(\zeta_3)$. Both $D_1$ and $\lambda$ reduce to $1$. The product is
$$
 (\lambda+D_1)(\lambda-D_1)=-12t^3.
$$
It has valuation **two**, independently of $h$. Each factor therefore has valuation one. In particular
$$
 v(X)=0,\qquad X=\frac{\lambda+D_1}{\lambda-D_1},\qquad
 v(s_0)=0,\qquad s_0=27X^3 .
$$
The actual source of the pole is easy to locate. Both $1+X=2\lambda/(\lambda-D_1)$ and $X$ are units, and $q=(1+X)^2/(X^2-X+1)$ gives $v(X^2-X+1)=h$. It follows that $v(s_0+27)=h$. Thus [the two displayed formulas in cmaxesell](../../paper/cmaxesell.tex#L139-L151) give **positive** $j$-valuations, both at least $h$. In particular passing to a finite local extension cannot produce the asserted split multiplicative reductions. The Tate-curve calculation of the odd local index in that proof cannot be used at this place.

More precisely the two valuations are $h+3v(s_0+3)$ and $h+3v(s_0+243)$. Since $\lambda$ goes to $-\lambda$ over $\mathbf Q_2$, the involution interchanges $s_0$ and $729/s_0$, so the two valuations are equal. For $h>3$ the common value is $h+9$ by the valuations of $27-3$ and $243-27$.

At any prime $p$ where $v_p(t)>0$, one has $D_1^2/\lambda^2=1-4t^3$ a local square. This follows by Hensel lifting at odd $p$ and by the unit criterion modulo eight at $2$. Hence any completion containing $D_1$ at that place contains $\zeta_3$ as well. Moving the same negative-involution argument to such a prime would require changing the splitting condition on the axes.

## Consequence for the case list

Keep parameters with odd numerator and odd denominator if they pass the other tests. In particular a search excluding them only counts the complementary stratum. The four previously isolated examples use an even numerator or denominator and remain valid test cases. The subsequent deep-three proof [refers to this section for the algebra and lattices](../../paper/cmaxesdeep.tex#L75-L86) after its own CM split. The local contradiction above applies specifically to the claimed dyadic input and does not by itself refute those constructions.
