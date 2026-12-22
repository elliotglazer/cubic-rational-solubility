# C11 · A restriction on split-prime components

Provisional memo, 22 December 2026. Over an algebraically closed field $k$ of characteristic $p\equiv1\pmod3$, consider the signed equations in `paper/signedmodel.tex`. This includes $p\ge7$. The elliptic quotient is
$$
 \mathfrak E:\quad Y^2-3(s^2+2)XY+(1-s^2)^3Y=X^3 .
$$
Every point of $\mathfrak E(k(s))$ has trivial Kummer evaluation by the function $Y$. Consequently, if a rational residue curve with nonconstant $s$ has just two geometric points with orders of $Y$ nonzero modulo three, these points must have **the same** $s$-value. By the branch calculation in `paper/signeddegrees.tex` this common value is $1$ or $-1$.

## 1. Cartier on the covering surface

There is a dominant separable rational map of degree $36$ from the smooth Fermat sextic $F:\sum z_i^6=0$ to the minimal regular surface $S$ of $\mathfrak E$. Indeed $x_i=z_i^2$, $b=\prod z_i$ gives the double Fermat model of `notes/fano-signed-fano.md`, §1, with four choices. The cyclic permutation of the first three $x_i$ gives the signed model, and forgetting $Z$ gives the elliptic quotient. The Fourier changes in `paper/signedmodel.tex`, §6, are invertible on the dense open in this characteristic. The rescaling to the cubic with right side $3w^3$ uses a cube root of $-3$ in $k$.

The Cartier operator on global two-forms on $F$ is injective. In the affine equation $1+x^6+y^6+z^6=0$, a basis up to constant factors consists of
$$
 x^a y^b z^{c-5}\,dx\wedge dy,\qquad a,b,c\ge0,\quad a+b+c\le2
$$
by adjunction. Put $n=(p-1)/6$. Factor $z^{c-5}=(z^{c-5})^p[-(1+x^6+y^6)]^{n(5-c)}$. In the Cartier formula extracting exponents $p-1$ modulo $p$ in $x,y$, the only surviving powers of $x^6,y^6$ in the expansion are $n(1+a),n(1+b)$. They fit since $a+b+c\le2$, and the multinomial coefficient is nonzero since the total is less than $p$. The result is a nonzero scalar times the original form. The variables $x,y$ are a separating pair, so this calculation in the function field suffices.

Pullback to $F$ is injective on global forms by separability. It gives regular forms because the rational map to a proper target is defined at codimension one points, and differentials on a smooth surface extend across a finite set. The Cartier operation commutes with separable pullback by the same separating-coordinate formula. Thus Cartier is injective on global two-forms on $S$. Also $H^0(S,\Omega^1)=0$, as in §4 of `inert.md`.

## 2. Divisor rank bound in this setting

We include an argument to avoid assuming a Picard-number conjecture. On a smooth projective surface $S$ over $k$ with $H^0(\Omega^1)=0$ and injective Cartier on $H^0(\Omega^2)$, the size of a nonsingular divisor intersection matrix is at most $h^1(\Omega^1)$. We use the usual absolute Cartier operator, which is inverse-Frobenius semilinear; one may identify the underlying topological spaces under Frobenius. Write $Z^1$ for closed forms and $B^2$ for locally exact two-forms. Global sections of $B^2$ are zero by the injectivity hypothesis. Thus $H^1(Z^1)\to H^1(\Omega^1)$ is injective from the differential sequence. The logarithmic classes of transition functions are in $H^1(Z^1)$ and Cartier sends them to the same classes in $H^1(\Omega^1)$. Any $k$-linear dependence between such classes therefore gives a nonzero $\mathbf F_p$-linear dependence: choose a dependence of minimal support, normalize one coefficient to one, apply Cartier using the injective map, and subtract. A shorter nonzero dependence is impossible.

For clarity, a line bundle with zero logarithmic class in $H^1(Z^1)$ is divisible by $p$ in the Picard group. Take closed connection forms $\alpha_i$ in local frames, with transition differences $d\log(g_{ij})$. Then $C\alpha_i-\alpha_i$ glue to a global one-form and hence vanish. In a rational frame the form $\alpha$ is also closed and Cartier-fixed. It is $d\log(h)$ for some rational $h\ne0$. One elementary verification of this last assertion uses a separating pair $x,y$ and $\alpha=a\,dx+b\,dy$. The Cartier formula and closedness give $\partial_x^{p-1}a=-a^p$, $\partial_y^{p-1}b=-b^p$. Indeed in the basis $x^i y^j$ over the subfield of $p$th powers, closedness kills the terms $i=p-1,j>0$ of $a$ and $j=p-1,i>0$ of $b$. The commuting operators $\partial_x-a,\partial_y-b$ are nilpotent over this subfield. To check the power formula for $D+c$, its $p$th power commutes with multiplication since $D^p=0$, and on one it gives $D^{p-1}c+c^p$ by the product rule. More explicitly $(D+c)^m(1)$ is the sum over partitions of $m$ labelled elements of the product of $D^{|B|-1}c$ over blocks $B$, by adjoining one new element. At $m=p$ rotation cancels all but the one-block and discrete partitions. The two operators therefore have a common nonzero kernel vector $h$, giving the asserted logarithm. In any local frame the rational frame is $f_i$ times a local generator. Then $d\log(h/f_i)$ is regular, so all orders of $h/f_i$ along divisors are divisible by $p$. This makes the divisor of the rational section, after subtracting a principal divisor, divisible by $p$.

Finally if more than $h^1(\Omega^1)$ divisors have a nonsingular intersection matrix, a nonzero mod-$p$ combination is divisible by $p$ as just proved. After multiplying the combination by a unit modulo $p$ and adjusting by multiples of $p$ one may take one coefficient to be one. Replace the corresponding divisor by this combination divided by $p$. The absolute value of the nonzero integral determinant drops by the factor $p^2$. Iterating is impossible.

## 3. Application

For the elliptic surface, $h^1(\Omega^1)=20$ by §4 of `inert.md`. A point with nontrivial $Y$ would have a valuation of $Y$ not divisible by three, since the parameter field is rational with algebraically closed constants. On a good fibre the divisor $3[P]-3[O]$ has only those multiples along a section, with unit leading factors. At a singular parameter other than $s=\pm1$, the same result follows directly from trace and product: the coefficient $D^3$ is a unit with $D=1-s^2$, and at infinity use $X/s^4,Y/s^6$. Hence a nontrivial $Y$ would have nonzero order modulo three at both $s=\pm1$. Translate the point by a multiple of $(0,0)$ to make it anti-invariant, as in §8 of `inert.md`. There the 19 standard divisors together with $R_0$ and this point are shown to have nonsingular intersection matrix, impossible. This proves the assertion for the elliptic quotient.

The Kummer evaluation on a finite extension of the parameter field commutes with trace and norm by divisor evaluation, also as in `inert.md`. A nonconstant residual map with branches over opposite signs would give a nontrivial norm class and is excluded. If the degree is inseparable, one can first use the same norm and the sum of the conjugates counted with inseparable multiplicity, or remove the purely inseparable factor in the map of rational curves. For the residue applications of degree at most five the maps are already separable.

## 4. What a constant reduction can do

Suppose a valuation on a signed family has rational residue field after extending residue constants to $k$, and $Y$ after removal of a cube has exactly two nonzero orders modulo three. If $s$ reduces to a constant, the only possibility is
$$
 s\longrightarrow\epsilon\in\{1,-1\},\qquad
 Z/D\longrightarrow c,\quad c^3=1/(9\epsilon),\qquad t^3\longrightarrow9 .
$$
The usual pole test excludes $s=\infty$. If $D$ is a unit and $X$ is not, the cube class splits geometrically by the leading terms. If both are units, the reduced elliptic equation gives a constant point when the fibre is smooth. In the nodal case at the other sixth roots, the normalization is rational but the divisor of $Y$ there is $3[P]-3[O]$, since the node is away from the zeros and poles. This still gives a cube. A point at the node gives constant nonzero $Y$.

For $s\to\epsilon$ and $X$ a unit, dividing the signed square equation by $Z^6$ gives the outer elliptic curve $(W/Z^3)^2=81+4\epsilon^3 Z^3$, so again there is no variation. For $v(X)<0$ or $v(X)>0$ unequal to $3v(D)$ use the leading trace and product with $X=sZ^3$ to get a geometric cube. In the equality case, put $R_*=Z/D$ and use $Y/D^3$. Unless the trace cancels, its class up to inversion is represented by $9\epsilon R_*^3-1$ in the residue field. This cannot be nonconstant with only two branch points. Indeed adjoining a cube root at two branches gives a rational curve by Riemann–Hurwitz, which would map nontrivially to the smooth plane cubic $z^3=9\epsilon R_*^3-1$. Cancellation gives exactly the stated limit.
