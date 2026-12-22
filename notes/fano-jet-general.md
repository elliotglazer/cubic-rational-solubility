# The path calculation for a general residual module

Extension of fano-jet.md, for audit. Here the splitting field $L/k$ can have degree divisible by three and a nontrivial linear action on the first layer. In particular the new formulas control ordinary higher pairings between mobile classes. They do **not** see a cocycle inflated from the linear action.

## 1. Inputs and result

Use the CM convention, scalar twists, signs, Tate lattices and coefficient pairing $\beta$ of fano-jet §1, but now let $L/k$ be a finite Galois extension splitting $M$ and containing $\mu_3$. Write $G=\operatorname{Gal}(L/k)$ and $\rho_s$ for the action on $M_s$. Keep a finite set $S$ as there with all the standard bad places and trivial scalar class group modulo three over $L$.

Suppose there is an element $\delta\in G_L$ acting as the **scalar** $\sigma=1+\lambda+\cdots$ of order three on the old Tate lattices. We require the element to be a fixed product of powers of chosen tame inertia generators over old scalar ramification sites where the untwisted model was good. They may be chosen at different places of $L$. Thus its evaluation on every old scalar character of $G_L$ has a column $h$ supported on those places and unramified there, as in fano-higher §5. In particular every $g h$ pairs to zero against every $g'h$ in the local alternating form. More generally one may take such a product modulo any fixed finite cochain data used here, retaining this common scalar column and the specified Tate action to the required precision. Include the ramification of every fixed auxiliary representation in the old set.

Choose a finite list of residual Selmer representatives $x$ of either sign vanishing on $\delta$, with actual Kummer lifts through length $n\ge2$. For $x$ of sign $s$ restrict the requested output to residual dual Selmer tests $y$ of sign $s\chi^{n+1}$ vanishing on $\delta$. No gauge assumption on other residual classes is needed. The scalar change preserves the residual Selmer spaces in both signs with unchanged old localizations, and **literally** preserves every representative vanishing on $\delta$. It is locally cubic throughout $S$, supported on completely split good primes.

At the last obstruction grade one can prescribe the values of any system of linear functionals independent on the span of
$$
         (x,y)\ \longmapsto\ 
         \beta(x(g),y(g'))+(-1)^{n-2}\beta(x(g'),y(g)),
                             \qquad g,g'\in G_L.                 \tag{1}
$$
The normalization is as in fano-jet. One can simultaneously ask to preserve selected earlier obstruction outputs, including nonzero ones, if the initial selection realizes these earlier outputs. The calculation works by the same binary extraction on the difference from that initial selection. We specify below how the output is interpreted in the presence of residual classes locally zero everywhere.

The nontrivial changes from fano-jet are these. Keep all old local equations. Use balanced combinations of fresh sources in place of the individual symbols. The inverse on the leading equations can be quadratic, rather than affine, in the parameters. Its additional terms are constant across the sites of a block. They cannot feed into the top mixed coefficient.

## 2. Physical blocks with constant column

A physical prime here is a prime of $k$ split completely in $L$, with a distinguished place and transported places indexed by $g\in G$. At every distinguished place the old Frobenius acts as $\delta$ on fixed data, including the old scalar characters, the needed Tate precision with one extra layer, and the old Selmer representatives. We will multiply it by commutators fixing all these data. Use the old columns $g h$ at the transported places, and the local sign $\chi(g)$ in the invariant. Write $B_{q,g}$ for the scalar source on $G_L$ of residue one at this transported place and old localization $g h$. It is unramified elsewhere off $S$, and is unique by fano-interpolation §3. Use a distinguished generator $\tau_q$ of tame inertia. All the old columns are mutually orthogonal, so the raw source matrix $C$ of Frobenius readings equals its centered version and is self-adjoint for the signed diagonal pairing.

Use binary blocks $b$, with one input $a_b\in\{0,1\}$ per block. Each block has a number of physical primes divisible by three, paired into duplicate pairs. Different blocks have zero mutual source readings. Within a block take $C$ zero on the subspace of vectors equal on the two members of each pair and preserving its complementary antidiagonal subspace. We require $1-C$ invertible on the whole regular coefficient module. The same then holds on all the represented modules.

Here are the details for the unknown self blocks. Use the selection argument of fano-interpolation §5 separately in each block, prescribing finitely many subtypes for the symbol requirements of §4. Within each subtype take a sufficiently large number $r$ of duplicate pairs, greater than the order of $G$, with counts modulo three as in §4, all with a single self color modulo scalar identity. On the paired antidiagonal take the already determined doubled self representative plus a symmetric scalar matrix of irreducible characteristic polynomial of degree $r$, as in that section. This makes $1-C$ invertible, since the other summand on the regular module has no eigenvalue of degree $r$. Use zero between subtypes. The paired diagonal is zero. In physical coordinates the self blocks are therefore correct modulo scalar, since the factor of two in the antidiagonal representative is canceled on returning to physical coordinates. The remaining scalar is fixed by the choice of local Frobenius lift via the tame generator. Conjugate choices change this scalar at all the associated places together. The pair selection costs only finitely many primes of each subtype, with the argument there independent of unknown self colors. No primes with different old scalar columns are needed.

Write $B_q(m)$ for the global source downstairs obtained by corestricting $B_{q,1}\otimes m$ in the relevant sign of $M$. Its residue at the distinguished place is $m$, and all its old localizations have the same column $Z(m)$ independent of $q$. On restriction to $L$ it has source coefficients $\rho_s(g)m$ at the respective transported places. Let $C_{s,b}$ be the represented matrix of their readings at distinguished Frobenii, and write $P_{s,b}=1-C_{s,b}$. In both signs the represented matrix vanishes on paired diagonals, and $P_{s,b}$ is invertible. Consequently an array constant across a block is unchanged by $P_{s,b}^{-1}$ and has zero total old output.

The scalar twisting class $A_b$ is the sum over physical primes of the same corestrictions with coefficient $\chi$ and $m=1$. Thus it is locally trivial on $S$, has residue one at each physical prime in the block and has zero Frobenius readings there and at all the other blocks. At a physical site the old Tate action of Frobenius is $\sigma$, and the new action of the tame generator is $\sigma^{a_b}$. This gives the exact local Kummer equation
$$
                      X(\tau_q)=a_b X(F_q)                      \tag{2}
$$
at each stage by fano-jet §3. Old scalar twists locally trivial in cohomology are transported by local cube roots.

For the residual Selmer calculation write a global character as an old cocycle plus source residues $m_q$. This is possible by the corestriction construction and the inertia sequence. If the old representative is $z$, its Frobenius readings are constant, all $z(\delta)$. Equation (2) in an active block thus gives $m_q=z(\delta)$ by the properties of $P_{s,b}$. Inactive blocks have zero residues. Hence the correction has zero old localization. This proves the assertions about ordinary Selmers, including literal preservation of the classes vanishing on $\delta$. Torsion Kummers continue to the corresponding torsion Kummers by the scalar change. A residual class strictly zero at the old places is zero on the gauge inertias, hence also at the fresh places, and extends strictly.

## 3. Balanced arrays and symbols

In block $b$ write $V_b$ for the scalar arrays on all pairs $(q,g)$ in this block and $D_b$ for the subspace satisfying
$$
                         \sum_{q\in b} v_{q,g}=0
                                    \quad\text{for each }g.
$$
Call $D_b$ the balanced subspace. Its annihilator for the signed dot product consists exactly of arrays constant across the block, separately for each $g$, and these arrays themselves belong to $D_b$. For $v\in D_b$ write $B(v)=\sum v_{q,g} B_{q,g}$ on $G_L$. It vanishes identically at all old places. It vanishes also at every other block by the zero cross readings. The restriction of $A_b$ has the constant balanced coefficients $\chi(g)$.

For an old gauged character $z$ restricted to $G_L$ or for a source $B(w)$ from a different block, take a primitive $L(v,z)$ over $L$ with
$$
                        dL(v,z)=-B(v)\cup z .
$$
It can be taken unramified off $S$ and the blocks in the two arguments. In fact the cup vanishes locally at every place by the support and vanishing statements above and the zero gauged readings at the fresh primes. The degree-two local-global injection over $L$ holds by the $S$-class group condition. Use linear choices on bases.

For distinct blocks and $u,v,w$ in their respective balanced spaces define
$$
 \begin{aligned}
 T(u,v;z)&=\sum_{q,g}\chi(g)u_{q,g}L(v,z)(F_{q,g}),\\
 T(u,v,w)&=\sum_{q,g}\chi(g)u_{q,g}L(v,B(w))(F_{q,g}),
 \end{aligned}                                                    \tag{3}
$$
where $z$ in the first line is old and the sum is over the block of $u$. Changing the primitive by a character does not change these evaluations. After subtracting its source characters at the other blocks, the only possible remaining change is an old character. Its evaluations at the transported Frobenii in the displayed block are constant across the physical primes for each $g$, hence give zero. There is no need to normalize the primitive at an old place. The same reciprocity cocycle as in fano-jet §5 makes $T(u,v;z)$ skew in the array arguments and the triple alternating. In this calculation the products at old places vanish because the relevant source arrays are balanced. Internal Frobenius readings of a source within its own block do not matter: the primitive of the other arguments is unramified there.

Balanced arrays are essential. A primitive on the separate coordinates of an unbalanced array need not exist, since the corresponding old source column may give a nonzero local cup product.

## 4. Realizing path tensors

Take $n$ blocks $P_0,\ldots,P_{n-1}$ and $n-1$ blocks $Q_1,\ldots,Q_{n-1}$ per path, with all their physical primes as in §2. On each $P$ choose an array $e$ of physical weights equal to one on one duplicate pair and zero elsewhere. Thus its coordinate sum is two. On each $Q$ choose physical weights $u$ equal to one on one pair, minus one on a second pair and zero elsewhere. Thus $u$ is balanced and $u^tu=4=1$ in the field. Use the corresponding weights as subtypes in the physical selection.

Prescribe the following formal templates on the distinguished orientations in (3). The notation $T_{i,j}$ and $T_{i,j,l}$ denotes **coefficients of a template tensor**, always restricted to balanced arguments. It does not refer to primitives of individual coordinates.
$$
 \begin{aligned}
 T_{i,j}(z)&=u_i e_j z(g_0)
                         &&i\in Q_1,\ j\in P_0,\\
 T_{i,j}(z)&=u_i e_j z(g_1)
                         &&i\in Q_{n-1},\ j\in P_{n-1},\\
 T_{i,j,l}&=u_i e_j u_l
                         &&i\in Q_{b+1},\ j\in P_b,\ l\in Q_b,\ 
                                                1\le b\le n-2 .
 \end{aligned}                                                     \tag{4}
$$
Here $g_0,g_1\in G_L$. Impose the alternating exchanges, zero on all other freely specified slots, and zero for mixed orientations. For simultaneous translation to the same $g$-orientation use the conjugate prescription, with the local sign from (3). In particular the values at the distinguished orientations have no group multiplier.

To see that these are available, construct the blocks one at a time. For the newest block put it first by the exchanges. Choose its distinguished Frobenius equal to $\delta$ on all old data, also reading that element on all previous sources and primitives of balanced combinations. This has zero previous source readings since the old source columns are unramified on the inertias in $\delta$. Its baseline primitive readings, being constant, disappear on balanced contraction.

To add a pair entry at a distinguished earlier place $i$, multiply by a commutator of its tame generator and the prescribed element $g_0$ or $g_1$ in $G_L$, adjusted on all previous source values to zero by inertia. To add a triple entry use a commutator of the two previous distinguished tame generators. On the primitives just described the changes are the alternating products of readings from their differential equations. The commutators fix every old field and every source character. By linearity this realizes the templates for all previous balanced arguments, including zero on mixed orientations. Conjugation gives the translated readings, since additive restrictions of the old cocycles to $G_L$ transform via the indicated representation. Canonical choices of primitives invariant under $G$ are unnecessary. Differences are characters whose evaluations disappear in the balanced contraction.

When constructing the vertices of this one block, one can simultaneously choose arbitrary within-block cross readings against earlier vertices of the **same** block by inertia there. All previously prescribed primitive fields are unramified at these sites. Consequently the self-color selection in §2 applies with the indicated subtypes. An individual pair of weights one and the other weights zero can be realized by taking one duplicate pair of that subtype and then padding the **entire** antidiagonal array, as follows if the number of vertices of a given subtype would otherwise be too small. In each subtype take a large number of pairs congruent to the required count modulo three. For zero weight make the total number of pairs in the block divisible by three. The sums and squared sums in (4) are unchanged modulo three. The irreducible-polynomial padding within each subtype only needs the size to exceed $|G|$. This is the version of the selection we use.

## 5. Old and new residual equations

The unrestricted old cohomology can have strict kernels. The following choice of outputs handles that case. Work over $k$ at the finite precision of fano-jet §4, keeping the full old projected local equations **at every old place**. At each grade use actual local cocycles representing the residual Kummer subgroup, including the coboundaries. Lift their basis compatibly by choices of points and divisions. No restriction to $L$ is needed or appropriate in defining these equations.

Even and odd parities can be lifted separately with the $\mathbf Z_3$-linear convention of fano-jet. For the local projection choose a basis of the space of degree-one cochains extending the indicated Kummer cocycles, with the residual cocycles a sub-basis. Project onto the quotient of the latter by Kummers, killing the chosen lifted Kummer cochains. This is exact on actual cocycles through every height. Indeed a Kummer cocycle with zero first layer, divided by $\lambda$, is a Kummer cocycle in the next parity since the smaller torsion injects into the same local abelian variety. Subtract the basis lifts and argue inductively. Conversely the same subtraction proves membership from vanishing of all the projected discrepancies. Twists locally cubic at old sites are identified by the local scalar transport using cube roots fixed independently on each block.

For the global degree-two equation use two projections of $d_a X$:

1. the selected projection to residual coboundaries as in fano-jet §4;
2. a complementary projection to the residual classes locally zero at all allowed places, extended using any linear splittings and vanishing on all residual coboundaries.

The second is a new obstruction coordinate of **fixed dimension**. In fact this strict degree-two space is dual by Poitou–Tate to the strict kernel in degree one with dual coefficients. That kernel stays exactly the old strict kernel: its restriction upstairs factors through scalar characters trivial at $S$ and unramified everywhere, hence zero. It is therefore inflated and vanishes at the split fresh places; conversely a strict class after enlargement is unramified at the added sites. In the first erroneous grade the global differential represents a strict degree-two class before these two projections are applied. This follows as in fano-jet from the actual local lifting property everywhere in the preceding grade, including (2) at the fresh sites. Thus when the two projections vanish we have an actual cocycle in this grade. The old local error is then a genuine residual Kummer discrepancy and the old projected equations suffice, as before.

The ordinary obstruction pairings on the chosen gauged tests can be read in **fixed** old coordinates, even if the strict degree-two error at the final stage does not vanish. Here are details. Use representatives for the strict classes inflated from the old global group. Inflation is injective on old degree two, since if an old class becomes a differential of a cochain after enlargement, the cochain's new inertia readings can be removed by the global sources $B_q(m)$ and it descends. Equivalently the localization sequence has surjective unrestricted residue map in degree one. Strict classes remain strict since at good new places unramified degree two vanishes; equality follows by the dimension argument above. Choose the projection to coboundaries in 1 to vanish on these fixed representatives. In the first error grade, after solving the selected equations, the actual differential is therefore a linear combination of the chosen strict representatives.

Fix for each of them local primitives at $S$ and a global primitive of its cup with each chosen old test $y$, using the old allowed group of cohomological dimension two at three. These compute the fixed correction of the projected old local discrepancy in the Poitou–Tate formula: subtract the chosen local primitive of the differential before projecting the local discrepancy, and include the invariant sum of the chosen primitives. The correction depends linearly only on the strict coordinates and on the fixed old test. At the new places the test is literally zero and the global primitive is unramified. More explicitly a local correction of the approximating $X$ by the last layer with those primitive values makes it an actual local cocycle. Its preceding layers are still Kummer, so the projected discrepancy really is its Kummer error in the last layer. Under the local scalar transports only the residual actions occur in this correction. There is no correction of a fresh-site pairing. This gives a fixed linear interpretation of the error coordinates on the desired tests irrespective of the number of blocks. No division by $[L:k]$ is used.

For the ordinary old local equations select the image of the old global 1-cocycles, leaving a complementary cokernel of fixed size; it includes the nonstrict dual tests by local duality. Use coordinates paired directly with a basis of those tests modulo strict ones. Include (2) among the selected equations at **all** physical primes.

Here is the leading inverse. Given right hand sides, first solve the projected global coboundary equation by a fixed complement and call the result $Y$. Write $r_q$ for the given right hand side of (2). Correct (2) provisionally by source arrays with residue
$$
 m_b^0=(1-a_b C_{s,b})^{-1}
            \left(r_b-Y(\tau_b)+a_b Y(F_b)\right),                \tag{5}
$$
with $s$ the correcting grade. The inverse is $1$ or $P_{s,b}^{-1}$; hence (5) is affine in $a_b$. Correct the selected old local coordinates by a fixed linear right inverse on **old** 1-cocycles, using the original old right hand sides minus the old outputs of $Y$ and of (5). Call this old correction $X_{\mathrm{old}}$. Finally add source residues
$$
                         a_b X_{\mathrm{old}}(\delta)\,\mathbf1_b
                                                               \tag{6}
$$
in each block. This solves (2) for the additional old term and has zero output on $S$. Consequently the inverse is exact on the selected coordinates. The new feature is that (6) can be quadratic in the binary inputs. Every term of degree two here is a **constant** source array.

Use the same triangular inverse on lifted cochain modules. We detail a convenient choice to prevent integral carries in (6). Choose lifts of the old correcting cocycles as cochains with exactly constant evaluations on the fresh Frobenii, and zero fresh inertias. For the source representatives choose the indicated inertias and Frobenius matrices which are lifts of the $C_{s,b}$ killing the paired diagonal exactly. These raw lifts are possible on the cochain spaces: prescribe the finitely many evaluations on a sufficiently fine quotient, choosing the physical primes with distinct rational residue characteristics, so Frobenius values are distinguishable by the three-adic cyclotomic character. The inertia evaluations are distinguishable by their private scalar readings.

As the lifted leading operator $D_0(a)$ keep (2) exactly. In the old local equation prescribe the source output $Z$ by a lift of the sum of the array in each block, with scalar coefficients reducing to one and summing **exactly** to zero over $\mathbf Z_3$. Such coefficients exist since each block size is divisible by three. The other parts of $D_0$ on the source representatives are zero. Choose leading lifts on the complementary cochains respecting the chosen splittings. All these prescriptions agree with the residual operators; they are required only of the artificial leading operator, not the actual equation. Thus (5)–(6) give the exact lifted right inverse $h(a)$ on the chosen cochain complement. Its only possible quadratic part takes values in the constant source arrays and factors through the old output of (5). The projected global differential and old local equations of $\Delta(a)=D(a)-D_0(a)$ raise the filtration at least one. A summand involving $j$ different inputs raises it at least $j$. This follows from the scalar multipliers and the old local transports. Its fresh components vanish identically. Use formula (5) of fano-jet §4 for the corrected cochain and retain the unselected old and strict obstruction coordinates.

## 6. The obstruction degree despite the quadratic feedback

Expand functions of the binary inputs uniquely as multilinear functions, so the coefficient at a subset $I$ is the inclusion-exclusion difference at zero. Say that a cochain family has bound $2r$ in grade $r$ if modulo $\lambda^{r+1}$ no more than $2r$ distinct inputs occur per term. A coefficient with $|I|=2r$ is then divisible by $\lambda^r$ and has a well-defined symbol on this associated graded piece. We claim:
 
1. The corrected cochains have bound $2r$ in every grade $r\ge1$.
2. Their symbols on $2r$ inputs for $r\ge1$ are **balanced source arrays**. Modulo constant arrays they are exactly the paths (8)–(9) of fano-jet on the distinguished orientations with the templates (4).
3. The unselected coordinates have bound $2r-1$ in every grade $r\ge1$. On the requested gauged tests their top symbols are the terminal path formula (10) of fano-jet.

We verify the claims by the geometric inversion of fano-jet §4. The only initial fresh errors are on the fixed old starting lift, have positive filtration and depend on at most their own block variable. Applied to these, (5) uses only that one variable, and (6) gives at most two, the two-variable part consisting only of constant arrays. Their direct unselected outputs have at most one input per summand. The other initial errors of positive weight have the same bounds as an application of $\Delta$.

On any input with 1–2 above, applying $\Delta$ gives bound $2r-1$ in grade $r$ by the filtration estimate. Its top term can only be a weight-one change at one fresh block $b$ applied to the preceding top input $z$, with **all** block indices distinct. Here $z$ is either $x$ or a balanced source from earlier blocks. On the global equation the change is the projection of
$$
                              A_b\cup z.                          \tag{7}
$$
On an old local equation a local primitive $c_v$ of $A_b$ acts by the corresponding correction $c_v z$. In particular the cochain chosen at this stage for the global lift solves $dY=-A_b\cup z$ exactly on this symbol. Indeed $A_b$ is a corestriction of the balanced array supported on all distinguished places in $b$ with coefficients one. Its cup with $z$ is a coboundary by the projection formula applied to the upstairs primitive with that balanced array. This works also when $z$ is an old gauged class. Hence the global projected correction gives a true primitive, and there is no strict degree-two input on this symbol.

For a fresh block $c$ not yet used, the variable part of (5) applied to this top input is $a_c$ times the array of Frobenius readings of that primitive with the old and accidental inertia terms removed, acted on by $P_{s,c}^{-1}$. Explicitly the variable coefficient in (5) when $r_c=0$ is
$$
               P_{s,c}^{-1}\left(Y(F_c)-C_{s,c}Y(\tau_c)\right).
                                                               \tag{8}
$$
Its restriction upstairs, before the inverse, coincides modulo arrays constant across $c$ with the readings of the primitive in (3) for $A_b|_L$ and $z|_L$.

For this comparison the upstairs primitive can be taken unramified outside the earlier arguments and $S$. Its difference from $Y|_L$ is a character. Subtract the accidental inertia characters by the sources, which is exactly the subtraction in (8) on the block being read, since all other cross blocks are zero. The remaining old character gives constant values there. To justify the represented matrix in this subtraction, the primitive on $k$ has differential (7) up to sign. Both arguments vanish on inertias of the as yet unused block, so its inertia values there conjugate exactly by the indicated residual action. Thus (3) determines the resulting array up to constants by testing all balanced vectors, in particular those supported on the distinguished orientations alone.

The templates imply that, modulo constants, the readings in (8) belong to the paired diagonal with total sum zero. Indeed the differential slot contracts with a constant array. In a pair template this slot can only be $P$, leaving the zero-sum $u$ on $Q$. In a triple the differential slot must again be $P$; the previous source then contracts with one of the $u$'s, leaving the other $u$ on the new $Q$. Pairing against a constant previous source gives zero. These statements apply on the distinguished orientation because all mixed templates vanish. Since the paired diagonal is fixed by $P_{s,c}^{-1}$, the same assertions hold after the inverse. Consequently (8) is **balanced** on every term with $2r$ distinct indices. Its old output vanishes in the associated grade.

It follows that $X_{\mathrm{old}}$ in §5 has bound $2r-1$ at each grade, even with the old output of (5) included. The additional term (6) has bound $2r$, and its top symbol is a constant array as claimed. This proves 1–2 inductively including the initialization above. In particular no unseen weight contribution from a quadratic inverse can pass this bound: a putative term of degree $2r+1$ would use the old output of (8) on $2r$ distinct indices, which was just shown to vanish. Higher-filtration remnants of this cancellation satisfy the bound with slack. The same reasoning shows the bound $2r-1$ for unselected outputs. All preceding estimates are for multilinear coefficients in the filtered modules, before reduction to digits.

## 7. The terminal expression

To read the top term at a gauged test $y$, the output on $S$ of **every** source has pair sum zero against $y$, by the projection formula and the equation $y(\delta)=0$. This applies even to outputs of degree $2n-1$ coming from terms below the leading symbols in (8). Old global cocycles also contribute zero. The strict correction in §5 sees nothing at this weight since (7) is a global coboundary on each leading summand. Thus we may compute directly with a primitive $Y$ of the negative of (7) at the final stage.

The last input $z$ is a balanced source. Consequently $\beta(z\cup y)$ has a global primitive $P$ with $dP=-\beta(z\cup y)$ by the projection formula: $z$ is the corestriction of the upstairs array on the distinguished places alone and this array is balanced. One may use the actual corestriction representatives of the global source cochains in the linear inverse. A choice differing by a coboundary makes no change. For the latter assertion, if $z$ is altered by $d m$, change $Y$ by $A_b m$ in cup notation; its old discrepancy changes by $d(c_v m)$ there, while the primitive $P$ changes by $-\beta(m\cup y)$ and the latter vanishes at the fresh places.

The cochain
$$
                   \beta(Y\cup y)+ A_b\cup P
$$
is closed. At an old place the local discrepancy from the scalar transport is measured by $Y+c_v z$, for $d c_v=A_b$. The difference of its cup with $y$ from the displayed cochain is a coboundary by the equation for $P$. Thus reciprocity identifies the top entry, up to the common unit, with the sum of the $P(F_q)$ at the **distinguished** places of $b$. Here $P$ can be chosen unramified at $b$ since it only uses previous arguments. All fresh $y$ values are zero; the only other contributions vanish by unramifiedness.

On restriction to $L$ this is exactly (3) with first argument constant one on the distinguished orientation and zero on the others. The difference of primitives disappears against this balanced array. There is no factor of $[L:k]$ in the calculation because we evaluate upstairs only at the single chosen place over each completely split prime. Only the distinguished-orientation coefficients in (4) now enter. A constant array in the source slot gives zero by the two-slot template: either that slot or the differential slot is a $Q$ contracted against the all-ones vector. The ordinary path formula therefore holds with no correction from (6).

As in fano-jet §7 the only contributing paths are the full traversals in the two orientations of the path. The $P$ weights contract with the constant differential slots to give a nonzero sum in every occurrence. Every internal $Q$ contracts $u$ with itself and gives a nonzero squared sum. Reversing the path changes the sign on each of the $n-2$ triples. This gives exactly (1) up to a common unit. This proves 3 in §6 and the top mixed formula.

Finally apply the binary argument of fano-jet §8 to disjoint paths providing a basis of the requested output. The selected coordinates of the top error are interpreted as the fixed obstruction functionals of §5, and all the old and strict coordinates of **every earlier error** are required to be zero. Alternatively one may specify the earlier joint outputs relative to a given starting value for auxiliary classes computed to lower precision. All lower tests are functions of boundedly many variables per additive summand, and the number of output coordinates is independent of the supply of paths. Thus the lower indicator has a uniform positive mean since it holds at the origin. The top Fourier argument applies unchanged. This concludes the proposed generalization.

## 8. Limit of the calculation

A representative vanishing on $G_L$ is absent from (1). The construction makes no claim of controlling its entries by this top term. In particular one cannot replace $G_L$ by the positive-sign group simply by choosing commutator partners outside $G_L$: the commutator of such an element with an inertia on a previous source generally already changes the raw cross matrix. This would destroy the independent-block inverse used above.
