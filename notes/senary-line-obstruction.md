# A local obstruction to extracting curves and lines from index one

This is an elementary obstacle to one proposed route, even for smooth cubic fourfolds over $\mathbf Q$ **with a rational point**.

Take
\[
 G=x_1^3+x_2^3+x_3^3,\qquad
 H=8y_1^3+9y_2^3+11y_3^3-6y_1y_2y_3,\qquad
 X=(G+7H=0)\subset\mathbf P^5.
\]
Both ternary cubics are smooth over $\mathbf Q$. For $H$, multiplying its three critical equations at a putative singular point with every coordinate nonzero would give $8\cdot9\cdot11=2^3$, and vanishing of one coordinate forces all to vanish. Thus $X$ is smooth. It has the rational point $[1:-1:0:0:0:0]$.

Let $M$ be $x_3=2x_2$. The hyperplane section $X\cap M$ has index three over $\mathbf Q_7$. Indeed, let $L/\mathbf Q_7$ be any finite extension of degree prime to three, and write $e$ for its absolute ramification index. Its residue degree and $e$ are prime to three. Modulo seven the binary $G|_M$ is $x_1^3+2x_2^3$. The polynomial $T^3-2$ is irreducible over $\mathbf F_7$, and remains so over the residue field of $L$. Hence this binary is anisotropic on reduction, as $-1$ is a cube. The reduction of $H$ is
\[
                y_1^3+2 y_2^3+4 y_3^3-6y_1y_2y_3,
\]
the norm of $y_1+\alpha y_2+\alpha^2 y_3$ from the cubic residue extension with $\alpha^3=2$. It is likewise anisotropic. For nonzero vectors the valuations of the two summands on $M$ are therefore $3\min v_L(x_i)$ and $e+3\min v_L(y_i)$, where $v_L$ is normalized to have value group $\mathbf Z$. They cannot cancel. This excludes every point of degree prime to three over $\mathbf Q_7$ and hence every such global point of the section. A proper linear section supplies degree three.

It follows that every positive-dimensional cycle on $X$ over $\mathbf Q$ has degree divisible by three. Intersect a positive-dimensional integral subvariety not contained in $M$ with $M$ and then with general hyperplanes until a zero-cycle of unchanged degree is obtained. For a subvariety contained in $M$, simply intersect with general hyperplanes. All resulting points lie on $X\cap M$. In particular there is no curve of degree prime to three. Nor can there be a zero-cycle of degree one on the variety of lines of $X$, since any line over an extension of degree prime to three would meet $M$ in a point over that extension.

The same obstruction applies after any finite extension of degree prime to three, by pushforward. It does not contradict the Cassels–Swinnerton-Dyer conjecture for $X$. It rules out the intermediate step of deducing, solely from index one or local solubility, that a curve of degree prime to three can be cut down further to a surface or threefold section.
