# Twenty nonintegral places suffice for the entire bounded-exponent Brauer group of the open surface

This strengthens [twenty.md](twenty.md), including its control of **actual local points** at every place. We keep its notation $X,U,T,z,S_0$ and use [odd.md](odd.md) and [all-moduli.md](all-moduli.md) for the torus and quadratic operations.

**Theorem.** Let $m>1$, $S\supset S_0$ finite, and $P_v\in U(k_v)$ given for $v\in S$. Suppose the old points, completed arbitrarily elsewhere on $X$, satisfy the Brauer sums for the two-primary part if $2\mid m$, and the three-primary part if $3\mid m$. There exist a single adelic family $(P_v)\in U(\mathbb A_k)$ extending the given points and one $t\in T(k)$ as in [twenty.md](twenty.md), with its twenty prime support and exact valuation conclusions, such that simultaneously

* $(P_v)$ is orthogonal to **all** of $\operatorname{Br}(U)[m]$, which need not be finite,
* $(P_v)$ survives descent by **every** finite commutative étale torsor on $U$ of exponent dividing $m$, using a global class for each such torsor.

The old condition is necessary. No choice of $S_0$ depending on the new tests or on $m$ is required. Only the temporary enlargement internally in the proof depends on them. The optional prime splitting and exact old valuation variants of [twenty.md](twenty.md) are preserved, with the same qualifications. The count twenty is sharp for the simultaneous conclusion with one-line support and prescribed data. The family, the twenty primes and the torus point can depend on $m$.

## 1. Geometric residues

For a line $L$ and a geometric crossing $x\in L$, write $d_{L,x}(\beta)$ for the secondary residue of $\beta\in\operatorname{Br}(U)[m]$, first at $L$ and then at $x$. Choose compatible geometric coordinates for the Tate twists, taking the residue convention in which a uniformizer in the first slot of a cup with an unramified character gives that character. These values satisfy
$$
           \sum_{x\in L}d_{L,x}(\beta)=0,\qquad
           \sum_{L\ni x}d_{L,x}(\beta)=0 .
$$
The second follows from the residue complex of a smooth surface, for example [Artin–Mumford as in Colliot-Thélène–Skorobogatov, The Brauer–Grothendieck Group, Theorem 10.5.1 and (10.8)](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf#page=225). One can embed the geometric field into $\mathbb C$, since extension of algebraically closed constants preserves these Kummer orders. At a noncrossing point there is only one boundary branch, so its secondary residue is zero. The first relation then follows from the degree of the divisor of a rational function on the geometric projective line.

A line residue without any geometric secondary residues is a constant character over the field of definition of the line. Indeed the geometric projective line has no unramified character, and inflation-restriction gives the assertion. In particular on $\bar U$ the geometric Brauer group of exponent dividing $m$ injects into the cycle module of the bipartite graph of lines and crossings. Vanishing of all secondary residues gives a class on $\bar X$, which is zero by rationality. The connected ordinary line graph has 27 vertices and 135 edges and thus cycle rank 109. Each Eckardt point replaces one triangle by a three-spoke star and lowers this rank by one, giving $109-e$ for $e$ Eckardt points. This proves the finite bound needed below.

In fact
$$
                    \operatorname{Br}(\bar U)[m]\simeq
                   (\mathbb Z/m)^{109-e}
$$
as groups, and every such class is a sum of geometric unit symbols. Here is a finite integral verification. At an ordinary edge $L,M$, the symbol of $u_a,u_b$ has secondary residue $a_L b_M-b_L a_M$ in the chosen coordinates. For the abstract graph before contracting any triangle, [geometric_brauer.py](geometric_brauer.py) forms this integer matrix on a basis of $N$, with 190 columns and 135 rows. Eliminating unit pivots gives a minor of determinant $\pm1$ of size 109. Thus these columns fill the integral cycle lattice, and after reduction they fill every finite cycle module. At an Eckardt triple the three edge readings are sent to their oriented sums at each of the three vertices. This surjects onto the allowed three spoke values with sum zero, with kernel the triangle cycle, integrally. Lifting the three values independently for each such triple preserves the line sums, since the triangles have disjoint edge sets. The same unit formula gives exactly the pushed-forward readings at each triple. This proves equality. The arithmetic image in this geometric group is killed by the number of roots of unity in a splitting field of the lines, since the remaining action after fixing all labels is just an inverse cyclotomic twist.

## 2. Algebraic tests and commutative covers

By $\operatorname{Pic}\bar U=0$ and the unit normalization,
$$
          \operatorname{Br}_1 U
                 \simeq H^2(k,\bar k[U]^\times)
                 \simeq\operatorname{Br} k\oplus H^2(k,N)
$$
by Hochschild–Serre. Every element of the second summand killed by $m$ lifts from $y\in H^1(k,N/m)$ by the exact sequence of multiplication by $m$. Its Brauer representative, up to the harmless sign of the connecting map, is
$\langle\kappa_m(z)\cup y\rangle$. Indeed take an integral cochain lift $y'$ and a geometric $m$-division $s$ of $z$. The differential of $s\cup y'$ identifies that cup with the negative of the unit cocycle $u(dy'/m)$. Thus every global $t$ with $t/z(P_v)\in T(k_v)^m$ everywhere already gives zero sums for all of $\operatorname{Br}_1(U)[m]$, even for characters ramified outside the initially chosen finite sets.

Likewise for a finite commutative $k$-group $F$ killed by $m$, every class in $H^1(U,F)$ is the pushforward of $\kappa_m(z)$ by a $k$-map $T[m]\to F$, up to a constant in $H^1(k,F)$. Over the algebraic closure Kummer theory gives $H^1(\bar U,\mu_m)=N/m$ since $\operatorname{Pic}\bar U=0$. Evaluation against all geometric characters of $F$ therefore identifies a geometric class with a homomorphism $F^\vee\to N/m$, equivalently a map $T[m]\to F$. For a class over $k$ the map is equivariant and subtraction of this pushforward leaves an inflated class. Applying the same pushforward to $\kappa_m(t)$ and adding that constant supplies the simultaneous global witnesses.

By §1 it remains to satisfy the sums for just a finite subgroup $\mathcal B\subset\operatorname{Br}(U)[m]$ generated by representatives of its quotient by the algebraic subgroup of exponent dividing $m$. These representatives may have geometric residues along the boundary. This is the new point in §§3–5.


## 3. The joint local image

At a sufficiently large good prime where Frobenius $s$ fixes $L$ consider a transverse point away from all other lines, with boundary valuation one. In addition to its unramified $F_m=T[m]$-reading after removing $r_L\kappa_m(\pi)$, record
$$
                 \delta\in\mathcal B^*=\operatorname{Hom}(\mathcal B,\mathbb Z/m)
$$
given by the local invariants of $\beta\in\mathcal B$, in units of $1/m$. These are the Frobenius readings of the ordinary residue characters $\partial_L\beta$ on the open line. To see this directly, after spreading out let $R$ be the henselization of the regular local model at the reduction point, with line equation $w=0$. The residue extends over $R/(w)$ and lifts to an unramified character over $R$ by henselianity. Subtract its cup with $w$ in the fixed convention. The difference extends over $R$ by purity, as its only possible ramification was at $w=0$. Pulling back along the integral section removes this difference since the local integer ring has trivial Brauer group. The remaining cup evaluates as claimed.

The joint image of transverse points is an affine coset in
$$
                   F_m/(s_{\rm twisted}-1)F_m\oplus\mathcal B^* .
$$
Its annihilating rows are exactly the pairs $(a,\beta)$ with $a$ an ordinary scalar map on $F_m$ invariant under local Frobenius, $\beta\in\mathcal B$, and
$$
          a(r_L)=0,\qquad
          a\left(\sum_{M\ni x}r_M\right)+d_{L,x}(\beta)=0
                \quad(x\in L\text{ a crossing}).
$$
In the row notation a primitive root has been chosen to write the geometric coordinates. Indeed, on the punctured normal bundle used in [odd.md](odd.md), §3, take the product of the leading-coefficient Kummer torsor and the torsor recording the residue characters of $\mathcal B$. The latter exists by decomposing the finite abelian group into cyclic factors, since the orders of their residue characters divide the corresponding orders. Testing a row, vanishing of its geometric monodromy first requires zero order on the normal fibre, then exactly the indicated vanishing of the combined orders on the punctured projective line. Conversely these conditions kill the geometric character by Kummer on that line. Taking coinvariants and twisting as in that note proves sufficiency using Lang–Weil on a Frobenius-stable component. Consequently for each annihilating pair the joint reading is fixed, and satisfying all those readings suffices. There is no assertion that either projection alone is free.

## 4. The reference tests

Use modulus $M$ and central extensions for **all** Galois-equivariant alternating pairings $\Omega:F_m^2\to\mu_m$ from [all-moduli.md](all-moduli.md), §1, taking $M=m$ when odd. Take the same linear tests at modulus $M$. In place of the former quadratic tests take the finite list
$$
          Q_\Omega(\kappa_M(z))+\beta
$$
over all pairs $(\Omega,\beta)$ with $\beta\in\mathcal B$ satisfying
$$
      \Omega\left(r_L,\sum_{M'\ni x}r_{M'}\right)+d_{L,x}(\beta)=0
                         \quad\text{at every incidence }(L,x).
$$
In this expression use the embedding of the order-$m$ Brauer values into the order-$M$ group. By the pure uniformizer and polarization formulas of [all-moduli.md](all-moduli.md), §3, the secondary residues of the quadratic term are exactly the displayed first term. Its pure uniformizer character has no geometric secondary residues. Thus the sum, even when its individual terms have nonconstant line residues, has only constant line residues by §1. This is precisely what is needed by the reference argument.

Temporarily enlarge $S$ to $S'$ as before for this finite collection, with integral surface points at the added places. Whenever a combination of tests has all line residues zero it extends over $X$. The old functional on that combination is zero by the assumed sums, since its order divides $M$ and $M$ has the same prime factors as $m$. Its evaluations away from $S'$ on integral open points are zero. The geometric restriction of each test extends over $\bar X$ by its constant line residues. Hence the omitted-label argument of [twenty.md](twenty.md), §2, applies to these tests unchanged. The twenty reference primes and preliminary global class at modulus $M$ therefore exist. In the exchange step preserve their readings on the combined tests.

## 5. Simultaneous correction

At the twenty new positions choose tentative $\delta_i\in\mathcal B^*$ with
$$
                 \sum_i\delta_i=-\sum_{v\in S'}\delta_v .
$$
In addition to the pair changes on the torus readings of [odd.md](odd.md), §6, allow arbitrary changes on these twenty components with total zero. They are formal variables for the target local invariants, to be realized by §3 after the corrections. The single-position defects used to colour the finite pools are the discrepancies on the joint rows of §3 for these tentative values and the unramified torus part of the preliminary class and the position's own term. For each candidate subtract the geometric joint readings there. The same pool selection argument works since there are only finitely many colours.

A tuple of joint annihilating rows $(a_i,\beta_i)$ killing all the new changes has a **common** $\beta_i=\beta$ by the zero-sum freedom. Its first components satisfy the earlier pair identities, with $a_i(r_i)=0$. By [twenty.md](twenty.md), §3, they come from a Galois-equivariant alternating form $\Omega$. Their displayed incidence equations in §3 hold at the retained lines. They propagate to the omitted lines by the forest argument of that note, since both summands have zero sums around every line and every crossing by §1. Thus the pair $(\Omega,\beta)$ is one of the combined reference tests of §4.

For the actual exchanged class $b_M$ use reciprocity for $Q_\Omega(b_M)$. Add the zero total of the old actual and new tentative $\beta$-invariants. The combined reference target sum is zero by construction, and the combined target at each new position agrees with its reference by the preserved Frobenius readings. The difference of these two global sums is precisely the pairing of the defects against the indicated tuple. This follows from the polarization formula of [all-moduli.md](all-moduli.md), §3, together with the local formula of §3 above. Thus every annihilator kills the defect. Finite abelian duality and the pool argument give a transversal and changed $\delta_i$ making all joint defects zero. The local realization criterion now supplies actual points with the required readings and invariants at the new positions. All other places outside $S'$ use integral realizations with zero $\mathcal B$-evaluations.

Pass to the global torus point exactly as in [twenty.md](twenty.md). Section 2 of the present note then handles every remaining algebraic test and commutative torsor. If exact valuations at every old finite place are desired, apply the result at the larger modulus of [twenty.md](twenty.md), §6, and retain the same local family after the adjustment. This proves the theorem.

## 6. Quantifiers

In particular, on projecting to any finite set of old places, the family surviving all exponent-$m$ Brauer and commutative descent tests on $U$ has exactly the allowed old projections of $X$ for the relevant primary parts, subject to the given open-point condition. Necessity follows from [line-brauer.md](line-brauer.md), §2. A finite list of arbitrarily chosen finite-order tests is covered by their least common multiple. There is no claim of an adelic point of $U$ surviving all unbounded orders at once. Even with twenty new places at each stage, their locations can escape every finite set.
