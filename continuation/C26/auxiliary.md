# Independent local and output-prime conditions in the pair construction

All conclusions below concern the same common scalar in C26/pair.md, with the refinements of centers.md and degrees.md allowed. Write $k_0$ for the initial field, $k_1$ for the interpolation field of relative degree $n$, and $k$ for the final quadratic extension. A designated prime is the unique new prime where the scalar valuation is one modulo three, produced by interpolation. The signs are in the order $(\chi,\sigma)$, cyclotomic and ordering.

## 1. Equal second readings on the two branches

At every active pole $p\equiv4,7\pmod9$, we may use two trivial scalar classes with the **same** reduction modulo three on the good axis. In the notation of centers.md §4 choose both reductions to be $-f(e)/2=f(e)$ in $E_*(\kappa)/3E_*(\kappa)$. They sum to $-f(e)$ as required. The bounded exclusions and point count there give the local input. The prescribed first-kernel sign is imposed on both together.

Here is the translation to a second unramified reading. On the good axis over this completion the coefficient is a cube. On the normalized model $E_*$ the primary rational torsion is $E_*[3]$; reduction modulo three identifies the local points modulo three with the same group. Indeed reduction has pro-$p$ kernel, and Frobenius on the primary group is scalar modulo nine, congruent to one modulo three but not modulo nine. For a point reducing modulo three to $f(e)=(0,-1)$, its three-division Kummer evaluated on arithmetic Frobenius is
$$
                    ((a-1)/3) f(e)
$$
in $E_*[3]$, where $a\bmod9$ is the scalar of local Frobenius. Lift $f(e)$ to a nine-torsion point above it to check this formula. This vector lies in $E_*[\lambda]$, and its coefficient is a fixed nonzero multiple of $(\#\kappa-1)/3\bmod3$ since $a^2\equiv\#\kappa\bmod9$. The choice of generator, the division by $\lambda^2=-3$, and sign of the chosen first reading affect only the indicated conventions. In contrast an isolated trivial branch in centers.md §4 has class $-f(e)$ on the good axis. Either convention yields a uniform multiple once chosen at every pole.

## 2. Two ramified branches with prescribed local scalar

At a sufficiently large good rational prime $p$ of sign $(+,-)$ or $(-,-)$, assume $b$ is a cube in the ordering completion $M=\mathbf Q_p(D)$, unramified quadratic. This condition holds in particular at primes with involutive Frobenius in the lines, since $M$ also contains $\zeta$. Conversely with $b$ a cube, the conjugate coefficient is also a cube, so the square of Frobenius acts centrally on the lines. This central element commutes with Frobenius but is inverted by its negative ordering sign, hence is trivial. Thus the mark vanishes.

Prescribe $k_0$ split completely at this prime. At each chosen factor $\mathbf Q_p$ take any two distinct nonzero small target values $t,t'\in p\mathbf Z_p$. Use $X=x+D$, and solve
$$
          2x^3+6D^2x=\operatorname{Tr}_{M/\mathbf Q_p}(X^3)=t'-t.
$$
There is a unique small solution with $x\ne0$ by the unit derivative at zero. Since $b$ is a cube, Hensel gives $Y\in M$ with $bY^3=X^3+t$. Then the two scalar outputs of projection from the Eckardt point are exactly $t,t'$. The parameters are in the regular open set since $s=1$ and $x\ne0$. In particular one may prescribe both outputs to be the same ramified cube class: use valuations $1,1$ or $1,4$ and take matching units, differing slightly in the equal-valuation case. The analogous choice is available for a class of valuation two. Use this on every branch desired and use ordinary trivial pairs on the remaining factors. All conclusions on classes persist after small perturbations and after approximating the Eckardt center as in centers.md.

## 3. Both signs of the designated prime can be fixed in advance

Include an auxiliary prime of the preceding kind with signs $(+,-)$. It can be a place where the two prescribed classes must already be ramified. Use two local inputs of orders $(1,1)$ and $(1,4)$, representing identical prescribed classes on both branches in both searches. At this place the norm polynomial $G$ changes valuation by three because the leading coefficient $3s$ is the same unit. For a nearby generic center, the ratio of the leading coefficients $A_1$ remains a unit after any common scaling of the center. Thus the parity of the valuation changes while the local scalar classes do not.

For an independent cyclotomic adjustment take a large good prime with line Frobenius an involution of signs $(-,+)$, split completely in $k_0$, distinct from the optional parity prime used in pair.md. Use the local order-zero versus order-three variant of pair.md §3: in the split ordering algebra take $X=(1,2)$ and $bY^3=(-8,-1)+(p^3,p^3)$, giving $T=-9+p^3$, $T'=p^3$. Compare with the all-unit choice of that section. Both scalar classes are trivial at this prime in both searches because every rational unit is a cube. The change of valuation of $G$ is again three.

Use one local factor for either adjustment, prescribing the same global affine line through the two inputs at local parameters zero and one. Change only one of the $n$ local interpolation roots from near zero to near one, leaving all other roots at their original inputs. This changes the local norm of the interpolation value in the degree-nine root field by valuation three, by the computation in pair.md §5. All other local prescriptions remain identical. In particular the sign of the fresh absolute-degree-one prime, read by the pullback of either quadratic character to that root field, changes by exactly the pair of signs at that auxiliary prime. The contribution to the ray requirement is computed over the whole completed root algebra, so there is no splitting hypothesis on individual factors of the degree-nine polynomial at these auxiliary places.

Thus we may prescribe either sign independently on the designated prime. The optional distinguished-parity change of order two does not affect either sign. The two order-three changes themselves do not affect any old local scalar class or index, and we still choose the distinguished-parity option after fixing both signs. In particular the designated prime can have negative ordering sign, with either cyclotomic sign, while preserving all the rank, local and exchanged-point conclusions of pair.md. The choice of line Frobenius inside the prescribed sign coset is still made by the stabilizer argument there. This uses only the original ray-class selection.

If a specified auxiliary additive character over the ordering field transforms by $-1$ under ordering conjugation, it vanishes at this negative-ordering output provided it is unramified there. Indeed its evaluation on the square of base Frobenius is its own negative by conjugating with that Frobenius. For additive characters descending from the base the analogous assertion would require a separate reciprocity condition. The two sign adjustments alone do not address that requirement.
