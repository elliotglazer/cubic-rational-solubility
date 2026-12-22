# C11 · The line graph on the split multiplicative circle

Provisional, 22 December 2026. Assume a geometrically connected unramified signed cubic cover with split multiplicative elliptic source at three, rational local origins, and $d=\deg u$. This argument uses `notes/fano-signed-skeleton.md`, §§1–2 on the Tate circle. It gives a minimum number of residual components, not a classification.

Use $g=1/(3u)$, $R=z/u$ and $t=(1+3g^2)/R$ on the target. On the source normalize the last Fermat coordinate to one, writing $r_i$ for the first three and $g$ for the signed square root of the product. The order-three translation acts by a three-cycle on the indices and fixes $g$. The source Tate circle maps three to one onto the target circle by projection modulo a third of the period as in `wild.md`, §3.

**Claim.** At least two distinct Gauss valuations on the target Tate circle have
$$
              v(g)=0,\quad \bar g\text{ nonconstant},\quad
              v(t-1)>1/3 .
$$
Their residue degrees over the $g$-line, with all other such valuations included, sum to at most $d$. A vertex at Tate valuation $a/b$ in lowest terms on the rational split parameter costs a multiple of $b$ in that sum. The same degree budget also counts nonconstant $g$ valuations off the circle.

In residue with $x_4=1$, the six lines are
$$
        L_{i,\epsilon}:\quad
        r_i=-1,\qquad r_{i+1}=\epsilon g,\qquad
        r_{i-1}=-\epsilon g,\qquad \epsilon=\pm1
$$
with indices modulo three. At $x_4=0$ use their projective closures, including the weight-two coordinate. Each line is parametrized by $g$. Lines of different indices and the same sign are disjoint. Indeed they have different endpoints at infinity, and the finite formulas would require $g$ to equal both $1$ and $-1$ up to the same sign. There is no point on this union fixed by the three-cycle. Such a point with $x_4\ne0$ would have all three remaining coordinates equal, impossible with $r_i=-1$ and the two others opposite. At $x_4=0$ the endpoints have exactly one of the three zero, so are permuted freely.

At every Gauss point the projective reduction is on this union. Where the reduced projective map on the rational residue line is nonconstant its image lies in one $L_{i,\epsilon}$ by irreducibility. There $g$ must have nonconstant reduction of the same degree. The three $r_i$ are units and $t\sim1$ by the sum. Their second symmetric function is
$$
              (t^3-1-3g^2)/(3t)
$$
and reduces to $-\bar g^2$. Hence $v(t^3-1)>1$, implying $v(t-1)>1/3$ by expansion.

For precision on the circle argument, reduce the ratios of the four coordinates after normalizing a least-valuation coordinate, together with the correspondingly scaled weight-two coordinate. On an arc with constant projective reduction at all its points, the resulting projective point is fixed. Indeed on a compact lifted segment each meromorphic coordinate is locally a quotient of convergent Laurent series. At each tie of minimal terms the limiting reductions from the two sides are the values at zero and infinity of the projective residue map, hence equal for a constant map. Equivalently one can use ordinary projective coordinates from the quadratic monomials and the weight-two coordinate. Only finitely many changes are possible on a compact segment after a finite annular covering. At a nonconstant residue component the same argument puts the adjacent projective points on its image line.

There must therefore be a nonconstant component, as otherwise the constant point on the circle would be fixed by the translation. If there were only one such component modulo the translation, the three consecutive nonconstant components upstairs would lie on $L_{i,\epsilon},L_{i+1,\epsilon},L_{i+2,\epsilon}$ in cyclic order up to reversing the indices. The constant arc between the first two would give a point of their intersection, impossible. This proves the claim about two components. Their distinct images on the target cost the stated degrees by the fundamental inequality for the map $g$. At rational radius $a/b$ the reduction of the rationally defined meromorphic function $g$ with value zero lies in the field of the $b$th power of the geometric scaled Tate parameter by grouping equal-valuation Laurent monomials. This proves the divisibility assertion.

For $d=5$ the two required components leave a budget of at most three for all further nonconstant reductions of $g$. By `frobenius.md`, no nonconstant reduction anywhere with $v(g)=0$ can have $v(R-1)=1/3$ in this degree.

In fact the obstruction through degree eight in `frobenius.md` holds **through degree ten** for this split multiplicative case. Any nonconstant $h=\bar g$ at the critical scale $v(R-1)=1/3$ would cost at least nine in its wild-inertia orbit by that proof. This orbit lies off the Tate circle, so the two additional circle components force $d\ge11$. A nonconstant scaled $R-1$ with constant nonzero $\bar g$ was already excluded without a degree assumption.
