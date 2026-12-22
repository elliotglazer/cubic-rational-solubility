# Scalable scalar polarization and a degree-independent local exponent

Research note, 21 December 2026. This supplies the choice of linear systems needed in [vertex-sieve.md](vertex-sieve.md) and the bounded old local defect hypothesis. The geometric inputs are [vertex-slice.md](vertex-slice.md), [vertex-theta.md](vertex-theta.md), [vertex-bridge.md](vertex-bridge.md) §1 and, when present, the transverse noncyclic Eckardt models of [vertex-trihedral.md](vertex-trihedral.md) §§1–4. This does not cover the cyclic construction using a trace surface.

## 1. Statement

Write $Y=A^\sharp$ for the smooth surface with the $3^6$ disjoint labelled branch curves $R_{i,v}$. Over the geometric base the finite maps are
$$
 Z\longrightarrow Y\longrightarrow B'\longrightarrow S ,
$$
where the first two arrows have degrees $3$ and $3^6$ and the last arrow is generically of degree six, with exceptional curves as described below. The different arithmetic cubic twists of $Z$ are understood. Write $A$ for the principally polarized sixfold called $B_*$ in the theta note. The line evaluation map $\Psi:Z\to A$ can have a translated target over the ground field. Its homomorphisms on Jacobians are unambiguous. Use
$$
 M=H_X^\perp,\quad b=-\text{intersection},\quad
 \Lambda=M^\vee,\quad \mathcal O=\mathbf Z[\zeta_3],\quad
 J=\Lambda_{\mathcal O}+\lambda^{-1}M_{\mathcal O},\quad
 h=3b,\quad \lambda=\zeta_3-\zeta_3^2
$$
with the Hermitian extension of $b$. Thus geometrically $A=\operatorname{Hom}_{\mathcal O}(J,E)$ and $h$ is the pairing on the homomorphisms $A\to E$ for its principal polarization.

There exists an ample class $\mathcal H$ on $Y$ defined over the ground field, invariant under geometric label translations, with the following properties. Use the **complete** marked linear system of $a\mathcal H$ through the marked point, equivalently subtract the marked exceptional curve once on blowing up. The integer $a$ can run through all sufficiently large multiples of six. For a smooth transverse slice $D$, set $C=Z\times_Y D$, $P=\ker(\operatorname{Nm}:J_C\to J_D)$, $Q=P^\vee$, $j:P\to Q$ the restricted principal polarization. Put $r_P=\Psi_*|_P$, $r_Q:Q\to A$ the factor of $\Psi_*:J_C\to A$ through $Q$, and $I=r_Q^\vee:A\to P$ using the principal identification of $A$.

* The restriction polarization is exactly $r_PI=[N]$, with $N=aN_0>0$ and $N_0$ independent of $a$. In the class below $N_0=8748(m-5)$, for a fixed sufficiently large $m$ independent of $a$. This works for small arithmetic Weyl images as well.
* At any fixed finite collection of old places, there is a bound $3^c$ independent of $a$ killing both
$$
 G^P=\ker[H^1(A)\to H^1(P)]_{(3)},\qquad
 G^Q=\ker[H^1(A)\to H^1(Q)]_{(3)}
$$
for the maps $I,jI$, on nonempty open sets of local marked slices for each sufficiently large $a$. The bound works for both quadratic grades and all local cubic twists simultaneously. Only at places over three are conditions on the slice needed for this bound.

In particular one can specify any required lower bound for $v_3(N)$ **after** finding $c$. No prescribed equality of the local subgroups up to $3^c$ is claimed. The actual old groups can then be fixed by shrinking local open sets, when needed.

## 2. Calculating the restriction form by intersection

Write $H$ for the pullback of the plane hyperplane class on the Aronhold quartic $S$. Use $E_{\rm exc}$ for the reduced sum of exceptional curves on $B'$ of the blowups at ordinary tacnodes and at hexagon corners. Write $S_{\rm side}$ for the reduced sum of strict transforms of old hexagon sides and $U_0$ for the reduced exceptional locus above any unrelated ordinary nodes of $S$ whose section is smooth. Empty sums are zero. Define $\mathcal H$ by pulling back to $Y$ the class
$$
 L_m=mH-5E_{\rm exc}-2S_{\rm side}-U_0
 \qquad\text{on }B'.
$$
All these divisors are invariant under the change of ordering in the binary twist, so their pullbacks descend as actual line bundles. The degrees of $L_m$ on a contracted ordinary tacnode exceptional, a corner exceptional, an old side and an unrelated nodal exceptional are $5,1,2,2$, respectively. Indeed each corner exceptional has square $-1$ and meets two sides, each strict side has square $-6$ and meets two corner exceptionals, and the unrelated exceptional curves have square $-2$. The positivity on the contracted curves gives relative ampleness over $S$ by the criterion on fibres. Adding $mH$ with $m$ sufficiently large gives ampleness, and so does finite pullback. A further fixed multiple may be taken to obtain very ampleness.

The factorization defining $r_Q$ follows since the sum on the three sheets of the deck map is constant under $\Psi$, whose linear part for a deck generator is a primitive CM scalar. The cyclic cover is ramified, so the norm kernel is connected. For example pullback on $J_D$ has zero kernel since a nontrivial kernel element would give an étale cyclic triple cover through which $C\to D$ factors. By adjunction $\Psi^*$ on Picard varieties, using the principal identifications, takes values in $P$ and is $I$ there.

For $r\in J$ let $\phi_r:Z\to E$ be the corresponding evaluation. Define the form $G_L$ by the composition
$$
 (\phi_r|_C)_*(\phi_s|_C)^*:E\to E
$$
when $C$ is the inverse image of a smooth member of a class $L$ on $Y$. Its value at $(r,r)$ is
$$
 \deg(\phi_r|_C)=[C]\cdot\phi_r^*[0].
$$
The formula on the right and polarization by $r+s,r+\zeta_3s$ extend this pairing additively in $L$ to all divisor classes. A reducible cycle contributes the sum of the component pairings with their multiplicities. The equality $G_L=Nh$ is equivalent to $r_PI=[N]$ by the defining polarization of $A$, or by computing the compositions in an $\mathcal O$-basis of $J$. Since $M$ spans $J$ over $\mathbf Q(\zeta_3)$ it suffices to calculate all pairings of members of $M$, including the imaginary parts. Subtracting the marked exceptional curve does not change the form, since the ambient maps are constant on its preimages.

## 3. The hyperplane term

Take a general hyperplane section $D_0$ of $S$ over $\mathbf C$. It avoids the finite exceptional images and meets the boundary transversely in ordinary cuspidal sections only. The incidence surface $W_0$ of plane cubics over $D_0$ is smooth with integral fibres. At the cusp this follows from the local normal form $x^3+y^2z+qz^3$ with $q$ a simple parameter. The evaluation $W_0\to X$ is generically of degree four, since planes through a general point of $X$ cut $D_0$ in four points. Its pullback of $r\in M$ has fibre degree zero and square $-4b(r,r)$.

The inverse image $C_H$ of $D_0$ on $Z$ has total degree $6\cdot 3^7$ over $D_0$. On each component the plane cubic becomes constant over the generic point by the common Fermat identification. Take a common smooth resolution of the base-changed surface and $E\times C_H$, component by component. The pullback of $r$ there is orthogonal to all vertical curves by projection to $W_0$, since every fibre on $W_0$ is integral. On the product side the divisor
$$
 \operatorname{graph}(\phi_r|_{C_H})-\{0\}\times C_H
$$
likewise has fibre degree zero and its pullback is orthogonal to all vertical curves. The two restrictions on the generic fibre are linearly equivalent by the definition of $\phi_r$. Thus the difference on the resolution is linearly equivalent to a vertical divisor, and the two squares coincide. Both graph and zero section have square zero, with the cross intersection the degree of the map. This also holds with zero degree for a constant map. Consequently
$$
 2G_H(r,r)=4(6\cdot3^7)b(r,r),\qquad
 G_H(r,r)=8748h(r,r).
$$

The imaginary part needs a separate argument. In this calculation the factor $3^5$ from the elementary cover can be removed at the start since the maps for $r\in M$ already exist on the ordered simultaneous Fermat identification cover of degree $6\cdot9$. That cover takes all orderings of the three vertices and both cube-root choices of ratios, meaning three choices for each of the two roots. **Sum over all its sheets.** For complex smooth cubic surfaces with a general plane-parameter hyperplane giving only the transverse cusps above, this summed Hermitian pairing on $M$ is locally constant with respect to the marking of the lines. To see this directly, at an ordinary boundary point the vertices have the coordinates $[1:0:0],[0:\pm\sqrt{3q}:1]$ with values $1,4q,4q$. The simultaneous normalized cover in a neighborhood is locally given by extracting $q^{1/6}$, times the distinct choices of units. Hence the normalized curves are a smooth proper family near every such pair of parameters. On the complement of the boundary the evaluations vary algebraically. Their maps on first homology of the compact curves are locally constant, since the homology is generated by loops avoiding the boundary and these loops can be transported in that open family. The extended evaluation maps therefore have locally constant compositions on Jacobians. This argument uses no claim about extending a marked Kummer cover through a change in the number of Eckardts.

The resulting form is invariant under the full geometric Weyl group, independently of the arithmetic group of $X$. For the marking argument one may use the connected parameter space of six ordered general points in the plane, the choice of a projective frame of the anticanonical system and the choice of the general hyperplane used for $D_0$. The good pairs above form a nonempty Zariski open, hence connected. Each marking by an ordered exceptional six occurs by blowing down those six skew lines. In particular the permutations of the exceptional labels and the Cremona reflection based at the first three points give the same form. These generate $W(E_6)$. An invariant pairing on the root representation is a scalar multiple of $b$: an endomorphism commuting with each simple reflection preserves its root line, and the scalars of adjacent root lines agree. Hermitian symmetry forces the scalar real. This proves the full identity
$$
 G_H=8748h.
$$

## 4. The exceptional terms, including the Eckardt correction

All classes here are pulled back from $B'$ to $Y$ and then the cycles to $Z$ for the intersection calculation. An unrelated nodal exceptional has only rational curves over it, by absence of ramification there. Over each strict hexagon side the only generic inertia is one cyclic group of order three, and after blowing up the corners it meets no other branch curve. Thus the reduced inverse images are étale over the side, hence rational. All contributions from these curves vanish.

An ordinary tacnode above a section with line component $L$ contributes $3^5$ elliptic curves on $Z$. On each of them [vertex-bridge.md](vertex-bridge.md) §1 gives a common identification with $E$ under which $\phi_r$ for $r\in M$ has multiplier $-3(r\cdot L)$. Its contribution on $r,s$ is therefore
$$
 3^5\cdot9(r\cdot L)(s\cdot L).
$$

We now calculate the replacement of the three missing tacnodes at each Eckardt, without appealing to constancy through the degeneration. In [vertex-trihedral.md](vertex-trihedral.md) §2 use the chart at one end of the exceptional conic, with $d=b\xi$, $c=b\xi K$, $K(0,\xi)=\kappa\xi$ and
$$
 b(1-\xi^3Y_1^3)+K Y_1-Y_1^2=0,\qquad 1/\omega=\xi Y_1.
$$
Blow up the corner by $Y_1=\xi w$ and set $D_w=w(w-\kappa)$. At its generic point
$$
 b=\xi^2D_w+O(\xi^3),\quad d=\xi^3D_w+O(\xi^4),\quad
 c=O(\xi^4),\quad A(d,b,c)=\kappa\xi^3D_w+O(\xi^4).
$$
The last equality uses $A_b(0)=A_c(0)=0$. Substitute $x=\xi X_1$, $y=\xi X_2$, $t=T_1$ in the transverse cubic and divide by $\xi^3$. Its limit is
$$
 X_1^3+X_2^3+\kappa D_w T_1^3+3D_w X_1T_1^2 .
$$
A diagonal basis is
$$
 [w-\kappa:0:1],\quad[-w:0:1],\quad[0:1:0]
$$
with values $(w-\kappa)(2w-\kappa)^2,-w(2w-\kappa)^2,1$.

The cover over the corner exceptional is generically unramified. Its reduced components have degree nine over that line. Indeed the simultaneous diagonal cube roots have independent valuations modulo three at $w=0,\kappa$, while there are only three branch points, the two side intersections and the ordinary surviving-vertex branch. The elementary abelian group has exponent three, so the geometric monodromy generated at those three points has rank at most two. This also follows from the meridian calculation in vertex-trihedral §§2–4. There are therefore $3^5$ components, each of genus one.

Write $L_0,L_1,L_2$ for the three concurrent lines with direction ratios $x/y=\rho_\ell=\rho_0\zeta_3^\ell$, $\rho_0^3=-1$. Any line outside the tritangent meeting $L_\ell$ meets it away from the Eckardt and has limiting scaled point $[\rho_\ell:1:0]$. Coordinates in the displayed vertex basis are
$$
 \rho_\ell/(2w-\kappa),\qquad -\rho_\ell/(2w-\kappa),\qquad 1 .
$$
The cubes of the corresponding Fermat coordinates are thus in ratio
$$
 -(w-\kappa)/(2w-\kappa):-w/(2w-\kappa):1 .
$$
This gives a degree-one map from the exceptional parameter line to the line of cubes. As in the ordinary tacnode calculation, the maps of degree nine down from each elliptic component and from the Fermat curve show that the line evaluation on each component has degree one.

Relative to the map for the outside lines meeting $L_0$, the multiplier for the lines meeting $L_\ell$ is $\zeta_3^{2\ell}$. Indeed the first two Fermat coordinates are multiplied by $\zeta_3^\ell$, and the multiplier on the regular differential is their product by the plane-cubic residue formula. This is unchanged by permutations of the vertex labels. At the opposite end of the conic $x,y$ interchange, so the multipliers are the complex conjugates. Each end accounts for three corners. A tritangent through $L_\ell$ other than the concurrent triple has two outside lines meeting $L_\ell$. Hence the multiplier for $L_\ell$ itself is $-2$ times the same phase. All lines together give, on $r\in M$, the functional
$$
 \sum_{\ell=0}^2 (r\cdot L_\ell)\zeta_3^{\pm\ell}
$$
up to a common unit depending on the component. This identity holds for the exterior lines by their incidences and for $L_\ell$ by self-intersection $-1$ and intersection $1$ with each other concurrent line. In the sum of the six corner contributions the imaginary parts cancel. The real norm at a single corner for $r\in M$ is
$$
 \left|\sum_\ell (r\cdot L_\ell)\zeta_3^\ell\right|^2
       =\frac32\sum_\ell(r\cdot L_\ell)^2 ,
$$
using $\sum_\ell r\cdot L_\ell=0$. Thus the six corners together contribute exactly
$$
 3^5\cdot9\sum_{\ell=0}^2(r\cdot L_\ell)(s\cdot L_\ell).
$$
This is precisely the missing contribution of one tacnode on each concurrent line.

Finally $\sum_L(r\cdot L)(s\cdot L)=6b(r,s)$ for all 27 lines. Indeed the form is Weyl invariant, and each projected line has squared norm $4/3$ in rank six, giving the factor by trace. There are two ordinary or restored contributions per line. Consequently
$$
 G_{E_{\rm exc}}=3^5\cdot9\cdot12b=8748h,\qquad
 G_{\mathcal H}=8748(m-5)h .
$$
This completes the scalar calculation.

## 5. Congruences and the order of choices

The branch curves $R_{i,v}$ map isomorphically to the strict surviving-vertex curve $\Gamma_1$ on $B'$. This has $H$-degree $24$ by the quadratic Gauss map on the degree-twelve parabolic curve, also on normalizing its nodes. It meets each of the $54-3e$ ordinary tacnode exceptionals once and two corner exceptionals per Eckardt. It misses the strict hexagon sides and unrelated nodal exceptionals. Thus, writing $e$ for the number of Eckardts,
$$
 n=a\{24m-5(54-e)\},\qquad N=a\cdot8748(m-5).
$$
These formulae include $e=0$ without hexagons. Choose $m\gg1$, if desired $m\not\equiv5\bmod3$, and fix it. The multiplier $a$ can be taken divisible by six with arbitrarily large $v_3(a)$, since $8748=4\cdot3^7$. If one takes an additional fixed very ample multiple, it is included in $a$. The genus grows quadratically by adjunction and the branch degrees grow linearly. The single imposed point lies off the branch and does not change either formula.

For the local sieve, fix any very ample multiple of $\mathcal H$ once. In particular the exceptional set for the uniformly neutral good-place germs in [vertex-sieve.md](vertex-sieve.md) §6 is fixed before increasing the final exponent. Add this finite exceptional set to the old places. The extra good places used for the sieve, monodromy or finite-field bounds after fixing $a$ can then use the neutral germs of that note, to which the old exponent bound need not be applied. Special places where other nonneutral local conditions are demanded should be fixed among the original old places or separately bounded. The complete system here has the required full jet separation for large $a$, and the choices below impose open local conditions, not a smaller global linear system.

## 6. Local probes with a fixed exponent

Let $K$ be an old nonarchimedean completion. By local Tate duality the two cohomological kernels in §1 are dual to the 3-primary quotients of $A(K)/r_Q Q(K)$ and $A(K)/r_P P(K)$, respectively. It suffices to bound the second quotient since $r_P=r_Q j$. At a place away from three the 3-primary completion of $A(K)$ is finite, so its own exponent suffices independently of every choice of slice. There are finitely many local twist classes. At real or complex places the 3-primary cohomological kernels vanish.

Now take $K$ over three. Fix a local twist and one grade for the moment. Let $F/K$ be a finite Galois extension over which the deck generator $\sigma$, the incidence evaluation and, if needed, the quadratic grade identifications are all split. We allow enlargement of $F$ below, always before choosing the slice degree. The tangent images
$$
 d\Psi_z(T_zZ)\subset\operatorname{Lie} A
$$
span the full Lie algebra over the algebraic closure, already for $z$ off the branch, all exceptional loci and the fibre of the marked point. Indeed the homomorphism to $A$ from any one smooth ample slice with the positive scalar of §1 is surjective. Pullback of invariant differentials to that curve is injective in characteristic zero. A differential annihilating the tangent images on a dense open of $Z$ would vanish there and hence on the curve. This argument uses the one geometric slice solely to prove nondegeneracy of the fixed morphism.

Choose finitely many geometric points $z_i$ giving this span and enlarge $F$ to contain their fields of definition. In a neighborhood of the tuple $(z_i)$ in the product of $Z(F)$ the map
$$
 (z'_i)\longmapsto
 \sum_i \left(\Psi(z'_i)-\Psi(\sigma z'_i)
                  -\Psi(z_i)+\Psi(\sigma z_i)\right)
$$
has surjective derivative, because $\sigma$ acts on the linear part by a primitive CM scalar and one minus that scalar is an isogeny. For a torsor target all differences are unambiguous. Trace this expression from $F$ to $K$ in the chosen grade of $A$. In the opposite grade one uses the identification over $F$ and traces in the twisted variety, including the descent signs. In every case the Lie trace onto the $K$-form is surjective, since after identifying the $F$-space as extension of scalars its restriction to the $K$-space is multiplication by $[F:K]\ne0$. By the local submersion theorem the resulting set contains an open neighborhood of zero in $A(K)$.

Let $M_K=A(K)^{\wedge3}$, a finitely generated $\mathbf Z_3$-module. There is some $c$ for which the projection of that neighborhood contains $3^cM_K$. Fix finitely many tuples whose traced values generate $3^cM_K$ modulo $3^{c+1}M_K$. Only these finitely many points and the original $z_i$ will be used. Repeat for all local cubic twists and both grades, and take the maximum $c$. These are finitely many choices since $K^\times/K^{\times3}$ is finite. In forming the tuples one can increase $c$ first and then select representatives for this common exponent.

Prescribe a local slice through the images of the chosen points on $Y$ and through the mark. Each is a finite local closed point, and the finite union is fixed independently of $a$. Repeated images need be prescribed only once. For every sufficiently large $a$ the complete system permits simultaneous interpolation and first-jet separation on this finite union. Bertini with the prescribed simple points supplies a smooth geometrically integral slice transverse to all branch curves. The base field $K$ is infinite. The cover above the slice is smooth, with connected norm kernel as before.

Every summand used for the traced values now arises from a divisor
$$
 [z'_i]-[\sigma z'_i]-[z_i]+[\sigma z_i]
$$
on that cyclic curve over $F$. Its norm to the base curve is zero. Hence its class lies in $P(F)$ and transfer in the chosen grade gives an element of $P(K)$ with exactly the desired evaluated trace. There is no requirement for $F/K$ to have degree prime to three. Its effect on the open image was included before $c$ was selected.

Finally replace the interpolation equations by a **local open neighborhood** in the original marked system. Smoothness of the slice at each projected point lets that point be moved by the local implicit function theorem over $F$ for all sufficiently close slices. The cover is étale there, so each point lifts close to the original point and its deck mate is obtained by $\sigma$. The traced values remain unchanged modulo $3^{c+1}M_K$ after shrinking. In particular the actual closed image in $M_K$ contains $3^cM_K$: the specified approximations lie in $3^cM_K$ and generate it modulo $3^{c+1}M_K$, so apply Nakayama to that submodule. This works simultaneously for all chosen twists and grades and for the finite set of places by taking separate local opens.

This proves the bound without any unramified-line assumption at three, any prescribed reduction type for the sixfold, or any good reduction hypothesis for the local slice. If some other open local condition at three must be imposed independently, its compatibility with the probes still requires a separate argument. At places away from three the bound does not constrain the open set at all.
