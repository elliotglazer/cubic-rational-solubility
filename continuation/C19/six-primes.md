# Six auxiliary primes for the transferred first class

This concerns the **sum of the two geometric directions** as a first affine class over the original number field. It does not give the individual higher Selmer lift on one twist. It uses [absolute.md](absolute.md), [line-brauer.md](line-brauer.md) and the finite check [six_primes.py](six_primes.py).

## 1. Statement

Let $X/k$ be a smooth cubic surface over a number field with local points everywhere. Write $U_X$ for the complement of the 27 lines, $D=V\otimes\mu_3$ as in the draft, and
$$
     \tau=(p_3)_*\kappa_3(z)\in H^1(U_X,D)
$$
for the unit-torus Kummer class of [line-brauer.md](line-brauer.md), §2. Changing the chosen rational origin adds a constant. The transferred class $\operatorname{cor}(B_{\rm geom}-B_0)$ differs from this class by a constant as well. Either choice works in the following result once the finite exclusions incorporate the constant.

Fix any finite Galois extension $M/k$ of degree prime to three. Take a sufficiently large finite $S$ containing infinity, all places above three, all bad reduction or ramification of the line data and the chosen classes and $M$, and any extra desired places. At $v\in S$ prescribe $Y_v\in U_X(k_v)$. The following are equivalent.

1. The prescribed points are orthogonal in the global sum to the three-primary Brauer group, with any local points added outside $S$.
2. A single $b\in H^1(k,D)$ has $b_v=\tau(Y_v)$ for $v\in S$, and away from $S$ its only nonzero residues are at six distinct new good primes $q_i$, where
$$
              \partial_{q_i} b=r_{L_i}.
$$
Here $L_i$ is a line fixed by Frobenius in a chosen geometric labelling at $q_i$, and $r_{L_i}$ form a basis of $V$.

One may avoid any further fixed finite set of primes in making the choices. All six primes split in $M$ and in the cyclotomic field. At least two split in the line field, and the rest have line-field Frobenius of order at most three. The six labels and the possible cyclic stabilizers can be chosen in advance from the finite line action. Only the Frobenius powers and the lifts to an auxiliary finite quotient must depend on the prescribed local data. The implication from (2) to (1) needs only that every new residue be a multiple of one Frobenius-fixed line.

If $X$ has **no geometric Eckardt points**, one can also require in (2) that $b_v=\tau(Y_v)$ at every other place for suitably chosen $Y_v\in U_X(k_v)$. The six-prime count is sharp in general for prescribed local data and the stipulated one-line residues.

The meaning of “sufficiently large” is independent of the actual $Y_v$. All classes used to test the linear kernel below form a finite group. Enlarge $S$ so their representing Brauer classes extend to a proper smooth model outside $S$, hence give zero local invariant there. Include the good-reduction and finite-field cutoffs of §5 if needed. Any choice of local points in $U_X$ can be made off the tangent discriminant as well by local constancy and density.

## 2. The finite linear kernel and the three-primary tests

Write $G$ for the finite line group, $P=\mathbb Z^{\mathcal L}$ the permutation lattice, $D^*=V^\vee=R/3$ and $W=H^1_S(k,V^\vee)$ for classes unramified off $S$. For $g\in G_k$ fixing $L$ the reading
$$
                 e_{g,L}(y)=y(g)(r_L)
$$
is independent of the representative of $y\in W$. Their common kernel $W_{\rm line}$ is precisely the kernel of $H^1(k,V^\vee)\to H^1(k,P/3)$, by Shapiro. It lies inside the inflation $W_0=H^1(G,V^\vee)$, since evaluation on the whole line-splitting kernel against all $r_L$ detects the restriction of the cocycle there. In particular this kernel is finite and independent of any further enlargement of $S$.

Define a functional on $W$, identifying $\tfrac13\mathbb Z/\mathbb Z$ with $\mathbb F_3$, by
$$
                 A(y)=-\sum_{v\in S}\operatorname{inv}_v
                           \langle\tau(Y_v)\cup y_v\rangle.
$$
By [line-brauer.md](line-brauer.md), §§2 and 4, the classes with $y\in W_{\rm line}$ are unramified on $X$, and their images give the full three-primary Brauer quotient. Thus (1) says exactly that $A$ annihilates $W_{\rm line}$.

For orientation, the number of independent three-primary Brauer classes is at most two. Indeed the detecting cyclic three-subgroup in [absolute.md](absolute.md), §1, acts on the Picard lattice with nontrivial rational part of dimension at most six. Write $g$ for its generator. The order of $H^1(\langle g\rangle,\operatorname{Pic})$ is bounded by the absolute determinant of $1-g$ on the nontrivial part, by $\ker N/(g-1)\operatorname{Pic}$. Each nontrivial cyclotomic constituent contributes three, so the bound is at most nine unless the nontrivial dimension is six with three quadratic constituents. In that last case the invariant rational subspace is the hyperplane line, $\ker N=R$, and projection of the unimodular Picard lattice onto $R\otimes\mathbb Q$ gives $R^\vee$ of index three over $R$. Therefore $(g-1)\operatorname{Pic}=(g-1)R^\vee$ has index only $27/3=9$ in $R$. The exponent is three by [line-brauer.md](line-brauer.md), §1.

## 3. Six readings suffice

Take a three-Sylow $G_3\subset G$. There are six lines $L_i$ with $r_{L_i}$ a basis and elements $s_i\in G_3$ fixing $L_i$, at most four nonidentity, such that
$$
 \bigcap_i\ker e_{s_i,L_i}
     =\ker\bigl(H^1(G_3,V^\vee)\to H^1(G_3,P/3)\bigr).
$$
The finite verification is described below. Since restriction to $G_3$ is injective on $H^1(G,P/3)$ by transfer, the same readings on $W_0$ have common kernel $W_{\rm line}$. This assertion uses the injectivity on the **permutation target** as well as the residual source.

By (1), the restriction of $A$ to $W_0$ is a combination $\sum_i a_i e_{s_i,L_i}$. Replace $s_i$ by $s_i^{a_i}$. This absorbs the coefficients because the label is fixed. A common sign of local reciprocity, if required by the tame generator convention, can likewise be absorbed by inversion. Write $L'$ for the compositum of the line field, $M$ and $k(\mu_3)$. Choose lifts $g_i\in G_k$ of the selected powers whose actions on $M$ and $k(\mu_3)$ are trivial, using a three-Sylow of $\operatorname{Gal}(L'/k)$ projecting isomorphically to $G_3$. The kernel in the latter projection has order prime to three. Thus inflation from $\operatorname{Gal}(L'/k)$ still gives exactly $W_0$.

The remaining functional $A-\sum e_{g_i,L_i}$ vanishes on $W_0$, so is a sum of evaluations of $y|_{G_{L'}}$ against the six basis labels. Indeed $W/W_0$ injects into $\operatorname{Hom}(G_{L'},V^\vee)$ by restriction, and evaluations on this finite-dimensional subspace span its dual. For each label all evaluations can be combined into a single $h_i\in G_{L'}$ by multiplying the arguments and raising to the indicated powers, since the restricted cocycles are homomorphisms. Replacing $g_i$ by $h_i g_i$ now gives
$$
                          A=\sum_i e_{h_i g_i,L_i}\quad\text{on }W .
$$
Use Chebotarev in a finite quotient recording $L'$ and representatives of a basis of $W$ to choose distinct primes $q_i$ and primes of the quotient above them with the required arithmetic Frobenius. These can avoid any prescribed finite set. The displayed equality then holds for the desired residue readings. Nonidentity line actions have order at most three since the three-part of a line stabilizer has order three.

**Finite verification.** The standard configuration of 27 lines can be labelled by the Fermat equations $x_i=-\zeta^a x_j,\ x_l=-\zeta^b x_m$, using the three index pairings, $a,b\in\mathbb F_3$. The companion script [strict_check.py](strict_check.py) builds their intersection matrix and a group of order 81 from three independent coordinate phase changes and a three-cycle on coordinates. This is a Sylow subgroup of the full graph automorphism group. Indeed the latter acts freely on ordered sixers: every remaining line is distinguished by the subset of the six lines it meets. There are $72\cdot6!$ ordered sixers, whose three-part is 81. The count 72 can be checked directly in [double_six_check.py](double_six_check.py) or by the root classification. Every geometric cubic-surface line image preserves this graph.

The six-dimensional row span of intersection-row differences is $R/3$ evaluated on the lines. For each of the 50 subgroups of this Sylow subgroup, the script solves for degree-one cocycles on generators by imposing every Cayley-edge identity, then divides by the principal subspace. [six_primes.py](six_primes.py) forms all the stabilizer readings on this basis. It selects a full basis of these readings subject to independence also of the corresponding line columns, and extends the latter to six columns with identity readings. The script asserts both ranks for every subgroup. The numbers of subgroups requiring $0,1,2,3,4$ nonidentity readings are respectively $36,1,6,4,3$, a total of fifty.

## 4. Passing from readings to a global class

In the restricted product of local $H^1(k_v,D)$, prescribe the old values, the indicated new residues, and zero residues elsewhere. This is a translate of the open subgroup which is zero on $S$ and unramified off $S$. The annihilator of that subgroup consists of classes unramified off $S$ on the dual side, by local duality. In particular the global classes in the annihilator are precisely $W$.

By [Poitou–Tate, Milne, Arithmetic Duality Theorems I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf#page=65), this translate meets the global image if and only if it pairs to zero against $W$. Explicitly the sum of the global image and the open subgroup is open and closed. Its annihilator is the intersection of the dual global image with the annihilator just described, so the assertion follows also by taking the double annihilator. The tame local calculation gives exactly $e_{h_i g_i,L_i}$ for residue $r_{L_i}$, with the common sign treated in §3. This proves (2). Conversely a global $b$ as in (2) pairs globally to zero. All its new residues vanish against $W_{\rm line}$, proving (1).

## 5. Actual local realizations away from $S$

At the unramified places the torsor underlying $\tau$ is geometrically connected on $U_X$. Indeed over the algebraic closure its inertia elements at the lines are the $r_L$, which span $D$ in geometric coordinates. Hence for sufficiently large good $v$ each unramified local class is obtained from an actual point by twisting the torsor by that finite-field class, applying Lang–Weil and using Hensel lifting on the open. The finitely many exceptional places can be included in $S$ independently of the old choices. Uniformity in the twists follows also from a fixed finite étale model and bounded-degree descent over finite fields, since all torsors under the group of order $3^6$ split over extensions of uniformly bounded degree. A constant translation does not affect the assertion.

At $q_i$, assume $L_i$ has no geometric Eckardt point. Take a local origin on that line. By [companion.md](companion.md) at length two, the first direction can have the chosen scalar of valuation one and line centre, and the other direction can simultaneously have an arbitrary unramified scalar and translation reading. On the line field the affine module splits as scalar plus $M$ with the cyclotomic sign, since the origin line is fixed. The companion contributes the full unramified group for $D$. Returning to the initial origin amounts to the invertible affine-coordinate change and a constant cochain, unramified here. Consequently the sum over the two directions realizes every class with residue $r_{L_i}$. The torsor class $\tau$ differs from that sum by a fixed unramified constant at these good primes.

This proves the additional conclusion whenever the chosen six lines are free of Eckardt points. The stated no-Eckardt hypothesis guarantees this. With an Eckardt point the companion translations omit the indicated eigenspace, so the residue-only proof in §4 does not assert realization of every unramified adjustment on that line.

## 6. Sharpness for prescribed old data

Take a split smooth cubic surface over a number field containing $\mu_3$, for instance one obtained by blowing up six rational points in general position. The Brauer quotient is zero. Choose six large old places $v_i$ and a line-label basis $r_i$. Pick six scalar characters $y_j\in H^1(k,\mathbb F_3)$ which are unramified at the $v_i$ and have Frobenius readings $\delta_{ij}$ there. This is possible by Kummer theory and weak approximation on the field since it contains $\mu_3$. Enlarge $S$ to contain their ramification, and choose arbitrary old points at all remaining places in $S$.

At $v_i$, take $Y_{v_i}$ reducing to a general point of the indicated line and having transverse valuation $1,2$ or $3$. At these primes the torsor residue on the line is $r_i$, so the resulting local contribution to $A$ against $y_j$ times any fixed covector varies by $\delta_{ij}$ times that valuation times the covector applied to $r_i$, up to a common sign. Such valuations are attainable by smooth local coordinates. On the subspace generated by the $y_j$ tensored with all covectors, the functional $A$ therefore has matrix equal to a fixed matrix plus an arbitrary diagonal in the chosen basis. One choice has rank six: its determinant is a multi-affine polynomial with nonzero top coefficient and therefore cannot vanish on all of $\mathbb F_3^6$.

Each extra prime with a single prescribed line residue contributes a matrix of rank at most one on this subspace, and a prime with zero residue contributes zero. Global reciprocity consequently requires at least six new primes for these old data. This sharpness statement allows the old places to be chosen and prescribed, and concerns the one-line residue problem. It does not give a lower bound for the number of prime factors needed by an unconstrained soluble cubic.
