# A parity place for the proper fourfold via the Prym

Draft, 22 December 2026, for independent checking. This note computes the needed parity, conditional on the proper-order decomposition and the same finiteness input as in the other notes. It avoids an assumption on the singularities of a reduction of the cubic surface at 3. In particular the branch points below may have arbitrarily close collisions.

## 1. Hypotheses and statement

Start over $\mathbf Q$. Let $J_t$ be the five-dimensional Fano Albanese of the cyclic cubic $t z^3=F_X(x)$. Let $\chi$ be the quadratic sign of $\zeta=\zeta_3$, and write $\lambda=\sigma-\sigma^{-1}$ for the skew operator of deck action. Suppose there is an orthogonal decomposition up to isogeny over $\mathbf Q$, compatible with the deck action,
$$
                 J_t\sim W_t\times E_t
$$
of dimensions four and one, obtained on $J_1$ and then twisted. Assume the elliptic eigenvalue on one-forms equals the majority deck eigenvalue on $J_t$, and that the residual image of the elliptic Tate line in $T=J_t[\lambda]$ is isotropic. Assume the cubic surface has no geometric Eckardt point. See §10 for sufficient conditions from the proper-order computations.

Put $\delta=E_t[\lambda]$ as a quadratic character, $U=T\oplus\delta$ and $\Delta=\det U$. Thus $U$ is orthogonal of even rank six; the pairing on $T$ is the intersection pairing in fano-ambient. These residual data are independent of $t$. For a quadratic character $\nu$, use $[\nu(g)]$ equal to zero on positive sign, one on negative sign. Write
$$
 d_D(A)=\operatorname{ord}_3
 \frac{\#(A(D)/\lambda A^\chi(D))}{\#A^\chi[\lambda](D)}
$$
for local fields $D$. This chooses the reverse isogeny to fano-parity-at-three, with the same parity on the sum $J+E$.

We will choose a global extension $k/\mathbf Q$ of degree prime to three, disjoint from any prescribed finite extension, and local scalar twists at a prescribed sufficiently large initial set, such that
$$
          \sum_v \big(d_{k_v}(J_t)+d_{k_v}(E_t)\big)=1\bmod 2.            \tag{1}
$$
At all added good places of scalar ramification the combined parity is zero. Our local choices are partly repetitions of the tangent-direction data, partly at fields where a line on $X$ is defined. The latter admit any $t$. Thus the ray construction in fano-ambient still works under its Brauer assumption. At a line place one can use the actual local line itself.

For the application, global isogeny duality, modulo two, gives (1) as the parity of the sum of the ranks of $J_t$ and $E_t$, hence of $W_t$. Here is the precise convention. For a principally polarized factor $A=J_t,E_t$ the two isogenies between $A$ and $A^\chi$ are dual up to sign and compose to $-3$. The two global Selmer dimensions differ by $\sum_v d_v(A)$ and the global difference of their kernel dimensions, up to reversing both differences. After passage to actual Kummers the sum of dimensions modulo two is unchanged, since the two finite Sha kernels are dual-complementary under the Cassels–Tate pairings: the dimension of the first kernel equals the dimension of the opposite cokernel, and in length the difference of the two kernel dimensions equals the difference of the two full Sha lengths. The latter are even for the three-primary groups by the principal polarizations. This uses finiteness. For global points, the sum of dimensions of the two isogeny quotients equals rank plus the sum of the two kernel dimensions, by composing on the free lattices and counting torsion. This proves the parity assertion. On any two-sign residual Selmer module for $W_t$ with finite Sha and a polarization of degree prime to three the same argument identifies parity modulo actual torsion with rank parity.

## 2. Local cyclic curves at three

Take a finite odd-degree extension $D/\mathbf Q_3$ over which one line of $X$ is rational. We may enlarge $D$ by odd-degree extensions throughout preparation. The conic bundle from this line on the cubic threefold has discriminant
$$
                tY^3=d(X)/q(X)
$$
in suitable coordinates on a projective line. Here $d$ is the binary quintic of singular fibers of that line projection on the surface, and $q$ is the binary quadratic determinant of the two-by-two block of the residual conic. In particular its two roots are distinct: on the line the two quadrics defining the pencil are base point free by smoothness and give a degree-two separable map. The five roots of $d$ are simple by smoothness of the conic bundle surface. No root of $q$ lies among them since concurrency of the residual lines on the center line would be an Eckardt point. The conic formula follows by subtracting $tY^3$ in the last diagonal entry of its three-by-three symmetric matrix. The double cover identifying a component of the singular conic is obtained by adjoining $\sqrt{-q}$, as is seen by intersecting the conic with the center line. The plane discriminant has an ordinary node at the projection center and is smooth elsewhere. We always use the two normalized curves.

The double cover of the base projective line $B$ given by adjoining $\sqrt{-q}$ is itself a smooth conic $B'$. On $B'$ put $h=d/q$ in the preceding trivialization, considered up to a cube of a rational function. The twelve branch exponents of $h$ modulo three are all one. Indeed there are ten preimages of the five roots of $d$ and two fixed poles of order two. Write
$$
                 C_t:\quad Y^3=t^{-1} h(X)
$$
on $B'$; the covering involution $\iota$ fixes $Y$ in the indicated base trivialization. Then $g(C_t)=10$, $g(C_t/\iota)=5$ by Riemann–Hurwitz.

The $\iota$-negative part of $\operatorname{Jac}(C_t)$ is canonically isogenous to $J_t$ by a degree prime to three, equivariantly. Here are details avoiding a smooth-discriminant hypothesis. Sending a component to its line on the cyclic threefold maps $C_t$ birationally to the incidence curve $C_L$ of lines meeting the chosen center line. This irreducible curve has multiplicity one, also forced by the incidence self-intersection five. The sum of the two Albanese values is constant since the three lines form a plane section, using the Abel–Jacobi identification over $\mathbf C$. Thus the resulting map $\psi$ of Jacobians kills the invariant part. Moreover
$$
            \psi\psi^\dagger=2
$$
by the incidence cohomology class $\Theta^4/(2\cdot3!)=2\Theta^4/4!$. Indeed the map composed with its polarized dual is obtained by integrating two one-forms against this class, giving twice the principal alternating form. Here the Albanese image of the Fano surface has minimal class $\Theta^3/3!$ and the restriction of $\Theta$ to it is $2C_L$ (Clemens–Griffiths, see also [Roulleau, p. 316](https://www.i2m.univ-amu.fr/perso/xavier.roulleau/Site_Pro_English/Publications_files/Fano%20Surfaces%20with%2012%20or%2030%20Elliptic%20Curves.pdf#page=4)). Dimensions now give the assertion by applying both identities on the negative part. The map is defined over $D$ by the correspondence. In particular all calculations below with its three-primary quotients are valid over $D$.

The elliptic factor with majority type can similarly be written $tY^3=X^2-b$ for $b\in D^\times$: complete the square in a short Weierstrass equation and use the order-three action with fixed origin. For clarity on signs, over an algebraic closure take $B'$ with $\iota X=-X$, fixed points $0,\infty$. Replacing $Y$ by $XY$ up to scaling turns the right-hand side into $X\prod_{i=1}^5(X^2-a_i^2)$, with the new $Y$ negated by $\iota$. The differentials $X^m dX/Y^2$ for $0\le m\le6$ and $X^m dX/Y$ for $0\le m\le2$ give anti-invariant dimensions four and one respectively. The majority eigenvalue is $\zeta$ for $Y\mapsto\zeta Y$, as on $tY^3=X^2-b$. All curves are twisted by the same cocycle, so the coefficient $t$ is on the same side in the two equations.

Enlarge $D$ by odd degree to kill all 3-parts in the finite Galois data of the marked points and $\mu_3$, i.e. use the fixed field of a 2-Sylow in those data. A line can also be obtained this way since there are 27 lines. Let $H/D$ be the splitting field of these data, a 2-extension, and use coordinates on $B'_H$ and on the elliptic projective line placing all branches at finite points. Denote $a=e(H/D)$. It is a power of two, divisible by two since $D$ has odd absolute degree. In the application $a\le4$ by §10 (the two extra poles only require a quadratic extension). We may compose $D$ and $H$ with a further totally ramified cubic extension. We require that the valuations of all branch differences and constants of the rational functions defining $h$ be divisible by three in $H$, which follows by this extension. We may make the residue field as large as necessary by odd unramified extension. Choose $t$ a uniformizer of the resulting $D$.

## 3. The Kummer coordinates and a local norm calculation

We treat any split curve in our construction with $n$ branch points $x_i$ on a projective line over $H$, all exponents one modulo three ($n=3$ or $12$). After a cube adjustment take $h=c\prod_i(X-x_i)$. Set
$$
       V_n=\{\mathbf u\in\mathbf F_3^n:\sum u_i=0\}/\langle\mathbf1\rangle .
$$
On divisor classes of degree zero the Kummer map for $\lambda$ is evaluation of the $X-x_i$ modulo cubes and a common coordinate. It has values in $V_n\otimes(H^\times/H^{\times3})$. We justify this briefly. The differences of ramification points generate the kernel of $\lambda$ with the single further relation of the constant vector in degree zero modulo three. Indeed each difference is killed by $1-\sigma$, an associate of $\lambda$, and a principal divisor supported on ramification points comes from an eigenfunction of $\sigma$, hence from a power of $Y$ times a function of $X$. This gives exactly the stated relation. Cardinality is $3^{n-2}$ by $g=n-2$ and $\lambda^2=-3$. Pair the ordinary three-Kummer map against these ramification point differences by the Weil pairing, whose evaluation formula uses $(X-x_i)/(X-x_j)$ since its divisor is three times the difference. This detects precisely the $\lambda$-Kummer image: the kernel of the dual restriction on $3$-torsion is the annihilator of $\ker\lambda$, namely $\lambda A[3]$, by skew-adjointness, for $A$ the Jacobian. The quotient of $A[3]$ is canonically identified with its first kernel by multiplication by $\lambda$ up to sign. The coordinate sum vanishes by the equation and degree zero. This also gives the familiar evaluation rule at a branch using the first nonzero coefficient in a local parameter, since the order is divisible by three. It follows equally by taking limits of sufficiently close points. A fractional linear change in $X$ affects the coordinates only by a common factor for degree-zero divisors.

The valuation coordinates of the ramification point differences already span $V_n$: all differences have valuation zero modulo three by the preparation, whereas the local coefficient at $x_i$ for $X-x_i$ has valuation $a$ modulo three. Their number of independent valuation directions is $n-2$.

Let $\kappa$ be the residue field of $H$, and put $B=3e(H/\mathbf Q_3)/2$. For $1\le m<B$, $3\nmid m$, the $m$-th graded part of the unit filtration modulo cubes is $\kappa$ by leading coefficient. Indeed a nontrivial cube leading below $B$ has depth divisible by three. The following argument produces dimensions at these grades.

On any component of the separated marked projective line choose a scaled coordinate $x$ giving distinct residue directions $\xi$ of its incident branches. The components used are the vertices of the finite tree connecting the labeled ends, with valence at least three. Explicitly start by scaling the points into the unit disk with at least two residue classes. Replace each nonsingleton cluster by its rescaled disk using the minimum pairwise valuation within it, and repeat, retaining the direction to the outside. Suppress any valence-two vertices. Equivalently these are coordinates given by triples of marked points sent to $0,1,\infty$. Thus all changes can be formed from branch differences of valuation divisible by three. At the generic point of the component write $h=\rho h_v$ with $\rho$ constant, $v_H(\rho)\equiv0\bmod3$, and $h_v$ of valuation zero. The reduced function $\bar h_v$ has order $a_\xi$ in direction $\xi$ congruent to the number of branch labels in that direction modulo three. This follows by reducing the factors of the product separately, keeping the denominator of the coordinate change. The reduced function is well defined up to a scalar and a cube for our purposes.

Choose $x_0$ lifting an ordinary residue point away from all marked directions, poles, zeros and coordinate infinities. Write $z=x-x_0$. For $j=1,2$ with $m\equiv-ja\bmod3$, choose $b_0\in H^\times$ so that
$$
        T_0=b_0^3(\rho/t)^j
$$
has valuation $m$ and arbitrary prescribed nonzero leading coefficient. This is possible since cubing is bijective on $\kappa$. Impose $z=b_0Y^j$. The three small roots of
$$
                 z^3=T_0 h_v(x_0+z)^j
$$
give a degree-three divisor over $H$ on the curve. Even for $j=2$, $Y$ is recovered from its square and its cube. Multiplicities can be used.

Subtract the degree-three fiber over $x_0$. Its difference coordinates are units in grade at least $m$. To compute them put $f(z)=h_v(x_0+z)^j$. The Weierstrass polynomial in the small disk is
$$
               z^3-T_0(f_0+f_1 z+f_2 z^2)\pmod{T_0^2}
$$
where $f_i=[z^i]f$. This follows by formal Weierstrass preparation over $\mathcal O_H[[T_0]]$, or division by the unit $1-T_0\sum_{i\ge3}f_i z^{i-3}$ to first order in $T_0$. Evaluate the polynomial at the coordinate of each branch minus $x_0$, dividing by the cube of that difference. These differences are units or have negative valuation, and the formula applies at infinity by a limit. Therefore the leading vectors, up to nonzero scalar, pair against $c\in V_n\otimes\kappa$ by
$$
 \left. \partial_x^{[2]}
       \left(\bar h_v(x)^j \sum_{\xi\ne\infty}
                   \frac{c_\xi}{x-\xi}\right)\right|_{x=\bar x_0},
 \qquad           c_\xi=\sum_{i\text{ in direction }\xi}c_i .          \tag{2}
$$
Here $\partial^{[2]}$ denotes the second Hasse derivative, $\partial^2/2$. The rational functions and their evaluations use no logarithm, so there are no small-depth denominator errors. Sufficiently many ordinary residue points detect whether the rational function (2) is identically zero: all degrees are bounded in terms of $n$ using the indicated rescalings. The leading coefficient chosen above allows arbitrary $\kappa$ multiples. Denote the resulting $\kappa$-linear output space, using all vertices, by $P_j$. The same space is obtained at every grade of the indicated type.

## 4. Rank on the entire tree

We prove
$$
                    \dim_\kappa P_j=jn/3-1 .                          \tag{3}
$$
Give each oriented edge (including a marked end) its weight $\nu_\xi$, the number of labels beyond it modulo three. On opposite orientations the weights are opposite. At a vertex they sum to zero. The values $c_\xi$ in (2) are a flow on this same tree: they have the same sign and sum rules, and every such flow occurs uniquely from the leaf values with sum zero. Constants on the leaves give the weight flow.

At a vertex let $\omega$ be the unique rational differential with only simple poles in the incident directions and the given residues. Test (2) is the vanishing of Cartier on $\bar h_v^j\omega$. Indeed in characteristic three Cartier takes a sum $\sum b_i x^i dx$ to $\sum b_{3l+2}^{1/3}x^l dx$, and detects precisely the coefficients of the second Hasse derivative. Equivalently it vanishes on exact differentials, respects cubes in the form $\mathcal C(u^3\omega)=u\mathcal C(\omega)$ and preserves simple poles with cube-root residues. These assertions follow by separating a rational function into its three coefficients over $\kappa(x^3)$, or by Laurent expansion. The weight flow itself gives $\omega=d\log\bar h_v$, so is killed by the test for both $j$.

In a zero-weight direction the order of $\bar h_v$ is divisible by three. The test forces $c_\xi=0$ by the simple pole rule after a local cube adjustment. Now discard those zero residues. At an active vertex, meaning one incident to a nonzero weight, write $a_\xi=\operatorname{ord}_\xi(\bar h_v)$, $b_\xi=\lfloor j a_\xi/3\rfloor$, $r_\xi=j a_\xi-3 b_\xi$, and $r=\sum_\xi r_\xi/3$. Here $r\ge1$. The Cartier output belongs to the space of rational differentials with divisor at least $\sum b_\xi[\xi]$ by direct Laurent expansion. This space has dimension $r-1$.

In fact the whole space occurs. Take infinity outside the directions and remove a cube factor to replace $\bar h_v^j$ by $\prod(x-\xi)^{r_\xi}$. Thus the input differentials have polynomial coefficients of degree at most $3r-2$ vanishing at the $s$ directions with $r_\xi=2$. The $r-1$ coefficients of exponents congruent to two modulo three can be freely prescribed: one can impose the $s$ vanishing conditions independently using only polynomials $P(x)^3+xQ(x)^3$, $\deg P,\deg Q\le r-1$. To see this, a dependence with coefficients $c_i$ on the $s$ points $\alpha_i$ would put both $c_i^{1/3}$ and $\alpha_i^{1/3} c_i^{1/3}$ in the annihilator of ordinary evaluations of degrees less than $r$. If $s>r$ that annihilator consists of $U(\alpha_i)/L'(\alpha_i)$ with $L=\prod(x-\alpha_i)$ and $\deg U\le s-r-1$, by Lagrange interpolation and dimension. The two resulting polynomials $U,V$ satisfy $x U^3-V^3=0$ on all $s$ points. Its degree is at most $3s-3r-2<s$ since $2s\le3r$. Therefore it vanishes identically, forcing both polynomials to vanish. For $s\le r$ the ordinary evaluations already have full rank.

Write $V_0,V_1$ for the inactive and active vertices and $E_0,E_1$ for the zero- and nonzero-weight **internal** edges. Killing the zero-edge flows costs $|E_0|-|V_0|$ independent conditions. Indeed the only constraints on these edges are divergence zero at the inactive vertices. The constraints are independent since every inactive component attaches to an active vertex. They suffice since each component of the remaining active forest has a marked end, by valence at least two in nonzero directions, allowing arbitrary imposed divergence at its vertices.

The remaining active-vertex tests impose their full separate ranks $r_v-1$. Indeed local flows realizing arbitrary outputs can be adjusted successively along the forest to agree on each nonzero edge, using multiples of the weight flow, which lies in the local kernel and is nonzero on this edge. Hence the total rank is
$$
 |E_0|-|V_0|+\sum_{v\in V_1}(r_v-1)
       =|E_0|-|V_0|+jn/3+|E_1|-|V_1|=jn/3-1,
$$
using complementary residues on the two ends of every nonzero internal edge. This proves (3).

The spaces $P_1$ and $P_2$ are orthogonal complements under the dot product on $V_n$. For distinct vertices, each evaluation vector is constant outside its own side of the path between them; subtract those constants to get disjoint supports. At the same vertex, writing $h$ for $\bar h_v$ and $H=h'/h$, the dot product is the mixed second Hasse derivative in $x,y$ of
$$
 h(x)h(y)^2\frac{H(x)-H(y)}{y-x}
       =(\partial_x+\partial_y)\frac{h(x)h(y)^2}{y-x},
$$
since the multiplicity of each direction is its weight and $2=-1$. This derivative vanishes in characteristic three. Dimensions add up to $n-2$, as needed.

## 5. The Prym multiplicities

The space $P_j$ is stable under $\iota$. We compute the integer trace (positive dimension minus negative dimension) on this space for $n=12$. Equivalently compute it on the space of flow constraints in §4, by duality; the Cartier semilinearity does not affect signs.

The fixed vertices form the path between the two fixed marked ends. In detail, join those ends and use a coordinate with them at zero and infinity, so $\iota$ acts as $x\mapsto-x$. Every vertex along that path has this action also after rescaling and reduction, with every off-path direction paired. There can be no other fixed vertex or inverted edge. For an active fixed vertex choose the representative of $h$ upstairs with orders $-2,-8$ at the fixed ends, as in §2 before multiplying $Y$ by $X$. Its reduction after a constant scaling is even in the path coordinate. Thus the orders $a_0,a_\infty$ are even, and the remaining orders come in equal pairs. The trace on the local Cartier output space of §4 is
$$
          -\frac{(-1)^{b_0}+(-1)^{b_\infty}}2.                     \tag{4}
$$
Indeed after taking out the even rational function contributed by all paired points, a basis has the alternating signs of $x^l dx$ for $r-1$ consecutive integers $l$ starting at $b_0$. Here $r\equiv b_0+b_\infty\bmod2$. The use of this even representative is legitimate: changes by cubes only change the Cartier model by the corresponding invertible multiplication, and the flow kernel is identical.

Each fixed zero edge contributes one to the trace on the zero-edge constraints, and each fixed inactive vertex contributes minus one by the divergence equations. The latter is exactly (4) also at inactive fixed vertices, where $b_0,b_\infty$ are even.

Along an internal path edge the two orders $a$ are opposite, by counting the zeros and poles in the two complementary directions. Thus the two half-contributions in (4) cancel for nonzero weight, and sum to minus one for zero weight, cancelling its edge term. Only the two marked ends remain. Each has $a=-2$ modulo six, giving total trace $+1$ for $j=1$ and $-1$ for $j=2$. Since the total dimensions were three and seven,
$$
               \dim P_1^-=1,\qquad \dim P_2^-=4                     \tag{5}
$$
for the $\iota$-negative parts. They are orthogonal complements on $V_{12}^-$.

## 6. Saturation, descent and local parity at three

The valuation piece and the lower bounds already found exhaust the Kummer image over $H$. There are $e(H/\mathbf Q_3)/2$ grades $m$ of each type $j$ in $1\le m<B$, and the two ranks in (3) sum to $g=n-2$. Thus our total dimension is at least $g(1+[H:\mathbf Q_3]/2)$. This is the exact dimension by the index of $\lambda$ on the compact local point group: the first kernel has rank $g$ and the differential satisfies $\lambda^2=-3$. Hence there are no other contributions and all the displayed grades are exact. Passing to the Prym part gives (5) and valuation module $T$. For the elliptic factor we obtain dimensions zero and one by (3) and valuation module $\delta$. Kummer coordinates for the valuation piece carry the ramification-point permutation representation on $V_n$, identical with the first kernel, by the previously computed valuation isomorphism.

Let $\tau$ generate the cyclic tame inertia on $H/D$, with fundamental character $\omega$ on a uniformizer, of order $a=2$ or $4$. The $\tau$-module before multiplying by the unit-filtration scalar at a grade is $P=P_1^-$ in type one, and has the character of $U-P^\vee$ in type two. We have combined the two factors $J,E$ and used §4 orthogonality. These are statements over $\kappa$.

Indeed every grade is stable by Galois equivariance of Kummer evaluation, and the grade action on the branch coordinate space is permutation times $\omega^m$ on inertia. Frobenius acts semilinearly. Taking invariants is exact since $[H:D]$ is prime to three, and gives precisely the Kummer image over $D$ by restriction and norm. A grade $m$ therefore contributes the $\omega^{-m}$ multiplicity multiplied by the residue degree of $D$, by ordinary Galois descent on the inertia-fixed vector space. This residue degree is odd.

Write $e(D/\mathbf Q_3)=2b+1$. For an eigencharacter $\omega^s$ let $M_j(s)$ count grades with
$$
 1\le m<3a(2b+1)/2,\qquad m\equiv-ja\pmod3,\qquad m\equiv-s\pmod a .
$$
Each count is $b$ plus the entry below, by deleting $b$ periods of length $3a$.

| $a$ | $s$ | $M_1-b$ | $M_2-b$ |
|---|---|---|---|
| 2 | 0 | 0 | 1 |
| 2 | 1 | 1 | 0 |
| 4 | 0 | 0 | 1 |
| 4 | 1 | 0 | 0 |
| 4 | 2 | 1 | 0 |
| 4 | 3 | 1 | 1 |

In particular $M_1(s)-M_2(-s)$ is odd for every $s$. Write $h_+,h_-$ for the dimensions of the inertia $+1,-1$ spaces of $U$, and $h_i$ for the number of pairs of primitive fourth-root eigenvalues. Orthogonality ensures these pairs. The total contribution of the unit grades modulo two is
$$
                           h_+ + h_i +1.
$$
Indeed use type two on all six dimensions, subtract $P^\vee$, and add $P$ in type one.

Let $\phi$ be a Frobenius lift chosen with $\chi(\phi)=+1$. The valuation and first-kernel contributions modulo two are
$$
 \dim U^{G_D}+\dim (U\chi)^{G_D}
       =\dim (U^{\tau^2=1})^{\phi=1}.
$$
Here the notation $U^{\tau^2=1}$ denotes the $\tau^2$-fixed subspace. Since the residue cardinality is $-1\bmod4$, $\phi$ exchanges the two primitive fourth-root eigenspaces. On their sum it has determinant $(-1)^{h_i}$ by orthogonality. On the complementary even-dimensional space the parity of its fixed dimension is the bit of its determinant, since the action has order prime to three and other eigenvalues pair by inversion. Thus the valuation and first-kernel parity is $[\Delta(\phi)]+h_i$. Also $h_+\equiv h_-\equiv[\Delta(\tau)]$. We have proved
$$
        d_D(J_t)+d_D(E_t)
              \equiv 1+[\Delta(\operatorname{rec}_D(-3))]\pmod2 .      \tag{6}
$$
In fact the bit on the right is $[\Delta(\phi)]+[\Delta(\tau)]$: on the unramified quadratic character both sides equal one since $e(D/\mathbf Q_3)$ is odd. On $\chi$, the bit on the left is the Hilbert symbol $(-3,-3)_D=(-3,-1)_D=-1$, and $\chi(\tau)=-1,\chi(\phi)=1$. These characters generate the quadratic characters of $D$. For a quadratic character restricted from $\mathbf Q_3$ the symbol is unchanged by odd degree.

## 7. Other places

For any initial finite place $q\ne3$ inert on $\chi$ use an odd-degree local field $D/\mathbf Q_q$ cutting the finite image on lines and $\chi$ to a 2-Sylow, so that $\chi$ remains unramified nontrivial and there is a rational line. Enlarge by odd degree as necessary so that a chosen tame inertia lift acts on the original three-adic Tate module of $J_1$ and $E_1$ through precision $\lambda^2$ by a 2-element. This is done by taking a 2-Sylow in the combined finite data in the first place. As all original 3-parts have now disappeared through that precision, twisting by a uniformizer forces the entire local three-primary torsion over $D(\mu_3)$ into the first kernel. In detail, choose a tame inertia element with nonzero uniformizer Kummer reading and raise it to a power of two acting trivially on both original second kernels. It still has nonzero reading. The nonidentity scalar deck action on the twisted second kernel fixes only the first kernel, which proves the assertion by multiplying any higher torsion down. The same argument applies to $E_t$ even though it was separated only up to isogeny.

Local pro-three completions away from three count just these finite groups, so the local combined parity is
$$
     \dim U^{G_D}+\dim(U\chi)^{G_D}
          \equiv\dim U^{I_D}\pmod2 ,                                \tag{7}
$$
where $I_D$ is inertia. Indeed $U^{I_D}$ is orthogonal since inertia acts through a 2-group, and on it one adds the dimensions of the two Frobenius eigenspaces of signs $+,-$. If $q$ is odd, inertia acts through a cyclic group. Then (7) is the bit of the determinant at its generator, because the rank is even and all other eigenvalues pair off. This bit equals $[\Delta(\operatorname{rec}_D(-3))]$: the unit $-3$ has nonsquare residue exactly in the inert case. At any local field split on $\chi$ and away from three the combined parity is zero, as is the bit.

At a real place the isogeny maps onto the other real group since any cokernel is both of exponent three and a quotient of the component group, of 2-power order. The kernel dimension is the negative eigenspace dimension on $U$, giving exactly the bit of $\Delta$ at complex conjugation, i.e. $[\Delta(\operatorname{rec}_{\mathbf R}(-3))]$. Complex places contribute zero. At a split 3-adic place the combined local index has parity $3[D:\mathbf Q_3]=0\bmod2$ by the differential determinant and the even absolute degree.

Outside the initial places, unramified twists have index zero by good reduction. At a freshly ramified prime it is enough that the direction scalar be nontrivial on tame inertia, which now acts trivially before twisting. With $\chi$ nonsplit we count the plus and minus eigenspace dimensions of the unramified orthogonal action on $U$. Their sum is even also for nonsemisimple Frobenius. Indeed on the generalized eigenspaces for either sign, both nondegenerate, the difference between generalized and actual eigenspace dimensions is even: the Cayley transform after multiplying by that sign is skew for the symmetric form and hence has even rank. The other generalized eigenspaces occur in inverse pairs. This proves the promised independence of fresh support.

## 8. Dyadic places

At $q=2$ the wild inertia action in (7) need not be cyclic. Either we arrange an odd contribution at this place alone by an extension of degree divisible by four, or (7) is equal to $[\Delta(\operatorname{rec}_D(-3))]$ for our odd-degree $D$.

Let $G$ be the joint image on $U$ and $\chi$ over $D$, $I$ its inertia. It is a subgroup of a product of an elementary abelian 2-group and the dihedral group of order eight, by §10. The quotient $G/I$ is cyclic of even order, with $\chi$ on any generator negative. Fix a lift $\phi$ of such a generator.

First, if $\dim U^I$ is odd we can retain this contribution over a degree divisible by four. Enlarge $D$ by a totally ramified quartic with no quadratic subfield. For instance $X^4+\pi X+\pi$ for a uniformizer $\pi$ is Eisenstein and its cubic resolvent $X^3-4\pi X-\pi^2$ is irreducible by the single Newton slope $-2/3$. A quadratic subfield would supply an invariant partition into two pairs and hence a rational resolvent root. Even after unramified base change the same argument applies. Consequently the inertia image in any fixed 2-extension is unchanged: after maximal unramified base change the quartic still intersects that extension trivially, since any nontrivial subfield of a Galois 2-extension contains a quadratic field. The second-kernel argument of §7 still applies using a uniformizer of the enlarged field.

The same odd switch works if there exists $x\in I$ with $\Delta(x)=-1$ such that $\langle x\rangle$ is normalized by some lift of the Frobenius coset. In that case first pass to a totally ramified extension whose inertia image is $\langle x\rangle$ and whose residue degree is one. To see this take a lift of actual arithmetic Frobenius with the stated image and generate a subgroup of the absolute local group by this lift and the inverse image of $\langle x\rangle$ in absolute inertia. The latter subgroup is normalized, and the procyclic closure of the lift maps isomorphically onto the unramified quotient. Thus the indicated subgroup is open with exactly the asserted inertia and residue. Formula (7) now gives odd parity by cyclicity. Follow with the quartic construction.

In all other cases we claim $\Delta(\operatorname{rec}_D(-3))=+1$. This holds for unramified $\Delta$. Otherwise choose $x\in I$ with negative determinant. If $G$ were abelian we would already be done by the cyclic switch. Write $z$ for the central commutator involution in the dihedral factor. Conjugates in $G$ of any element $x$ belong to $\{x,xz\}$. 

Failure of the cyclic switch forces $x$ to have order two (all order-four elements square to $z$), to commute with $I$ (otherwise a change of Frobenius lift would centralize $x$), and to satisfy $\phi x\phi^{-1}=xz$. Thus its dihedral projection is a reflection and $I$ is elementary abelian, being contained in its centralizer. In particular $\phi^2$ centralizes $I$. Write $\phi y\phi^{-1}=yz^{l(y)}$ on $I$, so $l$ is a nonzero linear form. The kernel of $l$ consists of elements fixed by $\phi$ and has positive determinant by failure of the switch. Thus $\Delta|_I=(-1)^l$.

Choose a quadratic character $\alpha$ of $I$ nontrivial on $z\in I$. Then $\Delta|_I=\alpha\alpha^\phi$. Over the unramified quadratic field $D'/D$, the pullback of $\alpha$ to inertia extends to a quadratic character by assigning value one to a chosen Frobenius above $\phi^2$, since that action preserves $\alpha$. Its corestriction to $D$ agrees with $\Delta$ on inertia. By quadratic Kummer theory, $\Delta$ is therefore represented by a norm from $D'$ up to an unramified squareclass. Its valuation is even. Since $-3$ represents the unramified quadratic field at this dyadic place, the claimed bit is zero by the Hilbert symbol. This proves the dichotomy.

## 9. Assembly of the field

Fix an initial finite set over $\mathbf Q$ containing the usual bad places, the primes 2 and 3, and the archimedean place. We can include every further fixed field and comparison datum needed in the initial preparation. At any initial place $v$ our filler algebra of degree four is
$$
       R_v\otimes_{\mathbf Q_v}\mathbf Q_v[\mu_3],
$$
where $R_v$ is the quadratic étale algebra of tangent directions from the selected Brauer-orthogonal local point, and the second factor denotes the quadratic étale cyclotomic algebra. Use the prescribed directions on those factors. Each completion has split sign and zero combined parity. For every ray character annihilating the line-fixing primes, each filler contributes twice the local invariant in fano-ambient §4.

If §8 supplies an odd switch at two, use three copies of this local factor there. Otherwise choose one odd-degree special field at each initial place as in §§2, 7 and 8, using $\mathbf R$ at infinity. At split-sign finite places take any odd-degree extension giving a rational line, possible by the 27 lines. In the latter construction repeat each odd-degree factor three or nine times so that its combined dimension is one modulo four. At any special field we have a line on $X$, use the indicated uniformizer twist where required, and the ray characters vanish. If desired, repeat all these multiplicities by a fixed arbitrarily large power of nine to annihilate bounded higher primary local constants as well.

Fill at every initial place to a common large degree $N$ prime to three by the degree-four fillers, using $N\equiv0\bmod4$ in the sole-dyadic-switch construction and $N\equiv1\bmod4$ in the other construction. The number of fillers is constant modulo three across all places, by the multiplicity choice. The ray character sums therefore vanish by Brauer orthogonality and fano-ambient §§4–5. The same repetition argument works with powers of three in the modulus if needed.

Realize these local products over a global number field by weak approximation and Krasner's lemma. Require a field at another place, and for disjointness impose complete splitting at auxiliary primes whose Frobenius classes exhaust the conjugacy classes of any given finite Galois extension. A nontrivial common subextension would force all of those classes to act trivially on every coset of a proper subgroup, which is impossible. Prescribing the twist by the ray construction therefore leaves the original finite Galois and character data unchanged and gives the prescribed initial Kummer conditions. In the sole-switch case the combined parity is one by construction. In the second case the sum of the special contributions is
$$
             1+\sum_v [\Delta(\operatorname{rec}_{\mathbf Q_v}(-3))]=1
                \pmod2
$$
by reciprocity, since the omitted places are unramified for $\Delta$ and do not divide three. This proves (1). Splitting further disjoint places, prescribing line-fixing twists there, and adding good support does not change it.

## 10. Structural hypotheses from the proper-order analysis

Here are sufficient hypotheses, phrased to make clear where the parity computation attaches. On a finite-index sign-field group suppose the rational deck-linear representation has the proper decomposition of fano-grid-algebra (also allowing $n=0$ there). Thus $W$ is irreducible of dimension four over $\mathbf Q_3(\mu_3)$ and the other line gives an elliptic factor. Suppose on an open subgroup normal over $\mathbf Q$ fixing all lines and $\mu_3$, the integral algebra of the first neighbor contains a projector of rank three acting with its full matrix algebra on its image. This is the middle-block assertion, obtained from the first digits on the line field by lifting as in fano-grid-algebra §1. It suffices to have it on the actual line and sign field, which is itself normal over $\mathbf Q$.

All the absolute Galois conjugates of the elliptic Tate line are invariant lines of the normal subgroup. Each is killed by the rank-three projector, since the full matrix algebra on its image has no invariant line. Their span therefore has dimension at most two. This span is stable under the group with the proper decomposition, and its projection to the irreducible fourfold must vanish. Hence the line is unique and descends to $\mathbf Q$, and so does its polarized projector (the Tate realization on rational endomorphisms is faithful). The elliptic factor and polarized complement can be taken over $\mathbf Q$. In particular the residual isotropic line is stable under the full original Galois group; in fano-grid-algebra §2 it is precisely the original $z$ direction after clearing the denominator of the primitive vector.

The elliptic factor has the majority type. Otherwise the fourfold has just one tangent type for the deck action. Over the complex numbers its period lattice is a full lattice over the Eisenstein integers, free of rank four since this ring is a PID, giving a product of four copies of the same CM elliptic curve with the same orientation. All deck-linear endomorphisms are then defined over some finite extension, so on an open subgroup the deck-linear Galois action on the fourfold is scalar. Restrict to the above normal subgroup. Its action on the saturated sublattice in the original Tate lattice is congruent to the identity modulo $\lambda$ because the lines split. Its projective image is finite by the scalar assertion and abelian: commutators lie in $1+\lambda^2 M_4(\mathcal O)$, torsion-free even modulo scalars by the convergent 3-adic logarithm. Such a scalar commutator is trivial since its determinant is one and the pro-three scalars contain no nontrivial fourth root of unity. The abelian action is incompatible with the full middle matrix algebra.

An Eckardt point would give a deck-stable elliptic curve on the Fano surface, by taking the lines through it on the tangent cone in the cyclic threefold. The point and cone are defined over the line field. Its elliptic Tate line is invariant under the normal subgroup, so agrees with the unique line by the preceding span argument. But this elliptic curve has polarization degree two as in fano-hesse-lattice §3, so its reduction modulo $\lambda$ is nondegenerate, a contradiction.

Finally a 2-subgroup of the orthogonal stabilizer of the isotropic line embeds into $\mathbf F_3^\times\times O_3(\mathbf F_3)$, by passing to the flag quotients, since the kernel is unipotent. The latter orthogonal group is the signed permutation group after a scalar change of the form: in the standard form the only norm-one vectors lie on the coordinate axes. Its order is 48 and its Sylow 2-subgroup is the product of the dihedral group of order eight and an involution. Additional signs $\chi,\delta$ do not affect the conclusions needed in §8. At three we can use a tame extension of inertia order at most four: the ten points of the Prym above roots of $d$ correspond exactly to the ten components, i.e. the ten other lines meeting the chosen one. Their permutation action is seen faithfully on the anti-space of five branch pairs. The two fixed poles add at most a quadratic extension, as do the two other sign characters and the elliptic branch points. The conic becomes rational already over the splitting field because it contains these points. Thus the branch splitting field used in §2 after replacing the base by the indicated odd extension has 2-group tame inertia of exponent at most four, as required.

This proves the stated parity construction under the displayed structural hypotheses. It does not assert the separate packet or stopping statements.
