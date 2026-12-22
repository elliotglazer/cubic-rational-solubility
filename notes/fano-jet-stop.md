# Weighted stopping using two grades of packets

Draft, conditional theorem. The separate hypotheses on simultaneous preparation and on the rational Galois algebra are important. This note proves a stopping mechanism after those inputs. It does not prove that every cubic surface has these inputs.

Use fano-jet-affine (FA), fano-jet-order (FO), fano-jet-matrix (FM), fano-jet-words (FW). Use $K=k(\mu_3)\ne k$, with nontrivial sign $\chi$. Assume the finite three-primary Sha input for the two Fano twists when invoking the Kummer conclusion. Let $\eta$ be the inflated positive mark, with its pointed geometric first lift and a spanning set of scalar references. We may assume $\eta$ is nonzero modulo torsion Kummers, since otherwise the conclusion is immediate.

## 1. Preparation required

Fix an odd $b\ge7$. We assume initial twists can be prepared with the following properties.

1. The sum of the two residual Selmer dimensions **modulo torsion** is odd.
2. There are packet pairs of orders $b$ and $b+1$ of the type in FO §7. Through those respective lengths the packet classes in both signs actually lift. Their next obstruction matrices give nonsingular paired summands. Use many mutually orthogonal multiplicity copies of each of a fixed finite list of invertible couplings on $M$, with the prescribed inverse actions in both signs. In this proof it suffices to have all pairs of invertible matrices on $M$ available in that list. The ordinary residual readings at differences of equal-centre inertias are the corresponding packet coordinates. Their complement in the two residual Selmers has dimension at most a constant $c$ independent of all multiplicities. The multiplicities can be arbitrarily large.
3. There is an actual positive Selmer lift of the chosen $\eta$ with the specified first two layers through length $d_0$, where $d_0$ needs only to be sufficiently large in terms of $c,b$. In particular this is not a request for uniformly bounded Sha exponent. A lift through e.g. $d_0=10b+30(c+1)+100$ suffices for this note.

For item 2 alone, without item 3, FO constructs the packets if
$$
       \mathcal O[R(G_K)]\otimes\mathbf Q_3
            =\operatorname{End}_{\mathcal O}(T)\otimes\mathbf Q_3 .
$$
Indeed take $b$ odd beyond the fixed denominator cost and use both orders in one matrix of FO. Intersecting the bounded codimension losses with each multiplicity sector leaves nonsingular paired summands there. The primitive version of this hypothesis is about the available inverse actions, not a claim on the rational algebra for an arbitrary $J$.

Item 1 can be arranged at the initial pointed stage of fano-universal-jet §§7–10, **if that construction and all other input conditions apply to such an enlarged initial support**. In its finite quotient include a further good place of sign $-1$ with Frobenius of 2-power order. There is such an element by the sign quotient. It fixes a line since it acts on an odd number of lines. Every residue character on that stabilizer in that construction is zero on that element, so the extra site may be included or omitted. Switching from good reduction to scalar ramification changes the residual positive Euler difference by the difference between the dimensions of the $-1$ and $+1$ eigenspaces of that Frobenius on $M$. Indeed at the good place the Kummer condition has dimension $\dim M^{\rm Fr}$, and at scalar ramification the local kernel of $\lambda$ on the opposite twist gives the dimension $\dim M^{-{\rm Fr}}$ by the local isogeny index away from three. Other eigenvalues are paired with inverses by the polarization, with equal multiplicities, so that difference is odd as $\dim M=5$. By global duality the parity of the total therefore changes. The torsion dimensions stay fixed once there is a scalar reference. Later split twists, including growth in both signs, preserve this parity. The argument needs only parity, not exact control of the change in each Selmer dimension.

## 2. Find a gap and choose coordinates

Use the combined sign presentation of FM. Until stated otherwise remove unit pivots and true torsion as there. The resulting matrix at the initial twist is Hermitian, preserving the parity rule that an entry between signs $s,t$ can have order $j$ only if $t=s\chi^{j+1}$. Ordinary Selmer lifts through $j$ correspond to vectors in its kernel modulo $\lambda^j$ as in FM. At zero it is legitimate to drop both the exact torsion columns and their paired rows, since both vanish identically.

At grade $j$ split off a nonsingular part of the leading form on the remaining coordinates. This is possible by an ordinary change of basis and Hermitian block elimination: on the remaining matrix divisible by $\lambda^j$, the invertible leading block after division by $\lambda^j$ eliminates the cross entries by an integral congruence. Its reduction is alternating within each sign if $j$ is odd, and symmetric **between** opposite signs if $j$ is even. Choose the bases by signs in either case. This respects the parity rule on lifting. It is also enough to work throughout at a finite precision above all the bounds used below. Each nonsingular part has even rank. Use the designated paired blocks at $b$ and $b+1$ in this procedure, taking orthogonal complements of their leading forms. The leading forms on actual surviving columns are the usual derived obstructions by FM, so the specified packet couplings are the leading matrices in these coordinates.

Beyond $b+1$ there are at most $c$ individual coordinates to eliminate. Thus we can find
$$
                  \ell=2p-b,\qquad p>b+10,\qquad \ell+8<d_0
$$
with no eliminations at any order from $\ell-6$ through $\ell+6$, inclusive. For example use disjoint intervals of this size centered on successive candidate odd integers separated by fourteen, starting at $p=b+11$. There are enough candidates under the displayed bound in §1. At the end we have blocks
$$
              P,\quad Q,\quad L,\quad H,
$$
where $P,Q$ are the repeated paired blocks of order $b,b+1$ respectively, $L$ denotes all other blocks of order at most $\ell-7$, and $H$ the remaining matrix of order at least $\ell+7$. The total dimension of $L,H$ is bounded by $c$. This is notation for both the coordinate spaces and their coupling matrices. The high residual space $H$ contains $\eta$ with the prescribed first lift. Indeed its previous high lift can lose no first digit when projecting away pivots of order at most $\ell-7$. Its dimension is odd.

Choose the high columns with weights $w_i=0,1$ and effective signs as in FM §5. A weight-one column means an inflated representative modulo torsion, using its actual first correction.
 Use a basis containing $\eta$, which has weight one and effective sign $-$. We may use such high columns as inputs in the binary presentation from the start: they are actual lift columns at zero. In block elimination an actual lift through precision $\ell+7$ needs corrections only in orders above one when removing the earlier pivots. The residual endpoint readings in FM §5 therefore refer to these actual first corrections.

## 3. Two families at once

Use the binary profiles in FM §6 of two arities
$$
                          r=2p+1,\qquad r'=2p+3 .
$$
Use the first group of paths with the last endpoint reading exclusively $P$ coordinates, and the second exclusively $Q$. Take the first endpoints from a finite separating list of (4) in FM, sufficient on the high space in each effective sign. The number needed is bounded in terms of $c$ since we only need separating linear coordinates there. Impose the bounded number of conditions removing all reverse terms at the last endpoint on $H$ in the indicated weights and on $L$ in ordinary weight zero. These conditions can be imposed separately on every entry type and multiplicity sector as in FM §6. Keep complete mutually dual probe directions for the inverse multiplicity pairing. Only a bounded number of multiplicity dimensions are lost. No packets are removed from the actual matrices by this restriction on probes.

For the simultaneous extraction the proof of FW works with paths of these two arities in the same family. Give each label its own slot set, using the corresponding word on that set and homogeneity for all ordered lists of used labels and slot sets. Terms of degree less than $2r$ involve at most one nonempty label after extraction, so the same linearity in integer parameters holds. A degree-$r$ symbol reads only its first family. For a degree-$r'$ coefficient, its dependence on the second family is exactly the pure full-path symbol of that family **provided the disjoint top condition holds on restriction to that family**. Indeed any contribution with a second-family label has no other label, and the paths in the first family are then absent. Contributions from the first family alone may be unknown linear terms. This assertion makes no independence assumption on terms of intervening degrees.

Work with the fixed-row matrix $C(a)$ of FM, changed by the fixed congruences of §2. Write $\Delta$ for the difference from zero. Require
$$
          \Delta_{L+H,L+H}=0\pmod{\lambda^{\ell+5}} .
                                                               \tag{1}
$$
The raw degree bound through grade $\ell+4$ is at most $2(\ell+4)+1<2r$, and $\ell+4<2p$. Thus (1) costs only bounded codimension in the parameters of each family separately by FM §7 and FW §3. We can take independent subgroups of integer parameters for the two families satisfying (1), and choose the second after the first. All entries change by $O(\lambda^p)$ initially.

Take rows on the packet side and columns on the high side. Put $D_w=\operatorname{diag}(\lambda^{w_i})$ on $H$. We obtain
$$
 \begin{aligned}
        \Delta_{P,H}&=\lambda^p (U+\lambda U_1+\cdots)D_w,\\
        \Delta_{Q,H}&=\lambda^{p+1}(V+\cdots)D_w .
 \end{aligned}                                                  \tag{2}
$$
On each controlled multiplicity direction, $U$ is the chosen linear combination of readings (4) of FM, evaluated on the corresponding high columns, with the uniform minus on weight-one inputs. The same is true for the part of $V$ depending on the second family. The remaining part of $V$ depends only on the first family. Indeed the order-$p+w_i$ symbol on a $Q$ row vanishes for the first family, by the choice of last probes and elimination of the reverse terms. The order-$p+1+w_i$ symbol on a $P$ row vanishes for the second family, so $U_1$ does not depend on that family. When interpreting the coefficient one layer higher, any carries of the integer parameters from earlier layers are independent of the new parameters since the lower coefficients are. This can also be seen by taking the difference from the choice with all second-family parameters zero in the truncated additive group.

The transposed blocks in (2) equal their Hermitian transposes modulo $\lambda^{p+b}$ by FM §4; the original columns all have order at least $b$ in their defects. In particular the two written orders have the asserted transpose relation, even for weight-one rows. On $L$ the corresponding entries are merely required to be $O(\lambda^p)$ for the $P$ coupling and $O(\lambda^{p+1})$ for the $Q$ coupling, in both directions. For a column of $L$ with order $j\ge1$ the transpose relation holds modulo $\lambda^{p+j}$, sufficient for this statement.

## 4. Elimination

Take the precision $\ell+5$ throughout this section. The combined packet block stays invertible over the fraction field, with inverse of order at least $-b-1$. Its Schur elimination against the other rows and columns is integral, since the cross entries are divisible by $\lambda^p$. In computing the effective matrix on $L+H$ the change of this inverse gives an error of order at least $3p-2b-2\ge\ell+5$; hence we may use the **initial** inverse. The transpose errors in the displayed high blocks are harmless at this precision, since $2p+b-(b+1)=2p-1\ge\ell+5$.

By (1) the first changes on $L+H$ therefore have order at least $\ell$. Eliminating $L$ is again integral and affects $H$ only in orders at least $2\ell-(\ell-7)$. In both eliminations any solution modulo $\lambda^{\ell+5}$ thus projects to a solution of the effective high equations. The lower coordinates of a solution are zero mod $\lambda$, because each lower pivot order is strictly smaller than the order of its cross entries and than $\ell+5$.

On $H$ the effective matrix has form
$$
         \lambda^\ell D_w^\dagger
               (F_0+\lambda F_1+O(\lambda^2))D_w
                                                 \pmod{\lambda^{\ell+5}}.
                                                               \tag{3}
$$
Indeed let $A_P,A_Q$ be the leading matrices of $P,Q$ at orders $b,b+1$ (divide first and then reduce).

The first form and the dependence of the next one on the second family are
$$
 \begin{split}
        F_0&=-U^t A_P^{-1}U,\\
        F_1&=F_{1,P}- V^t A_Q^{-1}V ,
 \end{split}                                                     \tag{4}
$$
where $F_{1,P}$ is fixed after the first family is fixed. Use the even scalar representatives of the leading coefficients in interpreting the next digit. Since $\ell$ and $b$ are odd, $F_0$ is alternating in each effective sign separately. Since $b+1$ is even, $F_1$ is symmetric between the two effective signs with zero same-sign entries. This follows also from the fact that (2) is valid in both directions to sufficient precision, the inverse packet blocks are initially Hermitian and the direct high changes vanish. The extra sign on the left factor $D_w^\dagger$ is essential when a weight is one.

## 5. Attaining the two forms

The span of individual paired contributions to $F_0$ before imposing the bounded linear constraints is the full direct sum of the two alternating spaces. Indeed assign two permitted endpoint readings $R_i,R_j$ independently to the two probe directions in a coupled pair of multiplicity slots. This gives in each effective sign a scalar multiple of the alternating difference of
$$
                         R_i(v)^t B_s R_j(v') ,
$$
with $B_s$ the appropriate inverse coupling. The signs $s$ in this display can be permuted because the transmission through the path has parity $p$, fixed for the entire family. We have independent choices of the two invertible matrices on the two signs. Differences of invertible matrices span the full matrix space over $\mathbf F_3$: use $I$ and $I+E_{ij}$, which are invertible also for $i=j$ in this characteristic. Thus after taking the span we can separate signs and all coordinate products. The readings jointly separate the spaces by FM §5, which proves the assertion. These choices only require independent scalar parameters on each probe direction, not independent parameters by sign.

Likewise the quadratic part in the second-family parameters of the second line in (4) spans the full space of bilinear forms from the positive effective space to the negative one.
 In this case the two choices of inverse couplings govern the two orderings of an opposite-sign product, and the same difference argument separates them. For either family each kind of permitted paired contribution is repeated in arbitrarily many independent multiplicity directions. Consequently every nonzero tested linear combination of the desired output coordinates has quadratic polar rank tending to infinity. Here the number of output coordinates is bounded by $c^2$ and all reading data are over the fixed residue field. One can take bounds uniformly even if the exact high spaces and bases depend on multiplicity.

Apply FW §3. All bounded codimension costs in (1) and the reverse-probe restrictions are allowed. First attain any prescribed $F_0$. Then attain any prescribed $F_1$, since $F_{1,P}$ is fixed, the possible old part of $V$ only gives additional linear and constant terms, and the quadratic rank statement remains true. The dependence of the first choices on the linear restrictions of the second is harmless since each family was constrained separately, and all upper linear conditions had bounded total target size.

## 6. Stopping

The high space has odd dimension and contains the positive inflated $\eta$ of weight one, hence of negative effective sign. Choose $F_0$ nonsingular on the positive effective space and with radical exactly $\langle\eta\rangle$ on the negative one when these dimensions are even and odd, respectively. In the other case make the positive radical a line and the negative radical a plane containing $\eta$. Choose $F_1$ on this three-dimensional radical to pair the positive line with the other negative direction and to kill $\eta$. In either case
$$
                  \operatorname{rad}\big(F_1|_{\ker F_0}\big)
                                           =\langle\eta\rangle .  \tag{5}
$$

A vector $u$ satisfying $(F_0+\lambda F_1+O(\lambda^2))u=0\bmod\lambda^2$ reduces to the space in (5). Indeed its reduction lies in $\ker F_0$ and its next equation, tested against that kernel, is the restricted $F_1$ equation. Apply this to $u=D_w y$ for a high solution $y$ using (3). Its reduction can only have weight-zero coordinates, whereas $\eta$ has weight one. Thus $D_w y$ is divisible by $\lambda$. Divide by $\lambda$ and repeat.
 There is precision to spare because the left $D_w^\dagger$ costs at most one layer. The reduction of $y$ in weight one is therefore proportional to $\eta$. In view of the lower eliminations this proves that the full image of the Selmer of length $\ell+5$, modulo torsion, has dimension at most one and is contained in the line of $\eta$.

Finally the dimensions of the combined residual images modulo torsion at all higher lengths remain odd. At each grade the ordinary derived forms are alternating within each sign or pair the two signs, so only even-rank decreases occur, as is also immediate from (3) of FM on the actual final twist. Thus the image is exactly this line at every greater length. In particular the class of $\eta$ is divisible arbitrarily far in the corresponding three-primary Tate–Shafarevich groups, by projecting genuine lifts to the Weil–Châtelet groups. Finiteness forces its image to be zero, giving the Kummer conclusion.

This proof forces a line of residual continuations rather than a uniform bound for the exponent of Sha. Its outstanding geometric/arithmetic hypotheses are those listed in §1, especially the simultaneous preparation of a long marked lift with the packet summands and the range of the inverse couplings.
