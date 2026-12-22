# The elliptic part of the trace-surface problem

Research draft for independent audit, 21 December 2026. This concerns one family of twisted Fermat surfaces. It is not a proof of their Hasse principle. The simultaneous Selmer construction in §§3–5 uses the arithmetic method of [three-elliptic.md](three-elliptic.md) and [neighbor.md](neighbor.md), with different sign and lattice data.

Let $k$ be a number field missing $\mu_3$, $L/k$ cyclic cubic, and
$$
 X:\quad \operatorname{Tr}_{L/k}(a x^3)+b T^3=0.
$$
Assume the three conjugates of $a/b$ in $L^\times/L^{\times3}$ are independent. This is the full rotation case. Write $\chi$ for the mod-three cyclotomic sign. The argument uses finiteness of the relevant 3-primary Tate–Shafarevich groups. All arithmetic conclusions may be made after a quadratic extension split at specified places. Such a passage is harmless for the final point problem by a secant.

## 1. A marked line and its local properties

Suppose $X$ has points at every completion of $k$. Write $C$ for its plane branch cubic $\operatorname{Tr}(a x^3)=0$. There is a $k$-line $\ell$ in the plane of $C$, with binary restriction $g(Y,Z)$, having all of the following properties.

* The three intersections are distinct and have full group $S_3$ with sign $\epsilon$ independent of $\chi$ and the line data. The section $B:g(Y,Z)+b T^3=0$ is locally soluble everywhere.
* The section meets all 27 lines of $X$ at distinct points. No plane freedoms are lost to fixed incidences. Indeed the line of any such intersection is not through the vertex, and one avoids the projections of the finitely many pairwise intersections.
* There is an auxiliary prime away from $2,3$, split in $L$ and on $\chi$, at which the local three entries $a_i/b$ have cube classes $(u,u,1)$ with $u$ a noncube unit. At that prime $\epsilon$ is trivial and the binary roots have ramified cubic extension.

For the auxiliary place use Chebotarev on the three independent Kummer characters over $L(\zeta)$. Normalize by local cube changes of coordinates and by $b$, writing the local surface as $u x_1^3+u x_2^3+x_3^3+T^3=0$. Use the line $x_2=-(1+\varpi)x_1$. Its binary form is $x_3^3+h x_1^3$ with $\operatorname{ord}(h)=1$, and $B$ has a local point. A small neighborhood preserves the stated open conditions, including the ramified Kummer line. At all finite places of bad reduction including those above $2,3$, and at the archimedean places, use local smooth transverse sections through a local point as in [trace-graph.md](trace-graph.md) §1.

To ensure all the other local conditions it suffices to avoid reduction of $\ell$ to a flex tangent of $C$. Outside a fixed finite set of places the nine geometric flex tangents are the only lines meeting the smooth reduction in a single point of multiplicity three. If the reduction meets in a double point and a simple point, the latter is rational over the residue field and lifts. The smooth section case follows from the Hasse bound. Here are elementary details of the simultaneous avoidance. Include the small primes of residue size at most nine among the initial places. Choose a rational pencil of lines in the primal plane, represented by a line in the dual plane, passing sufficiently near the prescribed lines in each local dual plane. This is possible by approximation in the space of lines in the dual plane. Require that chosen line to miss each of the nine flex-tangent **points** of the dual plane. Its primal center must be outside $C$. Then projection from this center is a simply branched connected degree-three cover of the parameter line, so its ordered-root cover has geometric group $S_3$. The pencil is integral at every finite place after taking its saturated projective closure, and all but finitely many reductions miss the nine points. At each extra prime one can avoid all nine points since the residue field has more than nine elements. Hilbert irreducibility on the parameter line, with weak approximation and avoidance of the fixed field of the line and cyclotomic data, gives the result.

## 2. Three explicit marked elliptic points

Write $E=\operatorname{Jac}(B)$ and let $\rho$ be the CM action from scaling $T$ by a fixed primitive cube root $\zeta$. The isogeny $\lambda=\rho-\rho^2$ maps $E$ to $E^\chi$ and has kernel the character $\epsilon$ of flex differences. Fix one binary flex $O$ of $B$ and write $c(h)=hO-O\in E[\lambda]$. Label the three embeddings of $L$ cyclically with subscripts $i\in\mathbf Z/3$ and use normalized coordinates
$$
 u_i=\alpha_i x_i,\quad u_*=\alpha_* T,\quad \alpha_i^3=a_i,\quad\alpha_*^3=b .
$$
For the line $u_i+u_*=u_{i+1}+\zeta^\ell u_{i+2}=0$, denote its intersection with $B$ minus $O$ by $f_{i\ell}\in E$. Replacing the first equation by $u_i+\zeta^h u_*=0$ replaces $f_{i\ell}$ by $\rho^{-h}f_{i\ell}$. Since $O$ is a flex, collinearity gives
$$
 \sum_\ell f_{i\ell}=0,\qquad \sum_i f_{i0}=0,\qquad
 \rho^v f_{i,u}+\rho^{-u}f_{i+1,v}+f_{i+2,-u-v}=0 .
$$
Indeed for the last three lines use the three first-equation exponents $(-v,u,0)$ and the three second-equation exponents $(u,v,-u-v)$. The equations give one tritangent plane by substitution.

Define
$$
 D_i=f_{i1}-\rho f_{i0},\qquad \bar D_i=f_{i2}-\rho f_{i0}.
$$
These are independent of $O$. The above identities give $D_{i+1}=-\bar D_{i+2}$, and hence
$$
                        D_i-D_{i-1}=-\lambda f_{i0}.                  \tag{1}
$$
For clarity the identities with $(u,v)=(0,1)$ give $f_{i+1,1}=-\rho f_{i,0}-f_{i+2,2}$, so $D_{i+1}=\rho f_{i+2,0}-f_{i+2,2}=-\bar D_{i+2}$. Then $D_i-D_{i-1}=D_i+\bar D_i=-(1+2\rho) f_{i0}$.

For $s\in G_k$ write $s\alpha_i=\zeta^{d_i}\alpha_{si}$ and similarly for the distinguished coordinate $*$. Then
$$
 s f_{i\ell}=\rho^{d_i-d_*} f_{si,\chi(s)\ell+d_{i+2}-d_{i+1}} - c(s).
$$
Indeed applying Galois to both line equations gives exactly this change of exponents. The identity $f_{i,\ell+1}-\rho f_{i,\ell}=\rho^{-\ell}D_i$ follows from the first collinearity equation, and $f_{i,\ell-1}-\rho^{-1}f_{i,\ell}=-\rho^{-\ell}D_i$ follows in the same way. Consequently
$$
       sD_i=\chi(s)\rho^{d_i+d_{i+1}-d_{i+2}-d_*}D_{si}.
$$
Let $E_i$ over the corresponding copy of $L$ be the cubic twist of $E$ with the **inverse** of the displayed rotation on the action on geometric points. Thus $D_i\in E_i^\chi(L)$, and the product $D=(D_i)$ is in $T^\chi(k)$ for $T=\operatorname{Res}_{L/k} E_i$. From now on $T$ denotes this abelian variety.

Put $\gamma_i=\partial_{\lambda:E_i\to E_i^\chi}D_i\in H^1(L,\epsilon)$. Restrict first to the subgroup fixing $\chi$, $\epsilon$ and all the relative cube roots over $L$. By (1), $\gamma_i-\gamma_{i-1}$ is the restriction of $c$ on this subgroup. Restriction is injective on $H^1(L,\epsilon)$ here. Indeed the two independent signs have order prime to three and the relative Kummer extensions over them transform by $\chi$, so have no quotient of type $\epsilon$. We have proved
$$
 \gamma_i-\gamma_{i-1}=\operatorname{res}c,\qquad
 \textstyle\sum_i\gamma_i=0,\qquad
 \operatorname{span}\{\gamma_i\}=\langle\gamma_0,\operatorname{res}c\rangle.    \tag{2}
$$
The last dimension is two since $c\ne0$ and the cyclic permutation acts nontrivially. At the auxiliary place the vector of rotations of the three $E_i$ is nonconstant. Its unramified components, up to a simultaneous sign, are $d_i+d_{i+1}-d_{i+2}-d_*$, and the input vector was $(u,u,1)$ in multiplicative notation. There each $E_i$ primary Kummer line in $H^1(k_q,\epsilon)$ is ramified and the slopes are not all the same. Explicitly the inertia coefficient of the CM character of $E$ is nonzero because of the diagonal valuation-one binary coefficient. Dividing the fixed $\lambda$-kernel point in $E[3]$ gives this line, and each unramified cubic twist changes the Frobenius coordinate by a fixed nonzero multiple of its twist character. This is the calculation of [three-elliptic.md](three-elliptic.md) §2. Hence $\operatorname{res}c$ is not in the primary Selmer group on $E_i/L$.



## 3. The index-three lattice and the marked class

Write $\mathcal O=\mathbf Z_3[\zeta]$ and identify the coefficient lattice of $T$ with $\mathcal O^3$. The Galois action is the product of the common semilinear CM action, the indicated cyclic permutations and individual rotations. The sublattice
$$
 N=\{v\in\mathcal O^3:\textstyle\sum_i v_i=0\bmod\lambda\}
$$
gives a 3-isogeny $i:N\to T$, writing $N$ also for the abelian variety, with $\lambda T\subset N$. Concretely take the quotient of $T^\chi$ by the augmentation plane in $T^\chi[\lambda]$ and use the induced map to $T$ from $\lambda$. The obstruction to lifting $D$ by $i^\chi$ is the image of the connecting map under
$$
 H^1(k,T[\lambda])\longrightarrow H^1(k,\epsilon)
$$
induced by coordinate sum. It vanishes after restriction to $L$ by (2), hence already over $k$. Lift $D$ to $\widetilde D\in N^\chi(k)$ and put
$$
       F=N[\lambda],\qquad x=\partial_\lambda\widetilde D\in H^1(k,F).
$$
Here $i:F\to T[\lambda]$ has image the augmentation plane with sign $\epsilon$, and kernel the line of sign $\epsilon\chi$. In lattice coordinates $F$ is the reduction of $N$ modulo $\lambda N$, with external coefficient character $\epsilon$. The quotient by the last line is the plane of triples of sum zero and the last line is generated by $\lambda e_i$, all three choices agreeing. A rotation by $a=(a_i)$ fixes that line and adds a nonzero common multiple of $a\cdot v$ times the line to a vector of plane image $v$.

The three rotation characters span the full module. Indeed their matrix on the relative cube characters is the cyclic coefficient matrix of $1+X-X^2$ on $\mathbf F_3[X]/(X-1)^3$, a unit. On the kernel of the linear data over $L$ the additive map $x$ projects onto the whole plane, by (2) and the sign argument there. Its image is stable by rotations, hence is all of $F$. Even when requiring vanishing of all prescribed ordinary additive characters on that kernel, the bottom line can be adjusted by a commutator of a lift of a rotation with a kernel element, as in §6 of [three-elliptic.md](three-elliptic.md). More precisely the characters to preserve below are of types $\epsilon,\epsilon\chi$ over $L$, the rotation characters, and the ray characters from $k$. A commutator within the simultaneous kernel of the signs over $L$ leaves each such character unchanged. This fact will let us keep $x$ locally zero at every new ramified twisting prime.

## 4. Simultaneous switching with the same primary sign on both fields

We claim there is a common cubic twist $t$, locally trivial at all prescribed old places, for which the primary and dual $\lambda$-Selmer groups satisfy
$$
 A=\langle c\rangle,\qquad B'=0\quad(E/k),\qquad
 G=\langle\gamma_0\rangle,\qquad H=0\quad(E_0/L).                  \tag{3}
$$
Here $G,H$ refer to one of the three conjugate curves over $L$, no invariance of the groups under $\sigma$ is asserted, and $B'$ does not denote the plane cubic. At every new ramified twisting prime the marked class $x$ can be required locally zero. Throughout the primary coefficient is $\epsilon$ and the dual coefficient is $\epsilon\chi$.

Start with the initial twists in §§1–3. The primary groups contain $c,\gamma_0$ by local solubility of the companion and the explicit point $D_0$. For the first assertion use the flex $O$ to represent the class of the plane cubic by the cocycle $c$. If desired, first pass to a quadratic extension disjoint from the finite data and split at the finitely many bad, chosen and archimedean places. The sign and rotation conclusions still hold, and the auxiliary place exclusion remains. With this choice the initial Euler differences
$$
            \kappa_E=\dim A-\dim B',\qquad
            \kappa_L=\dim G-\dim H
$$
are both even. Indeed by the Greenberg–Wiles formula all the local contributions are doubled, the contributions outside the chosen set are zero for the good unramified structures, and the global invariant terms vanish by the independent signs.

At new good primes away from 3 use the local calculations of [three-elliptic.md](three-elliptic.md), §2. The following table lists changes in $(\kappa_E,\kappa_L)$, for twisting to nonzero valuation modulo three.

| $\chi$ | $\epsilon$ | $L/k$ | change |
| --- | --- | --- | --- |
| $-1$ | $-1$ | split | $(1,3)$ |
| $-1$ | $+1$ | split | $(-1,-3)$ |
| $-1$ | $-1$ | inert | $(1,1)$ |
| $-1$ | $+1$ | inert | $(-1,-1)$ |
| $+1$ | $+1$ | split | $(0,0)$ |

At the positive-change primes the dual local conditions become zero and the primary ones include the old ones. At the negative-change primes exchange primary and dual. At primes in the last row the two transverse lines have three slopes on the $L$ side given by a common value plus a nonzero common multiple of the three local rotation values. In these statements one computes the Kummer images on the inertia-fixed 3-primary torsion, which after ramifying a cubic twist is exactly the $\lambda$-kernel.

At split primes the available primary evaluations, for $z\in H^1(L,\epsilon)$, have the form
$$
           z\longmapsto(f(z),f(\sigma z),f(\sigma^2z)),                    \tag{4}
$$
where $f$ can be any functional on a prescribed finite-dimensional subspace including all the conjugates, for the active local sign. Here and below impose zero on
$$
                  \Gamma=\langle\gamma_0,\operatorname{res} c\rangle .
$$
Thus $f$ on the primary side is taken on the quotient by $\Gamma$. When the local coefficient sign is negative the unramified local condition is already zero. The same formula with an unrestricted independent functional holds for dual evaluations of the active sign. The independence follows by restriction to the kernel of the signs over $L$, where classes of either sign inject and become ordinary additive characters. Their two types, the rotation type $\chi$, and the trivial type of the ray characters are distinct. Arrange the full cocycle $x$ zero on the chosen Frobenius lift using §3. Equivalently choose translations making its plane projection zero first and then use a rotation commutator. For the inactive primary sign we can require literal zero of the plane projection because the two additive coordinates are independent of all the desired dual data.

At inert primes during Euler balancing it is enough to choose the two signs and the desired nontrivial permutation, zero on $x$ and a compatible ray position. All three coordinates of $x$ may be adjusted by elements of the kernel of signs and linear data over $L$ since its image is full, independently of the ray field. In particular one obtains the required vanishing on $c$ by (2), or directly by projecting $x$ onto the sign line given by cyclic differences in the augmentation plane (restriction on the sign line is injective). For the ray condition use the exponent-three quotient of a sufficiently deep ray class field, including $L$. Split primes may be taken trivial in it. Inert primes can be used in pairs of inverse ray classes or triples of the same class, each pair or triple in a common twist. The product condition supplies a generator modulo ideal cubes, a local cube at all the previously protected places. Enlarge the protected set after each operation. All Chebotarev conditions here mean conditions in finite Galois extensions, and literal values refer to a fixed lift in a decomposition group.

The table now permits setting both Euler differences equal to one. Indeed the lattice generated by $(1,3)$ and $(1,1)$ is exactly the lattice of pairs with equal parity. The inert moves can achieve any integer coefficient since the available sizes two and three have gcd one and both signs are available. The closures of the previous sections persist, since the designated classes vanish at the new places and the old data do not change.

Add a large number $n$ of further primes of the first row. First make $B',H$ zero by targeting any remaining nonzero dual evaluation, which is possible by the independence just noted. Neither group can increase. Then add unrestricted extra first-row primes, still preserving the marked class. At the end
$$
 \dim A=n+1,\qquad \dim G=3n+1,\qquad B'=H=0 .
$$
In the ambient quotient by $\Gamma$ the image $V$ of $G$ has dimension $3n$, by the exclusion of $\operatorname{res} c$ at the auxiliary prime. The image $U$ of $\operatorname{res} A$ has dimension $n$ and is fixed by $\sigma$, since the only fixed line in $\Gamma$ is $\langle\operatorname{res} c\rangle$. Put $Z=\sigma-1$, $r_i=\dim(V\cap\ker Z^i)$. For the extra first-row primes after $B'=H=0$ the new $G$ classes surject onto all three inertia coordinates at the places above each such prime, by dimension and the nesting of the primary conditions. Thus
$$
        \dim Z^2V=3n-r_2\ \ge n-O(1),
$$
since $Z^2=1+\sigma+\sigma^2$ sums each inertia triple. The term $O(1)$ counts the finite number of primes required before the dual groups vanished. In particular take $n\ge4$ sufficiently large that $3n-r_2\ge6$.

Use the last row to arrange $r_1=0$ and $r_2\le1$. At each such prime require nonconstant rotations, old $A$ evaluation nonzero and the old $G$ evaluations onto all three coordinates. By reciprocity this keeps the dual groups zero and preserves all dimensions. The old $\Gamma$ is locally zero. A new class in the ambient $\ker Z$ has constant local triples of inertia and Frobenius values, so its new inertia is zero by the three nonconstant slopes. A new class in $\ker Z^2$ has both triples of sum zero, so its inertia lies in a space of dimension one. In both cases zero inertia forces zero local class by transversality. Hence $r_1$ drops at least by the old rank on $V\cap\ker Z$, while $r_2$ drops at least by the old rank on $V\cap\ker Z^2$ minus one.

For clarity, if $r_1>0$, require $f$ nonzero on one such vector and on one nonzero vector in $U$. The proportion of functionals satisfying both is at least $4/9$. This also prevents $r_2$ from increasing. Once $r_1=0$, if $r_2\ge2$, choose independent $u,v\in V\cap\ker Z^2$. The vectors $Zu,Zv$ are independent and fixed, and $u,v$ are independent modulo the fixed space. Require $f$ nonzero on $Zu$ and on a nonzero element of $U$, then require $(f(u),f(v))$ independent of $(f(Zu),f(Zv))$. The proportion is at least $8/27$. This gives rank at least two and decreases $r_2$. The extra surjectivity condition costs at most $13\cdot3^{-(3n-r_2)}$ by the union bound over the thirteen planes in the evaluation space of (4). In fact each nonzero linear combination of the three translates is a nonzero polynomial in $Z$ of degree at most two whose kernel lies in $\ker Z^2$. Thus the required steps are possible.

Finally use $n$ primes of the second row simultaneously with their $n$ functionals on the common quotient chosen to give isomorphisms
$$
     U\longrightarrow\mathbf F_3^n,\qquad
     V\longrightarrow (\mathbf F_3^n)^3,\quad v\mapsto(f(v),f(Zv),f(Z^2v)).
$$
The elementary linear lemma in §5 of [three-elliptic.md](three-elliptic.md) applies with both its large subspaces taken equal to $V$. The space $U$ can be used as its fixed subspace. The new primary conditions are zero at these primes, so (3) follows from the evaluations and the Euler differences.

The finite 3-primary Tate–Shafarevich groups of both twists of each elliptic curve (over $k$ and $L$ respectively) now vanish. For a proof, the dual kernel on Tate–Shafarevich groups is zero and the primary kernel has order at most three. The ratio of the orders is a square since both abelian varieties are elliptic curves. Thus both isogenies act injectively on these groups and the composition is multiplication by $3$ up to sign. In particular $B_t$ has a point. The 3-primary groups on $T,T^\chi$ vanish by restriction of scalars.


## 5. The actual lattice point

The previous step does not by itself say that $x$ is Kummer on $N$. We now vary the twist once more to arrange this. All lattices and points are identified on $\lambda$-torsion by the canonical common twist identification. Write $N^*$ for the dual abelian variety and $F^*$ for the ordinary $\mathbf F_3$-linear dual of $F$. The map $\lambda:N^*\to(N^*)^\chi$ has kernel $F^*$, by duality of $\lambda^\chi:N^\chi\to N$. The composition
$$
               N\to T\to N^\chi
$$
is $\lambda$, and the dual composition has the same property with $T^*$ in place of $T$. By (3) both $\lambda$ operators kill the respective 3-primary Tate–Shafarevich groups. Hence to prove $x$ Kummer it suffices to annihilate its entire Cassels–Tate row against $S^*=\operatorname{Sel}_\lambda(N^*)$, by duality of the finite 3-primary groups. This only requires the primary row. No principal polarization on $N$ is being assumed.

Here are details, paralleling [neighbor.md](neighbor.md) §3. Use the evaluation $\beta:F\times F^*\to\mathbf F_3$. For each $y\in S^*$ choose a cochain $g_{xy}$ satisfying
$$
                     dg_{xy}=\beta(x\cup y).
$$
The right-hand class vanishes. Over $k(\mu_3)$ this follows from the two dual local Kummer conditions and reciprocity, and restriction is injective. Choose the cochains linearly in a basis of $S^*$ in a common finite quotient. The kernel over the linear data can be taken a 3-group, since on the linear kernel the cocycles are additive and on their common kernel the primitives are additive too.

Choose a Frobenius acting trivially on the rotations, permutation and $\chi$, with $\epsilon=-1$. On the linear data this element has order two and acts by $-1$ on both $F,F^*$. Lift it to an element $\delta$ of order two in the finite quotient, normalize $x,y$ to vanish there, and take the primitives zero there as forced by their equation. Include the old exponent-three ray class field in the quotient. Use $\delta$ multiplied by products of commutators from the kernel of the linear data as a Frobenius at a good new prime $q$, avoiding all ramification of the fixed finite data. This preserves triviality on the ray field. Locally $H^1(k_q,F)=H^1(k_q,F^*)=0$ by the local Euler characteristic, with the same vanishing on the elliptic $\lambda$-kernels. Thus the groups and targets (3) and the two lattice Selmer groups persist after a twist multiplier $A$ with valuation one modulo three here and trivial local classes at the protected places.

For use of the cochain formula take the Selmer exact sequence
$$
           0\longrightarrow F^\chi\longrightarrow
           N^\chi[3]\xrightarrow{\lambda^\chi} F\longrightarrow0 .
$$
The comparison of the primary Cassels–Tate pairing is, up to a common nonzero scalar,
$$
                  C_{\mathrm{new}}(x,y)-C_{\mathrm{old}}(x,y)
                     = u\,g_{xy}(\operatorname{Frob}_q).
$$
Indeed the change of differential of a lifted cochain is a nonzero multiple of $A\cup x$ since the twisting rotation has first increment a nonzero multiple of $\lambda$ on the length-two module. After pairing with $y$ the change has primitive the same multiple of $-A\cup g_{xy}$. At the protected places the lifts can be compared over the cyclotomic field by choosing the cube roots. At the two places over $q$ the cocycles $x,y$ are zero, so only the primitive contributes, with equal invariants adding to twice the one-place value. All other terms are unramified. This is the usual cochain expression for Cassels–Tate, for example [Morgan–Smith](https://arxiv.org/pdf/2103.08530), Definition 3.2 and §6.

On the kernel of the linear data the commutator $[h,h']$ changes the displayed value by
$$
              -\beta(x(h),y(h'))+\beta(x(h'),y(h)).
$$
The annihilator of the resulting row movements consists exactly of $y=Lx$ for equivariant $L:F\to F^*$ with symmetric bilinear form $\beta(-,L-)$. Indeed if $x(h)=0$ then $y(h)=0$ by surjectivity of $x$ on this kernel. This supplies $L$ and conjugation supplies equivariance. Equality in cohomology follows since the inflation group has a central element acting by $-1$, namely the independent sign $\epsilon$. The displayed commutator identity gives symmetry.

For every such $y=Lx$ the row entry is already zero. Compare with the original marked twist, on which $x$ is globally Kummer. At each previously added prime $x$ was locally a coboundary, as is $Lx$, and all remaining changes were locally trivial at old places. Thus $Lx$ too belongs to the original Selmer group. In the comparison use $g=-\beta(x,Lx)/2$ pointwise as primitive. If locally $x=dv$, then $\beta(v,Lx(s))=-\beta(x(s),Lx(s))/2$ because the form is invariant and symmetric. Taking as local Kummer lifts the old and new differentials of a lift of $v$, the change of the local term cancels the corresponding primitive by this identity. This proves the assertion including the case where the local representatives were not literally zero.

The annihilator is therefore killed already. Products of the indicated commutators span the complementary row movements, so Chebotarev gives a twist with the whole row zero. We obtain
$$
       B_t(k)\ne\varnothing,\qquad x\in\partial_\lambda N_t^\chi(k).
$$
In particular there are simultaneous twisted elliptic points with the strong marked lattice condition. The proof assumes the finiteness of the relevant 3-primary Tate–Shafarevich groups.

## 6. Where the surface problem remains

The elliptic condition is necessary for a certain construction, not yet sufficient. A generic line through the distinguished vertex gives two parameters. Over the algebraic closure its ordered branch triple $(P,Q,-P-Q)$ varies on an abelian surface with flex origin. The above elliptic points lie in a three-dimensional lattice variety. Producing points of that variety by twisting need not reproduce the original collinear-triple geometry. The direct lower-dimensional graph of [trace-graph.md](trace-graph.md) gives a genus-ten curve, and its three conjugate genus-two factors have not been disposed of here.

The maximal unramified elementary-three cover of the ordered-triple abelian surface that splits each collision elliptic has degree nine. In fact the three slopes are $(1,1),(1,-2),(-2,1)$ in the coordinates $(P,Q)$. Their integral sum lattice is precisely the pairs congruent modulo three. Thus the cover is $(V,W)\mapsto(V,V+3W)$, with each collision splitting into nine elliptic components. Their 27 numerical divisor classes lie in the span of only three slope classes. Consequently the lifted relative-divisibility calculation of the ordinary non-Eckardt case cannot be used verbatim. This is a specific remaining issue even after the elliptic construction.

