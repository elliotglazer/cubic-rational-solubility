# Independent internal inversion and cyclotomic character

Working lemma, 21 December 2026. See prym-monomial.md §§1,3–4 for lattices, local hypotheses and notation. This note treats the two monomial cases with **independent** $\chi,\delta$ and the full Sylow group $V\rtimes\langle p\rangle$. It concerns first-isogeny Selmer groups only.

## Statement and evaluation conventions

Assume all three rotation coordinates occur independently, together with cyclic permutation $p$, simultaneous internal negative conjugation $\delta$, and either no odd permutation or an independent signed transposition $\nu=-(12)$, with sign $\rho$. The companion discriminant $\epsilon$ and the cyclotomic $\chi$ are independent of each other and of this action. The translation marking $\theta=(c,b)$ is full on $F=\epsilon i\oplus\epsilon\chi\mathcal R$ over the linear field, $c$ is the companion class, and $\gamma$ is the $h$ projection of $b$. Assume the geometric hypotheses of prym-monomial.md §2 except its zero-defect assumption and its identification $\chi=\delta$. In particular all new good places can be chosen with zero marked translations, the ordinary lower local condition, and the required local points for the slice. A stronger simultaneous prescription on other auxiliary data needs a separate independence check.

We obtain a common twist with companion groups $A=\langle c\rangle$, $B=0$ and

* $\operatorname{Sel}_{\mathcal L'}=0$ if $\rho$ is independent,
* $\operatorname{Sel}_{\mathcal L'}$ spanned by the symmetric inflated class if $\rho=1$ and the old exclusions below hold.

Here $\mathcal L'$ is the lower condition on $F'=F\chi$. The calculation does not need control of the sizes of the old local defects, only their finiteness. It does not imply the surface theorem by itself.

Write $\omega=\epsilon\chi$. Use the full flag on $F'$ in the order $i,z,e_b,e_m,e_t,h$ if $\rho$ is independent, and $z,i,e_b,e_m,e_t,h$ if $\rho=1$. In either order the signs are
$$
 i:\omega,\qquad z,h:\epsilon\rho,\qquad
 e_b,e_t:\epsilon\rho\delta,\qquad e_m:\epsilon\delta.
$$
At a given grade take the preimage of $\mathcal L'$ on the flag submodule ending in that grade and then the image on its one-dimensional quotient. The local conditions on each scalar are unramified at unused good places. Indeed the modules there are unramified and unramified cohomology is right exact. Because the central $\epsilon$ involution acts negatively, there are no global degree-zero invariants on any subquotient. The sum of the six scalar Selmer dimensions therefore bounds the full dimension from above. We may enlarge individual scalar conditions when taking this bound.

For a scalar group write $\kappa$ for its dimension minus its dual Selmer dimension, and $u$ for the initial $\kappa$ of $A$. At a new prime, changing a scalar condition changes $\kappa$ by the difference of its local dimensions. We use three elementary rules.

1. Replacing unramified by zero drops a Selmer dimension by one when a nonzero old evaluation is detected.
2. Enlarging zero to full, in a one-dimensional ramified-only local group, gives no new global class when a nonzero old dual evaluation is detected.
3. When both local lines in a two-dimensional group are replaced by transverse ones, $\kappa$ is unchanged. In particular the split moves do not change $u$.

These follow from scalar Poitou–Tate duality. At inert $\chi$ and $\epsilon=-1$ the companion $A$ condition enlarges from zero to full and $B$ becomes strict (zero). At inert $\chi$ and $\epsilon=+1$ these changes are reversed. Given the assumptions, every new prime preserves $c$.

Scalar evaluations of a character with value $+1$ at the chosen Frobenius are arbitrary linear functionals modulo the two possible marked lines: $c$ on sign $\epsilon$, $\gamma$ on sign $\epsilon\chi\rho$. Indeed, as in prym-monomial.md §3, the linear cohomology vanishes by the companion involution, and the only scalar quotients of the translation field are the two displayed lines. Distinct signs can be tested independently. Three prescribed nonzero evaluations of a fixed sign are possible since three proper linear hyperplanes do not cover a finite vector space over $\mathbf F_3$. The same holds on imposing nonvanishing of subspace evaluations with total excluded proportion less than one.

Each twist is chosen to be a cube at the protected places and all earlier primes. If $\rho=1$ and the prescribed $p$ action does not allow a single principal ray-class move, accompany that prime by a second prime with inverse $p$ action, $\chi=+1,\epsilon=-1,\delta=+1$ and zero marked translations. All six scalar modules and the companion are acyclic there. This works because the sole possible abelian exponent-three quotient of the linear and affine data is $p$, with none when $\rho$ is independent. The old scalar evaluations all have negative companion sign on the independent companion involution and do not restrict this ray prescription. More explicitly one may work modulo cubes in the ray class group, choosing the combined ideal trivial there. A generator after removing a cubed fractional ideal has the prescribed old local cubes if the ray exponents are large enough. At primes that occur in that cubed ideal the twist is unramified and the ordinary good local conditions persist.

## Independent signed transposition

First use a fixed number $d$ of split primes $\chi=\epsilon=+1$ with pure line action $p$. The new pure $i$ condition is zero: a scalar inertia residue lifts by $\lambda\ell$, with $\ell=\lambda_d^{-1}(1,-1,0)$, and its discrepancy after division by $\lambda$ projects nontrivially on the $h$ coinvariant through $(p-1)\ell$. There is no ordinary unramified intersection. Thus each prime drops $\kappa_i$ by one. Take $d$ sufficient that the resulting $\kappa_i+u-1\le-2$.

Next take $n$ primes apiece of the first two types below and finally $2n+u-1$ of the third, for $n$ sufficiently large relative to the preceding fixed data. All primes are inert in $\chi$. In the table “strict” and “full” are the new scalar local conditions.

| type | $\epsilon$ | line action | strict | full |
|---|---:|---|---|---|
| $N_1$ | $-$ | $\nu$ | $i,z,h,e_b,e_t$ | $e_m$ |
| $N_2$ | $-$ | $\delta\nu$ | $i,z,h,e_m$ | $e_b,e_t$ |
| $P$ | $+$ | identity | $z,h,e_b,e_m,e_t$ | $i$ |

All these actions are semisimple. On each positive sign the ramified space is zero and the old unramified line is excluded. On negative signs the ordinary inertia space is full. This remains true for the flag conditions since an eigenbasis adapted to the flag lifts by averaging.

At $N_1,N_2$ kill the common scalar group of sign $\omega$ with unrestricted conditions at the protected and first $d$ places and zero at the successive new primes. This kills $i$ and $B$. Kill the analogous $\epsilon\rho$ group simultaneously, thus removing $z,h$. Neither sign has a marked line. After these moves the common scalar upper group for $e_b,e_t$ has dimension at most $n+O(1)$, since only $N_2$ allowed ramification. The analogous bound for $e_m$ holds with $N_1$. The constants use the fixed initial set with unrestricted local conditions.

At each $P$ make a nonzero evaluation of $A$ outside $\langle c\rangle$ and of the dual group for $i$ outside that same line. These are possible: $\dim A=2n+u$ before $P$ and drops by exactly one each time, while the dual dimension for $i$ stays at least two by the initial prepayment and the Euler count. Thus $B=i=0$ persist. Require also nonzero evaluations on each nonzero common permutation upper group until both are zero. Their signs are mutually distinct and different from $\epsilon$ and neither has a marked line. The number of $P$ primes suffices. This proves the first assertion.

## No signed transposition

In this case $\rho=1$ and $\gamma$ has sign $\omega$. The function $i\,h$ on the branch labels transforms with sign $\chi$, and its translation difference modulo constants gives a lower coboundary with $z$ coordinate a nonzero multiple of $c$ and $i$ coordinate a nonzero multiple of $\gamma$. Denote the resulting global class by $s$. The factors in these two coordinates depend only on the normalization of the pairing. It belongs to $\operatorname{Sel}_{\mathcal L'}$ at every twist. The scalar grade $i$, now **after** $z$, therefore always contains $\gamma$.

Assume the old $z$ and $h$ scalar conditions each exclude $c$ and the old companion $B$ condition excludes $\gamma$. These exclusions hold with a split $\chi=\epsilon=+1$ mixing place of order nine as in prym-affine.md. Indeed $c$ has nonzero inertia while $\gamma$ is nonzero unramified there: for a rotation times $p$ with nonzero rotation sum the root coinvariant is generated by $h$, and the $i$ inertia discrepancy has nonzero $h$ projection. The root invariant is generated by $z$, so there is no $h$ inertia. The lower excess allows only unramified root classes. The pure $z$ residue lifted by $\lambda_d e_j$ contributes the nonzero scalar discrepancy of $(p-1)e_j$ in the augmentation plane modulo constants. The rotation terms in that lift contribute no scalar, since they are in $3R$. Thus pure $zc$ is excluded. The companion ordinary Kummer line is ramified and excludes the nonzero unramified class $\gamma$.

Use the following moves in order, with $m$ large. Write $U$ for unchanged unramified, $0$ for strict and $*$ for full. For $U$ on an inactive sign the line is zero. The permutation column is a simultaneous upper bound over the three grades. The line action $r_w$ denotes rotation by $w=(1,-1,0)$.

| type | number | $\chi$ | $\epsilon$ | line action | $z$ | $i$ | $e$ | $h$ |
|---|---:|---:|---:|---|---|---|---|---|
| $R$ | $3m$ | $+$ | $+$ | $r_w$ | $*$ | $0$ | $*$ | $0$ |
| $N$ | $2m$ | $-$ | $-$ | $\delta$ | $*$ | $0$ | $0$ | $*$ |
| $N_0$ | $4m$ | $-$ | $-$ | $\delta p$ | $U$ | $U$ | $U$ | $*$ |
| $P_0$ | $2m+u-1$ | $-$ | $+$ | $p$ | $0$ | $U$ | $U$ | $U$ |
| $P$ | $4m$ | $-$ | $+$ | identity | $0$ | $*$ | $0$ | $0$ |

The semisimple rows $N,P$ follow as before. For the other rows use the lattice discrepancy calculation of prym-monomial.md §4.

* At $R$, the unramified image of $z$ in $F'$ vanishes while the residue $z$ has a fixed lift $\lambda_d e_3$. The discrepancy of $i$ has permutation part proportional to $(1,1,0)$, nonzero modulo $w$, so the flag through $i$ allows no $i$ residue. Nor can an unramified $i$ occur, since the $z$ residue admits a fixed lift. There is no invariant residue with nonzero $h$. No discrepancy projects to $h$: the $i$ discrepancy has only permutation and $z$ parts, and for an invariant permutation vector its root-lattice difference lies in $3\Lambda$, giving only a scalar after division. Any CM Frobenius term is proportional to the residue itself.
* At $N_0$, the allowed residues are $z,h$ since the permutation block has positive sign. The lift of $h$ is exact. The $z$ discrepancy has nonzero scalar $i$ component from $(p-1)e_j$ as above. Thus $z$ by itself has zero local condition, while after admitting $z$ one obtains the full unramified $i$ line. There is no permutation inertia.
* At $P_0$ the only allowed residue is $i$ and it contributes a nonzero $h$ discrepancy via $(p-1)\ell$. Thus $z$ is strict, $i$ is zero (unchanged), the permutation grades are at most unramified, and the $h$ condition is exactly unramified.

In these computations the scalar CM term at an inert place vanishes in coinvariants. The use of flag preimages does not add residues: all these coefficient modules are unramified there, so inclusions of spaces are injective on inertia values.

After $R$ the scalar $i$ group has bounded dimension since only strict conditions have been added. The same need not hold for $B$, but it is at most $3m+O(1)$ by allowing full conditions at $R$. The $h$ dual group has the same upper bound. At $N$ detect a nonzero old evaluation in each of

1. $B$ when nonzero,
2. $i$ modulo $\gamma$ when nonzero,
3. the $h$ dual modulo $\gamma$ when nonzero.

At $N_0$ continue the first and third tests. These are at most three tests of the single sign $\omega$ and the old exclusions suffice. At the end $B=0$, $i$ is exactly $\langle\gamma\rangle$ and the $h$ dual has dimension at most one. Hence $\dim A=6m+u$. By the Euler changes $-3m+2m+4m$ on $h$, its dimension is at most $3m+O(1)$. The $z$ group is at most $5m+O(1)$ by counting its available residues.

At all $P_0,P$ detect $A$ outside $\langle c\rangle$ to ensure its dimension drops by one and $B$ stays zero. At $P_0$ also detect $z$ whenever nonzero. The $z$ and $h$ dimensions just before $P$ are consequently at most $3m+O(1)$ each. The common permutation upper group with unrestricted old and $R$ conditions and unramified upper bounds elsewhere has dimension at most $3m+O(1)$ also.

At the final $P$ moves require a nonzero evaluation of the dual of $i$ outside $\langle c\rangle$ in addition to the $A$ test. The final Euler change of $i$ is $-3m-2m+4m=-m$, so the dual has dimension greater than one throughout. These tests keep $i$ equal to $\langle\gamma\rangle$. Kill the permutation upper group by a simultaneous detection at every step where it is nonzero, using its independent $\epsilon\delta$ sign.

The only potential competition is for the $\epsilon$ tests on $z$ and $h$. Both exclude $c$ by the fixed old conditions. While either has dimension at least two, require its nonzero detection, doing so for both if necessary. The two mandatory hyperplanes for $A$ and the $i$ dual exclude a proportion at most $2/3$ and the additional forbidden subspaces together a proportion at most $2/9$. Once both dimensions are at most one, remove the remaining lines one at a time using at most three hyperplanes in all. The number $4m$ of final steps exceeds the required $3m+O(1)$. All groups except the single $i$ line are now zero, and the forced lower class $s$ attains the flag bound.

This argument leaves the ordinary subgroup of the lower line unspecified. It does not cover the case where $\delta$ is absent or coupled to a different sign.
