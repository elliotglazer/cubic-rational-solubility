# Compatible global unit classes at every finite order on a single tuple of local points

This extends [coprime.md](coprime.md) to the full divisibility system, including arbitrary powers of every fixed prime. The new idea is to keep a finite collection of places for each prime where the unramified part of a lifting correction is free at every later step. Their inertia elements then allow independent correction of the Kummer readings at new primes.

**Important distinction.** The tuple is adelic on the **proper surface** $X$, with each component in $U$. It is generally not in the restricted adelic space $U(\mathbb A_k)$. The raw boundary valuations can be nonzero at infinitely many places. For each fixed order only finitely many give a nonzero residue. No rational point of $X$ is asserted.

## 1. The result

Let $X/k$ be a smooth cubic surface over a number field with points everywhere locally. Let $U$ be its line complement, $T$ its rank-twenty unit torus and $z:U\to T$ a normalized evaluation as in [absolute.md](absolute.md). Suppose old points $P_v\in U(k_v)$ at a sufficiently large finite set $S$ have zero Brauer sums on $X$, when completed arbitrarily elsewhere. Then these points extend to **one** tuple
$$
           (P_v)_v\in X(\mathbb A_k),\qquad P_v\in U(k_v)\quad\forall v,
$$
and there is **one compatible system**
$$
                   (t_m)_m\in\varprojlim_m T(k)/T(k)^m
$$
over all positive integers ordered by divisibility such that
$$
                    t_m/z(P_v)\in T(k_v)^m
                           \qquad\text{for all }m,v .
$$
Here and below the congruence is well defined using any representative of the global class. Every finite commutative étale torsor on $U$ has one global cohomology class matching its evaluations at this tuple, by [finite-brauer.md](finite-brauer.md), §2. Moreover for **every** $\beta\in\operatorname{Br}(U)$ only finitely many of the $\operatorname{inv}_v\beta(P_v)$ are nonzero, and their sum is zero. Conversely the last assertion implies the old Brauer condition on $X$. The result uses only the finite theorem of [finite-brauer.md](finite-brauer.md), scalar Poitou–Tate duality and the arguments below. No abelian-variety finiteness hypothesis is used.

## 2. Fixed choices and notation

Write $B/k$ for the Galois field of the lines, $G=\operatorname{Gal}(B/k)$. Use the quasi-trivial torus of the line configuration
$$
        Q=T_P=\prod_{L\bmod G}\operatorname{Res}_{K_L/k}\mathbf G_m,
            \qquad K_L=k(L),\qquad
          1\longrightarrow T_A\longrightarrow Q
              \overset{\pi}{\longrightarrow}T\longrightarrow1 .
$$
The basis cocharacter for a geometric line maps to its integral column $r_L\in\Lambda=X_*(T)$. Fix a basis of twenty such columns, as in [twenty.md](twenty.md), §1. For each line $L$ choose a nonzero $K_L$-rational normal vector to $L$ at a point off its intersections. Let $A_L\in T(K_L)$ be its leading coefficient evaluation as in [odd.md](odd.md), §3. This choice is possible since the line is a projective line over $K_L$. For a distinguished degree-one good place of $K_L$ over $q$, and any positive integer $a$, there exists a local section at $q$ with boundary valuation $a$ along $L$ and
$$
                   z(P_q)=\varpi_q^{a r_L} A_L\,\epsilon
                   \tag{1}
$$
with $\epsilon$ a principal torus unit. Use a local parameter to the power of the uniformizer indicated, with leading coordinate the chosen normal vector. Smooth local coordinates and Hensel lifting give (1).

Fix representatives generating a finite subgroup $\mathcal C\subset\operatorname{Br}(U)$ mapping onto $\operatorname{Br}(U)/\operatorname{Br}_1(U)$. This quotient is finite by the secondary-residue computation of [finite-brauer.md](finite-brauer.md), §1, since the finite-rank geometric graph coordinates over $B$ are killed on invariants by $|\mu(B)|$. Let $D_*$ kill $\mathcal C$. Enlarge the initial finite set to include all bad places of the geometry, $\mathcal C$, the chosen $A_L$ and normal vectors, and enough places to kill the ordinary ideal class group of each $K_L$ after removing the places above the set. Any enlargement uses arbitrary open points, without affecting the old condition on $X$. Include the fixed exclusions in [twenty.md](twenty.md).

The local quotient $C_v=T(k_v)/\pi Q(k_v)$ is killed by $[B:k]$, since it embeds in $H^1(k_v,T_A)$ and the torus splits over $B$. At good primes integral torus points are in $\pi Q(k_v)$, by smooth lifting and Lang's theorem on the finite residue field. We also use that the subgroup of principal units is divisible by every prime different from the residue characteristic.

For each rational prime $p$ choose $d_p\ge2$ with
$$
     1+p^{d_p}\mathbb Z_p\subset\chi_p(G_B)\subset\mathbb Z_p^\times ,
$$
where $\chi_p$ is the $p$-adic cyclotomic character. Such a $d_p$ exists since $B$ is a number field. Fix
$$
 R_p\ge\max\{d_p+v_p([B:k])+1,\ v_p(D_*)\},
                 \qquad c_p=1+v_p([B:k]).
$$
At a prime $q$ good for this data with line Frobenius of order $f$, if
$$
                         v_p((Nq)^f-1)\le R_p,\quad q\nmid p ,
                         \tag{2}
$$
then the $p^{R_p}$-th powers of the integral torus are $p^n$-th powers for every $n\ge R_p$. Indeed the reduction group embeds in a product of multiplicative groups over the degree-$f$ residue extension. Its $p$-part is killed by $p^{R_p}$ and the principal units are $p$-divisible. The same statement applies to $Q$.

## 3. A small strengthening of the finite construction

At a finite initial stage we will use [finite-brauer.md](finite-brauer.md) at a modulus divisible by $p^{R_p+c_p}$. For each of finitely many such primes $p$ we may include, in addition to the usual twenty new positions, **two further positions per basis column**. Require the primes $q$ at these additional positions to split $B$ and satisfy
$$
                         v_p(Nq-1)=R_p .                   \tag{3}
$$
They may avoid any fixed finite set. Their rational residue characteristics can be made pairwise distinct and larger than all the primes currently under consideration. For a later one-prime initialization they can also split an auxiliary finite Galois extension $F/k$ containing $B$ of degree prime to $p$.

Here is why this addition is permitted. In the finite reference proof of [odd.md](odd.md), §4, include the two evaluations at $g,g^{-1}$ for the same label, with $g\in G_B$ having $\chi_p(g)=1+p^{R_p}$. When $F$ is present choose $g\in G_F$, possible because an open pro-$p$ group in the cyclotomic image is unchanged on passing to a subgroup of index coprime to $p$. The two readings cancel on every test, since the line residues used in the construction are ordinary stabilizer characters. Require the final exchanged primes to keep the cyclotomic reading modulo $p^{R_p+1}$ as well as the line and test data. These are finite conditions already available at the stated high modulus. They force (3). The finite selection and pair freedom arguments apply unchanged with more positions. In the annihilator calculation a row at any extra position is determined by the pairing equations against all twenty original basis positions, even if one label is repeated. It is precisely the row of the same alternating form. Thus the old proof still corrects every defect. This gives (3) with the indicated valuation-one line residues and actual transverse realizations. We call the two sets of twenty primes obtained for a given $p$ its auxiliary places.

## 4. Induction data

At any finite stage an initial segment of rational primes is active, each with an exponent $n_p\ge R_p$. Write $D=\prod p^{n_p}$ over these primes. A finite set $S'$ contains the prescribed places, all nonintegral places used, all places above the active primes, and all the exclusions and integral realization cutoffs at modulus $D$. We keep actual points at $S'$ fixed forever. For each active $p$ a global $t_p\in T(k)$ is integral off $S'$ and at every $v\in S'$ satisfies
$$
       z(P_v)/t_p=h_{v,p}^{p^{n_p}},
           \qquad h_{v,p}\in T(k_v),\qquad
                  [h_{v,p}]\in C_v\text{ of order prime to }p .       \tag{4}
$$
At the two auxiliary places for each basis index $i$ of $p$, the valuation of $z(P_v)$ is $a_v r_i$ with $p\nmid a_v$, and (3) holds. Thus the valuations of $t_p$ at either choice of these twenty places form a basis modulo $p^{n_p}$. All $A_L$ are integral there. Finally the sums for $\mathcal C$ over $S'$ are zero.

To begin, activate all primes up to at least five and all prime divisors of $D_*$, taking an initial segment. Set $n_p=R_p$. Apply the finite theorem at the higher modulus $\prod p^{R_p+c_p}$ with the additions in §3 for all these primes. Use the one resulting global torus point as each $t_p$. The high congruence gives (4) because raising a local root to $p^{c_p}$ kills the $p$-part of its image in $C_v$. Take $S'$ to contain the new positions too and any further finite exclusions. All other places have integral open witnesses in the finite theorem and zero $\mathcal C$-readings.

At any time we may enlarge $S'$ by an arbitrary finite set. Off the old $S'$ the $t_p$ are all integral, and the combined unramified Kummer class of modulus $D$ is realized by an integral point of $U$ by the uniform finite-field argument of [odd.md](odd.md), §3. The roots in (4) are then integral, hence in $\pi Q(k_v)$. The $\mathcal C$-invariants are zero. In particular before each operation include any new finite cutoffs needed **at the next modulus** by realizing the old modulus in this manner.


## 5. Activating the next prime

Let $p$ be larger than the active primes. Put $n=R_p$, $M=p^{R_p+c_p}$. Form a CRT representative $t_D\in T(k)$ of the preceding classes. The Galois closure $F/k$ of
$$
                 B(\mu_D,\sqrt[D]{t_D},\sqrt[D]{A_L}\text{ for all }L)
$$
has degree prime to $p$. Indeed the line group has prime factors only $2,3,5$, the prime factors of the cyclotomic degree are smaller than $p$, and the Kummer extensions and all their conjugates have degrees supported on the earlier primes. Enlarge $S'$ by all newly needed finite exclusions, including places above $p$ and the cutoffs for the joint normal-bundle torsors below.

Apply [twenty.md](twenty.md) with the additions in §3 at modulus $M$, with the old actual points at $S'$, requiring all new primes to split $F$. This gives $t_p$ integral elsewhere. At the old places the high precision gives (4). At each new prime $q$ with label $L$, choose a positive integer $a$ with
$$
                         a=0\bmod D,\qquad a=1\bmod M .
$$
There is a point with this boundary valuation and the required old Kummer readings modulo $D$ and new readings modulo $M$ together. For clarity, on the punctured normal bundle the old angular Kummer target is zero because $q$ splits the division field of $t_D$. This is attainable on the chosen normal vector since $q$ splits the division field of $A_L$. The new angular target is the one provided by the finite construction at valuation one. The two geometric monodromy groups have coprime orders, so the joint geometric image is the product. After twisting to the two targets there is a Frobenius-stable geometric component in the product torsor, by the criterion in [odd.md](odd.md), §3. Lang–Weil and smooth lifting give the indicated actual point, with the leading coefficient unchanged by choosing the specified positive valuation. Only finitely many fixed cutoffs are needed for these two moduli.

At these new places (4) holds for every active prime since the torus sequence splits there. The $p$-auxiliary valuations are units modulo $p$. The $\mathcal C$-readings vanish by the valuation factor $a$, divisible by $D_*$, in the local residue formula of [finite-brauer.md](finite-brauer.md), §3. Add the new places to $S'$. This proves the activation step.

## 6. A Frobenius lemma for lifting a fixed prime

Fix now an active prime $p$, set $n=n_p$ and keep all other exponents as they are. Let $S'$ already contain the cutoffs for the next modulus $pD$. Fix a line representative $L$. For each current prime $\ell$ choose cocycle representatives over $K_L$ of
$$
         \alpha_\ell=\kappa_{\ell^{n_\ell}}(t_\ell/A_L).
$$
Let $Y_L$ be the finite group of $\mathbb Z/p$-characters of $G_{K_L}$ unramified away from the places above $S'$ and unramified also at all places above the $p$-auxiliary primes.

**Claim.** Every functional on $Y_L$ is a sum of at most two Frobenius evaluations at distinguished degree-one places of $K_L$ over distinct new ground primes $q$ outside $S'$. They can be taken satisfying (2) and
$$
             \alpha_\ell|_{k_q}=0
                         \quad\text{for every active }\ell .           \tag{5}
$$
Here the restriction uses the chosen degree-one place. Any finite set of further exclusions is allowed.

An arbitrary functional is evaluation at some $g\in G_{K_L}$, since evaluations form a subgroup of the dual with zero annihilator. Write $f$ for the order of its image on the lines. If $v_p(\chi_p(g)^f-1)>R_p$, take $w\in G_B$ with $\chi_p(w)=1+p^{d_p}$ and write $g=w(w^{-1}g)$. Both factors now have the required bound on the valuation, using their respective line orders 1 and $f$. Indeed
$$
         v_p((1+p^{d_p})^f-1)=d_p+v_p(f)\le R_p
$$
by the binomial formula, including $p=2$ since $d_p\ge2$. Characters add on this product. Thus consider one factor with the bound already satisfied.

We may change this factor on the left by products of inertia elements so that every $\alpha_\ell$ vanishes on it, **preserving** its line action, $p$-adic cyclotomic value and all $Y_L$-readings. Process the active rational primes $\ell$ in increasing order. For each of the twenty basis columns choose one of the two $\ell$-auxiliary primes whose rational residue characteristic $Q_i$ is different from $p$. This is possible by the distinctness in §3. We have $Q_i>\ell$. Use the inertia subgroup at its specified geometric prime, contained in $G_B$ since the prime splits the line field. Inertia acts trivially on the $p$-power roots of unity. It also acts trivially on roots of unity for all the current primes $j\le\ell$, since $Q_i>\ell$.

For earlier $j<\ell$, the $\alpha_j$-values on this inertia are thus additive and can be killed by taking powers divisible by $\prod_{j<\ell}j^{n_j}$. When $\ell\ne p$ also take the powers divisible by $p$ to kill all ordinary $Y_L$-characters. When $\ell=p$ these characters are already unramified at the chosen primes. All imposed powers are coprime to $\ell$. The $\alpha_\ell$-values still span $T[\ell^{n_\ell}]$ in geometric coordinates. In fact the tame inertia readings are precisely unit multiples of the twenty basis columns modulo $\ell^{n_\ell}$ by (4) and the auxiliary valuations, since $A_L$ is integral there. This permits arbitrary additive correction of $\alpha_\ell$ without changing its predecessors. The effects on later primes are immaterial, since they are corrected afterwards. This proves the assertion about the adjusted factor.

Use Chebotarev in a finite normal quotient recording the line action, the finite cocycles and characters and their conjugates, and $\chi_p\bmod p^{R_p+1}$. A prime with the indicated Frobenius at a chosen place above it has a degree-one place of $K_L$, since the element fixes $L$. All the Kummer classes are unramified there and their Frobenius readings vanish, giving (5). The specified cyclotomic value gives (2). This proves the claim.

The distinct rational residue characteristics are used here for a precise reason. Later, the residue characteristic of an early auxiliary place can itself become an active prime. The increasing order and the availability of two choices prevent the corresponding ramified cyclotomic action from undoing an earlier correction.

## 7. Lifting one active prime by one exponent

We will find $a\in Q(k)$ and take
$$
             t'_p=t_p\,\pi(a)^{p^n},\qquad n'_p=n+1
$$
leaving other primes unchanged. At each old $v\in S'$ other than the $p$-auxiliary places, put $h=h_{v,p}$ from (4). Choose an integer $b$ with $pb=1\bmod\operatorname{ord}([h])$, possible by (4). Choose $a_v\in Q(k_v)$ with
$$
                       \pi(a_v)=h^{1-pb}.
$$
Impose the local class $a=a_v\bmod Q(k_v)^p$. If $a=a_v u_v^p$ there, the next root in (4) is $h^b/\pi(u_v)$, still of order prime to $p$ in $C_v$.

At the $p$-auxiliary places take any preimage $a_v$ of $h$ in the split sequence. Impose **only its valuations modulo $p$**, leaving every unramified part of its Kummer class free. Then $h/\pi(a)$ is a local $p$-th power times an integral torus point. Its $p^n$-th power is a $p^{n+1}$-th power by (3) and $n\ge R_p$. Thus (4) holds for the next exponent with the old surface point unchanged. The sequence is split here so its quotient condition is automatic.

To realize these local requirements, work separately over each $K_L$ in the permutation torus. The prescribed local classes at nonauxiliary old places and prescribed residues at the auxiliary ones give a functional on $Y_L$ by the sum of the local duality pairings. Choose new primes as in §6 whose readings give the negative of this functional, using the sign of the tame pairing. At the new distinguished degree-one places require residue one and leave the unramified parts free. Require zero residues at all other places outside $S'$. In the restricted direct product the annihilator of the allowed variations on the dual global side is exactly $Y_L$. This uses unramified orthogonality at the auxiliary and new places, all of residue characteristic different from $p$. The scalar Poitou–Tate argument of [six-primes.md](six-primes.md), §4, now gives a global class in $K_L^\times/K_L^{\times p}$. Avoid repeated ground primes across all factors in these choices. Use the fixed ideal-class exclusions to adjust by global $p$-th powers so the actual valuations off $S'$ are one at the distinguished places and zero elsewhere. We have obtained $a$ as required, with at most two new places per line orbit.

At each new ground prime $q$ choose a positive integer $u$ with
$$
              u=p^n\bmod p^{n+1},\qquad
              u=0\bmod\ell^{n_\ell}\quad(\ell\ne p\text{ active}).
$$
Use (1) with valuation $u$. The selected degree-one prime gives
$\pi(a)=\varpi_q^{r_L}\omega$ with $\omega$ integral. Thus
$$
         z(P_q)/t'_p =
         \varpi_q^{(u-p^n)r_L}(A_L/t_p)\epsilon\omega^{-p^n}.
$$
The valuation exponent is divisible by $p^{n+1}$. All unit factors are $p^{n+1}$-th powers in the integral torus by (2), (5) and principal-unit divisibility. For $\ell\ne p$, (1) and (5) likewise give $\ell^{n_\ell}$-divisibility of $z(P_q)/t_\ell$. In every case the roots may be taken in $\pi Q(k_q)$, since the uniformizer column comes from a degree-one factor and all integral torus points have such preimages. This proves (4) at the new places. The $\mathcal C$-readings vanish because $D_*\mid u$. Add these places to $S'$. All other integrality requirements and the prior basis valuations in (4) are unchanged. This completes the lifting step.

## 8. Passage to the full system and limits

Alternate activating the next rational prime and lifting every currently active prime once, always adjoining the next place of an enumeration to the fixed set as well. Every finite step uses only finitely many places. Each actual local point eventually becomes fixed. For each $p$, all later changes to $t_p$ are by powers preserving the earlier levels, so the compatible classes at the prime powers are defined, including lower exponents by projection. CRT gives $(t_m)_m$ over all integers. For any fixed place and modulus, eventually that place is fixed and the modulus divides $D$, so (4) proves the desired congruence. All $\mathcal C$-sums have finite support and vanish, since outside the initial fixed set the new places meet at valuations divisible by $D_*$. Every remaining Brauer class differs from a member of $\mathcal C$ by an algebraic class, whose assertion follows from the unit cup and global reciprocity in [finite-brauer.md](finite-brauer.md), §2, at its own finite order. This proves §1.

The construction uses infinitely many genuinely nonintegral places, since each activation adds fresh primes of positive boundary valuation. For each fixed $m$ the boundary valuations outside a sufficiently large finite set are divisible by $m$. Thus the tuple is in the proper adelic product and every individual test has an ordinary finite sum, but it is **not** an adelic point of the open in the restricted-product sense. There is no implication that the compatible system $(t_m)_m$ comes from one rational point of the torus. Such a requirement would be much stronger by [unit-equations.md](unit-equations.md), §4.
