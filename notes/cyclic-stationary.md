# A projected extra coefficient for the non-lifting area form

Proof candidate, 21 December 2026. This supplements [whole-jet.md](whole-jet.md) and [whole-jet-audit.md](whole-jet-audit.md) in the full non-Galois trace case of [cyclic-nonsplit.md](cyclic-nonsplit.md). It uses the arithmetic hypotheses and protected rotation place of [cyclic-branch-tests.md](cyclic-branch-tests.md). All claims below are conditional on these hypotheses and the whole-jet preliminary constructions. In particular the text concerns a jet calculation, not a solution of the cubic-surface problem in isolation.

## 1. Set-up and strategy

Write $B=N$, $F=N[\lambda]$, $W=P[\lambda]$, $K=\ker(r:P\to B)$. Then $W$ has submodule $T$ with quotient $U$, and $r$ factors on $W$ through the first moment $U\to F$. The marked residual cocycle $\tau$ projects to the displacement $\eta$ of the marked letter $R$, then to the affine translation $\theta$. The injection $J:F^*\to U$ uses the linear functions of labels. The coefficients carry the alternating area $S:F\to F^*\chi$ on the augmentation plane, with the lower line in its radical. Do not assume an integral lifting of this form. I use $V^*$ for the ordinary linear dual of a module $V$; Tate twists are specified separately. The nonprincipal module is essential.

At all old places use **prescribed projected Kummer representatives and pointed comparisons**. The only allowed homogeneous point corrections are from $K$, in addition to the lifted cochain coboundaries. There is no need to open up a mixing place for this case. Include the protected $Q$ and the silent test places of whole-jet §1. Use the **same** silent error directions in both parities at each split place, and the same local columns upon sign identification. See whole-jet-pointed-audit.md §§2–3. In this case the only symmetric invariant is the untwisted top square, with polar operator induced by the product polarization $\alpha$. Thus the opposite, odd polarization obstruction has no shear dependency. At that height any final silent-place errors are removable by a pure $T$ correction: use the change-of-condition sequence with strict conditions at original old places, unramified at the new moving places, and the designated tame directions at the silent sites. Every dual test is mobile in this grade and was made zero on those directions. Its correction maps to zero in the moving $W$ coinvariants and has zero projected old comparisons by the strong source choice. This removal also applies in the first case of the dichotomy below, where a homogeneous change can carry a silent error. In the even parity the corresponding silent error vanishes once the projected hypothesis of jet-prym-augmented §4 holds: the relevant obstruction is the ordinary alternating evaluation against $\alpha\theta$ as in §5 there. No extra projected step on the skew row is inferred from this.

Suppose we are lifting from coefficient $m$ to $n=m+1$, where $n$ is even and $m$ is odd. The constant coefficient is numbered zero. We have a true reference solution through coefficient $m$ with the specified local targets. When applying this in the $B$-only problem simply replace $W$ by $F$, $r$ by the identity, drop the $T$ and letter components and use strict relative old conditions. Positive coefficients on the projection have prescribed local representatives up to the lifted comparisons.

The whole-jet movement at degree $n$ can miss the class $J S\theta$. The strategy is to solve **only this row** in a preliminary pool with $m$ blocks, protecting the lower genuine equations. In the preliminary pool one never needs a degree bound for the other order-$n$ rows. A fresh $n$-block pool then solves those rows, and the skew row now belongs to the lower constraints. This avoids any use of stability of a previously chosen highest correction in the first pool.

## 2. The auxiliary residual module

Take the length-two module $L$ on the projection lattice in the normalization
$$
                0\longrightarrow F\chi\longrightarrow L\longrightarrow F
                   \longrightarrow 0 .
$$
Equivalently take the Tate lattice modulo $\lambda^2$ in the parity of the marked residual coordinate. Its additive group is killed by three. Keep the ordinary contragredient on this extension. The involution from the inverse scalar in the squarefree calculations below is separate. Form
$$
 \mathcal M=W\times_F L,\qquad
 0\to F\chi\to\mathcal M\to W\to0,\qquad
 \mathcal M^*=(W^*\oplus L^*)/F^* .
$$
The common submodule is identified by $J$ on the first factor and by the projection dual on the second. The coefficient of the target of the dual projection $\mathcal M^*\to F^*\chi$ is the correct one for the top test at odd order $m$. Below we suppress twists at positive-cyclotomic elements.

The constant primal system on $\mathcal M$ is the actual pair
$$
                      X^\star=(\tau,\widehat\theta),
$$
where $\widehat\theta$ is the projection of the reference through length two, **including** the chosen first comparison at every constrained old place. Its positive old conditions are the homogeneous witnesses on $W$ mapped by $k\mapsto(k,0)$ for actual $K$ cocycles, plus the full cochain coboundaries on $\mathcal M$. Its constant column also includes the actual $X^\star_v$ in each old local space. At auxiliary silent places use the indicated $T$ errors as allowed for the relevant parity. At all other good places use unramified conditions. The dual columns are crossed as in whole-jet §3.

Here is a useful dichotomy. On the relative residual cochains with the **witnesses retained**, the sequence of three modules in the middle gives an exact sequence of complexes. The kernel has coefficients $F\chi$ with strict old localization, since the same homogeneous $K$ witness appears on the middle and the right. This holds as well for a specified error witness valued in $T$. At unramified places use the old finite set, equivalently the unramified Galois groups. The connecting map on homogeneous residual $W$-solutions is the change of the projected next obstruction upon adding such a solution at height $m$. The change is paired with $S\theta$. By exactness and compact-support duality, either

* this scalar change is nonzero on some actual homogeneous solution, including its admissible old witnesses, or
* $S\theta$ lifts to a global $\mathcal M^*$-tester $Y^\star$ annihilating the positive local conditions of $\mathcal M$.

Indeed the kernel of the map on the obstruction space of $F\chi$ is exactly the image of the connecting map. Extend a linear functional on its image in the obstruction space for $\mathcal M$ and use duality there. The argument includes a possible witness representing zero in global $H^1(W)$; omitting such witnesses can give an incorrect criterion. One may choose the projected representative of $Y^\star$ literally $S\theta$.

In the first case modify the last coefficient of the lower solution immediately to kill the skew row, and proceed directly to the second pool. In the second case use the lifted tester. For the $B$-only calculation the same argument uses $\mathcal M=L$. No claim of ordinary local solubility of the skew row on $B^\vee$ is required.

## 3. Simultaneous synthetic systems

Use the synthetic prescriptions of whole-jet §§1–4 for the $W$ and $\mathcal M$ systems together, to order $m-1$, in both signs. For $\mathcal M$ the two left submodules are $T$ and
$$
 G^*,\qquad G=U\times_F L,\qquad
 0\to T\to\mathcal M\to G\to0,\quad
 0\to G^*\to\mathcal M^*\to T^*\to0 .
$$
They annihilate each other. For the pure polarization tests take the larger space with unrestricted original old local conditions, removing the shear dependencies at the silent test places as before. Thus we may and do take every constant primal $T$-source with zero local class on $T$ at each original old place. Its old witness is a $T$ coboundary and no $K$-point correction. Use integral lifts with global cochains and local comparisons in the kernel of $r$. This stronger choice avoids any assertion that all old invariants of $F$ lift to invariants of $L$. At the silent test places the same choice uses only $T$ and the allowed $T$ errors. For the spaces with zero $T$ projection one uses the two auxiliary systems on $G,G^*$ with projected and inverse-image local columns. At a moving site $L$ and $F$ have no invariants or coinvariants, by the independent negative binary sign with trivial rotations and positive cyclotomic sign, so all residual invariants and coinvariants in the two diagrams are identified as in whole-jet. In particular primal sources can be made in $T$, and a dual external test uses residues in $U$.

The finite field for $L$ has to be included in choosing Frobenii. It adds a scalar of order dividing three over the trace-coordinate linear data. The independent symplectic minus fixes this field; thus the shear and the mobile $T$ projections can be prescribed with the same independence argument. On the positive-sign kernel the $\mathcal M$ projections in $G$ and those of the auxiliary $G$ systems are additive and have the plus sign under the symplectic minus. The double commutation of whole-jet §2 works verbatim. At fresh moving places the old scalar characters are zero and the additional $L$ has acyclic local cohomology. Both synthetic systems use the same twist primitives at old places; apply the simultaneous annihilator argument of whole-jet §3 to the union of the equations.

At the last block separate the following needs. Require the ordinary mixed $W$ obstructions through order $m$ on $m$ distinct labels to vanish, as well as the external tests on $W$ through order $m-1$. Also construct the $\mathcal M$ systems through order $m-1$. For the latter the maximal external test is needed only for the marked primal system and the tester on $\mathcal M^*$. The verification of this distinction under commutator movement is in §6 below. We will impose the ordinary $m$-label obstruction and the extra $m$-label scalar in **one joint linear prescription**.


## 4. The two adjacent support sizes

Use ternary inputs $e_i=0,1,-1$ in the first pool. All bounds are on distinct labels. Call a coefficient on a set $I$ its inclusion-exclusion summand about zero, still a function of the nonzero choices on $I$. Its odd part means averaging against $\prod_{i\in I} e_i$ over those signs in $\mathbf F_3$. Division by two is harmless. The product of summands of disjoint supports has the product odd part. We will only use that rule when the filtration and the support count force disjointness.

Perform the actual $W$ elimination through height $m$ as in whole-jet-audit §§2–3, with a lift to one further cochain height, without solving any unrelated highest row. The active coefficient is linear in $e_i$ residually, so the triangular argument is unchanged. Use the strict pure sources of §3. Write $E$ for the error, $E_B$ for the full error after projection to $B$, including its actual old comparisons. At moving places the latter may be computed by subtracting the graph local coboundary obtained from the given Frobenius value. Its representative is unique on $B$ since $F$ is acyclic at these places. For true lower solutions this is an error in the usual relative cone through the first nonzero degree. For arbitrary parameters use the same full cochains, with the trace functional below extended linearly off the cocycles.

Here are the support bounds we need.

1. Through grade $l\le m$, $E$ has supports of size at most $l$, in the retained coordinates of whole-jet §6. For $l<m$ every size-$l$ mixed coefficient is zero by synthetic extension, for each choice of its signs. At $m$ the mixed obstructions will be made zero by the joint prescription in §6 below. This also kills the full residual errors at those supports by the chosen partial inverse. The statement concerns the errors; in particular the **solution** may still include a size-$(m+1)$ terminal source at height $m$. Any silent amplitudes at that height will be removed separately as in §1.
2. The projected cochain, with its old comparisons, has support size at most $l$ at grade $l\le m$. The terminal excess is killed literally on the projection by the pure-source choice. The projected local differential at moving sites has no degree-zero input term, since $F_i-1$ on $B$ is invertible integrally. Thus $E_B$ has support at most $l$ through $l=n$, and size-$l$ coefficients zero for $l\le m$. Arbitrary lifts to the last height can be taken with no larger supports, for instance by lifting each inclusion-exclusion summand. At height $m$ the lower mixed equation, after projection, is a genuine squarefree cocycle equation. For the local discrepancies, once the global mixed equation and the Frobenius and tame comparisons hold, the entire discrepancy in that coefficient is zero by the local generator argument. The same assertion through $m-1$ holds even before imposing the final joint prescription.

### 4a. The skew evaluation of size $n$ vanishes

Let $X_B$ be the projected mixed system on $n$ labels, with all proper coefficients solved and any lift to the top coefficient. Use the conjugation sending all squarefree variables to their negatives. The positive-degree projected local classes at old places disappear after undoing the transport; at moving sites the projection is acyclic. The global error is concentrated on the top monomial. The obstruction evaluated against $S\theta$ is zero. Indeed apply the Leibniz formula to the cochain cup of $X_B$ and $S\overline{X_B}$ at that monomial. The two terms with the differential give twice the desired evaluation: the degree-two error commutes with degree one in cohomology, $S$ is skew, and the bar on the error gives $(-1)^n=1$.

Here and below the compact-support interpretation is important. Choose local Kummer representatives with the transported old constant cocycle after projection, and lift the local zero-cochains as well. Their product has zero top coefficient once the two transports are cancelled. At a moving place use zero and local coboundaries. The cup homotopy for these coboundaries supplies the local boundary terms in the Leibniz formula. Equivalently compute on a global cochain with local representatives connected to the specified ones by the degree-zero homotopies. Its signed Leibniz differential has zero sum of invariants, and the product of the specified representatives contributes zero in this degree. The evaluation is zero since two is a unit. This argument uses only the residual $S$ on the squarefree system, not a lift of $S$.

### 4b. One lower support and the stationary coefficient

For each set $I$ of size $l$ take the odd component of the $W$ coefficient of grade $l$, together with the odd component of its projection in **both** grades $l,l+1$. More precisely the latter is its inclusion-exclusion coefficient on $I$, divided by $\lambda^l$ and read modulo $\lambda^2$ on the projected lattice, then averaged against the product of signs. Include the empty constant, so this procedure starts with $X^\star$. The two components are compatible over $F$, giving cochains in $\mathcal M$. This is possible even if the unprojected integrally lifted summand contains an extra $T$-source: it is killed before the division on the projection, and its first component is taken in the ordinary mixed $W$ system.

The paired error at these two grades is the ordinary formal squarefree differential on $\mathcal M$, with scalar $\Psi=\prod(1+z_i A_i)$, using the same variables as before. To verify the assertion on the projected component, expand the local or global scalar twisting operator at filtration $r$. At size $r$ it has one first derivative in each direction. With exactly one filtration step to spare there are two further possibilities: a stationary extra coefficient of the original representation or cochain (exactly the length-two action in $L$), or a direction contributing a second power or occurring twice, including once in an input cochain. For a single twisting factor, in the normalization $\lambda=\zeta-\zeta^2$,
$$
          \zeta^a=1+\lambda(a/2)+\lambda^2(a^2/8)
                       \pmod{\lambda^3},
$$
with the sign convention for $\zeta$ as displayed; the formula follows from $\zeta=(-1+\lambda)/2$ and $\lambda^2=-3$. Thus a repeated factor in the scalar expansion alone has even parity and disappears. The same holds for the old local transport. There is one qualification for a direction occurring both in the twisting factor and in an input cochain. Its contribution disappears if the leading projected input is odd in that direction. The following cancellation avoids assuming that all leading inputs are odd.

Compute the odd part of the **paired** error instead of assuming the leading input always odd. In a repeated occurrence with an even part of the leading projected input, the latter, on removing the repeated index from the formal scalar action, is a homogeneous solution with zero prescribed projected old classes at that component. It contributes the ordinary derivative in the repeated direction of that homogeneous solution. This derivative pairs against the formal earlier tester, and its evaluation is zero when that tester can be extended also over the repeated direction. Details of this cancellation are given in §5. One must not discard a repeated term merely by counting labels when a Kummer graph has already made the leading solution even in one label.


## 5. A corrected scalar on *all* inputs

Choose a compatible synthetic dual tester $Y^\star(z)$ through the squarefree sets of size $m-1$ with the fixed constant lift in §2. Let $\phi(z)$ be its projection to $F^*\chi$. The dual action is the inverse scalar; equivalently put the bar in once on a same-action tester. For each $J$ of size at most $m-1$ let $\ell_J$ be the linear functional on projected relative error cochains given by taking $[z_J]$ in the compact-support cup against $\phi(z)$ and applying the invariant sum. Include the formal group action inside the cup. One may use any linear extension of the trace off the degree-three cocycles. More explicitly, on a global cochain and local discrepancies one uses the cup on the global component, and the cups of the discrepancies with the restricted tester on the local components, with the relative cone signs. The resulting degree-three trace is evaluated by a fixed extension from the cocycles. The coefficient parities are determined by the target $n$.

Lift these linear functionals in their required parities to finite additive groups in the $1,\lambda$ coordinates. Form the single finite additive scalar
$$
  C(e)=\sum_{|J|\le m-1}
       \lambda^{|J|}\Big(\prod_{j\in J} e_j\Big)\,
                  \widetilde\ell_J\big(E_B(e)\big)
              \pmod{\lambda^{n+1}} .
$$
The lift keeps the required parity and can be zero on the other one. The final coefficient is the tested order-three group. The constant functional on a genuine residual error is the ordinary evaluation against $S\theta$. Thus on the actual lower success set $C$ is exactly the desired obstruction in its last layer. This construction has not extracted or multiplied any ternary digits of sums.

By §4 the scalar has support at most $m$, since all terms of size $n$ vanish. On size $m$ its values are in the last layer: any lower contribution would use a leading projected error, already zero. For a size-$m$ coefficient the only possible products in the sum use disjoint labels in $J$ and in the inclusion-exclusion coefficient of $E_B$. Indeed a size-$l$ contribution at height $l\le m$ of $E_B$ vanishes. Therefore at this support, after taking the odd part, the formula computes the pairing with the full mixed tester, provided the possible repeated terms of §4b are accounted for. The coefficient of the tester on the $W^*$ layer pairs only with the size-$l$ error at grade $l$, which is zero. That is why no extra $W^*$-functional is required in the displayed additive scalar.

Here is the promised repeated-term check. Fix the repeated index $i$ in the set $I$ of $m$ indices. On every subset $D$ of the remaining labels take the even-in-$i$, odd-in-$D$ part of the **leading projected** mixed solution on $D\cup\{i\}$. It gives a formal cocycle $u$ on the remaining variables with homogeneous projected local conditions. Indeed the leading equations are true for every signed input in their squarefree interpretation. On taking this even component, terms of the differential using the $i$ direction for the first time disappear, as they are odd in $i$; all others give exactly the differential with this direction omitted. The same holds for the old transport and for local comparisons. There is no leading projected coefficient of degree one even in its sole direction. At height one the synthetic correction is linear in $e_i$, since $S_i\tau=0$ residually, the graph of positive degree applied to the constant inputs is linear at its first height, and $\widetilde L_e\widetilde S_e=0$. A possible repeated leading feedback $S_i Z_1$ is killed on projection, including at old comparisons. Thus $u$ has zero constant term.

The offending repeated terms are exactly the coefficient of the formal derivative of $u$ in the direction $i$, paired with $\phi$. This follows by putting the derivative in whichever single scalar factor uses $i$ a second time. The scalar's own second power is even as already noted. Include the identical derivative of the old comparison operator. Equivalently extend $u$ as a cochain independent of $z_i$, and differentiate with the full scalar on $I$: its earlier differential is zero, so only those extra terms remain. Its cup against the tester has trace zero by the relative Leibniz formula. Indeed $u$ has positive degree, and the tester is closed through order $m-1$. At moving places all projected modules are acyclic and the corresponding coboundary witness is unique. There is no contribution from an old homogeneous projected point. This proves cancellation for each $i$ and does not require a choice of splitting linear in repeated variables.

We are consequently evaluating a genuine degree-$m$ **formal** obstruction pairing on the module $\mathcal M$, with constant primal $X^\star$, using the positive and constant local columns of §2. The odd coefficients of the actual cochains at the two adjacent heights may not solve lower projected equations individually. This is precisely why the correction terms in $C$ were included. Replace these arbitrary cochains by any full synthetic extension through order $m-1$ with the same constant, and an arbitrary final cochain. The change starts in positive degree, so its differential paired with the tester is a relative coboundary in the top coefficient. At old places the homogeneous differences are annihilated by the opposite columns, and the zero-cochain witnesses are included. At a moving site the projected part is acyclic, and the submodule graph of the primal and the synthetic local class of the dual are each divisible by that variable modulo coboundaries. Their product is zero. More explicitly, the primal local **comparison** has the mixed Frobenius and prescribed inertia; removing the part with the index omitted removes a local coboundary by the external zero through $m-1$. Thus the change from this comparison to a synthetic unramified one has the same divisibility after the adjustment. The dual must have the corresponding external zero through $m-1$; its verification is included below. At a final active site the earlier tester is locally zero. This argument permits the use of the usual single-last-direction primitive formula for $C$ without assuming a simultaneous lower solution to the whole lifted problem.

One can also view the correction as subtracting the products of all unsolved lower projected errors with earlier tester derivatives. Correcting only the final projected scalar, without these products, would not justify replacing the arbitrary lower near-leading coefficients by synthetic solutions.


## 6. The joint highest coefficients

Use the same primitive construction and first-step choices as whole-jet §§2–5 on the union of the two systems. At a last prime the primitive directions for the size-$m$ joint prescription are those of $\mathcal M$, with constant $X^\star$ and test $Y^\star$, together with the $W$ tests, pulled to $\mathcal M^*$ by the projection. They are linear in the joint tester. A $W$ tester here should be evaluated with its own synthetic derivatives; their pullbacks have precisely the required local conditions. For $m=1$ pass first to combinations annihilating the permissible common local primitive changes. Then the cup has its global primitive as in whole-jet §3. At $m>1$ the earlier derivative systems of size at most $m-1$ have already been prescribed.

For each indexed tuple $J$ with one prime in each of the first $m-1$ blocks use
$$
               C_J=[[\,\delta_{j_1},[\dots,[\delta_{j_{m-1}},b]\dots]],a]
$$
with the usual interpretation $[b,a]$ for $m=1$. The inner entry $b$ has positive sign and fixes $T$ and $L$. We use either pure marked/linear-kernel variations as in whole-jet §5, or elements acting on the labels by arbitrary translations and internal permutations. The outside entry $a$ fixes all linear, shear, permutation and marked residual data and $L$, so
$$
       X^\star(a)=(0,p),\quad p\in F\chi,\qquad
       Y^\star(a)\in W^* .
$$
Always take the older scalar characters to be zero on $a,b$, adjusting by private inertias if necessary. These inertias fix the original constant systems. The choices of $b$ on $L$ are possible because its only extra character over the trace-coordinate data is a scalar, independent of translations by the binary inversion. One can also adjust this scalar by the protected $Q$ inertia, which fixes the original permutation, marked and residual data.

For $m\ge3$ the mixed increments are
$$
     -\langle X^\star(b),Y^\star(a)\rangle+
                       \langle X^\star(a),Y^\star(b)\rangle.             \tag{2}
$$
The sign is positive in the second term since $m-1$ is even. The first private inertia can contribute $(1-b)Z(\delta_i)$ to a formal cocycle value. For the marked primal its residual degree-one discrepancy in $W$ is fixed by $b$, since the marked representative at these earlier primes is literally zero. In the extra module its possible extra correction has zero $W$ component or lies above such a fixed $T$ residue, and $b$ fixes both $L$ and $T$. For the dual, only its projection to $F^*\chi$ matters when pairing this extra term with $X^\star(a)$. This projection is fixed by $b$. Thus (2) is unchanged. Products give additive increments and unmatched tuples give zero.

The maximal earlier external comparisons deserve special mention. The only lower primitive possibly changed uses exactly $m-2$ previous variables and a source at the missing innermost inertia. When testing external vanishing of the dual tester the other source is primal, with constant residue in $T$, hence fixed by $b$. When testing the marked primal the dual residue is in $U$ and its extra term pairs with $X^\star(a)\in F\chi$, which it annihilates. Parts multiplied by positive monomials use fewer variables. For the $W$ system the same assertions follow with $\tau(a)=0$. Thus the required external comparisons of §5 hold, including the maximal one for the dual tester. A source at the new prime instead of a direction uses only earlier evaluations, unchanged. No comparison involving two *additional* omitted sources can change the conclusion: only the innermost commutation can omit one variable and every subsequent private inertia must supply its own variable.

For $m=1$ compute directly on $[b,a]$. The commutator fixes the linear action and $X^\star$, since $b$ fixes $p$. The change in any tester value belongs to the residual $U$ since $b$ fixes $T$ and acts trivially on $L$. This term pairs to zero against a local primitive of $X^\star$ at the new prime: the marked value has been made zero literally and its remaining length-two value can be removed by a coboundary in the acyclic kernel $F\chi$. Thus (2) holds with the first term using $bY^\star(a)$ rather than $Y^\star(a)$. Equivalently use $b^{-1}$ instead of $b$ and negate (2), by the cocycle identity and trivial action on $L$. Products are again additive on the corrected primitives. In this last argument a common primitive choice is needed only on the actual first equations and the indicated testers, not on unneeded external systems of positive degree.

### 6a. The extra coordinate cannot be a combination of the old ones

Suppose a joint tester has zero increment on all these movements and has a nonzero scalar coefficient on the new row. Scale it so the projection is $S\theta$. First its projection to the dual of $T$ vanishes in cohomology. Indeed the mobile commutators of whole-jet §5 are available also with $p=0$ or with the inner element a pure marked $T$ displacement. The projected tests may be detected despite fixing $L$ because the extra character over the linear data has the plus symplectic sign. The marked shear is independent as there. The odd grade has no shear dependency. Change the representative by a coboundary to remove this projection, while retaining the literal projected representative $S\theta$. We can now work in
$$
                         G^*=(U\oplus L^*)/F^* .
$$
For every eligible $a$, (2) and the spanning of the differences $bR-R$ give
$$
                        Y^\star(a)=-J S p\quad\text{in } U.           \tag{3}
$$
Indeed the second term of (2) is $(S\theta(b))(p)=-(Sp)(\theta(b))$, and $\theta(b)$ is the first moment of $\eta(b)$. This uses all independent translations and internal permutations, which are transitive on the letters.

At the protected rotation place take a tame inertia $I_0$ acting on $L$ by $1+\lambda d_0$ with $d_0\ne0$. It acts trivially on the residual geometry, and $\theta(I_0)=\tau(I_0)=0$. For any of the translational or internal elements $z$ fixing $T$ and $L$, take $a=[I_0,z]$. Its stationary value is $p=d_0\theta(z)$. The contragredient computation gives
$$
 Y^\star(a)=-d_0 J S\theta(z)+(1-z)Y^\star(I_0),
$$
since $Y^\star(I_0)$ lies in $U$. Thus $Y^\star(I_0)$ is invariant under all these $z$ by (3). Any such vector of $U$ is block-constant and affine modulo constants: a transposition within a block forces equality on the two letters, and each translation changes the function only by a constant. Hence its image in $U/JF^*$ is zero. This proves the local unramified assertion needed in cyclic-branch-tests §3 without classifying every possible global inflation.

Now let $g$ be the actual Frobenius of that place and $z$ the translation by the constant triple $w=(1,1,1)$ with bottom zero. The rotation $d=(0,1,2)$ fixes $w$; use either cyclic orientation. Choose the action of $z$ to preserve indices inside blocks and to commute with $g$ on $W$ and the marked module. For this purpose split the marked letter extension into $T$ and the letter coordinates over the local action of $g$: $g$ is minus one on $T$, whereas the letter and degree data are unipotent, so this splitting is unique on the generalized eigenspaces and respects the given lift of the linear functions. On that lift the action is the one induced by $J$, and the marked displacement of $g$ is zero. The full relative translation group permits the split lift of $z$ in these coordinates. In particular $a=[g,z]$ has the required kernel actions, including on $L$ because $z$ acts trivially there.

The stationary value $p$ of $a$ projects on the augmentation plane to a nonzero multiple of $d$ plus a multiple of $w$ by cyclic-branch-tests §4. Thus
$$
                         A_0=(S w)(p)\ne0 .
$$
At $g$ the projected cocycle is zero. The residual $U$ term $\xi(g)$ of the tester pairs to zero with $R_++R_- -2R$. This follows from the protected $K[\lambda]$ Kummer in cyclic-branch-tests §3 and the preceding unramified calculation modulo $JF^*$. The first term in (2) can therefore be evaluated by discarding $(1-z)\xi(g)$, while $(g-1)\xi(z)$ pairs to zero with $zR-R$ because both letters are fixed by $g$. The remaining contragredient length-two term is $-A_0$ by invariance of the dual pairing, as computed in cyclic-branch-tests §4. Formula (2) now has value $2A_0\ne0$. This contradicts (3). In the $B$-only case the same computation omits $\xi$ and the entire local exclusion.

Consequently there is a linear combination of the allowed movements taking any prescribed value on the extra coordinate and zero on **all** the ordinary order-$m$ tests. If $m=1$ include the old transport freedoms in this linear map. For a tuple that uses no perturbation, the ordinary involution-plus-shear choice gives zero on all needed coordinates. The preceding degree bounds and the actual scalar formula assumed only the zero ordinary leading tests, exactly as imposed here. There is no circular choice of a tester: the projected lift is selected on the original data, synthetic lower representatives on the earlier primes are chosen before the last Frobenius, and their highest primitive increments use the constant representatives alone.


## 7. Extraction and the fresh final pool

The preliminary output group consists of the ordinary lower obstructions through $m$, the actual silent amplitudes through $m-1$, and $C$ through $n$. At $m$ do not include a silent amplitude among the retained tests. Remove it after choosing the actual input as in §1. All groups have size bounded independently of the pool. The top subgroup is the order-three subgroup in the last coordinate of $C$. Modulo it each summand has support at most $m-1$ by the joint prescription and §4. The reference is a zero modulo that subgroup. Thus the density of simultaneous lower zeroes is bounded below independently of the size of the pool, by the digit argument in jet.md §7.

Prescribe a diagonal tensor with any number $D$ of entries for the odd size-$m$ terms of $C$, with one index in each block, and all other complete tuples zero. This is the linear variation proved above. For a character nontrivial on the last subgroup, first condition on the sets of nonzero coordinates. The remaining signs are independent and uniform. At a size-$m$ summand hitting all blocks the value lies in the top group, so it has the usual multilinear expansion in signs over the field of order three. All parts but its fully odd coefficient miss a sign block. Terms with smaller supports miss a block already. In the $m$-fold box Cauchy–Schwarz estimate these terms cancel before taking any digits. The surviving diagonal entries are precisely those with every coordinate nonzero. On each, the product of $m$ independent differences of signs is nonzero with probability $2^{-m}$ and, conditionally, has each nonzero sign with probability one half. Hence its character mean is
$$
                            1-\frac{3}{2^{m+1}} <1 .
$$
The number of surviving entries has binomial distribution with parameters $D,(2/3)^m$ for uniform ternary inputs. Averaging the bound gives decay to zero as $D$ grows. Fourier inversion now gives a joint zero. The first procedure has thus realized a **true** solution through height $m$ with the skew obstruction at $n$ zero, without any claim on the other rows at $n$.

Start the ordinary whole-jet procedure afresh on that twist for order $n$. Its earlier auxiliary places are now fixed old places, with their genuine local Kummer representatives and projected targets. A new pool uses local cubes there. In this second pool the skew equation is just the constant projected tester evaluated on the projected error; its size-$n$ contribution vanishes by §4a. Its lower success set contains the reference and it can be included among the bounded lower constraints in the extraction for the mobile complement. At the new silent places use the usual torsion removal by the integrated symmetric top square, as explained in §1. This completes the proposed even step.

## 8. Audit scope

The argument assumes the non-Galois full-rotation case, the actual marked pair, the protected place with the indicated Kummer and Frobenius conditions, and the underlying whole-jet synthetic and relative machinery. The preliminary pool does **not** require the other order-$n$ obstructions to obey a degree bound. The stationary calculation needs the full error cochains, not just a record of their vanishing. In particular neither merely changing a lower Selmer class on $B$ without a $W$ lift nor formally counting a repeated direction as an absent variable is a substitute for §§2 and 5.

