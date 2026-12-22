# Finite stopping by reservoirs of cyclic packet directions

Research note, 22 December 2026. This note assumes the stated *finite* packet-and-mark interpolation hypothesis. It does not infer a positive answer by varying the twist through an unbounded descent. It uses the elementary affine switch of fano-jet-affine §§1–8 also with **zero** residual affine cocycle. No visibility of a transverse digit $w_j$ is assumed.

## 1. Setting and finite input

Let $T=\chi T_3(J)$ as in fano-jet-affine, with sign $\chi\ne1$, and use both $T_+=T$ and $T_-=T\chi$, normalized scalar action $\sigma=1+\lambda\bmod\lambda^2$. Write $M_+,M_-$ for their residual modules and $\beta$ for the symmetric perfect residual pairing. Use the residual splitting field $L$ of the lines and sign, $\Gamma=\operatorname{Gal}(L/k)$, $\Gamma_0=\ker\chi$. These are the fields used for the **final switches**, even if the packet construction uses a larger splitting field. Suppose that

* $M|_{\Gamma_0}$ has a cyclic vector $h$, meaning $\operatorname{span}\{\rho(g)h:g\in\Gamma_0\}=M$. We can and do take $h$ anisotropic in the full Sylow example, though only cyclicity will matter.
* The Fano mark is an inflation $\eta$ on $\Gamma$ which is nonzero as a class. At one split good-before-twisting scalar place take normalized scalar inertia $\delta$ with action $\sigma$. The following uses actual representatives of cocycles on $G_k$. In particular $\eta(\delta)=0$.
* The ordinary residual Selmers in the two signs, modulo torsion Kummers, have odd difference of dimensions. Use finiteness, the derived pairings and their radical criteria precisely as in fano-high-derivative §1.
* There are no nonzero **negative** ordinary Selmer inflations. Positive ordinary Selmer inflations have basis $\eta$, possibly also $\theta$, and no others. They remain independent after restriction to $G_{k(\mu_3)}$. Torsion Kummers do not identify these classes. These requirements follow in the full Sylow $P$ case with stable first digit on $Z$ by fano-coupled §2 and fano-coupled-signs, including the prescribed axis places. The independence by restriction is also immediate from the index two. If $\eta$ is already Kummer we are done.

Write $C_{r,\pm}$ for the residual classes modulo torsion Kummers admitting a Selmer lift through $\lambda^{r-1}$ in the corresponding system, and $d_r$ for the variance pairing: lift through length $r-1$, test the last obstruction with the residual argument in $C_{r,(-1)^r\pm}$. Thus $d_r$ is alternating on each sign at even $r$, and gives a pairing of opposite signs at odd $r$. We use $C_r$ as the direct sum when appropriate. Local and global lift normalizations are as in fano-jet-affine.

Here is a precise finite input at **one even** $n\ge4$ on **one twist**. In §8 we give the interface to fano-jet-order. The whole description below is before our final switches.

(i) The mark has a Selmer lift through length $n+1$.

(ii) There are two large disjoint lists of retained packets, one list for each sign. On a packet in a given list, the four labels are $B_1,B_2,C_1,C_2$, each giving one copy of $M$ in $C_{n,+}$ and in $C_{n,-}$. Call that list's sign its active sign. We use a direct complement $O_{n,\pm}$ of all retained packet spaces in $C_{n,\pm}$ of dimension at most $D$ independent of the two list sizes. The residual decomposition is fixed modulo torsion, with representatives chosen linearly. Put $\eta$ and, if present in $C_n$, $\theta$ in the complement using their literal inflated representatives. The residual packet cocycles vanish at $\delta$.

(iii) For each retained $B$ label $j$ there is a word $s_j\in G_L$, a product of old tame inertia powers, with trivial action on $T$, such that on any of the residual classes in (ii) its reading is exactly the vector of that label, in either sign. This includes zero on all the classes in $O_{n,\pm}$. On the chosen two-layer reduction $\eta+\lambda\xi$ of (i), $\xi(s_j)=0$. All the inertia factors are at split scalar places, so under subsequent split twists locally trivial there the residual readings on these words, and the residual packet values at $\delta$, are preserved. For classes restricted to $G_L$, conjugating $s_j$ by $g$ gives the usual transform of the reading, since its residual action is trivial. When using just one $B$ label to move a positive inflation $\theta$ below, we understand that $\xi_\theta(s_j)=0$ as well on some two-layer lift of that inflation. There is only a bounded further loss to arrange this, as explained in §8. There is no need for this condition on the other labels.

(iv) Before our switches the two $d_n$ matrices pair the packet spaces orthogonally to the complements and to one another. On each packet in its **inactive** sign they are nonsingular. On the active sign, choose complements $M=\langle h\rangle\oplus H$ and $M=\langle c\rangle\oplus K$. The entire alternating matrix on that packet is as follows, up to nonzero scalar factors:
\[
  B_1 H\ \longleftrightarrow\ C_1 K,\qquad
  B_2 H\ \longleftrightarrow\ C_2 K,\qquad
  C_1 c\ \longleftrightarrow\ C_2 c.
\]
Each indicated pairing is perfect. The radical is precisely the two directions $B_1 h,B_2 h$. In the inactive sign use the two full perfect $B_i M,C_i M$ pairs.

(v) The numbers $a,b$ of active *directions* $B_i h$ (twice the corresponding packet counts) in signs positive and negative satisfy
\[
                         b>2D+4,\qquad a>b+2D+4 .
\]
Excess is harmless.

**Claim.** These finite conditions suffice to obtain the Fano mark as a global Kummer class on a further cubic twist. The only arguments after this input are the ordinary affine switches, finite linear algebra, and finiteness on a single final twist.

## 2. Reading mobile entries by an affine switch with zero residual origin

We record several details since a one-degree shift affects which entries can be fixed simultaneously. To measure $d_r$ by the lift of an inflated class $x$, use fano-jet-affine with the usual length $r-1$ lift and an output of multilinear degree at most $2r-3$. To measure it by a general mobile class $y$, put
\[
             X'=\lambda Y,\qquad x'=0 ,
\]
where $Y$ is a chosen lift through length $r-1$. This is a lift of the zero class through length $r$ in the sign **opposite** to that of $y$. Its affine first coordinate is $\xi'=y$. The resulting terminal output has degree at most $2r-1$. It gives exactly the ordinary obstruction for $Y$, up to the fixed identification of the correcting grades.

Indeed choose all global cochains and local lifts in the included subgroup. The grade-zero terms vanish, (6) of fano-jet-affine reduces to ordinary residual continuation (5) after multiplication by $\lambda$, and the leading correction equations are precisely those on $Y$. The local Kummer images have the preimage property by the Weil–Châtelet description. At the scalar primes this is also immediate from the graph equation. The inverse starts with $0$ in grade zero and makes no lower correction. The kernel of $\lambda^r\to\lambda^{r-1}$ in this notation refers to reducing the *precision*. Equivalently the inclusion of coefficients is $T_s/\lambda^{r-1}\hookrightarrow T_{-s}/\lambda^r$ by $\lambda$ and the next correcting coefficients are identified by that inclusion. No claim that an arbitrary extension of zero retains $Y$ is used. We explicitly carry the indicated included lift as input. Thus the relative obstruction formula, or the cup computation in fano-jet-affine, gives the assertion even before restricting to the derived radical.

At a common degree we use the same switches for all requesting lifts. For positive $g\in\Gamma_0$ and $q\in G_L$, write the test readings as
\[
 e_g(y)=(\rho(g)-1)y(\delta),\qquad
 e_q(y)=y(q)-f(q)y(\delta).
 \tag{1}
\]
The first is line 2 of the endpoint table of fano-jet-affine §1, with $g$ a transport. The second is line 3 with a splitting-kernel element as reference. Even if $q$ projects to the identity, the two uses are given different endpoint types. The input readings on $X'=\lambda Y$ are **minus** these two readings of $y$. On an actual affine input $x+\lambda\xi$ they are
\[
             d_g(x)=x(g)+(\rho(g)-1)w_x,\quad
             d_q(x)=-\xi(q)-f(q)w_x,\qquad w_x=-\xi(\delta).
 \tag{2}
\]
In particular the signs of the transporting involution need not enter (1), since we only use positive transports. For the two opposite mobile signs there is also no difference on $G_L$. If $m$ is the length of the affine input, the top variation is a common unit times
\[
           \beta(d_R,e_S)+(-1)^{m-1}\beta(d_S,e_R)
 \tag{3}
\]
for the chosen endpoint pair. The unit is nonzero and the same for all input classes at this arity with these physical probes, apart from fixed pairing conventions. Relative scalings may be absorbed by a consistent identification of each test system. In applications where one line of (3) is zero the other coefficient is always nonzero.

We invoke (3) simultaneously with preservation of any designated lower outputs, even nonzero ones: use the filtered finite error group of fano-jet-affine §§5–7, or exact extraction in fano-jet-words. For clarity about the filtration when the origin is nonzero, all earlier errors on a genuine starting lift vanish; terminal tests are the fixed linear functionals of its old and strict discrepancies after the earlier vanishings. In a system frozen at an earlier precision include those same discrepancies through its last grade in the lower outputs. The prescribed lower values can therefore be held precisely. Include enough old lifts of previous layers to preserve their full rows on residual tests, and include the earlier lift witnesses of every layer whose pairing is needed. This preserves the indicated derived spaces: by induction on the length we know the full preceding spaces and their obstruction matrices, and take the radicals. For the last moving layer we will specify explicitly how the spaces change. All these are fixed finite sets of data before taking the supply of paths large.

The argument uses exact selection of even a *dependent* list of responses if that list is precisely a linear combination of the symbol vectors (3). In that case retain independent coordinates and use exact extraction, or use fano-jet-words directly on the full vector, which gives the sum of the requested top symbols and no lower-order changes.

## 3. Separating residual tests and spotting old coefficients

The only common kernel in (1), in either sign and on ordinary residual classes, is inflation modulo torsion Kummers. In fact if all transport readings vanish, $y(\delta)$ is invariant under $\Gamma_0$. One can use transports of both signs to force the **correct** invariant character, or, as in §4, add the sign-specific argument below. When all $G_L$-readings vanish as well, $y(q)=f(q)y(\delta)$ on $G_L$. This is the restriction of the Kummer of the residual invariant vector in the opposite sign if it has the correct sign character. To check the character without negative transports, conjugate by a negative element $s$. The equality on $s\delta s^{-1}$ gives
\[
       \rho_{\mathrm{test}}(s)y(\delta)=-y(\delta),
\]
because the first digit there is $-I$. This is exactly the required opposite-sign invariance. For the Kummer formula lift the invariant vector one layer, divide its coboundary by $\lambda$ in the standard two-layer coordinates, and use that on $G_L$ the first digit is $f$. Subtract that Kummer to obtain a cocycle trivial on the kernel, hence an inflation. Conversely these classes are invisible by the same formulas.

In either sign the readings at the conjugates of $s_j$ give all $\rho(g)h$ on the active direction indexed by $j$, and zero on the complement and on every other active label. Here $f(s_j)=0$. Thus they span $M$ by cyclicity. These facts are retained after the subsequent switches by the preservation of the old inertia readings. The assertion is for the final active-radical spaces; in §4 we will also keep track of the $B_j M$ complement before passing to those spaces.

## 4. Coupling a second positive inflation to a single negative direction

Suppose first that $\theta\in C_{n+1,+}$. Otherwise omit this section's switch. Initially (i) gives zero $d_{n+1}$ row of $\eta$. Use a length $n$ lift of each of $\eta,\theta$, chosen as in (i) and (iii). Choose one negative active direction $B_j h$ whose word $s_j$ annihilates $\xi_\theta$. Each conjugate word also annihilates $\xi_\eta,\xi_\theta$: the word acts trivially on the Tate lattice and its full two-layer value is zero, so the affine cocycle law gives zero.

Choose a finite list of positive transports $g$ and weights $v_g\in M$ such that
\[
  \sum_g(\rho(g)-1)^\dagger v_g=0,\qquad
  \sum_g\beta(v_g,\eta(g))=0,\qquad
  \sum_g\beta(v_g,\theta(g))\ne0 .
 \tag{4}
\]
Indeed in the space of functions on $\Gamma_0$ the cocycle $\theta$ is outside the sum of coboundaries and the span of $\eta$, by (i) and the inflation assumptions. Dualize by the perfect pairing. Each $v_g$ is a linear combination of positive translates of $h$. Use the resulting sum of paths with first endpoint transport $g$, second endpoint the corresponding conjugate of $s_j$. The common length of the affine inputs is $n$; the degree is $2n-1$. Keep the following outputs simultaneously.

* Preserve all earlier derived pairings through $d_{n-1}$, and the lifts witnessing $C_n$. For classes used in measuring $d_n$ by the mobile device of §2, the lower old and strict errors give their length $n-1$ lifts.
* Read the changes to both full $d_n$ matrices on $C_n$, by the mobile device on every class. At $B_j h$ in the **negative** sign all these changes are zero by the first equation in (4) and the zero reading at $\delta$ on the packets. In either sign only interactions of the $B_j$ label with the old complement can change. Indeed the $s_j$ endpoint vanishes elsewhere, and the $g$ endpoint vanishes on all packets since they vanish on $\delta$.
* Keep the length $n$ lifts of the two inflations, and read their obstruction rows against **all** residual negatives. On the initial $O_{n,-}$ and all packets other than $B_j$ these rows have zero change by the zero $s_j$-readings of the test and the two inputs. On $B_j h$ the $\eta$ row has zero change and the $\theta$ row has the chosen nonzero change, by (2)–(4). On $B_j H$ their changes are unrestricted.

The coefficient of the indicated sum can be chosen in $\mathbf F_3$ so that the resulting $\theta$ entry against $B_jh$ is nonzero. The possible changes at the last two bullets do **not** need to preserve every dead column of $d_n$. Requiring that would conflate the $\theta$ entry at $h$ and an $\eta$ entry at a dead partner.

Here is the exact linear-algebra check. In the negative sign the new mixed terms against $B_j H$ can all be removed by adding to each old vector an element of $C_j K$, using their perfect pairing. The added elements pair neither among themselves nor against the old complement nor with the other packet columns. They give the new orthogonal complement with the **same** alternating matrix as before. In the inactive, positive sign use the entire $C_j M$ similarly. For $\eta,\theta$ no complement shift is made since their $d_n$ changes vanish: as literal inflations their two readings in (1) are zero. Consequently $C_{n+1,\pm}$ still consists of the same active directions plus the adjusted old radical. Old vectors so adjusted still have zero readings at all active words $s_l$ since none involve a $B$ correction.

On such a shifted old test, evaluation of either inflation's length-$n$ obstruction row has its initial value on the old unshifted test **provided that this row was zero on the correcting $C_j$ space at the outset**. For $\eta$ this is true by (i), using the projection of the chosen $(n+1)$-layer lift. This is the only vanishing needed here. For $\theta$ its other entries may change, which is harmless. We have proved on the new $C_{n+1}$ that
\[
          d_{n+1}(\eta,-)=0,\qquad d_{n+1}(\theta,B_jh)\ne0
                                                \quad(\text{when present}).
 \tag{5}
\]
The complement dimensions remain bounded as in (ii). In particular the mixed terms that were not fixed do not create new tests or move any test into a direction with a nonzero $\eta$ entry.

## 5. Killing the whole opposite sign

From now on all tests at the moving grade are on $C_{n+1}$. The permitted changes to $d_{n+1}$ contain **arbitrary** mixed entries with one active argument and any mobile argument of the opposite sign, keeping (5) fixed. Here and below a mobile complement is any linear complement of the inflation classes in the indicated space modulo torsion Kummers.

Indeed use length $n+1$ for the affine mobile input $\lambda Y$ of §2. The symbol degree is $2n+1$. Use as one endpoint a conjugate of the word $s_j$ of any active label, and as the other an arbitrary endpoint in (1). The word reads only that active coordinate since the label is absent from the opposite sign and vanishes on old complements. Varying the conjugate gives the full dual via $\beta$ by cyclicity. By §3 the second endpoint's readings jointly separate all mobile classes in the opposite sign. Thus by linear combinations we obtain the whole stated rectangle and the prescribed transpose, with zeros on the inflations. Every earlier obstruction and lift can be preserved using the lower-degree bounds in §2. In particular the mobile computations of $d_n$ have degree at most $2n-1$, and the rows in (5), computed with affine inflation inputs, also have degree at most $2n-1$. All terminal measurements of $d_{n+1}$ use the same chosen $n$-layer lifts, including the inflation inputs. The opposite sign rule for $d_{n+1}$ agrees with the symmetric terminal symbol here.

Write the positive space as a direct sum of the active subspace $U$ of dimension $a$ and an old part $P$ containing $\eta$ and any surviving $\theta$. Write the negative space as the active part $V$ of dimension $b$ and an old part $Q$. We have $\dim P,\dim Q\le D$. The following simultaneous choices are now possible:

1. On $P/\langle\eta\rangle$ make restriction of the rows to $V$ injective. The only possible fixed row here is $\theta$, already nonzero on $V$. Complete to independent rows by mobile control.
2. Let $I\subset (V\oplus Q)^*$ denote the row image of $P/\langle\eta\rangle$, which has dimension $\dim P-1$. Choose the rows of $U$ to span a linear complement of $I$ **surjectively**. This is possible since $a\ge b+\dim Q$ and there are no negative inflations.

The negative radical is zero. The positive radical is exactly a sum of $\langle\eta\rangle$ with a subspace $U'$ of $U$. Its dimension is odd since all earlier even-index forms removed even ranks in each sign and the odd-index forms removed equal ranks in the two signs. In particular $U'$ has even dimension.

## 6. A final even form

At $d_{n+2}$ the positive space is $U'\oplus\langle\eta\rangle$; the other sign is zero. We need only an alternating form with radical precisely $\eta$.

First move the $\eta$ row by its length-$n+1$ lift using paths of degree $2n+1$. There is a potential collision with the preceding mobile $d_{n+1}$ entries of §5. To avoid this, choose $v_g$ with
\[
        \sum_g(\rho(g)-1)^\dagger v_g=0,\qquad
        \sum_g\beta(v_g,\eta(g))\ne0.
 \tag{6}
\]
This time only nontriviality of $\eta$ on $\Gamma_0$ is needed. For each **positive** active label, couple $g$ to the corresponding translates of $s_j$ as in §4. The total symbol on the preceding mobile matrix is zero by the first equation in (6); on $C_{n+1}$ there are only the single active directions in those labels, so there are no dead-partner errors to absorb. On the $\eta$ entry against that coordinate, use (2). Even if $\xi_\eta(s_j)$ on a newly selected length-$n+1$ lift is nonzero, the test's reading at the transport endpoint is zero by the packet gauge, so this other term does not contribute. Thus (6) allows every linear functional on $U$, hence on $U'$. Hold all lower errors as before, and make this row zero.

Finally use the mobile device at degree $2n+3$ to set an arbitrary alternating form on $U'$. Indeed on the active coordinates the words $s_j$ and their conjugates allow all pairs of distinct coordinate indices with an arbitrary nonzero contraction under $\beta$. Varying each conjugate produces all required entries, including if $\beta(h,h)=0$. Restricting alternating forms to $U'$ is surjective. The $\eta$ row and every previous matrix are fixed by the lower bounds. Choose a nonsingular alternating form on the even-dimensional $U'$. Then $C_{n+3,+}=\langle\eta\rangle$ and $C_{n+3,-}=0$. The same remains true at every higher stage by the parity rule on pairings. Finiteness on this one twist implies that the mark is Kummer.

## 7. Word and lift bookkeeping

There are several points about the procedure worth making explicit.

* The starting residual data at a split scalar place are preserved on inertia because the splitting kernel acts trivially residually and further twists are locally cubic. For the second lift of a **fixed literal inflation**, an old scalar trivialization multiplies its value on that inertia by $1\bmod\lambda$ and its value there is already divisible by $\lambda$. Local transport changes of division by the kernel layer have zero value on that inertia. This also holds for products of these inertias as they act trivially residually. The proof of §6 does not require the new second lift to be the same as the original.
* An active word can include powers of inertias adjusted at the private sites of fano-jet-affine §2 to realize isotropic source columns. Those adjustments do not change the finite old readings. To reuse the labels later one always keeps the **original** words made out of the original inertias, not the temporary local modifications.
* In §4 nonzero entries are taken in the last obstruction group where the earlier errors vanish. In §5 and §6, retain arbitrary chosen lifts of actual surviving classes; if an earlier higher lift has to be changed to extend, take a new one. Keeping all earlier actual pairing matrices suffices, so there is no requirement of compatible cochain towers across different twists. One can include the finite list of all necessary witnessing lifts simultaneously. On lower layers use reductions of a chosen longer lift for a given basis vector, or include both lifts independently. Nonzero entries of a derived pairing do not depend on this choice.
* If $\theta$ is absent at $C_{n+1}$, it need not be absent at shallower layers. This presents no issue because in §§5–6 those layers are held fixed. The only sign requirement for the residue separation is absence of negative inflations in the moving negative space.

## 8. How to supply the finite input from the regular packet order

Here is the precise conditional reduction. Let $A,D_{\rm reg},\varepsilon$ be the linear order, the semilinear doubled order and its sign involution in fano-jet-order §1. Assume
\[
             A\otimes\mathbf Q_3=\operatorname{End}_{\mathcal O}(T)
                                                       \otimes\mathbf Q_3 .
 \tag{7}
\]
Take $n$ even, sufficiently large for
$\lambda^{n-1}\operatorname{End}_{\mathcal O}(T)\subseteq\lambda A$.
It is enough to have a simultaneous version of fano-jet-order §2 at precision $n$ **and** the marked lift (i) at precision $n+1$, with packet inertia readings, the old gauge readings and the initial parity retained. Here are details of the reduction, independent of how that simultaneous version is established.

Use $4$ elementary packet indices per packet of §1, and the multiplicity copies there. Prescribe an order matrix $W$ with only off-diagonal blocks, paired under $\varepsilon(W^\dagger)$ as in fano-jet-order (2). On the two *actual* lattices require all entries divisible by $\lambda^{n-1}$ with divided actions modulo $\lambda$ equal to the matrices for §1(iv), under the identification by $\beta$. This is possible by (7). Indeed take the even part for half the sum and the $\iota$ part for half the difference, undoing the invertible residual $\iota$ action in one sign. The reverse entry is negative adjoint in both signs: on the even part this is because $n-1$ is odd, and on the odd part passage of $\lambda^{n-1}$ through the semilinear symbol introduces one more minus canceled by $\varepsilon$. Write each full multiplicity block with identical entries tensored by the identity matrix on the corresponding indices.

The retained columns of the regular system in fano-jet-order (3) give all five directions in both signs by evaluation at a vector. They are actual Selmer lifts through length $n-1$. The next obstruction is exactly the alternating matrix prescribed by these records against **all residual tests**, by the local formula of fano-jet-order §7. In particular for representatives with no such recording coordinate the pairing is zero. The recording decomposition and the readings at the products of old inertias agree: initially this is the choice of the recording Frobenii, and under all further twists the two sets of residual readings persist by the unramified local prescription and the old inertia calculation respectively. Old classes have zero recording readings. Thus if only bounded codimension is lost in the column space over $\mathbf Z_3$, intersect its reduction with the four multiplicity coordinate subspaces for each type and identify these spaces. This intersection has bounded codimension in the original multiplicity space. Its restriction of the dot product has radical dimension at most that codimension. Choose a nonsingular complement and an orthogonal basis there. This removes boundedly many multiplicities and keeps a direct sum of precisely the needed blocks, each scaled by a unit.

Explicitly the words dual to the new basis use products of the original words with exponents the dot-dual basis coefficients lifted to integers. Since each original word acts trivially on the whole lattice, the new words do also. Their readings on the residual classes are the dot-dual projections. The projected mark and all literal inflations have zero readings there. At growth each location of a repeated packet has the same old affine centre for the two-layer mark. The product of the first selected inertia with the inverse of the second has zero first affine reading, as does every product of such words. This persists under the old transports of that lift. If $\theta$ survives, take also a length-$n$ lift of it. Its two-layer readings on the words are additive; restrict the relevant multiplicity space by the kernel of this linear map for each of the two $B$ labels before choosing the orthogonal basis (or repeat the nonsingular-complement step). This again costs only bounded codimension. The residual classes with zero retained coordinates form the indicated complement. Indeed the selected packets lift through length $n-1$, so one may project off their readings on every $C_n$ vector without leaving that space.

The total residual dimension outside retained packets is bounded independently of the sizes by the ordinary growth statement and the codimension bounds. One first takes the two multiplicities very large with a very large positive excess, for instance in ratio two to one. This gives §1(v). The number of actual signs and of nonzero linear entries to be imposed at any point is finite, independently of how many physical jet paths are required in that instance.

What is **not** asserted by this reduction is that (7) always holds, or that the finite marked and regular interpolation have already been proved simultaneously. In particular the independent statements of fano-jet-order and of finite horizontal lifting on possibly different twists do not suffice. The needed simultaneous result is much weaker than an asymptotic bound on any Tate–Shafarevich exponent. The following schedule is useful when checking its hypotheses.

* After the packet growth one has ordinary residual packets and the first affine continuation. The simultaneous initial geometric conditions have to include the pure observables through the prescribed maximum level.
* At a marked step from length $m$ to length $m+1$ maintain the regular packets from $m-1$ to $m$ (for $2\le m\le n$). Their leading symbols can be computed as the affine input $\lambda Z$, $x=0$, of length $m$, so the joint ordinary top degree is $2m-1$. Their packet-on-packet entries use conjugates of two packet-difference inertia words. Those words have zero first affine defect on the mark. Conversely the marker-on-packet entries use a transport or a marker against a packet-difference inertia word. These have zero packet-on-packet symbols if the other endpoint is zero on the packets. On the regular system a single changing sign is accounted for by the $\lambda$ inclusion. The top resulting symmetry on the packet block is precisely fano-jet-order (5).
* After solving all packet-on-packet constraints at a given step, the unrestricted old dual tests of the regular problem have bounded dimension. Nonzero rows of these tests can then be removed by losing only bounded codimension at that step, *without* sacrificing the marked equations. This is why the regular hypothesis has the codimension allowance. The outstanding issue in such a simultaneous argument is to justify preservation of all intervening pure observables and shifted constraints of the marked lift, in particular across preceding obstruction ties. This note itself begins only after the finite input is available.
