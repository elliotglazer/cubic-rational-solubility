# C16 — The one-prime adjustment of the projected second letter

Continue under the hypotheses of `grassmann.md` after any desired sequence of its two-prime switches. All notation is as in C16 `result.md` and `terminal.md`. A full preliminary length-three lift of the mark is **unnecessary** in the terminal comparison. We prove the weaker assertion that suffices.

## 1. The projected lifting condition

Keep one global $X_2$ and its two additive first elliptic projections $s,s-\theta$. Let
$$
 V_z=\{v\in H^1(k,\mathbf F_3):zv\in\operatorname{Sel}_{\lambda}(J^\chi)\}.
$$
Use the actual inverse image of the opposite Kummer condition at every place, including all coboundaries. This can be larger than the sum of the three separate conditions used to define $U_z$ in `grassmann.md`. At unused good places it is unramified, since inertia acts trivially and $z$ is nonzero.

For each place take a local Kummer continuation $X_{3,v}$. In the three-layer representative $fX_{3,v}$ on $Y$, the first $e_1$ entry is zero, the second is $s$, and the third is a lower scalar letter $A_v$. There is a global cochain $A$ with $\partial A=-\tau\cup s$, by local solubility and the scalar degree-two injection. Set
$$
           L(v)=\sum_w\operatorname{inv}_w((A-A_w)\cup v)
                        \qquad(v\in V_z).                     \tag{5}
$$
Work over the positive subgroup and divide sums by its index if necessary. The lower letter has odd sign, so the contracted local invariant has the correct coefficients.

The possible local changes of $A_w$, up to coboundaries, are the $h$-projections of the original first Kummer group. Indeed change $X_{3,w}$ by a last-layer Kummer. Conversely such a change is always possible, by the successive Kummer sequences. On reduction $f$ sends that class to its $h$ coordinate times $Q$ plus its $b^*$ coordinate times $t-\beta_1$. The annihilator of the $h$-projection is exactly the defining local condition of $V_z$ by local duality and $\beta(h,z)=-1$. Thus (5) is independent of the choices, and Poitou–Tate gives
$$
     L=0\quad\Longleftrightarrow\quad
     \text{one can choose }A\text{ and all }X_{3,w}
                \text{ with the same projected letter}.       \tag{6}
$$
Equality here means agreement in the local cohomology of the lower difference, with coboundaries adjusted if necessary. One may fix a sufficiently large old set, using unramified representatives elsewhere.

Equivalently (5) is, up to one common sign, the length-two obstruction against $zv$. To check this take an arbitrary global cochain lifting $X_2$ one further layer. Adjust its last cochain by the surjective $h$-coordinate to give exactly the prescribed $A$. Its differential has zero projected error on $e_1$, so the contracted relative cup against $zv$ has zero global primitive, leaving precisely the local discrepancies of (5). In particular $L(\theta)=0$ since $\theta z$ is globally a coboundary. Also $L(s)=0$ by alternation of the elliptic primary pairing. More generally the restrictions to the additive elliptic first groups are the primary rows of $s$ and $s-\theta$, respectively, up to the same unit. For the second assertion repeat the argument with $e_2,w'$, which has the same residual image $z$. This uses only $X_2$.

## 2. A support condition

Assume that for every $v\in V_z$,
$$
                  s\cup v=0\quad\text{locally where }d=0
                       \quad\text{in }H^2(k_w,\mathbf F_3).     \tag{7}
$$
Nonsplit places impose nothing. At good split scalar sites with trivial line data, $s,v$ satisfy the same scalar graph. This follows on $z$ from the true $w$ axis, independently of ramification of the other digits away from that line. At unramified sites both entries are unramified. Split wild fillers with $d=0$ should have $s=0$ unless separately checked. Marked nonsplit wild fillers cause no condition.

Here is a useful verification at a split toric site of trivial scalar with $d=0$, including those where $\theta\ne0$ is unramified. Assume the nonzero saturated inertia line on $F$ reduces to $t+k e$, $k=\pm1$, as in C09. On $J$ multiplication by $\lambda$ gives the primitive reduction $b+k z$, so it generates the saturated image line there as well. The elliptics are unramified at this site. A first Kummer inertia value belongs to that image modulo $\lambda$: at a place away from three one may use a three-primary torsion division, and its inertia difference lies in the rational image of inertia minus one, intersected with the integral numerator lattice. This is the saturated image. The residual line action on inertia is trivial. Since the indicated line misses the $z$ axis, any $zv$ that is first Kummer must have $v$ unramified. Thus an unramified $s$, in particular $s=-\theta$, satisfies (7).

For every $v$ choose an odd character $h_v$ and an additive-coefficient cochain $Z_v$ such that
$$
                      \partial Z_v=s\cup v-d\cup h_v .          \tag{8}
$$
Indeed the first cup restricts to zero on the extension of the positive field killing $d$. This follows from (7), multiplication of the other local invariants by three, and the Brauer local-global injection. The cyclic relative Brauer group consists of cyclic algebras for this extension, so the cup lies in the image of $d\cup-$ over the positive field. Project the second factor to the odd sign and descend by restriction-corestriction. Take all choices linearly on a basis. They have finite support. Enlarge the old set to contain it, with unchanged old local conditions, in particular unramified conditions on any additional good sites. No new $v$'s arise from this enlargement.

## 3. One-prime transport

Take $\delta$ in the positive line kernel, anti-invariant under conjugation by the sign involution, with
$$
           \tau(\delta)=1,\qquad U_z(\delta)=L_{\rm digit}(\delta)=0.
$$
Here $L_{\rm digit}$ denotes the odd first-neighbor digit called $L$ elsewhere. Such an element exists as in `grassmann.md`. Before choosing $\delta$ fix a primitive $Z_0$ of $d\cup\tau$, which exists by the old local hypotheses and scalar injection. Include its finite support, those of (8), and those of the elliptic cup primitives below in the old set. To obtain literal inversion under the involution on all cochain data, take a commutator $[c,h]$ with $c$ the involution and $h$ in the line kernel realizing the required odd evaluations up to the common factor $-2$. One can use a single finite quotient with normal positive three-group and an involution of order two, since all the data in question have three-group image on the positive subgroup. Replace $h_v$ by $h_v-h_v(\delta)\tau$ and $Z_v$ by $Z_v+h_v(\delta)Z_0$. This preserves (8), makes $h_v$ vanish on $\delta$, and creates no new support.

Take one new split good prime with old Frobenius
$$
                    \delta\prod_i [g_i,h_i]
$$
where both elements of each commutator belong to the positive line kernel. The notation $h_i$ in the commutator is independent of the characters in (8). Ordinary additive characters vanish on this Frobenius. Thus Poitou–Tate gives a scalar switch $\psi$ with residue one there, old classes zero, and no further ramification. The new additive relaxed group is literally the old one: reciprocity with $\psi$ forces residue zero since $\tau(\delta)=1$. The odd continuation of an old class $x$ is $x+x(\delta)\psi$, as is seen by subtracting the new residue and imposing the graph. In particular all the scalar first spaces persist. This applies to the enlarged relaxed space with unramified conditions reimposed at the auxiliary old places.

The transport of $X_2$ in `grassmann.md` simplifies as follows. At the fresh prime $s=0$ locally and $\xi_b-\xi_{b^*}$ vanishes because it is an additive character on the line kernel. All the normalizations of the graph hold. For the first pair $(\psi,p)$, any odd dual test has just one residue, so subtract the torsion test as before. The remaining old test vanishes locally at the new site. Its scalar primitive for the cup with $d$ is additive on the line kernel and evaluates to zero there by the choice of Frobenius. Thus this pair has a provisional solution. In the simultaneous step a dual test $(P,Q,D)$ first has $D=0$ at the new site, by subtracting its residue times $\psi$ and using the chosen vanishing on $U_z$. Subtract the torsion test to kill the $P$ residue. The reciprocity of $(Q,D)$ against the provisional pair kills the $Q$ residue since $\tau(\delta)=1$. All remaining tests are old and vanish locally at the new site. The first coordinate of their full dual extensions is additive on the line kernel, hence evaluates to zero. There is no extra test with a second residue. This proves full transport, with unchanged $s$ and old shifts as in that lemma. The same argument about scalar additive classes shows $V_z$ persists literally, since the fresh $z$ condition is its ordinary graph.

## 4. Change of the obstruction

Use primes on data after the switch. Write $p$ for the second coordinate of the affine first pair, so $\partial p=-d\cup\psi$. On old positive local groups $p=c_w d$, where the common scalar frame on the two-layer mark is $1-\lambda c_w$. The change in the prescribed $A_w$ is $-c_w s$ up to local graph shifts and possible old $\theta y$ corrections. The latter are allowed at split $d=0$ sites and contribute a multiple of $\theta$ via the true $e_2-e_1$ axis, pairing trivially with $v$ where used. The $z$ shifts through the three allowed maps yield zero on this coordinate, since their compositions with $f$ are divisible by $\lambda^2$. Therefore the closed cochain
$$
       (A'-A)\cup v-\psi\cup Z_v+(p-\psi d)\cup h_v                \tag{9}
$$
computes the change in (5) at the old places. Indeed $\partial(A'-A)=-\psi\cup s$, $\partial(p-\psi d)=\psi\cup d$, and the last local invariant at an old place is that of $c_w s\cup v$ by (8). At the new place $v,h_v$ vanish as local classes. Thus the change in (5), up to the fixed tame unit, is the new evaluation of $Z_v$.

At $\delta$ this value is zero by inversion and the additive sign. On the subgroup generated by the commutators and $\delta$ all $s,v,d$ readings vanish, so the displayed evaluations add. On a commutator the value of $Z_v$ is up to sign
$$
                     s(g_i)v(h_i)-s(h_i)v(g_i)
$$
from (8). The only additive characters of the original group vanishing on the positive line kernel are multiples of $\theta$. Since $s$ is independent of $\theta$, these changes span all functionals on $V_z/\langle s,\theta\rangle$. The other two tests already have zero obstruction. Thus a single prime suffices to obtain (6).

At the same prime one can add an arbitrary common alternating form on the old additive scalar space modulo $\theta$, with the row on $s$ as just prescribed. For each pair of additive elliptic first characters take the primitive of its scalar cup. Local isotropy at split places and the additive degree-two injection give this primitive. Its relative calculation is (9) with that pair in place of $s,v$ and $h_v=0$, taking unchanged old local scalar frames. Equivalently this is the ordinary scalar change formula in `paper/negativerank.tex`. Its evaluation is the exterior product of the same two readings. The changes agree on the actual common rows by §1. Any finite list of exterior products can be programmed on a basis, using products of commutators and Chebotarev. The only row already prescribed is the one on $s$, modulo the fixed $\theta$ row.

In particular if $E_2^+$ is odd-dimensional and contains $\theta$ with a nonzero primary row, then $s-\theta$ is in its radical after (6) and the nonzero $\theta$ row is unchanged. Remove that hyperbolic pair after dividing by $s-\theta$. The remaining even-dimensional space injects into the scalar quotient by $s,\theta$, so the remaining free alternating entries make it nonsingular. This leaves exactly the desired line $s-\theta$. If $\theta$ is absent the same statement holds without that pair. When $E_1^+$ is a single line and $F^+=0$ there is no simultaneous conflict. The odd primary pairings need no choices when each odd first space modulo torsion has dimension at most one.

## 5. What replaces a full preliminary third lift

Take a global **cochain** $\widetilde X_3$ lifting $X_2$ with projected lower letter $A$. In its $f$ image the third entries $A_1,A_2,E$ on $e_1,e_2,e$ are global cochains satisfying the desired cocycle equations. Indeed the error in the last digit of $\widetilde X_3$ maps under $f$ to the span of $Q,t-\beta_1$, and its $Q$ coordinate vanishes by the equation for $A$. Any change in the last digit of $\widetilde X_3$ alters these three entries by the **same** $h$ coordinate. Thus (6) makes the three entries simultaneously agree with those of the chosen old local Kummer continuations, adjusting representatives. The third $\beta_1,t$ digits need not be closed globally on this preliminary twist. The local $B^\dagger X_{3,w}$ prescriptions are what the ordered norm construction must match. This is exactly what is used in the terminal comparison of C16.
