# A restriction on a correction from the cubic surface

This concerns the further cover suggested by C14. It is local on a toric chart and does not restrict the use of new divisors, or of a different first factor.

Write the smooth cubic surface over $K=\mathbf Q(\zeta)$ in homogeneous coordinates
$$
                  x^3+y^3=z^3+t^3 .
$$
Set $x=1,y=u,z=R,t=V=sR$ on the usual chart, so that $R^3=(1+u^3)/(1+s^3)$. On the cover obtained by adding the original $w$ define
$$
             T=RV/u,\qquad T^3=1+w^3,\qquad Z=(1-T)/(1+w).
$$
For the line arrangements use the following three families, with indices in $\mathbf F_3$:
$$
\begin{array}{ll}
 L_{ij}:& z=\zeta^i x,\quad t=\zeta^j y,\\
 M_{ij}:& z=\zeta^i y,\quad t=\zeta^j x,\\
 N_{ij}:& y=-\zeta^i x,\quad t=-\zeta^j z .
\end{array}
$$
Let $F$ be any nonzero rational function of the cubic surface whose divisor is supported on these 27 lines and the four coordinate hyperplane sections. Denote the respective line coefficients by $c_{L,ij},c_{M,ij},c_{N,ij}$.

**Intersection calculation.** One always has
$$
                    \sum c_{L,ij}-\sum c_{M,ij}=0\bmod3 .       \tag{1}
$$
Indeed take the divisor $D=-L_{00}-L_{11}-L_{22}$. The three displayed lines are pairwise disjoint and each has self-intersection $-1$ by adjunction. An off-diagonal $L_{ij}$ meets exactly $L_{ii}$ and $L_{jj}$ among them. Thus $D\cdot L_{ij}$ is $1$ or $-2$. For $M_{ij}$ it is $-1$ because $2k=i+j$ selects the unique incident $L_{kk}$. For $N_{ij}$ it is $-3$ or zero as $i=j$ or $i\ne j$. Distinct incident lines meet simply by their distinct tangent directions. Each coordinate section has intersection $-3$ with $D$. Intersecting the principal divisor with $D$ gives (1).

**Application.** At a split tame prime choose the embedding with $0<n=v(u)<m=v(s)$. The algebra adjoining $R$ splits locally, giving three choices $R\to\zeta^i$. For every choice $T\to0$, so $[Z]=-[1+w]$ is constant on all three. It is unramified. Indeed if $w\to-1$, $v(1+w)=3(m-n)$ by $1+w^3=T^3$; otherwise $1+w$ is a unit. The conjugate chart can be written with $x=u,y=1,z=R,t=sR$, using the original three $R$'s, since $R/u$ gives the roots at $1/u$. The function $T=zt/(xy)$ is unchanged. Conjugation permutes the line indices without affecting their sums.

On the first chart only $L_{ij}$ with the chosen $i$ meet the reducing point. Each has local equation $t-\zeta^j y$ there, of valuation $n$, since the derivative with respect to $z$ is a unit and $m>n$. On the conjugate chart the same argument gives the $M_{ij}$ through its reducing point, each with equation $t-\zeta^j x$ of valuation $n$. Each coordinate hyperplane that meets the reducing point contributes the same valuation in all three branches of the corresponding chart. The smooth model over a tame discrete valuation ring is regular with geometrically integral special fibre. Thus vertical orders also contribute a constant on the three branches, while the local residual unit contributes no valuation. This proves
$$
  \sum_{\rm branches}v(F)_{\rm first}
      -\sum_{\rm branches}v(F)_{\rm conjugate}
    \ \equiv\ n\left(\sum c_{L,ij}-\sum c_{M,ij}\right)=0\bmod3.
$$
Consequently the paired local invariant of a correction
$\operatorname{Cor}([Z]\cup[F])$ is zero here. The paired convention uses the difference at the two positive embeddings as in C14/linking.md. Even replacing $Z$ by the corresponding expression with $T$ multiplied by a cube root of unity leaves this restriction unchanged on this chart.

This rules out the specified transfer for the contribution with $n<m$ whenever that contribution is nonzero. The constraint concerns the support of the **whole** divisor. For example a linearly chosen plane section not among the listed ones can evade (1), at the cost of new local terms.

## Extension to functions on the full cover

Write $S$ for the cubic surface, $E$ for the elliptic curve $T^3=1+w^3$, and $Y$ for the normalization of $S$ in $K(S)(w)$. Enlarge the preceding boundary $B$ on $S$ by the six plane sections $y=\zeta^i x$, $t=\zeta^i z$. The extra sections have intersection $-3$ with $D$, and miss both reduction points in the chart above. The obstruction still holds if the second factor $F\in K(Y)^\times$ has divisor supported over $B$.

To see this, blow up $S$ at the twelve base points $xy=zt=0$ of the pencil $T=zt/(xy)$. They are simple base points, since the vanishing coordinate on each side is a transverse parameter and the derivative in a remaining nonzero coordinate is nonzero. Each exceptional curve maps isomorphically to $\mathbf P^1_T$. Take the normalization of this blown-up surface in $K(S)(w)$. Each exceptional curve lifts to a single horizontal component since $T^3-1$ is a noncube on the curve. The same automorphism $\sigma:w\mapsto\zeta w$ over $S$ acts on the normalized surface.

Every strict transform of a component of $B$ is vertical for $T$ or has only one component above it. Indeed the $L,M$ families lie above $T^3=1$, and the coordinate sections above $0,\infty$. For each $N$ line, $T$ is a nonzero constant times $(z/x)^2$, so $T^3-1$ has simple zeros. On $y=\zeta^i x$ one has $R^3=2/(1+s^3)$ and $w^3=-(1-s^3)^2/(1+s^3)^2$, with zeros of order two above $s^3=1$. On $t=\zeta^i z$, $R^3=(1+u^3)/2$ and $w^3=(u^3-1)^2/(4u^3)$, likewise with zeros of order two above $u^3=1$. Thus none of these coverings splits.

The generic fibre over $E$ is geometrically integral. In the quadric $zt=Txy$ parametrize $x=ab,\ y=cd,\ z=ad,\ t=Tbc$. The surface equation becomes
$$
         (a/c)^3=(T^3 b^3-d^3)/(b^3-d^3),
$$
a noncube even over algebraically closed constants at the generic $T$, by its simple zeros. This gives the unique component since the two binary cubics have no common root. In particular, a rational function with vertical divisor belongs to $K(E)$ by properness of the generic fibre.

Apply this to $\sigma F/F$, whose horizontal valuations vanish by the component calculation. By Hilbert 90 over $K(E)/K(T)$ there is $G\in K(E)^\times$ with $\sigma G/G=\sigma F/F$. Thus
$$
                              F=F_S G,\qquad F_S\in K(S)^\times .
$$
Away from $T=0,\infty,\zeta^i$ the valuations of $G$ are constant above each closed point of $\mathbf P^1_T$, since the divisor of $\sigma F/F$ misses these fibres. The map $E\to\mathbf P^1_T$ is unramified there. Multiplying $G$ by functions in $K(T)$ removes all such valuations, allowing poles at infinity. The fibres of the remaining $T$-values on $S$ are supported on $B$, as follows either by the equations or by factoring $z^3t^3=x^3y^3$ on $S$. Therefore $\operatorname{div}(F_S)$ is supported on $B$ as required.

In the chart $0<n<m$, every branch on each side specializes on $E$ to the same point $T=0,w=-\zeta^\ell$, with $v(T)=m-n$. The order of $G$ is constant on the three branches of either side: $T$ is a local parameter there, the nine permitted points have distinct reductions away from 3, and the smooth special fibre is integral. Thus $G$ contributes a multiple of three to either sum of valuations. Applying (1) to $F_S$ finishes the proof.

The factorization is also useful for testing other first factors. Here the common first factor $Z$ matters. Other functions on $E$, for instance $T-\zeta w-1$, can have order one at a point above $T=0$, so their unit parts depend on the branch of $R$. Such general paired symbols need a separate test.
