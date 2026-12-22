# C12. One split boundary preserving the mixed second Selmer and actual comparison

This note prepares the rank calculation of [rank.md](rank.md). Use the common compatible seed as in [oneprime.md](oneprime.md), with $\epsilon=+1$, either $\delta$, full rotations, and $c,\tau$ independent modulo the preseed characters. In particular the two actual elliptic points and one mixed second Selmer $N$ satisfy
$$
                        p(R_E,N)=\eta
$$
as cocycles. Use the signed representatives and (153) of that note. Start with the degree-nine nodal parameter of its §1, **without** its optional additional labelling. The elliptic points move with fixed first labels on this line. All applications of norm deformation below take place before the final choice of primes.

## 1. The labelled field

Write $B=D-\tau I$, with entries as in (78), and put
$$
     \mathcal L=\langle c,b,\psi,\gamma,U,V,G\rangle,\qquad
     F_0/K\text{ the elementary field of }\mathcal L .
$$
Here $U,V$ are scalar entries, and $G=B_{rt}$. Write $N_r,N_t$ for the two bottom coordinates of the seed mixed second cocycle, so $dN_j=-(D\cup X)_j$. The restriction of $N_t$ to $\Gamma_{F_0}$ is additive. Adjoin its field to $F_0$, obtaining $F$. Then $F/k$ is Galois and
$$
           \mathcal A(F/K)=\mathcal L,\qquad \tau\notin\mathcal L. \tag{155}
$$
Indeed the $t$-differential is $\gamma\cup c+G\cup\psi$, in either sign. The commutator of elements with $(\gamma,c)=(1,0),(0,1)$ and $\psi=0$ reads a nonzero value on $N_t$. Thus this restriction is nonzero and vanishes on no extension obtained just by additional additive characters over $K$. The kernel is stable under the positive group by the commutator law for this differential and under the involution by the signed choice. An additive character of the full positive group which factors through $F$ kills the entire kernel over $F_0$ by the commutator just exhibited. This proves the first equality. The last assertion follows from the two retained slopes with nonzero scalar inertia.

Each old geometric boundary root $\theta$ has $K(\theta)=K_c\subset F$. Assign to every such root the embeddings of $F$ extending that root. The entire label set is a regular $\operatorname{Gal}(F/k)$-set. Use [C10/splitcurve.md](../C10/splitcurve.md) §§6–7 with these labels, with symmetric blocks of size at least five. Choose an input-preserving map from the new parameter line. The resulting scalar polynomial, modulo cubes and normalized at zero, has just one orbit of simple roots, indexed with those labels and repeated within the symmetric blocks. Each root field $E_1$ contains its specified $F$, and $E_1/F$ has no proper intermediate field. The field of constants has been changed by a prime degree bigger than the prescribed finite data, with all prescribed finite places split. Here and below the transitive deformation uses the monodromy and Hilbert specialization argument of that reference with the split-copy open conditions in [fixed.md](fixed.md) §2. These are smooth pointed deformations with a single extraction of a closed point of prime degree at each step.

At this and the final norm deformation, specialize the **entire Galois closure cover** in the incidence argument of that §7, including the prescribed constant fields. This retains the full symmetric group on each block. The conclusion that its point field has no proper intermediate field uses maximality of a point stabilizer in the symmetric group. Indeed adjoining to the stabilizer any permutation moving the selected point gives a transitive group of order at least the block size times the order of the stabilizer, hence the whole symmetric group.

We use a separated auxiliary prime as in §7 of the reference, split in $F$, unramified in all old data. Index the roots of the first pullback by $i$, write them as $r_i$, and call the label of $i$ the element $g_i\in\operatorname{Gal}(F/k)$. Normalize by choosing a reference label over a fixed old root. At the separated prime there are clusters consisting of one root above each of the nine old values. Two roots in the same cluster differ to a common positive order congruent to one modulo three, and roots of different clusters have unit difference. To prescribe this at a distinguished split copy use an extra copy of the old smooth point in the moving argument of [fixed.md](fixed.md) §2. Vary its étale deformation parameter to any sufficiently large valuation congruent to one modulo three, compensating the Abel sum using a separate tuple with invertible differential. Keep this point fixed when separating the remaining zeros, using the spare disjoint tuples of that argument. The parameter valuation is an open local condition, and by the simple-root calculation in the norm deformation it is exactly the common order of differences in one cluster. Require also that the roots themselves be units. One may see any finite list of patterns of assignments of the $g_i$ to the nine members of a cluster by using enough primitive orbits in the degeneration. In particular keep a fixed label at one member and allow the label at another member to change through all possibilities, with the remaining labels of that cluster fixed. Comparisons for the fixed labelled member give two embeddings of $E_1$ into the same completion inducing the same embedding of $F$. The separate primitive orbits have become one transitive boundary by symmetric monodromy within each block. This is why it is possible to compare different completions of a single field here.

## 2. A global second cocycle

Use $\chi$ for the quadratic sign. The positive scalar character $\psi$ extends uniquely to the full signed group by zero on an involution. Set
$$
        \rho_i=\psi(g_i),\qquad \sigma_i=\chi(g_i),\qquad
        h(u)=\prod_i(1-u/r_i).
$$
Thus $\rho_{g i}=\rho_i+\psi(g)$. The change in the scalar digit is $\xi=\kappa[h(u)]$ with the same nonzero orientation $\kappa$ as in (11). Work over $K$. For each root choose a cube root $a_i$ of $1-u/r_i$, and write $u_i(g)$ for the additive logarithm in $\mu_3$ of $g a_{g^{-1}i}/a_i$. Thus
$$
        u_i(gh)=u_i(g)+u_{g^{-1}i}(h),\qquad
                           \xi=\kappa\sum_i u_i .
$$
These formulas apply on the generic line or at any specialization off the boundary. With $X=ce+\psi r$ unchanged, put
$$
             N'_t=N_t,\qquad
             N'_r=N_r+\xi\psi-\kappa\sum_i\rho_i u_i.              \tag{156}
$$
The middle term $\xi\psi$ is a pointwise product. The differential of the last sum including $\kappa$, before its minus sign, is $-\psi\cup\xi$. Thus (156) has the required new differential in both coordinates. Take actual elliptic second Kummers with the first divisions continued using multiplication by $z,\bar z$ as in [oneprime.md](oneprime.md) §5. Set the bottom $e$-coordinate of $N'$ by $p(R'_E,N')=\eta$. Its differential is correct as well. Indeed the total differential lies in the bottom, on which $p$ is the $Q$-contraction times $z_{\rm old}$, and only the $e$-term could remain. This proves the global cocycle assertion.

At protected old places specialize sufficiently close to zero. In a local frame using the near-one cube roots of all factors, (156) has unchanged bottom coordinates. To check compatibility with a global choice let $a_i$ differ from its near-one root by $\zeta^{j_i}$. Then $u_i(g)=j_{g^{-1}i}-j_i$ locally, and $\sum_i\rho_i u_i(g)=\psi(g)\sum_i j_i$. The $r$-coordinate thus changes by precisely the bottom shift $-\kappa(\sum_i j_i)X_r$ of the inverse scalar frame, as in the calculation of [C25/projected.md](../C25/projected.md) §2. The $t$-coordinate is unaffected. The elliptic root choices give the continued individual divisions in the near-one frame. For the $e$-coordinate one then uses $p$ and $Q\cdot X_{\rm total}=0$. The result is locally actual at every protected place. At any good place outside the protected set with all factors units, the Kummer permutation cocycles are unramified, as are the elliptic Kummers and the lower $p$-comparison. Ordinary good reduction proves the Selmer condition there.

## 3. Regularization and an independent scalar reading

For clarity, choose the reference root $i$ with identity label, and work over $E_1=k(r_i)\supset F$. On this group $\psi=0,\ B=0,\ X=0,\ N_t=0$. Define two ordinary additive characters over $E_1$:
$$
 \begin{split}
 d_i&=N_r+\rho_i\tau-\kappa\sum_{j\ne i}
                  (\rho_j-\rho_i)u_j\big|_{u=r_i},\\
 Z_i&=-\tau+\kappa\sum_{j\ne i}
                  (\sigma_j-1)u_j\big|_{u=r_i}.
 \end{split}                                                       \tag{157}
$$
Here an invariant weighted sum over possibly permuted factors means the Kummer of the product with the indicated weights. It is independent of branch choices. For a reference with nonidentity label, the sign coefficient in the second line is $\sigma_j/\sigma_i-1$. The first line is equivariant in the zero condition. For example for $g$ positive and $a\in\Gamma_F$,
$$
                 N_r(gag^{-1})=N_r(a)-\tau(a)\psi(g)
$$
by the differential law, so changing the reference changes $\rho_i\tau$ by the required compensating amount. Under the chosen sign involution both $N_r$ and $\tau$ change sign, and $\rho_i$ is unchanged. Thus the condition $d_i=0$ transports to all rooted fields.

The first character measures local liftability. At a good place reducing to $r_i$, the action over the chosen positive completion splits $F$, and (156) is
$$
          N'_r=-\rho_i(\tau+\xi)+d_i
$$
on the decomposition group, in the sense of the unramified reading of $d_i$. This follows by evaluating the unit factors at the root, which gives the same cube classes by Hensel. Thus splitting $d_i$ makes this coordinate a torsion Kummer in the common scalar graph. The bottom $t$-coordinate is zero. The bottom $e$-coordinate is a multiple of $\tau+\xi$ by the actual elliptic conditions and $p=\eta=0$ locally. This proves local Selmer membership when the scalar ramifies. If the specializing order is a multiple of three, all the coordinates are unramified and the good-reduction test applies. The second character $Z_i$ is the additional scalar reading for the trivial sign in (1) of [C26/oneprime.md](../C26/oneprime.md).

The two characters in (157) are linearly independent modulo all restrictions of additive characters over $F$. At the separated probe of §1 all constant data are unramified. The inertia of each of (157) at the fixed member of a cluster is the sum of the indicated weights over the other eight members, times the common orientation and the displayed sign. Changing just one other label from $g$ to $g'$ as allowed in §1 changes this pair of readings by
$$
               \kappa(-\psi(g')+\psi(g),\ \chi(g')-\chi(g)).
$$
Over a fixed old boundary point one can vary $\psi$ at fixed sign, because $\psi$ is independent of $b,c$. One can also change the sign, because the old root field has degree nine over $k$. These differences span the plane. A character descending from $F$ has the same inertia reading in both compared completions over the fixed completion of $F$, proving the assertion.

## 4. A final single orbit

Adjoin the cyclic cubic splitting $d_i$ over $E_1$, calling it $E_2$. Then $E_2$ still has no cyclic cubic subextension over $F$. Indeed such an $F$-character either already vanishes on $\Gamma_{E_1}$ or restricts there to a multiple of $d_i$, both excluded. Likewise $Z_i$ still does not descend from $F$ after restriction to $E_2$, by the independence just proved.

Apply the transitive norm deformation of [C10/splitcurve.md](../C10/splitcurve.md) §7 once more, with the three embeddings of $E_2/E_1$ as the labels over the reference root and their translates elsewhere. Keep the same input, finite controls, and full symmetric blocks of size at least five. Keep the preceding separated comparison locally split under the base extension. The arithmetic action on the labels is transitive. The new single root field $E$ contains $E_2$, and has no cyclic cubic subextension over $F$ by the same intermediate-field argument. Since any equality of additive characters over $E_2$ can only newly arise on a cyclic cubic subfield, $Z_i$ still does not descend from $F$ on $\Gamma_E$. In these statements after changing constants the preceding block monodromy is retained by disjointness, and the nondescending assertions of §3 hold over the new constants by the identical two-completion comparison. An additional quadratic extension of constants disjoint from the entire finite data and split at the comparison prime is likewise allowed.

The cocycle (156) may simply be pulled back. For detail, the weights $\rho,\sigma$ of each new root are those of its old image. Factoring $1-f(u)/r_i$ for the normalized map $f$ gives the product of the normalized new linear factors divided by one common denominator. The degree of the old scalar is divisible by three, the sum of the $\rho_i$ is zero modulo three and the sum of the $\sigma_i$ is zero. Thus the common denominator disappears in all these Kummer sums. In regularizing at a chosen root the other roots above the same old one have zero difference of weights, so (157) is precisely restricted, with no extra factor. The new $d$-reading vanishes by construction, while the new $Z$-reading has the stated independence.

Consequently the final family has, over one fixed $k$, an irreducible polynomial $h$ of degree divisible by three, constant coefficient one, one root field $E\supset F$ with **no cyclic cubic subextension over $F$**, and an additional character over $E$ independent of every restriction from $F$. All new scalar support lies over primes split in $F/k$, away from fixed bad primes. Every specialization sufficiently near zero at those bad primes retains the two actual elliptic points, the fixed upper labels and the compatible mixed second Selmer. The good-place assertion includes the chart at infinity by homogeneous scaling and the good integral models after the finite exclusions. Only integral inputs outside the protected set will be used below.

This preparation does not use the prime-value hypothesis. It will be used with the single norm polynomial of [rank.md](rank.md) to leave exactly one additional split prime after the simultaneous prescribed split scalar switches.
