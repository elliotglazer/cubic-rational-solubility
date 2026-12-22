# Exact extraction through one intervening degree range

Proof, 22 December 2026. This replaces the asymptotic Fourier extraction of fano-jet §8 where useful. It keeps explicit control of unwanted changes of all degrees strictly below **twice** the path arity.

## 1. Statement

Let $r>0$. For each of finitely many labels $i=1,\dots,m$ suppose we have arbitrarily many disjoint copies of a path of arity $r$. Its independent Boolean variables are indexed by the $r$ slots; in this lemma a path has no structure beyond this indexing. Let $D$ be a fixed finite abelian 3-group. A map $F$ from all these bits to $D$ has degree at most $d$ if its additive inclusion-exclusion expansion has no summands on more than $d$ distinct variables. The coefficients and number of copies may vary arbitrarily; only $D,m,r$ must stay fixed. Several maps can be treated by taking their product. Use any sufficiently large common copy count.

There is a family of simultaneous choices, indexed by integers $a_i\in\{0,1,2\}$, with these properties.

1. All maps of degree below $r$ among the designated maps have their value at zero.
2. Every designated map of degree below $2r$ has value $F(0)+\sum a_i f_i$ for some $f_i\in D$. No linearity in $a_i$ after taking 3-adic digits is asserted.
3. If a designated map has degree at most $r$ and its only degree-$r$ terms are single-path monomials with common coefficient $f_i^*$ on every copy of label $i$, then $f_i=f_i^*$.

In item 2 the integers can just as well run from zero to $3^e-1$ for any fixed $e$. One may equally take the coefficients in varying quotients of the same fixed group.

## 2. Proof

Choose $s$ killing $D$ by $3^s$. Work over $\mathbf Z/3^s$. Consider the free associative algebra in letters $X_I$, indexed by nonempty subsets $I$ of the $r$ slots and of weight $|I|$. Discard words of weight at least $2r$. For a mask $M$ of active slots put
$$
                 g_M=1+\sum_{\varnothing\ne I\subseteq M}X_I.
$$
These units lie in the finite group one plus the ideal of positive weights, so every inverse is a word in positive powers. For an ordered list $J$ of slots and a mask $M$ on the other slots define
$$
 U_{\emptyset}(M)=g_M,\qquad
 U_{J i}(M)=U_J(M\cup\{i\})\,U_J(M)^{-1}.
$$
For $U=U_{1\cdots r}(\emptyset)$, setting to zero all letters containing any prescribed slot gives one. This follows by cancellation at the step for that slot. Thus $U-1$ has weight at least $r$. Its coefficient of the single letter $X_{[r]}$ is one by the same recurrence. In the truncated algebra $U^a=1+a(U-1)$.

For each label retain a sufficiently large **ordered** list of copies, homogeneous as follows. The coefficient in every designated output for a subset of variables of size below $2r$ depends only on the ordered list of nonempty slot sets in the copies used, ordered first by label and then by copy index within label. Apply finite Ramsey for each list length to a common set of indices, coloring by the finite tuple of coefficients for all slot and label choices. Then use successively disjoint intervals of the retained indices for the different labels. This gives any fixed finite homogeneous lengths when starting with sufficiently many copies. All unused bits remain zero.

For label $i$, turn on the successive masks of a word representing $U^{a_i}$ on its homogeneous copies. In the product of their $g_M$'s the coefficient of $X_{I_1}\cdots X_{I_j}$ counts modulo $3^s$ exactly the selections of increasing copies on which all the indicated subsets of bits are on. This count is what multiplies the corresponding coefficient of a designated map. Hence nonzero contributions require weight at least $r$ in each used label, permitting at most one label. That label contributes linearly as asserted. The coefficient for a single full path is $a_i$. This proves all three claims.

## 3. A quadratic application

Suppose in addition that in a group of old outputs $D_0$ of bounded size some maps of degree below $2r$ must be held at their initial values. Suppose one can prescribe a vector of primary parameters $a\bmod3$ by item 3, one per label, while the final desired quantity has a correction quadratic in $a\bmod3$.

Take the parameters in $\mathbf Z/3^s$ with $3^s D_0=0$. The reductions of the kernel of the linear change into $D_0$ form an $\mathbf F_3$-subspace of codimension at most $\log_3|D_0|$, because the kernel has index at most $|D_0|$. Thus one can apply item 2 **before taking digits** and lose only bounded codimension on the quadratic parameters. This applies also when some parameter-specific outputs have dimensions growing with $m$, provided those coordinates have degree below $r$ and so are already fixed by item 1.

For example suppose $Q:\mathbf F_3^m\to\mathbf F_3^t$ is homogeneous quadratic with $t$ fixed, and every nonzero linear combination of its coordinates has polar rank tending to infinity as $m$ increases. Then $Q$ attains every target even after these restrictions. Indeed restriction to codimension $c$ decreases polar rank by at most $2c$. A quadratic character of polar rank $R$ has average of absolute value at most $3^{-R/2}$ by squaring out and summing the derivative over the first variable. Fourier inversion gives the result for $3^{R/2}>3^t-1$. Linear terms in the final coordinates, if needed, do not affect the bound.

In particular the number of independent duplicate paths per label can depend arbitrarily on the number of labels, the degree, the coefficients and the output dimensions. No asymptotic rate is claimed.
