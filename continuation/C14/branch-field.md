# A degree-27 paired family carrying the second additive field

This is a proposed extension of C18/two-points.md and C18/one-prime.md. The local requirements of C14/paired-graph.md §4 are kept at the active places. The purpose is to allow arbitrarily many additional middle tests without a corresponding set of missing plane directions. The arithmetic application uses ordinary Schinzel at two successive stages and the same finiteness and descent assumptions. The construction of the parameter family in §§1–2 does not use those conjectures.

## 1. A split auxiliary extension

Let $C/k$ be a smooth projective geometrically integral curve over a number field with $P\in C(k)$. Fix a finite set $S$ of places, including the archimedean ones if desired, with neighbourhoods of $P$ in $C(k_v)$. There exist closed points $Q$ of arbitrarily large degree $N\equiv1\bmod 6$, outside any prescribed proper closed subset, such that $k(Q)$ splits completely at $S$ and every conjugate there belongs to the prescribed neighbourhood. One can require $k(Q)$ disjoint from a fixed finite extension of $k$.

Here is a proof with the local splitting condition made explicit. Write $g$ for the genus, $J$ for the Jacobian and $i(R)=[R-P]$. At each $v$, choose $g$ nearby distinct rational points $R_{v,1},\ldots,R_{v,g}$ at which the differential of the sum of the maps $i$ is invertible. Indeed the transpose evaluates the regular differentials, and a nonzero differential cannot vanish at all points in an open neighbourhood. Choose the points successively to decrease the dimension of the common kernel. This argument includes real and complex places.

Put $a_v=\sum i(R_{v,j})$. In the compact group $\prod_{v\in S} J(k_v)$ there are arbitrarily large positive multiples $m$ of six with $(m a_v)_v$ arbitrarily near zero. This follows by applying a finite covering by small balls to the sequence of multiples of $6(a_v)_v$ and taking differences of arbitrarily distant indices. Start locally with $P$ and $m$ copies of the chosen $g$-tuple. Adjust one tuple by the local inverse function theorem to obtain total Abel sum zero. With $m$ large there are at least three other invertible tuples. The resulting fibre of the sum map is smooth there and allows the points to be made pairwise distinct, still in the prescribed neighbourhood. For each equality of two coordinates, move just one of them while compensating by an invertible tuple disjoint from both. Thus the equality has empty interior in a small smooth patch where the reserved tuples stay invertible. Avoid all the equalities at once. This gives a split reduced divisor in $|NP|$ at every $v$, with $N=1+mg$. For genus zero, use any large $N\equiv1\bmod6$ and arbitrary nearby distinct points. The splitting and neighbourhood requirements are open in $|NP|(k_v)$ by simplicity of the zeros.

For completeness one may force the global divisor to be a single closed point without invoking any irreducibility specialization theorem. For this fixed large $N$, Riemann–Roch gives $f$ with pole divisor exactly $NP$. Choose a new finite place $w$ of good reduction for the curve, $P$, the complete linear system and the section $f$, unramified in the fixed Galois closure from which disjointness is desired. In the linear system $|NP|$ use the local section $1+\varpi_w f$, with $\varpi_w$ a uniformizer. Its reduction vanishes only at $P$. In a local coordinate $u$ at $P$ the equation is
$$
                       u^N+\varpi_w A(u)=0,\qquad A(0)\ \text{a unit}.
$$
All its zeros therefore have $w$-valuation $1/N$ in this coordinate. The same holds in a sufficiently small ball of sections, by keeping the reduction and the constant term modulo $\varpi_w^2$. Consequently the degree-$N$ divisor is irreducible and totally ramified over $k_w$. Approximate all these sections simultaneously in the projective linear system by weak approximation over $k$. The resulting field is totally ramified at $w$, hence disjoint from the prescribed Galois closure by unramifiedness there. Taking $N$ large excludes the finitely many forbidden points. This proves the assertion.

## 2. The family

Let $k$ be the preliminary field, $\alpha,\beta$ independent additive characters, $J_\alpha,J_\beta$ their cyclic cubic fields, and $L_y$ the nonnormal cubic attached to the nonzero odd class $y$. Put $M=L_y J_\alpha$, $M'=M J_\beta$. Their degrees over $k$ are nine and twenty-seven respectively, by the sign and character independence. Let $U\subset M$ denote the ternary linear space of C18/two-points.md. The nine embeddings of $M$ restrict to pairwise nonproportional linear forms on $U$. Fix $z_0\in U\setminus\{0\}$ and put $V=z_0^{-1}U$, a ternary space containing 1.

For $X\in M'$ write $e_j(X)$ for the elementary symmetric polynomials of the three conjugates over $M$. Consider the affine $k$-variety in the 27-dimensional vector space $M'$ defined by
$$
                              e_j(X)\in V\qquad (1\le j\le3).
$$
At any generator $X_0\in J_\beta$ it has a $k$-point, since all three coefficients are then in $k$. Over the algebraic closure the map to the three coefficients in each of the nine triples of coordinates has invertible differential there, with determinant a Vandermonde product of the distinct $\beta$-conjugates. Thus the variety is smooth of dimension nine at $X_0$.

The tangent vector $v\in V\subset M'$ gives a common translation of the three roots in each triple, so belongs to this tangent space. Choose $v$ with pairwise distinct values at the nine embeddings of $M$. This avoids finitely many proper subspaces by the nonproportionality above. Cut by eight affine linear equations through $X_0$ over $k$, independent on the tangent space, with remaining tangent line $kv$. There is a unique geometric component through the resulting smooth point. It is a curve defined over $k$. On it the 27 coordinates of $X$ are pairwise distinct generically. Between different $\beta$-embeddings they differ already at $X_0$, and within a single $\beta$-embedding their first derivatives differ by the choice of $v$.

Apply §1 to its normalized projective closure at the point above $X_0$. Avoid the boundary, the zeros of $X$ and the finite set of coordinate coincidences. The resulting extension $k'/k$ has degree $N\equiv1\bmod6$, splits completely at all prescribed places, and gives an $X\in M'k'$ whose 27 embeddings over $k'$ are pairwise distinct. At each prescribed place all local images of $X$ can be made arbitrarily close to $X_0$. Continue to denote the base changes by the same letters. Then
$$
 \boxed{\quad z(T)=z_0 N_{M'/M}(1+TX)\in U[T],\qquad
 \frac{N_{M/k'}z(T)}{N_{M/k'}z_0}=N_{M'/k'}(1+TX).\quad}       \tag{1}
$$
The first assertion follows coefficient by coefficient from the three equations defining the variety. In particular this gives a paired family with precisely one degree-27 orbit of simple branches for its scalar twist, with branch field $M'$. The two ordered divisions, including that of the difference, retain all the precision of $z_0$ at the prescribed places by taking $T$ sufficiently small there.

For the auxiliary negative prime $q_0$ used in C23/artin.md, first choose $X_0$ after $q_0$, with its three coordinates distinct nonzero residues there. This is possible by weak approximation if $q_0$ splits $J_\beta$ and its residue field has more than three elements. Include $q_0$ in §1. Across different $\beta$-sheets every ratio difference $1-X_\ell/X_j$ is then a unit at every place over $q_0$. No separation modulo $q_0$ of entries in a single sheet is needed.


## 3. Preliminary scalar and first change of field

Here are explicit sufficient input hypotheses for the application. Use the signed setup, common frame and two active split copies of C14/paired-graph.md §4, with its same two different ordered local choices of $y$. Use the notation of that note from now on, in particular $U$ now denotes the direct sum of additive local cohomologies, distinct from the ternary parameter space of §§1–2. We require the old scalar and threefold comparisons, and
$$
 \begin{gathered}
 FD\subset\Pi,\qquad \Xi\subset FD,\qquad
 G=\pi_e(L\cap(U^*\oplus FD)),\qquad T=\pi_e L,\\
 P=\Pi/FD,\qquad p=\dim P,\qquad
                 C:P\xrightarrow{\sim}T/G,\\
 \alpha,\beta\in D,\qquad \alpha(G)=\beta(G)=0,\qquad
 y\in D^\perp\cap G,\qquad
                  \beta_v\in G_v\text{ in split coordinates}.       \tag{2}
 \end{gathered}
$$
The isomorphism in the second line is a consequence of the first line. At the split places, $\beta_v$ on the last line is regarded as an odd character. Require the following ordinary ranks.
* On the projected inputs the four plane evaluations by $\tau,y$ have joint rank three. Denote their kernel by $P_0$. Require $\beta$ nonzero on $P_0$ via $C$.
* The classes $[\sigma],[y],C(f\beta),C(g\beta)$ are independent modulo $E$, where $\sigma=\tau+\rho$. Use the normalization $C(f\alpha)=-[\sigma]$, $g\alpha$ pure.
* The prescribed $y$ is independent of $\tau,\rho,b$. Here $\rho\ne0$ and $b$ may be a multiple of $\rho$.

These requirements hold for the ordinary $f$-inputs and the two active exceptional sites of C14/paired-graph.md §4 before the missing-plane donors, provided other summands give direct first conditions or satisfy (2) and preserve the ranks. At a tame coupled place $G_v$ contains the ramified line by the middle of $t_e$; both $\beta$ and $y$ belong to that line. At the two exceptional places it contains the unramified line. At the stated ramified-$\alpha$ wild places the inner intersection contains the unramified line, which contains $\beta$ in the adjusted frame and contains $y$ after the split identification. With these inputs only $f\tau,fy,gy$ are nontrivial on $P$, and $gy$ detects just the first active copy. The second copy is in $P_0$ and is detected by $\beta$. For the other ranks the ramified-$\alpha$ wild summand and a tame coupled summand of nonzero slope suffice as in that reference. An alternative is two distinct tame slopes $r_j$ with $y_j/\tau_j$ distinct. Indeed $C(f\beta)=-r_j[\sigma]$ there, and subtraction between the two exceptional copies first eliminates $y$ from any relation. If $\alpha,\beta$ descend to independent characters of $\mathbf Q$, both unramified at three, and all ramification of $\beta$ away from three is supported on tame coupled inertia of $\alpha$, at least two such slopes occur. Otherwise one nonzero combination would be everywhere unramified over $\mathbf Q$. The two signs of the scalar at each coupled place furnished by C29/tame.md allow distinct $y_j/\tau_j$, since the options are $r_j\pm b(I_j)/\alpha(I_j)$.

Assume the local degree schedule with the ordinary summands and no missing-plane donors permits
$$
                           d_E=d_B=1.                             \tag{3}
$$
Use an arbitrarily large number of direct supplementary primes with $\rho_j\ne0$ unramified, $\alpha=\beta=0$, $\tau_j$ ramified and $b_j=c_j\rho_j$ as in C14/result.md §2. On these take $y=0$ and the zero comparisons. Require sufficiently many $c_j=0,1$ if $b,\rho$ are independent. When $b$ is a multiple of $\rho$, its row can be suppressed throughout. Add a removable negative good ramified place as in C18/one-prime.md, accounted for in (3). The first scalar may be chosen by middlestart.tex:141–184. A final positive correcting place with lines split uses zero comparison. It may also be required to kill $\rho,b$ by the separation of the signs.

At this preliminary stage **no threefold first-group minimality is needed**. Make the local $y$ global by the Grassmann lemma with retained $\alpha,\beta$ and $\rho,b$. Namely require an additive image of dimension $w+1$, $w=\dim(U/D)$, containing $\alpha,\beta$ and annihilating $\tau,\rho,b,y$. The two retained additive rows annihilate the first three by reciprocity, and $y$ by scalar duality. There is room since the direct supplementary places make $\dim D$ arbitrarily large. The lemma supplies this image and a global $y$ with the desired localizations. At the new direct switch places $y$ is a multiple of the common scalar line, so the torsion comparison gives the needed local data as in aone.tex:944–966. The conditions (2) and the ranks persist. At this stage the extra places can have nonzero $y$.

Use the auxiliary switch of C15/paired.md §5 now, **before fixing** the ternary norm space. It sets the $\beta$ gauge to zero, with $\tau,y$ moving by the same character, using the commutator dual to $\beta,\alpha$. Its compatibility needs only the independence of $\tau,y$ modulo $\rho,b$, the constant additive rows and the local comparisons. It does not require a minimal first group. The new sites are direct and preserve (2). Rename the switched classes.

Use C18/one-prime.md §§1–2 for a preliminary paired point $z_0$ on a scalar $\tau_0$, matching the prescribed old points to the indicated precisions. The transfer in that note applies to the additive and odd groups without a dimension restriction, so $\alpha,\beta,y$ stay fixed. The preliminary prime $q_0$ is negative, of absolute degree one and sufficiently large, with $\alpha=\beta=y=\rho=b=0$ locally and $\tau_0$ ramified there. In particular $q_0$ splits $J_\beta$. The new places preserve (2) and (3), and the $\beta$ gauge stays zero since the moving terms vanish there. The new positive site of that transfer has $\rho=b=0$ by choice. This application of Schinzel only furnishes the preliminary norm vector and its scalar. It does not prescribe any further Frobenius readings.

Now apply §§1–2, including all old supports, the primes of the preliminary switches and the fixed cochain supports in the split set. The prescribed local sums repeat $N$ times, and the relevant field data remain independent. In particular the $\beta$ gauge stays zero by restriction of the closed cochain comparison. At the repeated places take all old local representatives by restriction. Outside the old supports, good unramified conditions stay good. The two indices each become $1+N(1-1)=1$, by the dimension formula in tamebalance.tex:386–399, including the archimedean terms. This explains the preliminary choice (3). The same argument gives $1+N(d-1)$ if the two preliminary indices have any common value $d\ge1$.

## 4. The scalar of the new graph

Work over $k'$. Retain $\alpha,\beta,y,\rho,b$ literally. Record the repeated old supports and enlarge by good primes for the class group conditions. Use a fresh good negative line-split site $r$ with $\alpha=\beta=0$, and change the scalar there by a nonzero valuation. This is the single equal decrement which gives $d_E=d_B=0$. For a preliminary common value $d>1$, use $1+N(d-1)$ such sites and distinguish one of them as $r$. At each, choose good primes for the polynomial in (1), with all geometric roots distinct on reduction, so $r$ is admissible for C23/artin.md. A degree-one factor exists since the negative sign fixes one sheet of $L_y$, and $\alpha,\beta$ vanish. The odd readings of $y,\rho,b$ vanish locally at these unramified negative places.

In addition use $p-4$ fresh positive direct sites $h_i$ of C23/artin.md §1, where $p$ now denotes the projected dimension **after** the extension. This count is already known since the new summands add no inputs. Prescribe ramified scalar there and use one additional positive site to correct the initial scalar by the argument of middlestart.tex:164–184, applied to the scalar **difference** from $\tau_0$, zero on the recorded old set. There is no obstruction from $\alpha,\beta$ since all the new sites split their fields. For this correction require the old line action and $y,\rho,b$ to vanish and the place to be good for (1). This is compatible with the required additive readings by the same sign separation. Units at the correcting place and the $h_i$ are free. None of the positive additions changes the indices. Denote the current scalar by $\tau$. This scalar is a preliminary target for the new graph and is not asserted at this stage to have paired points.

Every place where the scalar has changed from $\tau_0$ has $\alpha=\beta=y=\rho=b=0$. At split places of this kind the polynomial in (1) has a local root, since all three indicated fields $L_y,J_\alpha,J_\beta$ split. The same is true at the chosen negative sites by the preceding paragraph. Thus varying near a root realizes any desired scalar ratio at such a place. The graph switches below will also satisfy this property. At places without scalar change the old ordered divisions are preserved by approximation near $T=0$.


## 5. Exact graph after extension

Use $H\subset U$ for the additive image to be prescribed, $J=H^\perp$ for its odd image and $\mathcal U=H\cap E^\perp$. The numerical identities at the zero indices are
$$
                        \dim H=w,\qquad\dim E=w-p .
$$
The old hypotheses (2) and the ranks persist under repetition and all additional places in §§3–4. In particular $P$ is now the direct sum of the repeated old inputs, and $P_0$ means the kernel of the **total** four readings on this direct sum, of dimension $p-3$. A single old input from the second active copy still belongs to it and is detected by $\beta$.

Choose two additive tests $\theta_f,\theta_g$ killing $E,\sigma,y$ and dual to $C(f\beta),C(g\beta)$, possible by the rank assumption. Choose $p-4$ further tests $\mu_i$ killing $G$, whose induced functionals together with $\beta$ form a dual basis on $C(P_0)\subseteq T/G$. They kill $y,\sigma$ as these are in $G$. Initially choose all these tests on the repeated old summands outside the direct supplementary places and zero elsewhere. At each fresh $h_i$ in §4 give the tests the additional coordinates
$$
             (\mu_i)_{h_j}=\delta_{ij}\tau_{h_j},\qquad
                            (\theta_f)_{h_j}=(\theta_g)_{h_j}=0 .
$$
These coordinates lie in $D_{h_j}$ and kill $G_{h_j}=E_{h_j}$, the common line there. They do not change any of the prescribed old evaluations.

Use the direct supplementary coordinates $U_j=A_j\oplus B_j$ with $A_j=D_j$, $\sigma_j=A_j^*$, $\tau_j=B_j^*$. Extend the new tests in the $B_j$ coordinates to kill $\tau$ and $b$ when independent of $\rho$, as the two relevant rows are $1,c_j$ up to sign. Since they kill $\sigma$, they also kill $\rho$. Add disjoint private $B$ coordinates in the kernel of these rows so the new $p-2$ tests are independent modulo $D$. For instance use pairs with equal $c_j$ and opposite readings. These extensions preserve the annihilations of $E,G$ whenever required. Thus
$$
 R=\langle\alpha,\beta\rangle,\qquad
 Y=\langle R,\theta_f,\theta_g,\mu_1,\ldots,\mu_{p-4}\rangle
 \quad\text{satisfy}\quad
              \dim Y=p,\quad Y\cap D=R,\quad Y\subset E^\perp .
$$

Complete $H$ as in C14/result.md §2, using a section of $U\to W=U/D$ over $W^0=\ker(\tau,y\mid W)$, with kernel $R$ added in $D$. Prescribe the lifts on the image of $Y$ exactly as above. Require the section to annihilate $\sigma$, and $b$ if independent. Here is the verification that the free lifts suffice. With subscript $o$ omitting just the direct $A_j,B_j$ supplementary places, the readings
$$
             E_o,\quad \sigma_o,\quad b_o-\sum_j c_j B_j^*
                                  \quad\text{if needed}
$$
are jointly surjective on $U_o\oplus\bigoplus B_j$ subject to
$y_o=0,\ \tau_o+\sum_j B_j^*=0$. Indeed $y_o,\sigma_o$ are independent modulo $E_o$, and the supplementary rows $1,c_j$ are independent when needed. Modulo the image of $D_o$, the readings are already onto on $W^0$. To supply the image of $D_o$ itself, use additional vectors in the common kernel of the supplementary $B$-rows, disjoint from the prescribed inputs of $Y$, and choose their $D_o$ coordinates to cover that image. On supplementary $A$-coordinates, use rows $1,c_j$ to impose the desired annihilations. The old $E_o$-readings and these constrained supplementary readings are then jointly onto. The free supplementary $A$-coordinates complete an isomorphism $H/Y\to E^*$, since both dimensions equal $w-p$ and all prescribed $Y$-readings there are zero.

There is no dependence of the number of original supplementary places on the unknown degree $N$ in §1. Indeed $p=Np_{\rm old}$, and the dimension of the image of $D_o$ in the displayed readings is at most $N$ times its original dimension. Extra good unramified sites contribute zero to these readings on $D_o$, as do the fresh sites with $\rho=b=0$ and common direct lines. This also applies to earlier direct switch places with $y$ on the common line, and to the $h_i$. The preliminary number of supplementary places can therefore be chosen larger than twice the sum of the original two counts plus a fixed allowance for the two rows, using many of both coefficient values when necessary. On passing to $k'$ their number is multiplied by the very same $N$.

This proves
$$
                  H\cap D=R,\quad J\cap D^\perp=\langle\tau,y\rangle,
            \qquad J\cap E=0,\quad \mathcal U=Y.
$$
The subspace $\Pi\cap FH$ maps onto $P_0$ with kernel $FR$, by $FD\subset\Pi$. A plane vector in it gives a $B_P$ row precisely if its middle cost is annihilated by $Y$, since $J+E=Y^\perp$. Its middle is unique by $J\cap E=0$. The tests $\beta,\mu_i$ annihilate $G$ and their readings on $P_0$ leave no nonzero projected input. The tests $\theta_f,\theta_g$ then exclude both $f\beta,g\beta$. The exact first spaces are
$$
 \boxed{\quad
  A_E=R,\quad B_E=\langle\tau,y\rangle,\quad
  B_P=\langle t_e,(0,g\alpha)\rangle,\quad
  A_P=\langle t_f,t_g\rangle,\quad
  \mathcal U=Y.\quad}                                           \tag{4}
$$
For the $A_P$-equality use the two independent torsion rows and the zero index.

Apply grassmann:formula with additive retained rows $\alpha,\beta$ and odd retained space $\langle\rho,b,y\rangle$. The scalar $\tau$ is independent of this space, for instance by the fresh negative decrement. All graph switch primes therefore have $\alpha=\beta=y=\rho=b=0$, and can avoid the finitely many bad places for (1). At these primes the threefold and scalar use direct common lines. The prescribed $\mu_i$-values at the $h_j$ remain exact, and $\mu_i$ vanish at $r$ since $E_r$ is the full odd line. At a split old place $\mu_i\cup\beta$ has zero local class by (2) and annihilation of $G$, and it is zero at the new switch places. At nonsplit places additive degree two is zero. Thus one has primitives
$$
              dz_i=\mu_i\cup\beta,\qquad d\Theta_i=\mu_i\cup C_0
$$
over the old cochain set by the same degree-two injection and degree-three vanishing as in aone:gauge. In particular neither auxiliary term $a_i\cup\alpha$ nor $b'_i\cup y$ occurs.

## 6. The common terminal twist

Use C23/artin.md §§1–3 with (1), homogenized to $B+AX$, and the $h_i,r$ above. All required inputs have been fixed **before** the terminal operation, including the actual $\mu_i$ and their primitives. Choose the positive prime of C18/one-prime.md §1 with all old additive evaluations zero and $\rho=b=y=0$, and $\tau$ detected. This is possible by the independence just used. It splits $M'$, so variation near a local root gives the desired scalar change. At $r$ remove its ramification. Use small $A/B$ at the old places where the prescribed ordered pair is unchanged. At the remaining places with a scalar change the local-root property of §4 applies.

At each fresh split site with $\alpha=\beta=y=\rho=b=0$, the scalar ordered second letters over zero can be on the scalar line. The plane through the third letter is realized by division of the same first-kernel vectors because the normalized plane digits agree there, as in aone.tex:448–457. For a shift on $g$ beginning in the second letter the second middle discrepancy is $b=0$, and a shift on $f$ beginning in the third letter has no middle cost on the common scalar line. Thus one may take $m_v=0$. In particular no local change of sheet at the $h_i$ produces a competing change in $\mu_i\cup m_v$. At $r$ the additive tests vanish and the good unramified comparison applies. At the new negative prime they vanish by C18/one-prime.md §1, and the same direct comparison applies as in its §3. When a site stays on its preliminary scalar but is added only to control coefficients, one can always use the preliminary pair locally.

By C23/artin.md (5)–(6), the $\beta$-sheet choices at the $h_i$ independently set all the $\mu_i$ gauges to zero. This uses the Artin character of $z_i$ on $M'$, where $\beta$ vanishes. The single remaining prime is obtained by ordinary Schinzel on the degree $27[k':\mathbf Q]$ polynomial there. The old comparisons give the $\beta$ test from the preliminary step, since $y$ is unchanged and every later scalar change is at a place with $\beta=0$. The $\alpha$ test is automatic from the torsion argument in aone.tex:468–475. Both ordered points are now on this final scalar. As in C15/paired.md §5, $\beta$ is genuine by the one-dimensional scalar parity argument. The available changes $\lambda^2 f\beta,\lambda^2g\beta$ on both planes solve the two remaining $\theta$ tests without changing any $\mu_i,\alpha,\beta$ test because these annihilate $G$. Middle Poitou–Tate and (4) then give precisely the two-row conclusion of C15/paired.md §5.

This is conditional on the local and schedule assumptions in §3 and the arithmetic hypotheses stated at the beginning. The key point is that the preliminary pair must precede the field extension, and the new graph must keep $y$ fixed. A late adjustment of $y$ would change the field used for (1).


## 7. A schedule under the rational ordered local inputs

Here is a sufficient schedule for (2)–(3). It is useful to distinguish the claims using other local calculations from the numerical argument. Assume the ordered rational data of alocal.tex, with the local marked tangent comparison at the original sign-split places, the common signed frame of C29/result.md, tame inertia alternatives of scalaraway:all, the rank-one split exceptional completion of C14/paired-graph.md §4, and the usual independent additive pair over $\mathbf Q$. Use the local identifications and construction inputs of C29/tame.md, C29/exceptional.md, C29/border.md, C14/isolated.md and the ramified wild hypotheses of C14/paired-graph.md §1 when applicable. The following division into cases concerns the initial comparisons and counts, not independent proofs of those local inputs.

* At a retained tame place with $\alpha$ ramified, use the coupled comparison and the choice of either scalar sign from C29/tame.md. Both $\alpha,\beta$ are on the scalar line. With $\alpha\ne0$ unramified, the normalized inertia is trivial by the tame commutation and isotropic-line calculation in C29/reciprocity.md. The scalar can be unramified and the whole first comparison is unramified. In particular $E$ is the unramified line, $D$ is the unramified line and there is no plane input. The residual mark is unramified, so solve for the comparison on the rational lattice by Frobenius minus one. Any unramified $y$ lies in $G$.
* If $\alpha=0,\beta\ne0$, $\beta$ and $\rho$ are unramified by aone:oppaway and the second skew-digit argument in C14/result.md §3. Use two active copies of the stipulated rank-one exceptional field as before. For all other such summands take a nonzero unramified $\tau$ with $\tau+\rho\ne0$. The three torsion rows give pure unramified axes and exhaust the first space. An actual comparison with $y=0$ is given by Frobenius minus one on inertia invariants as in C29/exceptional.md §1, or on the full lattice for trivial inertia. Changing the unramified scalar does not change the rational inertia invariants. For $\alpha=\beta=0$, choose ramified $\tau$ with $\tau+\rho$ also ramified. The three torsion axes again exhaust the condition, now with middle $\langle\sigma\rangle$ and both plane lines $D=\langle\tau\rangle$. Take the zero comparison. This exhausts the retained tame split-sign cases.
* At three with ramified $\alpha$, use the original split-sign comparisons of C14/paired-graph.md §1. With unramified $\alpha$, the no-defect split-sign choices in C29/border.md §§2–4 give the needed first conditions, using two copies of $K=\mathbf Q_3(\zeta)$ in place of $K(i)$ where indicated. At a nonzero unramified $\alpha$, these choices have $E$ containing the unramified line, on which $\beta$ lies, $D=\mathscr D_K(0)$ over $K$, and pure plane $FD$. Thus the split $\beta$ requirement of (2) and annihilation of $G=E$ both follow by isotropy. The same check applies to $\alpha=0,\beta\ne0$ at the deep pair choices $C=0$, or to the isolated comparison at $\tau=\rho$ in C14/isolated.md §§2–3. When $\alpha=\beta=0$, choose $y=0$ and the zero comparison. Only the direct plane requirement and scalar index are needed there. None of these replacements needs to transport a four-letter sum in this branch, because that test never occurs.
* For all these data the ranks in §3 are as indicated there. The split exceptional summands have $E=0$, $\sigma=0$, $\beta$ in their unramified middle projection $G$, and projected inputs with ramified middle. Thus the local $\beta$-cup condition used for the $\mu_i$ and a nonzero $\beta$ reading on $P_0$ coexist.

For the degree bookkeeping start with the same copies of the original sign-extended tangent algebras as in scalardonors:schedule, of total degree $4a$ at each retained finite prime, $3\nmid a$. Use any replacements of the same degrees just specified. At the selected exceptional prime one may add three identical copies of the chosen original split local factor to the supplementary degree, using just enough of them for the two active copies and the unramified choice on the others. Alternatively take $a$ sufficiently large in advance that the retained data already contain the two identical copies. The same repetition permits any desired occurrence of the two scalar signs in the coupled data. At all retained **split-sign** summands the adjusted elliptic indices and the excess vanish by the square relation, independently of the comparison chosen.

Above three add one odd-degree completion of alocal:donors, with residue degree $l$ as large as desired. The extra adjusted elliptic contribution is $l/2$, the excess zero, the lines split, and $E$ and $FD$ give direct conditions. Use zero higher comparisons and $y=0$. Take the degree of this donor divisible by three, and use sign-split copies of the same kind for the remaining even multiples. Away from three choose the odd-degree line-split fillers in scalardonors.tex:443–455, with uniformizer twist and zero comparison. Each nonsplit filler has zero excess and negative elliptic contribution one in absolute value. Only one such filler is needed per nonsplit prime, and all further fillers can be split pairs. At split primes all fillers are neutral. For a common degree take $4a+M$, with $M$ an odd multiple of three and of the odd filler degrees, including the large odd donor itself. Thus the leftovers at three are even multiples of the donor degree. Use the option of repeating the original exceptional factor inside $4a$, so no further congruence is needed there. With one real place and the rest complex the archimedean residual elliptic contribution is $-1/2$. Weak approximation on polynomials, with a separate totally ramified auxiliary place for disjointness, realizes all these choices. The total excess is zero, and the initial common index is arbitrarily large. Good negative equal decrements give (3), with at least one such place reserved for the preliminary transfer. The direct supplementary places of §3 do not change either index.

Thus subject to the cited ordered local inputs and the ordinary comparison framework, the active exceptional branch uses only the neutral no-defect donor of alocal:donors. No independent bound on the number of coupled inputs, or prescribed number of missing $f$-directions, enters this version.

## 8. Finite checks and scope

Run `python3 -B check_branch.py` in this directory. Four split finite-field models of the ternary space verify the nonzero Vandermonde determinant and 27 distinct first-order root coordinates. Twenty-four simultaneous graph models over $\mathbf F_3$, with one, two and three repetitions of three coupled sites and two active copies, both signs of the exceptional plane ratio and both dependence options for $b,\rho$, all gave exactly (4). The largest model has $p=15$, eleven separately prescribed Artin sites and eleven extra middle tests. The script verifies both scalar and threefold intersections and the two required dual matrices. Repetition counts here test linear algebra only, not admissibility of those degrees for descent. The finite calculations do not establish the arithmetic existence of the local comparisons or any prime-value assertion.
