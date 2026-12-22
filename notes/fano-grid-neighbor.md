# A residual middle quotient and its two outer tests

Calculations, 21 December 2026. I retain the notation and geometric assumptions of [fano-ambient.md](fano-ambient.md) and [fano-grid.md](fano-grid.md). Here the joint group is the product of the elementary rotation group $U$ and an independent negative cyclotomic sign, with $U=V,\mathrm{Rep},A$. This note addresses failure of the first-digit algebra to be irreducible when it preserves the bottom line $Z$. It proves reductions, not the full required pairing control.

## 1. The three lattices

Use $T=\chi T_3(J)$, so the action on $T/\lambda T=M$ is the action on $J[\lambda]$ itself. The direct identification on elements is $v\mapsto v/\lambda$ in the torus of torsion. Use the perfect Hermitian form attached to the principal polarization, normalized up to a constant unit. Choose a hyperbolic pair $z,h$ with pairing $-1$, reducing to the bottom and top of $M$, and orthogonal middle $E$ of rank three. Here and below the same letters are used after reduction. Lifting the isotropic basis follows by successively correcting the two norms and the cross pairing. For a chosen vector already isotropic modulo $\lambda$, its Hermitian norm is zero modulo $3$, so corrections modulo $\lambda^2$ suffice to restart the ordinary lifting.

Suppose the first digit $f(G_L)$ stabilizes $Z=\langle z\rangle$, where $L$ splits the lines and the sign. After adjusting the lift of $z$ modulo $\lambda^2$ and then taking an isotropic lift we may assume
$$
                     g z=(1+\lambda a_g)z +\lambda^2 w_g
                 \qquad (g\in G_k) .                                  \tag{1}
$$
Indeed the original discrepancy modulo $Z$ is a cocycle in $\chi(M/Z)$ descending to the line and sign group, where $H^1$ is zero by the independent negative involution. Lift the coboundary and change $z$ by its multiple of $\lambda$. The norm condition gives **one more digit in the top direction**. Specifically, the $h$ coefficient of $gz$ is divisible by $\lambda^3$ since $B(z,w_g)=0$ modulo $\lambda$ by the norm in (1). Likewise $gE$ has $h$ coefficient divisible by $\lambda^2$ by orthogonality. In (1), $a_g$ is a cocycle with values in $\mu_3$, and
$$
                   w(g)=w_g\bmod(\lambda T+\langle z,h\rangle)
                       \ \in E
$$
is additive with trivial action. Indeed in forming a product the terms with $a_g$ and the lift ambiguity contribute only to $z$ at this precision, $\lambda^2$ is invariant, and every rotation acts trivially on the middle modulo the bottom. A scalar cubic twist changes $a$ by the scalar twisting cocycle, with the common normalization, and **does not change** $w$.

Define
$$
\begin{aligned}
 T_A &= \mathcal O\lambda^{-1}z+E+\mathcal O h,\quad
 T_A^\vee = \mathcal O z+E+\mathcal O\lambda h,\\
 T' &= \mathcal O\lambda^{-1}z+E+\mathcal O\lambda h ,
\end{aligned}
$$
where $\mathcal O=\mathbf Z_3[\zeta_3]$. All are stable. The last is self-dual. The associated isogenies are
$$
       p:J\to A,\qquad p':J'\to A,\qquad
       \psi:A\to A^{\vee\chi}
$$
from the inclusions for $p,p'$ and from multiplication by $\lambda$ for $\psi$. Thus $\lambda_J=p^{\vee\chi}\psi p$ and $\lambda_{J'}=p'^{\vee\chi}\psi p'$. The kernels of $p,p'$ are $Z,Z\chi$ respectively and $\ker\psi=E$ with trivial action. Quotient kernels carry the sign in translating from twisted Tate lattices to actual torsion. The kernel on the neighbor is
$$
       M'=J'[\lambda]=\chi z'\oplus E\oplus\chi h',
             \qquad z'=\lambda^{-1}z,\quad h'=\lambda h.
$$
The two extra divisibilities in (1) are needed here. At the first digit on $G_L$, $h'$ is preserved, so it is **not** legitimate to assert a full first-digit algebra on $M'$ at split-line primes. On an element of the positive sign acting on the lines by $v$, the middle component of the digit applied to $h'$ is $-v$ and that of the digit applied to $z'$ is $w(g)$. The latter two assertions hold in the evident semilinear coordinates, including the common factor of sign on the input for a negative-sign element.

## 2. Killing two outer Selmer images simultaneously

The $p$ and $p'^\vee$ kernels are both trivial copies of $\mathbf F_3$. Both embed via $z$ into their respective first layers $M$ and $T_A^\vee/\lambda T_A^\vee$. At a fresh prime of line Frobenius 1 and sign $-1$, changing to a ramified scalar cubic twist makes both of their local Kummer images zero. In fact the inertia-fixed three-primary torsion of any of the lattices with this scalar action is precisely its first kernel, and the two grade-zero targets here, $A$ and $J'$, have the property that every rational first-layer point lifts through the corresponding inclusion. For $A$, $T_A/\lambda$ has invariant part $E+h$ at this Frobenius and $M$ surjects onto it. For $J'$, its invariant part is $E$ and $T_A^\vee/\lambda$ surjects onto it. All these are calculations at good primes before the twist and away from three, so the local point quotient is computed on primary torsion. At a fresh split-line, split-sign prime the two images are the same scalar graph with first digit $a_g$ and the additional unit of the twist, since the missing first-layer direction in both targets is $z'$ and division gives just (1). In the $T_A^\vee$ calculation the $\lambda^3$ top divisibility ensures no extra $h'$ term survives.

Choose enough inert identity-line primes, preserving old local cubes. Each of the two scalar Selmers is then reduced to inflation from $U^\vee$. Indeed a class not so inflated can be detected at a negative-sign prime over the identity on the lines, and the pair of inverse Frobenii in the old ray extension permits a twist supported exactly at these two primes modulo cubes. Iterate on the two decreasing Selmers as in [fano-independent.md](fano-independent.md). Every inflation in $U^\vee$ is a coboundary after inclusion into the corresponding first kernel: a middle vector $x$ contributes $-v\cdot x$ in the $z$ direction in either module. In the second kernel this uses that $gE$ has top coefficient divisible by $\lambda^2$. Thus
$$
             \Sha(J)[p]=0,\qquad \Sha(A^\vee)[p'^\vee]=0 .       \tag{2}
$$
This is a simultaneous test, with no irreducibility condition on the middle.

In particular a class in $\Sha(J)[\lambda]$ represented by a cocycle in $Z^\perp$ is detected by its image in $\Sha(A)[\psi]$. Moreover all of $\Sha(A)[\psi]$ lifts to $\Sha(J')[\lambda]$, assuming finiteness. Indeed the duality obstruction for $p'$ is the second kernel in (2). A lift is killed by $\lambda_{J'}$ by the displayed factorization. The argument forces neither vanishing nor a selected lift on the neighbor.

## 3. What must be controlled in the middle

Write $S_+,S_-$ for the two first Selmer groups and use induced local structures on the filtration $Z\subset Z^\perp\subset M$. For the primary, take $I$ on $Z$ by preimage, $P$ on $H=M/Z^\perp$ by projection, and $C$ on $E$ by preimage to $Z^\perp$ followed by projection. The opposite has respectively $P^\perp,C^\perp,I^\perp$, using local duality. This is the ordinary subquotient rule with the self-dual form on $M$.

At inert identity-line support all three primary conditions vanish. At a split identity-line support they are the scalar graph of $a$, the graph of the middle first digit $\bar f$, and the same scalar graph. In particular **two**, rather than three, distinct residual interpolation systems are enough on the successive quotients. At a negative-sign support with line action a rotation about an axis $v$ the primary conditions are full on $Z$, the span of $v$ on $E$, and zero on $H$. Indeed the primary local Kummer is zero, while on unramified cohomology the kernel of the map to $M_v$ is exactly the image of $r_v-1$, spanned by $v,z$. Here all three coefficient modules are trivial and their cohomology is unramified.

In the full elementary case $U=V$ one may therefore also reduce $\operatorname{Sel}_P$ to zero: first cut to inflations, then use sufficiently many axis primes detecting the three independent coordinates, with inverse pairs for ray cancellation. These latter places leave the already-forced $p$ classes in place. For $p'^\vee$ they also preserve the prior conclusion: the kernel of $p'^\vee$ already embeds by $z$ as a cyclic coboundary in $T_A^\vee/\lambda$ at $v$, and the *old* unramified condition on the scalar was already full. There is no new scalar class. The same observation permits the axis places to be chosen first. Independent choices of inert identity-line places afterwards can only decrease the three scalar Selmers. In Rep the same argument detects the available axis only. No axis is available in $A$.

Under $\operatorname{Sel}_P=0$, every primary class lifts into $H^1(Z^\perp)$ by exactness, and all such lifts satisfy the induced condition. The kernel of the map from lifted classes to $S_+$ is the line generated by the connecting class of $h$, whose projection into $H^1(E)$ is the inclusion $v\mapsto-v$. As $\operatorname{Sel}_I$ consists of the coboundaries above, the projection of the lifted group to $\operatorname{Sel}_C$ is injective. Consequently $S_+$ embeds in the quotient of $\operatorname{Sel}_C$ by the inclusion line. The missing condition is genuine: not every $\operatorname{Sel}_C$ class has a global lift to $Z^\perp$. On the other side the map from opposite classes lifted to $Z^\perp\chi$ onto $\operatorname{Sel}_{C^\perp}$ **is** surjective by Poitou–Tate applied to the extension with lower kernel $Z\chi$, since the dual obstruction group is $\operatorname{Sel}_P=0$. These conclusions do not by themselves imply any pairing rank.


## 4. Eliminating a bottom-line radical by the second digit

Here is a further sufficient **partial** switch. Assume $w|_{G_L}\ne0$ as in (1). At the cost of arbitrarily many inert identity-line pairs, one can make
$$
           \operatorname{rad} C_- \ \cap\
                     \operatorname{im} H^1(k,Z\chi)
            \ \subseteq\ \text{global torsion Kummers},           \tag{3}
$$
where the image is in $H^1(k,M\chi)$ and $C_-$ is the ordinary primary Cassels–Tate pairing on $S_-$. In particular the statement concerns even those classes lying in the scalar Selmer with very large prescribed dimension. The supports have valuation one and may be chosen outside all previously protected places. The operation retains every class in the primary Selmer which is inflation from $U$. It does not assert control of the pairing on the rest of $S_-$.

### 4a. Local restrictions on a radical lift

Use the exact finite sequence
$$
             0\longrightarrow M\longrightarrow J[3]
                       \xrightarrow{\lambda} M\chi\longrightarrow0 .
$$
A member of the radical in (3) lifts to the multiplication-by-three Selmer of $J$, by the Cassels–Tate interpretation of this exact sequence, or by duality on the finite groups assuming finiteness. In the latter argument one first lifts the Tate–Shafarevich class, then corrects by a global three-Kummer on the source to get the indicated first-layer representative. Normalize the projected cocycle to be literally $u z$ with $u$ a $\mu_3$-valued cocycle, by changing the lift by a coboundary. Its lift now has the form
$$
             n(g)=u(g)\frac{z}{\lambda^2}
                     +\frac{c(g)h+e(g)+s(g)z}{\lambda}
                        \pmod{T},
$$
where the actual action in the torsion torus is $\chi(g)$ times the action used on $T$. Representatives of the coefficients are taken modulo three; $s,c$ are scalar cochains and $e$ is middle-valued. The sign twist on the lift is important. Equation (1) gives
$$
 \begin{aligned}
 d c&=0,\qquad d e=v\cup c,\\
 d s(g,h_1)&=v(g)\cdot e(h_1)+v(g)^2 c(h_1)
                      -a(g)\chi(g)u(h_1).
 \end{aligned}                                                     \tag{4}
$$
Here $v(g)$ is the rotation, with square denoting the dot square. The cocycle $a$ is for the particular parameter being used. Thus $c,e$ lie in finite spaces for any fixed ramification set, independent of scalar variation of the parameter.

At a fresh sign-negative identity-line prime $q$ of unit valuation in the new scalar divisor, the inertia-fixed three-primary points of $J$ are exactly the first-layer $M$, all rational there. Since $H^0(k_q,M\chi)=0$, the inverse image of a given first-layer Kummer under the local three-Kummer map is unique in cohomology. For the projected residue $u(I_q)z$ use the local Kummer of $m z/\lambda$ for $m=u(I_q)/a(I_q)$. Its lift as a cocycle is the differential of $m z/\lambda^3$, using the same global sign convention for division throughout. This statement means the multiplication-by-three Kummer of the point up to the common sign $\lambda^2=-3$. Its inertia at the top and in the middle is zero. Evaluating the normalized lift on Frobenius gives
$$
        c(F_q)=0,\qquad e(F_q)=\frac{u(I_q)}{a(I_q)}w(F_q).         \tag{5}
$$
For the computation, $\chi(g)gz/\bar\lambda_g^3=gz/\lambda^3$ in the actual torsion module, where $\bar\lambda_g=\chi(g)\lambda$, so (1) applies literally. The $h$ component is zero by the extra digit, and the component of $w$ in the bottom does not occur in (5). A change of normalized local cocycle does not affect (5): a coboundary in $M$ is literally zero at such a prime, and a correction of $u$ uses $z/\lambda^2$ and thus affects only $u,s$. In particular $c,e$ stay unramified away from the fixed old set, regardless of the number of fresh primes. If instead $u$ is unramified at $q$, normalize it locally to zero. This is possible since the sign is negative and the unramified group is zero. The local three-Kummer lift then vanishes literally, since the ambiguity is now only a coboundary in $M$. In particular
$$
                        s(F_q)=0                                \tag{6}
$$
in that normalization.

### 4b. A preliminary common choice of Frobenius

Choose a finite old set $S$ containing the data, the primes over three, and the archimedean places. We may suppose the strict scalar $\mu_3$ group at $S$ is zero. A strict class already unramified off an earlier set and locally zero there belongs to a finite list; enlarge the set by detecting that list. This creates no new strict class because a cocycle locally trivial at an added prime was already unramified there. Thus by Poitou–Tate $H^2(G_{k,S'},\mathbf F_3)$ injects into the local groups for every enlargement $S'$.

Choose a sign-negative element $F$ over the identity on the lines with $w(F)\ne0$. This exists by the assumption on $w$ and additivity. All final support sites will occur in pairs $q_i^+,q_i^-$ with Frobenius prescribed as $F,F^{-1}$ on fixed finite old data. Include the fields of **every** possible $c,e$ unramified off $S$ in (4); this is a finite system by ordinary finiteness of cohomology and the affine form of the second equation. At all the new primes relation (5) now implies a *common* value of $u(I_q)/a(I_q)$. Indeed $v(F)=0$, so $e(F^{-1})=-e(F)$, and $w$ is additive. The ratio is determined because the prescribed vector $w(F)$ is nonzero. No rank-two condition on its range is needed.

Subtract the global torsion Kummer of that multiple of $z/\lambda$, together with its global lift. The remaining $u$ is now unramified off $S$. The changed $c,e$ still belong to the fixed finite lists. Write $\mathcal U=H^1(G_{k,S},\mu_3)$, and choose representatives linear in $u$. A change by a global coboundary is made at the level of the lift by subtracting the differential of the corresponding multiple of $z/\lambda^2$. It does not change $c,e$. It remains to exclude **all nonzero** $u\in\mathcal U$ for normalized lifts satisfying (6).

### 4c. Scalar primitives with a skew compatibility relation

For each pair choose a scalar twisting character $\kappa_i$ locally trivial at $S$, with valuation one at the two primes and zero modulo cubes elsewhere. This uses the inverse ray prescriptions as in §2, adding the ray quotient to the fixed data. Use valuation normalization so the digit after all the changes is $a=a_0+\sum_i\kappa_i$. A nonzero normalization unit can instead be carried through all terms. For each $u\in\mathcal U$ choose a scalar cochain $P_{i,u}$, linear in $u$, unramified off $S,q_i^\pm$, with
$$
                  dP_{i,u}=\kappa_i\cup u .
$$
This is possible by the injection above: the cup vanishes locally at old places by the scalar prescription, at new places by the negative sign and unramified $u$, and elsewhere by unramifiedness. The product on two copies of $\mu_3$ is taken in trivial scalar coefficients.

For each pair $i$, write
$$
       R_{ij}(u)=\sum_{q=q_i^\pm}
                  \operatorname{inv}_q(\kappa_i\cup P_{j,u}^q).
$$
Here $P_{j,u}^q$ means the primitive after changing $u$ locally to zero. Explicitly for $u\mapsto u+dC$ use $P_{j,u}\mapsto P_{j,u}-\kappa_j\cup C$. So at a new site it is a character with trivial coefficients, necessarily unramified. The local reading is a nonzero unit times its Frobenius reading with the valuation of $\kappa_i$. Uniform bases can be used at all the primes. It is independent of any auxiliary change of the representative of $\kappa_j$, with the matching change of primitive. Then
$$
                         R_{ij}=-R_{ji}.                         \tag{7}
$$
Indeed use global reciprocity on the $\mu_3$-valued two-cocycle
$$
 \kappa_i\cup P_{j,u}+\kappa_j\cup P_{i,u}
                        -(\kappa_i\kappa_j)\cup u .
$$
The juxtaposition in parentheses denotes pointwise product of degree-one cochains, not cup product. Its differential is minus the sum of their two cups, proving the displayed cochain is closed. Under $u\mapsto u+dC$ the cocycle changes by $d((\kappa_i\kappa_j)\cup C)$. Under $\kappa_i\mapsto\kappa_i+dB$ with matching $P_{i,u}\mapsto P_{i,u}+B\cup u$, it changes by $d(B\cup P_{j,u})$, and likewise for $j$. Thus at the old sites both scalar characters may be set to zero. At the new sites normalize $u$ to zero. Elsewhere all terms are unramified. This proves (7), including $R_{ii}=0$.

### 4d. Prescribing the matrix and the contradiction

All entries $R_{ij}$ for $j<i$ can be prescribed independently in $\mathcal U^\vee$ when selecting the $i$th pair, keeping the fixed old Frobenius data. For an earlier pair $j$, commute a tame inertia generator at $q_j^+$ with an element $\tau$ over the identity on the lines and sign. The commutator fixes every old field unramified at $q_j^+$, and has zero reading on all $\kappa_s$ and $u$. Its reading under $P_{j,u}$ is a fixed nonzero scalar times $u(\tau)$, by the defining differential, and all the other earlier primitives read zero since their fields are unramified at this prime. As $\tau$ varies the functionals span $\mathcal U^\vee$: a class with zero restriction would be inflated from the product of the line group with the independent sign acting negatively on $\mu_3$, whose first cohomology is zero. We may multiply the proposed Frobenius at just $q_i^+$ by these commutators before applying Chebotarev. All terms needed for its local normalization except the desired primitive readings stay fixed. The inverse requirement inside old fields is respected. The primitives for the new pair are then chosen as above. This triangular construction and (7) give the full asserted skew freedom.

If a normalized lift existed, $s_0=s+\sum_j P_{j,u}$ would satisfy (4) with $a_0$ instead of $a$ and be unramified off $S$. At a new site this follows in the local normalization $u=0$: the local $s$ vanishes by (6), and all the adjusted primitives are unramified. Reversing the normalization on $s_0$ uses only the old $a_0$, unramified there. Hence the possible $(u,c,e,s_0)$ are a fixed finite-dimensional vector space, by (4) and finiteness of unramified-outside-$S$ scalar cohomology. Include all their fields in the old prescriptions before selecting any pairs. Applying (6) at both sites of pair $i$ gives
$$
             \sum_j R_{ij}(u)=
                \sum_{q=q_i^\pm}\operatorname{inv}_q(\kappa_i\cup s_0^q).
$$
On the right the adjusted $s_0^q$ vanishes on inertia and is a scalar character at these sites, since $v=0$ and $u$ has been set to zero. Thus the right sides lie in a fixed subspace of the space of columns of dimension bounded independently of the number of pairs. More explicitly they are all zero with the inverse prescription: evaluating the adjusted old character on the two inverse elements gives opposite readings, as the same local adjustment works for the two inverse elements. One may instead use only the bounded-dimension assertion, which also allows general consistent choices of local bases.

The map taking a skew matrix to its row sums is onto the hyperplane of vectors of sum zero, by using only edges to the final index. This holds coordinatewise for entries in $\mathcal U^\vee$. With sufficiently many pairs arrange the left sides to be an injective function of $u$ whose image has zero intersection with the bounded right-hand space. This proves $u=0$ and establishes (3).
