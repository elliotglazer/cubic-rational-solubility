# Excluding the two-equation quadratic monomial ansatz

Research note, 22 December 2026. This supplements fano-scalar-six.md. Use $h=b^3$ transcendental. The base field $K$ is either $\mathbf C(b)$ or $\mathbf C(b,c_0)$ with $c_0^3=1-h$. Put
\[
 L=K(u,s),\qquad s^3=(1-h)u/((u-1)(u-h)),\qquad
 p=[(u-1)/(u-h)],\quad q=-[u].
\]
The second field is the ordered case with all three first-digit roots.

Suppose the simultaneous elliptic classes are realized on $E_T$ by two identities
\[
 T=D_1+D_2=D_3+D_4,\qquad
 ([D_1],[D_2],[D_3],[D_4])=(a,-a,b',-b'),
\]
where $a,b'$ are any basis of $\langle p,q\rangle$ and brackets are modulo cubes in $L$. Such identities are the usual scalar Kummer condition when neither summand vanishes. Assume all four $D_i$ are a common element of $L^\times$ times a constant in $K^\times$ times a homogeneous monomial of degree two in $0,1,h,I$, denoting respectively $u,u-1,u-h,1$ in the affine chart. Degree one is included by twisting by a common label. This allows the degree-two identity giving $T=d(x+y-1)$ from fano-scalar-monodromy.md.

**Proposition.** In this ansatz the matching Picard Jacobian cannot realize the alternating mark. The result is geometric. It makes no assertion about individual arithmetic specializations or arbitrary higher-degree identities.

## 1. The rank-two pencils

Over $\overline K$ the four label classes in the basis $[u-1],[u-h]$ are $(1,1),(1,0),(0,1),(0,0)$. The two pairs of monomials must give opposite vectors about a common centre. In particular all four monomials are distinct. If they span a pencil they share one factor by the finite enumeration in §2. Dividing out this factor leaves exactly the four linear labels, paired as $\{0,I\}$ and $\{1,h\}$ by their classes.

Thus for $H\in L^\times$ and $c\in K$ we have
\[
       T=H(u-c)=H(A(u-1)+B(u-h)),\qquad
                 A=(c-h)/(1-h),\quad B=(1-c)/(1-h).
\]
Since none of the summands vanishes, $c\ne0,1,h$. The two pairs of classes over $\overline K$ are $\pm q,\pm p$ respectively, so these same assertions with the same signs hold over $K$ by independence of the basis after extending constants. In the first pair $[Hu]=q$ and $[-Hc]=-q$, hence $[H]=[u]$ and $c$ is a cube. Now $[u]=[u-1]+[u-h]-[1-h]$ shows $A/(1-h),B/(1-h)$ are cubes as well. These constant cube conditions hold already in $K$ since the base curve is geometrically integral.

Write $c=\gamma^3$. If $K=\mathbf C(b)$ then
\[
                 1-\gamma^3=(1-b^3)^2 B_1^3 .
\]
A constant $\gamma$ is excluded by orders at $b^3=1$. For nonconstant $\gamma$ the three fibres over $\mu_3$ have all multiplicities divisible by three except possibly at the three points $b^3=1$, where any such multiplicity is $2\bmod 3$. Thus these three fibres have at most $\deg\gamma+1$ distinct points, giving at least $2\deg\gamma-1$ ramification, impossible by Riemann--Hurwitz.

For $K=\mathbf C(b,c_0)$, take the Fermat elliptic curve $C:b^3+c_0^3=1$ with a coordinate flex as origin. Both $G=\gamma$ and $H_1=\gamma/b$ are first coordinates of maps $C\to C$, since $1-\gamma^3$ and $1-(\gamma/b)^3$ are cubes. We have $G=bH_1$. Neither map is constant. For instance if $G$ is constant then $H_1$ is a constant multiple of $1/b$, which can be a first coordinate only if the constant is a cube root of unity by the branch values $\mu_3$. This would force $c=1$. Likewise constant $H_1$ forces $c=h$.

For a nonconstant map to $C$ write $n$ for its degree. The zeros and poles of its first coordinate are each simple and form cosets of the same subgroup of order $3n$. Indeed a nonconstant elliptic map is a translate of an isogeny and the zeros and poles of $b$ are cosets of $C[\lambda]$, where $\lambda$ is the difference of the two nonidentity cube roots of unity acting on the curve. To see this take the origin a flex over $b=1$, so that the order-three deck transformation is a complex multiplication. Its action on the nine flexes $C[3]$ has three fixed points in $C[\lambda]$ and two three-cycles, each a coset of that subgroup. The only nontrivial fact needed about the degrees is that $n=1$ or $n\ge3$, since $C$ has Eisenstein endomorphisms and two is not an Eisenstein norm.

If the larger degree $n$ of the two maps for $G,H_1$ is at least three, each of its zero and pole cosets overlaps the corresponding coset for the other in at least $3n-3$ points because $G/H_1=b$. This is more than half the larger coset. Intersection of two nonempty cosets is a coset of the intersection of their subgroups, so the two zero sets coincide, as do the two pole sets. This is impossible. If both degrees are one, all zero and pole sets are cosets of $C[\lambda]$. In $G=bH_1$ precisely one pair must cancel. Thus $H_1$ shares a zero or pole coset with the opposite one of $b$. Its other coset also lies in $C[3]$ because the translation in the corresponding automorphism must itself be a three-torsion point. The third coset is the zero divisor of $c_0$. The two alternatives are therefore
\[
 (G,H_1)=\nu(c_0,c_0/b)\quad\text{or}\quad
             \nu(b/c_0,1/c_0).
\]
The occurrence of $\nu c_0$ or $\nu/c_0$ as a first coordinate forces $\nu^3=1$ by the branch values. But the companion has its cubed value equal to one at $b^3=1/2$, an unramified locus, impossible. This excludes the pencil.

## 2. Enumeration of rank-three quadruples

The exact script fano-scalar-quadratics.py checks the following enumeration. In the two-dimensional class space over $\overline K$ choose the centre $\tau$ of the two pairs among the nine vectors and choose two of the four lines through zero. For each of the resulting four vectors $\tau\pm a,\tau\pm b'$ list the quadratic monomials of that class. Compute all four-column kernels in the coefficient basis $1,u,u^2$. A kernel larger than one corresponds to a common factor as above. A one-dimensional kernel has to be nonzero in every position, giving the following possibilities up to the order-eight permutations preserving $\{0,I\}|\{1,h\}$, permutations of the two pairs, and swaps within pairs.
\[
\begin{array}{c|c|c}
 \tau&\text{first pair, second pair}&
                    N\ \text{up to scale}\\\hline
 00&(0I,00),(1I,11)&u(u-1)\\
 00&(1I,11),(hI,hh)&(u-h)(u-1)\\
 10&(11,II),(00,hI)&u^2-2u+2h\\
 12&(11,hI),(01,II)&u^2-u+1-h\\
 10&(11,II),(0I,0h)&u(u-2)\\
 11&(00,II),(01,hI)&u^2-h\\
 11&(00,II),(11,hh)&u^2-h\\
 11&(01,hI),(0h,1I)&u^2-h
\end{array}
\]
Here $N$ is the quadratic obtained by adding the first pair with its two kernel coefficients. Over $\overline K$, $[T]$ is the class of $N/(u-1)^{\tau_1}(u-h)^{\tau_2}$. The relabelling is valid by Möbius transformation and changing the parameter $h$. Indeed the partition is the one defining the genus-two cover, so the class of its defining radical goes to itself or its inverse up to constants, and the Picard model is invariant as in fano-scalar-six.md. The first two rows and last three are already covered by fano-scalar-six. The other three are handled by rank zero below.

## 3. Remaining monodromies

Apply the parabolic monodromy argument of fano-scalar-monodromy.md §4 over $\overline K$, on the $h$-line this time. As in fano-scalar-six.md write $A_1,A_2,A_3$ for the fibre matrices for the meridians of $0,h,1$. The ordered $u$ matrices are obtained by inserting identity matrices in the slots for the extra roots of $N$, multiplying all by the corresponding cube-root powers from $P_h(u)/T$, and shifting by the three powers of $s^3$ in turn. A meridian around a simple extra root gives scalar nontrivial monodromy so there is no trace. The tables give the slot assignments, exponent vectors in this normalization, and braid words on the affine $z$ and $u$ lines. We omit scalar multipliers coming from the continuations at distant base points, since cube-root scalars preserve finiteness of orbits. Write $\bar i$ for an inverse letter and use positive half twists. Each of the three meridians here can be taken with real connecting arcs, displacing intermediate singularities to one side.

* For $N=u^2-2u+2h$ take $0<h<1/2$ and let $A<B$ denote the two roots. The order is $0,h,A,1,B$ with exponent vector $(1,1,-1,2,-1)$.
\[
\begin{array}{c|c|c}
0&11&(12)^3\,22\\
1/2&\emptyset&343\\
1&22&\bar3\,22\,3
\end{array}
\]
At zero the first three points make a full twist and the second and third an extra full twist since $A-h$ has order two. At $1/2$ the last three make a half twist about the middle point. To reach 1 the first root passes above or below the axis on the connector, leaving the vanishing arc from $h$ to 1 bypassing it. Either side is checked.
* For $N=u^2-u+1-h$ take $3/4<h<1$ with order $0,A,B,h,1$ and exponent vector $(1,-1,-1,0,2)$.
\[
\begin{array}{c|c|c}
1&22&11\,(34)^3\,33\\
3/4&\emptyset&2\\
0&11&\bar3\,2\,11\,\bar2\,3
\end{array}
\]
At one the last three make a full twist and the third and fourth an extra full twist since $h-B$ has order two. At $3/4$ the roots exchange. In passing $3/4$ to reach zero the two roots move in opposite directions off the real axis and the vanishing arc from 0 to $h$ bypasses them on opposite sides. The script checks both opposite choices.
* For $N=u(u-2)$ use $0<h<1$ and order $0,h,1,2$ with exponent vector $(0,1,2,-1)$.
\[
\begin{array}{c|c|c}
0&11&11\\
1&22&22\\
2&\emptyset&\bar2\,33\,2
\end{array}
\]
Here the last arc joins $h$ to 2 bypassing 1. Again both sides are checked.

The script verifies exactly for every resulting monodromy matrix $M$ that $(M^6-I)^3=0$. It computes zero for the largest invariant subspace in the parabolic cohomology annihilated by all $M^6-I$, in all three cases and all three $s$ sectors. Thus the matching Picard rank is zero. Since $T$ is ramified at the extra roots, the branch torsion argument of fano-scalar-six.md proves the obstruction.
