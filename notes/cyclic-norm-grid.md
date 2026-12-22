
# Four directions in the affine plane and a sufficient norm criterion

This argument removes an integral gluing ambiguity in the cyclic problem. It gives a sufficient system of four cubic trace equations in nine variables. Their simultaneous solubility remains open.

## 1. Input

Use cyclicbridge and cyclicinit, after choosing a frame **split in its permutation coordinates** over a field $k$ containing $\zeta$ and killing the binary sign. This is available after a prime-to-three extension in the transposition frame, including the Fourier transform of the scalar cyclic case. We keep the twists of the individual axes. All isomorphisms here are geometric unless the field is indicated. Write $E_i$ for the three elliptic factors in $\mathcal T$, $i=0,1,2$. All their first kernels are canonically the same constant group, identified with $\mathbf F_3$, since only the rotations differ. Use $\lambda=\rho-\rho^2$.

There are points $D_i$ on the three elliptic curves and a prescribed lift $\widetilde D$ in $N$, all rational at parameter one. Their first Kummer classes are characters $h_i$ with
\[
 h_0+h_1+h_2=0,\qquad h_1-h_0=c.
\]
The binary class is $c$, and the two characters $h_0,h_1$ are independent by the full marking. Let $M/k$ be the elementary extension of degree nine defined by them, with group $V$. For each of $h_0,h_1,h_2,c$ let $L_i$ be the corresponding degree-three field. Write $L_i^0$ for its trace-zero plane.


For each $i=0,1,2$ form the affine twist of $E_i$ by the translation cocycle $-h_i$, denoted $C_i$. Thus the point $Q_i^0$ with $\lambda Q_i^0=D_i$ is rational on $C_i$, and it is off the fixed locus of $\rho$ since $h_i$ is nonzero. This uses the convention that an ordinary Kummer cocycle is $sQ_i^0-Q_i^0$. In addition to these translations, the common multiplicative twist at $t$ is by $\rho^{\operatorname{Kum}(t)}$, as in cyclicbridge.

In the affine chart off the three fixed points the equation of the latter twist is
\[
 Y_i\in L_i^0,\qquad N_{L_i/k}Y_i=t^{-1} N_{L_i/k}Y_i^0
\]
for a fixed nonzero $Y_i^0$ attached to $Q_i^0$. To see this, quotient by $\rho$. This is a genus-zero curve with the rational image of $Q_i^0$. Its three branch points are a triple for $L_i$, namely the geometric first-kernel points with Galois translations $-h_i$. Identify their projective line with $\mathbf P(L_i^0)$ by sending each branch point to the vanishing of the corresponding embedding coordinate, an identification over $k$ by uniqueness. The three tangent characters of $\rho$ coincide with $\zeta$. The cyclic cover therefore has homogeneous equation $T^3=\mathrm{const}\cdot N(Y_i)$ with $\rho(T)=\zeta T$ on points, by Kummer theory on the line (the quotient of the two defining functions has divisor divisible by three and is a cube up to a constant). Evaluating at $Q_i^0$ fixes the constant in the chart $T=1$.


The actual companion also has such an equation with subscript $c$, with the norm on the right replaced by a nonzero scalar $m_c$ multiplied by $t^{-1}$. Its local solubility at one makes $m_c$ a cyclic norm by the cyclic Hasse norm theorem. In fact a point at infinity requires $L_c$ split locally, in which case the norm condition already holds. Choose $Y_c^0\in L_c^\times$ of norm $m_c$, with no trace requirement.

## 2. Criterion

Suppose a nonzero $Z\in M$ satisfies the four trace equations
\[
 \operatorname{Tr}_{L_i/k}\left(Y_i^0 N_{M/L_i} Z\right)=0,
 \qquad i=0,1,2,c. \tag{1}
\]
Then $X(k)\ne\varnothing$. It is equally sufficient to solve (1) after any extension of degree prime to three, by descent for cubic surfaces. In particular the algebras here remain fields.

Put $t=(N_{M/k}Z)^{-1}$ and $Y_i=Y_i^0 N_{M/L_i}Z$. The companion has a point and the other three equations give $Q_i$ rational in $C_{i,t}$, hence $P_i=\lambda Q_i\in E_{i,t}(k)$ with the prescribed first Kummer classes. The remaining question is gluing across the index-three lattice. It is **not** enough simply to produce three points with these first Kummer classes.

Write $j:\mathcal T\to N$ for the lattice map given by $\lambda$ times the identity into the smaller lattice, with $\iota j=\lambda$. The same notation is used in the twists. Its kernel inside $\mathcal T[\lambda]$ is precisely the plane of sum zero, by the definition of the lattice. For a triple $Q$ with $\lambda Q=P$ and corresponding first Kummer characters $h_i$, the point $jQ$ is rational and maps to $P$.

At parameter one the choices of $Q_i^0$ are made so that $jQ^0=\widetilde D$. This is possible since $j$ maps the first-kernel triple onto $\ker\iota$. We use these choices in defining $Y_i^0$.

It suffices to choose $\lambda R_i=Q_i$ such that the cocycles
\[
       A_i(s)=s^{(t)}R_i-R_i\in E_i[\lambda^2]
\]
differ from their initial counterparts $A_i^0(s)$ by first-kernel elements of sum zero for every $s$. The underlying geometric torsion is identified via a fixed cube root of $t$. Indeed applying $j$ then gives precisely the initial Kummer cocycle, since its action on elements of $\mathcal T[\lambda^2]$ with top in the plane lands in $N[\lambda]$, with its original identification. Cyclicbridge now gives the desired point. Although we have extended the field of definition of the data, the initial proposition applies by base change with the original lift.

## 3. The comparison formula

For one of the three axes suppress $i$, with $h$ the corresponding character. Work first universally over the connected open $B$ of the trace-zero plane where $N Y\ne0$. It has base point $Y^0$. Put $r=N(Y/Y^0)$ and $t=r^{-1}$. Index the three coordinates of $Y$ by $j\in\mathbf F_3$ so $s(Y_j)=Y_{j+h(s)}$ on the base. Choose cube roots of the three ratios $Y_j/Y_j^0$, all equal to one at the base point, and use their product as the cube root of $r$. In the following formulas $s$ is in the étale fundamental group of $B$ and the coefficient signs have been split. All the covers here are finite étale on $B$, including division in the elliptic scheme.

Let $U_j(s)$ measure the exponent of $\zeta$ by which $s$ sends the root in slot $j-h(s)$ to that in slot $j$. Then
\[
 R_0(s)=\sum_j U_j(s)=\operatorname{Kum}(r)(s),\qquad
 B_h(s)=\sum_j j U_j(s),\qquad dB_h=-h\cup R_0.
\]
Here $R_0$ is simply an additive character, unrelated to any division point. Choose a division point $R$ over the universal $Q$ with the prescribed value at the base point. Put $b=A-A^0$, viewed in the constant first kernel since $\lambda A=\lambda A^0=h$. Since $\rho\equiv1-\lambda\bmod\lambda^2$, the varying action on the second kernel adds $R_0(s)\lambda$ before the old action. Thus
\[
                db=-R_0\cup h .
\]
Consequently $b+B_h-R_0h$ is a cocycle, with ordinary pointwise product in the last term. We claim it vanishes.

On the subgroup fixing $L_h$, the chosen $Q$ is an ordinary point of the varying elliptic curve, and $A$ is its ordinary first Kummer character. The tangent ratio at any two distinct fixed points computes this character up to a nonzero scalar. In this model the ratio is $Y_j/Y_{j'}$, since the corresponding linear forms have triple contact at the respective flexes. Explicitly the tangent ratio has divisor $3(R_j-R_{j'})$ and Kummer evaluation computes pairing of the ordinary three-division class with $R_j-R_{j'}$. The pairing quotients the three-torsion by its first kernel, so gives the first-isogeny class. One can evaluate relative to the zero flex using the two other flexes, avoiding the support. The ratio's value there is constant in $t$, because the branch coordinates are fixed. Comparing with $Y^0$ thus shows $b$ restricts to a fixed multiple of $B_h$ on this subgroup (the ratio of slots $1$ and $-1$). The same calculation can be made in the generic function field since restriction of the finite étale characters is injective there.

But $B_h$ on this subgroup is not invariant. Conjugation by $s$ adds $h(s)R_0$ there by the displayed formula for $dB_h$, and $R_0$ is nonzero even geometrically by a simple zero of $N Y$. Since $b+B_h-R_0h$ is a global character, its restriction must therefore vanish. It now inflates from the cyclic constant-field quotient, so its vanishing at the base point proves
\[
                          b=R_0 h-B_h .\tag{2}
\]

For the specialization to (1), choose cube roots of the nine conjugates of $Z$, indexed by $v\in V$. For each $i$ take the corresponding products over $h_i(v)=j$ as roots for the three slots. Such choices can be made in (2) by choosing specialization paths separately for each axis: the three linear forms on its plane have distinct zero divisors and hence independent cube classes geometrically, so the cover of their cube roots is geometrically connected. Transport the division point along the same path. The product over all nine slots gives the one common cube root of $r$ in all three applications. The $U_j$ for each axis are the respective sums of the nine Kummer coordinates. Therefore $\sum_i B_{h_i}=0$ since $\sum_i h_i(v)=0$ at every $v$, and $\sum_i b_i=0$ by (2). This proves the criterion including the integral condition.

## 4. What remains

In split coordinates (1) is an affine-plane array of nine entries with one weighted sum of the three parallel triple products in each of the four directions. The first three coefficient triples are trace zero. Consequently those three cubic forms vanish identically on the three complementary planes in $\mathbf P(M)$ given by the eigenspaces for $\operatorname{Gal}(M/L_c)$, using cube-root eigenvalues. This does not by itself solve the fourth form: any point on one of these planes would have $N_{M/k}Z$ a cube, and hence the original companion would already have a point. No general solubility of all four forms is asserted here.
