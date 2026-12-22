# C25. Exact inert-switch formulas and a limit of formal rank amplification

Use [inert-rank.md](inert-rank.md) in the first commuting row, $(\epsilon,\delta)=(+,-)$, full rotations. Retain (A5), for instance by the conditional construction of [C12/schinzel.md](../C12/schinzel.md). This note concerns a subsequent fixed-field move. It computes the full auxiliary pairing on $w$ and explains why changing the pairing on prescribed primes alone, without further control of even one residual prime, does not give robust ranks. The final paragraph gives a different choice of inert probes which avoids introducing independent negative classes on the other two axes.

## 1. The scalar three-form

Let $K/k$ be the signed quadratic extension. All characters on $K$ are written additively with coefficients $\mathbf F_3$. We fix $\zeta$ over $K$. Write $U$ for any finite space of negative characters unramified outside the protected set $S$. Enlarge $S$ at the outset by a finite set killing the three-part of the $S$-ideal class group of $K$, stable under the signs. This is useful for a choice of unramified primitives. Take distinct good inert places $q_i$ outside $S$ such that the Frobenius on $K$ kills $H_S^+$, all positive characters unramified outside $S$. There is then a negative character $\beta_i$ with arbitrary prescribed nonzero inertia at $q_i$, trivial on $S$, and unramified outside $S\cup\{q_i\}$, by scalar Poitou–Tate as in inert-rank.md §2. At every other $q_j$ this character vanishes, since the unramified local line is positive at an inert place. Write $B=\bigoplus_i\langle\beta_i\rangle$.

For an exterior combination $P=\sum u\wedge v$ on $U\oplus B$ with zero cup class take a cochain $p(P)$ with
$$
                    \partial p(P)=\sum u\cup v .
$$
Here one can instead use the alternating cochain representative $(u\cup v-v\cup u)/2$. The difference is a pointwise quadratic coboundary, immaterial at the primes used below where both arguments vanish. Choose $p(P)$ positive by averaging, unramified outside $S$ and the primes indexing the $\beta$ terms of $P$. Indeed the global class vanishes already on the group unramified outside that set. To see injectivity in degree two, the Kummer sequence on the ring of those integers injects its second étale group with coefficients $\mu_3$ into the Brauer group after the class group enlargement. The generic restriction on Brauer groups is injective for the regular curve, and the edge map in degree two from the étale fundamental group is injective by the vanishing of first cohomology of the universal pro-étale cover for these constant finite coefficients. Equivalently use the degree-two inflation obstruction for the inertia kernels at the omitted primes and remove the resulting finite inertia prescriptions by scalar class field theory.

Define whenever $P$ omits the index $i$
$$
      F_i(P)=\operatorname{inv}_{q_i}\big(\beta_i\cup p(P)\big).
$$
The common normalization of the scalar primary pairing may multiply all these functionals by the same nonzero unit. These readings are independent of the primitives. In fact a change is by a positive character, which cannot ramify at any of the inert $q_j$ and thus belongs to $H_S^+$. The latter is killed by the chosen Frobenius. All wedges involving one $\beta_i$ have zero cup class by disjoint supports and local vanishing, using Brauer injectivity. On $\bigwedge^2U$ only the kernel of cup is needed, and $F_i$ can be extended linearly if useful.

There is a single alternating three-form $\Omega$ with
$$
 \begin{aligned}
 \Omega(u,v,\beta_i)&= F_i(u,v),\\
 \Omega(u,\beta_i,\beta_j)&=F_j(u,\beta_i)=-F_i(u,\beta_j),\\
 \Omega(\beta_i,\beta_j,\beta_l)&=F_l(\beta_i,\beta_j).
 \end{aligned}                                                     \tag{95}
$$
There is no need to prescribe $\Omega$ on $\bigwedge^3U$. To check the second equality use the cocycle
$$
       p(\beta_i,u)\cup\beta_j+\beta_i\cup p(u,\beta_j).
$$
Only $q_i,q_j$ contribute to reciprocity. At $q_j$ one has $p(\beta_i,u)=-p(u,\beta_i)$ up to the pointwise product correction and an immaterial positive character. This gives the claimed antisymmetry. The same computation with $u=\beta_l$ yields alternation in the third line. At the place $q_l$ the outer characters both vanish.

## 2. The primary matrix on the pure $w$ additions

Let $h=\tau-\gamma$, so $D w=h w$ and $w=e+t$. Suppose the new scalar digit is $\tau'=\tau+\beta$ where $\beta=\sum_i\beta_i$. At every selected place the whole old digit is zero locally, since the positive old inputs are killed by hypothesis and the negative inputs are unramified. Thus the new local graph is the negative line on each coordinate. The old first spaces persist and acquire exactly the $\beta_i$ additions on each eligible coordinate. This follows by subtracting the corresponding inertia multiples, as in inert-rank.md §6. Current $w$ torsion is $(h+\beta)w$.

Normalize the primary pairing by the norm of $w$. For an old positive mixed class $Y$ let $u$ be its $w$-coordinate, an element of $U$ after choosing this space large enough. The pairing of $Y$ with the old torsion $h w$ is zero, and $u\cup h$ has trivial class by local isotropy. The new pairing has
$$
 \begin{split}
      \mathfrak b'(Y,\beta_i w)&=\Omega(u,\beta_i,h+\beta),\\
      \mathfrak b'(\beta_i w,\beta_j w)&=
                             \Omega(\beta_i,\beta_j,h+\beta).        \tag{96}
 \end{split}
$$
For old pure $w$ arguments $u,v$ the change is $\Omega(u,v,\beta)$.

Indeed insert one prime at a time, with no changes at old places. On persisting arguments the change at step $i$ is $F_i$ of the contracted wedge. To see this directly use a primitive of the contracted cup. Its product with the scalar change gives the correction for the differential of the old lifts, and the only new invariant is the reading at $q_i$, where those arguments vanish and the old comparison is unramified. This is the inert primary variation of inert-rank.md §6. At the first insertion of $\beta_i w$ pair against the current torsion to get
$$
        -F_i\big(u,h+\sum_{j<i}\beta_j\big).
$$
At all later stages the further term is $F_j(u,\beta_i)$. Equation (95) gives the first line of (96). Apply the same argument to $u=\beta_i$ at insertion of $\beta_j$, $i<j$, to obtain the second.

## 3. What one residual prime can hide

Consider a proposed application with $m$ prescribed inert primes of the above kind and $r\ge1$ more inert primes, at least one of them denoted $q_*$. Assume the individual $\beta_i$ exist also for these residual primes. In a use of the prime-value hypothesis one can force their old positive readings to vanish, for example by the ray sum with vanishing prescribed readings. All root fields used in this paragraph are fixed **before** selecting the $m$ prescribed primes and are unramified there.

Even one extra index contributes to the prescribed $w$ block the matrix
$$
                         \big(\Omega(\beta_i,\beta_j,\beta_*)\big)_
                                   {1\le i,j\le m}.                  \tag{97}
$$
In the formal system keeping only the Frobenius information of abelian ray constraints over the root fields, this is an **arbitrary alternating matrix**. Indeed take a finite normal positive field containing those fields and all old coefficients. On its absolute Galois group the $\beta_i$ are still independent by their private inertias. The positive primitives $p(\beta_i,\beta_j)$ on the joint kernel are independent modulo restrictions of additive characters of this fixed field. For a direct proof choose elements $g_i$ on that group with the independent readings $1$ on $\beta_i$ and zero on all the others, killing all old characters, using inertia. Then $[g_i,g_j]$ kills every abelian reading over any of the fixed root fields. Its primitive readings, up to sign, are the elementary exterior coordinates by (95) and the cochain differential. In a finite quotient retaining all data one can choose an involution over the relevant negative root stabilizer. More generally use the Frobenius coset specified for that root. The element over the inert place of $K$ is a square of a lift, and changing the lift by such a commutator changes its primitive readings by twice the same elementary coordinate, since the primitives have positive sign on the common kernel. The $\beta_i$ vanish on the square of any negative lift. This proves the independence. The same modification does not change readings involving an old character and only one of these $\beta_i$.

Consequently an arbitrary formally permitted choice for (97) can annihilate the entire prescribed $w$ block regardless of its earlier values. If the old positive first space has dimension $d$ then the resulting radical contains a subspace of the prescribed $w$ span of dimension at least $m-d-r$. In fact its rows against the other new coordinates vanish: old torsion on the $d,r$ plane has no $w$-component and the contractions stay zero at all insertions. Its rows against old classes have rank at most $d$ and those against the $r$ residual $w$ vectors rank at most $r$. Quotienting by torsion costs at most two dimensions. Thus inserting arbitrarily many independent $w$ auxiliary vectors cannot by itself force a small radical uniformly in the remaining Frobenius data.

This is a limitation of a **formal amplification argument**. It does not assert that every resulting Frobenius class occurs as the residual prime of a polynomial specialization. Such an assertion would need more than the abelian ray-sum calculation. In particular the calculation does not rule out additional identities forced by the actual parameter or a prime theorem with nonabelian control.

## 4. Alternative inert primes on the two ordinary cubics

For the two active slopes $a_q=\pm1$, suppose instead that every further inert prime satisfies
$$
 b=-a_q\psi\ne0,\qquad \gamma=0,\qquad
      \Delta c=a_q\Delta\tau
$$
locally, where the two changes are negative, unramified off these primes, zero at $S$, and $\Delta\tau$ has nonzero inertia at each. Here $b,\psi$ are unramified locally. The old (A5) persists if obtained from the protected cuts of (148)–(150) in [C12/schinzel.md](../C12/schinzel.md). Indeed positive scalar coefficients are unramified at every new inert place regardless of the graph, since tame inertia has negative sign there. The protected cuts therefore apply to those same global positive characters.

The negative mixed first space **does not change dimension** in this case. In the description of inert-rank.md §3 the map is
$$
 (f b-g\psi)d+u r\ \longmapsto\
             (f b-g\psi)d+(u+f\Delta\tau+g\Delta c) r .
$$
At a new place the negative scalar $u$ vanishes and the new graph on $r$ has entries $b d+\Delta\tau r$, since the old negative unramified inputs are zero. Thus the displayed class is locally the torsion class with multiplier $f+g a_q$, and the inverse follows by subtraction. At all other places both maps preserve the conditions.

On the positive side subtract the current torsion and the mark to obtain the pure $w,d$ space as before. At a new place its $d$-coordinate **must** vanish, since the $r$-coordinate is zero and the torsion graph has nonzero $b$. The $w$-inertia is arbitrary. In fact the new pure space contains the old one and maps surjectively to the space of all these $w$-inertias, with old pure space as kernel. To prove surjectivity first impose the local graph representatives supported on $w$ alone at the new places with arbitrary inertias, allowing the old conditions elsewhere. By Poitou–Tate any obstruction comes from the old opposite Selmer after requiring unramified conditions at the new places in the relaxed problem. To justify the precise graph condition, first prescribe only the inertias, yielding a class modulo the old first Selmer by the unramified dual test. The Frobenius defects on $w,d$ vanish automatically by sign, but an $r$-defect need not yet vanish. This last defect is removed as follows. The global $r$ coordinate is in $\langle b,\psi\rangle$ by the protected cuts. Subtract a combination of the **old** torsion $D e$ and the old mark $X$ to make that coordinate zero identically. Both classes are unramified at the new places, so the prescribed inertias are unchanged. The resulting local class is supported on $w$ and meets the new graph. The inertia prescription was possible since the entire old opposite Selmer has zero $w$-component. The kernel statement follows from the same local graph.

The many-prime form (95) cannot be applied verbatim to all the individual primes in this last setting. A scalar supported on just one of these primes and zero on $S$ violates reciprocity against $b$. For a group of primes with identical nonzero positive readings up to sign, the inertial combinations annihilating their common reading do have such scalar representatives, by Poitou–Tate.
