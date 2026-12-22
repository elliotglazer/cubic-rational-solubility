# The additive local criterion and an obstruction to a generic norm construction

Write $K=\mathbf Q(\zeta_3)$, $a\in\mathbf Q^\times\setminus\{\pm3\}$, $D=2a(a^2+27)$, $h=(a^2-9)/(a^2+27)$ and
$$
 X_a:\quad D x^3+D^2y^3+U^3-hV^3+
        \frac D4\big((a^2-9)V-(a^2+3)U\big)xy=0 .
$$
This is the smooth rational branch of [V1 and V3](../C09/wild.tex) and [A1, A7, A8](../C09/additive.tex). If the given form is only projectively equivalent over $K$, the descent paragraph in [V3](c16geometry.tex) applies in the independent-character range. The following calculations use the displayed form literally.

## 1. One exact norm for the local hypothesis

For every such rational parameter the following are equivalent.

1. $X_a$ has a point at every completion.
2. For every rational prime $p\ge5$ with $3\nmid v_p(D)$, the element 3 is a cube in $\mathbf F_p^\times$.
3. $D$ belongs to $N_{\mathbf Q(\sqrt[3]3)/\mathbf Q}\mathbf Q(\sqrt[3]3)^\times$.

Here negative valuations at denominator primes always have $3\mid v_p(D)$.

**Proof of the point conditions.** We give both directions, extending the necessity calculation in V6. At $p\ge5$ where $3\nmid v_p(D)$ one has either $v_p(a)>0$ or $v_p(a^2+27)>0$. In the first case the two terms $U^3-hV^3$ have coefficient ratio $h\equiv-1/3$ on the special fiber. In the second case $D^2y^3-hV^3$ have coefficient ratio
$$
      D^2/h\sim 4a^2/(a^2-9)\equiv 3\pmod p
$$
after removing cubes. Thus 3 a cube gives a point already with the other two variables zero. Otherwise the valuation of that binary part always equals the minimum of its two term valuations. The resulting three weights are distinct modulo three. Each mixed term has valuation at least the average of the valuations of the three corresponding pure terms, strictly above the global minimum for a nonzero mixed term. For the $Vxy$ term use $v_p(h)\le0$. Hence the smallest weight cannot cancel.

If $3\mid v_p(D)$ and $3\mid v_p(h)$, rescale coefficients on the diagonal section $y=0$ to units. The reduction is a smooth plane cubic with a finite-field point by the Hasse bound, and Hensel lifts it. If $3\mid v_p(D)$ but $3\nmid v_p(h)$ then $a\equiv\pm3$ and $D\equiv\pm216$, a unit cube. Take $U=V=0$. At two, for a unit $a$ one has $v_2(D)=3$, and $D$ is a cube. For $v_2(a)\ne0$ the unit $h$ is a cube. The real place poses no condition.

In fact **every one of the displayed surfaces has a point over $\mathbf Q_3$**. Let $n=v_3(a)$. For $n\le0$, $h=1-36/(a^2+27)$ is 1 modulo nine. For $n=1$, writing $a=3b$ gives $D=27\cdot 2b(b^2+3)$, where the unit is $\pm1$ modulo nine. Thus a pair of pure cubes suffices in either case. For $n\ge2$ one has $v_3(h)=-1$. If $3\nmid v_3(D)$, choose $j=1,2$ with $v_3(D^j)\equiv2\bmod 3$. Rescale its variable to give coefficient $9q$ with $q$ a unit, and set the other variable of $x,y$ equal to zero. With $V=3$ and $U=3u$ the equation is
$$
                   qX^3=3h-3u^3 .
$$
Choose a sign so $\pm q\equiv3h\bmod3$, then $u\bmod3$ to give this equality on the right modulo nine. The remaining unit is a cube.

Otherwise $n\ge3$ and $D$ is a unit class. A cube is immediate. Either noncube class reduces to coefficient 2. First rescale $x,y$ by reciprocal cube-root factors for $D,D^2$. For coefficient 4 the change $(x,y)=(Y,X/2)$ gives coefficient 2 in $(X,Y)$ including the mixed product. On this model the point $(2,1,1,3)$ at the limiting parameter $a=0$ gives a simple enough Hensel approximation for all $n\ge3$, as in A8. The actual value of the form is
$$
     -27(h+1/3)+2a^2,\qquad h+1/3=4a^2/(3(a^2+27)),
$$
of valuation at least $2n-1\ge5$. Its $x$-derivative is $9+a^2$, of valuation two. Hensel applies in $x$ alone. Thus the wild point in this case needs no congruence hypothesis from outside three.

**Proof of the norm condition.** At $p\ne2,3$ the algebra of $\sqrt[3]3$ is either unramified cubic, when 3 is not a cube, or has a linear factor. The local norm conditions are exactly those of 2 above. At two and infinity there is a linear factor. At three the norms of $\sqrt[3]3$ and $1+\sqrt[3]3$ are 3 and 4. With cubes and signs they generate $\mathbf Q_3^\times$. For sufficiency base change to $K$. The extension $K(\sqrt[3]3)/K$ is cyclic, so vanishing of all local norm obstructions gives a norm by Brauer local-global injectivity applied to the cyclic algebra. Taking the norm back down the other side of the square gives $D^2$ as a norm from $\mathbf Q(\sqrt[3]3)$. Since $D^3$ is also a norm, so is $D$. Necessity follows by completion.

In particular the proposed strategy of parametrizing a norm of $D$ would encode the entire local condition. The next section shows precisely why a generic section of that construction cannot exist.

## 2. A surface comparison

Let $k$ have characteristic zero and $X/k$ be a smooth cubic surface with
$$
   \operatorname{ind}X=3,\qquad
   \operatorname{Pic}(\bar X)^{G_k}=\mathbf Z H_X ,
$$
where $H_X$ is the hyperplane class. Here the index is the gcd of degrees of closed points. For **every** Severi–Brauer surface $B/k$,
$$
                    \operatorname{ind} X_{k(B)}=3 .
$$

Indeed $k(B)/k$ is regular, so the assertion on the geometric Picard group persists. If $B$ is split, specialize a putative zero-cycle of degree prime to three at a rational point of a sufficiently small open in the plane to get one on $X$. Suppose $B$ nonsplit. Then it has index three. On either $S=X$ or $S=B$ any coherent sheaf $\mathcal E$ of generic rank $m$ satisfies
$$
                  \chi(S,\mathcal E)\equiv m\pmod 3 .
$$
To see this, use a locally free resolution and surface Riemann–Roch. The correction to $m\chi(\mathcal O_S)$ is a sum of degrees of integral zero-cycles with at most a factor $1/2$ in the denominator, all zero modulo three. Also $\chi(\mathcal O_S)=1$, by the plane or the cubic hypersurface sequence after extension of scalars.

If a closed point of degree $n$ prime to three existed over $k(B)$, its closure $Z$ in $B\times X$ would be an integral surface. Apply the formula to all higher direct images of $\mathcal O_Z$ along both projections and take alternating sums. The generic rank of the alternating direct image to $B$ is $n$. For the other projection it is zero if nondominant, or the degree $m$ if dominant, since a dominant projection is generically finite. Hence the other projection must be dominant of degree $m\equiv n\bmod3$. It follows that $B$ has a zero-cycle of degree prime to three over $k(X)$. Its Brauer class is then zero by restriction and corestriction, as the class has exponent three. But the low-degree Picard–Brauer sequence gives
$$
    \ker\big(\operatorname{Br}k\longrightarrow\operatorname{Br}X\big)
        =\operatorname{im}\big(\operatorname{Pic}(\bar X)^{G_k}
                                             \longrightarrow\operatorname{Br}k\big)=0 .
$$
The generator descends as the actual hyperplane. Since $X$ is smooth integral, $\operatorname{Br}X$ injects into $\operatorname{Br}k(X)$. This contradicts nonsplitting of $B$. The index always divides three by a line section. This proves the assertion without any smoothness requirement on $Z$.

The same conclusion holds upon adjoining indeterminates, and upon taking the function field of a cyclic cubic norm equation $N_{L/k}(q)=c\ne0$. Indeed over the cyclic extension with generator $\sigma$ this latter equation is the torus open $y_0y_1y_2=c$ with cyclic descent. Parametrize by
$$
        (y_0,y_1,y_2)=(Z_1/Z_0,Z_2/Z_1,cZ_0/Z_2).
$$
Cyclic permutation of the $y_i$ is implemented by the projective linear change $[Z_0:Z_1:Z_2]\mapsto[Z_1:Z_2:cZ_0]$. Hence the norm equation is birational to a form of the plane. For split cubic algebras the assertion is immediate. All these extensions are regular. Thus the assertion iterates for every finite sequence of such constructions even with new coefficients at each stage.


## 3. Application to the tangent problem

Take $a$ transcendental and begin over $k=K(a)$. At the divisor $a=0$ one has $v(D)=1$ and $h$ reduces to $-1/3$, a noncube in $K$ by its valuation at three. In any finite extension of degree prime to three some place over this divisor has both residue degree and ramification index prime to three. The noncube remains a noncube by taking norms. The same three-weight calculation as in Section 1 rules out a point at that place. Thus $X_a$ has index three.

Its invariant geometric Picard lattice is $\mathbf Z H_X$. For instance use the explicit primitive marking in [V3](c16geometry.tex), valid over $K(a)$ by putting $m=a/(3\ell)$. The two independent Kummer characters are given by $D$ and $(a+3\ell)/(a-3\ell)$, as follows immediately from orders at $a=0,3\ell$. The primitive rational lattice has the three rotation characters $\theta+d,\theta-d,\theta$ over the Eisenstein field. All are nonzero. The hyperplane is primitive since it meets a geometric line in degree one. This proves the invariant assertion. Both index and the invariant assertion persist under any extension of degree prime to three. For the latter use that the line field over $K(a)$ has degree nine, hence its image remains unchanged.

Consequently **no universal construction by a finite tower of cubic norm parameters and prime-to-three choices can furnish a point**. The statement includes an initial equation $N_{\mathbf Q(\sqrt[3]3)/\mathbf Q}(q)=D$ in the generic parameter, because after the quadratic change of constants it becomes exactly the cyclic norm of Section 2. It also includes subsequent cyclic auxiliary primitive equations. This is an obstruction for these specified generic function fields, not for arithmetic specializations.

In particular it applies to the [two remaining readings](tangent-audit.md). The tangent curve $v^3=A_0A_1A_2/(p^2(x^2-1))$ is itself covered here, since it has a rational function $f=v(x^2-1)$ of degree seven and its function field has degree prime to three over $k(f)$. Any rational identity or identity over a further prime-to-three extension furnishing both readings on the generic norm and tangent parameters would give the impossible zero-cycle on $X_a$. This applies also to mixed surface corrections. Indeed a simultaneous pair in the marked $t,e$ coordinates of $F_T$ can correct both $b,z$ since the reductions of $\lambda t,\lambda e$ are $b,z$. When allowing a mixed pair, one must retain the precise multiple of the first correction in the second coefficient until that multiple has been computed.

The implications to a point or zero-cycle here need only the geometric part of V12. A genuine line mark gives the Albanese origin and the degree-20 cycle. This suffices to contradict index three without any assertion about general closed-point descent over function fields.

## 4. Scope

For each rational $a$ the first equivalence gives a concrete local decision. Applying the surface comparison directly to a fixed number field where $X_a$ is everywhere locally soluble does not decide its index. The obstruction instead excludes one tempting construction, namely solving the remaining conditions by a uniform algebraic identity in the unrestricted norm parameters, even with a further finite collection of cyclic norm equations. Arithmetic selection of a non-generic subfamily, or a different analytic or geometric input, is still possible.
