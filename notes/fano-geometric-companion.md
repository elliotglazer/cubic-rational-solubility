# Geometric source of a second Kummer class in the proper fourfold case

Argument for audit, 22 December. It uses the first self-dual neighbour, **without** splitting the fourfold off as a polarized abelian variety. This matters at primes inert in the Eisenstein field. Arithmetic control of the resulting twist parameter is a separate problem.

## 1. The neighbour yields a smooth cyclic threefold

Use fano-grid-algebra §§1–2, in its proper case. Thus $K=k(\mu_3)$ and the CM-linear rational endomorphism algebra over $K$ consists of two copies of $\mathbf Q(\mu_3)$ with orthogonal Tate factors $W$ and $E$ of dimensions four and one. Take the lattice $T_1$ in that note. It is Galois stable, self-dual for the starting alternating form and CM-stable. It has trivial residual action over $K$. The projector onto $E$ does **not** preserve $T_1$, since the primitive generator $w$ of that line in $T_1$ has norm of valuation at least one at three and pairs to a unit with $u$.

Realize $T_1$ by a principally polarized, $k$-isogenous variety $B$ with $\mu_3$ action over $k$. More explicitly if $T_0$ denotes the original Tate lattice, choose $a$ such that $T_0\subset3^{-a}T_1\subset3^{-2a}T_0$. Quotient by the finite $k$-subgroup $3^{-a}T_1/T_0$. The original polarization times $3^{2a}$ induces a principal polarization on the quotient. Indeed the subgroup is maximal isotropic in $T_0/3^{2a}$ in the torsion realization, by self-duality of $T_1$. Equivalently the alternating form multiplied by $3^{2a}$ is unimodular on $3^{-a}T_1$ and unchanged up to a unit elsewhere. The principal polarization is defined over $k$ as a homomorphism since the original one is. The deck action preserves it.


The polarized variety $B$ is geometrically indecomposable. In the unique geometric factorization of a principally polarized variety into indecomposables, a deck permutation of order three of three factors would supply a fixed vector in first homology, impossible. Thus all factors inherit the action. Its Hodge signature is $(4,1)$, up to interchanging the embeddings, so there is just one factor with nonzero minority multiplicity. Its projection is fixed by $G_K$ and commutes with $\mu_3$. Any nontrivial such projector is the $W$ or $E$ projector by the rational algebra calculation. Both fail integrality on $T_1$.

Use the geometric image statement of [Achter, Arithmetic Torelli maps for cubic surfaces and threefolds, §5, esp. Corollaries 5.8–5.9](https://www.math.colostate.edu/~achter/math/cubmod0912.pdf#page=22). An indecomposable principally polarized Eisenstein fivefold of signature $(4,1)$ is the intermediate Jacobian of a smooth cyclic cubic threefold, with designated deck action. This use is only over an algebraic closure, so it does not need a stack equivalence on non-closed fields.

Here are details of descent. The threefold is reconstructed in $\mathbf P(\operatorname{Lie} B)$ by the [projectivized tangent cone](https://purehost.bath.ac.uk/ws/portalfiles/portal/373426370/Prym_varieties_and_cubic_threefolds_over_Z.pdf#page=111) (Proposition 4.4.24) to the theta divisor at its unique triple point, translated to the origin. Thus it is defined over $k$ irrespective of a choice of theta translate. The $\mu_3$ action on the projective space has a fixed hyperplane and a complementary fixed point, with distinct weights and both defined over $k$. In adapted coordinates the resulting threefold is
$$
                     Y:\ G(x)=c z^3,
$$
$c\ne0$, with smooth cubic branch surface $X':G=0$. Indeed geometrically these are the cyclic threefold coordinates. For the codomain $B$ the Albanese of the Fano surface of this $Y$ may be a quadratic twist, discussed next.


Fix a geometric polarized isomorphism of the Albanese to $B$ inducing that identification of tangent cones. Its conjugates differ by automorphisms acting trivially on the projectivized tangent space. Such automorphisms are scalars $\pm1$. Here is an elementary exclusion of extra scalars in this setting. An automorphism with scalar derivative $u$ is determined by that derivative in characteristic zero. It has finite order since it preserves the polarization. Its rational characteristic polynomial on homology is $(T-u)^5(T-\bar u)^5$, so $u$ is a root of unity of order dividing four or six. The automorphism is defined over $k(\mu_{12})$ and commutes with the deck action, by comparing derivatives. The Tate image of $G_K$ on $T_1$ is pro-three because it is trivial modulo $\lambda$. Therefore passage to $k(\mu_{12})$ does not change it. By the rational centralizer computation this automorphism lies in $\mathbf Q(\mu_3)\oplus\mathbf Q(\mu_3)$. Its coordinates are sixth roots of unity. The two coordinates must coincide, since a difference of distinct sixth roots has $\lambda$-valuation at most one, while the $E$ projector has denominator $\lambda^{2n}$ with $n\ge1$ by fano-grid-algebra §2. Equal coordinates give a scalar derivative only for $\pm1$, since both deck eigenvalues occur. Consequently the comparison is over $k$ up to a quadratic character $\xi$. The comparison respects the designated deck action, hence transports every cubic scalar twist. We can kill $\xi$ by a quadratic extension if $\xi\notin\{1,\chi\}$ without adjoining $\mu_3$. If $\xi=\chi$, retain it and use the known Kummer in the opposite sign instead.

On the branch surface $X'$ the 27 lines are all defined over $K$. Indeed $B[\lambda]$ has trivial action over $K$ and hence the action on the explicit line-difference module of fano-ambient §2 is scalar over $K$. Its projective Weyl action is faithful. For a direct check, an element acting projectively trivially fixes every root up to sign in $M/3M^\vee$. The 36 projective root directions are distinct, as follows from the root coordinates or the squared norm test below. Thus it fixes the projective simple roots in the lattice too, and connectedness of the Dynkin diagram gives $1$ or $-1$. The latter is not Weyl, since $M^\vee/M$ has order three and every reflection acts trivially there.


For the norm check, switch $E_6$ to the positive form. Observe that a nonzero element of the discriminant group has norm $4/3\bmod 2\mathbf Z$ (compute on $L-h/3$ for a line $L$ in the original negative lattice). Thus $9(a,a)\ge12$ for a nonintegral weight, and $\ge18$ for an integral one. Differences of two roots have norm at most eight. This proves the projective assertion.

It follows that the action on the 27 lines factors through $\operatorname{Gal}(K/k)$, hence a line $\ell$ is defined over $k$ because 27 is odd. This is a line on the **new** surface $X'$, and makes no assertion about the starting surface.


## 2. A one-parameter supply of known points

The following calculation is also the geometry behind the sixfold cover of [Matsumoto–Terasoma](https://arxiv.org/abs/math/0008024). We allow Eckardt points on $\ell$.

Write $\ell$ in $X'$ as $x_2=x_3=0$. Set $X=(x_0,x_1)$ and write the pencil of planes through it as $(x_2,x_3)=y(a,b)$. In such a plane the cubic factors as
$$
       G(X,ya,yb)=y\, Q_{a,b}(X,y),
$$
where $Q$ has symmetric matrix $\mathcal Q(a,b)$ with coefficient degrees $1,2,3$ in the top two-by-two block, mixed column, and last entry. The binary quintic $\Delta(a,b)=\det\mathcal Q(a,b)$ has five simple geometric roots. Indeed the conic bundle has exactly the five tritangent planes through $\ell$ as singular fibres. Alternatively each tritangent pair of the ten incident lines gives a different zero and general fibres are smooth by Bertini. No double plane line can occur on a smooth cubic surface, since that would make the tangent plane constant all along a line, contrary to the base-point-free pencil of binary quadratics obtained on that line.

For $p\in\ell$ the unique $(a,b)$ satisfying $Q_{a,b}(p,0)=0$ is the tangent-plane map $\pi:\ell\to\mathbf P^1$, of degree two by that same pencil. Take the binary quadratic representative $(a(p),b(p))$. In an affine chart $p=(1,h)$ choose $q=(0,1)$ and use the basis $p,q,y$ for the plane coordinates. The matrix of $Q$ becomes
$$
                \begin{pmatrix}
                 0& r&s\\r&A&B\\s&B&C
                \end{pmatrix}.
$$
Here $r=r(h)$ is proportional to the Wronskian of the pencil, a binary quadratic homogenized in $p$, vanishing simply at the two ramification points of $\pi$.


The tangent line to the residual conic, parametrized by $(x,-s y/r,y)$, has
$$
      G=-\Delta(a(p),b(p))\,y^3/r(p)^2 .
$$
Consequently for
$$
                 t(p)=-c^{-1}r(p)\,\Delta(a(p),b(p))                         \tag{1}
$$
we have a rational line on $Y_{t(p)}:G=c t(p) z^3$, by putting $z=y/r(p)$. The parameter is a homogeneous degree-twelve binary form modulo cubes. The difference with $\ell$ gives a point on $B^{\xi}_{t(p)}$ over $k$.

Let $e$ be the number of Eckardt points on $\ell$, at most two. At each such point a ramification root and a double pullback root coalesce, giving a triple power in (1) which can be removed. All other roots are simple. Thus the effective polynomial has $12-3e$ distinct geometric roots, consisting of the $2(5-e)$ intersections of $\ell$ with the nonconcurrent pairs of incident lines, all rational over $K$, and $2-e$ remaining ramification points defined together over $k$. This counts homogeneous roots, so $p=\infty$ can always be moved away from them. In particular $(1)$ is not a cube over $\bar k(\ell)$.


After adjoining $\sqrt[3]{t(p)}$ the point gives a morphism from the smooth completed parameter curve to the fixed $B^\xi$. It has nonconstant projection on $W$. In fact at a simple pullback root of $\Delta$ away from the two ramification points, the line specializes to the incident line $L$ through that point on $X'$. Take three such lines from different tritangent planes, possible since $5-e\ge3$. They are pairwise skew because distinct planes meet only in $\ell$ and their intersection points there are distinct. Their two differences with the first line are independent in $B[\lambda]$ by the root-direction calculation in §1 and fano-ambient §2. If the map to the abelian quotient by $E$ were constant, both differences would be in $E[\lambda]$, of dimension one. This contradiction proves the assertion.

It follows that **all but finitely many** $p\in\ell(k)$ provide a point nontorsion in the quotient by $E$. Indeed over extensions of $k$ of degree at most three the fixed quotient abelian variety has only finitely many torsion points, e.g. by Northcott and comparison of a symmetric ample height with the canonical height. Each has finite preimage under the nonconstant morphism. The same argument works for any bounded-degree parameter. The projected point, or any nonzero integral multiple transferring it to a prescribed isogenous lattice of $W$, is a genuine rank contribution.

### Limits

This supplies a geometric source of an additional rank contribution independently of the Hermitian determinant. It does not assert the marked class is independent of that contribution, nor that the extra class specializes primitively in the desired lattice. It does not solve the arithmetic problem of simultaneously imposing an arbitrary jet construction on $t(p)$. Choosing the old prime slots of a jet freely and then forcing (1) by auxiliary primes would require an argument controlling all higher symbols involving those additional primes.

