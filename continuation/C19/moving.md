# One tuple for all rational functions at all sufficiently large prime powers

This sharpens [compatible.md](compatible.md) by allowing the open subset to shrink. It retains the **full** divisibility system on the original complement of the 27 lines. The threshold for a rational function **depends on the function**. This is the important remaining quantifier.

## 1. Statement

Let $X/k$ be a smooth cubic surface over a number field with a Brauer–Manin family. Write $U_0$ for its line complement and use all the notation of [compatible.md](compatible.md). A local point is called generic here if it lies on no proper closed subvariety defined over $\bar k$, with respect to any embedding into the corresponding algebraic closure of the local field. Each nonempty local open contains such points, by the Baire theorem and countability of $\bar k$. Prescribe generic points at any sufficiently large fixed finite set satisfying the old Brauer condition. This can always be done inside any given finite collection of open neighbourhoods of a Brauer–Manin family, by local constancy and finiteness of the Brauer quotient of $X$.

**Theorem.** There is one tuple of generic points $P_v\in X(k_v)$, extending the prescribed points, with the conclusions of [compatible.md](compatible.md) for $U_0$. In addition, for every finite extension $E/k$ and every $f\in E(X)^\times$, there exists $P(f)$ such that for each rational prime $p\ge P(f)$ and every $n\ge1$ there are compatible classes
$$
                c_{f,p^n}\in E^\times/E^{\times p^n}
$$
with
$$
              f(P_v)/c_{f,p^n}\ \in E_w^{\times p^n}
                    \qquad\text{at every place } w\mid v
                         \text{ of }E.
$$
The classes can be taken multiplicative and compatible with extension of constants wherever the corresponding functions have entered the construction. There are no exceptions of positive or zero density among the rational primes beyond the function's threshold.

More precisely, for any fixed dense open $W\subset X$, after omitting finitely many rational primes depending on $W$, every finite commutative étale torsor on $W$ of order supported on the remaining primes has a global cohomology class matching its evaluations at this tuple. Every Brauer class on $W$ with such order has finitely supported local invariant readings and zero sum. For $W=U_0$ all primes are allowed. Conversely those assertions on $U_0$ imply the Brauer–Manin condition on $X$.

The tuple need not be restricted adelic on $U_0$; the construction can make its nonintegral places there infinite and arbitrarily sparse. It does not imply that the classes $c_{f,p^n}$ come from a point of $X(k)$, or even from a fixed element of $E^\times$. In particular this is not a statement for all $f$ at one fixed $p$. The proof is by finite steps, not by assuming compactness of an infinite set of Kummer classes.

## 2. Increasing configurations

Take a nested sequence of finite Galois-stable sets of geometric irreducible divisors $\mathcal D_i$, starting with the lines $\mathcal D_0$, and exhausting all geometric prime divisors. Write $U_i=X\setminus\bigcup\mathcal D_i$. These opens are cofinal among all dense opens. Indeed a proper closed set is contained in a divisor given by a homogeneous polynomial. Set
$$
 P_i^{\rm lat}=\mathbb Z^{\mathcal D_i},\qquad
 N_i=\ker(P_i^{\rm lat}\to\operatorname{Pic}\bar X),\qquad
 Q_i=T_{P_i^{\rm lat}},\qquad T_i=T_{N_i}.
$$
The lattice map is surjective since the original lines are among the divisors. Thus $\operatorname{Pic}\bar U_i=0$, and
$$
               1\to T_A\to Q_i\overset{\pi_i}{\longrightarrow}T_i\to1.
$$
The cocharacter $r_{L,i}$ denotes the image of the $L$-coordinate, or zero if $L\notin\mathcal D_i$. Extend the original normalized units to compatible normalized evaluations $z_i:U_i\to T_i$. Indeed $N_{i+1}/N_i$ is the permutation lattice on the newly added divisors by the surjectivity just noted. Extensions of an already chosen multiplicative normalization form a torsor under its quasi-trivial dual torus, so Hilbert 90 gives the extension. The field of definition of a geometric divisor $L$ is denoted $K_L$.

Choose increasing finite extensions $B_i$, Galois over $\mathbb Q$, containing $k$ and splitting all the labels at level $i$. Increase them to accommodate the following choices. For every $L\in\mathcal D_i$ take a nonzero normal vector at a smooth geometric point of $L$ off all the other level-$i$ components. For each $h\le i$ let $A_{L,h}^{(i)}\in T_h(B_i)$ be its angular value under $z_h$ if $L\in\mathcal D_h$, and its ordinary evaluation otherwise. These finitely many choices for level $i$ need not be the same for different $i$. At good primes with such a local label, a point with transverse parameter of valuation $u$ and chosen normal reduction has evaluation
$$
             z_h(P)=\varpi^{u r_{L,h}} A_{L,h}^{(i)}\epsilon_h
$$
with principal unit $\epsilon_h$. More generally the angular maps are the leading-coefficient maps on the punctured normal bundle over the smooth part of $L$ from [odd.md](odd.md), §3. They are regular there after deleting the other components. This formula also applies when the component is not in the earlier set, with zero cocharacter.

For each $i$, the group $\operatorname{Br}(U_i)/\operatorname{Br}_1(U_i)$ is finite. Indeed geometric classes inject by purity into the sum of the line and curve residues since $\operatorname{Br}(\bar X)=0$. On the smooth projective normalization of each boundary component, the residue character is unramified away from finitely many singularities and meetings with other components. This follows from the same surface residue complex as in [finite-brauer.md](finite-brauer.md), §1. For invariant classes the possible ramification orders are bounded by roots of unity in a field splitting those finitely many points and components. The invariant unramified characters of a geometric projective curve form a finite group too. Indeed $H^1(\bar C,\mathbb Z/\ell^n)=\operatorname{Hom}(J_C[\ell^n],\mathbb Z/\ell^n)$ by Kummer and the Weil pairing. At a good finite place of residue characteristic different from $\ell$, the order of the Frobenius-invariant group is bounded by the size of $J_C$ over the residue field, by comparing the kernel and cokernel of Frobenius minus one on the finite torsion module. Two good places of different residue characteristics suffice to bound all prime parts. This proves the finiteness assertion.

## 3. Prime blocks and exceptional rational primes

Choose increasing integer thresholds $M_1,M_2,\ldots$ as specified below. The finitely many small rational primes $p<M_1$ belong to block 0 and use the fixed open $U_0$. All rational primes in block $i\ge1$, meaning $M_i\le p<M_{i+1}$, use $U_i$. Write $i(p)$ for the block of $p$. Choose each $M_i$ large enough that

* $M_i>[B_i:\mathbb Q]+1$, and all rational primes at least $M_i$ are unramified in $B_i$;
* all primes of bad reduction of the level-$i$ data, including the angular constants and all earlier geometry, have rational residue characteristic below $M_i$;
* after removing all places over smaller primes the ideal class groups of the fields $K_L$ for $L\in\mathcal D_i$ are zero;
* every prime dividing the finite geometric Brauer quotient of $U_i$ is less than $M_i$.

The initial threshold also includes the fixed old places, all fixed small-prime geometric exclusions of [compatible.md](compatible.md), all prime divisors of its $D_*$, and at least $2,3,5$, below $M_1$. Further increases for local cutoffs are explained in §4.

A stage with index $i$ will activate the primes in block $i$. In that stage $M_{i+1}$ is already known. Whenever a fresh auxiliary ground prime is introduced for any correction in stage $i$, require it to have absolute degree one with a new rational residue characteristic $Q$, and
$$
       Q\equiv1\bmod r_1r_2,\qquad
       r_1,r_2>M_{i+1}\quad\text{distinct rational primes}.             \tag{6}
$$
Record $Q$ as exceptional and record these two reserved factors of $Q-1$. Choose $M_{i+2}$ **after** stage $i$, larger than all rational residue characteristics used or frozen in that stage. Thus every newly exceptional $Q$ belongs to block $i+1$. Only finitely many such choices enter each threshold.

Condition (6) is available at every finite Chebotarev step. First record the required finite data in a normal extension over $\mathbb Q$. Choose $r_1,r_2$ beyond all its ramification. The two cyclotomic fields are then disjoint from the data and from each other jointly, by total ramification at their separate primes. Require trivial action on them. A Frobenius choice fixing $k$ can be realized over a degree-one prime of $k$ by Chebotarev over $\mathbb Q$ on the normal closure with a distinguished prime. In the finite initial prime pools, this additional requirement can be made when choosing each candidate, after fixing all the earlier data and forward symbols. Only the final candidates are kept. Candidate primes can be required to have distinct underlying rational primes throughout.

The purpose of (6) is at a later stage when the exceptional rational prime $Q$ is itself an active modulus prime. The factor $r_j$ will give a cyclotomic inertia variation at $Q$ even when earlier Kummer fields ramify there.


## 4. Data and finite cutoffs

At a finite step each active $p$ has exponent $n_p$ and global point $t_p\in T_{i(p)}(k)$. At a finite set $S'$ of frozen places there are fixed generic points with
$$
               z_{i(p)}(P_v)/t_p\in T_{i(p)}(k_v)^{p^{n_p}} .            \tag{7}
$$
For small primes keep the extra root condition (4) of [compatible.md](compatible.md). Each $t_p$ is integral outside $S'$. In addition, at a **nonexceptional** rational residue characteristic $Q$ of block $j\ge1$, all $t_p$ with $i(p)\le j$ are integral, and any frozen $P_v$ above $Q$ is integral on $U_j$. This requirement only involves known blocks. Every place frozen in stage $i$ has residue characteristic below $M_{i+2}$, and those above or equal to $M_{i+1}$ are assigned to block $i+1$.

For the simultaneous finite-field realizations use the product of the Kummer torsors of $z_{i(p)}$ at the moduli $p^{n_p}$, pulled back to the smallest currently required open. This is geometrically connected, since the geometric inertia columns generate for each individual torus and the group orders are pairwise coprime. Restriction to any smaller dense open preserves this. Thus Lang–Weil and Hensel give generic integral local witnesses of all current unramified classes on that open above a fixed finite cutoff, uniformly for the unramified translations, as in [odd.md](odd.md), §3. Genericity can be arranged inside the nonempty local open preserving these finitely many congruences.

Here is the order of the cutoffs.

* At stage 0 initialize all small primes by [compatible.md](compatible.md), §§3–4, with the prime choices of (6). Take the prescriptions to include all places above rational primes below $M_1$, and all places below the finite-field cutoff on $U_1$ for the initial exponents. At added places above rational primes at least $M_1$ take generic integral points of $U_1$, which exist by increasing $M_1$ for the open itself before choosing the finite initial exponents. The high-modulus result is only needed for the old prescriptions and the new positions, whose points can again be taken generic by local constancy. We may take the initial torus point to have exact desired valuations outside the fixed places below $M_1$, using the valuation surjectivity of [odd.md](odd.md), §2, to divide by a power of the high modulus. Indeed the extra prescribed integral points give zero target valuations there. The only nonintegral places above larger rational primes then occur at the new exceptional positions. Only these positions and the chosen prescriptions need to be frozen.
* At the end of stage $i-1$ choose $M_{i+1}$ above all places already frozen, and above the simultaneous finite-field cutoff for the **current** moduli on $U_{i+1}$, as well as the requirements of §3. Outside the frozen set the current system was already realizable on $U_i$ by the previous cutoff. Thus for any added places in stage $i$ we may require $U_i$-integrality at nonexceptional residue characteristics below $M_{i+1}$, and $U_{i+1}$-integrality at larger ones. All places above exceptional rational primes may also be frozen at their first appearance. The nondistinguished places above such a rational prime admit simultaneous integral realizations if it is chosen beyond the current cutoffs, as we always do.
* Before each individual activation or lift in stage $i\ge1$, freeze all remaining places up to at least $M_{i+1}$ and up to the finite-field cutoff for the **next** list of moduli on $U_{i+1}$. At the places being frozen use the previous, already realizable congruences. Beyond these cutoffs the new classes, when integral, will be realizable on $U_{i+1}$. Any newly exceptional place is handled separately at its introduction. The cutoffs for fresh primes in the proof below concern only the currently fixed finite data and can be imposed by avoidance. This procedure never requires knowledge of $M_{i+2}$ until the end of stage $i$.

At the start of stage $i\ge1$, before activating any prime in that block, raise each already active exponent enough that
$$
         n_p\ge v_p\big(\ell^{[B_{i(p)}:\mathbb Q]}-1\big)
           \quad\text{for every rational prime }
                     M_i\le\ell<M_{i+1}.                              \tag{8}
$$
The earlier exponents are also increased by at least one in each stage. Use the one-step procedure below. During this preparation the later primes of block $i$ are not active, so the procedure uses (8) only for blocks already initialized. Then activate every prime in the new block. Each stage is finite. The bound (8) makes unramified local correction classes free above every later active nonexceptional prime. For the splitting field $B_{i(p)}$ is unramified there, and its residue degree divides the exponent in (8). Thus $p^{n_p}$-th powers of integral torus points are already $p^{n_p+1}$-th powers by the finite residue-group argument of [compatible.md](compatible.md), §2.

## 5. One activation or lift

Let the prime to be changed be $p$, and let $b=i(p)$. For a new prime use $n=n_p=0$, $t_p=1$ before the step. Otherwise $n=n_p$. Seek
$$
                 t'_p=t_p\,\pi_b(a)^{p^n},\qquad a\in Q_b(k).
$$
At every already frozen $v$ choose the local root $h$ in (7), or $h=z_b(P_v)$ when $n=0$. If $b\ge1$, the local quotient by $\pi_b Q_b$ is killed by $[B_b:k]$, prime to $p$. Thus choose $a_v$ with $h/\pi_b(a_v)$ a $p$-th power. If $b=0$ use precisely the prime-to-$p$ quotient condition and correction of [compatible.md](compatible.md), §7. At all good places where the old point and torus representative are integral on the required open and torus, one may use unit preimages under $\pi_b$.

As usual prescribe $a=a_v$ modulo $p$-th powers locally, with two relaxations. For a small $p$ at the $p$-auxiliary places of [compatible.md](compatible.md) leave unramified parts free as in that proof. Also at **all** places above any later active nonexceptional rational prime $\ell$ with $i(\ell)>b$, prescribe only zero valuations modulo $p$. The old $h$ is integral there by §4. This relaxation is valid by (8). After taking the next root the small-prime quotient condition remains valid there because the root may be taken integral up to a factor in $\pi_b Q_b$. For a new prime there are no later active blocks.

The permutation torus $Q_b$ has one scalar factor over $K_L$ for each orbit of $L\in\mathcal D_b$. In the scalar Poitou–Tate step the relevant dual group $Y_L$ consists of the $\mathbb Z/p$-characters unramified outside the frozen places and at the relaxed places. We need the negative of the old functional on this finite group as a sum of Frobenius readings at new distinguished degree-one places of $K_L$. The necessary choices are justified in §6. Require residue one at each such place and zero at all other unfrozen places, leaving the unramified parts free. Scalar Poitou–Tate then supplies the global class, exactly as in [compatible.md](compatible.md), §7. Normalize actual valuations by scalar $p$-th powers, using the ideal-class exclusions below $M_b$ for $b\ge1$, or below $M_1$ for small primes. Normalize to zero also at every frozen nonexceptional place above a rational prime of block $j\ge\max(1,b)$, where the local class is a unit class. This gives the required integrality invariant. At every fresh distinguished place normalize to valuation one and at the other places over the same prime to zero.

## 6. Frobenius choices for one step

Here are the complete choices needed in §5. All fresh primes are beyond the finite exclusions. For a later active prime $\ell$ in a large block let $f_\ell$ be the order of the fresh Frobenius in $\operatorname{Gal}(B_{i(\ell)}/k)$.

**Large block $b\ge1$.** For the component $L$, let $F$ be the normal closure over $k$ of the extension of $B_b$ obtained by adjoining, for every active $j$ in a **strictly earlier block**, the roots of unity of order $j^{n_j}$ and the divisions of that order of $t_j$ and $A_{L,i(j)}^{(b)}$. Every prime divisor of $[F:k]$ is less than $M_b$. Indeed the degree before Kummer is a product of factors from $[B_b:k]$ and Euler functions of earlier prime powers, and all conjugate Kummer extensions still have degrees involving only the earlier primes. We require that a fresh prime split $F$. This leaves every functional on $Y_L$ attainable by a single evaluation. Start with a Galois element over $K_L$ giving the functional and raise it to a power divisible by $[F:k]$ and congruent to one modulo $p$. For **all** active primes $\ell$ in block $b$ or later, including $p$ being activated, we further require
$$
                               (Nq)^{f_\ell}\ne 1\bmod\ell .          \tag{9}
$$
In particular $f_\ell=1$ throughout the same block since the prime splits $B_b$.

**Small block $b=0$.** Use the Frobenius lemma [compatible.md](compatible.md), §6, for the active **small** primes and the characters $Y_L$ of §5. Write $F$ in this case for the normal closure over $k$ recording all the finite data of that lemma other than $Y_L$. This includes $B_0$, the small cyclotomic characters to the required levels and all the indicated small-prime Kummer cocycles. We preserve each obtained reading on $F$ and $Y_L$, and additionally require (9) for all active primes in large blocks. The field $F$ has every degree factor below $M_1$. We may take $B_0$ to contain the Galois closure over $\mathbb Q$ of the line field, choosing $M_1$ above its degree. The auxiliary places at initialization can be required to split this $B_0$ and to have (3), using the Frobenius choices on $G_{B_0}$. The normal vectors at level 0 are chosen over the individual $K_L$, as in [compatible.md](compatible.md).

**Simultaneous verification of (9).** For each of the finitely many relevant $\ell$ proceed in increasing order. At a fixed prime over $\ell$, absolute inertia acts trivially on $B_{i(\ell)}$ and all earlier configuration fields by the choice of thresholds. It acts trivially on all the other prime-indexed cyclotomic characters modulo their respective primes, and maps onto $(\mathbb Z/\ell)^\times$ cyclotomically at $\ell$. In particular it belongs to $G_{K_L}$. We can adjust the current Galois element on the left by such inertia subject to preserving its readings on $F$ and $Y_L$.

* If $\ell$ is nonexceptional, the above $F$ is unramified there. All its divisions are of integral elements by the induction hypothesis and the fixed exclusions for the chosen angular constants. The division orders are prime to $\ell$. If $i(\ell)>b$, also $Y_L$ is unramified there by the relaxation at (8). We have full cyclotomic variation. Since $f_\ell\le[B_{i(\ell)}:\mathbb Q]<\ell-1$, (9) is attainable. If $i(\ell)=b\ge1$, the character readings may be ramified, but the variations include the order-two cyclotomic subgroup since $p$ is odd. In this case $f_\ell=1$, so this is enough.
* If $\ell$ is exceptional, choose one of its two reserved prime factors $r\mid\ell-1$ from (6) different from $p$. We have $r>M_{i(\ell)}$, larger than all prime factors of $[F:k]$ and larger than $f_\ell$. Take an inertia lift of a cyclotomic element of order $r$, and raise it to a power divisible by $[F:k]p$ and congruent to one modulo $r$. It now preserves all required $F$- and $Y_L$-readings. Either the existing value or this variation has $f_\ell$-th power nontrivial, since $r\nmid f_\ell$.

None of these adjustments changes the Frobenius action on the fields for the earlier instances of (9) or their cyclotomic values. Their order is important. This proves all the simultaneous choices. Finally impose the fresh reserved factors in (6) and realize the resulting element by Chebotarev. All ingredients so far involve only finite data. In particular the newly reserved factors are chosen only after those finite data are known.

## 7. A fresh local point

Above a fresh ground prime $q$ for the distinguished component $L\in\mathcal D_b$, the scalar choice of §5 gives valuation one at precisely its distinguished degree-one factor. Choose a positive valuation $u$ with
$$
                 u=p^n\bmod p^{n+1},\qquad
                 u=0\bmod j^{n_j}\quad(j\ne p\text{ active}).
$$
Take a point approaching $L$ at that valuation, avoiding all other components of the **currently active** boundary. The needed angular conditions are as follows.

* In case $b\ge1$, for every strictly earlier block the required angular readings are attained by the chosen level-$b$ normal vector. Indeed the prime splits the field of §6 containing the divisions of both the old $t_j$ and the corresponding angular value. For all blocks at or above $b$, (9) implies that every integral torus point is divisible by every power of the corresponding prime, by reduction to the finite splitting residue field and principal-unit divisibility. Thus the valuation congruences alone suffice. They are correct for $p$ by the new scalar valuation, for any other modulus by the choice of $u$, and when $L$ is absent from an earlier boundary the valuation there is simply zero.
* In case $b=0$, the chosen level-0 vector meets the required small-prime angular conditions by [compatible.md](compatible.md), §§6–7. At the prime $p$ being lifted this uses (2) and (5) of that note to pass from the old exponent to the new one, regardless of the integral unit in $\pi_0(a)$ after removing its uniformizer column. For all large blocks (9) again leaves only valuation conditions.

In either case the initial normal vector may lie on an intersection with a **later** component. Here is why avoidance is legitimate. On the punctured normal bundle, initially deleting only the other level-$b$ components, take the product torsor prescribing exactly the finite angular readings that impose conditions in the two cases above. The chosen vector gives a residue point on the translated torsor, so a geometric component is Frobenius-stable. This component dominates the open base since the torsor is finite étale. It still has a nonempty geometric open after deleting the remaining active components. Uniform Lang–Weil then gives a rational residue point in that open for sufficiently large $q$, and Hensel lifting realizes it at the chosen valuation. The exclusions depend only on the finite set of active data and exponents, so were available before the fresh prime choices. Generic points can again be used. This proves (7), and in the small-prime case the root condition follows exactly as in [compatible.md](compatible.md), §7: the uniformizer column comes from a degree-one factor when present, and all integral roots have preimages in the permutation torus.

After initialization the chosen valuations at original line components are multiples of $D_*$ as soon as the corresponding prime is new or the old order is being lifted. At a fresh prime on a new component the point is integral on $U_0$. Thus all small-block geometric test sums on $U_0$ remain correct. This completes the induction.

## 8. Conclusions

Every local point eventually freezes since the thresholds increase without bound. Each prime exponent tends to infinity since it is raised at least once per later stage. The global classes at each prime are compatible since a change from exponent $n$ to $n+1$ multiplies the representative by a $p^n$-th power. For $U_0$ project from every later torus to $T_0$ and apply CRT. This gives the full compatible system of [compatible.md](compatible.md), and the small-block geometric tests and all algebraic tests give the full finite-sum assertion on $U_0$.

Any fixed $f$ belongs, up to a constant, to some $N_i$. Write $f=c u_n$ with $n\in N_i$. Its divisor and the constant $c$ are defined over its field $E$ since the normalization is equivariant. For each block $b\ge i$ the evaluation $t_p(n)$ at $n\in N_b$ is likewise defined over $E$. The classes of $c\,t_p(n)$ at the successive exponents give the required compatible system for $f$ by (7). All embeddings and multiplication compatibilities follow from the common torus normalization. For each open $W$ choose $U_i\subset W$, and restrict torsors and Brauer classes to this fixed open. Every commutative torsor of the indicated orders reduces to the torus Kummer system since $\operatorname{Pic}\bar U_i=0$. The same holds for the algebraic Brauer group. Beyond $M_i$ all relevant Brauer classes are algebraic by the geometric quotient condition. These are exactly the arguments of [finite-brauer.md](finite-brauer.md), §2. This proves §1.

The chosen primes can exceed any further finite bounds at each individual step. By specifying successively increasing lower bounds on their norms one may arrange convergence of $\sum_{v\,\mathrm{nonintegral}}(Nv)^{-s}$ for every $s>0$ on each fixed $U_i$. Apart from finitely many old places, all nonintegral places on $U_i$ lie over the exceptional primes of stage $i-1$ or later by the integrality rule of §4. Conversely each activation can use a fresh prime at an original line, even for the zero dual functional, giving infinitely many genuine nonintegral places on $U_0$. This emphasizes why the conclusion is compatible with failure of a restricted-product assertion.
