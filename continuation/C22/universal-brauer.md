# No universal Brauer correction of the signed local linking values

This combines the compact calculation in compact-brauer.md with the local obstruction in brauer-nine.md. It places no bound on the order of a proposed class. Even extra divisors are allowed, subject to the explicit tame tests below. It concerns a pointwise local reciprocity formula. It makes no assertion about which combinations of the local points occur simultaneously in a rational global label.

Use $k=\mathbf Q(\zeta)$, $Y,X,U,S$ as in compact-brauer.md. Let $\iota$ be the semilinear involution conjugating $k$, inverting $u$, fixing $s,w$. Write $\nu$ for the commuting involution $s\mapsto1/s$, fixing $u,w$. The two points $P_\epsilon$ over $k_3$ are as in brauer-obstruction.md. They and their images by $\nu$ are fixed under $\iota$ on local points. At a rational split prime $p$, a local point at one embedding determines its partner at the other by this involution.

## 1. Precise local tests

Use the following list of boundary functions, also allowing their transforms by $\iota$:
$$
 \zeta,\ 3,\ u,\ s,\ w,\quad u-\zeta^i s,\ us-\zeta^i,\
 u+\zeta^i,\ s+\zeta^i,\ u-\zeta^i,\ s-\zeta^i,\ w+\zeta^i .
                                                               \tag{1}
$$
Indices run over $\mathbf F_3$. Use the coherent characters $\alpha,\beta,b$ of C29/generic.md.

**Theorem.** Suppose $\mathcal A\in\operatorname{Br}(k(X))$ is defined at $P_\epsilon,\nu P_\epsilon$ for both signs. Suppose for every sufficiently large rational split prime the sum of the two evaluations at paired local points is zero, wherever both are defined, for the following tests.

* Every function of (1) is a unit.
* Every cube class of (1) belongs to $\langle[p]\rangle$, and either $\alpha=\beta=0$, or $\alpha\ne0$ and both $\beta,b$ are nonzero.

It suffices to require the conditions on any fixed dense open where both classes are defined. Then the 3-primary part of
$$
               \mathcal A(P_+)-\mathcal A(P_-)+\mathcal A(\nu P_+)-\mathcal A(\nu P_-)
$$
is zero. If the proposed class already belongs to $\operatorname{Br}(X)$, only the second test is needed.

Both tame tests give zero for the target (9) of C14/linking.md §7. For the first test $u$ is a unit. For the second, each candidate $B_v$ and $[u]$ is a multiple of $[p]$, whose self-cup is zero. In the first test all the old characters are unramified. In the second, either the first two additive readings vanish, or all readings are proportional with the nonzero coupled ratios allowed. In the latter case the split scalar sign can be chosen to satisfy $b(I)=-(\beta/\alpha)\tau(I)$. In particular the tests avoid requiring disputed pure comparisons at nodes with exactly one of $\beta,b$ nonzero. At three the local target is $\epsilon$ at both $P_\epsilon$ and $\nu P_\epsilon$ by wild-linking.md §4. Thus the displayed difference would be $4\ne0\bmod3$, contradicting the theorem. The theorem assumes precisely the tests specified here. Additional global or geometric restrictions on usable local points must be considered separately.

## 2. Reading a divisor with prescribed angular classes

Let $A=(1+\nu^*)(1+\iota^*)\mathcal A_{(3)}$, where the subscript denotes the 3-primary part. At a split prime its evaluation on one side is the sum of the two paired sums, before and after inverting $s$. Both tests in §1 are preserved by this inversion. Indeed the functions (1) change by monomials in the same list, $\alpha,\beta$ change sign, and $b$ stays fixed. At three the $\iota$-sum doubles the invariant, so it suffices to prove equality for $A$ at $P_\pm$.

Let $D$ be any prime divisor on $Y$, $\pi$ a uniformizer at its generic point, and $C_D$ the character of its residue for $A$, in $H^1(k(D),\mathbf Q_3/\mathbf Z_3)$. Restrict to a smooth nonempty open of $D$ avoiding all other relevant divisors. For a finite list of rational functions $F$ put
$$
                   f_D=\left.(F\pi^{-\operatorname{ord}_D F})\right|_D .
$$
Adjoin cube roots of all these functions in the residue field, obtaining an elementary abelian cubic extension $M/k(D)$, possibly trivial. We use the smooth curve in $M$ over this open after shrinking it if needed.

If the transverse local tests with $\pi=p$ and every $f_D$ a residual cube have value zero for $A$, then
$$
                     C_D|_M=0,\quad\text{hence } 3 C_D=0.      \tag{2}
$$
For an empty list one gets $C_D=0$ outright.

Here are details of the specialization argument. Spread out the open neighbourhood and residue data away from finitely many primes, with $\pi$ a smooth parameter. This can be done by finite presentation, using a finite-coefficient Kummer lift on the complement and the residue sequence. If $C_D|_M$ were nontrivial, the corresponding nontrivial connected cyclic cover of the residue curve over $M$ would remain connected over some closed point of that curve. Indeed compose with any separating finite map to an open of the affine line and apply [Hilbert irreducibility over the number field](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf) to the composite cover. A connected reduced fibre upstairs has connected image and stays connected over that image. The closed point has number field residue $E$ containing $k$. Ordinary Chebotarev over $E$ gives arbitrarily large degree-one primes of $E$ with nontrivial character value, since primes of residue degree greater than one have density zero. In particular their rational primes $p$ split in $k$.

Reduction at such a prime gives an $\mathbf F_p$-point with all the prescribed cubes. By smoothness it lifts transversally with $\pi=p$, and the other parameter may vary in a $p$-adic open. Thus one can meet any fixed dense open of definition. All $F$'s then have classes $(\operatorname{ord}_D F)[p]$, by Hensel. By [purity and specialization of residues, Colliot-Thélène–Skorobogatov, Theorems 3.7.1 and 3.7.4](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf), the residue of the local evaluation pulls back $C_D$ with multiplicity one. It is nonzero by construction, a contradiction. This proves (2).

## 3. All boundary components except the node chains

For any divisor meeting $X$ take the list empty. At a generic reduction all (1) are units, so the first test in §1 and §2 show $C_D=0$. Hence $A\in\operatorname{Br}(X)$ by purity. If $A$ already extends over $X$, this step is unnecessary.

For the boundary take the full list (1). We verify that at every divisor other than the node chains one has $\alpha=\beta=0$ for these transverse points. Using additive notation for classes, set
$$
 D_i=[u-\zeta^i s],\quad E_i=[us-\zeta^i],\quad S_i=[s+\zeta^i].
$$
The characters are
$$
       \alpha=\sum_i(S_i-D_i),\qquad
       \beta=\sum_i i(-D_i+E_i+S_i)-[\zeta].
$$
It suffices to take orders modulo three. In all calculations $[\zeta]=0$ on the chosen probes. The following list covers every boundary component of the compactification.

* At generic points of $u=0,\infty$ or $s=0,\infty$, all orders within each of the three families are equal. At the strict components of $u^3=\pm1$ and $s^3=1$ all three families have zero orders.
* Along each ramification curve $D_i,E_i,H_i$ in the notation of compact-brauer.md the only nonzero order is divisible by three.
* At a corner exceptional component all orders are again constant within each family, since the moving tangent ratio avoids the three exceptional directions at its generic point.
* Over a triple point $u=-\zeta^j,\ s=-\zeta^k$, the nonzero orders are one at $D_{j-k},E_{j+k},S_k$. They give zero for both characters.

All these orders are unchanged in the required sense at the partner, since inversion preserves the coherent additive lines. Alternatively repeat the same calculation with $u$ inverted and $\zeta$ conjugated. Therefore (2) applies, and $3A$ is unramified on all these components.

## 4. The node chains

At the node $u=\zeta^j,\ s=\zeta^k$, the exceptional curves have orders $(1,2)$ and $(2,1)$ on $D_{j-k},E_{j+k}$. Thus $\alpha\ne0$, and $\beta=-j\alpha$ and $b=-k\alpha$ up to harmless sign conventions. Indeed the weighted terms of $b$ here come from $D_{j-k}+E_{j+k}$ with weights $j-k,j+k$. For $jk\ne0$ the second test gives (2).

Index the chains by their incident branch curves $D_i,E_l$, where $i=j-k,\ l=j+k$. The tests just used cover the cases with exactly one of $i,l$ equal to zero. Thus the possible ramification of $3A$ is confined to the chain at $(i,l)=(0,0)$ and the four chains with $il\ne0$.

Write $C,C'$ for the rational curves of any remaining chain, $C$ meeting $D_i$, $C'$ meeting $E_l$. Their two residues are constant characters $\gamma,\gamma'$ of $k$, since each is unramified on the complement of their single intersection, isomorphic to the affine line. They satisfy
$$
                 -2\gamma+\gamma'=0,\qquad
                      \gamma-2\gamma'=0.
$$
For example take a rational parameter $f$ of order one on $C$, subtract the cup of $f$ with $\gamma$ in a convention giving residue $\gamma$, and restrict the result to $C$. If ${\rm div}(f)=C+D$, the contribution from $D$ has degree $D\cdot C=-C^2=2$. Thus the sum of residues with corestriction on $C$ equals $\gamma'-2\gamma$ and is zero by Faddeev. To see the specialization directly even at intersections, locally subtract the two symbols of the corresponding smooth branch parameters with $\gamma,\gamma'$. The residue-free remainder extends by purity. Restricting the remaining symbols after removal of $f$ gives exactly the stated intersection multiplicities. The same argument on $C'$ gives the other equality. Hence $3\gamma=0,\ \gamma'=-\gamma$.

Denote the first residues by $\gamma_{il}$, using zero on clean chains. Inversion of $s$ interchanges $D_i$ and $E_i$, so $\nu^*A=A$ gives $\gamma_{il}=-\gamma_{li}$. In particular all diagonal entries vanish. Restriction to the proper transform of each $D_i$, a rational curve over $k$, gives
$$
                              \sum_l\gamma_{il}=0
$$
by Faddeev, since all its incidences with the first exceptional components are transverse and rational. In either nonzero row the only possible remaining entry is in the other nonzero column. It too must vanish. This removes every chain.

## 5. Conclusion

By purity $3A$ extends to $\operatorname{Br}(Y)$. Thus $9A$ is constant by compact-brauer.md. To remove that constant without requiring a global division in $\operatorname{Br}(k)$, pass to $k_3$. Subtract the constant $A(P_-)$, obtaining a class in $\operatorname{Br}(X_{k_3})[9]$. Now brauer-nine.md proves equality at $P_\pm$, as required.

The use of $\nu$ is important. The four potentially asymmetric node residues are not ruled out just by referring to all four nonzero pairs $(j,k)$. The relation between the branch and node indices is the change of variables at the start of §4.
