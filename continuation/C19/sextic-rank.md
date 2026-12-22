# Quantitative consequence and sextic rank growth

Let $X/\mathbb Q$ be a smooth cubic surface with a rational point. Write $A=J_1$, $K=\mathbb Q(\mu_3)$, $F_3'=\mathbb Q_3(\mu_3)$. Using the Fano geometry in `paper/mastergeo.tex` and the constructions of [the conductor note](conductor.md), for every fixed $0<\epsilon<1/3$ and all sufficiently large real $B$ there are
$$
 \gg_{X,\epsilon} \frac{B^{(1-\epsilon)/90}}{\log B}
$$
**jointly linearly disjoint sextic fields** $E_i/\mathbb Q$ of absolute discriminant at most $B$ with the following properties.

* $E_i=H_i(\sqrt[3]{t_i})$ for a quadratic $H_i$. On $F(x)=t_i z^3$ there is a line defined over $H_i$, and $J_{t_i}(H_i)$ has positive rank.
* $A(E_i)$ contains a point $P_i$ of infinite order independent of $A(\mathbb Q)$. The points for all these fields are independent modulo $A(\mathbb Q)$. In particular
$$
 \operatorname{rank} A(E_1\cdots E_n)\ge \operatorname{rank} A(\mathbb Q)+n.
$$
* Their normal closures $L_i=K H_i(\sqrt[3]{t_i},\sqrt[3]{\bar t_i})$ are jointly linearly disjoint over $K$, with $\operatorname{Gal}(L_i/K)\simeq (C_3)^2\rtimes C_2$ acting by exchange. Over their compositum the corresponding rank gain from $A(K)$ is at least $4n$.
* The number of ramified primes per field outside a computable finite set is bounded by a constant depending only on $\epsilon$. The same quantitative construction allows finitely many fixed local point neighborhoods away from the excluded set, with constants in the count then depending on those neighborhoods. The double implication for existence of the lines uses only intersection with $z=0$ and descent of a quadratic point. I do not assert the converse for rank growth alone.

For example $\epsilon=1/10$ gives exponent $1/100$. Section 5 improves this to $1/50$ if the independence requirement is imposed on the sextics and relaxed for their normal closures. The proof supplies no effective threshold independent of the height of a starting point.

## 1. A fixed binary form with two sets of simple roots

By [the avoidance argument](conductor.md) choose a **single** rational $Q$ such that its tangent map $Y(x)=T_Q(x e_1+e_2)$ gives two polynomials
$$
 h_0(x)=h(Y(x)),\qquad r_0(x)=r(Y(x))
$$
of respective degrees $12,27$, with disjoint simple roots. Denominators can be cleared by primes in the fixed exclusions $S$, retaining the original rational values when referring to square or cube classes. The product $g$ has degree $39$ and is a nonzero polynomial modulo every prime outside $S$ and any fixed prescribed places. We justify the extra genericity here.

The tangent plane of a general $Q$ cuts $X$ in an irreducible cubic with a node at $Q$, normalized by its tangent parametrization. For $Q$ off the lines the two homogeneous cubic parameters give a base-point-free map to that plane cubic, since a common zero would yield a line through $Q$ in $X$. It is birational by projection from $Q$. The nodal assertion holds off $h=0$. Its plane avoids the finite set of intersections among the 27 lines, the branch curve's singular points, and the points where branch curve and lines meet. Indeed for a fixed $x$ the condition $l_Q(x)=0$ is a proper polar-quadric section. Each line then gives a distinct simple intersection.

The quartic branch section has no line component and is reduced, by the tangent-plane and simple-discriminant arguments of [bounded-support.md](bounded-support.md). The general tangent plane of $X$ is transverse to its smooth points. To see this, at a general point $x$ of any irreducible branch component $C$, the tangent line $T_xC$ is not contained in $X$ since there are finitely many contained lines. The pencil of planes through $T_xC$ has finite base locus on $X$. A general member is smooth away from that locus by Bertini and can avoid being the tangent plane at any of the finitely many base points. Thus only finitely many members are tangent to $X$. Each such plane is tangent at finitely many points because no plane section has a multiple line. Varying $x$ gives a locus of dimension at most one for these $Q$. Exceptional $x$ with $T_x C\subset X$ are finite and contribute at most one-dimensional loci too. This proves transversality for a general $Q$. The normalization is an isomorphism over all these intersections because $Q$ avoids the branch and the lines.

The avoidance construction permits an extra dense generic open on $Q$, since the first endpoint of the parameter line can meet it and only finitely many line parameters then need exclusion. Change the integral direction basis unimodularly to put the point at infinity away from the finitely many roots. For fixed local conditions one can also arrange that the specified projective direction parameters at all these places lie in the integral affine chart. Choose a primitive first vector avoiding their finitely many forbidden residues projectively and the finitely many global roots, then complete it to a basis. For example the vectors $(1,m)$ allow this by CRT and avoidance of finitely many integers. The prescribed open conditions are then given by one fixed progression on $x$.

## 2. Two private primes in a short lattice

Return to the homogeneous binary forms $h_0(u,v),r_0(u,v)$ of degrees $12,27$ before dehomogenizing. Let $T$ be large and put
$$
 L=T^{1-\epsilon},\qquad Y_*=T^{1-3\epsilon/2}.
$$
Choose two disjoint sets of primes $p,q$ in $[L/2,L]$, each of cardinality $\gg_{X,Q}L/\log L$, splitting in a fixed finite Galois extension containing $K$, the lines of $X$, and the roots of both polynomials. This is possible by Chebotarev. Exclude the finitely many primes of bad reduction of the polynomials, leading coefficients, discriminants and resultant, and any fixed local places. Choose one root $a_p$ of $r_0(x,1)$ modulo each $p$, and one root $b_q$ of $h_0(x,1)$ modulo each $q$. For a pair consider the lattice of determinant $pq$
$$
 \Lambda_{pq}=\{(u,v)\in\mathbb Z^2:u\equiv a_pv\bmod p,\quad
                                      u\equiv b_qv\bmod q\}.
$$

All but $O_{X,Q,\epsilon}(Y_*^2)$ pairs have no nonzero lattice vector of Euclidean length at most $Y_*$. Indeed a fixed vector of that size with both form values nonzero accounts for $O(1)$ pairs, since the values have polynomial size in $T$, are respectively divisible by $q,p$, and both primes have size comparable to $L$. If one value is zero the vector is a multiple of one of finitely many primitive rational root vectors. The other form is nonzero on each such primitive vector and the multiplying integer has absolute value $O(Y_*)=o(L)$. Thus no such pair occurs for sufficiently large $T$. As $Y_*^2=o((L/\log L)^2)$, greedy matching gives $\gg_{X,Q,\epsilon} L/\log L$ good pairs with pairwise distinct primes. Each selected edge discards at most twice the size of the larger prime set, and one may take the two prime sets of equal size.

By the two-dimensional successive minima bound each good lattice has an integral basis matrix $D_{pq}$ with column lengths at most $C L^2/Y_*=C T^{1-\epsilon/2}$, for an absolute $C$. For example, choose a primitive shortest vector, extend it to a basis, and reduce the parallel projection of the other vector to at most half the shortest length. Its perpendicular projection has length equal to the determinant divided by the shortest length, and the shortest length is $O(L)$ by Minkowski. Set $U=\lfloor T^{\epsilon/2}/(4C)\rfloor$. Vectors $(u,v)=D_{pq}(a,b)$ with $1\le a,b\le U$ have size at most $T$. If there are fixed local conditions on the parameters, impose one progression in $a,b$ modulo the fixed modulus, possible because the determinant is coprime to that modulus.

Sieve the product $g(u,v)=h_0(u,v)r_0(u,v)$ over this box, excluding the old fixed places, up to
$$
 z=U^{1/(4D_0)},\qquad D_0=120\cdot39+6.
$$
Both $p,q$ exceed $z$. At each sieved prime the change of coordinates is invertible and the polynomial is nonzero modulo that prime. The proof of Section 4 of [bounded-support.md](bounded-support.md) gives $\gg U^2/(\log U)^{C_1}$ surviving parameter pairs for a fixed $C_1$, uniformly in the lattice. Indeed the density bounds and the box error only use the degree and the fixed progression modulus. A fixed progression multiplies the individual residue-count error by at most a fixed constant. The size bound on the value uses the original variables of size at most $T$, giving $|g(u,v)|\ll_{X,Q} T^{39}$. Consequently the number of its prime factors outside the fixed set is bounded by a constant depending on $\epsilon$, with multiplicity. The values are nonzero since a zero is removed by every sieved prime.

Enforce exact valuation one at the two private primes. Exclude $v=0\bmod p$ and $v=0\bmod q$. For the simple root $a_p$ let $\tilde a_p$ be a lift of that root modulo $p^2$ solving the same polynomial modulo $p^2$. Exclude also
$$
 \frac{u-\tilde a_p v}{p}=0\bmod p ,
$$
and the corresponding equation for $q,\tilde b_q$. These are four proper linear conditions on $a,b$ modulo their respective primes. For the first type the lattice contains vectors with $v=1$. For the second type a trivial functional would make the determinant divisible by $p^2$ or $q^2$. Since $U<\min(p,q)$, each forbidden condition removes $O(U)$ pairs, negligible compared with the sieve lower bound. The same estimate allows avoiding any fixed finite set of projective parameter values. The simple-root formula now gives
$$
 v_p(r_0)=1,\quad v_p(h_0)=0,\qquad
 v_q(h_0)=1,\quad v_q(r_0)=0 .
$$
The first direction field splits at $p$ since the point specializes to a rational line and has distinct directions. At $q$ the quadratic field is ramified. The output vector is primitive at both primes by homogeneity.

Choose one surviving vector for every good matched pair. To ensure the private primes of any one do not occur for the others, direct an edge $i\to j$ when $i\ne j$ and $p_j q_j$ shares a prime with $g(u_i,v_i)$. The outdegree is bounded by a constant depending only on $\epsilon$, since $|g|\ll T^{39}$ and the marked primes are pairwise distinct and at least $L/2$. Every induced undirected subgraph has bounded average degree, so greedy deletion of a vertex of bounded degree together with its neighbors leaves an independent set of a fixed positive fraction of all vertices. Keep this independent set, still of size $\gg_{X,Q,\epsilon} T^{1-\epsilon}/\log T$.

Take $H_i$ the resulting quadratic field and $t_i$ the direction parameter, which may be chosen integral by Section 2 of [conductor.md](conductor.md). Off the fixed set all ramification of $L_i$ is supported on $g(u_i,v_i)$, by the local resultant inequality and the fact that a Kummer extension by a unit is unramified away from three. Dividing the output vector by its gcd only decreases the two valuations, and at the marked primes no division occurs. The correction by a cube does not change the fields. At the two places of $H_i$ over $p_i$ the valuations of $t_i$ modulo three are $1,0$ in some order, by the same local formula and $v_{p_i}(r_0)=1$. These are reversed for $\bar t_i$.

## 3. Degree, discriminant, and independence

Let $M$ be the compositum of $K$ and any preceding $L_j$. It is unramified at $p_i,q_i$. Ramification at $q_i$ gives $[M H_i:M]=2$. The two valuation patterns at $p_i$ remain independent modulo three over $M H_i$, since that field is unramified there. Kummer theory gives $[M L_i:M H_i]=9$. This proves the joint linear disjointness over $K$. The normal closure is as stated since it contains both conjugate cubic roots and $\mu_3$, and the involution of $H_i/\mathbb Q$ has a lift over $K$ exchanging the two chosen roots. The independence of the Kummer classes gives no relation preventing this exchange.

Each $E_i=H_i(\sqrt[3]{t_i})$ has degree six and $[K E_i:K]=6$ by the same calculation. Thus $[K E_1\cdots E_n:K]=6^n$. The degree of the compositum of the $E_i$ over $\mathbb Q$ is at least this and at most $6^n$, proving joint disjointness. Use the relative discriminant formula
$$
 |\operatorname{disc}(E_i)|=
 |\operatorname{disc}(H_i)|^3\,N_{H_i/\mathbb Q}\mathfrak d_{E_i/H_i},
$$
where $\mathfrak d$ denotes the relative discriminant ideal. Away from the fixed places a prime of $H_i$ contributes to this ideal only if the valuation of $t_i$ is nonzero modulo three. In that case the local extension is totally ramified tame cubic, giving exponent two. At every fixed place the different bound in [effective.md](effective.md) is uniform in degree six. The local inequality of [conductor.md](conductor.md) therefore gives
$$
 |\operatorname{disc}(E_i)|\ll_{X,Q,M_0}
 |h_0(u_i,v_i)|^3 |r_0(u_i,v_i)|^2
 \le C_{X,Q,M_0} T^{3\cdot12+2\cdot27}= C_{X,Q,M_0} T^{90},
$$
where $M_0$ here denotes the fixed local conditions. Take $T=\lfloor(B/C_{X,Q,M_0})^{1/90}\rfloor$ for large $B$. The independent-set count gives the stated lower bound simultaneously for the whole finite collection at each cutoff. An infinite disjoint sequence can also be built by excluding all earlier support primes at successive stages.

## 4. Actual non-torsion rank gains

For a geometric branch line $o$ let $a$ denote the Albanese map. The morphism
$$
 b_t:S_t\longrightarrow J_t,\qquad
 b_t(s)=3(a(s)-a(o))
$$
is independent of $o$ and defined over the base field of $Y_t$. Indeed differences of branch lines are killed by $\lambda$, hence by three. The construction commutes with transport to $Y_1$ and with the deck transformation. It has finite geometric fibres, since the normalized Albanese map is an embedding and multiplication by three is finite. Each of our chosen lines $s_i\in S_{t_i}(H_i)$ therefore gives a point in $J_{t_i}(H_i)$ transported to $P_i\in A(E_i)$ by $z\mapsto t_i^{1/3}z$.

Only finitely many torsion points of $A$ have field of definition of degree at most six. To see this effectively take two primes of good reduction with different residue characteristics. The product of the orders of the two special fibres over residue extensions of degrees one through six kills every such torsion point, by injection of the prime-to-residue-characteristic parts under reduction. The preimage under $b_1$ of this finite subgroup is finite. Every point of this preimage corresponding to a line not contained in the branch hyperplane gives just one intersection point on $X$. The lines in our construction have $z$ nonzero, so the exceptional values of the parameter $x$ are finite since $Y(x)$ is nonconstant. Exclude them in the sieve. This proves that every $P_i$ so obtained has infinite order.

Over $K$ the automorphism $\sigma$ gives the action of $F_3'=\mathbb Q_3(\mu_3)$ on $A(L_1\cdots L_n)\otimes\mathbb Q_3$. The vector $P_i$ lies in the character $\sigma^{-\psi_i}$ of $\operatorname{Gal}(L_i/K H_i)$, where $\psi_i$ is the Kummer character of $t_i$, by the transport convention of `paper/mastersetup.tex`. Its conjugate under the exchange involution lies in the distinct character of $\bar t_i$. They give two independent $F_3'$-lines, and the other Galois factors act trivially on both. The $2n$ characters so obtained on the product of the cubic subgroups are pairwise distinct and nontrivial, by disjointness, so the lines are independent of one another and of the invariant space over $K$. Each line has dimension two over $\mathbb Q_3$, proving the $4n$ gain. Keeping only $P_i$ themselves gives the stated gain in the compositum of the sextics.

No Tate–Shafarevich finiteness is used for this implication. The proof starts with solubility of $X$, and the unknown initial point affects the height threshold. The implication cannot be substituted directly for rank growth in [the amplified tower](amplification.md), whose base twist and radical subspace are specially prescribed.

## 5. A larger family with independence of the sextic fields

If one only requires the **sextic fields themselves** to be jointly linearly disjoint, one can improve the exponent to
$$
 \frac{2-\epsilon}{90}
$$
for $0<\epsilon<1/3$, with the same rank gains. For example $\epsilon=1/5$ gives a count $\gg_X B^{1/50}/\log B$. Here the normal closures over $K$ may share a cubic norm subfield. We prove the choice of the extra local condition and the modified counting and independence arguments.

### Getting an irrational root without a Hilbert specialization

In choosing the tangent centre $Q$, arrange that the homogeneous degree-twelve form $h_0$ has a non-linear irreducible factor over $\mathbb Q$. Let $C$ be any geometric component of the quartic divisor on $X$, of degree $d_C\ge2$ since it contains no lines. Take an extra sufficiently large prime $\ell$ splitting its field of definition, with geometrically integral reduction of $C$ and good reduction of the fixed geometric data and generic open used in Section 1. Such primes exist by spreading out and Chebotarev. We only need existence of this auxiliary prime. Equivalently the geometric conditions at a candidate can be checked directly by elimination.

Count rational incidences
$$
 (Q,Y)\in X(\mathbb F_\ell)\times C(\mathbb F_\ell),\qquad l_Q(Y)=0 .
$$
For $Y$ off the lines the contact points $Q\ne Y$ inject into the smooth plane quartic of Section 4 of [conductor.md](conductor.md), by mapping $Q$ to the line $YQ$. The line cannot be contained in $X$ and the double residual root is unique. Thus there are at most $\ell+O(\sqrt\ell)$ contacts, uniformly by Lang–Weil. For a point $Y$ on a line the polar-quadric bound gives at most $6(\ell+1)$ contacts, and there are $O(1)$ such points on $C$. Since $|C(\mathbb F_\ell)|=\ell+O(\sqrt\ell)$, the total count is at most $\ell^2+O(\ell^{3/2})$. The generic open of possible centres in Section 1 has $\ell^2+O(\ell^{3/2})$ points. If each of those centres had all $d_C$ distinct intersections with $C$ rational, there would be at least $d_C(\ell^2+O(\ell^{3/2}))$ incidences. This is impossible for large $\ell$. Choose a centre in that open with a nonrational intersection.

Prescribe this centre in the avoidance lemma at $\ell$. It is already outside the finite bad locus on that reduction. A tangent form over $\mathbb Q$ which splits into rational linear forms has only rational projective roots on any nonzero reduction, after taking primitive integral factors. The new condition therefore forces an irreducible factor $f_*$ of degree at least two. This holds independently of the subsequent direction basis.

### One large private prime

Fix one auxiliary prime $p_0$ split in the lines, the roots of the two homogeneous forms and $K$, avoiding their discriminants and resultant. At $p_0$ impose by a fixed progression the valuation-one condition on $r_0$ from Section 2. Thus at the two places above $p_0$ the valuations of $t_i,\bar t_i$ modulo three have the independent swapped patterns. In particular each individual $L_i/K$ has the full group of order $18$. All members may share this prime.

Take $L=T^{2-\epsilon}$, $Y_*=T^{1-3\epsilon/4}$. Use only the congruence $u\equiv b_q v\bmod q$, for $q\in [L/2,L]$ split as before, where $b_q$ is a chosen root of $f_*$ modulo $q$. A nonzero vector of norm at most $Y_*$ accounts for $O(1)$ bad primes because $f_*$ has no nontrivial rational zero. The number of such vectors is $O(Y_*^2)=o(L/\log L)$. For all the other primes the lattice of determinant $q$ has a basis of lengths $O(L/Y_*)=O(T^{1-\epsilon/4})$. Use a box of side a sufficiently small constant times $T^{\epsilon/4}$, with the previous fixed progressions. The same sieve, exclusion of the two linear bad lifts for $q$, and bounded-degree graph argument now give $\gg T^{2-\epsilon}/\log T$ choices, each with its own private quadratic ramification prime $q_i$. All the other chosen fields are unramified at $q_i$. The old discriminant bound $\ll T^{90}$ is unchanged, and the count of prime factors outside the fixed set is still bounded in terms of $\epsilon$, adding the single common prime if necessary.

### Independence with a possible common norm character

Let $M$ again be the compositum of the preceding normal fields and $K$. The subgroup
$$
 D=\operatorname{Gal}(L_i/(M\cap L_i))
 \triangleleft \operatorname{Gal}(L_i/K)=(C_3)^2\rtimes C_2
$$
is normal and surjects onto $C_2$, since $H_i$ ramifies at $q_i$ and $M$ does not. Commuting a lift of the exchange with all elements of $(C_3)^2$ shows that $D$ contains the anti-diagonal $C_3=\{(a,-a)\}$. This subgroup acts nontrivially on the chosen cube root of $t_i$ while fixing $H_i$. Thus $[M E_i:M]=6$, which proves joint linear disjointness of the sextic fields over $\mathbb Q$ by induction. The possible common quotient of the normal closures over $K$ is at most the cubic detected by the sum of the two Kummer characters.

On the two rank vectors from this stage the anti-diagonal acts through distinct nontrivial characters. Lift its generator to $\operatorname{Gal}(M L_i/M)$, which fixes the entire preceding Mordell–Weil space. The two new $F_3'$-lines are independent of that space. This again gives rank gain at least four per stage over the compositum of the normal closures and at least one per stage over the sextic compositum, even with the possible overlap just described.
