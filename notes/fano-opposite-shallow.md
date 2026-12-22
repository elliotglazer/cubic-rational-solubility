# Shallow repeated pair with opposite signs, a three-isogeny reduction

Use fano-opposite-terminal.md §1. This argument replaces the simultaneous first Selmer conditions on the whole fivefold by scalar Selmer conditions in the case of both gluing lengths one. It is conditional on achieving these scalar conditions.

## 1. Isogenies

Write \(C\) for the two-dimensional majority subvariety, \(W=C^\perp\) for its mixed complement, \(R=W^\vee=J/C\), and \(f:W\to R\) for the induced polarization. The quotient of \(J\) by \(W\) is \(C^\vee\); write \(\pi:J\to C^\vee\). Assume the common three-primary polarization kernel is
\[
                    D=C[\lambda]=\ker f[3^\infty],
\]
as in the two length-one case. All maps in what follows are understood up to factors prime to three, or on their localized Tate lattices. To implement this literally one may multiply the indicated rational maps by integers prime to three. This does not affect any primary isogeny Selmer groups or the argument on three-primary Tate--Shafarevich groups. The primary polarization kernel \(D\) is the pointwise fixed plane on the positive line action, with signs \(+,-\) on a negative involution.

The isogeny \(g:R\to W^\chi\) defined by \(gf=\lambda_W\) satisfies \(f^\chi g=\lambda_R\). Its kernel is the one-dimensional quotient \(W[\lambda]/D=e\) of character \(\chi\), since \(W[\lambda]=D^\perp\subset M\). Up to the usual dual signs we have \(f^\vee=f,\ g^\vee=-g^\chi\). Indeed \(f\) is the polarization of the complement, and \(\lambda\) is anti-adjoint. Alternatively one can take all these equalities at the rational Tate level and use Tate's identification of morphisms. The kernel modules satisfy
\[
 W[\lambda]=D+e,\qquad R[\lambda]=M/D=e+D^* .
\]
Here the plus signs describe filtrations. For \(H_3\), the invariant subspace on \(G_K\) in the first module is \(D\), in the second it is \(e\). For the torsion counts suppose there is a reference prime of good reduction for the initial data, split for the signs and residual line data, where the chosen scalar twist has nontrivial inertia. Then over \(K\) all rational three-primary torsion in each lattice is killed by \(\lambda\): inertia acts by a primitive cube root.

## 2. Criterion

Write \(s_h^+,s_h^-\) for the two first Selmer dimensions for \(h,h^\chi\). In addition to global realization of both projected elliptic classes as in fano-opposite-terminal.md §1, assume
\[
          s_f^+=0,\qquad s_f^-=1,\qquad s_g^+=2,\qquad s_g^-=1 .
\]
Assume finiteness of the primary Tate--Shafarevich groups. Then the marked class of \(J\) is Kummer provided its primary row against the pure directions below vanishes.

Indeed the contributions to these four dimensions from torsion points are \(0,1,1,1\), respectively. The groups of rational three-primary torsion on \(W,W^\chi\) both have dimension one, and those on \(R,R^\chi\) have dimensions zero and one. The maps \(f,f^\chi,g,g^\chi\) kill these torsion groups by the described kernels. The total contribution from indices on free lattices equals \(\operatorname{rank} W(k)\), since the four successive isogenies starting at \(W\) compose to \(-3\).

The sum of dimensions of the four remaining Tate--Shafarevich kernels is even. For either sign the image of \(f\) on the finite primary groups carries a perfect alternating pairing by pairing one image with a preimage of the other via Cassels--Tate. Well-definedness and perfection follow from self-adjointness of the map under duality. Skew-symmetry implies alternation at three. Therefore the parity of the kernel dimension for \(f\) is the parity of the valuation of the order of the primary group of \(W\), and likewise in the other sign. For \(g,g^\chi\), the images have the same order by adjointness. The sum of their kernel dimensions therefore has parity given by the valuations of the orders for \(R,R^\chi\) together. These orders agree with the corresponding ones for \(W,W^\chi\) by duality. This proves evenness. Consequently the rank is exactly one and all four primary kernels are zero. Their composite being \(-3\) gives \(\Sha(W)[3^\infty]=0\).

The same holds on the other sign and for \(R\), either by the remaining composites or duality.

It is essential that these vanishings do not conclude the argument by themselves. The map
\[
 q:J\longrightarrow C^\vee\times R
\]
given by the two projections has primary kernel \(D\). Thus \(\Sha(J)[3^\infty]\) is killed by \(\lambda\). Its full Cassels--Tate pairing is the primary one on the residual Selmer space modulo the Kummers. The remaining task is precisely to annihilate the marked row of this pairing on the pure directions.

At every place write \(K_v,L_v\) for the local Kummer conditions in \(H^1(k_v,D)\) of the polarizations \(C\to C^\vee,\ W\to R\), respectively. Then \(K_v\) is the direct sum of the two elliptic conditions by the kernel hypothesis. The kernel of \(H^1(k_v,D)\to H^1(k_v,J)\) is \(K_v+L_v\), since \(C^\vee\times R\) is the target of \(q\), and the two connecting maps are the two polarization maps through the inclusions. The common identification of the kernels may introduce a sign which does not affect their sum. By the global version of this argument, every class in \(\Sha(J)[3^\infty]\) is represented by a pure direction in
\[
                 \mathcal T=\operatorname{Sel}_{K+L}(D).
\]
In using this notation replace the exact finite kernels by their primary parts via the primary decomposition. Mapping to \(M=J[\lambda]\) gives actual residual Selmer representatives. It suffices that the primary Cassels--Tate row of the mark vanishes on all of \(\mathcal T\).

## 3. The scalar conditions at new primes

The two polarizations are self-dual, with inverse alternating pairings on \(D\) under the gluing. Thus \(K_v,L_v\) are maximal isotropic for the same split symmetric Tate form, and \((K_v+L_v)^\perp=K_v\cap L_v\). The same assertions hold on the other sign. At a fresh prime of good reduction with line Frobenius \(1\) or the given negative involution, twisting by a scalar of valuation one makes \(K_v=L_v\) on each grade. Indeed local primary torsion consists of the first kernel, as above. The projection \(J[\lambda]\to C^\vee[\lambda]\) is surjective with kernel \(D^\perp\), since the quotient by \(W\) has connected kernel. Taking invariants on these finite modules is exact at these places, since the unramified image has order at most two. Thus \(J(k_v)\to C^\vee(k_v)\) is surjective on the primary groups. By the exact sequence of \(q\), every boundary from \(C^\vee(k_v)\) belongs to \(L_v\). Equality follows by maximal isotropy.

There is also a useful expression for the scalar local condition of \(g\). The rational \(\lambda\)-torsion line on \(R^\chi\) is generated by \(e\). Its \(\lambda\)-Kummer in \(H^1(k,R[\lambda])\) projects to a nonzero scalar multiple of \(Jr\) in \(H^1(k,D^*)\). To see this, use the signed lattice of \(W\), say \(B\), with dual \(B^\#\) the signed lattice of \(R\). We have \(\lambda B^\#\subset B\), and \(B/\lambda B=D+e\). For a lift \(\widehat e\in B\), the projected cocycle comes from
\((\rho(\sigma)-1)\widehat e/\lambda\bmod B\) on the positive group. Its value is the image of \(r(\sigma)\) under the map \(D\to B^\#/B\) given by division by \(\lambda\). In dual coordinates this map is a nonzero alternating matrix, from the restriction of the Hermitian form divided by \(\lambda\) on the two radical directions. Its rank is two by both lengths being one. Hence it is proportional to \(J\). Equality of classes descends from the positive subgroup by restriction and corestriction.

Subtracting this scaled Kummer from the image of \(\eta\) produces a class from \(H^1(k,e)\), denoted \(\theta\) modulo \(\langle b\rangle\). It is Selmer for \(g\), by the bottom-layer inclusion and exactness. Indeed the connecting ambiguity is \(b\), generated by the first coordinate of \(r\) on lifting the invariant line of \(D^*\). The other grade similarly contains \(a\) as the connecting ambiguity. On changing the common cubic twist by a character \(\xi\), the class \(\theta\) changes by a fixed nonzero scalar times \(\xi\) modulo \(\langle b\rangle\), since the Kummer cocycle of the rational \(e\) changes by that amount. Normalize this scalar to one and use the same coefficient convention for the elliptic torsion Kummer \(\tau\). Thus
\[
                            \delta=\theta-\tau
\]
can be taken independent of the twist. At a new split place with \(r=0\) and scalar inertia, \(\theta\) spans the local condition for \(g\) on its odd coefficient since it has nonzero inertia. The additive condition is its annihilator by duality. At a new inert place, \(g\) has the full one-dimensional odd condition and zero additive condition for the same reason. Consequently all fresh scalar local conditions agree across the elliptic, polarization and \(g\) systems if the split primes also kill \(\delta\). The last split prime need not kill \(\delta\) if the elimination in fano-grassmann.md is used instead.

## 4. Controlling the whole pure row

Use the two primes of fano-opposite-terminal.md §1 and the notation of fano-grassmann.md. Assume the desired dimensions in §2 hold after this change, and the ordinary old and new elliptic dimensions are \(2,2\) and \(1,2\). Require that the pre-terminal common Selmer space \(\operatorname{Sel}_{K\cap L}(D)\) have dimension one. (The post-terminal one is zero by \(s_f^+=0\).)

Set \(t=\sum_v\dim L_v/(L_v\cap K_v)\). It is the same before and after the terminal pair, by §3. By Poitou--Tate for the self-dual \(D\), the space \(\mathcal T\) of pure directions has dimensions \(t+1,t\) before and after, respectively. On the old pure space the evaluation rank of the two new primes together is exactly two. In the additive coordinate the evaluations are opposite by the norm product, and one is nonzero on \(\gamma\). In the odd coordinate only the split evaluation matters and it is nonzero on \(\tau\). Thus a fixed old space of dimension \(t-1\) survives, represented by cocycles unramified and locally trivial at both new places. Call it \(\mathcal T_0\). The remaining direction is the new elliptic torsion Kummer on the odd coordinate, a pure rational Kummer. All evaluations of \(\mathcal T\) can be fixed in advance by choosing the indicated Frobenius lifts through the scalar fields, before the final modifications by commutators.

There are two parts to the row on \(\mathcal T_0\).

### The purely additive directions

For \(y=(y_+,0)\in\mathcal T_0\) the row vanishes if the local input for the norm construction is chosen as follows. Choose local points realizing \(\eta\) on \(J^\chi\) at the old places, and their \(\lambda\)-divisions giving the fixed **cocycle** \(\eta\). Project to the elliptic curve of fano-two-primes-elliptic §2 by the map dual to the first coordinate inclusion, normalizing signs to project \(\eta\) to \(a\). Denote the resulting local elliptic points by \(P_v\) and the specified divisions by \(Q_v\). Choose also one more division of each \(Q_v\), obtained from a division upstairs. The finite old set here includes all earlier auxiliary and reference places. Slightly perturb the points by sufficiently divisible multiples if required to avoid the exceptional values of the division formulas; the points upstairs move as well because the quotient map to the elliptic curve is surjective on tangent spaces.

Use the ordered roots \(w_{v,j}=2t/x(Q_v+jT_0)\) in the norm theorem. The resulting \(w_j\) has ordered conjugates and gives a uniquely signed \(Q\) recovering the same order on its three translates, with \(\lambda Q=P\). Indeed the two choices of sign for a point with the first \(x\)-coordinate transpose the other two, which are distinct. The addition formula or this uniqueness shows that the Galois permutation of the roots gives precisely \(a\) for the Kummer cocycle, not only its span. At each old place take the comparison of twists using the cube root near one for \(t'/t\). By approximation and the étaleness of division, the local \(\lambda^2\)-Kummer cocycles projected from lifts of \(\eta\) can be taken to equal the restrictions of a global length-two Kummer lift of \(a\), up to coboundaries from the bottom kernel. More explicitly the selected \(Q\) is arbitrarily close to the prescribed \(Q_v\) under this comparison. A further division can be chosen arbitrarily close to that of \(Q_v\), so its finite second cocycle agrees. A different global choice of the further division differs by a bottom-kernel element, which has precisely the allowed effect. At an inert old place, express this comparison using the changed local scalar frame; any local change of frame has trivial reduction on the first kernel.

To see the consequence for the primary pairing, take a global cochain lifting the cocycle \(\eta\) through two layers and projecting to this global cocycle on the elliptic curve. Such a cochain exists by surjectivity on the bottom kernel. Its differential projects to zero, so its cup with \(y\) vanishes already on cochains. In the relative cup formula only the differences from local Kummer lifts remain. Their projected classes are zero at the old places by the chosen order of divisions, and pair trivially at the two new places because \(y\) is locally zero there. Elsewhere all projected data can be taken unramified, giving zero invariant. This proves the assertion. The same holds whenever the odd coordinate of \(y\) is a multiple of \(b\), after subtracting that pure rational Kummer.

### Variation of the other rows

For a general old representative \(y\in\mathcal T_0\) write \(p_\eta=(a,-b)\). Use a global primitive
\[
               d\Theta_y=a\cup y_+ - b\cup y_-
\]
with trivial coefficients. The pairing of the two old residual Selmer classes vanishes locally in degree two: at a split place the common Kummer condition is isotropic, and at a nonsplit place \(H^2(k_v,\mathbf F_3)=0\). The global vanishing follows by restriction to \(K\), the Brauer local-global theorem, and corestriction. Choose the primitives linearly; any extra ramification is included among the old places for local approximation.

For the comparison of primary rows use the same linear section of reduction of cochains on the old and new twists. At length two the action changes by \(\lambda\xi\) times the residual action. The differential of the lift changes in its bottom coordinate by \(\xi\cup\eta\); its cup with \(y\) has global primitive \(-\xi\cup\Theta_y\). At old places the compatible local change when \(\xi=dC\) is by \(-C\cup\eta\) on the bottom coordinate, and the total change is a coboundary by the cup rule. At unramified places outside the old set all terms have zero invariant. At a new place we may use the zero local lift of \(\eta\), since its cocycle vanishes literally on the chosen Frobenius and on inertia. This is achieved by taking the base representative of \(\eta\) vanishing on \(c\), possible by the order-two averaging. Thus up to a common sign the change on \(\mathcal T_0\) is given by the sum of the two evaluations of \(\Theta_y\), weighted by the nonzero residues of \(\xi\). This is the same cochain computation as fano-two-primes-elliptic §3.

Now multiply the negative Frobenius on the left by \([l,h]\), where \(l,h\) are positive elements in the kernel of \(a\), \(b(l)=1\), and \(h\) acts trivially on the lines. All line and scalar evaluations and the product Artin condition over \(k^{\ker a}\) are preserved. The change of the primitive value is, up to sign, \(y_-(h)\). This follows by restricting the differential above to the kernel of \(a\) in the positive group and using the commutator identity. All functionals on the space of odd readings modulo \(\langle b\rangle\) can be obtained this way. Indeed an odd character trivial on the positive kernel of the lines factors through their abelianization, whose odd part is exactly \(\langle b\rangle\). The calculation can be made in one finite quotient containing all chosen primitives. In choosing primes one obtains Frobenii up to conjugacy over \(k^{\ker a}\), and uses the associated choices of prolongations to impose the stated equalities.

By the purely additive part the unmodifiable directions already have zero row. Hence choose the commutator to annul the entire row. The new torsion direction pairs trivially, so §2 implies the mark is Kummer.

## 5. Remaining issue

The argument requires a finite linear algebra configuration, whose existence for all arithmetic inputs is not established here. In the notation of fano-grassmann.md one needs the pre-terminal subspace \(H\), a hyperplane \(H'\) in it containing \(a\), and the prescribed old local data. The elliptic intersections need dimensions \(2,2\) before and \(1,2\) after; the common positive intersection must have pre-terminal dimension one. On \(H'\oplus(H')^\perp\) the two polarization intersections need dimensions \(0,1\) and the scalar \(g\) intersections dimensions \(2,1\). The determinant constraint on the two-dimensional polarization and the old local indices are genuine additional restrictions. No conclusion for deeper gluing is made here.

