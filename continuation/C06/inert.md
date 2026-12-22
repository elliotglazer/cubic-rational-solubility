# C06 Z. Adjusting the inert count on a fixed third output

This note uses the prime searches with three vertex families of C08/selectors.md. It supplies a way to obtain a **variable number of additional pairs of inert places**, with no change in the branch at those places. A dense triangle removal argument replaces a large baseline of inert changes. The additional labels are chosen before increasing the search height. The number of actual inert changes is bounded independently of the number of labels.

## 1. The assertion

Use the hypotheses of C08/selectors.md §§1,4–6 on its three normalized successful edge weights, including the uniform successful lower bound for fixed coarse labels, and compatibility of the prescribed local ideals at all additional sites. We give the minor change to the normalization needed below. Allow the upper roughness cutoff exponent $\xi$ to be fixed and small. In particular its size does not need to depend on any graph removal threshold below. There is no new assertion on the uniformity of prime-counting errors in any number of fixed sites.

Take any fixed $r\ge1$, and coarse labels
$$
       A,B,C\in(\mathbb Z/m\mathbb Z)^r
$$
on the three vertices $a,b,c$, respectively. These letters refer to vertices or finite labels only in this note. The **matching** is $B=A+C$. For each position $j$ add $m$ large good inert places, indexed by $i\in\mathbb Z/m\mathbb Z$. The angular choices below give zero branch label at every such place. All other old local prescriptions may be kept. On the companion and omitted axes the full list of changes from the unramified profile in position $j$ is
$$
 \begin{cases}
 \varnothing,& B_j=A_j+C_j,\\
 \{A_j+C_j,B_j\},& B_j\ne A_j+C_j.
 \end{cases}                                                       \tag{Z1}
$$
Both changes in the second case are to full sign and zero ordinary condition. Each such position therefore adds two to each sign-minus-ordinary index.

Consider any restriction of the successful matching mass having relative normalized lower bound $\delta>0$ independent of $m$. Besides the matching, the restrictions may be arbitrary edge restrictions on $ab,bc,ac$, with arbitrary dependence on the common divided variables. One may also keep any **fixed finite alphabet** of readings on each of $ab,bc$ at their matching values. Then for $m$ sufficiently large, outside an arbitrarily small normalized matching mass, the same $a,c$ and divided variables of that matching search admit, for **each subset** $J\subset\{1,\ldots,r\}$, a possibly different $b$ giving exactly $J$ as the set of changed positions. The resulting searches are successful and respect the edge restrictions and finite readings. The $ac$ data include the entire third output and its factorization. Thus $J$ can be chosen after observing those data.

More generally, at each changed position one can forbid a set of values of $B_j$ of relative size at most a sufficiently small constant, depending arbitrarily on $ac$ and the divided variables. Include the matching value itself among the forbidden values. For instance at each position one can give the sites many balanced colors and require the two changed sites to be of different colors, provided the reciprocal number of colors is sufficiently small. This does not assert the linear independence of the evaluations at the two sites for a prescribed small-dimensional space.

The following are **not** edges: a condition requiring an arbitrary extra function of all three vertices simultaneously, a prescribed fresh cochain of one norm evaluated at a prime of the other, or an unrestricted third-order pairing. No transfer of such conditions is claimed.

## 2. The local labels

Write $v,t\in K=k(\zeta_3)$ for the two inputs in C08, $s=vt$, with $v$ on $ab$, $t$ on $bc$ and $s$ on $ac$. The third output is $G(s)$ and the other two $P(v),H(t)$. At the new inert places take $w=\gamma=0$. The unramified sign classes $u,U$ are automatically zero there. Use the local normalized coordinates
$$
        S=a_C s,\quad D=a_D t,\qquad
        G=\operatorname{Im}(S^3),\quad H=\operatorname{Im}(D^3),
        \quad P=\operatorname{Im}((S/D)^3).
$$
Here the two lower-case roots stand for the cube roots of the norm-one coefficients of C08; they are unrelated to the vertex labels. Multiplication by a common fixed unit or a fixed cube of a local unit is immaterial. All new places are away from six and the finitely many bad coefficients.

Choose $S,D$ near one in the unramified quadratic extension, using the input balls of C08. Set $j_*=\sqrt{-3}$ and take a uniformizer $\pi$ of the base completion. At the site indexed by $i$ choose $m$ lifts $z_l$ of distinct residue elements. Through precision eight let the two vertex multipliers on $a,c$ be
$$
       1+j_*\pi^6 z_{A_j},\qquad
       1-j_*\pi^6 z_{i-C_j}+j_*\pi^7.
$$
The multiplier on $b$ is the inverse of $1+j_*\pi^h$, where $h=1$ for $B_j=i$, $h=3$ otherwise. As in C08, $S$ uses the product of the first two multipliers, $D$ uses the $c$ multiplier divided by the $b$ multiplier. The constant parts of the divided variables can be chosen sufficiently close to the normalized scalar roots. Thus
$$
       g=v(G)=\begin{cases}7&A_j+C_j=i\\6&\text{otherwise},\end{cases}
                         \qquad v(H)=h .
$$
Since $g>h$, the relation
$$
          N(D)^3 P=\operatorname{Re}(D^3)\,G-\operatorname{Re}(S^3)\,H
$$
gives $v(P)=h$. The base residue field has order $2\bmod 3$, so a local cube class is determined solely by valuation modulo three. The branch label is $[H/P]=0$. The common scalar label on the omitted and companion axes has valuation $g+2h\equiv g-h\bmod3$, proving (Z1). The paired ratios are near $-1$, giving the ordinary type $G$ lower adjustment. At the sites where all labels are trivial, the near-origin points and the models have only unramified lower terms. At a changed site the omitted sign condition is full. The local branch is everywhere unramified.

The norm-plane congruences of C08/selectors.md §8 permit the positive orders $h$. They apply also at an inert quadratic site since the two **cyclic cubic** local algebras are split and each chosen projective root simple. The fixed additive local density is the same on the normalized divided boxes. One uses unit components in the quadratic field. In the linear scaling of the three vertex multipliers only their prescribed angular classes matter. The extra multipliers supported at split marker primes can be chosen with these finitely many inert congruences.

At each position exactly one of the $m$ sites has $h=1$ and the other $m-1$ have $h=3$, hence the quadratic ideal contributions of both input forms are constant. One may use $m$ even to make their total at a position even. More generally if the sites have the same Frobenius readings in the required old abelian product fields over each cubic root field, with the same oriented root chosen, then their total is always $3m-2$ copies of those readings. This checks independence of the position, **not** automatic compatibility of any extra Frobenius restrictions. The total must still be included when choosing the initial rays. The matching index $i=A_j+C_j$ is *not* the index where one should prescribe the two readings independently. The ideal of either input at these sites depends only on $B$.

## 3. Making the upper averages arbitrarily accurate at fixed cutoff

Here is a refinement of the normalization in C08/selectors.md §6. It is needed because the triangle removal constants may be very small compared with a fixed power of the lower bound. Keep its even positive Bonferroni upper polynomial in each block. Divide by the **exact expected value of that polynomial in the independent-prime model**, where a single edge has its true forbidden residue probability at each prime. Use the product of these normalizations over the blocks. It is between the survival product and a fixed constant times the survival product, by the block tail estimate there. Normalize the successful edge indicators by the same quantities. This changes the given normalized lower bound by at most a fixed factor. Fix the truncation parameter and the exponent $\xi$ once, with sufficient room for the twelve-edge upper count.

For any subproduct of the twelve edges on two copies of each vertex, the corresponding average of upper weights is $1+O(\eta)$ for arbitrarily prescribed $\eta>0$, with all coarse labels fixed. The lattice and marking estimates are those of C08. The one modification is as follows. At each prime of a block compare the joint law of the at most twelve forbidden indicators with the law having independent edges and the same individual marginals. The total variation distance is $O(q^{-2})$, except at a root collision, when it is $O(q^{-1})$, where $q$ is the norm. Indeed the probability of two or more forbidden events is bounded by the sum of pair probabilities and the one-event probabilities are prescribed. The elementary overlap estimates of C08 apply after conditioning on all vertex multipliers.

The prime laws are independent in the lattice main term. Telescope inside each block, changing one prime at a time. Conditional on that prime's outcome, the absolute expectation of the product of upper polynomials is bounded by a fixed constant. For $D$ the number of primes with at least one incidence in the block, the product is at most $2^{12D}$; all other primes are independent with incidence probabilities $O(1/q)$ and bounded total by the block construction. Thus the error in a block is bounded by a fixed constant times the sum of the total variation bounds. Its independent-edge expectation is bounded below by its independent survival product, uniformly positive in a block. Multiplying block estimates therefore gives total relative error bounded by
$$
          \exp\left(C\sum_p q^{-2}+
                     C\sum_{p\ \rm collision}q^{-1}\right)-1 .
$$
The collision averaging of C08 §6 makes its average arbitrarily small by the choices of cutoff for fixed primes, exponent-vector dimension and finite directions. This argument does not require sending $\xi$ to zero. Even if the fixed data depend on $m$, the large cutoffs and directions may be chosen **after** $m$, and the height taken to infinity last.

All the same claims hold for subproducts with one copy of some vertices. In particular they imply a conditional linear-forms condition for almost all choices of the divided variables. For each fixed set of coarse labels and each subgraph average $W$ on its fine vertex fibers, use its first moment and the second moment on two disjoint copies to get $\mathbb E|W-1|^2=O(\eta)$. For the twelve-edge product itself the latter use would require up to twenty-four edges. One can take room for twenty-four edges directly, with four copies of each vertex, by choosing the fixed $\xi$ small enough at the start. The collision proof and the near-uniform block bound are unchanged with this fixed number of edges. There are finitely many label choices, so we can impose all required estimates simultaneously outside an exceptional set of as small a measure as desired. Its successful matching mass is also small, by the second moment for a single matched triangle using disjoint fine copies and Cauchy. The height threshold and all errors may depend on the final finite choices.


## 4. A relative triangle calculation

We include the argument so that the needed pseudorandomness condition is explicit. Work on any one set of fine fibers with the divided variables fixed and nonexceptional. Write $x,y,z$ for the nonnegative upper weights on $ab,bc,ac$. Assume the average of every subproduct of the two-copy twelve-edge graph is $1+o(1)$. The error can be made arbitrarily small in the order of choices of §3. For arbitrary $0\le X\le x$, $0\le Y\le y$, $0\le Z\le z$ there are functions $0\le X',Y',Z'\le1$ on the same pairs of fibers such that
$$
          \mathbb E XYZ=\mathbb E X'Y'Z'+o(1).                     \tag{Z2}
$$
The replacement for each edge uses that edge only; it works with every choice of the other edges and of the remaining vertex's coarse label simultaneously.

First use the cut norm $\|f\|_\square=\sup|\mathbb E f(a,b)u(a)v(b)|$ over real $|u|,|v|\le1$. Twice applying Cauchy gives
$$
        \|x-1\|_\square^4
                 \le\mathbb E\prod_{i,j=0}^1(x(a_i,b_j)-1)=o(1).
$$
There is a bounded model $X'$ with $\|X-X'\|_\square=o(1)$. Indeed otherwise for some fixed $\epsilon>0$, separation of the convex set of functions between zero and one, thickened by the cut-norm ball of radius $\epsilon$, gives a convex combination $F$ of products $u(a)v(b)$ with
$$
                   \mathbb E XF>\mathbb E F_++\epsilon .
$$
Here the dual unit ball is the convex hull of these products, by its defining inequalities. Since $0\le X\le x$, this implies $\mathbb E(x-1)F_+>\epsilon$. Uniformly approximate $t_+$ on $[-1,1]$ by a fixed polynomial to precision $\epsilon/6$. Every nonnegative power of $F$ is again a convex combination of products bounded by one. Since $\mathbb E(x+1)=2+o(1)$ the inequality contradicts the cut estimate. The two other edges are treated identically.

Write $D=X-X'$, so $|D|\le1+x$. The following observation will be used twice. For $|V|\le1+y$ put
$$
                     Q(a,c)=\mathbb E_b D(a,b)V(b,c).
$$
Then
$$
      \mathbb E_{a,c}(z(a,c)-1)Q(a,c)^2=o(1).                       \tag{Z3}
$$
Expand the square using $b,b'$. Apply weighted Cauchy in $a,b,b'$ with weight $(1+x(a,b))(1+x(a,b'))$, duplicating $c$ and removing the two $D$ factors. The initial cost is bounded by the subproduct hypothesis. Apply weighted Cauchy in $b,b',c,c'$ with weight $\prod_{i,j}(1+y(b_i,c_j))$, duplicating $a$ and removing the four $V$ factors. The other initial costs are bounded in the same way. The final expression is the average of
$$
          \prod_{i,j}(1+x(a_i,b_j))
          \prod_{i,j}(1+y(b_i,c_j))
          \prod_{i,j}(z(a_i,c_j)-1),
$$
which is $o(1)$ by expansion. This proves (Z3).

If $|V|\le1$ then $\mathbb E|Q|\le\|D\|_\square$ by testing against the sign of $Q$ for each $c$. Also $|Q|\le\mathbb E_b(1+x(a,b))$, which is $2+o(1)$ in $L^2$ by the subproducts. Consequently $\mathbb E Q^2=o(1)$ by Cauchy. With (Z3), weighted Cauchy yields $\mathbb E D V W=o(1)$ for every $|W|\le1+z$. Interchanging the two vertices gives the same conclusion with $V$ unbounded and $W$ bounded. In particular for arbitrary $|V|\le1+y$ we get $\mathbb E |Q|=o(1)$ by using $W=\operatorname{sgn}(Q)$. Now the majorant $\mathbb E_b(1+x(a,b))(1+y(b,c))$ is $4+o(1)$ in $L^2$ by the same subproduct hypothesis. Repeating the preceding Cauchy argument gives $\mathbb E D V W=o(1)$ for both factors unbounded under their majorants. Replacing all three edges in turn proves (Z2).

## 5. The matching argument

Fix the divided variables outside the exceptional set. Fix one of the finitely many pairs of required edge colors on $ab,bc$, retaining only the corresponding successes. Fix a nonempty subset $J$ of positions to change, and fix the coarse labels on $a,c$ outside $J$, with the required matching label on $b$ there. All remaining coarse fibers have size $L=m^{|J|}$. On the $ac$ edge retain only those successes for which **no** allowed completion in $b$ exists with the chosen edge colors and the requested changed positions. This restriction is a function of $ac$ for the fixed data, however hard it may be to evaluate.

For each remaining coarse label $A,C$ and $B$, apply (Z2), using common bounded edge models for each pair of coarse labels. The resulting bounded graph has total triangle density at most
$$
                         |J|/m+o(1)                                \tag{Z4}
$$
in the case of mere unequal labels. Indeed there is no original triangle for any triple in which $B_j\ne A_j+C_j$ for all $j\in J$. In the version with forbidden sets depending on **fine** $a,c$, split the $ac$ weight by its finite list of forbidden coarse tuples, use separate cut models for these pieces in (Z2), and require their sum to be bounded by one. This can be done by the same separation argument, now with the simplex of nonnegative functions of sum at most one. The separating functions are finite lists $F_i$ with sum of dual norms at most one; the support function of the simplex is $\max(0,F_1,\ldots,F_s)$. Approximate this continuous function uniformly by a polynomial on the finite cube and use the same cut estimate. The number of pieces can be large but is fixed after $m$. The bounds on the forbidden fractions then give $|J|\beta+o(1)$ in (Z4), where $\beta$ is the maximum forbidden fraction. Here the retained $ac$ edge for the bounded graph is the sum of the pieces.

We recall why a small triangle density in a bounded tripartite graph permits deletion of edges of small total density to make it triangle-free. Discard edges of weight less than $\epsilon$ at cost at most $3\epsilon$. The remaining unweighted graph has triangle density at most $\epsilon^{-3}$ times the weighted one. For a small parameter $\alpha$ partition its three parts into boundedly many cells so that, outside pairs of cells of total product measure at most $\alpha$, all bipartite pairs are $\alpha$-regular. This follows by energy increment: for each irregular pair choose two witness subsets of relative measures at least $\alpha$ with density differing from the cell average by more than $\alpha$. Refine each cell by all its witnesses. The sum of the three mean squares of the conditional edge densities increases by at least $\alpha^5$ if the bad measure exceeds $\alpha$. It is bounded by three and the number of cells in each stage is bounded recursively by the preceding numbers. No equitability is needed. Delete irregular pairs, pairs of density at most $3\alpha$, and all vertices in cells of measure less than $\alpha$ divided by the total cell bound. The total cost is $O(\alpha)$. In a surviving triple of cells with all three pairs present, all but a $2\alpha$ fraction of the first cell have at least $2\alpha$ relative neighborhood in both others. Regularity of the third pair gives relative edge density at least $2\alpha$ between those neighborhoods. Thus such a triple would give a fixed positive triangle density in the original graph depending only on $\alpha$. This proves the stated removal property as the weighted density tends to zero.

Apply this property to (Z4). The **normalized matching mass** in the bounded graph is also small. For example the contribution of deleted $ab$ edges to matching triangles, averaged over $A,C$ with $B=A+C$, is at most their ordinary average over $A,B$: these labels are in bijection and the other two weights are bounded by one. This holds on all three sides by the Latin-square property. Hence the sum of the deletion costs bounds the matching mass. Applying (Z2) on each matching triple transfers the conclusion to the original normalized successful weights. This uses the fact that the matching has at most one coarse third vertex for each pair, while no uniqueness of fine labels is needed.

Average over the previously fixed labels and divided variables. The exceptional part was arbitrarily small by §3. Take a finite union over the edge colors and all sets $J$. This proves §1. For successive choices one must check the quantifiers: $r$, the alphabet sizes and the required positive lower mass are fixed first, the permitted forbidden fraction is then chosen small enough, and $m$ taken sufficiently large. Only then is the full accuracy of §3 imposed. It is not enough that the mass on nonmatching triples be positive; the argument uses the lower bound specifically on the matching.


## 6. Positive mass after changing a prescribed subset

Here is a strengthening needed when ruling out further bad events by upper estimates. Suppose a portion of the normalized matching mass at least $\delta>0$ has a required nonempty subset $J$ determined by the $ac$ data and any two fixed edge colors. A finite partition by subsets and colors is allowed. Retain this $ac$ condition and the fixed edge colors on changing $b$. Impose $B_j=A_j+C_j$ outside $J$, allowing each $B_j$ with $j\in J$ to vary uniformly and independently. Provided the permitted mass on the matching can be expressed with the same three edge restrictions as in §§1,5, the resulting normalized mass with **every** $j\in J$ unequal is bounded below by a positive constant independent of $m$ for $m$ large enough.

In fact apply §4 to all three weights with these restrictions, conditioning on the fixed coarse labels outside $J$ and the divided variables. This time do not remove an $ac$ merely because an allowed completion already exists. A positive fraction of the conditional averaged matching masses must exceed $\delta/2$ (or a smaller fixed threshold after the finite partition). The upper bound for the matching mass of a nonexceptional fiber is $1+o(1)$ by (Z2). On every such fiber where it exceeds the threshold, the deletion argument of §5 forces a positive lower bound, depending only on that threshold, on the **ordinary** triangle mass of the bounded model. Otherwise deletion at less cost than the threshold would contradict the matching mass. Removing the triples with one or more equalities costs at most $|J|/m$ in this model. Applying (Z2) on each remaining coarse triple proves the assertion. If the prescribed subset is empty there is no need to change the search.

Thus the lower bound on this changed search can precede any accuracy requirement of the form $m^{-c}$ or smaller, as long as its original matching mass and the numbers of colors and positions were fixed before $m$. It does not give a bound uniform in an alphabet whose size increases with $m$.

## 7. A weighted estimate for the changed positions

Fix any one $j\in J$, and write $e_i$ for the $i$th standard basis vector of $\mathbb F_3^m$, with indices modulo $m$. Let $L_{ab}$ and $R_{bc}$ be arbitrary maps to $\mathbb F_3^m$, allowed to depend also on the common divided variables. On the distribution of §6, with the $B_j$ labels free, one has
$$
       \mathbb E XYZ\,1_{\{e_{A_j+C_j}=L_{ab}+R_{bc}\}}
                                  \ll m^{-1/4}.                    \tag{Z5}
$$
This upper estimate needs only bounded linear-forms moments and is uniform in those two maps. One can absorb any function of $b$ alone in either map. Taking a finite union over any bounded list of such equalities is allowed. In particular the conclusion holds for a nonzero multiple of the standard vector. It would be false in this form if the code were an additive map on the index group.

For the proof condition first on the coarse labels **outside** position $j$; their matching restrictions then cause no loss. Leave all fine vertices, $A_j,B_j,C_j$ and the two common divided variables random. Bound the weights by $x,y,z$. Use Cauchy with weight $x_{ab}$, duplicating $c$, and again with weight $y_{bc_0}y_{bc_1}$, duplicating $a$. The initial costs are bounded by §3. The fourth power of the left side is bounded by a constant times
$$
    \mathbb E
      \prod_{i=0}^1 x_{a_i b}y_{b c_i}
      \prod_{i,l=0}^1 z_{a_i c_l}
      \prod_{i,l=0}^1
      1_{\{e_{A_{i,j}+C_{l,j}}=L_{a_i b}+R_{b c_l}\}} .
$$
If all four equalities hold, the two diagonal sums of standard vectors are equal. In characteristic three the sum of two such vectors determines the unordered pair of indices with multiplicity. Consequently $A_{0,j}=A_{1,j}$ or $C_{0,j}=C_{1,j}$. The probability of this event on coarse labels is at most $2/m$. The conditional upper moment after freezing **all** coarse labels is bounded by §3, proving (Z5).

For a code with each coordinate repeated $d$ times, a failure giving the same equation outside $h$ arbitrary exceptional positions is also negligible if $d>h$. Indeed one can use **one common repetition index** among $1,\ldots,h+1$ free of exceptions for every coordinate, and apply (Z5) after projecting to that index. This avoids a loss depending on $m$ from enumerating the exceptional positions.

## 8. Edge additivity of the second lower test on private probes

This calculation explains the applicability of (Z5) to the active ordinary columns of [AA](schedule.md). Use $h=0$, fixed $w,\gamma$, the literal norm inputs $c=H/P$, and the ordinary lower functional in reverselower:obstruction. In the code bank suppose $J_1,\ldots,J_d$ are fixed ordinary characters supported at private common split sites with normalized paired points as specified below, zero at all other originally nontrivial places. They may have unramified values at the added inert and other good switches. The private site set is fixed in advance, including the union over all alternative activations. Use differences between two candidate aggregates for the same position. In particular their evaluations at the equality and aggregate cuts are zero. All candidate supports must have $w=\gamma=u=U=0$.

There are linear readings
$$
                \Lambda(J)=\Lambda_{ab}(J)+\Lambda_{bc}(J)
                           \quad (J\in\langle J_1,\ldots,J_d\rangle)
                                                                  \tag{Z6}
$$
on the **entire** code space whose values agree with $\mathcal P(0,J)$ whenever that test is admissible, has zero evaluation at all four moving $H,P$ primes, and the following local conditions hold. No admissibility of the other individual code vectors for that search is needed.

* At each private site $q$ one can take $p_q=0$ for an actual compatible lower lift for the given global paired root convention. For instance use the normalized branches of [Y](projection.md) and [L](fixed.md) with the direction of $\tilde d$ near a scalar, so the two paired points before negation are near the same flex and have synchronized first divisions. The product root is $a_C^2s/\bar s$. At the common switches of C08/selectors.md §8 with $g<h$, the ratios are both small and their normalized $Z$-ratio is close to that product root because $\tilde d$ has component ratio close to one. The root-of-unity discrepancy is then trivial as in [L](fixed.md) §5. This also applies when such a site has trivial labels. If the entire vector $J$ has zero localization at a site, no condition on its actual lift there is needed.
* At the good unramified branch places outside the supports the cochain $p_q$ may be taken unramified when the character $J$ is unramified. This includes **every moving $G$ prime** and every inert switch. Indeed the branch has good unramified data, and an actual local branch lift there is unramified. Any ramified paired discrepancy is absorbed in $b_{0,q}$ as in the type $G$ verification of C08/result.md. In the functional for $(0,J)$ the tested entry is $p-p_q$, not $b_0$ or the sum of the paired bottom entries.

To prove (Z6), choose the global roots defining the cocycle of $c$ by quotient of independently chosen roots for $H,P$. These depend on $bc,ab$, respectively. Choose the common paired product root as above. At the original places the local classes of $H,P$ are fixed. Every other place of varying valuation modulo three for either form has $w=0$ (good norm terminals, inert changes and the other eligible auxiliary sites). Thus the difference of any two allowable $H$ values cups trivially with $w$ locally everywhere, and similarly for $P$. In using this statement, restrict each edge family to its successful searches and include the specified old input congruences. The original data where $w$ is nonzero are fixed on the two input balls, independently of the edge choices.

Choose reference allowable edges $H_*,P_*$. One may take these from a common successful pair, or use any fixed reference roots with the same required local cup sums. Then choose separately
$$
 \begin{split}
 dp_*&=([H_*]-[P_*])\cup w+U\cup\gamma,\\
 dp_H&=([H]-[H_*])\cup w,\qquad
 dp_P=([P]-[P_*])\cup w .
 \end{split}
$$
Existence follows by Brauer injectivity and the branch top. Use the cochains $p=p_*+p_H-p_P$. Because $h=0$, the other lower cochain may be chosen separately and does not enter this test. Computing over $K$ and dividing by two is equivalent. The references can be chosen once per pair of divided variables, consistently across all coarse vertices.

It remains to specify an additive evaluation even at inadmissible individual vectors. At the private supports and at any place with $w=\gamma=0$ the relevant $p$ is a character, so use the invariant of $J\cup p$ directly, with $p_q$ set to zero. Elsewhere outside the original places where $J=0$, the three right-hand sides above are unramified. Subtract an unramified primitive of each right-hand side when taking the local invariant. Such primitives exist because the unramified group has cohomological dimension one at three, and the answer is independent of the choice because $J$ is unramified there. Equivalently one uses just the ramified character class remaining after such a subtraction. The sums are finite by continuity. This defines the extensions (Z6) by evaluating separately the three displayed cochains. At the variable norms it is important that only the **eventual combination** $J$ need vanish: the rule uses $p_q=0$ there regardless of whether the rule would give the correct value on a single inadmissible summand. For an admitted combination the two bullets and the formula of reverselower:obstruction show that the rule is exact.

In particular the ordinary four terminal evaluations, the fixed evaluations at old places and this one lower reading supply only a fixed number of separated linear functionals on the code space, independent of its dimension. Additional nonseparated tests must be investigated on their own merits.
