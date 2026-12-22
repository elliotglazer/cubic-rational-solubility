# C21. A controlled rational curve on the auxiliary normic threefold

This supplies the two conditions of [primary.md](primary.md). The working norm plane theorem is exactly paper/normprimes.tex, Theorem normprimes:theorem and its product-form corollary. The simultaneous prime assumption at the last step is ordinary Schinzel on two irreducible degree-nine polynomials. Their prime values need no nonabelian Frobenius conditions. All fields for the norm-plane theorem are fixed before taking its height large.

Write $H(S,T)=pS^3+ST^2+rT^3$, use $s=S/T$, and retain the fields $k=\mathbf Q(\sqrt\delta), L=kD$, with k possibly rational, and the cochain $dc=w\cup x$. The finite set $S_1$ contains all prescribed primes, all primes up to 50, the ramified primes of the fields and all fixed norm-plane and coordinate exceptions. The character x vanishes there except for the two $\ell_i$, which split D with H close to one. At the latter places take a local point on
$$
                          Z:\quad N_D(Y)=H(S,T)
$$
with $T=1$, S in the selected ball, and all three coordinates near one. This is possible by taking two coordinates one and the third $H(S,1)$. At the other old places take the local point given by the locally soluble original section, normalizing its trace to three. Call these the desired final local points Q. The base point P used in the tangent argument need only approximate the modified points described next.

**Local tangent incidence.** Take any trace-zero element e in the local cubic algebra with $N(e)e_2(e)\ne0$, where $e_2$ is the second elementary symmetric function. This is a nonempty open condition over every completion. Put
$$
       R=1-\frac{e_2(e)}{N(e)}e.
$$
Then $N(R)=1,\ \operatorname{Tr}R=3,\ N(R-1)\ne0$. At the same S,T as Q let the local target for P have norm coordinates $Y_P=Y_Q/R$. The line from P to Q has cubic restriction
$$
    N(Y_P)\big(N(1+u(R-1))-1\big)
               =N(Y_P)N(R-1)u^2(u-1).
$$
Thus it is tangent at P, and Q is its residual intersection, with a simple root. Small changes to P admit nearby tangent directions giving points near Q. Indeed lift these directions by projection to the varying tangent hyperplane, using any locally nonzero partial derivative. The residual intersection is a continuous rational function there. Choose the neighborhoods to preserve all required sections, including the final cube conditions at the $\ell_i$. In the construction of P, the local Y data always mean the **modified** ones.

This argument does not require $h=\delta$. The entire lemma works for distinct signs provided the rotations of H,D,x remain independent over the sign field and the stated local choices exist. In particular this holds when D is cyclic, h is nontrivial and x has private ramification. In that case the abelianization check below is unchanged since the full Heisenberg extension is disjoint from the nonnormal H cubic.

## 1. A base point with controlled denominators

First construct a rational base point $P=(Y_0,S_0,T_0)$ on Z close to these local points, with the following properties outside $S_1$.

* $(S_0,T_0)$ is integral primitive, $H(S_0,T_0)$ is a unit away from two distinct large primes q,r of valuation one, and $G(S_0,T_0)\ne0$.
* At q and r, D and H both have a linear root, x vanishes locally, and $Y_0$ is integral with its valuation one on a linear component and zero on the others.
* Elsewhere $Y_0$ is integral of unit norm apart possibly from one prime d splitting D with x locally zero, chosen away from $H(S_0,T_0)G(S_0,T_0)$.

Here letters q,r,d are primes and r in $H$ is a rational coefficient. Choose the real patch also to avoid vanishing of $T_0,H,G$. We explain how to arrange P.

### The central condition at the first two outputs

The map with coordinates $(w,x,c;\delta)$ takes values in the group with law
$$
 (u,v,z;e)(u',v',z';e')
     =(u+eu',\,v+ev',\,z+z'-uev';\,ee').
$$
Its image over k is the full order-27 Heisenberg group since the two additive coordinates are independent and their lifts generate the centre by commutators. Over $\mathbf Q$ allow also the sign if nontrivial. Write M for its field. For an H-root t the image over $\mathbf Q(t)$ remains the full group. Indeed $b_H$ is independent of $w,x$ over k, by the independence with w and the private ramification of x. The only cubic characters on the Heisenberg subgroup lie in the span of $w,x$. Hence the H cubic over k is disjoint from M over k, and the assertion follows also over the nonnormal cubic.

Apply NP over $\mathbf Q$ to the plane $S-tT$ in $\mathbf Q(t)$, taking extension $M\mathbf Q(t)$ and local generators from the prescribed $(S,T)$. The abelianization condition in normprimes:eq1 can be met with elements of the form
$$
                                (0,0,z;e).
$$
For $\delta\ne1$ the abelianization consists only of the sign, and the two signs may be chosen with the required product. For $\delta=1$ the abelianization is the pair $w,x$. Its product is forced to be trivial by the old local norm conditions. In detail, transfer the prescribed idele of $S-tT$ by the norm to $\mathbf Q$. Its evaluations under $w,x$ are those on $H(S,T)/p$. The element p has trivial total reciprocity contribution, being a unit at all unspecified places. At the old places H is a norm from D, and for x the only nonzero old readings are at the $\ell_i$, where H is a cube. This proves the claimed compatibility. At the two output primes q,r the displayed form of Frobenius gives x locally zero in cohomology and a linear component for D. Indeed with negative sign the element acts by a transposition on both triples. With positive sign they split. The same linear-root assertion for H follows from the degree-one primes of $\mathbf Q(t)$.

One scalar requirement on $z_q,z_r$ remains for the denominator control. The restriction $c_L$ to L is a character. At a place of k take a local target $\tilde Y$ of norm $H(S,T)$ for $L/k$. For the old places, use the prescribed $Y$ if $k=\mathbf Q$, and $\sigma Y$ otherwise, where $\sigma$ generates $\operatorname{Gal}(L/k)$. In the latter case use the same prescription at both conjugate places, interpreting Y as a Q-local element of D. At q and r use Y integral of the required valuation pattern with norm $H(S_0,T_0)$, and again use $\sigma Y$ in the quadratic case. Such local targets exist by the linear component. Impose
$$
 \sum_{u\mid S_1,q,r} \operatorname{Art}_u(\tilde Y,c_L)=0
                                                    \quad\text{in }\mathbf F_3, \tag{7}
$$
where u ranges over places of L and the notation means evaluation of the character on the local reciprocity image. At the old places the evaluations are constant in small balls. At q,r each contribution over the rational prime is $[k:\mathbf Q]z_q$ or $[k:\mathbf Q]z_r$ with arithmetic Frobenius. In fact if the sign is positive, the Frobenius element is central. With negative sign, the square of every conjugate is the central element with coordinate $2z$, and the prime is inert in k. Thus at each k-place the extension L is split and the sum over the L-places is just the common character times the order of the norm. Both z-coordinates are free in the NP abelianization test. Choose them to give (7) before applying NP.

NP now gives $(S_0,T_0)$ with the asserted properties. Outside the prescribed primes the two orders one and all other orders zero follow from $H=pN(S-tT)$, and primitivity follows as well. Existing old local norm points may be continued to the actual new $(S_0,T_0)$ by smoothness of the norm torus, keeping (7) unchanged.

### Hilbert 90 and one extra harmless prime

Put $a_0=H(S_0,T_0)$. It is a norm everywhere locally from $L/k$, by the preceding choices and unramifiedness outside them. Choose $Y'\in L^\times$ with norm $a_0$ by the cyclic Hasse norm theorem. At all prescribed places of k, at q,r and at any extra place where $Y'$ is not a unit, solve
$$
                 \tilde Y/Y'=Z_v/\sigma Z_v
$$
by Hilbert 90. At extra places take integral unit targets of the given norm. The restriction $c_L$ changes under $\sigma$ by $\pm x|_L$ when the orientation is chosen so $w(\sigma)=1$, by the displayed group law. Thus (7) and reciprocity on $Y'$ give
$$
                \sum_{u}\operatorname{Art}_u(Z_v,x|_L)=0
$$
over the specified local factors of L. The other local contributions on $Y'$ and the added unit targets were zero. Consequently one may approximate all these $Z_v$ by $Z'\in L^\times$ with the specified orders times a single degree-one prime splitting the x-extension over L. This is the prime ideal theorem in a fixed ray class. The displayed equality means exactly that the ray condition implies this splitting. Avoid any finite set, in particular the factors of $H(S_0,T_0)G(S_0,T_0)$. Since $L/\mathbf Q$ is Galois, the prime d below it splits in L and x is locally zero at d.

Replace $Y'$ by $Y'Z'/\sigma Z'$. For $k=\mathbf Q$ this gives $Y_0$ directly. Otherwise take
$$
                           Y_0=a_0/N_{L/D}(Y').
$$
This has norm $a_0$ to $\mathbf Q$, in the sense $N_{D/\mathbf Q}Y_0=a_0^3/a_0^2$. If $\tau$ generates $\operatorname{Gal}(L/D)$, then $\tau\sigma\tau=\sigma^{-1}$, and a target $\sigma Y$ gives exactly $a_0/((\sigma Y)(\sigma^{-1}Y))=Y$ under the displayed formula. Thus all approximation requirements survive. All coordinates are integral of unit norm away from the named exceptions. This finishes construction of P.


## 2. The tangent surface and its plane parameters

Let $F=N_D(Y)-H(S,T)$. On the tangent hyperplane to Z at P choose a three-dimensional complement V of the line of P, and expand
$$
 F(uP+v)=u F_2(v)+F_3(v),\qquad
 Q(v)=F_3(v)P-F_2(v)v,\qquad v\in V.
$$
Here $F_i$ has degree i. These formulas give the ordinary projection inverse from P onto the tangent cubic surface. We record the geometric facts used for it.

* The tangent section is geometrically integral. In split coordinates its hyperplane has equation $\sum Y_i/Y_{0,i}=\ell(S,T)$ for a nonzero linear form. Over the generic $(S:T)$ the norm equation on the corresponding plane is a smooth genus-one curve of the split type in result.md, since H is separable and hence not a cube of a linear form. No vertical component is possible since eliminating any one Y leaves a nonzero highest-degree cubic in the two remaining Y coordinates. The line $S=T=0$ meets the surface in a finite set. The same proof works at each large good prime where $H(S_0,T_0)$ and all $Y_{0,i}$ are units.
* At the old places the local tangent incidence argument supplies all the required directions. At d use the same argument with the actual P and any R as above, taking Q with $Y_Q=Y_0R$ at the same s. This preserves the scalar good values at d and requires no integrality of Y there.

Consider the degree-nine forms
$$
             \mathscr H(v)=H(S_Q,T_Q),\qquad
             \mathscr G(v)=G(S_Q,T_Q)
$$
on V. Both are irreducible over $\mathbf Q$.

For an H-root t the plane $S=tT$ in the tangent hyperplane misses P, so its projection from P is a linear isomorphism onto the parameter plane. Its cubic section is the three distinct lines $Y_i=0$, indexed by the embeddings of D. Thus $S_Q-tT_Q$ is their product up to scale. These lines project to nine distinct lines as t varies. A repeated line for two t's would give $S_Q=T_Q=0$ on that line. The simultaneous base locus $F_2=F_3=0$ is finite by integrality. Away from it the repeated line would project to a finite set on the surface, impossible since its points represent different directions through P and $P$ itself is not in that set. The triples of H and D have independent rotations, so the nine lines form one orbit. This proves irreducibility of $\mathscr H$.

For each G-root the corresponding plane also misses P. Its cubic section has nonzero right hand side $T^3$ in the norm equation. If the linear trace constraint on that plane is proportional to T with nonzero coefficient, the curve is a split $E_b$ with $b\ne0$, smooth unless $b=1$. At $b=1$ there is just one ordinary node and it is irreducible, since a line and conic would have two intersections counting multiplicity and one transverse intersection is insufficient. With zero trace constraint the equation is the smooth trace-zero cubic. These three geometrically integral cubics again project isomorphically. They are distinct by the preceding finite-set argument and form one orbit. This proves irreducibility of $\mathscr G$.

## 3. Local avoidance of new content

Use a basis of the integral tangent hyperplane lattice over $\mathbf Z[(S_1\cup\{d\})^{-1}]$ starting with P. This exists because P is primitive outside $S_1\cup\{d\}$ by the construction of $(S_0,T_0)$. Clear any common factor of the tangent equation before taking the lattice. Away from d the coordinates and forms are integral in this basis. At places other than $S_1,q,r,d$, the good reduction argument above shows that $\mathscr H\mathscr G$ is a nonzero polynomial modulo each prime. For clarity, the projected map is dominant there since $F_2\ne0$ on the trace-zero tangent subspace and integrality of the tangent cubic makes $F_2,F_3$ relatively prime. The surface is not supported on either of the two binary zero sets. As the product degree is eighteen, there exists an integral direction giving both values units. The norm identity then gives integral unit Y-coordinates.

At q and r, where P reduces to an H-root t and just one coordinate, say $Y_{0,1}$, vanishes, the reduced tangent hyperplane reads $Y_1=c(S-tT)$ with c a unit. Indeed the derivative of H is nonzero at the simple root, and $Y_{0,2}Y_{0,3}\ne0$. The tangent section is the union
$$
 (S-tT)\left(cY_2Y_3-\frac{H(S,T)}{S-tT}\right)=0 .
$$
The second factor is a smooth quadric over the splitting field, by distinctness of the other H-roots. It contains P by the tangent formula for c. A general line through P in the tangent hyperplane meets the first plane only at P and projects onto this quadric by the displayed $Q(v)$. This is just projection of the quadric from P, so $\mathscr H\mathscr G$ is again a nonzero polynomial on directions. The same degree bound gives a unit choice over the residue field. This avoids introducing two unwanted strict H-primes.

At d take parameters near the tangent direction just constructed. The ratio $s_0$ has unit binary H,G values in primitive coordinates there, even if $Y_0$ has denominators. Both evaluated orders in the chosen scaling are multiples of three. The class x is locally zero. These facts persist in an open ball. All remaining old primes are handled by the local tangent prescriptions. Thus all prescribed balls are simultaneous requirements on one plane parameter v. In particular denominators at d have no effect on the sum (6).

## 4. A line with no unspecified fixed contents

Choose a rational direction $v_0$ integral outside $S_1\cup\{d\}$, matching the finite balls just constructed, with $\mathscr H(v_0)\mathscr G(v_0)\ne0$. Include q,r among the primes with prescribed good balls. Only finitely many other primes divide the product at $v_0$. At each of these require $v_0+v_1$ to give two units using the preceding local existence. Require $v_1$ integral away from the prescribed primes and sufficiently small at all prescribed finite places so $v_0+Nv_1$ stays in their balls for every integer N.

By Hilbert irreducibility with integral congruences choose $v_1$ with these properties such that the two polynomials
$$
              \mathscr H(v_0+Nv_1),\qquad
              \mathscr G(v_0+Nv_1)
$$
are both irreducible of degree nine, distinct up to scaling, with $T_Q$ not identically zero. For the generic assertion, invert N and change independent variables from $v_1$ to $v_0+Nv_1$. Each equation then defines an integral hypersurface, and neither has a factor N since both values at $v_0$ are nonzero. Distinctness and degree persist on a nonempty open set. The integral congruences amount to an affine substitution with nonzero determinant in the three free coordinates. The construction of $v_0,v_1$ ensures that at every unspecified prime at least one of $N=0,1$ gives both values units.

Finally apply the congruence sign adjustments of result.md for these two polynomials. The root fields now have odd degree nine, so every nontrivial quadratic character is negative on some element of each root stabilizer. Thus one can still arrange a simple-root auxiliary prime of the required negative sign, meeting neither the other polynomial nor $T_Q=0$ and avoiding all coefficients' exceptions. Refine the progression as needed. Such a prime contributes the unramified conditions of (2), and an H-prime of this sort has x locally zero. At any auxiliary G-prime the integral norm is a unit. The normalized polynomials have no common fixed prime divisor of their product by the unit choices above. Apply Schinzel to give two distinct large remaining prime factors of order one, avoiding the resultant and the leading and denominator exceptions. All unspecified places outside the H-primes have integral Y of unit norm, by the single scaling $Q(v_0+Nv_1)$. The scalar orders at d are still multiples of three and x vanishes there. This is exactly the claimed pair of conditions.

The proof uses an unconstrained norm equation only to control a cohomological entry. A point of Z itself need not meet the original trace condition. The latter is recovered by the Selmer argument in [primary.md](primary.md).
