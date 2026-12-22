# C11 · Exclusion of the reciprocal reduction in degree five

Provisional continuation of `half.md`, 22 December 2026. Keep all its hypotheses and notation. The **second** alternative of (1) in that memo,
$$
               \bar U=(1+T)^{-2},\quad \bar V=1+T,\quad
               \bar w=1+T,\qquad T=\overline{h^2/3},
                                                               \tag{1}
$$
is impossible. Thus the degree-five additive case requires the first one, $\bar U=1+T$, $\bar V=1$.

## 1. The outer disc

Write $q=v(y)/3$ for a geometric point or radius on the lower side $v(y)<5/2$. This equals $v(h)$ for the branch with $x\sim h^2$. The region $q<1/2$ is an open disc with coordinate $1/h$ around $O$, including $O$ at $q=-\infty$. This follows from the Hensel chart of `half.md`, §1, including its regular parameter at infinity.

Four of the five poles of $u$ occur in the two directions $T=-1$ at $q=1/2$, by their double orders. The fifth is unique and rational over $\mathbf Q_3$. Indeed each point with $v(y)=3/2$ has even local degree, so this fibre of the reduction already accounts for exactly four poles. Any finite rational point $P$ has $v(x_P)\le0$ and $v(y_P)=3v(x_P)/2$ by the equation, since $v(x_P)=1$ or $v(x_P)\ge2$ would give a half-integral value of $y_P$. Thus the fifth pole lies in the outer disc.

We may translate this pole to $O$. Translation preserves the reduction (1). To see this, for a finite rational $P$, the abscissa at $Q+P$ for $Q$ at the Gauss valuation $q=1/2$ is
$$
       x'=\left(\frac{y-y_P}{x-x_P}\right)^2-x_P-x-\alpha.
$$
Here $x'\sim x$. The constant term after expansion is $\beta/x_P+\gamma/x_P^2$ of value at least five, the coefficient $2y_P^2/x_P^3-1$ of $x$ is congruent to one, and the term involving $y$ and all higher terms have value greater than one. Hence $y'^2\sim x^3$ and $h'^2/3$ has the same transcendental residue. In particular this Gauss valuation is preserved by uniqueness and its residue field is fixed. The cyclic class is no longer needed for this translation.

All five zeros of $u$ are now in the outer disc. There is no finite nonzero direction at $q=1/2$ for a zero because (1) has no such zero and the four poles are fully used by its denominator. For $v(y)>3/2$ the number of zeros minus poles is zero by the slope on the higher side at $q=1/2$, since $\bar U(0)=1$. There are no poles there.

## 2. Slopes up to the first unit value of $u$

Let $q_1\ge\cdots\ge q_5$ be the five radii of these zeros counted with multiplicity. They are finite, since $O$ is a pole. For Gauss radii $q<1/2$ the divisor or norm formula gives
$$
         v(u)=j+2-4q+\sum_i\min(0,q-q_i).
$$
The starting monomial is from (1) at $T=\infty$. Define $q_*=\sum_i q_i-j-2$. Then $q_5-q_*=j+2-\sum_{i<5}q_i>j\ge1$. We have $v(u)=q-q_*$ below $q_5$, and $v(u)\ge0$ on $[q_*,1/2]$ by concavity.

Let $w_c$ be the elliptic centre of `half.md`, §4, and put $l(q)=v(w-w_c)$ at Gauss radii. Initially $l=2q-1$ just below $1/2$. We claim
$$
              l(q)<5/6\quad(q_*\le q<1/2),
$$
and $w-w_c$ has no zeros in that band, even at ordinary points. In fact a first reach of $5/6$ with nonzero incoming slope gives the same nonconstant residue map from a rational line to a smooth elliptic curve as in that §4. Here the Laurent annulus itself has rational residue after extending constants, and $v(u)\ge0$ is exactly the required hypothesis. Once $l<5/6$ is known the open-disc version in that section applies to every nonzero finite direction since there is no pole of $u$.

Therefore the slopes of $l$ can only decrease as $q$ decreases, with a drop equal to the total pole order in each encountered radius. In other words $l$ is convex on this interval. This is the ordinary Laurent slope formula, or the norm formula in `half.md`, §1 after extending constants. For the latter the Gauss extension remains unique on this lower side, since $y\sim h^3$ gives the residual degree-three purely inseparable map upon scaling over algebraically closed constants. In particular the slopes are integers.

We also have $l(q)<0$ down to and including $q_5$. Otherwise at a first return to zero its incoming slope is at most $-1$, and the remaining interval to $q_*$ has length greater than one. This contradicts $l(q_*)<5/6$.

## 3. Poles forced by the zeros of $u$

At any geometric zero $P$ of $u$ of order $a_P$ at radius $q_P$, the value of $w$ is either infinite or nonzero. In fact the open disc containing it at that radius has no zero of $w-w_c$, and $l(q_P)<0$. The maximum principle applied to $1/(w-w_c)$ gives $v(w(P)-w_c)\le l(q_P)<0$, allowing $w(P)=\infty$.

Consequently $\operatorname{ord}_P(w)=-2m_P$ for some integer $m_P\ge0$. Poles have even order by the signed square equation $F_D(w)$ of `half.md`, §4, since $D(P)=1$ and the cubic term dominates at a pole. The formula $w=9uz^3/D^2$ gives $m_P\equiv a_P\bmod3$, hence $m_P\ge a_P-3\lfloor a_P/3\rfloor$. Ignoring all other poles of $w-w_c$ can only decrease the estimate for $l(q_*)$. Thus
$$
\begin{aligned}
 l(q_*)&\ge 2q_*-1+2\sum_P m_P(q_P-q_*)\\
 &\ge -6q_*+2j+3
       -6\sum_P\lfloor a_P/3\rfloor(q_P-q_*).
\end{aligned}
$$
If the final sum is empty this already exceeds $5/6$. If it is nonempty it consists of a single term contributing $q_P-q_*$, since the degree is five. Its point is rational over $\mathbf Q_3$ by uniqueness, so $q_P\le0$ as in §1. The lower bound becomes $2j+3-6q_P>5/6$, again impossible. This proves the exclusion.

### Remaining geometry

For the first alternative $\bar U=1+T$, there are instead at least two zeros of $u$ in the two directions $T=-1$. The number of poles in the outer disc exceeds its number of zeros by two. Thus the same single-pole argument does not apply directly.
