# All twenty line units at every odd modulus

This is a generalization of [swap.md](swap.md) using the whole unit torus in place of the transferred six-dimensional class. The modulus can be arbitrarily composite and the cyclotomic action need not be a sign. A key distinction is that the resulting global object lies in the **torus** of units. Its membership in the image of the surface is not claimed.

## 1. Statement

Let $X/k$ be a smooth cubic surface over a number field, everywhere locally soluble. Use the notation of [absolute.md](absolute.md), §2,
$$
 \mathcal L=\{\text{geometric lines}\},\quad
 P=\mathbb Z^{\mathcal L},\quad A=\operatorname{Pic}\bar X,\quad
 N=\ker(P\to A),\quad T=\operatorname{Hom}(N,\mathbf G_m).
$$
Thus $T$ has dimension twenty. Write $U=X\setminus\bigcup\mathcal L$. Fix an equivariant multiplicative lift $n\mapsto u_n$ of the units, with $\operatorname{div}u_n=n$, and the corresponding map $z:U\to T$. This exists under local solubility by [absolute.md](absolute.md). Write $\Lambda=N^\vee$, and $r_L\in\Lambda$ for the coordinate at $L$. These are **full integral** columns in this note. They span by duality, they sum to zero by degree, and every 26 of them span. Each is primitive, since ratios of tritangent plane equations can have order one there.

There is a finite $S_0=S_0(X,z)$ with the following property. Fix any finite $S\supset S_0$, points $P_v\in U(k_v)$ there satisfying the three-primary Brauer sums of $X$ when completed arbitrarily elsewhere, and any odd $m>1$. Then there exist a single $t\in T(k)$, points $P_v\in U(k_v)$ at all other places, and 27 distinct good primes $q_L$ off $S$, one per geometric line with a chosen labelling there, such that
$$
\begin{split}
 t/z(P_v)&\in T(k_v)^m&&\text{for every }v,\\
 \operatorname{ord}_{q_L}t&=r_L&&\text{with }L\text{ fixed by Frobenius},\\
 \operatorname{ord}_v t&=0&&\text{at all other }v\notin S .
\end{split}
$$
At $q_L$ the point is transverse of valuation one at an ordinary smooth point of the line divisor, away from all other lines. Elsewhere off $S$ the points are integral in $U$. The 27 primes can avoid any further finite set. They may split in any given Galois extension of degree coprime to $m$. The auxiliary primes and $t$ may depend on $m$.

For $3\mid m$ the three-primary condition is necessary too by [line-brauer.md](line-brauer.md), §2, and global reciprocity. For $3\nmid m$ it can be omitted. In the split case over a field containing $\mu_p$ for some $p\mid m$, at least twenty primes can be necessary for such prescribed data and single-line residues, by the rank argument in [six-primes.md](six-primes.md), §6, in dimension twenty over $\mathbb F_p$.

## 2. Exact valuation normalization

Choose $S_0$ to include the archimedean places, bad primes of the geometric and unit data, and all primes below the bound ensuring $U(\mathcal O_v)\ne\varnothing$ by Lang–Weil and Hensel lifting. Include the bad primes of representatives of the finite Brauer quotient of $X$ so they evaluate trivially away from $S_0$. Finally we can arrange that
$$
             T(k)\longrightarrow
       \bigoplus_{v\notin S_0}\Lambda^{s_v},\qquad t\mapsto(\operatorname{ord}_v t)_v
$$
is surjective. Here choose one prime above each $v$ in a finite Galois splitting field $B/k$, unramified outside $S_0$, with Frobenius $s_v$. Indeed first enlarge $S_0$ to kill the ideal class group of $\mathcal O_{B,S_0}$. Tensor the units, elements, divisors exact sequence over $B$ by $\Lambda$ and take Galois invariants. The target is the indicated direct sum by orbit decomposition. The cokernel embeds into $H^1(\operatorname{Gal}(B/k),\mathcal O_{B,S_0}^\times\otimes\Lambda)$, finite by the unit theorem and finite-group transfer. Include the supports of representatives of the finite cokernel and project away the added summands. This proves surjectivity, preserved by further enlargements.

Put $F=T[m]=(\Lambda/m)\otimes\mu_m$ with dual $N/m$, and $\tau=\kappa_m(z)\in H^1(U,F)$. It suffices to construct
$$
                b\in H^1(k,F),\qquad b_v=\tau(P_v)
$$
with the stated local points. Indeed its image in $H^1(k,T)$ lies in $\mathrm{Sha}^1(k,T)[m]$. The exact sequence with the permutation torus from [absolute.md](absolute.md), §2, embeds this group into $\mathrm{Sha}^2(k,T_A)[m]$, dual on odd parts to $\mathrm{Sha}^1(k,A)$. The latter has no odd part by [absolute.md](absolute.md), §1, and the exponent-six calculation of [line-brauer.md](line-brauer.md), §1. Thus $b=\kappa_m(t')$ for some $t'\in T(k)$. At every $v\notin S$, the difference $\operatorname{ord}_v(t')-\operatorname{ord}_v(z(P_v))$ is $m$ times the valuation of a local point of the torus, by the local Kummer equality, even at primes dividing $m$. Surjectivity above gives one global torus point with these divided valuations. Divide $t'$ by its $m$-th power to get $t$.

## 3. The missing coordinates at a tame prime

For this fixed $m$, enlarge $S$ temporarily to $S'$ by every needed good-reduction cutoff, every prime dividing $m$, and any further finite exclusions. Prescribe arbitrary integral points of $U$ at the added primes. Thus ultimately there is no new valuation support there.

At a large good prime any unramified $F$-class occurs on an integral point of $U$. Indeed over the geometric special fibre the Kummer torsor is connected because the line inertia images $r_L$ span. Twist by the prescribed unramified class and apply Lang–Weil and Hensel lifting as in [six-primes.md](six-primes.md), §5. We describe the corresponding statement at a transverse point on $L$.

Define $B_L\subset N/m$ by
$$
         a_L=0,\qquad
       \sum_{M\ne L,\ M\ni x}a_M=0
        \quad\text{for every geometric intersection point }x\in L.
$$
Here $a_M$ is the coordinate of the image in $P/m$. The conditions count both other lines through an Eckardt point. Fix a primitive root to write $F$ in coordinates $\Lambda/m$, on which the action is $\chi(g)g$, with $\chi$ the cyclotomic character and $g$ acting on the labels. When $s$ is Frobenius fixing $L$, let
$$
 Z_{L,s}=\{a\in B_L:\ a(sx)=\chi(s)^{-1}a(x)
                     \text{ for all }x\in\Lambda/m\}.
$$
These rows are ordinary scalar maps $F\to\mathbb Z/m$ invariant under local Galois.

A local class of tame residue $r_L$ occurs on a transverse point if and only if its unramified readings on $Z_{L,s}$ agree with the fixed geometric ones. To prove this, use the punctured normal bundle of the open line with all intersections removed. In a local parameter $w$ of the line the leading coefficient of $u_n$ on this bundle is
$$
                (u_n/w^{n_L})|_L\,d^{\,n_L}
$$
where $d\ne0$ is the normal coordinate. The formula glues under change of parameter and gives a torus map. At a transverse local point use $w=\pi d$. After removing the factor $\pi^{r_L}$ its unramified Kummer value is the specialization of this leading-coefficient map. Every residue point of the bundle is obtained this way by smooth lifting. Passing from a principal unit to its $m$-th power root is harmless since the residue characteristic does not divide $m$.

The geometric monodromy of this bundle's Kummer torsor has annihilator precisely $B_L$. Testing a character $a$, first the normal fibre forces $a_L=0\bmod m$. For a lift $n\in N$ divide by the $m$-th power involving $d^{n_L}$ using a rational trivialization. On the rational line the remaining divisor has orders modulo $m$ exactly the indicated intersection sums, including both branches at triple points. The trivialization contributes only multiples of $m$. A function on a geometric projective line with all orders divisible by $m$ is an $m$-th power. This proves the assertion.

Thus the possible unramified corrections in $F/(s_{\rm twisted}-1)F$ form the image of $B_L^\perp$, whose annihilator is exactly $Z_{L,s}$. For sufficiency, after twisting by the desired unramified class the geometric components, indexed by a torsor for $F/B_L^\perp$, have a Frobenius-fixed member precisely when the desired difference maps to zero in the coinvariants of that quotient. This follows by solving the affine fixed-point equation. A fixed component is geometrically integral and has a point by Lang–Weil. The uniform bound for this fixed $m$ follows by spreading the finite list of bundles and torsors out and using bounded complexity of the finite-field twists, as for the open surface. Coinvariants here require no semisimplicity assumption. In particular one must take exactly the invariant rows displayed above, even for primes dividing the order of the line group.

## 4. The reference primes

Let $W=H^1_{S'}(k,N/m)$, the finite group of classes unramified off $S'$. Set
$$
 \mathcal A_k=\{\Omega\in\operatorname{Alt}^2(\Lambda/m,\mathbb Z/m):
     \Omega(r_L,-)\in B_L\ \forall L,\quad
     \Omega(gx,gy)=\chi(g)^{-1}\Omega(x,y)\ \forall g\}.
$$
The inverse is essential. An invariant map $F\times F\to\mu_m$ uses the cyclotomic character on both inputs and on the output. For $(y,\Omega)\in W\oplus\mathcal A_k$ take on $U$
$$
 \alpha_{y,\Omega}=\langle\tau\cup y\rangle+
                         \tfrac12\Omega(\tau\cup\tau).
$$
The factor $1/2$ is available here since $m$ is odd. The residue at $L$ is an ordinary $\mathbb Z/m$-character on its field of definition. Indeed the linear part is $g\mapsto y(g)(r_L)$ on the line stabilizer. The quadratic part is the unramified reading against $\Omega(r_L,-)$ of the leading coefficient in §3. This row gives an ordinary scalar character invariant on the stabilizer. The character on the punctured normal bundle becomes trivial geometrically by the defining condition $B_L$, hence descends from the field of definition by inflation-restriction. The identity follows by writing the local Kummer class as its unit part plus the uniformizer times $r_L$. The two cross terms of the alternating form agree, with the same common tame convention as the linear term. At a large prime fixing the line these residue characters evaluated on Frobenius are precisely the local invariants of the test at every geometric transverse point, identifying $\mathbb Z/m$ with $\frac1m\mathbb Z/\mathbb Z$ and using a common tame sign throughout.

The negative sum of the old invariants over $S'$ vanishes on the common kernel of these character evaluations. Indeed the class then extends over $X$ by purity, and away from $S'$ it evaluates to zero on integral points of $U$ since both inputs are unramified. Its order modulo constants divides both $m$ and six. Apply the old Brauer hypothesis. This also explains why it is dispensable for $3\nmid m$.

By perfect finite abelian duality the negative old sum is a sum of stabilizer evaluations of the residue characters. More explicitly the subgroup of the dual generated by the evaluations has annihilator their common kernel, so contains exactly the functionals vanishing there. For each particular line the evaluations are a subgroup, since they are homomorphisms in the stabilizer argument. Take **one** element per line, allowing identity. If a prescribed Galois extension of degree coprime to $m$ is present, raise the chosen elements to a power divisible by this degree and congruent to one modulo $m$.

Realize the 27 evaluations by distinct good reference primes $q_i^*$ with a chosen prime above each, using Chebotarev on a common normal quotient. Write $L_i$ for the labels and $r_i=r_{L_i}$. The old invariants plus the transverse targets at these primes sum to zero for all tests. In particular the linear terms give by [Poitou–Tate duality, Milne I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf#page=65) a $b^*\in H^1(k,F)$ equal to $\tau(P_v)$ at $S'$, with residues $r_i$ at the references and unramified elsewhere. The annihilator of the free unramified parts is exactly $W$, as explained in [six-primes.md](six-primes.md), §4. No condition is put on the unramified readings of $b^*$ at the references.

## 5. Exchanging the references

Let $D/k$ be the compositum of the line field, $k(\mu_m)$ and the optional coprime-degree extension, and $\Gamma=\operatorname{Gal}(D/k)$. Write $s_i\in\Gamma$ for the chosen arithmetic Frobenius of $q_i^*$, $H_i=\langle s_i\rangle$, and $K_i=D^{H_i}$. The distinguished place $\nu_i^*$ of $K_i$ over $q_i^*$ has degree one and is inert in $D/K_i$.

As in [swap.md](swap.md), §2, we can require a new prime $q_i$ with the same $s_i$, with the same reference test evaluations, and a class $\theta_i\in H^1(K_i,\mu_m)$ with residues $1,-1$ respectively at the distinguished new and reference places $\nu_i,\nu_i^*$, locally zero over $S'$ and over every reference except $\nu_i^*$, unramified elsewhere. For detail, the scalar Poitou–Tate condition asks that the Frobenius evaluations at $\nu_i,\nu_i^*$ agree on the finite ordinary dual character group unramified outside the imposed local-zero places. In a common normal quotient prescribe for the new prime the image of an actual arithmetic Frobenius lift at the distinguished reference. This works because $\nu_i^*$ has degree one and the dual characters are unramified there, even if some conjugate data ramify over the same ground prime. Chebotarev supplies the new prime. This argument does not require $\mu_m\subset K_i$.

Take
$$
                 b=b^*+\sum_i\operatorname{cor}_{K_i/k}(r_i\theta_i).
$$
The references now have zero residues and demand only unramified realizations. The prescribed classes at $S'$ are unchanged. The only missing conditions are the unramified readings at each new prime on $Z_i=Z_{L_i,s_i}$. Their defects from the geometric target define elements of $Z_i^*=\operatorname{Hom}(Z_i,\mathbb Z/m)$.

## 6. The cyclotomic calculation for a pair of positions

For $i\ne j$ use $g$ representing a double coset $H_i g H_j$. Set
$$
 H=H_i\cap gH_jg^{-1},\quad E=D^H,\quad
 a_i=[H_i:H],\quad a_j=[H_j:g^{-1}Hg],\qquad
 d=\gcd(m,\{\chi(h)-1:h\in H\}).
$$
Then $E$ contains $\mu_d$. For a scalar Kummer class write ${}^g\theta_j$ for its transport, **including** transport of coefficients. Use the same $\mu_d$ coordinate via $\mu_m\to\mu_d$, raising to $m/d$. With Frobenius lifts $f_i,f_j$ at the distinguished new primes set
$$
       X_{ij}=({}^g\theta_j)(f_i^{a_i})\bmod d,\qquad
       X_{ji}=({}^{g^{-1}}\theta_i)(f_j^{a_j})\bmod d .
$$
These are well-defined unramified readings on $G_E$ and $G_{g^{-1}E}$, respectively. The first orbit contributes $X_{ij}\,g r_j$ to the unramified quotient at $q_i$, and the reverse contributes $X_{ji}\,g^{-1}r_i$ at $q_j$. Indeed the cosets in the first orbit are $s_i^a gH_j$ for $0\le a<a_i$. The local corestriction modulo the twisted $s_i-1$ reads the cocycle once at $f_i^{a_i}$ by the one-crossing transfer formula. In this quotient $g r_j$ is annihilated by $\chi(s_i^{a_i})-1$, since $s_i^{a_i}$ fixes the underlying label. This is precisely why the coordinate modulo $d$ suffices, as $s_i^{a_i}$ generates $H$. The same applies on the reverse side.

Reciprocity on $E$, using $\theta_i$ and ${}^g\theta_j$ modulo $d$ and the chosen identification of $\mu_d$ with scalars, gives
$$
                           X_{ij}=\chi(g) X_{ji}\pmod d .
$$
Indeed the two ramified new places are unique above their distinguished places since those places are inert in $D$. Their residue degrees over the ground places are $a_i,a_j$. Each tame residue is one, since transport includes the coefficient action. At the second place the unramified reading of $\theta_i$ in the coordinates on $E$ is $\chi(g)X_{ji}$. The reference contributions vanish by the imposed local zeros, and all others vanish by unramifiedness or the old local zeros. For $d=1$ both contributions in the quotients already vanish. The available pair change is therefore a scalar multiple of
$$
                 \boxed{(\,g r_j,\ \chi(g)^{-1}g^{-1} r_i\,)}
$$
projected to the two defect groups.

All forward values can be prescribed independently when choosing a new candidate prime. In fact the restrictions to $G_D$ of the transports of each earlier $\theta_j$ are indexed by $\Gamma/H_j$. They have independent full $\mathbb Z/m$-readings even on the kernel of the fixed normal quotient used in §5. A different tame inertia at a new prime detects each, since inertness makes the prime unique in $D$ and the fixed data are unramified there. When replacing $f_i$ by $h f_i$ for such a kernel element $h$, expand the $a_i$-th power. In $X_{ij}$ the change is a sum of readings on the $a_i$ distinct indices $s_i^{-a}gH_j$, with unit factors $\chi(s_i)^a$ from transport. These sums range independently modulo $d$ since different orbits are disjoint. Thus the asserted freedom follows by Chebotarev in a finite enlargement recording the earlier scalar characters.


## 7. Simultaneous selection and annihilator

Single-position contributions of $b^*$ and the corresponding induced term, minus the geometric target, have finitely many possible values in each $Z_i^*$. Use the pools of [eckardt-descent.md](eckardt-descent.md), §5, with 27 positions. Explicitly give each position $M$ candidates, ordered by positions, with independently prescribed uniform forward symbols between all earlier and later positions. These finite specifications are realizable by §6. For a constant $C$ bounding all colour counts and any subpools of size at least $M/C$, at least $cM^2$ transversals can be greedily chosen sharing no pair of candidates, since a given transversal excludes at most $\binom{27}2 M^{25}$ out of at least $(M/C)^{27}$. Thus any prescribed full pair pattern is absent with probability at most $\exp(-c'M^2)$, with constants depending on the fixed finite problem. A union bound over at most $2^{27M}$ subpool choices and the fixed number of patterns permits a choice realizing them all. Retain a largest colour class per position. The single-position terms are then fixed while the pair changes in §6 are freely available on the selected transversal.

A row tuple $z_i\in Z_i$ annihilates all these changes exactly when
$$
        z_i(g r_j)+\chi(g)^{-1}z_j(g^{-1}r_i)=0
                  \quad (i\ne j,\ g\in\Gamma).
$$
Indeed the formula is unchanged up to a unit factor under change of representative in its double coset, by the eigenrow conditions on $Z_i,Z_j$. Each expression is already annihilated by the relevant $d$ in $\mathbb Z/m$, so using only symbols modulo $d$ imposes exactly these conditions. With $g=1$ and $z_i(r_i)=0$ there is an alternating form $\Omega$ such that $z_i=\Omega(r_i,-)$. Every linear relation among the $r_i$ is a relation among the rows, as is checked by pairing against each spanning $r_j$. This works over $\mathbb Z/m$ without division. For each $i$, the other 26 columns still span. Therefore the equations for all $g$ enforce $\Omega(gx,gy)=\chi(g)^{-1}\Omega(x,y)$ on all pairs, and the row conditions enforce membership in $\mathcal A_k$. Conversely every such form gives an annihilator.

For each of these forms apply reciprocity to $\frac12\Omega(b\cup b)$. At the new primes the required geometric contributions are the same as the reference targets by §5. At the old places the prescribed local values remain unchanged. All remaining contributions vanish by unramifiedness. Thus the sum of the discrepancies from the target vanishes, which is exactly annihilation of the defect by the rows of this form, up to the common tame sign. Finite abelian duality now puts the defect in the subgroup of available changes. Select a transversal making every defect zero. Section 3 supplies the local realizations, and §2 gives the exact global valuations. This proves the assertion in §1.

## 8. Limits of this conclusion

The class and the 27 primes can vary with the modulus. Simultaneous congruences for any finite list of odd moduli follow by their least common multiple, including the same normalized valuations. No single finite-support class for an unbounded list follows. The torus point also need not satisfy the additive identities defining the image of $U$. In particular this result alone has no implication of rational solubility beyond the stated Brauer–Manin condition.
