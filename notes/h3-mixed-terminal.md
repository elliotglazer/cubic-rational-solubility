# A terminal construction on the mixed surface at H3 level (3,9)

Calculations. Use cmaxesgenus, cmaxesell, cmaxesnine and the notation of h3-descent, but change the base to $k\supset k_0=\mathbf Q(D_1)$, not containing $\zeta$, and put $K=k(\zeta)$. Assume the two characters remain independent after restriction. Thus $\alpha=[q]$ and $\psi=[P]$ are now both odd scalar characters (elements of $H^1(k,\mu_3)$), with $P=(1-D_1)/(1+D_1)$, $D_1^2=1-4/q$. A bar denotes the nontrivial element of $K/k$, $\lambda=\zeta-\zeta^2$. Choose coordinates on the majority factors with first digits 
\[
      m_1=t-\alpha,\qquad m_\pm=t+\alpha\pm\psi,\qquad m=t+\alpha ,
\]
where $t$ is the common scalar twist, renaming the rational parameter of cmaxesnine if necessary. The first digits here use $\zeta^{-c}=1+c\lambda\bmod\lambda^2$, and the reference character $\rho_3$ disappears on the positive group modulo three. In particular $m=m_1-\alpha$. Choose the ordering on the two axes accordingly.

## 1. The mixed curve

On $W^\circ$ of cmaxesell.tex the first digit in the basis $e_1,e_2$ is $\operatorname{diag}(m,m_1)$. With the signs of the literal $\lambda$-kernel of $J$, the pure three axes and $e_1$ have sign $\chi$, and $e_2$ has sign $1$. Indeed the plane on the two axis reductions has scalar sign since the three directions are distinct and separately stable.
Its dual receives the upper of the line mark, a nonzero pair of odd characters, so the scalar is $\chi$. The two gluing directions agree in sign with that plane, and the second one was divided by $\lambda$ to obtain $e_2$. The nonzero upper follows for example by restricting to the scalar rotation, whose residual image lies in the fixed plane whereas its marked cocycle has nonzero middle coefficient: a mark with no upper would have central value in the plane as well, by taking a commutator. In the ordered coordinates $w_1,w_2,w_3$ the upper evaluations are proportional to
\[
                          \psi,\quad\psi+\alpha,\quad\psi-\alpha .
\]
Indeed on the class of $(w_1+w_2+w_3)/\lambda$ the rotation displacement is $\alpha u-\psi z$ with $u=\bar w_1,\ z=(\bar w_2-\bar w_3)/2$ (here bars on lattice vectors denote reduction). The norm equation $(g-1)^2\eta_g=0$ forces the upper to annihilate this displacement for each element $g$.

Use the sign twist $W^{\circ,\chi}$ so $e_1$ is rational in the first kernel. Apart from finitely many geometric parameters the principally polarized surface is a genus-two Jacobian with the order-three action on the curve, as in fano-mixed-genus-two. Indeed a decomposed ppav would have two equianharmonic elliptic factors and give only finitely many glued ppavs and surfaces. Torelli gives the curve over $k$. The quotient is a genus-zero curve and there are two pairs of branch points with exponents $+1,-1$ respectively. The two differences of points within the pairs form a basis of the first kernel and lie on the two sign lines. The pairs are stable because the operator transforms by the cyclotomic sign, so exactly one pair is rational.

Using the two rational points for $0,\infty$ one obtains
\[
      x^3=C(z-r)(z-\bar r)/z,\qquad C\in k^\times,\quad r\in K\setminus k .
\]
Put $T=P_0-P_\infty$ and $E=P_r-P_{\bar r}$. Using local parameters at the four branch points, the functions $f_T=z,\ f_E=(z-r)/(z-\bar r)$ with cubic divisors give
\[
 f_T[T]=C^2r\bar r,\qquad f_E[E]=r\bar r/(C^2(r-\bar r)^4),\qquad
 f_T[E]=r/\bar r .
\]
As in fano-mixed-genus-two, the matrix of these classes is the first digit paired with the residual form, times a common sign. Indeed use the Weil pairing on three-torsion with $T,E$ and lift a kernel vector to a three-division point of that vector. Equivalently use the two Tate columns on each branch difference. In the signed kernel normalization the two coefficients are opposite modulo three by the opposite Hermitian norms. In particular the off-diagonal reading vanishes.

For clarity, the shape of $r$ follows from the two elliptic quotients. Put $a=\bar r/r$. Geometrically elimination of $z$ in the displayed curve and rescaling yields
\[
         Y^2=X_0^6+2(1+a)X_0^3/(1-a)+1.
\]
The involution $(X_0,Y)\mapsto(1/X_0,Y/X_0^3)$ has elliptic quotient
\[
         V^2=U^3+(4a/(1-a)-3U)^2
\]
by the substitution in fano-scalar-genus-two. Its tangent parameter $s_0$ is $-27/a$. The other involution gives $-27a$.

These are exactly the unordered quotients $D_+,D_-$ used in cmaxesell: an involution inverting the deck differs from $j$ there by a polarized deck-centralizing endomorphism. Off the CM exceptions the rational centralizer is the Eisenstein field, so the difference is a sixth root of unity. Scalar conjugacy and interchange of the two signs suffice. Consequently after interchanging $r,\bar r$ one has $a=-1/X^3$ in the notation $s_0=27X^3$ of cmaxesell. Indeed even the indicated cyclic three-subgroup is the same, since the target quotient is the same up to isomorphism and the isogenies are unique up to sign in the non-CM case. Equivalently one may compare the unordered pair of $j$-invariants.

Since $\bar X=1/X$, rescale $z$ rationally to put
\[
    r=u^3,\quad u=\lambda(1+X),\qquad h=r-\bar r,\qquad [h]=-\alpha
\]
in $K^\times/K^{\times 3}$. Indeed $h=\lambda^3(1+X)^3(1+X^{-3})$ and $[1+X^3]=-\alpha$. In particular $r\bar r$ is a cube. In the displayed evaluation matrix, written additively, the diagonal entries are now $-[C]$ and $[C]-[h]$, and they are proportional with opposite signs to $m$ and $m_1$. Adding them gives $-[h]=\alpha$, while $m-m_1=-\alpha$. This fixes the orientation
\[
                   [C]=m,\qquad [C]-[h]=m_1.
\]

## 2. Six linear factors

For a variable $\xi\in K$ set
\[
 L_0=\frac{\xi^3-\bar\xi^3}{\lambda^3},\qquad
 L_1=\frac{(u\xi)^3-(\bar u\bar\xi)^3}{\lambda^3}.
\]
These are products of six distinct $k$-linear forms. The factors are $(\zeta^i\xi-\zeta^{-i}\bar\xi)/\lambda$ and their counterparts on $u\xi$. A common kernel across the two triples would imply $r=\bar r$. Write $U=[L_0],V=[L_1]$ and take
\[
 z=L_1/L_0,\qquad C=\frac{z}{(z-r)(z-\bar r)}.
\]
Indeed $z-r=h\bar\xi^3/(\lambda^3 L_0)$, $z-\bar r=h\xi^3/(\lambda^3 L_0)$, so
\[
                   m=U+V-\alpha,\qquad m_1=U+V.
\]
All expressions are taken on the open set where they are defined. The point $(x,z)=(1,L_1/L_0)$ gives a genuine Kummer class on the $e_1$ coordinate alone. Relative to $P_\infty$, its first label modulo torsion is
\[
                        H=V-U\pmod{\langle m\rangle}
\]
up to the chosen generator. Indeed the $f_E$ ratio is a cube identically, and $f_T$ gives $z$ up to a power of $C$. If one prime divides just one factor in each triple with nonzero valuation modulo three, and both avoid the fixed data, then $H$ is independent of torsion. Here and below this means two separate primes.

## 3. A conditional terminal lemma for first Selmers

Here is the linear algebra which controls new residues without a hypothesis about the individual cubic spins at six primes. Use it simultaneously for any finite collection of signed lattices whose first kernel on the odd side is $\chi\otimes D$, $D$ a trivial vector space over $\mathbf F_3$. Write $A$ for the old odd Selmer and $B$ for the alphabetically opposite, additive Selmer, using the pairing to identify the additive coefficients with $D^*$. At the new split primes assume the post-switch Kummer condition is the graph of the scalar local Kummer character $t+\sum s_i$ on each coordinate; this holds by the first digit calculation when the line field and the fixed first-digit constants split. Here $t$ is the old common scalar. At a good inert prime after ramification the odd condition is full and the additive condition zero. These local descriptions use the scalar inertia reference on the new kernel: after scalar ramification inertia leaves just the first-kernel torsion and the local Kummer classes are the connecting classes of those points.

Write $L_i$ now for the six linear factors, numbered with the first triple in one set and second triple in the other. Choose six old global odd classes $p_i$ represented by elements of $k^\times$ and put $U_0=\sum_{i\le3}p_i$, $V_0=\sum_{i>3}p_i$, and $t=U_0+V_0+\alpha$, so $m_1=t-\alpha$. Let $S$ contain all old ramification. Suppose $\xi$ has the following properties.

1. $s_i=[L_i(\xi)]-p_i$ is ramified away from $S$ at just $q_i$, with valuation one modulo three there. The six $q_i$ are distinct, one inert and five split for $\chi$. At $S$ all $s_i$ have the same localization $w$, so the total change and each triple change are locally zero.
2. At the split $q_i$ fix coherent Frobenius readings $F_i$ on the old odd characters. They kill $\alpha,\psi$ and all fixed ratios of the other five linear forms on the line $L_i=0$. Enlarge $S$ to contain bad reduction for these ratios and forms. The line and scalar first-digit conditions used above are assumed. Assume moreover that
\[
  (n_j)_{1\le j\le6}\longmapsto
       \left(F_i\left(\sum_j n_j p_j\right)\right)_{q_i\ {\rm split}}
\]
is invertible on $\sum n_j=0$.
3. The map $B\to D^*$ given by the sum of local pairings against $w$ is surjective, for each system.

Then each odd Selmer class $x\in A$ continues uniquely in the form
\[
       x+\sum_j s_j n_j,\qquad n_j\in D,\quad \sum n_j=0,\qquad
       F_i\left(x-\sum_j p_j n_j\right)=0
                        \quad(q_i\ {\rm split}).
\]
These are exactly the new odd Selmer classes, and the additive dimension drops by $\dim D$. In particular any class killed by all the $F_i$ continues literally. The torsion columns and the $H$-column move by the prescribed residue changes, and any other class for which the displayed residue equations are satisfied needs no choices of pair symbols.

To prove this, subtract $\sum s_j n_j$ from any new class, taking $n_j$ equal to its residues. The result $x$ is unramified off $S$. On $S$ its defect from the old condition is $-w\sum n_j$. Pair globally with every old additive Selmer class. Local duality and the surjectivity in (3) force $\sum n_j=0$. Thus $x$ is an old odd class. At the split prime $q_i$, subtracting $n_i(t+\sum s_j)$ from the new class leaves an unramified reading
\[
      F_i(x)-F_i(t)n_i+\sum_{j\ne i}s_j(q_i)(n_j-n_i).
\]
All five other forms have mutually cube ratios locally, so their readings equal a single $R_i$ and $s_j(q_i)=R_i-F_i(p_j)$ for $j\ne i$. The coefficient of $R_i$ is $\sum n_j-6n_i=0$. As $F_i(t)=F_i(\sum p_j)$, the equation is exactly the one stated. There is no further condition at the inert prime. This also proves the converse. The dimension assertion follows from the relative Greenberg--Wiles formula.

The Frobenius constraints above, including finitely many class-two governing symbols with odd scalar inputs, fit the type of Heisenberg Frobenius treated by the analytic agent. This does not prove the old hypotheses or their simultaneous arithmetic compatibility.

## 4. The first principal neighbor

Use the signed lattice $T=T_3J\otimes\chi$ and retain the letters $e_1,\lambda e_2$ for the gluing basis of $W$ and $w_1,w_2,w_3$ for the pure axes. Put $x=(w_2+w_3)/2,\ v=(w_2-w_3)/2,\ \ell=w_1-3x$. The integral lattice $T$ is generated by the pure and mixed lattices along with $(v+e_1)/3$ and $(\ell+\lambda e_2)/9$, with signs absorbed into the mixed bases. The pure lattice is generated by the $w_i$ and $q_C=(w_1+w_2+w_3)/\lambda$.

Let $D$ be the isotropic plane of the reductions of $w_2,w_3$. Put
\[
 T'=\lambda T+\mathcal O\,q_C+\mathcal O(w_2/\lambda)+\mathcal O(w_3/\lambda).
\]
This is the principal neighbor attached to the two stable lifts $w_2,w_3$. Indeed the preimage in $T$ of $D^\perp$ is generated by $\lambda T,q_C,w_2,w_3$, and the enlarged vectors have unit norms and are orthogonal. The descriptions of $T\cap T'$ and of both index lengths show that $T'$ is self-dual. The new residual module is entirely additive. For the positive group, its action is trivial on the divided axes and on the reduction of $\lambda T$ since $M/D^\perp$ is trivial there. The remaining vector $q_C$ also has trivial action modulo $\lambda T'$: its difference lies in the span of $w_i$, each of which belongs to $\lambda T'$ (use $w_1=\lambda q_C-w_2-w_3$). For the sign the three terms each have positive character.

The two unit axes split off and the third piece $C'$ has a basis
\[
       z=w_1/\lambda,\quad e=e_1/\lambda,\quad
       y=(z+e_2)/3.
\]
Indeed $z=q_C-2x/\lambda$, $e$ comes from $(v+e_1)/3$, and $y=x/\lambda-\lambda(\ell+\lambda e_2)/9$. The Gram determinant is a unit from the norms $3$ of $z$, a unit times $3$ of $e_2$, and the unit norm of $e$. The first digit is triangular, with diagonal $m_1,m,m_1$ in this order. In the $e$ to $z$ and $y$ to $e$ slots are nonzero multiples of $\psi$ (from the $\lambda^2$ digit of the mixed off-diagonal), and the $y$ to $z$ slot is a multiple of $\alpha$ (from the $\lambda^3$ correction to $\bar r$ in cmaxesell). The deck sign changes are absorbed in the signed convention. Thus all three systems of $T'$ can use the odd terminal lemma over $k$ if its hypotheses are arranged.

An immediate rank test on this neighbor is useful. If the elliptic free ranks have odd parity and the mixed rank has even parity, then each separated elliptic rank is at least one and $\operatorname{rank}C'\ge3$. Indeed $H$ gives a genuine nontorsion class on the mixed factor if a reference prime has been included, so its rank is at least two. The isogenous rank is unchanged by passing between the signs via $\lambda$. Under these parities, if the two residual Cassels--Tate radicals modulo torsion have dimension sum $1,1,3$ respectively, every such radical class is Kummer: those are lower bounds for the sum of the free Kummer dimensions, with equality forced. 

## 5. A precise transfer test and what it still asks for

Write $N=T'/\lambda T'$ and let $Q$ be the image of $\lambda T$ there. Then $\dim Q=2$ and $Q$ is totally isotropic. Choose a lift of $Q$ inside $\lambda T$ and complementary coordinates $Y$ for $Q^\perp/Q$ and $R$ for $N/Q^\perp$. In the evident usage of lattices rather than just reductions, $\lambda T$ is generated by $Q,\lambda Y,\lambda^2 R$. Indeed it contains $\lambda^2 T'$ by construction, and $\lambda T$ modulo $\lambda^2T'$ has length five, with the stated graded pieces by lifting the graded pieces of the neighbor.

Let $a$ be a lift of the desired residual cocycle to a cochain on $T$. Write $X$ for the reduction of $\lambda a$ in $N$ (with odd sign). Suppose $X$ is Kummer there, and take a global Kummer continuation $X'$ through three layers, agreeing literally on the first layer. The defect
\[
       \delta_1=(X'-\lambda a)/\lambda\bmod(\lambda,Q)
\]
is additive with values in $N/Q$. It is a cocycle since $d(\lambda a)$ lies in $\lambda^2T$. Locally its value belongs to the projection of the additive Kummer condition: replace $a$ locally by a Kummer continuation and use the bottom-layer property. If this projected Selmer space is the projection of the global additive Kummer space, adjust $X'$ by $\lambda$ times an actual additive Kummer continuation to make $\delta_1=0$. This is literal on $N/Q$ because that coefficient module is trivial. 

Now define $\delta_2$ as the $R$-coordinate at $\lambda^2$ of $X'-\lambda a$. This is a cocycle with odd coefficients. Indeed the differential of the difference is in $\lambda^2T$, whose $R$-coordinate starts at $\lambda^3$. The $Q$-coordinate at $\lambda$ cannot affect the cocycle law, since the first digit maps $Q$ to $Q^\perp$ by stability of $\lambda T$.

For a local condition at $v$, project to $R$ the second coefficients of two-layer additive Kummer classes on $T'$ whose first coefficient lies in $Q$. At bad places these local images can exceed the projection of ordinary odd Kummer classes. This definition requires a chosen representative: use all two-layer cocycles in the Kummer image with first coefficient in $Q$, including coboundaries. With this choice $\delta_2$ satisfies the condition: compare $a$ to a local Kummer continuation and divide the difference at $\lambda$. Adding $\lambda^2$ times an arbitrary odd Kummer cocycle to $X'$ changes $\delta_2$ by its $R$-projection, as does using global cochains whose Kummer classes satisfy the indicated stronger two-layer requirement after dividing by $\lambda$.

If $\delta_2$ lies in the global correction space, one can then arrange
\[
                         X'-\lambda a\ \in\ \lambda^2 T.
\]
Multiplication by $\lambda$ maps $T'$ to $T$ and takes this congruence to $\lambda X'=\lambda^2 a\bmod\lambda^3T$. The resulting global three-layer Kummer class on $T$ is the inclusion of the original $\eta$ at its bottom, proving that $\eta$ itself maps to zero in the Weil--Châtelet group.

The assertion on the two-layer corrections does not follow merely from attaining the first-rank test. It still needs proof, along with arithmetic preparation and any necessary Cassels--Tate switches. In particular the projected odd Selmer can be considerably larger than the projected odd Mordell--Weil space. 
