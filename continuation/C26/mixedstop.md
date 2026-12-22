# A nonzero opposite primary pairing on the mixed surface

Use simultaneous.md, including the rational prime-value assumption and the signed Euler inputs $(e_{E_1},e_B,e_W)=(1,1,-2)$. Retain at least one ordinary numerator completion $F=\mathbf Q_3(\zeta)$ with $t=\pm\psi$, and one active completion with nonzero good-axis reading in the opposite divided pair. Use C10/oneorbit.md with both primary upper shifts nonzero at precision $n$ sufficiently high for the lattice return below.

**Claim.** In the simultaneous switch one can require that $\alpha e_1$ in the mixed opposite first Selmer have **no** global length-two Selmer lift. Thus the dimensions in simultaneous.md (2) and a nonzero primary pairing on the three-dimensional opposite mixed side hold on one twist. All geometric, initial specialization, index and prime-value inputs are assumed here.

Use coordinate order $e_2,e_1$, so $\mathcal A_W$ has characters $s=\chi\sigma,1$ and $\mathcal B_W$ has $\sigma,\chi$. Write $X_2$ for the reduction of the original family with the literal first line cocycle.

## 1. A global cohomological lift

Normalize the two adjoint readings of $p_BX_2$ to have first values $\psi+\alpha,\psi-\alpha$. Write $a_-,a_+$ for the second readings in the basis $e_-=(1,1),e_+=(1,-1)$, with first readings $\psi,\alpha$. Through length two the common digit is $m=t+\alpha$, with off-diagonal digit $\psi$, before signed permutation. In particular
$$
 a_+(gh)=a_+(g)+a_+(h)
   +m(g)\chi(g)\alpha(h)+\psi(g)\chi\sigma(g)\psi(h).
$$
Use the same diagonalization as in offdiag.md §2, with the sign complement acting by the indicated constant signs. Since the mixed first digit is diagonal with $e_1$ entry $m$, the cochain
$$
                          C=a_+-\psi^2/2                         \tag{1}
$$
is the second $e_1$ coordinate of a global lift of $\alpha e_1$ through two layers, with second $e_2$ coordinate zero. The square denotes the pointwise square. A correction to this lift is an ordinary first class on $s,1$.

At every switch, including the single unspecified prime, (1) is locally Kummer. On the split line kernel the first values vanish and $X_2$ is locally a coboundary by C10/oneorbit.md §3. Thus its two projected readings after division by $\lambda$ lie in the common scalar graph, which also applies to (1). At all unprotected places outside the switches it is unramified.

Write $\delta_v+\mathcal L^W_{A,v}$ for the coset of local corrections giving a Kummer lift at each protected place. Such cosets exist by the first Selmer property and local bottom exactness. They can be fixed before choosing the primes. Indeed identify a sufficiently close specialization with the base twist using a near-one cube root. The two specializations of $X_2$ agree in cohomology there. A change of deck frame changes the second difference coordinate by a multiple of $\alpha$, and a coboundary preserving the literal first layer changes the projected second coordinates by first Kummers of first-kernel torsion. At an active pole these changes are on the allowed line of $\alpha$, and at the ordinary place over three on the allowed line of $\psi$. At the other numerator places $\alpha=0$ and the changes are either on the common scalar line or unramified at a good pure place away from three. At other good unramified places they are unramified, and at good scalar ramification the pure and mixed graphs agree after splitting the lines by degree at most two. These checks descend by restriction and corestriction.

## 2. A compulsory discrepancy at three

At the retained ordinary place use $t=\psi,\ \psi=[\zeta]$, exchanging the axes if necessary. Here $\alpha=0$ and both components $y,b$ of the opposite divided pair lie in $L_3=\langle\psi,u_0\rangle$, where $u_0$ is unramified. We claim
$$
                             C\notin L_3.                       \tag{2}
$$
Indeed both projected first values are $\psi$. On the first axis of digit $-\psi$ first-kernel torsion gives second reading $-R-\psi^2/2$ modulo $L_3$, where $R$ is a multiple of $\psi$. On the other axis of digit zero the three-torsion calculation of C10/wild.md §3 gives a nonzero multiple of $S_0=[3]$ modulo $L_3$. All local Kummer lifts of these first values give the same cosets by bottom exactness. In (1) the coefficient of $\psi^2$ is $-1/4-1/2=0$ in characteristic three. What remains is nonzero modulo $L_3$ by the valuation of three. For $t=-\psi$ the axes interchange with the corresponding sign change.

Thus the correction $(z_s,z_1)$ gives a local lift exactly when
$$
            (z_s,C+z_1)\in (e_1+\kappa e_2)\psi^\perp+
                                    e_2\langle\psi\rangle
                          \qquad(\kappa=\pm1)                   \tag{3}
$$
by C10/wild.md §1. For any fixed $z_1\in L_3$ the allowable $z_s$, if nonempty, form the coset of $\kappa(C+z_1)$ modulo $\langle\psi\rangle$. This coset is disjoint from $L_3$. The distinguished first local condition is all of $L_3$, one dimension larger than the direction of this coset.

## 3. Excluding corrections with uniform second-coordinate residues

Take the references and matrices of oneprime.md and simultaneous.md. Let $h$ denote the nonuniform residues of oneprime.md (3) after subtracting a uniform angular class. We first require that the correction equations for (1) have no solution with $h_1=0$, the subscript denoting the sign-$1$ coordinate. This requires only the distinguished matrix $C_s$.

If $h_1=0$, the sign-$1$ coordinate is its uniform angular term plus an old character unramified outside $S$. At the switches the graph forces that old character to be a fixed scalar multiple of $b$, with scalar proportional to the uniform residue, by oneprime.md (6). Indeed the references span evaluations on every old character over the line field and sign $1$ has no inflated classes. At the retained active place $b$ has nonzero unramified component whereas the projected mixed condition on this coordinate is just the ramified line. Thus at most one scalar multiple works. If none works the exclusion is proved. Otherwise fix this multiple as $z_{1,v}$ at all the protected places since the angular term vanishes there.

Put
$$
       \mathcal D_v=\{z_s:(z_s,z_{1,v})\in
                                      \delta_v+\mathcal L^W_{A,v}\}.
$$
If any set is empty we are done. Otherwise it is contained in a unique coset $\mathcal D^E_v$ of the distinguished condition by simultaneous.md §1. At the retained place above three, (2)–(3) show that this latter coset is disjoint from the distinguished linear condition and strictly contains $\mathcal D_v$. At all switches the $s$-condition is the ordinary distinguished graph, since (1) is locally Kummer and the separated first graphs are diagonal.

Select elements $z_v\in\mathcal D_v^E$ for the old places with $z_v\notin\mathcal D_v$ at the retained place over three and
$$
                  \sum_{v\in S}\operatorname{inv}_v
                                      (z_v\cup y_v)=0.           \tag{4}
$$
For the latter adjustment use the retained active place, where $y$ has nonzero unramified component and $z_v$ may be varied by the whole line of $\alpha$. We shall impose a **global sign-$s$ class with these exact old values** and the distinguished graph at every switch, simultaneously with the distinguished dimensions $(1,0)$. This excludes all corrections with $h_1=0$. Indeed their $s$-coordinates would differ from this global class by an element of the new distinguished Selmer, hence by a multiple of $\psi$. At the retained place over three no such multiple can repair the wrong coset.

### Imposing the affine class and the distinguished minimum

First prescribe residues $h^\dagger\in\mathbf F_3^m$ at the chosen primes, with residue zero at $q_*$, so that the values $z_v$ are realized by a global sign-$s$ class unramified elsewhere. The Poitou–Tate equations with unrestricted Frobenius values at the chosen primes are
$$
           \sum_i h_i^\dagger f(F_i)
             =\pm\sum_{v\in S}\operatorname{inv}_v(z_v\cup f_v)
                       \qquad(f\in H^1(\Gamma_{k,S},\sigma)).
$$
They are solvable since $\sigma$ has no inflated class. Ensure $h^\dagger\ne0$ by taking an additional identity reference among the main primes. Use a combination of the sources with these residues and a fixed old correction to give the stated local values, as in oneprime.md §3. By (4), $R_{\sigma}^{\rm t}h^\dagger=0$. This is precisely the last graph requirement against the opposite uniform angular class. Once the graph holds at every chosen prime it holds also at $q_*$, by reciprocity with that angular class and its unit residue there.

At the chosen primes the graph for this global class fixes the vector $C_s h^\dagger$ and no other constraint on the unrestricted matrix $C_s$. If $h^\dagger\notin K_A$ for the distinguished curve this leaves the entire restricted block on $K_A$ free and the usual full-rank proof applies. Suppose $h^\dagger\in K_A$. By duality against the old distinguished opposite Selmer, the old affine problem then has a global solution $z^0$ unramified outside $S$, modulo the ordinary old distinguished conditions. Indeed the right sides of the displayed equations vanish on that old Selmer by membership in $K_A$. The forced column of the distinguished matrix (4) of oneprime.md on $(h^\dagger,0)$ is therefore the negative of the old evaluations of $z^0$ modulo the old image, with zero bottom entry. This follows by subtracting $z^0$ from the prescribed affine class, whose graph equations are being imposed. The column is nonzero since $z^0$ is outside the distinguished condition above three and the only inflated sign-$s$ line is the old marked line. It is independent of the uniform column since $R_s$ is independent of all old evaluations by oneprime.md §4.

The distinguished matrix is square by its index and fixed dimensions. Its last row has rank one since $y$ is outside the opposite distinguished condition. The two specified columns lie in the kernel of that row and are independent. Complete them to a basis of the upper target, using the free columns in the kernel of the last row, and pivot on that row with one remaining column. This gives invertibility. The restriction on the full vector $C_s h^\dagger$, beyond its image in this quotient, only fixes entries invisible to this completion. The auxiliary pivots of oneprime.md do not alter the old prescriptions since their source columns vanish. Their residues in the auxiliary equations can be eliminated also for the affine problem, which has zero target there by the identity references.

## 4. The augmented mixed matrix

Fix the distinguished matrix just obtained. Enlarge the primal domain of the mixed matrix (4) of oneprime.md by one dimension. Instead of the homogeneous old condition use
$$
                       c\delta_v+\mathcal L^W_{A,v}
$$
with one additional variable $c\in\mathbf F_3$. Keep the ordinary switched graph. At $c=1$ this is exactly the lifting problem for (1). At $c=0$ it is the original homogeneous system. Here are details of this enlargement.

The possible nonuniform residues now satisfy $E_B^{\rm t}h=c f$, where $f$ is the old functional against $\delta$ on the opposite mixed Selmer by Poitou–Tate. The uniform residues remain arbitrary. If the equation has no solution at $c=1$, the desired nonlifting is automatic and we use simultaneous.md unchanged. Otherwise the indicated domain is one dimension larger. Choose a lift for this one further column by the same sources and a fixed old correction as in oneprime.md §3. On each given residue vector the switched graph defects define the equations against the entire old opposite residue space $K_B\oplus V^*$ of that note. This test is still necessary and sufficient since the remaining freedom to add old homogeneous classes has not changed.

If an equation against a fixed uniform opposite null vector now has nonzero entry on the extra column, the lift is again impossible independently of the free matrix, and the homogeneous proof suffices. Otherwise remove the fixed uniform opposite null space. It has dimension one, the torsion residue, and the primal uniform null space is zero by simultaneous.md §2. The old homogeneous matrix on these quotients had one more row than column because the fixed dimensions are $1,2$ and $e_W=-2$. Thus the enlarged matrix is square.

Precisely as in simultaneous.md §4 the only remaining variable entries have the form $Q^{\rm t}CP$ or its transposed-sign version. Here $P$ takes the nonuniform sign-$1$ residues of the enlarged primal variables, including those of the extra column. The old correction values are fixed and contribute only to the constant part. On the opposite side $Q$ takes the nonuniform sign-$\chi$ residues as before. This remains true with auxiliary pivots, since all chosen old corrections are unramified outside $S$ and have zero evaluations at identity references. The opposite kernel has no vector in $\ker Q$ by the homogeneous argument. The right kernel has no vector in $\ker P$. For $c=0$ this is the homogeneous assertion, and for $c\ne0$ it is exactly §3 after scaling. If §3 excluded corrections before any affine distinguished selection was necessary, use any distinguished matrix achieving $(1,0)$.

Consequently the same finite linear argument of simultaneous.md §4 gives probability greater than one half for invertibility of this enlarged matrix. Intersect this event with full rank on the exchanged pair, also of probability greater than one half. This makes the homogeneous mixed matrix have full column rank while the correction at $c=1$ is impossible. The three sets of first dimensions are as claimed and the opposite primary pairing of $\alpha e_1$ is nonzero.

## 5. Finite precision return

The preceding construction uses the same scalar at the final successful specialization of the one-orbit family. Its length-$n$ Selmer lift is still available. By simultaneous.md §5 and the assumed rank and finiteness conclusions, on each separated factor a length-$j+1$ Selmer class reduces at length $j$ to a point class. For clarity on the mixed factor, the first radicals have total dimension two, hence consist of the free Kummer line and the torsion line. For any length at least two, first subtract an actual Kummer matching the first reduction, then divide the difference by $\lambda$ to obtain an opposite-sign Selmer class one layer shorter. Induction gives exactly the assertion with one layer lost in total.

Use any integral comparison maps of the two mutually bounded signed lattices as in paper/properprecision.tex, with $\lambda^r T\subset T^\circ,\ \lambda^r T^\circ\subset T$. Take $n\ge 2r+2$ before the construction. The projected images under $\lambda^r$ are then Kummer through $2r+1$ on the product. Mapping back by $\lambda^r$ gives $\lambda^{2r}X_{2r+1}$, the bottom inclusion of the actual mark. Bottom exactness gives its global Kummer status on the original fivefold. The rational-solubility consequence also requires the Fano and degree-prime-to-three descent hypotheses of the project. In particular the additional rational prime-value assumption used for the single-remaining-prime switches is still present.
