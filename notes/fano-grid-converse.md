# A converse to the contact grid criterion and a generic Brauer obstruction

Research note, 22 December 2026. This supplements fano-gale-transverse.md. Part 1 is a geometric converse. Part 2 eliminates the first two alternatives there for the homogeneous lattice $3I$. Part 3 rules out a section of the resulting **generic grid model** over its stated field. The transfer to a given moduli cover requires checking the field extension, and the generic obstruction does not by itself give an arithmetic obstruction at locally soluble specializations.

## 1. A contact grid gives an elliptic quotient of norm three

Work over $\mathbf C$. In the four-space of polynomials $P(T)$ of degree at most three, suppose the surface
\[
 X:\quad F(P)=\prod_iP(u_i)-t\prod_j P(v_j)=0
\]
is smooth, $t\ne0$, and the triples are roots of
\[
 T^3-3bT-a,\qquad T^3-3bT-c
\]
with all six parameters distinct. Take the cyclic cubic threefold $Y:F(P)=w^3$, its Fano surface $S$ and its principally polarized intermediate Jacobian $J$.

**Proposition.** $J$ has a primitive majority elliptic axis of norm three. The adjoint map $S\to E$ has a fibre through exactly the nine deck-fixed lines of this grid.

Take the plane section $C$ of $X$ given by $\deg P\le2$, and the curve $D$ in the projective three-space with coordinates $(P,w)$ given by
\[
              P\in C,\qquad w^3=(a-c)\prod_i P(u_i).
\]
This is a complete intersection of cubics. The two products on the plane meet transversely in nine points, namely
\[
                      P_{ij}(T)=(T-u_i)(T-v_j).
\]
Indeed the other four factors are nonzero there and the two linear factors are independent. In particular each point is smooth on $C$, and the product cuts it simply there. Every component of $C$ meets this product by Bézout, as no component is shared with it, so $C$ is reduced. A component of degree $d$ contains exactly $3d$ of these points. Its inverse image is irreducible since the cubic-root function has simple zeros there. Thus $D$ is reduced, and it is connected since the plane components meet and the full inverse images include all preimages of any common point.

There is a closed immersion $D\to S$ sending $(P,w)$ to the line spanned by $(P,0)$ and $(TP,w)$. Indeed
\[
       F((X+YT)P)=Y^3(a-c)\prod_iP(u_i)
\]
using the common first two symmetric functions. In the Plücker coordinates of the map the entries of $P\wedge TP$ form a basis of the six quadrics in the three coefficients of $P$, and the other entries include $w$ times each coefficient of $P$. They give an embedding on every chart with a chosen coefficient nonzero. The fixed points of the deck action on $D$ are just the nine lines specified, corresponding to $w=0$. The Plücker bundle on $S$ is $K_S$ by adjunction on the Grassmannian, and it restricts to $\mathcal O_D(2)=\omega_D$ by the equations just given. Hence $D^2=0$ and $K_S D=18$.

### The tangent calculation

We use the Abel--Jacobi identification for the Fano surface as in [Clemens--Griffiths](https://publications.ias.edu/sites/default/files/intermediatejacobian.pdf). For the linear form $L$ extracting the $T^2$ coefficient of $P$ in the ambient five-space, take the holomorphic one-form $\alpha$ on $S$ corresponding to the image of $L$ in $H^1(Y,\Omega_Y^2)$ by the normal boundary
\[
    0\longrightarrow T_Y(-2)\longrightarrow
    T_{\mathbf P^4}|_Y(-2)\longrightarrow\mathcal O_Y(1)
                          \longrightarrow0.
\]
Here $T_Y(-2)=\Omega_Y^2$ by adjunction after choosing a volume form. We detail the computation to distinguish the actual tangent identification from simply selecting a point on the fixed line.

At a line $\ell$, to pair this form with a deformation $\delta\in H^0(N_{\ell/Y})$, restrict the class to $\ell$, project to $H^1(\ell,N_{\ell/Y}(-2))$, and pair with $\delta$ by exterior product and trace in $H^1(\ell,\mathcal O(-2))$. This is the differential of the Abel--Jacobi integral. Indeed on a differentiable family of parametrized lines its value is the integral over $\ell$ of the contraction of a closed $(2,1)$-representative with the velocity field, by integrating over the swept three-chain and differentiating. Tangential changes have no effect. In Dolbeault notation the holomorphic velocity leaves precisely one tangent and one normal argument of the two-form. Via $\Omega_Y^2=T_Y\otimes K_Y$, this is projection to the normal bundle and the exterior pairing just described, using $\det N_{\ell/Y}=\mathcal O$. Projection of the boundary class is the boundary of $L|_\ell$ for the twisted normal sequence of $\ell$ in $Y$ in $\mathbf P^4$ by functoriality.

At $P=P_{ij}$ write $\ell$ in coordinates $(X+YT)P$, using $X,Y$ now for scalar coordinates. Two normal coordinates are the evaluations at $u_i,v_j$ and the third is $w$. Up to nonzero constants the normal quadrics are
\[
     q_1=X^2-u_iXY+(u_i^2-3b)Y^2,\quad
     q_2=X^2-v_jXY+(v_j^2-3b)Y^2,\quad 0 .
\]
They have no common zero by distinctness. Therefore the normal bundle splits as $\mathcal O(-1)\oplus\mathcal O(1)$ from the first two entries and the $w$ direction. The boundary class is in $H^1(\mathcal O(-3))$ from
\[
  0\longrightarrow \mathcal O(-3)\longrightarrow\mathcal O(-1)^2
                   \xrightarrow{(q_1,q_2)}\mathcal O(1)\longrightarrow0.
\]
Pairing with $\delta=w'\,\partial_w$ for a linear $w'$ is zero precisely when $(L|_\ell)w'$ is in the span of $q_1,q_2$. This follows by multiplying this sequence by $w'$ into the sequence twisted up by one and taking its boundary map.

The tangent to $D$ at this point is the variation $w'=Y$, since $w$ is the local parameter and the plane coordinates vary only in order three. Now $L|_\ell=X-(u_i+v_j)Y$, so that
\[
        (L|_\ell)Y=(q_1-q_2)/(v_j-u_i).
\]
Thus the differential pulls back to zero at each of the nine points. It is nonzero as a cotangent vector of $S$ at each of them. Otherwise the pencil spanned by the two normal quadrics would consist of multiples of $L|_\ell$, contrary to the absence of a common zero.

The one-form is an eigenform for the deck transformation because its defining linear form has this property, and the chosen volume form only shifts the character. Its eigenvalue is $\zeta$ for $w\mapsto\zeta w$, since the whole tangent space at any fixed line is the space of $w'$ variations. At a fixed point a nonzero differential on the normalization of $D$ of this character can vanish only to order divisible by three, by the power series in $w$. On a component above a degree-$d$ component of $C$ there are $3d$ fixed points, so a nonzero restriction has at least $9d$ zeros with multiplicities. On that normalization the canonical degree is at most $6d$ by Riemann--Hurwitz, since the normalized plane component has genus at most one and the only branch points are the $3d$ just listed. Consequently the one-form pulls back to zero on all components of $D$.

### From the one-form to the quotient

The abelian subvariety generated by differences from the connected curve $D$ is proper, since the corresponding invariant form annihilates it. Equivalently take the sum of the images of the Jacobians of the normalizations. It is deck-stable. In the quotient the image of $S$ cannot be a surface, since the pullback of an ample divisor would have positive square and be orthogonal to the nonzero class $D$ of square zero, contrary to the Hodge index theorem. There is no map of $S$ onto a curve of genus at least two. Indeed the wedge of two independent invariant one-forms cannot vanish on $S$, by positivity of the integral of the product with its conjugate against the minimal class $\Theta^3/3!$ of $S$ in $J$, and all holomorphic one-forms on $S$ are invariant restrictions. Hence the quotient is elliptic since $S$ generates $J$, and the corresponding map $f:S\to E$ has connected fibres. For the latter assertion a nontrivial Stein factor would give an elliptic curve mapping by an isogeny of degree greater than one to $E$, contradicting connectedness of the kernel on $J$ by the Albanese property.

The fibre containing $D$ is $mD$ by the negative semidefinite intersection form of a connected fibre, whose radical is generated by the whole fibre. Indeed $D^2=0$ and $D$ is reduced. Since $\alpha$ comes from $E$ and is nonzero at the nine points even as an ambient cotangent vector, $m=1$. The elliptic action has the majority character already computed. If the norm of the polarization-adjoint embedding $E\hookrightarrow J$ is $n$, then
\[
             18=K_S D=\tfrac32\Theta|_S D=6n.
\]
For the incidence and intersection formulae see also [Roulleau, proof of Theorem 15, pp. 12--13](https://arxiv.org/pdf/1001.4853#page=12), where the calculation of these two identities uses the general Fano class and canonical class formulae. Explicitly the rank-one Hermitian form pulled back from a point of $E$ has trace $n$ relative to the principal polarization, so its product with $\Theta^4/4!$ integrates to $n$. This proves the proposition including primitivity by connectedness of the quotient kernel.

## 2. Which of the three Gale alternatives can occur?

Assume the hypotheses of fano-gale-transverse.md, including the genuine homogeneous part having lattice $3I$ with the two indicated axes, both linearly independent Kummer classes $[u],[r]$, and nonzero normalized first-grid parameter $b$. Recall the three parameters $U,C,R$ and put $r=R^3,c=C^3,u=U^3,x=C/R^2,h=RC$. In this part $C$ denotes the parameter, not the curve.

**Claim.** Only alternative (III) in (4) of that file is possible. In particular the pole denominator is $h(h+2)x^2-(2h+1)$.

Indeed in either (I) or (II) the equation still holds when $C$ is replaced by $\zeta C$ or $\zeta^2 C$. These operations change neither the surface nor its first grid. They reindex the $v_j$ and $W_j$. The second grid in that file consists of the three lines of $Z_0=0$, the three lines $\ell_{23}(s,s)$ and the three lines $\ell_{31}(s,s)$. Replacing $C$ by $\zeta C$ in the displayed equations for the grid produces instead the lines of $Z_0=0$ together with $\ell_{23}(s-1,s)$ and $\ell_{31}(s,s-1)$. Indeed the matching $j=i-s$ is replaced by $j=i-s+1$, and $j=-i-s$ by $j=-i-s+1$. This is again a tritangent grid by the incidence labels or directly by the equations.

The factorization in §4 of that file now gives the cube-in-pencil equation (3) for this new grid as well. No denominator used in that calculation vanishes. In particular a shifted equality $C=R^2U$ or $CU=R^2$ would give $x^3=u$ or $x^3=u^{-1}$, contrary to $[u]\ne0$ over the grid field. The other exclusions follow from distinctness of all three disjoint triples, none containing a repeated root. For clarity the six Gale parameters are distinct for any such grid on this surface. A coincident pair in the relation columns would amount to dependence of the other four plane forms. Two row and two column planes through a point force singularity by the product equation, while three of one type and one of the other give three lines of a tritangent section through one point, an Eckardt point, already excluded in fano-hecke-three.md §3.

A pencil of two such disjoint triples containing a cube admits a projective coordinate in which the two binary cubics are monic and differ by a constant. Send the root of the cube to infinity, then translate away the quadratic coefficient. The relation columns for the plane forms can now be taken to be multiples of $(1,t_i)$ for these six affine parameters. Rescale the forms so that their two relations are the Lagrange relations for evaluating cubics at these six points. This identifies the ambient vector space with the four-space of cubics as in Part 1, since the relations have rank two. The product coefficients are changed only by nonzero scalars.

Thus the extra grid gives a third primitive norm-three majority elliptic axis. Indeed each pair among the three grids shares three fixed lines and has different sets of nine fixed lines. Maps from the same axis differ by an isomorphism and translation of the elliptic target, so their fibres would coincide or be disjoint. This is impossible for these three grids. But the only norm-three directions of the lattice $3I$ are its two coordinate axes, proving the claim.

## 3. A Brauer obstruction on the generic grid model

The following direct norm calculation works over any characteristic-zero field $K$ containing $\mu_3$ over which $R,C,u$ are defined, $u$ a noncube. Write $K'=K(U)$ with $U^3=u$. Use the notation of §2 of fano-gale-transverse.md:
\[
 \sum Z_i=\sum W_j,\quad\sum u_iZ_i=\sum v_jW_j,\quad
 \prod Z_i=\theta\prod W_j,\qquad
           \theta=\frac{d-b_0}{d-a}.
\]
Here $Z_i=P(u_i)/U_0'(u_i)$ are conjugate, $W_j=P(v_j)/V_0'(v_j)$ rational, $a=u+1/u,\ b_0=c+1/c,\ d=r+1/r$ and $U_0,V_0$ are the depressed monic cubics with linear coefficient $-3$ and constant terms $-a,-b_0$. In particular we are working on the indicated descended grid model. All usual open conditions on the three triples are in force.

A rational point forces every cross ratio
\[
          \frac{(r_s-v_j)(r_{s'}-v_{j'})}
               {(r_s-v_{j'})(r_{s'}-v_j)}
\]
to be a norm from $K'$. To see it, put $Z_i'=(r_s-u_i)Z_i$, $W_j'=(r_s-v_j)W_j$. Their sums and products agree. None is zero, since one zero forces all three conjugate entries to vanish, and then the two linear relations and at least one zero among the $W_j$ force all entries to vanish. Subtracting the monic cubics for these two triples gives
\[
           \prod_i(Z_i'-W_j')=
                  (\sigma_2(W')-\sigma_2(Z'))W_j'.
\]
The coefficient is nonzero. Otherwise the conjugate triple equals the split triple as a multiset, so all entries in both triples are the same scalar $A$. Then $(r_s-T)P(T)-3A(T^2-1)$ has six distinct roots and degree at most four. Vanishing identically is impossible by $r_s\ne\pm1$. Taking ratios first in $j$ and then in $s$ gives the norm assertion.

For $(s,s',j,j')=(0,1,0,1)$, putting $t=C/R$ and $h=RC$, the class of this cross ratio modulo cubes is
\[
                       \left[\frac{h^3-1}{1-t^3}\right] .
\]
Indeed $r_s-v_j=(R\zeta^s-C\zeta^j)(1-1/(h\zeta^{s+j}))$, and the first factors contribute $(1-t)^3/(1-t^3)$ while the second contribute $(1-h^{-3})/(1-\zeta^2/h)^3$.

Now take $R,C$ independent variables over $\mathbf C$ and $u+u^{-1}=a$ with $a$ given by (III). There is a simple pole of $a$ above
\[
             (h+2)t^3-(2h+1)=0
\]
because $h x^2=t^3$, so this is the denominator in Part 2, and the numerator is generically nonzero there as checked in the Gale note. Equivalently one may work first in $\mathbf C(t,h)$ and then adjoin $R^2=h/t$. Along the divisor $h=(2t^3-1)/(2-t^3)$ this quadratic extension is unramified and its residue degree is at most two. In the completion $u$ can be chosen with order one or minus one by Hensel's lemma applied to $u+1/u=a$. Thus $K'/K$ is totally ramified there. The cross ratio is a unit whose residue class is
\[
       [-(h+2)(h^2+h+1)] = [t^6-t^3+1]
\]
after substitution, since the constant factor and the denominator $(2-t^3)^3$ are cubes. This is a noncube by its simple roots in $\mathbf C(t)$, and remains so in a quadratic extension. A unit norm in a totally ramified cyclic cubic extension must have cube residue. Hence the surface over the generic field $\mathbf C(R,C,u)$ has no point. Equivalently its cyclic-algebra obstruction is nonzero there, and it remains nonzero over every extension of degree prime to three by restriction and corestriction.
