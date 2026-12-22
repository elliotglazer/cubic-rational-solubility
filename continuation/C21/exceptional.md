# C21. Resolving an invisible class on the dual side

Use the hypotheses and notation of [result.md](result.md), including **both** (E) over $\mathbf Q$ and the additional two-cubic Schinzel assumption. Here $H=ps^3+s+r,\ G=H-1$, and $J=H+\operatorname{disc}(H)/(27p^2)$ as in C17/result.md §4. H and G are irreducible. The Galois shift classes of their roots are $b_H,b_G$ in modules of signs $h,g$, respectively. A class is regarded up to sign. We retain local solubility.

**Strengthening of (1).** The conclusion of the fixed-field proof holds under the following conditions.

1. If $h=\delta$, require either $b_H\in\langle w\rangle$ or a choice of an old locally soluble section where $b_H$ fails the primary local condition.
2. If $g=\chi\delta$, require either a choice of an old locally soluble section where $b_G$ fails the dual local condition, or a prime splitting D and H completely with $J$ irreducible modulo that prime. All local choices must be simultaneous.

The latter prime can be required to split $\mathbf Q(\zeta_3)$ and any extra quadratic fields as well, by choosing a power of its Frobenius and applying Chebotarev. For irreducible J this prime exists precisely when the J rotation character is independent of the D and H rotations over the compositum of the quadratic fields. Indeed all three restrictions to the multiquadratic field are homomorphisms to $\mathbf F_3$ with signs $\chi hg,\delta,h$, respectively. When $g=\chi\delta$ the first sign is $\delta h$, so independence holds automatically if $h,\delta\ne1$. If exactly one is trivial, dependence requires J to define the same cubic field as the other signed triple. These assertions concern the J field of C17. If J has a rational root C17 supplies a separate geometric argument.

At matching signs, failure of an old primary condition on $b_H$ is equivalent to failure of local solubility of $C_{H(s)}(\mathbf Q[T]/H)$. An easy sufficient condition is that the leading coefficient p is not a local norm from the cyclic field cut out by $b_H$ over the quadratic sign field. Indeed $H(s)=pN(s-t)$ for an H-root t and local solubility forces a norm. A parallel test with $-p$ and $b_G$ works on the dual side, as shown below. A local choice can be certified directly on the two finite Kummer images.

## The extra dual test and the last primes

With condition 1, the primary cuts of result.md go through unchanged. For the dual cuts eliminate every class outside the span of $b_G$ when its sign matches. This is possible by the same restriction argument. If the old choices or cuts exclude $b_G$, finish as there. In the residual case the abstract groups are exactly
$$
                U=\langle w\rangle,\qquad U^*=\langle b_G\rangle.
$$
Here and below $g=\chi\delta$.

Choose a fresh large prime $\ell$ splitting D, H and $K=\mathbf Q(\zeta_3,\sqrt{\delta})$ completely, with J irreducible modulo $\ell$. In this notation $\sqrt\delta$ denotes a generator of the quadratic sign field, which can be omitted if trivial. Avoid a finite set specified by the norm choice below. Require H of order one at $\ell$, reserving a choice between two H-roots. Since w vanishes there, (2) and duality give
$$
            U=\langle w\rangle,\qquad U^*=\langle b_G,y\rangle
$$
for a class y ramified at $\ell$. The spaces do not depend on the chosen root. The remaining sign adjustments from result.md are harmless. In fact the two normalized output signs are the same for either H-root since both orders and all conductor congruences are the same. Apply Schinzel for each root choice separately. For $\delta=1$ the terminal H-prime again splits in D by reciprocity and contributes just $[a]$ on the dual side. For $\delta=\chi$ the terminal G-prime necessarily leaves both dual classes in place, since $[1-a]$ has fresh valuation there and forces primary growth by one. In particular $y$ satisfies the dual conditions at all primes for either choice, including the two different terminal G-primes where its localization is zero.

In each specialization
$$
 \dim\mathrm{Sha}(A_a)[\phi]\le1,\qquad \dim\mathrm{Sha}(A'_a)[\nu]\le2.
$$
It suffices to show for one of the two choices that the class of $b_G$ in $\mathrm{Sha}(A'_a)[\nu]$ is outside $\phi\mathrm{Sha}(A_a)$. Indeed by perfect Cassels–Tate duality the latter image is the orthogonal complement of $\mathrm{Sha}(A'_a)[\nu]$. A nonzero restriction of an alternating pairing requires dimension at least two. Thus the dual kernel has dimension two and the primary one has even dimension by the same square-order argument as in result.md.

## A necessary lift condition

Work over K, whose degree divides four. If the class of $b=b_G$ were in $\phi\mathrm{Sha}(A_a)$ over $\mathbf Q$, it would remain so after restriction. The following necessary test over K uses no finiteness hypothesis over K. Take any global lift F of b to $H^1(K,A_a[3])$ along
$$
           0\longrightarrow V\longrightarrow A_a[3]
                     \xrightarrow{\phi}V^*\longrightarrow0.       \tag{4}
$$
At each place v take a local point $P_v\in A_a(K_v)$ with $\partial_\nu(P_v)=b_v$. Let $d_v\in H^1(K_v,V)$ map to $F_v-\partial_3(P_v)$, possible since $\phi\partial_3=\partial_\nu$. The number
$$
              B(F,y)=\sum_v\operatorname{inv}_v(d_v\cup y_v)
$$
is independent of the choices of $P_v,d_v$. Ambiguities are in the $\phi$-Kummer image, orthogonal to $y_v$. In particular, if $P_v$ changes by $\nu(P'_v)$, its ternary boundary changes by the image of $\partial_\phi(P'_v)$. The ambiguity from the kernel on $H^1(V)$ also belongs to this local image.

If the desired preimage in $\mathrm{Sha}(A_a/K)$ exists it is killed by three. Lift it to $H^1(K,A_a[3])$ and correct by the ternary boundary of a global point so its projection is exactly b. This corrected lift is a local ternary boundary everywhere. Its difference from F comes from a global class on V, hence reciprocity gives $B(F,y)=0$. We will vary this necessary test by a nonzero amount.

## An explicit lift

Index the Fourier coordinates as in result.md. Let Q be the translation point inducing $z_i\mapsto z_{i-1}$ on the coordinate tuple, and write $R(M)=(x,y,T)=(0,-M,1)$ for $M^3=m=1-a$. Then $R(\zeta M)=R(M)+Q$. Over K both end modules of (4) are constant, generated by Q and $\phi R$. Thus the extension cocycle of (4) is the Kummer character of m. Number the G-roots $r_i$ so that $\sigma r_i=r_{i+b_\sigma}$ over K, identifying $b_\sigma$ with $b_\sigma\phi R$.

Let $K_G=K(r_0)$, cyclic of degree three over K. There is $d\in K_G$ of norm $-p$. Indeed at the old places the local dual Kummer condition gives a lift to (4) so the cup of the m-character with b vanishes. This is the local cyclic norm condition for $m=-pN_{K_G/K}(s-r_0)$. Elsewhere $-p$ is a unit and the extension is unramified. Apply the cyclic Hasse norm theorem. This argument proves the announced sufficient norm test as well. Fix d prior to choosing $\ell$. At additional primes supporting d prescribe good reduction and fix sufficiently small parameter balls. This does not alter any Selmer cuts.

Put $d_i$ for the translates of d indexed as the $r_i$. Choose
$$
 U_i^3=d_i(s-r_i),\qquad M=\prod_i U_i,\qquad
 \sigma U_i=\zeta^{e_{\sigma,i}}U_{i+b_\sigma}.
$$
Let $q_\sigma=\sum_i e_{\sigma,i}$, $p_\sigma=\sum_i i e_{\sigma,i}$ in $\mathbf F_3$. Then
$$
 p_{\sigma\tau}=p_\sigma+p_\tau-b_\tau q_\sigma,\qquad
 F_\sigma=b_\sigma R(M)-p_\sigma Q
$$
define the claimed cocycle lift. The relation follows by composition, using $\sigma R(M)=R(M)+q_\sigma Q$. Changing radicals to $\zeta^{u_i}U_i$ changes $p_\sigma$ by $b_\sigma\sum u_i$, which is cancelled by the change of R. Thus at each local H-prime one may take the unique $M\equiv1$ in the local field.

At the finitely many old places the contribution is constant after shrinking the parameter balls. To see this, choose local sections of the smooth family through the finitely many required points over the completions of K. The 3-division data, the $U_i$ and the finite Kummer cocycles continue in small balls by étaleness, including at places over three in characteristic zero. At a good place outside the prescriptions F is unramified, as are the local ternary Kummer images. This remains true for a pole of s because the three radicands have the same order there and both $\sum_i1$ and $\sum_i i$ vanish modulo three. The two end modules and the middle one are unramified there. An unramified difference lifting through $H^1(V)$ then lifts unramified by restriction to inertia. At G-primes y is zero.

At an H-prime, Q specializes to a nonidentity component of the triangle with origin $P_0$, and $R(M)$, for $M\equiv1$, specializes to a smooth point on the identity component since $z_0=1-M$. Hence $R(M)$ spans the 3-torsion in the identity torus. The local ternary Kummer image is precisely the image of this torus line on cohomology. Indeed the split Tate parameter is a cube since Q gives a rational component point of order three in the torsion, and the multiplicative description computes the ternary boundary. Thus $b_\sigma R(M)$ itself is a local ternary boundary, and we can take
$$
                         d_v=-p_\sigma Q .
$$
All radicands are units at the unspecified H-primes, so the class is unramified and pairs trivially with y away from $\ell$. Any previously prescribed ramification of y is covered by the old balls. It remains to compute the difference of these classes at $\ell$.

## Computing the difference without assuming G splits

At a place over $\ell$, let $t_i$ be the H-roots in $\mathbf Q_\ell$. Compare the branches near $t_1,t_2$. The contribution $p_\sigma$ can be computed at $s=t_j$ using only the radicals, since they are units and their classes are locally constant, with $M=1$ there. This evaluation involves no elliptic curve at the singular fibre. Let $W_i$ be the ratio of corresponding $U_i$, so that
$$
 W_i^3=(t_1-r_i)/(t_2-r_i)=x_i,\quad \prod W_i=1,\quad
 L=W_1/W_2,\quad L^3=\frac{(t_1-r_1)(t_2-r_2)}{(t_1-r_2)(t_2-r_1)}.
$$
In the following formulas $L$ denotes only this radical. If $p^\Delta$ is the difference of the two cocycle coefficients, composition gives
$$
 \frac{\sigma L}{L}=\zeta^{p^\Delta_\sigma}
 \begin{cases}
 1& b_\sigma=0,\\
 x_2& b_\sigma=1,\\
 x_1^{-1}& b_\sigma=2 .
 \end{cases}                                                       \tag{5}
$$

Make the polynomials monic and write
$H/p=X^3+AX+B,\ G/p=X^3+AX+C,\ k=-A/3,\ D_0=B-C$.
Write the roots as
$$
 t_i=\zeta^i T+\zeta^{-i}T',\qquad
 r_i=\zeta^i R+\zeta^{-i}R',\qquad TT'=RR'=k .
$$
All four coefficients are nonzero because $A\ne0$. The H-coefficients are local scalars, and $\sigma R=\zeta^{b_\sigma}R$. In this paragraph R is a Fourier coefficient. The identity
$$
       t_i-r_j=(\zeta^i T-\zeta^j R)(1-\zeta^{-i-j}T'/R)
$$
gives, for $f=-T'(T-R)/(R-T')$,
$$
 L^3=\left(\frac{T-R}{R-T'}\right)^3\frac{R^3-T'^3}{T^3-R^3},
 \qquad \frac{\sigma f}{f}=
 \begin{cases}
 1& b_\sigma=0,\\
 x_2& b_\sigma=1,\\
 x_1^{-1}& b_\sigma=2 .
 \end{cases}
$$
For example the ratio at $b_\sigma=1$ is $(T-\zeta R)(R-T')/((T-R)(\zeta R-T'))$, exactly $x_2$. This verifies the correction even at primes where G has no root.

Therefore $p^\Delta$ is the Kummer character of $L^3/f^3$. We have
$$
 \frac{f^3}{L^3}=
 -T'^3\frac{T^3-R^3}{R^3-T'^3}
 =\frac{4A^3+27BC-27(T^3-T'^3)(R^3-R'^3)}{54D_0}
 =:\mathcal J .
$$
The middle equality uses $B=-T^3-T'^3,\ C=-R^3-R'^3$. Changing the sign before 27 in the numerator gives $\mathcal J'$ with $\mathcal J\mathcal J'=k^3$ and
$$
 \mathcal J+\mathcal J'=(4A^3+27BC)/(27D_0),\qquad
 J/p=X^3+AX-(4A^3+27BC)/(27D_0).
$$
In particular $U+k/U$ for $U^3=\mathcal J$ is a J-root. Both radicands lie in $\mathbf Q_\ell$ even if G does not split. Thus $p^\Delta$ is nonzero by irreducibility of J, unramified since all original radicands are units. Its cup with the ramified y is nonzero by local duality on the two-dimensional local cohomology spaces of the trivial end modules at $\ell$.

The identical nonzero difference occurs at **every** place of K over $\ell$ after identifying the completions with $\mathbf Q_\ell$. In detail, the two H-roots are fixed as local numbers by the two rational congruence choices. Under a change of the embedding of K the numbering of the G-roots changes by an affine map $i\mapsto g(\tau)i+j$, $\zeta$ acquires exponent $\chi(\tau)$, and Q gets sign $\delta(\tau)$. The coefficients of $p^\Delta$ can be computed from the $W_i$ alone. Reindexing them multiplies the weighted sum by $g(\tau)$, since the unweighted sum vanishes, and changing $\zeta$ gives the additional sign $\chi(\tau)$. Changing the $W_i$ by cube roots of unity with product one changes no coefficient. The local class $-p^\Delta Q$ is therefore unchanged since $g\chi\delta=1$. The y-class is restricted from $\mathbf Q$. Consequently the sum of the differences is nonzero, as $[K:\mathbf Q]$ is prime to three.

This proves that one of the two specializations fails the necessary lift test, which completes the strengthening. In particular, for nontrivial $\delta,h$ with $\delta\ne h$ and irreducible H, G and J, the extra sign condition $\chi\delta\ne g$ in result.md can be dropped entirely. No Schinzel-free conclusion is asserted here.

## Checks and open direction

[checks.py](checks.py) checks the radical identities, including nonsplit G via finite fields, and checks the translated cocycle formulas. The main remaining sign case in the fixed-field argument is an independent surviving primary class $b_H$ when $h=\delta$. The corresponding device on the primary side can change a pairing involving $b_H$, but there are then two distinguished primary classes, $w,b_H$. Merely making one pairing nonzero would leave a one-dimensional possible Mordell–Weil image without identifying it with w. This is why the dual argument does not by itself resolve that case.
