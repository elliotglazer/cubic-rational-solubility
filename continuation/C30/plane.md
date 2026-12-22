# Two degree-nine polynomials suffice in the last primary coincidence

C30. This strengthens C21 `plane.md` §4 using C21 `secondary.md` §§3–4 in the opposite orientation. Keep C21's elliptic 3-primary finiteness assumption (E), elementary interpolation, arithmetic duality and the fixed-field detector of C21 `commutator.md`. The last Schinzel specialization uses only **two irreducible degree-nine polynomials**, even in the locally trivial branch. The early exits and comparison with the initial Brauer test may use the degree-three pair hypothesis as before. No new assertion of unconditional prime generation is made.

## 1. Branch, notation and geometry

Work with $\delta=h=\chi,\ J\simeq G,\ w,b_H$ independent and irreducible $H,G,J$ as in C21 `plane.md`. Write $a=H(s)$,
$$
 A=E_a^\chi,\qquad B=E_{1-a},\qquad
 \phi:A\longrightarrow B,\qquad \nu:B\longrightarrow A.
$$
The primary kernel of $\phi$ is $\mu_3$; the dual kernel of $\nu$ is constant. Use C21 `plane.md` §§1–3 through the preliminary cuts and old choices. The case that no allowed $\beta_j$ is locally trivial already uses two degree-nine polynomials in its §3. Here assume that one allowed $\beta_j$ is locally trivial on the prescribed balls and off that set at all smooth specializations. Write $\beta=\beta_j$. It is a class on B with $\nu\beta=\pm b_H$ in $H^1(A)$. The preliminary spaces are
$$
                  U=\langle w,b_H\rangle,\qquad
                  U^*=0\quad\text{or}\quad\langle b_G\rangle .
$$

Use the plane of C21 §1, **always adding a cyclic twist** $k$ with a single private ramified prime. For clarity, the reflection cocycle there is a coboundary on its order-two subgroup, since $P_0=\tau P_1-P_1$. Thus the class descends with order dividing three. The six skew sections used for the contraction can be checked directly. Within one cyclic orbit an intersection would force three equal coordinates, excluded by comparing coefficients as in C21 `secondary.md` §1, also at infinity. For opposite parity sections with J-indices 0 and 2 the relative permutation is a transposition. Its fixed slot with root $r_i$ forces $s=r_i$, since the J-roots differ. In either other slot, equality using the reversed line formulas then forces $u_1=-r_i$. This is impossible since the J-polynomial of the reversed pair is a nonzero constant shift of its G-root polynomial. Thus the contracted cubic pencil has nine distinct simple base points. Each nodal H-member is smooth at these points. The action on the nine points preserves the component triples (12) of C21, which cut hyperplane divisors on the generic cubic. Consequently it acts by plane projectivities, constant because four points form a projective frame as there.

For a twist by k, local solubility of the twisted torsor at some smooth parameter at each place splits the resulting Severi–Brauer plane. Write its rational cubic forms $S(v),T(v)$, so $s=S/T$. For $k$ ramified off the G splitting field, the pullbacks of H and G are both irreducible of degree nine by C21 §1. In particular the three G factors of §4 there no longer arise. At any H-member $s=t$, the divisor of the restriction of $T$ consists of the **nine simple base points**. Indeed $T=S-tT=0$ is the base scheme, already reduced. This statement also holds on the normalization, since those points are smooth.

## 2. Choosing k and the additional dual class

Enlarge the initial finite set as needed for the fixed constants in the lift below before choosing private primes. The added places use ordinary good sections. If $b_G$ survives then $g=1$, so $J\simeq G$ differs from H by sign. Use the one-prime dual detector of C21 `commutator.md` as **k itself**. This k is ramified only at one new H-prime and zero at the old places. The chosen H-root ball gives
$$
                         B^*(b_G,k)\ne0
$$
in the dual lifting form at the final specialization. No later y is needed in this branch.

If $U^*=0$, choose a fresh H-prime splitting D,H and the sign fields, with all relaxed primary readings zero, by complete splitting in the requisite finite extensions. The zero-old-data Poitou–Tate construction in C21 `commutator.md` gives k ramified there alone and zero at every prescribed place. Impose order one on H in a chosen simple-root ball. In both branches this adds precisely k to the dual space and does not change U. At the private place k is dual Kummer since the dual local condition is full. At every other unspecified place choose a good section, so k is dual Kummer there too. Therefore $\beta+k$ has local points at the required sections and the twisted plane splits. These auxiliary good sections need be fixed for interpolation only at the finitely many further exceptional places of the plane and the constants.

Still in the $U^*=0$ branch, after fixing the plane choose a second large H-prime $\ell$ by complete splitting, including D,H,G, the sign fields, k, the relaxed primary classes for all places prescribed so far, and the finitely many constant radicals of §3. Obtain a cyclic character y ramified only there, zero at every earlier prescribed place. Again prescribe H of order one. The space $U^*$ is now $\langle k,y\rangle$. This place splits k and the G closure, so presents no obstruction to the plane. We show that at this same place one can arrange
$$
                              B^*(k,y)\ne0 .                         \tag{1}
$$

## 3. A single residue controls the pairing

Let $K=\mathbf Q(\zeta_3,\sqrt g)$ and let L be the common cyclic cubic splitting field of G and J over K. Apply C30 `secondary.md` (1)–(3) to the reversed pencil with $\beta$ on B. Its obstruction to a lift through $\phi$ is constant. This constant vanishes, since at every place one can specialize in a smooth ball with $\beta$ locally trivial. A fixed lift over $K(s)$ therefore restricts over $L(s)$ to
$$
                      \kappa\big(d(s-r_i)\big)Q
$$
for $d\in L^\times$, a fixed G-root $r_i$, and a generator Q of $A[\phi]$ identified with $\zeta_3$. An overall sign change has no effect. At any one specialization add the global kernel class $\kappa(T)Q$, obtaining restriction $\kappa(d(S-r_iT))Q$. Here S,T are the values of the **actual plane forms** in one global scaling. In choosing $\ell$, include in its completely split fields the cube roots of all products $d(t-r_i)$ and conjugates for all H-roots t.

At the final specialization the plane gives $\beta+k=0$ in $H^1(B)$. The lifted class on A thus represents a preimage of $-k$ under $\phi$. Let $c_v$ be any local kernel representative, possible by local triviality of $\beta$. Then
$$
                 B^*(k,y)=\pm\sum_{v\text{ of }K}
                                \operatorname{inv}_v(c_v\cup y_v) .    \tag{2}
$$
Indeed a ternary lift of k as in C21 `exceptional.md` maps to another preimage with the opposite sign. Their sum comes from one global kernel class, whose pairing sums to zero. The local ambiguities are primary Kummer and annihilate y. This identifies (2) over K up to the harmless common convention. No finiteness over K is needed.

By construction y is zero at all prescribed places before $\ell$, and at the terminal G-prime by §4 below. At unprescribed places the binary pair is primitive. Away from G the adjusted radical is a unit, so the lift is unramified since inertia lies in $G_L$. At good reduction one may take $c_v$ unramified. At H the cocycle for $\beta$ takes values in the smooth identity component of the nodal B-fibre, by C21 `secondary.md` §1 reversed. Trivialize it there over the unramified extension and lift the trivialization through the period-lattice quotient $\phi$, exactly as in its §4. This again permits unramified $c_v$. Thus at every unprescribed place with y unramified the term is zero. Any harmless extra H-prime used for the terminal sign adjustment satisfies the same calculation.

At $\ell$, the splitting of L makes the cocycle for $\beta$ identically zero. The chosen kernel representative is just the displayed radical. Require $T$ a unit, and $S/T$ reducing to a chosen H-root t. At every place above $\ell$ the constant factor $d(t-r_i)$ is a cube. Consequently (2) over this rational prime is the cup of $\kappa(T)$ with the ramified y, times $[K:\mathbf Q]$ and a fixed unit modulo three. The identifications are compatible since $A[\phi]=\mu_3$ over $\mathbf Q$. In particular there is no cancellation under conjugation.

The value of T modulo cubes is free. On the normalization of the reduced nodal member $S-tT=0$, divide T by the cube of any linear form to obtain a rational function. It has order one modulo three at each base point by §1. Hence its cube-root cover, including any nonzero constant twist, is geometrically integral, with genus bounded independently of $\ell$ by the tame formula. By the Weil bound at sufficiently large $\ell$, each twist has a rational point off the node, base points and the chosen line. This realizes every unit class for T. Vary transversely at that smooth point to obtain order exactly one on H without changing the unit class. Choose a noncube value. The local pairing with ramified y is nonzero by perfect duality. This proves (1) conditional only on the final specialization with the stated terminal properties.

## 4. Terminal specialization and conclusion

Apply C21 `plane.md` §5 with the two degree-nine forms. Approximate all the fixed local points and the chosen residue condition at $\ell$ when needed, using the integral line, fixed-content avoidance and the negative cyclotomic H sign as there. The only new unassigned H and G primes occur to order one, so outside the prescribed places the pair S,T is primitive. The H-prime is harmless. The new G-prime forces primary growth by the torsion boundary $[1-a]$, independent by its fresh valuation. Thus the entire preceding dual group survives, in particular y vanishes locally at that G-prime. We have
$$
              U=\langle w,b_H,[1-a]\rangle,\qquad
              U^*=\langle b_G,k\rangle\quad\text{or}\quad
                  \langle k,y\rangle ,
$$
with nonzero dual pairing in both cases. The dual Sha kernel has dimension two. The plane point makes $b_H$ primary Kummer by $\nu(\beta+k)=\pm b_H$. Together with the torsion boundary this bounds the primary Sha kernel by one. Its dimension is even by (E) and the square-order argument of C21 `result.md`, hence zero. This gives w primary Kummer on the same section.

In particular the use of a second auxiliary dual character here does not assume that its pairing with w can be calculated. The class made genuine by the plane supplies the required primary dimension bound.

**Finite checks.** `check_plane.py` and `plane.txt` record 81 finite component-triple comparisons for rotations, reflections and independent translations.
