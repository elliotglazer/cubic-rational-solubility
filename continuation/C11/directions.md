# C11 · Pole directions after the half-radius reduction

Provisional continuation of `outer.md`, 22 December 2026. Assume the same additive degree-five case with the surviving reduction $\bar U=1+T,\bar V=1$ at $q=1/2$. I obtain two possible distributions of the zeros and poles of $u$, counted geometrically over $\overline{\mathbf Q}_3$ with multiplicities. Here the outer disc is $v(y)<3/2$, including $O$. Each of the two directions $T=-1$ is one open disc, using the geometric coordinate $h/\sqrt3$.
$$
\begin{array}{c|cc|cc}
  &\text{zeros per }T=-1\text{ direction}&\text{poles per such direction}
   &\text{outer zeros}&\text{outer poles}\\ \hline
 \mathrm{I}&1&0&3&5\\
 \mathrm{II}&2&1&1&3
\end{array}
$$
There are no other zeros or poles of $u$. In particular an inner orbit of three poles with $v(y)>3$ is excluded. I do not exclude either distribution here.

## 1. What happens at $v(y)=3$

At Gauss valuation $v(y)=3$ one has
$$
       U-1=x/3+O(3),\qquad V\sim1,\qquad v(w-w_c)\ge5/6.
                                                               \tag{1}
$$
Here $O(3)$ means valuation at least one, $w_c$ is the good elliptic centre from `half.md`, §4, and the original coefficients of the target are still $A=3a,B=9b$, $ab\equiv-1\bmod3$.

Indeed $R=(U-1)/(x/3)$ has value zero there by `additive.md`. The residue of its norm down to $\mathbf Q_3(y)$ has no finite nonzero zeros or poles in $y/27$ by the last row of §2 of that memo. The zeros of $x$ have $v(y)=5/2$. At the Gauss valuation this norm residue is $\bar R^3$ by total ramification. It must be one because the incoming monomial for $R$ as $v(y)$ increases to three is one. Hence the error has valuation at least one by the value group. At the same valuation $f$ is a noncube since the residue of $(f-1)/\lambda^3$ is a nonzero scalar times $\overline{y/27}$, which has a simple pole and is not of the form $t^3-t$. Thus $w\sim1$ by the signed local splitting test and $V\sim1$. As $v(V-1)\ge1/3$, we get $w=1+x/3+O(3)$.

To compare with $w_c=4+\theta/3$ use the target cubic $P(X)=X^3+\alpha X^2+\beta X+\gamma$. Its coefficients differ from those for $A=6,B=9$ by terms of valuations at least $3,5,6$, respectively, using $ab\equiv-1\bmod3$. Thus $v(P(\theta)-y^2)\ge6$, while $v(P'(\theta))=11/3$ and $v(3\theta+\alpha)=2$. Expanding at $\theta$ shows $v(x-\theta)\ge11/6$, since otherwise the cubic term alone would dominate. This gives (1).

## 2. The three inner discs

The region $v(y)>3$ consists of three discs permuted transitively by Galois, with analytic parameter $y$ on each. In fact the roots of $P$ have valuation $5/3$ and thus form an orbit of three. At each root the same derivative and quadratic valuations as above show that the other roots are at distance of valuation $11/6$. After translating to that root and scaling the abscissa increment to weight $11/6$, the equation for $y$ of valuation at least three has a unique branch with increment of value strictly above $11/6$ by simple-root lifting. The restrictions of the boundary Gauss valuations to the original field all agree by the uniqueness in `additive.md`.

There cannot be a pole of $u$ in one of these discs. Suppose there is one. Each disc then contains at most one by transitivity and degree five. Starting at its boundary and following smaller discs centred on the pole, $v(U)=0$ initially and ends negative. If it becomes negative immediately, its boundary residue is already nonconstant, contrary to (1). At the first turn into negative values the scaled reduction of $U$ is nonconstant, and the incoming slope is zero. Such a first turn exists by piecewise linearity and concavity before reaching the pole, since all side directions are pole-free. In particular the reduced rational function has at most one pole counted with multiplicity. Its incoming direction has order zero and all finite pole directions cost actual poles.

All along this path through the turn $v(w-w_c)\ge5/6$. Otherwise there would be a crossing with nonzero outgoing slope from the initial inequality (1). The same good elliptic chart as in `half.md`, §4 precludes such a nonconstant scaled residue on a rational disc whenever $v(u)\ge0$. Thus $w$ has residue one at the turn. Since $D\sim1$ and $w=UV^3/D^2$, the nonconstant residue of $U$ must be a cube. Its degree at most one is impossible. This proves the pole assertion. By `half.md` and `additive.md` there are now no poles anywhere with $v(y)>3/2$. The slope of $v(U)$ just above $3/2$ is zero, so there are no zeros there either.

## 3. The nonzero finite directions at $q=1/2$

The residue $1+T$ gives two zeros in the two directions $T=-1$. In all nonzero finite directions at $q=1/2$ the number of zeros exceeds the number of poles by exactly two in total. Every point there has even local degree from $v(y)=3/2$, so the number of poles there is zero or two. In the second case the two poles are in conjugate directions since tame inertia changes the sign of $h/\sqrt3$ while fixing the residue constants. Thus no such direction has more than one pole.

Suppose a pole occurs in a direction with $T=c\ne0,-1,\infty$. At the start of the corresponding disc both $U,w$ have nonzero residue $1+c$. Again follow the path of smaller discs toward the pole until $v(U)$ first turns negative. The incoming slope is zero and the residue $A$ of $U$ there has degree one, by the unique pole as in §2.

Write $l=v(w-w_c)$. On this path $l<5/6$ by the same good elliptic chart. Each side direction with no pole of $u$ therefore contains no zero of $w-w_c$ by `half.md`, §4. The initial slope of $l$ is zero since $\bar w-1$ takes the value $c$. Thus $l$ is convex and nonnegative along the path. If it is positive at the turn of $v(U)$, the residue of $w$ is one, again impossible since $A$ would be a cube.

If $l=0$ at the turn, it was zero throughout. Up to the turn the residue of $w-w_c$ stays constant with value $c$. Indeed any earlier nonconstant reduction would need a zero in some direction. The incoming and outgoing directions have order zero and all side directions are excluded. Equivalently, on each annulus of unchanged leading monomial the leading constant is unchanged. Thus at the turn the residue $W$ of $w$ has nonzero incoming value $1+c$. It follows that $V$ has value zero and
$$
                   W=A\bar V^3=1+C^2
$$
for some rational $C$ over algebraically closed residue constants. The second equality follows by reducing the signed square equation, since $F_D(w)$ reduces to $(1-W)^3/4$. As $A$ has degree one, $W$ and $C$ are separable and nonconstant. Over the three values $\infty,\pm\sqrt{-1}$ of $C$, each ramification index is divisible by three except possibly at the two points in the divisor of $A$. Thus $2\deg C-2\ge3\deg C-2$ by the different estimate in `half.md`, §3. This is impossible.

All finite nonzero pole directions are therefore at $T=-1$. The two possible counts are exactly those stated. The argument in the last paragraph uses $1+c\ne0$ and gives no exclusion in those two directions.
