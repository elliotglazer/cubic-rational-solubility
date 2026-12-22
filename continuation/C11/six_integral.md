# C11 · Preserving all six sign points at inert primes

Provisional, 22 December 2026. Keep the degree-six hypotheses of `six_two.md`. Put $m=\deg_G t$. For any inert prime $p\ge5$ write the equation of the trigonal quotient as
$$
             H(a+bv)+R L(v,t)=0,\qquad
             \deg_v L\le m-2,\qquad\deg_t L\le3,
 \quad H=t^3-9,\quad R=1+3v^2 .
$$
The form follows from division by $R$, since at both signs $R=0$ the three roots of $H$ occur. Scale $a,b$ jointly to be integral and primitive over $\mathbf Q_p$. They cannot both vanish. Then **all coefficients of $L$ are integral**. In particular the reductions preserve the six marked points even for $m>3$.

## A genus observation

Over an algebraically closed valued extension in residue characteristic different from two, the field of a smooth curve of genus at most one has at most one valuation extending the constant valuation with transcendence-degree-one residue field of positive genus, where geometric genera are used. In genus zero such a valuation on a rational function field is a Gauss valuation in some coordinate, as in `six_three.md`, §2. In genus one take any degree-two map to the rational line and write it as adjoining the square root of a rational function with exactly four odd places. Each valuation as above lies over a Gauss vertex on that line, since the residue field extension is algebraic. After scaling the rational function to have norm one by a square in the constants, the residue cover has the same equation with coefficients reduced. Indeed, if it splits, Hensel's lemma separates the two valuations and the residues are rational. If it is irreducible, there is one unramified valuation with that residue extension. Positive genus therefore requires four odd directions at the base vertex. By primitive factorization the four actual odd places specialize to separate directions there, possible at only one vertex since three of them determine it.

A nonconstant rational map to a smooth elliptic curve rules out genus zero for a residue field, by Lüroth's theorem or by separating Frobenius from the separable degree.

## Integrality

Write $\rho$ for either root of $1+3\rho^2=0$. Its residue is outside the prime field. Suppose some coefficient of $L$ has absolute value greater than one. Taylor-expand the equation around $v=\rho,\ t=0$. The constant term is a unit. There is a nonintegral coefficient since translation by an integral element with integral inverse preserves Gauss norm, and multiplication by $R$ preserves the norm of $L$. The coefficient maxima by degree agree at both centres by unramified conjugacy. Choose a common scale $c$ with $0<|c|<1$ such that at $v=\rho+cx,\ t=cT$ the polynomial is integral with some nonconstant coefficient a unit. In reduction the polynomial has the form
$$
                    A_\rho+\sum_{i\ge1,j\ge0} b_{ij}x^iT^j ,
                         \qquad A_\rho\ne0,
$$
with some $b_{ij}\ne0$. The positive-$T$ terms at $x=0$ vanish in reduction since $H(a+b\rho)$ is integral.

Over the Gauss valuation of $T$ the reduced polynomial in $x$ has positive degree and nonzero constant. Factor the original polynomial into primitive linear forms over a valued extension. Some root then has norm one and nonzero finite residue satisfying this equation. This gives a valuation of $G$ and hence an extension to $\Gamma$. The residue of $x/T$ is nonconstant: a constant value would contradict the nonzero constant term of the displayed identity in the transcendental $\bar T$. Consequently the residue of $R/t$ is nonconstant, equal to $6\bar\rho\,\bar x/\bar T$. On the signed double cover,
$$
                         \overline{F/t^4}=81-4\overline{(R/t)}^3 .
$$
The square root in the function field of $\Gamma$ therefore gives a map of its residue curve to a smooth elliptic curve. Applying the argument at both signs gives distinct positive-genus valuations, distinguished by the two residual values of $v$. This contradicts the observation above.

## Consequence for reduction

At $p=11$, every horizontal component of the reduced quotient is again separable and reduced with the marked fibres described in `six_three.md`, §2. Over the Gauss valuation of $v$ each arises on $G$ with precisely its own function field as residue. For $G$ rational all horizontal components normalize to rational curves. For $G$ elliptic, there can be at most one elliptic component and the rest are rational. Indeed the same quadratic argument bounds the genus of every residue curve by one. The elliptic component, if it occurs, is fixed by Frobenius and its degree over $v$ is at least two.

The argument used only the existence of two nonrational conjugate marked roots and the local equation for the double cover. In particular, the two small-degree coefficient arguments in `six_two.md` and `six_three.md` may be replaced by this proof.
