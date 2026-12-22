# Genus-one pencils on a cubic surface with large Galois group

This is a proposed argument. It makes no claim of priority. The monodromy is geometric. The hypothesis on the lines is arithmetic. A pencil is required to be defined over the specified number field and to have geometrically integral generic fibre of geometric genus one.

**Proposition.** Let $k$ be a number field and $X/k$ a smooth cubic surface. Suppose the action on its $27$ lines contains $W^+=\ker(\det:W(E_6)\to\{\pm1\})$. For any genus-one pencil on $X$, the relatively minimal Jacobian over $\bar k$ has nonconstant $j$, at most one reducible fibre, and topological monodromy $\mathrm{SL}_2(\mathbf Z)$ after an embedding into $\mathbf C$. The only possible reducible types are $\mathrm I_2,\mathrm{III},\mathrm I_3,\mathrm{IV}$.

Every prime-isogeny cover of the base is geometrically connected of genus at least two. Thus each fixed prime occurs at only finitely many $k$-rational smooth parameters. Over $\mathbf Q$ the same conclusion holds with the prime allowed to vary. The hypothesis persists after any finite extension with solvable Galois closure. No assumption about $X(k)$ is needed.

## 1. The Weyl group

Put $H=-K_X$. The orthogonal complement of $H$ in the geometric Picard lattice is $E_6(-1)$, and the Galois action there and on the lines describes the same subgroup of $W(E_6)$ [1]. Write $V=H^\perp\otimes\mathbf Q$.

Three elementary properties are useful.

* Every nonzero vector in $V$ has at least $27$ translates under $W^+$. For the full group place the vector in the dominant chamber. Its stabilizer is the standard parabolic on the walls containing it. The largest proper parabolic has type $D_5$ and order $2^4 5!=1920$, by deletion of one vertex in the $E_6$ diagram. The Weyl group has order $51840$. If the stabilizer is nontrivial, it contains a reflection and passing to the determinant kernel preserves the orbit. For a regular vector the new orbit has size $25920$.
* The centralizer of $W^+$ on $V$ consists of rational scalars. In a simple root basis an endomorphism commuting with each $s_i s_j$, $i\ne j$, preserves $\operatorname{im}(1-s_i s_j)=\langle\alpha_i,\alpha_j\rangle$. Indeed the product is a nontrivial plane rotation on that span, including a half-turn in the orthogonal case, and fixes its perpendicular. Intersections yield all simple root lines. For adjacent vertices the rotation is not diagonal, so the two diagonal scalars agree. The diagram is connected. By complete reducibility this also proves irreducibility over $\mathbf Q$.
* The group $W^+$ is perfect. The products $s_i s_j$ along adjacent vertices generate it by factoring an even word into pairs and using paths in the diagram. Each adjacent product has order three. There is a vertex $k$ distinct from and adjacent to neither $i$ nor $j$ since the union of their closed neighbourhoods has at most five vertices. Thus $s_i s_j=(s_i s_k)(s_k s_j)$ is also a product of involutions in $W^+$. Its image in the abelianization has order dividing two and three. This proves perfectness. In particular any restriction of the Galois group by a solvable Galois extension still acts through a group containing $W^+$.

## 2. Restricting the reducible fibres

The invariant Picard rank is one. By [2, Theorem 1.1 and §2.1], after precomposing by a birational selfmap defined over $k$, the pencil is Halphen, over $\mathbf P^1$. The generic smooth models and their Jacobians are unchanged. The resolution $Y$ is the blowup at three geometric centres, allowing infinitely near centres. With $E_i$ the total exceptional transforms, the fibre class is
\[
F=m(H-E_1-E_2-E_3)=-mK_Y,\qquad m\ge1 .
\]
The total transforms have pairings $E_i\cdot E_j=-\delta_{ij}$ and are permuted by Galois. No vertical $(-1)$-curve is possible by adjunction, since all vertical curves are orthogonal to $K_Y$.

For the special case $X(k)=\varnothing$ one can avoid the classification. The smooth base has genus zero by geometric rationality and has an odd degree cycle by intersecting $X$ with a general $k$-line away from indeterminacy, hence is $\mathbf P^1$. A closed point of degree two on $X$ would give a rational point by the residual intersection of its line of conjugates or the line itself. Thus every geometric basepoint, including infinitely near ones, has orbit of size at least three. Write the fibre class in total transforms as $aH-\sum m_i E_i$ with $m_i>0$. From $F^2=F\cdot K_Y=0$,
\[
\sum m_i^2=3a^2,\qquad \sum m_i=3a .
\]
Orbit sizes give $m_i\le a$, so $\sum m_i(a-m_i)=0$ forces precisely three conjugate points, all multiplicities $a$.

Now work over $\bar k$. Let $c_v$ count distinct components in each reducible fibre. The fibre component classes span negative definite, pairwise orthogonal spaces of dimensions $c_v-1$ in $K_Y^\perp/\mathbf Q K_Y$. Indeed the intersection matrix of each fibre is negative semidefinite with kernel the multiplicity vector, by the fibre intersection lemma. The ambient dimension is eight. Thus there are at most $16$ such components in total. The projection to $V$ of each component class has orbit size at most $16$, hence vanishes.

Accordingly each component has class $aH-\sum b_i E_i$ with $a,b_i\in\mathbf Z$, using primitivity of $H$ (it pairs to one with a line). It has negative square and zero canonical intersection, so its square is $-2$ by adjunction. We obtain
\[
\sum b_i=3a,\qquad \sum(b_i-a)^2=2.
\]
Modulo $K_Y$, these are precisely vectors among the six permutations of $(1,-1,0)$ with the negative Euclidean pairing. No two are orthogonal. This rules out two different reducible fibres, and the rank bound of two leaves only $\mathrm I_2,\mathrm{III},\mathrm I_3,\mathrm{IV}$ by Kodaira's classification, disregarding possible overall multiplicities. By [3, Theorem 4.3.20] the Jacobian has the same types. The sum of topological Euler numbers is $12$ since $\bar Y$ is the plane blown up at nine geometric points up to birational marking, and Kodaira types determine the same Euler numbers on both surfaces.

## 3. Why the Jacobian is nonisotrivial

Write $J/\bar k(t)$ for the generic Jacobian and $T$ for the span of fibre components modulo $K_Y$. Restriction of divisors induces the Galois-equivariant identification [4, Lemma 5.1]
\[
J(\bar k(t))\otimes\mathbf Q
 \simeq (K_Y^\perp/\mathbf Q K_Y)/T .
\]
Indeed Tsen's theorem removes the Brauer obstruction to realizing degree-zero classes as divisors on the generic curve. Take closures on the smooth surface and quotient out vertical divisors. On the right the $V$ summand survives intact, and its complement is a quotient of the two-dimensional subspace of $\sum u_i E_i$ with $\sum u_i=0$.

Extend constants to fix the three centres and $i,\zeta_3$, using a solvable extension. The complementary summand is trivial for the remaining Galois action, which still contains $W^+$ on $V$. A Galois-equivariant endomorphism therefore preserves $V$ and restricts to a rational scalar there.

If $j=0$ or $1728$ identically, $J$ has over this extension of constants an automorphism satisfying $z^2+z+1=0$ or $z^2+1=0$, respectively, in its endomorphism ring. This follows at once from a short Weierstrass model. Its action on the Mordell–Weil vector space contradicts the scalar assertion on $V$. Other constant values are impossible because there must be a singular fibre and every allowed singular type has $j=\infty,0$ or $1728$. This proves nonconstancy.

## 4. Integral monodromy

The Kodaira data needed below are as follows. An $\mathrm I_n$ fibre has Euler number $n$, a pole of $j$ of order $n$, and monodromy conjugate to $T_0^n$ with $T_0=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$. Types $\mathrm{II},\mathrm{III},\mathrm{IV}$ have Euler numbers $2,3,4$, limiting $j$ values $0,1728,0$ and projective local monodromies of orders $3,2,3$, respectively.

There is an $\mathrm I_1$ fibre. Otherwise nonconstant $j$ requires a pole and the only possible pole would be the unique $\mathrm I_3$ or $\mathrm I_2$. The former is impossible by Euler parity. The latter would force five $\mathrm{II}$ fibres, giving five distinct zeros of a degree-two map.

Let $\Gamma$ denote the image of the topological monodromy in $\mathrm{PSL}_2(\mathbf Z)$. By [5, Lemma 2.3 and §3], or by lifting the period map, $\Gamma$ has finite index and $j$ factors through $X(\Gamma)\to X(1)$. To see finiteness directly, remove the branch values and the values $0,1728,\infty$ and the singular-fibre images from the $j$-line. On this open curve the map from the base is finite étale. Its fundamental group image has finite index and the target fundamental group surjects onto the modular orbifold group. The lift across punctures follows by taking the compactified finite cover. Every cusp width divides the pole order at each point over that cusp.

If all poles are simple, $T_0$ acts trivially on the cosets of $\Gamma$ and normally generates the modular group, so $\Gamma$ is the whole group. Otherwise exactly one pole has order $n=2$ or $3$. All cusp widths divide $n$, so $T_0^n$ acts trivially on the cosets. Hence $\Gamma$ contains the kernel of the triangle quotient
\[
\mathrm{PSL}_2(\mathbf Z)/\langle\!\langle T_0^n\rangle\!\rangle
 \cong\begin{cases} S_3 & n=2,\\ A_4 & n=3.\end{cases}
\]
These are the elementary oriented triangle groups $(2,3,n)$. The $\mathrm I_1$ fibre supplies a conjugate of $T_0$ in $\Gamma$. A proper subgroup containing its image must therefore be a transposition subgroup of $S_3$ or an order-three subgroup of $A_4$. The corresponding action on cosets is the natural degree-three or degree-four action. There are precisely two cusps with widths $n,1$. The unique pole of order $n$ forces the lift of the base to $X(\Gamma)$ to have degree one, since its full fibre over the width-$n$ cusp consists of one unramified point.

For $n=2$ this leaves an $\mathrm I_2$ and one $\mathrm I_1$, with the remaining nine Euler units supplied by $\mathrm{II}$ fibres, impossible. For $n=3$ it leaves an $\mathrm I_3$, one $\mathrm I_1$, and four $\mathrm{II}$ fibres. The map has at least four distinct zeros. But the order-three elliptic generator over $j=0$ acts in $A_4$ with cycle lengths $3,1$, giving only two zeros, again impossible.

Thus $\Gamma=\mathrm{PSL}_2(\mathbf Z)$. Any subgroup of $\mathrm{SL}_2(\mathbf Z)$ projecting onto it contains $-I$ because a lift of the order-two elliptic generator squares to $-I$. This proves the stated monodromy.

## 5. Isogeny parameters

For a prime $\ell$ the lines in $J[\ell]$ define a cover of degree $\ell+1$ on the smooth locus. It is geometrically connected by the monodromy theorem, and we take its smooth compactification. In characteristic zero the ramification contribution for each local permutation equals the degree minus its number of cycles. If $R$ is total ramification then Riemann–Hurwitz gives $g=-\ell+R/2$.

* For $\ell=2$, types $\mathrm I_1,\mathrm I_2,\mathrm I_3,\mathrm{II},\mathrm{III},\mathrm{IV}$ contribute $1,0,1,2,1,2$. Consequently $R\ge10$ and $g\ge3$.
* For $\ell=3$ all these types contribute $2$ except $\mathrm I_3$ which contributes zero. Indeed $\mathrm{III}$ acts without a fixed line since $-1$ is nonsquare modulo three, and the order-three projective elliptic generator acts by a three-cycle. At least five fibres contribute, with the limiting count for $\mathrm I_3+\mathrm I_1+4\mathrm{II}$. Thus $g\ge2$.
* For $\ell\ge5$, each multiplicative fibre contributes $\ell-1$, each $\mathrm{II}$ or $\mathrm{IV}$ contributes at least $2(\ell-1)/3$, and $\mathrm{III}$ contributes at least $(\ell-1)/2$. This follows from the projective orders and at most two fixed lines for each nonidentity element. The twelve Euler units give $R\ge(4-2/3)(\ell-1)$ since only the one possible reducible fibre can fall below $(\ell-1)/3$ per Euler unit, by at most $2(\ell-1)/3$. Hence $g\ge\lceil(2\ell-5)/3\rceil\ge2$.

Faltings gives finiteness for each prime. Over $\mathbf Q$, Mazur's theorem restricts the possible prime degrees to a finite list. The result excludes a generic isogeny strategy on any one pencil, including a family obtained from it by a rational or elliptic parameter curve. It does not exclude varying the pencil, using higher-genus base changes, or treating the full irreducible Selmer problem.

## References

1. D. Huybrechts, [The Geometry of Cubic Hypersurfaces, pp. 172–175](https://www.math.uni-bonn.de/people/huybrech/Notes.pdf#page=172).
2. G. Brown and D. Ryder, [Elliptic fibrations on cubic surfaces](https://arxiv.org/pdf/0807.0696).
3. F. Cossec, I. Dolgachev and C. Liedtke, [Enriques Surfaces I, Theorem 4.3.20](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=408).
4. I. Dolgachev and G. Martin, [Automorphism groups of rational elliptic and quasi-elliptic surfaces in all characteristics, Lemma 5.1](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/rationalelliptic.pdf#page=20).
5. F. Bogomolov and Y. Tschinkel, [Monodromy of elliptic surfaces, §§2–3](https://math.nyu.edu/~tschinke/papers/yuri/03monodromy/monodromy21.pdf#page=6).
