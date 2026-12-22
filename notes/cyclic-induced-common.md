
# Two further restrictions on common induced lifts

Notation of cyclic-induced §4. For any finite $G$, any integral intertwining map between the two monomial inductions $\operatorname{Ind}_P^G(t\pm w)$ kills the residual constant vector. Evaluate the map at the identity coset. Its support is a union of $P$-orbits. A fixed coset would have representative $g\in N_G(P)$ and would require $t^g-t=\pm w$ on $P$. Iterating by the order of $g$ modulo $P$ is impossible since that order is prime to three. On every other orbit the integral coefficients agree on reduction, and the orbit size is divisible by three.

Here is also an obstruction for maps on one constituent, even if those maps do not extend integrally to the entire permutation lattices. Suppose the coefficients are the local Eisenstein integers and their fraction field (or with an unramified further extension admitting an involution taking $\zeta$ to $\zeta^{-1}$). Suppose $W$ is absolutely irreducible and has maps $A,B$ into the two inductions over the local field. No **single vector** $\xi\in W$ can map simultaneously to integral lifts of the constant vector under both maps.

Indeed the invariant Hermitian forms pulled back along the maps are nonzero by evaluating on $\xi$. They are proportional by Schur, with proportionality congruent to one by the same evaluation. For $s\in G$, put $v=(s\xi-\xi)/(\zeta-1)$. Both $Av,Bv$ are integral. Pairing with $\xi$ and reducing shows
\[
                         \sum_x (Av)_x=\sum_x (Bv)_x\quad\bmod(\zeta-1).
\]
But the permutation part makes zero contribution to either sum. For coset representatives $r_x$, the residual monomial contributions differ by
\[
   2\sum_x w(r_{sx}^{-1}s r_x)=2[G:P]w(s),
\]
a contradiction. This does not exclude two unrelated lifts, maps into different irreducible constituents, or a change by coboundaries.
