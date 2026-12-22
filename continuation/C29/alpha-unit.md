# The remaining boundary unit on the additive cover

Use $K=\mathbf Q(\zeta)$. The further cover suggested by C14, with
$$
 x^3=(u^3-s^3)/(1+s^3),\quad y^3=(u^3s^3-1)/(1+s^3),\quad xy=uw,
$$
has a useful description as a cyclic extension of a rational surface. Namely set
$$
 S:\ a^3+x^3+y^3=u^3,\qquad
 s^3=f=\frac{a^3+y^3}{a^3+x^3},\qquad \sigma(s)=\zeta s .
$$
Use $a=1$ in affine formulas. The boundary on $S$ consists of the 27 lines, the four coordinate sections and the six planes $x=\zeta^i y,\ u=-\zeta^i a$. These include all the zero and pole loci of the base functions of C22/label-units.md, after pullback to the normalization in $K(S)(s)$. In this note a unit has its divisor there supported on the inverse image of this boundary. This concerns functions on the generic surface before specializing parameters.

## 1. Explicit extra function

Set
$$
 z=u^3,\quad A=zy+x,\quad B=zx+y,\quad C=u(y^2-x^2).
$$
Then
$$
            A^3-B^3s^3=(1+s^3)C^3 .                         \tag{1}
$$
Indeed multiply by $1+x^3$, substitute $z=1+x^3+y^3$, and the left hand side becomes
$z(z+1)((y^6-x^6)+3x^2y^2(x^2-y^2))=z(z+1)(y^2-x^2)^3$.
Consequently $D=(A-Bs)/(C(1+s))$ has norm one. An explicit Hilbert 90 solution is
$$
 F_0=(A-\zeta C)(A-\zeta^2 C)
       +(B+C)(A-\zeta^2 C)s+(B+C)(B+\zeta C)s^2 .
$$
Coefficient comparison using (1) gives $\sigma F_0/F_0=D$. The divisor of $D$ is supported on the boundary since $C,1+s,1+s^3$ are units there and the numerator has unit norm. However $F_0$ has additional fixed divisors.

For $(i,j)=(1,0),(2,0),(2,1)$ take
$$
 \gamma=\zeta^{i-j},\quad c=\zeta^{-j},\quad
 X=(x+\gamma y)/c,\qquad Y=-(y+\gamma x)/c,\qquad
 Q_{ij}=X-u^2+uY-1+\gamma^2(XY-u).
$$
The desired unit is
$$
                  \boxed{\ F=F_0/(Q_{10}Q_{20}Q_{21})\ }.      \tag{2}
$$
In particular $\sigma F/F=D$ still holds.

To verify support, away from the boundary the extension by $s$ is étale and $D$ is a unit. A zero of $F_0$ on any branch forces zeros on all branches, so all three coefficients vanish. The common zeros are precisely
$$
                       A=\zeta^i C,\qquad B=-\zeta^j C
$$
for the three listed pairs. In fact $C\ne0$, and $A=\zeta^i C$ forces $(1+s^3)C^3=C^3-s^3B^3$ and hence $B^3=-C^3$. The coefficient conditions select these pairs. For unequal $i,j$, dividing the two equations and then substituting gives the twisted cubic
$$
 x=\frac{c(u^3+\gamma)}{u(1-\gamma^2)},\qquad
 y=-\frac{c(1+\gamma u^3)}{u(1-\gamma^2)}.
$$
For the common factors, the divisor $A-\zeta^i C$ is simple at the generic point of each such cubic. One way to see this is to use (1) to equate its local order with that of $B+\zeta^j C$. Their linear combination $A+\gamma B$ cannot vanish to higher order, since away from finitely many $u$ its line in the $x,y$ plane passes through the origin and meets $x^3+y^3=u^3-1$ transversally. Thus the constant coefficient of $F_0$ has order one and all three coefficients have order at least one. The invertible Fourier transform in the three $s$-values, and equality of all three orders by $D$, give exact order one upstairs.

In projective coordinates the cubic above has parametrization
$[a:X:Y:u]=[t:t^3:1:t^2]$. Its points lie on
$aX-u^2+uY-a^2+\gamma^2(XY-au)=0$.
Two additional lines on this quadric are
$x=-\zeta^r a,\ y=\zeta^h u$ with $\zeta^{r+h}c=1$ and $\zeta^h\ne c$.
Indeed set $l=\zeta^h/c$. Along such a line the three quadrics $aX-u^2,\ uY-a^2,\ XY-au$ are in the ratio $1:l:\gamma l^2$, and $1+l+l^2=0$. The degree-six section thus contains the twisted cubic and two lines, leaving an effective divisor of degree one, again a line on $S$. All lines belong to the boundary. This proves (2). The script alpha_unit.py checks the formulas and the support criterion at 43,416 finite specializations.

## 2. Resolution and boundary components

The following argument shows that (2) supplies exactly the missing direction in the unit lattice. Write
$$
\begin{array}{ll}
 L_{ij}:&x=-\zeta^i a,\quad y=\zeta^j u,\\
 M_{ij}:&y=-\zeta^i a,\quad x=\zeta^j u,\\
 N_{ij}:&x=-\zeta^i y,\quad u=\zeta^j a .
\end{array}
$$
The $L,M$ lines form the pole and zero divisors, respectively, of $f$. They intersect at the 27 base points $x^3=y^3=u^3=-a^3$. There the numerator and denominator are independent parameters. Each family has six triple points, where one of its two coordinate pairs vanishes. These twelve points miss the base points and the other family. Blow up the 27 base points and the twelve triple points and normalize the result in $K(S)(s)$.

This surface is smooth. At the base points each exceptional line maps by $f$ with degree one, and the zero and pole strict transforms meet it at distinct points. At each triple point the three lines have distinct tangent directions. Their exceptional coefficient is $3$ or $-3$, so one removes this coefficient from the defining equation by rescaling $s$ by a local parameter. The remaining branch curves are disjoint smooth curves of multiplicity one, giving smooth local cyclic covers. Each exceptional divisor lifts to a single $\sigma$-invariant component. At a base point this follows from the degree-one map, and at a triple point the residual function has order $\pm1$ at each of three distinct directions. The $L,M$ lines are fixed as divisors by ramification. So is each $N$ line, on which $f=(1+(y/a)^3)/(1-(y/a)^3)$ has simple zeros.

The moving components, with indices in $\mathbf F_3$, are exactly the following:
$$
\begin{array}{ll}
 X_h:\ x=0,\ s=\zeta^h u/a,&Y_h:\ y=0,\ s=\zeta^h a/u,\\
 U_h:\ u=0,\ s=\zeta^h x/y,&A_h:\ a=0,\ s=\zeta^h y/x,\\
 P_{ri}:\ s=\zeta^r,\ x=\zeta^i y,&
 Q_{ri}:\ s=-\zeta^r,\ u=-\zeta^i a.
\end{array}                                                    \tag{3}
$$
Here $A_h$ designates a divisor, and $Q_{ri}$ in (3) designates a divisor rather than a quadric polynomial. These splittings follow by restriction of $f$. The curves avoid the branch lines on the blowup: their intersections before blowing up are at the base or triple points in distinct directions from the branch lines. This also follows from the explicit restrictions, since all branch multiplicities on the original curves are multiples of three.

For a unit $G$ use the same letters as (3) for its integer orders. Write $\nabla v_i=v_{i+1}-v_i$, acting on the first index. The principal divisor of $\sigma G/G$ has these differenced coefficients and no fixed components. Intersecting with the four coordinate families gives
$$
 \begin{array}{ll}
 X_h\equiv\sum_i Q_{h+i,i},&Y_h\equiv\sum_i Q_{h-i,i},\\
 U_h\equiv\sum_i P_{h+i,i},&A_h\equiv\sum_i P_{h-i,i},
 \end{array}                                                    \tag{4}
$$
where each equivalence means equality modulo adding a constant independent of $h$, over the integers.

For the intersection calculation each coordinate curve on $S$ is a plane section of self-intersection three and passes through six of the triple points. Its proper transform has self-intersection $-3$, also for each of the disjoint copies on the cyclic cover. The $X,Y$ families meet each other once per ordered pair of indices at $x=y=0$, since $s=\zeta^h u/a=\zeta^{h'}a/u$ determines the ratio $u/a$ uniquely there. Likewise $U,A$ meet once per pair, and all other pairs of coordinate families were separated by the blowups. Each $X_h,Y_h$ meets each $P_{ri}$ once, and $U_h,A_h$ meet each $Q_{ri}$ once. These uniform contributions cancel for the differenced coefficients. Finally $X_h$ meets $Q_{ri}$ in three points for $r=h+i$, and otherwise misses it. For $Y_h$ this condition is $r=h-i$; analogously $U_h,A_h$ meet $P_{ri}$ in three points for $r=h+i,h-i$. All these intersections on the coordinate curves are simple by their explicit linear equations and the nonzero cubic values of the remaining ratios. This proves (4).

## 3. The single remaining direction

Set $\Delta_r=\sum_i(P_{ri}-Q_{ri})$ modulo three. Then
$$
                         \Delta_r\text{ is affine in }r .       \tag{5}
$$
Indeed restrict $\sigma G/G$ to the fixed curve above $N_{ij}$. This curve has affine equation
$$
                 (y/a)^3=(s^3-1)/(s^3+1).
$$
All the possible orders of the restriction lie at the single points above each $s=\pm\zeta^r$. For any such function its quotient by the automorphism $y/a\mapsto\zeta y/a$ is constant, since its divisor is fixed. Thus it is a power of $y/a$ times a rational function of $s$, and the orders at the three points over $s=\zeta^r$ have one residue modulo three.

At that point the $N$ line meets every $P_{ri'}$ transversally and also $X_{r-j},Y_{r+j}$, at $x=y=0,\ u=\zeta^j a$. Its restricted order is therefore
$$
    \nabla\left(\sum_{i'}P_{ri'}+X_{r-j}+Y_{r+j}\right).
$$
By (4) the last two terms inside the difference have sum congruent to $-\sum_{i'}Q_{ri'}$ modulo three and up to a constant. For $i'=j$ the same $Q$-value occurs twice; for $i'\ne j$ the two terms are precisely the other two values of the column. Hence $\nabla\Delta_r$ is constant as claimed.

The unit (2) has $\nabla\Delta_r=-1\bmod3$. In fact the orders of $D=\sigma F/F$ on $P_{ri}$ are zero except in column $i=0$, where they are $3\mathbf1_{r=0}-1$. To see this, $C$ has a simple zero on $x=y$. The numerator $A-Bs$ vanishes generically above that column only when $s=1$, and has order three there by (1). At the other columns it is nonzero by (1). At $Q_{ri}$ the numerator can vanish only when $s=-1$, as $z=-1$ gives $A=-B$. Its order one there, by (1), cancels the denominator $1+s$. This proves the assertion.

## 4. Generation of boundary units

After multiplying any unit by a power of $F$ we can assume $\Delta_r$ is constant modulo three. In (4) the orders $P,Q$ are used only up to a constant on each column, since we seek to represent the divisor after applying $\nabla$. Thus we may arrange the row differences $\sum_i(P_{ri}-Q_{ri})$ divisible by three. Multiplying by powers of $s-\zeta^r$ makes the two row totals equal over the integers, as this function contributes one to each entry of the corresponding $P$ row and to no other moving component. The poles are fixed.

For $U=\zeta^j u,V=\zeta^k s$ the functions
$$
            W_{jk\ell}=x(UV-1)-\zeta^\ell y(U-V)
$$
are units by
$$
 \prod_{\ell=0}^2 W_{jk\ell}
      =\frac{3UV(U-V)(UV-1)(U^2-1)(V^2-1)}{1+s^3}.
$$
Their $P,Q$ entries are exactly one at $P_{-k,\ell}$ and $Q_{-k,-j}$ and zero at all other $P,Q$ positions. At $P$ the stated conditions follow from equating constant and linear terms in $U$, and the product formula gives order one. At $Q$, the ratio $x/y$ varies, so the two coefficients must vanish simultaneously, forcing $U=V=-1$. In this case all three factors vanish and the product has order three. To check the order, $U+1,V+1$ both vanish simply, and the first-order ratio varies on $x^3+y^3=-2$ since $s^3+1=(u^3+1)/(1+x^3)$. Thus $U-V,UV-1$ also vanish simply.

The integer span of these pair vectors gives all $P,Q$ arrays with equal row totals. Within a row it contains all within-side differences by subtracting two pairs with a common other endpoint, as well as a pair of total one. Subtracting these divisors therefore kills all moving orders modulo constants by (4). The quotient then has $\sigma G/G$ constant and hence belongs to $s^i K(S)^\times$. Its surface factor has divisor supported on the original $S$ boundary. This gives the full unit group up to units from $S$, with no index ambiguity. In particular omitting (2) loses a genuine direction modulo cubes, by (5) and its nonzero slope.

For cube classes on the surface itself, the 45 tritangent sections together with the ten additional plane sections, all divided by $a$, suffice up to constants. For this last assertion see the divisor-matrix calculation in fermat-obstruction.md, applied after a permutation and sign change of homogeneous coordinates.

These calculations concern possible factors before pairing. They do not imply that any linear combination of their paired transfers gives the required linking invariant.
