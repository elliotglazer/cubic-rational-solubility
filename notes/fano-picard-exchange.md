# Picard periods with two nonsplit exchanged axes

This extends the peripheral and area arguments of fano-picard-angle.md. The phase argument in fano-picard-phases.md supplies one small case. The proof is on Betti lattices. No claim of bounded arithmetic ramification of a chosen ordering of lines is made.

## 1. Setting and conclusion

Write $O=\mathbf Z[\zeta]$, $\lambda=i\sqrt3$, and use a Hermitian form linear in the second slot. In a unimodular $O$-lattice $T$ of signature $(4,1)$ let $L$ be the primitive homogeneous part of signature $(2,0)$ and $K$ its perpendicular, of signature $(2,1)$. We assume
\[
 L=O w_1+O(w_1-w_2)/\lambda,\qquad H(w_i,w_j)=M\delta_{ij},
 \qquad M=3^d c,\quad 3\nmid c,\quad d\ge3.
\]
Here $w_i$ are the individual axes of paper/deepexchange.tex. The formula for $L$ holds globally in the nonsplit case since the ratio of characters takes a primitive cube root value and the two projectors have denominator at most $\lambda$. Put $A=3^{d-1}$.

Let $B$ be a smooth complete complex curve, with a nonconstant negative-line period map on the universal cover of a punctured $B$. Suppose the projective monodromy is induced by elements of $U(T)$ preserving the individual axes. After dividing by a common sixth root of unity their actions on the axes are
\[
                            (\alpha,\beta)=(\zeta^j,\zeta^{-j}).
\]
Indeed the two signs agree since the primitive generators have the same nonzero reduction. Suppose every peripheral element $R$ is quasi-unipotent, with a unipotent power differing from one by a square-zero matrix, as for weight one. Assume the period is not contained in any rational positive vector mirror, as follows from absence of additional homogeneous subfactors. The reduction of $K$ has a one-dimensional nonsingular quotient of norm residue $-1$. The sign below means the action of the normalized monodromy on this quotient.

**Claim.** For $d\ge5$ either sign is allowed. For $d\ge3$ with positive sign the same conclusion holds, with the Picard Jacobian hypotheses of fano-picard-phases §6 used for $M=27$. In these cases $g(B)\ge2$, and the area of the map over $B$ is bounded for fixed genus.

In the metric argument only peripheral signs matter. In the Picard exception $M=27$ assume the positive sign for the full image. No ordering of the lines on the cubic surface is needed in any of the metric cases.

The discriminant gluing identifies $L^\#/L$ anti-isometrically with $K^\#/K$. Thus $K$ has elementary lengths $0,2d-2,2d$ at $\lambda$, and determinant $-M^2/3$. Indeed the determinant of $T$ is $-1$ and the respective finite discriminant modules are isomorphic also globally. The image $D$ of $L$ in $T/\lambda$ is a maximal isotropic plane. The residual nonsingular quotient of $K$ is $D^\perp/D$, with the asserted sign by removing two hyperbolic planes.

## 2. Equal phases at an end

Here $\alpha=\beta=1$, so $N=R-1$ on $K$ maps $K^\#$ into $K$ by gluing. Every two-row minor on $K$ is divisible by $\lambda^{2d-2}$. A nontrivial root of unity differs from one with $\lambda$-valuation at most one. If $N$ has three nonzero eigenvalues this contradicts the determinant, and if exactly two, it contradicts the sum of principal two-row minors. Thus there is at most one nontrivial eigenvalue $\xi$ of $R$, counted with multiplicity. If none, there is either no end projectively or a central translation
\[
                           1+\lambda n f H(f,-),
                 \qquad 0\ne n\in\mathbf Z,
\]
with primitive isotropic $f\in K$. Indeed $N$ has rank one in the nontrivial case, is skew-adjoint, and the purely imaginary coefficient is integral.

Otherwise $\xi\in\mu_6$ and $N^2=(\xi-1)^2 P_v$ for orthogonal projection onto the primitive eigenline $O v$. Thus $H(v,v)$ divides $(\xi-1)^2$ globally, by primitivity and the map $K^\#\to K$. In the finite case it even divides $\xi-1$. The possible positive norms before the finite test are $1,2,3,4$. Residue excludes $1,4$, and $3$ is impossible since after splitting off the nonsingular unit line the other entries are divisible by nine, so a norm exactly divisible by three is $-1$ after division by three modulo three. A negative eigenline has positive-definite complement, hence forces the finite case. A positive eigenline of norm two also forces the finite case. Its perpendicular binary form cannot contain an isotropic vector over $\mathbf Q(\zeta)$, since the negative of its determinant is in the class of $M^2/6$, not a norm at the inert prime two. A nontrivial unipotent part would yield such a vector.

Thus there are only negative unit centers of orders $2,3,6$, or positive norm-two mirrors of order two. In the positive-sign case only order-three centers occur. The same determinant observation shows no rational isotropic can be orthogonal to a mirror.

## 3. Unequal phases at an end

Take $g=R^2$, killing the sign and retaining two distinct primitive phases. Its reduction on $T/\lambda$ is unipotent by the flag $D\subset D^\perp$, and on $D$ it has a single nontrivial block by the divided difference. The only possible eigenvalues are cube roots. Indeed all are of three-power order by reduction, and a primitive ninth root takes up all of $K$, with $g^3-1$ a unit times $\lambda$ on $K$ and zero on $L$, impossible on the gluing of exponent $\lambda^{2d}$. Both primitive roots must occur on $K$. Otherwise applying the other factors of the characteristic polynomial of $g$ on $T$, with multiplicities, gives an integral multiple of projection onto a single $w_i$, with multiplier of valuation at most four. Primitivity and unimodularity require $2d$.

Here is a direct Betti version of the inertia and determinant arguments in paper/deepexchange.tex and paper/exchangereduction.tex. In particular this avoids a condition on the arithmetic Weyl group.

If there is a double block on the three-space, it is attached to one of the two primitive roots, the other having multiplicity one there. Put $X_0$ equal to the saturated image of $g^3-1$. Its reduction is isotropic in $D^\perp$, hence in $D$, and fixed by $\bar g$, hence equal to the common line $Z$ of the $w_i$. The lattice $X_0^\perp/X_0$ is positive definite unimodular of rank three. Its $g$ has two primitive roots with multiplicities one and two, acting semisimply. The action is trivial modulo $\lambda$, since a square-zero unipotent difference on this residual nonsingular three-space has totally isotropic image and is skew-adjoint, hence has rank at most one and even. Its two eigenspaces therefore split integrally by dividing the projection numerators by a unit times $\lambda$. Both are positive definite unimodular globally, so their reductions are anisotropic. The classes of $w_i$ in the quotient are divisible by $\lambda$ because they reduce to $Z$. After division the norms $M/3$ are still divisible by three, so each divided class vanishes modulo $\lambda$. This contradicts independence of $(w_1-w_2)/\lambda$ from $Z$.

Now $g^3=1$. Write $U=\bar g-1$. If $U^2\ne0$, its image under squaring is totally isotropic, and $U^2$ self-adjoint. Thus one can choose $\bar h$ with $H(U^2\bar h,\bar h)\ne0$. The span of $\bar h,U\bar h,U^2\bar h$ is nondegenerate by the anti-diagonal entries of its Gram matrix. For any lift $h$ it gives a regular direct summand over the local ring at $\lambda$, with orthogonal complement $B_0$ of rank two. The complement reduces trivially under $g$ since the residual orthogonal group in dimension two has order prime to three. Thus the fixed primitive vector in the regular summand reducing to the image of $U^2$ spans the only fixed line inside $\operatorname{im} U$. In particular this is $Z$, since the divided difference maps to $Z$.

For $i=1,2$ put $u_i=\sum_{j=0}^2\zeta^{-ij}g^j h$ and number the $w_i$ by the same eigenvalues. The $u_i$ are primitive on the respective regular eigenlines and reduce to $U^2\bar h$. Since they are three times the respective projections of $h$,
\[
 H(u_i,u_i)/3\equiv H(U^2\bar h,\bar h)=t\ne0\bmod\lambda.
\]
Write $w_i=c_i u_i+\lambda b_i$ with $c_i$ units and $b_i\in B_0$. Both $b_i$ have norm $-t$ modulo $\lambda$, since $9\mid M$. They give the two primitive eigenlines of $B_0$. Thus each of the two rank-two eigenspaces has determinant of valuation one at three and normalized residue $-t^2=-1$. On the other hand their global lattices are unimodular away from three by the integral projectors there. At least one is positive definite, with global determinant $+3$, a contradiction.

Consequently $U^2=0$ and $U$ has rank two, by nontriviality on $D$ and skew-adjointness. Each spectral projector has denominator at most $\lambda$ because its numerator after multiplication by three reduces to $U^2$. Each rank-two eigensublattice has elementary lengths $1,1$. Their sum must be even since the Hermitian determinant is rational. Lengths $0,0$ would split off a unimodular eigenspace, leaving the two-dimensional isotropic image of $U$ in a nondegenerate three-space, impossible. The rank-two Gram determinant after division by three therefore has residue $-1$, from the off-diagonal product. Hence every rank-two eigenspace has determinant $-3$ globally and carries the negative direction. There can be only one. The multiplicities on $T$ are thus two and three, and on $K$ one and two, with the simple eigenline negative. This is a center of order three for $g$.

If the sign is positive then $R$ itself has three-power order. The preceding argument for $g$ works also for $R$, so the order is three. If the sign is negative, $R$ has order six. Its cube fixes $L$ and acts as in §2, commuting with $g$. It cannot be a negative unit reflection since the center below has norm $-M$, so it is a mirror reflection whose mirror contains the center.

## 4. High centers and separations

Call the primitive negative vector of §3 $v$, belonging to the rank-two eigensublattice $U_i$ of $T$ containing $w_i$. This lattice has determinant $-3$ and $H(w_i,U_i)=\lambda O$. Indeed all pairings in it are divisible by $\lambda$ and we may apply $\lambda$ times the projector to a vector pairing to one with $w_i$. Choose a vector $u_0\in U_i$ with $H(w_i,u_0)=\lambda$. Together with $v$ it is a basis of $U_i$, so taking determinants gives $H(v,v)=-M$. Write
\[
            u_0=(\lambda/M)(w_i+s v),\quad
                 s\in O,\qquad s\bar s\equiv1\bmod M/3 .
\]
The coefficient is integral by primitivity of $v$ applied to $(M/\lambda)u_0-w_i$, and the congruence follows from the norm. In particular $s$ is a unit at every prime dividing $M$.

It follows that $H(v,K)\subset (M/\lambda)O$. For two such centers the quantity $H(v,v')/M$ is integral. For equal assigned axes its norm is congruent to one modulo $M/3$ and for different axes it is divisible by $M/3$ in $O$, by pairing the two displayed vectors and reducing at primes of $M$. These estimates apply to any pair of transported centers. For any positive norm-two mirror, negative unit center or primitive isotropic $x$,
\[
                 |H(v,x)|^2/M\ge M/3
\]
unless the pairing is zero.

For two arbitrary vectors of $K$ the determinant of their binary Gram matrix is divisible by $A=3^{d-1}$, by the elementary lengths. For a primitive isotropic $f$ the nonsingular unit coordinate at three is divisible by $\lambda^{d-1}$, whence $|H(f,x)|^2\ge A$ for every nonorthogonal $x\in K$, and $|H(f,f')|^2\ge A^2$ for nonparallel isotropics.

Use the complex hyperbolic metric of holomorphic sectional curvature $-1$. If $n,n'$ are negative centers with $d_n=-H(n,n)$, the squared hyperbolic cosine of half their distance is
\[
                     |H(n,n')|^2/(d_n d_{n'}).
\]
For a center and a mirror of norm two, the squared hyperbolic sine of half their distance is $|H(n,m)|^2/(2d_n)$. For two disjoint mirrors, the squared hyperbolic cosine of half their distance is $|H(m,m')|^2/4$. These follow by orthogonal projection and the negative-line distance formula. The height $y_f([Z])=-H(Z,Z)/(4|H(f,Z)|^2)$ has logarithm with Lipschitz constant one. At the center or on the mirror it is at most $d_x/(4|H(f,x)|^2)$, where $d_m=2$, by projection of $f$ onto the mirror plane in the latter case.

## 5. The large-depth estimate including signs

Assume $d\ge5$, so $A\ge81$. Use the cusp horoballs of fano-picard-angle §3 with $D_0=6.68$. Around each distinct mirror use its open tube of radius $r$ with $\cosh r=6.01$. Use balls of the same radius around the centers **except** those on a mirror.

These regions are pairwise disjoint, with strict margins.

* For two centers, the squared half-distance cosine is either at least $1+A$ or at least $M/3$, by §4 and strict inequality over one.
* For a nonincident center and mirror, the squared half-distance sine is at least $(A-2)/2$, since for a negative unit center the squared norm of its pairing is $-2\bmod A$. This exceeds $6.01^2-1$.
* For two distinct mirrors the squared pairing is $4\bmod A$. Equality to four would yield an isotropic vector perpendicular to a mirror, impossible by §2. For $A\ge243$ this gives a bound $247$. For $A=81$ the values $85=5\cdot17$ and $166=2\cdot83$ are not Eisenstein norms by inert primes, again giving $247$. This also proves the mirrors are disjoint.
* Two cusp horoballs are disjoint by the isotropic pairing estimate as in fano-picard-angle §3. A ball or tube of radius $r$ is disjoint from a horoball since
\[
                   6.68 e^r<2\sqrt3\,|H(f,x)|^2/d_x
\]
by the same inequalities.

Pass to the torsion-free level cover of degree $n$ as in fano-picard-angle §2. Write $t$ for the number of translation ends and $o_P$ for each nontrivial finite local order. The area upper bound is
\[
            2\pi n\Big(2g(B)-2+t+\sum_P(1-1/o_P)\Big).
\]
The cusp horoballs already supply at least $6.68nt$. Each center ball gives at least $2\pi(\cosh r-1)$ per lifted end there by the radial flux estimate (9)–(10) of that note with test function one.

A mirror tube gives the same lower bound per intersection counted with multiplicity, which also counts every lifted finite end assigned to a center lying on that mirror. In ball coordinates $(x,y)$ with mirror $x=0$, put
\[
              b=|x|^2/(1-|y|^2)=\tanh^2(\operatorname{dist}/2).
\]
The potential for the area splits as $-2\log(1-|y|^2)-2\log(1-b)$. The first part is semipositive, and $dd^c\log b$ is semipositive with an atom $2\pi$ per intersection multiplicity on the source. Apply the same flux estimate to the second part. The function $b$ descends on each tube since it is given by distance and the tubes are disjoint. On the source the preimages of smaller closed tubes are compact after filling the finite ends, since none can approach a translation end. Local finiteness of the tubes follows by a lattice norm bound on the fixed-norm normals of mirrors within bounded distance of a compact set. Containment in a mirror was excluded by assumption.

Thus each $P$ contributes at least $2\pi n\cdot5.01/o_P$, strictly more than $2\pi n(1-1/o_P)$ since $o_P\le6$. All margins are uniform. This proves both the genus and area assertions.

## 6. Positive sign in the remaining cases

There are only order-three centers and translations.

For $M\ge81$ use $\cosh r=4.35$ as in fano-picard-angle. Distinct unit centers have squared half-distance cosine $>1$ congruent to one modulo nine and thus at least nineteen since ten is not an Eisenstein norm. A high center has squared half-distance cosine at least $M/3\ge27$ from every other center, by §4, and its ball misses all the cusp regions. Thus the only overlaps are those of negative unit balls with cusp regions, exactly as in fano-picard-angle §§4–8. The same angular tests there give the result.

For $M=54$ use $\cosh r=4$. High centers have squared half-distance cosine at least eighteen to all others. The unit centers still have lower bound nineteen among themselves. Cusp pairings at high centers give a ratio at least eighteen, so $6.68e^r<2\sqrt3\cdot18$ suffices. For a negative unit center $v$ the pairing with a cusp cannot have squared norm nine. Indeed $K=O v\perp K_1$ and the reduction of $H|_{K_1}/9$ has rank one, of norm class $-1$. This last assertion follows from the anti-isometry of discriminants. The shorter component of $L$ has length four and norm $2M/3=36$, hence divided unit $4\equiv1$. More explicitly take the order-$\lambda^4$ class of its generator divided by nine in $L^\#/L$, and match it to a class $x/9$ in $K^\#/K$ with $x\in K_1$. The norm divided by nine of $x$ is $-4$ modulo three. An isotropic with unit pairing of squared norm nine would give a vector of norm nine in $K_1$, impossible. Therefore all cusp regions and balls are disjoint, and the elementary area bound suffices.

For $M=27$ the hypotheses of fano-picard-phases §6 apply, including the existence of the principal Picard Jacobian model as in paper/picardrestriction.tex. Every nontrivial finite end contributes nonzero diagonal projective first digit, since the two eigenvalues are cube roots differing by valuation one and the operator is scalar on the residual principal model. Thus it appears as one of the branch points in fano-picard-phases §2. Write $e$ for the number of finite ends and $r$ for the number of branch points, so that $e\le r$. The argument in §§3–5 there proves not only the genus assertion but, for $r>0$,
\[
                         3r\le3(2g(B)-2)+2r.
\]
Indeed if the inequality fails the signed differential in the rank-two case or the paired difference in the rank-one case is forced to vanish, yielding the corresponding translation or matching contradiction. Consequently $e$ is bounded in fixed genus. The disjoint cusp horoballs alone give area at least $6.68nt$, so the area upper bound in §5 bounds $t$, and hence the area as well.

## 7. Scope

For the application to finite-type closures as in fano-picard-angle §9, it is enough to mark both homogeneous axes individually up to individual units on the primitive maps. Their common residual sign is forced, and the above normalization is permitted. Any actual weight-one family carrying this marking has the required peripheral hypotheses. For descent from coarse data one must check that any generic ambiguity acts projectively trivially. For example, if on the mixed threefold the generic deck commutant is a field of degree dividing three over $\mathbf Q(\zeta)$ as in paper/partition.tex, a finite polarized automorphism there acting via the field is a scalar sixth root or has a primitive ninth-root part. The latter cannot extend to the gluing with the two fixed homogeneous axes, since its sixth power differs from one by a uniformizer on $K$ but is trivial on $L$. In the former case the scalar must agree on both axes, by gluing and the large individual denominators. Thus a family after a generically finite base change has an unambiguous projective system on the marked open, and at an end a finite power of its monodromy agrees projectively with ordinary family monodromy. This yields the stated Jordan and quasi-unipotence tests.

The argument does not exclude arbitrary residual sign at $d=3,4$, nor smaller $d$. It uses the positive sign on the actual monodromy for the small-depth cases, not merely after passing to an unspecified double cover.
