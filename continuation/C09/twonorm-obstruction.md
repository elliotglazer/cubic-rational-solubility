# A restriction on producing two ordered $d$ points

Write $k$ for a number field with $D\notin k^{\times3}$ and put $K=k(\zeta_3)$ and $L=K(\alpha)$, $\alpha^3=D$. Restriction to $K$ preserves noncubeness. Suppose one seeks a single twist on which both elliptics of parameter $T$ and $T/D$ have a genuine non-torsion odd first point of character $d$, as suggested by the equal-index all-negative profile. The following observations concern one-parameter constructions using a single binary cubic and do not preclude arithmetic constructions on other loci.

For $E_T:Y(Y+T)=X^3$, the odd first reading is $Y$ up to a fixed sign. A point of reading $d$ or $-d$ gives, after replacing the point by its inverse and adjusting cube factors, $T=D(x^3+D y^3)$. Thus both required points lead to
$$
             x^3+D y^3=D(u^3+D v^3).
$$
Over $K$ this is the surface of two norm representations. It has the obvious point $(0,1,1,0)$. In a rational one-parameter specialization with $T=T(r)$, every place of $\mathbf P^1_K$ where $v(T)$ is nonzero modulo three has residue degree divisible by three. Indeed the norm $x^3+D y^3$ has valuation divisible by three if $v(x)\ne v(y)$, or if their equal leading valuations do not cancel. Cancellation implies $-D$ is a cube in the residue field. The place at infinity is therefore always unramified in the cyclic cover $C:w^3=T(r)$.

If there is just one irreducible cubic supporting the noncube part of $T$, then the smooth compactification of $C$ has genus one. The three distinct geometric points of this cubic are the only branch points, all of ramification index three. Riemann–Hurwitz gives $2g-2=-6+3\cdot2=0$. On this cover, the two points give maps to the **constant** elliptics $E_1,E_{1/D}$ via $(X,Y)\mapsto (X/w^2,Y/w^3)$. These maps are nonconstant for the sought readings unless a point is torsion on a fixed section. More directly, a constant image must be fixed by the deck automorphism $X\mapsto\zeta X$ and is one of the three fixed points. Its original reading is then zero or the class of $\pm T$ or $\pm T/D$ up to inversion, which cannot equal the nonconstant-cover-independent nonzero class of $D$ because the divisor of $T$ has nontrivial valuation modulo three. Thus both maps would be nonconstant. Their maps on Jacobians would make the two constant elliptic curves isogenous over $K$.

This is impossible. Over $L$ the elliptics become isomorphic by cubic rescaling. Their homomorphism space over an algebraic closure is then identified with $\mathbf Z[\zeta]$ on the constant equianharmonic elliptic. Every such endomorphism is defined over $K$, but the rescaling is changed by a nontrivial deck power under $\operatorname{Gal}(L/K)$. No nonzero homomorphism is invariant. The same argument permits the original one-parameter base to be a higher-dimensional rational function field with the other variables held constant, since noncubeness persists under pure transcendence.

Consequently adding a triple linear factor or multiplying by arbitrary rational cubes cannot give this simultaneous construction with just one irreducible cubic to sieve. Any nonconstant one-variable construction has at least six geometric branch points. In particular the two-prime trace-plane theorem for a single binary cubic does not address this specialization by itself.

## A determinantal parametrization

For a point on the surface off the zero norms the ratio $(x+\alpha y)/(\alpha u+\alpha^2 v)$ has norm one. Write $\sigma\alpha=\zeta\alpha$. By Hilbert 90 choose $z\in L^\times$ with
$$
             (x+\alpha y)z=(\alpha u+\alpha^2v)\sigma z .
$$
Conversely given $z$, write $z_i=\sigma^i z$, $\alpha_i=\sigma^i\alpha$. Then the condition that $(x+\alpha y)z/\sigma z$ belong to $\langle\alpha,\alpha^2\rangle$ is precisely a single trace equation. With the denominator $Nz$ cleared, choose
$$
       x=-\sum_i\alpha_i z_i^2 z_{i+2},
             \qquad y=\sum_i z_i^2z_{i+2}.
$$
At the identity embedding this gives
$$
   x+\alpha y=(\alpha-\alpha_1)z_1
                             (z_0 z_1-\zeta^2 z_2^2).
$$
The norm is therefore a constant times
$Nz\,N(z\,\sigma z-\zeta^2(\sigma^2 z)^2)$.
The second factor has degree six in the three coordinates of $z$.
This calculation explains why elementary rationality of the surface does not immediately supply the required prime values. The given formulas parametrize over $K$. Rational descent of this parametrization would be a separate matter.
