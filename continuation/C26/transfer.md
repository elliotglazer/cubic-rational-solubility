# Paired auxiliary primes for a higher family

This note gives a conditional arithmetic step complementary to higher.md. Write $A=M\chi^n$ for the newest bottom layer and $D=A^\vee(1)=M\chi^{n+1}$ for its Tate dual. The lower modules and forms use the sign conventions of C10/primary.md. Let the higher generic lift there be $Y\in H^1(U,M_{n+1})$, and its reduction $x_n$. Put the successful base parameter at zero, the simple scalar zeros away from zero and infinity, and trivialize the scalar modulo cubes as
$$
          T(t)=T(0)\prod_i(1-t/\theta_i).
$$
The index $i$ ranges over geometric roots, grouped into orbits $I_j$. Let $E_j=k(\theta_{i_j})$ for a representative in each orbit. Suppose all these fields contain the full order-108 field $L$, and at least one has no additive subextension over $L$, as in clean.md. The geometric form $\langle\ ,\ \rangle$ is symmetric, and we also use it to identify each sign twist of $M$ with its ordinary contragredient.

## 1. Ray tests

At a root the regularized class of $Y$ in higher.md §2 gives $d_i\in H^1(k(\theta_i),A)$. This is a vector of ordinary additive characters since the field contains $L$. Fix a tuple of coefficients $\ell_{i_j}\in A$, extended to all the other roots by the action on $A$. It defines the angular class
$$
       Z_\ell(t)=\sum_i \ell_i [1-t/\theta_i]\quad\text{in }H^1(U,D).
$$
All sums mean corestriction by orbit. The residues add to zero by the vanishing of the group norm on $M$, as in clean.md. The scalar bracket uses the common Kummer character convention in which the twisted λ-adic action starts with $1+\lambda[T]$.

On $\Gamma_L$, let $B$ denote the first digit beyond the identity of the lattice at the base scalar, with the sign convention just specified. It is additive on $\Gamma_L$ and self-adjoint by unitarity through length two. Define a regularized angular class on the root field by
$$
          r_{\ell,a}=\left.(Z_\ell(t)-
          (B+[T(t)/T(0)]\operatorname{id})\ell_a)\right|_{t=\theta_a}.
                                                              \tag{1}
$$
Both terms here are interpreted over the root field. The singular term cancels. The definition is additive and is equivariant for the action on $D$. It is unchanged under parameter pullback preserving the base if the label coefficients are pulled back. It is also the regularization of the angular class after subtracting the first Kummer of the first-kernel point $\ell_a$ over the root field.

The remaining linear test is the following: suppose
$$
      r_{\ell,a}=\nu|_{\Gamma_{k(\theta_a)}}
                      \quad\text{for every }a                 \tag{2}
$$
for a single vector of additive characters $\nu$ of $\Gamma_L$. No equivariance need be assumed in (2); uniqueness from the clean orbit forces the natural equivariance. There are only finitely many possible $\ell$. If every test (2) is zero, the construction below gives a length-$n+1$ Selmer specialization. More generally only the ray invariant against these tests must be checked separately.

## 2. Making the local errors occur at simple scalar roots

Use higher.md §4 to choose a global class $y_0\in H^1(k,A)$ such that $Y(0)+\lambda^n y_0$ is locally Kummer everywhere except at an additional finite set $P$ of good split-line primes. At each such prime the base $Y(0)$ itself is unramified. Enlarge the finite protected set $S$ to contain all these places, all ramification, bad reduction and nonintegral parameter data. Include also enough primes for the S-integer class-group condition over $L$ in paper/affineswitch.tex. At zero the chosen local lifted classes remain Kummer outside this set.

Write $H=H^1(\Gamma_{L,S},\mathbf F_3)$. Use scalar sources in the sense of affineswitch:sources over $L$, with the translated local column conventions of that lemma. A new prime $q$ split completely in $L$ has a column $h_q$ in the direct sum of local scalar characters over the old set and a residue vector $m_q\in A$. Its transfer to $H^1(k,A)$ has inertia vector $m_q$ at $q$. A column supported at a distinguished place of $L$ above one split place $v$ contributes exactly its prescribed scalar character times $m_q$ at $v$, by restriction of the transfer and the chosen frame.

All the new primes will have a rational simple boundary root $\theta_a$. The column requires an evaluation on $H$, namely $z\mapsto\omega(h_q,z)$. Every such evaluation can be obtained by a Frobenius reference $\delta_q\in\Gamma_{E_j}$ for the clean orbit since the restrictions of $H$ are independent there. In specifying Frobenius keep also its value on the boundary permutation, the regularized classes, the old action and $y_0$. Thus at the prime there is a rational boundary root corresponding to the fixed label. For the first set of transfers take columns at the individual split places in $P$, with residue vectors chosen to subtract exactly $y_0$ at each such place. One may use two identical copies of each column and residue vector, rescaling the vector by $1/2$. At all these original places specialize at zero. Additional pairs of new primes with zero columns and any desired residues may be included; take their vectors to span $A$.

At every new prime prescribe a parameter sufficiently close to the indicated root, with $1-t/\theta_a$ of valuation one and any fixed unit class. Write $t_q^*=[T(t)/T(0)](F_q)$ for the unramified digit, using the Frobenius lift paired with the tame generator. The global correction is $y=y_0+\sum B_q(m_q)$, where $B_q$ denotes the transfer source. The local Kummer requirement on $Y+\lambda^n y$ is precisely
$$
            d_a(F_q)+y(F_q)=\big(B(F_q)+t_q^*\big)m_q .         \tag{3}
$$
Indeed at a good simple boundary, after the coboundary normalization of higher.md, the specialization of $Y$ is $\lambda^n$ times the unramified character with reading $d_a(F_q)$. This follows by spreading the unramified regularization over the local integral neighborhood, exactly as in C10/primary.md §8. By the bottom exactness of the Kummer conditions, the remaining test is the first Kummer condition for the bottom class. At a scalar of order one with split line field, the rational three-power torsion is the first kernel, since inertia acts by a primitive scalar and the old variety is good. The Kummer graph is consequently the graph of the right side of (3), by applying the first derivative of the action to the first-kernel torsion point. A change of the auxiliary Frobenius lift changes the two sides identically.

## 3. Solving all the equations (3) simultaneously

Here are details of the use of the paired-prime argument of paper/affineswitch.tex. They also cover nonorthogonal old columns. All scalar sources needed below lie over $L$, not over a general splitting field. Prescribe reference Frobenius elements on any desired finite data unramified away from $S$, and avoid those data's bad places. Chebotarev can prescribe the cross readings against every earlier scalar source, because its private inertia valuations and all their translates are independent of those fixed data. The reverse cross entries are then fixed by reciprocity. If columns are not mutually orthogonal the signed transposition relation has an extra fixed additive term given by the old cup sum. This follows by using the same sum as in affineswitch:exchange without dropping the old terms. In particular differences of two choices are always signed self-adjoint. The fixed terms depend only on the two column types and are the same for duplicate copies.

Use two copies of each index, and require that sources with the same type have the same self reading modulo the scalar identity. Their within-pair cross entries and all inter-pair blocks can be prescribed after the self readings are known, by the finite-candidate argument of affineswitch:duplicate: prescribe the cross entries of a large candidate array to contain every required finite pattern on subsets of positive fixed density, then use the most frequent self reading within each type. The argument applies unchanged to a fixed affine translate of the signed exchange law. We may pick actual representatives of the self readings by choosing Frobenius lifts and adjusting the unit classes at the corresponding parameter inputs. On the pair-constant space the representable matrices therefore consist of one fixed matrix plus every signed self-adjoint matrix over the regular group ring. To check the diagonal, for equal-type copies write $*$ for the signed exchange involution. A self reading $U$ and a within-pair entry $C$ have the same fixed defect $U-U^*=C-C^*$, since the old terms agree even on coincident types. The reverse entry is then $C$ as well. Thus each within-pair increment can be any element fixed by $*$, which gives arbitrary diagonal increments on the constant space. Identical off-diagonal blocks on the two copies give arbitrary off-diagonal increments since two is a unit.

For completeness, if $m=(m_i)$ lists the residue vectors of the pairs and these span $A$, the map $C\mapsto C_A m$ for signed self-adjoint regular matrices is onto. A vector of annihilating linear forms $f_i$ would satisfy
$$
              f_i(g m_j)+\chi(g) f_j(g^{-1}m_i)=0
                \qquad(i,j,\ g\in G).
$$
The diagonal case follows by using the sum of a group-ring element and its signed transpose. Taking $g=1$ shows that $m_i\mapsto f_i$ is a well-defined skew linear map, since a relation on the $m_i$ forces the same relation on the $f_i$ by evaluation on a spanning set. The other equations give a $G$-map $A\to A^\vee(1)$. This map is zero by notes/h3-twosigns §1. Thus the annihilator is zero. All targets in (3) are the same on each pair by the fixed reference data and choice of units. We can solve them all simultaneously.

## 4. Changes of the ray condition

In the one-prime-per-orbit specialization, take the local interpolation roots close to zero at every old place, and close to the indicated boundary point as above at the new transfer primes. Include all additional protected places needed after constructing the transfers, using the ordinary input zero. Prescribe all the polynomial roots locally split and use the same large odd degree $N\not\equiv0\pmod3$. A new Eisenstein prime may instead use the standard prescription with reductions at zero.

On each orbit the character to kill by interpolation is the regularized $d_i+y|_{k(\theta_i)}$, now a vector of additive characters since $E_j$ contains $L$. Compare interpolation evaluation to that of the polynomial $t^N$, which is a global value and has zero Artin sum. Thus the only nonzero ray demands come from the transfer primes: sufficiently small old changes give local cubes. Ignore the common factor $N$ and the common sign. For a tuple $\ell$ the local demand at the new prime is
$$
   \sum_{i\,/\,k_q}\operatorname{inv}
        \left(\langle \ell_i,d_i+y\rangle\cup[1-t/\theta_i]\right)
                    =-\langle m_q,r_{\ell,a}(F_q)\rangle .       \tag{4}
$$
The sum is over the local root algebra, using its component invariants. To see this use the unramified-times-ramified convention. All $d_i$ are unramified. Only the root $a$ gives a term from a ramified factor. This term is $\langle\ell_a,d_a(F_q)+y(F_q)\rangle$. The remaining contribution is the negative pairing of $m_q$ with the unramified digit of the corestricted angular class. By (3) and self-adjointness of $B(F_q)$ this gives exactly (4).

Now add two further pairs of primes with the same column, opposite arbitrary residue vectors and Frobenius references $\delta,\delta'$ fixing any chosen roots $a,b$ respectively. Require only that the two references agree on $H$; a common column with that evaluation exists by the local scalar pairing. Their old contributions cancel. Their new contributions to (4) give arbitrary multiples of
$$
                  \langle m,r_{\ell,a}(\delta)
                                   -r_{\ell,b}(\delta')\rangle .
$$
All such changes are realized in a single simultaneous paired-prime construction by §3, including the original correction pairs. The common annihilator consists only of tests (2). Indeed the clean orbit can realize every evaluation on $H$, so if all these differences vanish, each vector-valued reading factors through the same linear function on the dual of $H$. This gives exactly a common additive $\nu$. Thus it suffices for the initial ray requirement to vanish against the tests (2). A finite number of these extra pairs suffices by finite dimensionality.

When that last requirement holds, give each boundary orbit a separate designated absolute-degree-one prime split in its full regularized additive extension. The ray equality just proved is the compatibility required by class field theory. Use the interpolation of C10/primary.md §7 independently in the root fields and then the Chinese remainder theorem on polynomials for their pairwise coprime minimal polynomials, protecting all discriminants and cross resultants. The new primes can be chosen over distinct underlying rational primes. A monic interpolation polynomial of sufficiently large degree can be taken by adding a multiple of the product, with prescribed old approximations and an Eisenstein condition. At each new order-one prime the full regularized class is zero. At the other unprotected places everything is unramified and Kummer by good reduction. This gives a length-$n+1$ Selmer specialization, **conditional on** the vanishing against (2). The transfer and designated primes all split in $L$, so the scalar there changes neither index. Odd degree and local repetition as in C10/primary.md preserve the required parity at all other places.
