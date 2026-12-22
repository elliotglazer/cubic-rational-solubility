# C11 · The hyperplane count in the additive degree-five case

Provisional, 22 December 2026. Retain the hypotheses of `directions.md` and the notation $k$ of `hyperplane.md`. The counterpart of (1) in that memo is
$$
                k=1+e+9M,\qquad 0\le e\le5,\qquad M\ge0.       \tag{1}
$$
The integer $e$ counts nonconstant reductions on the opposite-pair lines, per sheet of the cubic cover. The additional one comes from a single component with degree-three reduction on the coordinate line $x_4=0$ on the source. This gives
$$
                    k\in\{4,5,6,10,11,12,13,14,15\}.
$$
The proof needs the pole exclusion of `directions.md`. It makes no assertion about degrees beyond five.

## 1. The good elliptic chart of the target

Work geometrically at three. The target $y^2=P(x)$ of `additive.md` has a root $\theta_*$ of $P$ with valuation $5/3$. At $\theta_*$ the derivative has valuation $11/3$ and the quadratic coefficient in the translated cubic has valuation two. Thus after translating the abscissa and scaling $x-\theta_*,y$ to valuations $11/6,11/4$ respectively we have good reduction, whose equation has the form $Y_*^2=X_*^3+c_* X_*$ with $c_*\ne0$. The geometric residue at the good vertex is this elliptic curve. The single outgoing direction toward infinity has an annular coordinate $h_*=y/(x-\theta_*)$ with $q=v(h_*)=v(y)/3<11/12$ and $x-\theta_*\sim h_*^2$. This follows by lifting the simple root near one after dividing the shifted equation by $h_*^6$ as in `half.md`. It agrees to leading order with $h=y/x$ for $q<5/6$.

In the entire inner region $v(y)>3/2$ there are no zeros or poles of $u$ by `directions.md`. Thus $v(u)=j$ and $U\sim1$ there. One can see this directly by the slope rule, using $\bar U=1+T$ at $q=1/2$. A unit with no zeros or poles on a side disc has constant leading value, and on the good component the reduction is constant if it has degree zero in the unique outgoing direction and has no zeros or poles in any other direction.

Use $w_c=4+\theta/3$ from `half.md`, §4, with $\theta$ a root for the limiting target $A=6,B=9$. We have
$$
    v(w-w_c)=2q-1\quad(1/2<q<11/12),\qquad
    v(w-w_c)=5/6\quad\text{at the good vertex}.                 \tag{2}
$$
Indeed it starts with $2q-1$ by $\bar w=1+T$ at $q=1/2$. An earlier first reach of $5/6$ on this annulus would give the forbidden nonconstant reduction to a smooth elliptic curve from a rational line of `half.md`, §4. The same calculation in ordinary side discs excludes zeros of $w-w_c$ there. Thus its slopes can only increase toward the good vertex by the Laurent formula. The initial slope already gives $2(11/12)-1=5/6$, so there is no increase and no pole of $w-w_c$ in any of these side discs. In particular (2) holds throughout each side disc as well, with fixed annular radius $q$ and constant leading term.

At the good vertex we can determine the reduction explicitly. The function $U-1-x/3$ has valuation at least $5/6$ at $v(y)=5/2$ by `additive.md`, §1, and at least one at $v(y)=3$ by `directions.md`, §1. Its valuation is concave between these radii by the norm formula, since it has no pole there. Thus at $v(y)=11/4$ the valuation is at least $11/12$. Also $v(\theta-\theta_*)\ge11/6$ by the same Taylor comparison of the two cubics as in `directions.md`. From $w=UV^3/D^2$ and (2) we deduce $v(V^3-1)\ge5/6$. The value group of the original ground field at this Gauss valuation is $\tfrac1{12}\mathbf Z$ by the distinct-coset calculation of `additive.md`, §3. It follows that $v(V-1)\ge1/3$, hence $v(V^3-1)\ge1$. Consequently
$$
             \overline{(w-w_c)/3^{5/6}}=X_*+\text{constant}.
$$
The only pole of this reduction is in the outgoing direction at infinity. In every other direction $v(w-w_c)\ge5/6$ throughout the attached open disc. Indeed a departure to smaller values would require a first crossing with a nonconstant scaled residue on a rational line, again impossible by the elliptic chart. Thus throughout the inner region $w\sim1$.

## 2. The unique inner nonconstant projection

Let $b=v(g)=-1-j$ on this region. In the projective source chart $r_i$ of `circle.md` use the exact identities
$$
 \sum r_i=-t,\qquad \sum_{i<j}r_i r_j=-Ht^2/3,\qquad
 \prod r_i=g^2,\qquad t^3=(1+3g^2)/w .
$$
We have $v(t)=(1+2b)/3$. If the normalized projective image varies, all three $r_i$ must have the same valuation $2b/3$. Indeed the fourth coordinate is negligible and the reduced sum is zero, so if only two coordinates survive they are opposite and the projective point is constant. When all three survive, the second symmetric function after scaling to this weight has valuation $v(H)-1/3$. A positive valuation would force three equal residual coordinates by the reduced cubic. Thus $v(H)=1/3$ is necessary.

By (2) and $v(w_c-1)=2/3$ this can occur only at $q=2/3$ and in its nonzero finite side directions. In each such side direction the three scaled elementary symmetric functions are constant in residue, so all roots are constant. This leaves the annular Gauss vertex $q=2/3$ itself.

At that vertex let $J_0=\overline{h_*/3^{2/3}}$. By `additive.md` at $v(y)=2$ one has $H\sim h_*^2/3$. The leading terms of $t,g$ are constants after scaling by their weights. Hence the scaled $r_i$ satisfy a cubic of the form
$$
                    r^3+a J_0^2 r+b_0=0,\qquad a b_0\ne0
$$
over $k(J_0)$ with $k=\overline{\mathbf F}_3$. This cubic is irreducible. Divide $r$ by a suitable constant times $J_0$ to obtain $z^3-z=c/J_0^3$, which after subtracting a term $c^{1/3}/J_0$ has a simple pole on the right. This also exhibits a rational extension of degree three, with $J_0$ a nonzero constant divided by $z_0^3-z_0$ after that shift. Thus the valuation has only one lift to the degree-three cover. The residual source projects onto $x_4=0$ with degree three: the three scaled roots are proportional to
$$
                         z_0^3,\quad z_0^3+1,\quad z_0^3-1.
$$
Indeed $z=z_0+c^{1/3}/J_0=z_0^3$ and the other two choices add $\pm1$. This last formula gives the claimed projective degree without any coordinate convention for the roots.

## 3. The rest of the projection

The complement of the inner region lies in the parameter disc $h=y/x$ of `half.md`, with $q\le1/2$. The cubic torsor splits analytically there in the charts needed for the residue argument. For $q<1/2$ this is `wild.md`, §3. At radius $1/2$ the same error bounds hold for (2) of `additive.md` as long as $v(h+c_0)=1/2$. In any direction with larger value, use the conjugate numerator and $h-c_0$ instead, which has value $1/2$. Here $c_0=A/\lambda$ in that memo. At most a tame extension of the constants is needed for these local choices. Each such Gauss vertex therefore has three lifts and the coordinate permutations preserve their projected degrees.

For completeness the source itself has potential good reduction: the completed-square coefficients on the source have valuations $2,3,4$. After translating to a root of valuation $4/3$ the derivative has valuation three and the quadratic coefficient valuation two. Weights $3/2,9/4$ give a smooth elliptic reduction by the same argument as §1. Thus the degree count of `hyperplane.md`, §2 works with a good vertex and the finite tree of paths to zeros and poles in place of the circle. At the good vertex the corresponding residue map is taken on an elliptic curve, and the same order rule and hyperplane argument apply there. The unique nonconstant inner projection was already accounted for in §2. In the complementary charts every nonconstant projection outside the six opposite-pair lines costs a multiple of nine per group of wild-inertia orbits, by the proof of `hyperplane.md`, §3. The proof applies because the local lifts above are analytically defined over at most a tame extension on each invariant disc. The opposite-pair lines cost at most $d$ by the degree of $g$ on the target. Dividing the total by three proves (1).
