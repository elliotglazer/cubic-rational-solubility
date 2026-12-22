# A five-cusp test for parity at three

Calculation, 22 December 2026. In the proper four-plus-one case of fano-grid-algebra, this gives a local test for odd parity of the fourfold without assuming a local root number conjecture. It uses the Fano construction of fano-ambient. It is conditional on the indicated good model and the residue tests, and does not assert that every surface has that model.

## 1. The conic bundle and the two curves

Work first in characteristic zero over a field where the cubic surface $X$ has a line $L$. In coordinates $L=\{u=v=0\}$ write the cubic as
$$
  F=x^{\mathsf t}A(u,v)x+2b(u,v)^{\mathsf t}x+c(u,v)
$$
with $x=(x_1,x_2)$ and $A,b,c$ homogeneous of degrees $1,2,3$. Here $A$ is symmetric. Put
$$
    Q=-\det A,\qquad
    D=\det\begin{pmatrix}A&b\\ b^{\mathsf t}&c\end{pmatrix},
    \qquad f=-D/Q .
$$
Assume $D,Q$ have simple disjoint zeroes. In a plane through $L$ parameterized by $[u:v:z]$, the residual conic on $F=t z^3$ has symmetric matrix obtained by replacing $c$ by $c-tz^3$. Its discriminant is $D+tQz^3$. The two components generically separate after adjoining $\sqrt Q$, by intersecting the conic with $L$. Consequently the normalized discriminant and its component cover have function fields
$$
          C:\ z^3=f/t,\qquad
          \widetilde C:\ z^3=f/t,\quad y^2=Q                        \tag{1}
$$
using affine trivializations on the base projective line. In particular the point $[0:0:1]$ in the plane discriminant is handled by normalization, not by assuming smoothness of the quintic.

The triple cover $C$ has seven geometric branch points, hence genus five. The double cover $\pi:\widetilde C\rightarrow C$ is branched at the two poles of $f$, giving genus ten. Equivalently $\widetilde C$ is a triple cover of the conic branched at ten simple zeroes and two double poles.

For our purposes a power-of-two isogeny suffices, and one can prove it directly. The component-line map $\widetilde C\rightarrow S_t$ extends by properness, and is generically one-to-one since a line other than $L$ meeting $L$ determines their plane. Its image is the incidence divisor of $L$ on the Fano surface. Indeed the only extra fibre of the plane projection that needs consideration is the plane $[0:0:1]$, whose residual conic is the double line $L$. Thus there is only one irreducible curve in the incidence divisor. Its multiplicity is one since the self-intersection of the divisor is five; see [Clemens–Griffiths, §10](https://mathweb.ucsd.edu/~eizadi/207A-2016/ClemensGriffiths.pdf#page=46).

Let $\phi:\operatorname{Jac}(\widetilde C)\to J_t$ be induced by these lines. It kills $\pi^*\operatorname{Jac}(C)$ since a complementary pair of lines together with $L$ is a plane section, constant in the Albanese. Over the complex numbers the Fano surface has class $\Theta^3/3!$ in the intermediate Jacobian and $\Theta$ pulls back to twice the incidence class. See [Clemens–Griffiths, Proposition 13.1](https://mathweb.ucsd.edu/~eizadi/207A-2016/ClemensGriffiths.pdf) and [Roulleau, p. 316](https://www.i2m.univ-amu.fr/perso/xavier.roulleau/Site_Pro_English/Publications_files/Fano%20Surfaces%20with%2012%20or%2030%20Elliptic%20Curves.pdf#page=4).

Thus the curve has class $2\Theta^4/4!$ in $J_t$. Integrating products of two degree-one classes against this cycle gives twice their polarization pairing, so $\phi\phi^\dagger=[2]$. These algebraic identities descend by base change (over arbitrary characteristic-zero fields use a finitely generated field of definition). Consequently
$$
     \pi^*+\phi^\dagger:
        \operatorname{Jac}(C)\times J_t\longrightarrow
        \operatorname{Jac}(\widetilde C)
$$
has transpose-composite $[2]$, and is an isogeny by the dimensions. It respects the deck actions. In particular all three-primary component groups split accordingly over any local field of definition. This argument does not require the line to be of first type on the threefold.

## 2. The local hypotheses and the five labels

Let $D_0$ be an unramified extension of $\mathbf Q_3$ over which the local data are defined. Suppose $D,Q$ are integral, of the indicated degrees and with simple disjoint zeroes on the geometric residue projective line. In characteristic three the derivative of $f$ is intrinsic with the usual cubic rescaling on changing trivializations. Assume its five critical points away from the zeroes and poles are simple. In an affine coordinate they are the zeroes of $D'Q-DQ'$, interpreted as a section of degree five since the nominal degree-six coefficient vanishes in characteristic three. Enlarge $D_0$ unramifiedly as necessary to have these points rational over the residue field.

At each such point choose a local coordinate and trivialization over $D_0$. The simple zero of the derivative lifts by Hensel's lemma to a critical point $s_i$; put
$$
            d_i=f(s_i)\in\mathcal O_{D_0}^{\times},
                \qquad i=1,\ldots,5.
$$
We need only $[d_i]$ in $U=\mathcal O_{D_0}^{\times}/\mathcal O_{D_0}^{\times3}$.

Changing a representative lift within that residue class does not change the value modulo nine by criticality. Changing the trivialization multiplies the value by a unit cube. These labels are unchanged under further unramified extension because a unit, divided by its Teichmüller part, is a cube exactly when it is one modulo nine, by the logarithm.

Choose a unit $u_0$ of $D_0$ such that $-1/u_0$ has nonsquare residue, and take
$$
              D_1=D_0(\varpi),\quad \varpi^4=3u_0,\qquad
              K_1=D_1(\mu_3).
$$
Then $K_1/D_1$ is unramified quadratic, since $\sqrt{-3}/\varpi^2=\sqrt{-1/u_0}$. Every unit of $D_0$ is a square in $K_1$. In this section take $t$ to be any unit of $D_0$.

## 3. Components reduce to isolated elliptic cusp calculations

The model of $C$ given by (1) over the projective line is obtained by using $1/z$ at simple poles of $f$. It is finite flat, proper, with geometrically integral special fibre: the function $f/t$ is not a cube in the residue function field because of its simple zeroes. Its special fibre is smooth except at five cusps. For $\widetilde C$ do the same on the double cover base. At a double pole with local parameter $y$ use $w=(1/z)^2/y$ when $(1/z)^3=y^2h$, $h$ a unit. Then $w^3=yh^2$, with the same field of fractions and smooth reduction there. On this model the special fibre is likewise geometrically integral with ten cusps; the critical points above the original five occur in pairs and are rational on the residue field of $K_1$.

Near a lifted critical point on $C$ the equation has the exact form
$$
          z^3=d_i/t+(s-s_i)^2 h_i(s)
$$
with $h_i$ a unit. Its value at $s_i$ is a unit of $D_0$, hence a square over $K_1$. Taking a square root in the completed local ring gives a parameter $Y=(s-s_i)\sqrt{h_i(s)}$. Thus the completed local ring of the model over $\mathcal O_{K_1}$ at the cusp is that of the Weierstrass model
$$
                   E_i:\quad Y^2=z^3-d_i/t                              \tag{2}
$$
at its unique cusp. Both points over it on the component cover have the same completed local ring by étaleness.

Here is why these comparisons suffice for the entire component groups. Resolve the singularities by point blowups, using the same blowups locally as for the elliptic Weierstrass model. Completed local isomorphisms identify the exceptional curves, their incidences, multiplicities and local intersection numbers, equivariantly over the residue field. Equivalently one can make the coordinate changes étale locally at each rational cusp. The original special fibre has one component of multiplicity one on both models; its strict transform still has multiplicity one. The exceptional self-intersections are determined by vanishing of intersection with the whole fibre. By the [Raynaud component group formula, recalled in Lorenzini, §5](https://dinolorenzini.franklinresearch.uga.edu/sites/default/files/inline-files/papers/LorenziniCrelle2000.pdf), the geometric component group of the Jacobian is the cokernel of the intersection matrix with the original row and column removed: in the kernel of weighted degree discard the main coordinate, and the discarded column is a combination of the others since its multiplicity is one.

This is a block direct sum over the cusps, each block the corresponding elliptic block. Taking Frobenius invariants preserves this direct sum since the cusps are individually rational. By the power-of-two comparison in §1 the three-primary component group of $J_t$ over $K_1$ consequently has order
$$
                      \prod_{i=1}^{5} c_{K_1}(E_i)_{(3)} .              \tag{3}
$$
This is an equality of the three-primary parts, and $c$ denotes the order of the residue-rational component group. It follows from ten blocks upstairs and five downstairs. In particular this avoids inferring the component order at residue characteristic three from an auxiliary-adic rational Galois representation.

For (2) there are exactly two possibilities. If $[t]=[d_i]$ choose a unit cube root $r$ of $d_i/t$ and substitute $z=r+\varpi^2 X$, $Y=\varpi^3 Y'$. The reduction becomes
$$
                     Y'^2=X^3+(r^2/u_0)X
$$
which is smooth. If the labels differ, take $r$ lifting the residue cube root. Then $r^3-d_i/t$ has $\varpi$-valuation four. After $z=r+X$, the translated coefficients $a_2,a_4,a_6$ all have valuation four, and $a_1=a_3=0$. In [Tate's algorithm, steps 5 and 8 as cited in Dokchitser–Dokchitser, p. 14](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf#page=14), the cubic test is $T^3$, and the subsequent quadratic is
$$
                 T^2-(r^3-d_i/t)/\varpi^4 .
$$
Its reduction has two distinct roots over the residue field of $K_1$, hence the type is split $\mathrm{IV}^*$ with component number three. Thus
$$
           \operatorname{ord}_3 c_{K_1}(J_t)
                   =5-\#\{i:[d_i]=[t]\}.                               \tag{4}
$$

## 4. Passage through the neighbouring lattices

The factorization $J_t\sim A_t\times E_t$ into the fourfold and elliptic line need not be by a prime-to-three isogeny in the original lattice. The following argument keeps track of that issue. For a map $h$ over $D_1$ put
$$
      d_h=\operatorname{ord}_3\frac{|\operatorname{coker} h(D_1)|}
                                           {|\ker h(D_1)|}.
$$
Use analogous notation over other fields. Local indices add under composition. Given an isogeny $h$ commuting with the deck action, the difference of the $\lambda$ indices of its source and target is congruent modulo two to $d_h+d_{h^\chi}=d_{h,K_1}$, by the commuting square and restriction to the two signs.

For an adjacent pair $J,J'$ the two maps $u:J\to B$, $v:J'\to B$ of fano-neighbor §1 have common symmetric composite $u\hat u=v\hat v:B^\vee\to B$. Its kernel splits as two isotropic lines $P,Q$ over $K_1$ and the maps to $\ker u,\ker v$ are the corresponding projections. Both lines are locally trivial since we may and do enlarge $D_0$ unramifiedly to split the lines on $X$ in the good reduction situation, and all the higher residual lattices are trivial on the sign field. More generally the argument just uses even dimension of $H^1(K_1,P)$ and equality of invariant dimensions of $P,Q$.

In the hyperbolic symmetric Tate space
$$
           H^1(K_1,P)\oplus H^1(K_1,Q)
$$
the local Kummer condition $\mathcal L$ of $u\hat u$ is maximal totally isotropic by local duality for an isogeny and its dual. Its projections are the two local Kummer images for $u,v$.

Writing $\mathcal P=H^1(K_1,P)$, $\mathcal Q=H^1(K_1,Q)$, the bilinear form $(p,q),(p',q')\mapsto\langle p,q'\rangle$ on $\mathcal L$ is alternating with radical $(\mathcal L\cap\mathcal P)\oplus(\mathcal L\cap\mathcal Q)$. The radical assertion follows from maximal isotropy, by testing $(p,0)$ and $(0,q)$ separately. Since
$\dim\mathcal L=2+[K_1:\mathbf Q_3]$ is even, the two intersection dimensions have the same parity. Therefore
$$
                       d_{u,K_1}\equiv d_{v,K_1}\pmod2.
$$
This proves equal parity of the local $\lambda$ indices through every neighbour. The final split lattice is integrally the sum of the two factors at three by fano-grid-algebra §2; a denominator prime to three clears the complementary projectors, so that the comparison there is by an isogeny of degree prime to three.

Since $K_1/D_1$ is unramified quadratic, the differential term in the local $\lambda$ index of an abelian variety of dimension $g$ with this deck action is $g[D_1:\mathbf Q_3]/2$, even for every $g$ here. In fact the two Néron Lie lattices become identified over the unramified extension and the differential squares to $-3$. The remaining parity is $\operatorname{ord}_3 c_{K_1}$ by the two signs on the group of components (equivalently fano-parity-at-three). We conclude that
$$
       d_{\lambda,A_t}\equiv
         5-\#\{i:[d_i]=[t]\} - \operatorname{ord}_3 c_{K_1}(E_t)\pmod2.
                                                                    \tag{5}
$$

## 5. The explicit parity test

Assume the elliptic factor is defined over $D_0$, as holds when the starting completion is unramified. It has the form
$$
                   E_t:\ Y^2=X^3+b t^{2s},\qquad s=\pm1 ,
$$
since the deck automorphism is primitive of order three, and the two possible actions on the usual coordinates are inverses. Write $b=3^m b_0$ with $b_0$ a unit, reducing $m$ modulo six. If $3\mid m$, the factor $3^m$ is a sixth power over $K_1$ (all $D_0$ units are squares there). The same elliptic calculation gives
$$
   \operatorname{ord}_3 c_{K_1}(E_t)=1-\mathbf1_{\{[t]=[b_0]^s\}},
$$
where $-1$ has trivial cube class. If $3\nmid m$, the constant term has $\varpi$-valuation two or four after sixth powers are removed. Its leading unit is a square, giving split $\mathrm{IV}$ or $\mathrm{IV}^*$ respectively, so that $\operatorname{ord}_3 c_{K_1}(E_t)=1$.

Hence a local choice giving odd fourfold parity exists unless **both** of these conditions hold:
1. $3\mid m$;
2. the multiset of five labels $[d_i]$ has odd multiplicity exactly at the single class $[b_0]^s$ and even multiplicity everywhere else.

In particular at least three labels of odd multiplicity suffice without any knowledge of $b$ or $s$. There is no requirement to run over a large unit group: one can try each of the five critical labels, together with one outside the list if needed.

## 6. Global insertion and remaining limitations

Suppose the selected old completion $k_v$ is unramified over $\mathbf Q_3$, the good model above is available after unramified extension, and the parity test succeeds. Put $r=[D_0:k_v]$. Choose a global extension of degree $4(r+j)$ with $j\in\{1,2\}$ making this degree prime to three. Prescribe one local factor $D_1$ at $v$ and $j$ copies of the étale product of the sign and tangent algebras there. At all other old places use $r+j$ copies of that product. Proceed as in fano-grid-algebra §6 for disjointness and ray conditions. All lines are split on $D_1$, so imposing the successful $t$ there costs no initial local Kummer condition. All other old signs split. This makes the fourfold parity odd. The elliptic parity can additionally be toggled by an inert scalar prime with line Frobenius trivial, which changes its local exponent by one in parity but leaves the fourfold unchanged.

The hypotheses are substantive. A bad or highly degenerate model at three, a completion already containing the cube roots of unity, or complete cancellation of the five labels after removing the elliptic term is not addressed by this test. Even a successful parity choice is only one input for the global lifting and stopping arguments.

## 7. A second test retaining ramified sign at three

The same unramified $D_0$ also supplies a different test, distinguishing pairs of equal labels when the corresponding quadratic characters differ. In this test take the working field $D_0$ itself and $K_0=D_0(\mu_3)$, with uniformizer $\lambda$ satisfying $\lambda^2=-3$. Take $D_0$ to split the lines but it need **not** split the five critical points. Write $\mathbf k$ for its residue field.

For each closed critical point $i$ with residue field $\mathbf k_i$ lift it over the corresponding unramified extension and take $r_i$ lifting the residue cube root of $d_i/t$. Define
$$
       \gamma_i(t)= \overline{
          \frac{r_i^3-d_i/t}{-3}\,
                       \frac{2t Q(s_i)}{f''(s_i)}}
                             \quad\in\mathbf k_i .                      \tag{6}
$$
Use the fixed affine trivialization and coordinate used for $s_i$. Put
$$
      B_J(t)=\sum_{i\ \mathrm{closed}}
               \mathbf1_{\{\gamma_i(t)\in\mathbf k_i^{\times2}\}}.
$$
Each orbit enters just **once**, not with its residue degree. As usual zero is not a nonzero square.

For the elliptic term set $B_E(t)=0$ if $3\nmid m$ in §5. If $m=0$ or $3$, put $\beta=b_0$ or $-b_0$, respectively, and use
$$
      B_E(t)=
        \mathbf1_{\{\overline{(r^3+\beta t^{2s})/(-3)}
                         \in\mathbf k^{\times2}\}},\qquad
          r^3\equiv-\beta t^{2s}\pmod3 .
$$

Then the variation formula is
$$
 d_{\lambda,A_t}-d_{\lambda,A_{t'}}
      \equiv B_J(t)+B_J(t')+B_E(t)+B_E(t')\pmod2 .                    \tag{7}
$$
Consequently a nonconstant function $B_J+B_E\bmod2$ on the unit labels suffices to make global fourfold parity odd. Use four local factors $D_0$ at the selected place with one choice $t$ and three $t'$, and add multiples of four via the split sign and tangent algebras as in §6.

Here are details of (7), including why the Lie lattice of the Jacobian contributes no variation.

Over $K_0$ the local model at a cusp has the equation
$$
           hY^2=X^3+3r_i X^2+3r_i^2 X+(r_i^3-d_i/t),
                   \qquad h=f''(s_i)/(2t)
$$
up to an étale coordinate change. If the constant term has valuation two the singularity is resolved by one blowup. Indeed the tangent conic is two lines, and at their intersection in the $X$ chart the divided equation has linear term $-X$, hence is regular. Away from their intersection regularity follows on the smooth locus of the tangent conic. The two exceptional components have self-intersections $-2$ and intersect once: the exceptional Cartier divisor restricted to each has degree $-1$, and the intersection is transverse. This gives the rank-two Cartan matrix up to sign, with cokernel of order three on which exchanging the lines acts by negation. The exchange character is the square class of $(r_i^3-d_i/t)/(-3h)$ in $\mathbf k_i$.

If the label matches, one may take the constant term zero by shifting by an exact root. After the first blowup the three singularities on the exceptional double line are ordinary double points: in the $\lambda$ chart the equation has the form
$$
                    hY'^2=\lambda(X'^3-r_i^2 X'-\lambda r_i X'^2).
$$
The cubic mod $\lambda$ has three distinct roots and the infinity chart is regular at the missing point. Blowing up these ordinary double points gives the $\mathrm I_0^*$ configuration, with component order four, also by the cubic test of Tate's algorithm. In either case the exceptional configuration together with the strict transform gives a tree in the sense that the normalization of the reduced fibre has no loop in its incidence graph of branches (the three components of type $\mathrm{IV}$ meet at one common point). The normalization of the original component is rational geometrically: the characteristic-three inseparable cover has function field contained in a rational function field obtained by adjoining a cube root of a base parameter. Thus the connected special fibre of the Jacobian is unipotent by the Picard description on a regular model.

By the same intersection matrix argument as in §3, over a closed point of degree $e$ the invariant part of the three-primary blocks is computed by the $e$th power of residue Frobenius on a single block. Passing to the anti-invariant part for the double cover introduces exactly the extra exchange character of $Q(s_i)$. This proves
$\operatorname{ord}_3 c_{K_0}(J_t)=B_J(t)$.
The elliptic calculation gives $B_E(t)$ up to a constant independent of $t$: in the two nonzero valuation cases the residual terms for $\mathrm{IV}$ and $\mathrm{IV}^*$ are multiplied by the square $t^{2s}$.

For the Lie assertion use [Bosch–Lütkebohmert–Raynaud, Néron Models, 9.5, Theorem 4](https://www.math.stonybrook.edu/~kamenova/homepage_files/Bosch_Raynaud_Neron_Model_tc.pdf#page=274). On the regular model with a multiplicity-one component the Néron Lie lattice is $H^1(\mathcal X,\mathcal O_{\mathcal X})$. Each of the blowups just used has vanishing first higher direct image of the structure sheaf. Indeed the exceptional Cartier divisor is a plane conic, possibly a double line, with conormal $\mathcal O(1)$; all its nonnegative twists have vanishing $H^1$ by the plane conic sequence. The same follows inductively on infinitesimal neighbourhoods, and the assertion follows by formal functions. The models between steps are normal, being hypersurfaces with only isolated singularities, so the direct images are the structure sheaves. Thus the Lie lattice is obtained on the original model before resolution. That model is defined over $D_0$, so flat base change shows that the ramified sign involution acts trivially on the special Lie space. This applies to both curves and hence to $J_t$ by the isogeny of §1.

The elliptic contribution to the sign of the Lie space is constant in $t$. For $m=0,3$ the model just discussed is minimal, with the same blowup argument. For $3\nmid m$ it is minimal after removing the same fixed sixth power of $\lambda$ for every unit $t$, by the type $\mathrm{IV}$ or $\mathrm{IV}^*$ tests. Hence the Néron differential differs from the original by a power of $\lambda$ independent of $t$, up to a unit. Its reduction sign depends only on that power. All these elliptic models have unipotent connected special fibre.

Finally on pro-three points over $K_0$ use a deep congruence lattice of fixed even depth, stable under the ramified involution. On its finite quotient the index parity of $\lambda$ from positive to negative is the valuation of the whole quotient order. Except for the components that order is constant, since the connected special fibres are unipotent of fixed dimension and the successive congruence dimensions are fixed. On the deep lattice the logarithm computes the index using the differential. In an eigenbasis lifted by the two idempotents the positive and negative integral lattices are obtained by multiplying the opposite basis signs by the uniformizer. Since the full differential squares to $-3$ and the counts of signs are fixed, its positive-to-negative index is constant. This proves that variation of parity for $J_t,E_t$ is variation of their component terms alone. The neighbouring comparison of §4 applies unchanged since $[K_0:\mathbf Q_3]$ is even. This proves (7).
