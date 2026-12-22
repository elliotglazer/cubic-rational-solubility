# An early outer-plane pivot removes the full-middle hypothesis

This strengthens fano-P-split-packets.md (PSplit), still conditionally on the simultaneous interpolation there and odd total parity in each factor. Assume the rational algebra is already known to be
\[
                       \operatorname{End}_F(W)\oplus F,
                         \qquad \dim_F W=4.
\]
Then **no full first-digit assumption** is needed on the middle $E$. The proof accommodates a nonzero hidden affine test, including one occurring on the original lattice. We use FO, FA, PS and PF as in PSplit.

It suffices throughout that the positive group contain the full Sylow $P$, with the stated action on $M$, and have index prime to three over $P$. The full joint group can thus have a prime-to-three enlargement. Restricting a cocycle class to $P$ is injective. Wherever a positive transport suffices we take one in $P$.

## 1. Two packet precisions

Use (1) and §2 of PSplit. In the present case the rational decomposition and descent to abelian factors follow directly from the paragraph on rational endomorphisms in PSplit §1. The primitive vector $w$ reduces to $z$ since a singleton projective invariant line of the three-group $P$ is pointwise fixed and the only fixed vectors are in $Z$. Lifting $z$ to $w$ gives the gauge preserving $Z$ for the whole first digit. The inflation arguments on both lattices use restriction to $P$ and the three axis places. For the full group the original two surviving classes are actual classes by (2) of PSplit and the classes on the factors are the indicated projections. In the wrong sign, a class whose restriction to $G_K$ agrees with one of those classes would have to be both invariant and anti-invariant under a negative element on that restriction. When $P$ is not normal use injectivity to restrict first to $G_K$ and then to $P$. This proves the same sign claims as PSplit.

Use the orthogonal sum on the original lattice
\[
                  T=H\perp\widetilde E,\qquad H=\langle w,h\rangle,
\]
with $h$ the isotropic lift in PSplit §2. On the separated lattice the same two rational spaces give
\[
           T'=H'\perp\widetilde E,\qquad H'=\langle u_R,u_W\rangle .
\]
The orthogonal projector to the rational outer plane belongs to $\mathcal A$ and is integral on both lattices. It need not be Galois-equivariant. These are decompositions for **recording matrices**.

One may take the negative symbol in FO to preserve both subspaces. Choose a negative element with image of two-power order in the compact Tate image by a suitable limit of odd powers in a procyclic closure with pro-three congruence kernel. Its similitude multiplier $\nu$ is then $1$. Average the lift $w$ in the rational line with the residual eigenvalue $\alpha=\pm1$ on $Z$. The quotient dual to $Z$ has the same character, so average a lift of a generator of this quotient as well. Normalize the pairing with $w$ to $1$, add a real multiple of $w$ making this second vector isotropic, and normalize again. This preserves the eigenvalue since pairings of vectors with that eigenvalue are fixed by conjugation. The quadratic equation for the added scalar has invertible derivative modulo three because the norm of $w$ is divisible by three. If this changes the reduction of $h$, take the middle at that lift as a new section of $Z^\perp/Z$. The rotation formulas persist. The positive permutation can acquire a simultaneous conjugation by a rotation, absorbed into the choice of generator of $P$ since all the rotations are available. Indeed the discrepancy is an isometry fixing $z$ and inducing the identity on $Z^\perp/Z$, hence a rotation. These changes keep $p$ unchanged.

Choose odd $b$ sufficiently large for $\lambda^b$ times the outer projector to belong to $\lambda A$ of FO. Choose even $n$ large enough for all PSplit §3 matrices and with $n-1\ge b+2$. The regular order prescription is at precision $n$, and the initial marked lift on $T$ has length $n+2$.

In addition to the four lists of PSplit §3, called **ordinary lists**, use two special lists of packets, one for each sign. Take four labels of width three as in that section.

* On $H$ and $H'$ take the exact off-diagonal pairs $B_1,C_1$ and $B_2,C_2$ with entry $\lambda^b$ times the outer projector, the same in both signs. This kills all these outer directions by the early alternating pivot at $d_{b+1}$. It acts identically on the two rational outer lines.
* On $\widetilde E$ take the late entries divisible by $\lambda^{n-1}$ of PSplit §3 for the three-dimensional module, with active frame a basis of $E$. Use the indicated sign as active and the other inactive. These entries are supported on $\widetilde E$ and act identically there on $T$ and $T_W$ in a given sign. This is possible because the chosen semilinear symbol preserves this subspace, its residual action there is invertible, and the rational matrices on it lie in $\mathcal A$. For reverse entries use FO (2), which introduces the negative adjoints at the odd powers $b,n-1$.

Thus an active direction of a special packet occurs on $T_W$ and on $T$ in the **same actual character sign**. It is absent on $T_R$. On $T_W$ the special packet pairs all the remaining coordinates nonsingularly, at the early grade on $u_W$ and at the late grade on the middle. The two sets do not interfere. Indeed evaluate the regular columns at a vector in one summand. The recording errors in the other summand vanish in that precision. The pairing against any residual test is the contraction with its own recording coordinates by FO §7. This proves in particular that each active middle direction is a true class of $C_{n+1,T}$, even though the original lattice is not assumed split as a Galois module.

Take nonsingular multiplicity cuts as in PSplit §3. Impose zero second-layer reading of the initial lift of $\eta$ at every retained elementary packet word, including reserve labels. This costs bounded codimension because the words have trivial Tate action. The dimension of original $T$-residual classes with zero readings on **all** retained words is bounded independently of the multiplicities by ordinary packet growth. The analogous statement holds on both factors. On the factors the old complements of the active frames in $C_{n+1}$ are still bounded independently of multiplicity. To see this first remove outer readings of the special packets by the early perfect pairs. The middle and ordinary packet directions all lift to length $n-1$, and the remaining inactive directions pair nonsingularly at $d_n$ and have no mixed entries against tests with zero such readings.

## 2. Two residual calculations

Recall (3) of PSplit, with $g\in P$, $q\in G_L$. The transports $d_g$ span $M$, and (5)–(6) there apply unchanged. If a factor test is invisible to all $e_A$ with $d_A=0$, the resulting map $B:M\to M_i$ must factor through the top by the rotations. Its scalar projection is impossible by nontriviality of $p$. Thus for $T_R$ there is no lost test modulo torsion and inflations. For $T_W$ every lost test satisfies
\[
                    e_A(y)=c\,\beta(d_A,z)u,\qquad
                           u=e_1+e_2+e_3,
\]
since $u$ spans the invariant vectors of the permutation module. The invisible space modulo inflations and torsion has dimension at most one in each sign. Its nonzero elements are detected by a transport combination $A_*$ with $d_{A_*}=h$ and a suitable coordinate of the special middle frame.

For the original module the entire centralizer of $P$ is
\[
      \mathbf F_3 I+\mathbf F_3N+\mathbf F_3 L_0,\qquad
       L_0 h=u,\quad L_0 e=(u\cdot e)z,\quad L_0z=0.               \tag{1}
\]
Indeed $h$ is cyclic, its image under a commuting map is fixed by the permutation, and the three displayed commuting maps give independent images in this fixed space. Here $L_0^\dagger=-L_0$. For the affine obstruction symbol to be identically zero on a test $y$ one must have $e_A(y)=B d_A$ with $B$ in (1), $B\eta$ a coboundary on $P$, and $B^\dagger=(-1)^r B$ at length $r$. If $r$ is even the last two conditions force $B=0$ by independence of the two inflations. If $r$ is odd the only possibility is $B=cL_0$. Thus an exceptional test other than torsion and inflations must satisfy
\[
                       e_{A_*}(y)=c u,\qquad c\ne0 .              \tag{2}
\]
It must also have zero readings on **all retained packet words** whenever the first affine reading of the chosen lift of $\eta$ is zero there, by (5) of PSplit. This is a necessary test using the present lift only. We need no claim that the same exceptional classes occur before and after twisting.

## 3. A supplementary symbol with exact correction on the original lattice

At arity $2n+1$ keep all lower matrices on $T,T_W,T_R$ through $d_n$, their witnesses and the relevant old scalar and recording conditions as in PSplit §5. In addition to the symbols with $d_A=0$ and a packet word as the other endpoint, allow the pair
\[
                             (A_*,s_{j,l})                         \tag{3}
\]
for **special active** words only. Choose $A_*$ as a combination of positive transports. A special active word reads $e_l$ on its designated active coordinate. Its first affine reading on the original lift is zero. Its contribution to the raw obstruction to lifting the marked class on $T$ from length $n+1$ to $n+2$ is therefore proportional to
\[
                            y\longmapsto\beta(h,y(s_{j,l})).      \tag{4}
\]
This is precisely an earlier pivot row. In the positive sign on $T$, use the paired $C$ record of that elementary $B$ word with lattice vector $h$. The recorded column gives a genuine length-$b$ lift whose next raw obstruction is (4) up to a unit, against **every** residual positive test by FO §7. This is a raw row of the chosen witness, not an assertion limited to the derived radical. Retain these finitely many rows and the old witnesses in the lower outputs of the switch. The recorded row against a continued class still gives (4) since its reading at the original word has persisted. Consequently the new raw obstruction can be canceled by adding an appropriate linear combination of these length-$b$ lifts multiplied by $\lambda^{n+1-b}$ to the length-$n+1$ marked lift. The sign shift is even and the change preserves its first two layers. Exactness follows from the inclusion of the shorter Kummer problem, which identifies the last correcting coefficient as in PS §2. The mark still has a length-$n+2$ lift with unchanged first affine readings on the retained words and the old $\delta$.

On the factor side (3) changes only an active special coordinate against the old complement of its opposite sign. Indeed every packet vector has zero value on $\delta$, so a transport reads zero there. On a nonzero invisible $T_W$ test the change in that coordinate is the nonzero multiple $\beta(e_l,c u)$ by §2. On $T_R$ it is zero. On $T$ itself (3) gives the same effect, up to units, against any opposite-sign class with (2) and all packet readings zero. This last statement concerns the **ordinary** pairing $d_{n+1,T}$, read by the mobile device, not the supplementary correction in (4).

## 4. Assignments at the mixed pairing

All assignments in this section are made in **one** sum of symbols of arity $2n+1$. The initial spaces $C_{n+1}$ are fixed. For the original variety in either sign denote by $O_T$ the part of $C_{n+1,T}$ with zero readings on all retained words. This has bounded dimension. On $O_T$ the functional $e_{A_*}$ involves only the old reading at $\delta$. It will remain unchanged under all subsequent switches. We retain the first affine reading of the mark at $\delta$, so $A_*$ will continue to be available with the same coefficients.

For each actual sign of special active coordinates, vary (3) at one fixed frame index $l$ with $\beta(e_l,u)\ne0$ and independent coefficients at the different special active coordinates. Choose the resulting coefficient vector outside the following union of proper bounded sets, rescaling by any fixed units in the symbol formula.

* For every opposite-sign $Y\in O_T$ with $e_{A_*}(Y)=c u\ne0$, exclude the single vector that would make its row on the special active coordinates identically zero.
* For every opposite-sign invisible $T_W$ class modulo inflations and torsion from §2, other than zero, exclude the vector that would make its row on the special active coordinates zero.

Indeed the variation of each designated row is a nonzero scalar times this coefficient vector. In the second bullet the classes lie in the old complement of the active coordinates, since every packet word is itself an endpoint with $d_s=0$. The inflation rows are zero by projection from the marked lift. Thus the row on that quotient is well defined. The number of exclusions is bounded independently of the sizes, so the choices exist with sufficiently many special packets.

Preserve these choices in the following sense. For mixed active–old entries use only the **ordinary** active words against endpoints with $d_A=0$. On the old spaces in the factors they give all functionals annihilating the invisible spaces and inflation rows, by the full ordinary frames and §2. The ordinary words vanish on $O_T$ and on the special $T$ active classes, so these changes never affect the first bullet either. For active–active entries use solely pairs of active words. These vanish on all indicated old classes. All active–active entries of opposite signs within each factor are available: on $T_W$ both special and ordinary frames span at least the nondegenerate middle, and on $T_R$ the full scalar frame is present. Each active word has a private factor and sign in the factor radicals.

The two-factor completion can now be made as follows. On each old complement, modulo its marked inflation when present, make its rows injective into the dual of the opposite active space. This is possible since any invisible subspace has dimension at most one and has independent restriction already to the special active columns. Choose the ordinary mixed entries to complete the injection. All ordinary active dimensions can be taken larger than the old dimensions. Denote the marked active space by $U$, the opposite active space by $V$ and the corresponding old complements by $P_*,Q_*$. Let $I\subset V^*$ be the row image of $P_*/\langle\eta_i\rangle$ and let $q:U\to Q_*^*$ be the surjection just obtained. Assign the active–active block to map into a complement of $I$ in $V^*$, with restriction to $\ker q$ surjective onto that complement. This is possible by choosing a large enough excess of marked active coordinates. The row images of the marked old complement and of $U$ are then complementary in $(V\oplus Q_*)^*$ regardless of the old–old entries. This gives exactly the two radicals of PSplit §5, with the even-dimensional surviving $U'$ in the marked factor.

For the original $T$ the first bullet has a permanent consequence:
\[
 \begin{array}{c}
    Y\in C_{n+2,T},\quad Y\text{ has zero readings on all retained words}\\
                   \Longrightarrow\quad e_{A_*}(Y)\notin
                                    \mathbf F_3^\times u .
 \end{array}                                                     \tag{5}
\]
Here the conclusion holds in both signs. In fact $C_{n+2,T}$ is the radical of the mixed pairing just assigned. The special active $T$ classes used for testing belong to $C_{n+1,T}$ by §1. In taking future switches keep that pairing and its preceding witnesses. Then (5) remains true by continuation at the old scalar and packet inertias. Even if $C_{n+1,T}$ as a whole is large, the bounded exclusion used only $O_T$.

## 5. Later steps

At length $r\ge n+2$ on the original lattice, it suffices to impose vanishing of the raw next obstruction only on $C_{n+2,T}$ in the appropriate test sign. Here is the lifting justification. After the variation, use the retained pairings and their witnessing lifts. To kill the remaining raw functional on $C_{n+1,T}$ use the row map of $d_{n+1,T}$, whose image is the annihilator of $C_{n+2,T}$ on that space. Add the corresponding length-$n$ witnesses with shift $\lambda^{r-n}$, identifying the error grades via inclusion. Now the functional vanishes on $C_{n+1,T}$. Next use $d_n$, and continue down to $d_2$. At each step the correct starting sign for the shorter lift is exactly the one needed for the power of $\lambda$ bringing the correcting grades into alignment. The shift is at least two, preserving the two-layer readings of the marked lift. Torsion tests require no correction by duality. Thus one has an actual length-$(r+1)$ lift with the same old first affine readings.

For the restricted obstruction on $C_{n+2,T}$, (5) excludes any nonzero $L_0$ test of §2 since the first affine readings are zero on all retained words. Vanishing on the remaining torsion Kummers and on $\eta,\theta$ is the self-adjoint calculation of PSplit §4. Apply FA to set the restricted obstruction to zero, then use the preceding paragraph. At $r=n+2$ choose the final alternating forms on both factors in the same extraction as this restricted obstruction. Pairs of active words allow all these forms, independently of the original obstruction since both $d$ readings vanish. The corrections on the original module do not change the varieties or their pairing matrices. At every higher $r$ retain both factors' terminal matrices as lower equations. This proves exactly the stopping and isogeny descent of PSplit §6 under the weaker assumptions here.
