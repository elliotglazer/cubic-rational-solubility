# C12. Higher transfer on the original rotation module

This note adapts [C26/higher.md](../C26/higher.md), [C26/clean.md](../C26/clean.md), [C26/transfer.md](../C26/transfer.md), [C26/test.md](../C26/test.md) and [C10/angular.md](../C10/angular.md) to the depth-one exchanged case. I use the labelled deformation and approximation lemmas of those notes as inputs, including their full within-block symmetric groups and separated split probes. A new issue here is that the signed module on the original fivefold can have nonzero skew maps to its Tate dual. Section 3 gives an adjustment of the paired-prime construction which treats **all** these skew maps. Section 4 descends the ray tests without assuming the first derivative commutes with every residual map. These give a reduction, with the remaining arithmetic conditions specified below.

## 1. Inflated classes and the second lift

Let $K=k(\zeta)$ with quadratic character $\chi$, and let $L/k$ split the first original module and contain $K$. We take the full group $G=V\rtimes\langle s\rangle$, $V=\mathbf F_3^3$, of the rotations and involution of [result.md](result.md) §1. For this calculation use
$$
 M=\langle z\rangle\oplus V\oplus\langle h\rangle,\qquad
 \beta(z,h)=-1,\quad\beta|_V=\text{dot product}.
$$
The nilpotent operator $N_u$ sends $h$ to $u$, $m\in V$ to $(m\cdot u)z$, and kills $z$. We use the rotation convention $R_v=1+N_v+N_v^2/2$, replacing the displacement by its negative if required. On $z,h$ the sign is $\epsilon$. The involution acts on the rotation parameters by $\epsilon s|_V$. The signed parameter choices for $y_0,r,t$ are those of [gluing.md](gluing.md) §1. The line mark $\eta$, up to one common unit and coboundary, has middle $Dv$, where $D=\operatorname{diag}(-1,1,0)$.

One has
$$
 \begin{split}
 H^1(V,M)&=\{T=T^\dagger\in\operatorname{End}(V)\}/\mathbf F_3 I,
 &\quad x_T(v)&=Tv+\tfrac12(v\cdot Tv)z,\\
 \operatorname{End}_V(M)&=\langle I,N_u\ (u\in V),Z\rangle,
 &\quad Z(h)&=z,\quad Z(z^\perp)=0.                               \tag{117}
 \end{split}
$$
Indeed the order-three relation is $N_v^2 x(v)=0$, killing the top coordinate on each basis vector, hence identically by additivity. The middle coordinate is additive, and commuting two rotations gives self-adjointness. The displayed lower correction verifies the cocycle law. Other lower linear forms are coboundaries, and the top coboundary gives scalar $T$. For the second identity, the module is cyclic on $h$ and the indicated commutative algebra already gives all five independent images there. Crucially, the $N_u$ are skew for $\beta$ and $Z$ is self-adjoint.

All nonzero classes in the first line are detected on some cyclic subgroup. In fact restriction to $\langle v\rangle$ vanishes exactly when $Tv$ is proportional to $v$, for $v\ne0$, and preserving every line implies scalar. The same detection holds after restriction from $G$ in either sign since two is invertible. A locally trivial class over $k$ is inflated by Chebotarev on the line kernel, then zero by this detection. Thus the degree-two local-global kernel is zero as well by Poitou–Tate, for both $M$ and $M\chi$.

At the three retained scalar-ramified coordinate probes of [C25/probes.md](../C25/probes.md) an inflated first Selmer class must be locally trivial. Indeed the first class is unramified and the local Kummer inertia on the original variety is injective by the scalar torsion argument of [result.md](result.md) §3. Thus among inflated classes only the diagonal $T$'s can be Selmer. Modulo the scalar, the two candidates are
$$
                       \eta,\qquad \eta_3=x_{\operatorname{diag}(0,0,1)}.
                                                                     \tag{118}
$$
Their signs are $+1$ and $\epsilon$ respectively. Indeed the action on $T$ is $T\mapsto\epsilon sTs$, and the middle $y_0=(1,1,0)$ and $r=(1,-1,0)$ have signs $\epsilon,+1$ respectively. In particular the class $\eta_3$ need not be assumed Selmer at old places. It is one possible extra test.

Start with a signed original Selmer lift $x_2$ of $\eta$ at length two on the same twist as the two actual elliptic points. For $\epsilon=+1$ this is provided by [original.md](original.md) §3 under its assumptions. For either sign a compatible neighbouring length-three Selmer as in [tower.md](tower.md) §1 suffices by applying the map $g$ to the actual elliptic lifts and the mixed lift. Indeed the first reduction lies in $Q^\perp$, so the result lies in the original length-two subgroup and has first reduction $p=\eta$. Its local image in the abelian variety cohomology is zero by functoriality.

Take the six-root varying chart based at the chosen successful input, retaining both elliptic points as sections. For a generic length-two lift with the given specialization, first deform the line splitting the boundary fields over $L$, with the full labelled assignment probe as in [C10/splitcurve.md](../C10/splitcurve.md). The length-one regularization of $\eta$ vanishes there. The argument of [C26/higher.md](../C26/higher.md) §§2–3 applies by the just-proved local-global assertion. Use the further degree-divisible-by-three parameter pullback of [C26/clean.md](../C26/clean.md) §3 for the Chern summand, retaining no additive subextension over each labelled root field. At the base input the difference from the specified $x_2$ is the image of a class in $H^1(k,M\chi)$. Add this constant bottom class over the parameter line. This gives the desired generic lift with **exactly** the prescribed specialization. All references to $k$ here and below allow the indicated disjoint prime-to-three enlargements, keeping the original protected places via the prescribed local copies.

## 2. The two arithmetic tests at a general step

Use a signed length-$n$ original Selmer input, $n\ge2$, on a generic family as in §1. Carry out the preparatory angular modification in [C26/clean.md](../C26/clean.md) §§1–2, taking coefficient differences spanning $M$, and the regularized splitting of [C26/higher.md](../C26/higher.md) §2 with the separated probe of [C10/angular.md](../C10/angular.md) §§5–6. The latter probe uses changes in one splitting-field label over a root different from the tested one. One may take the final Chern pullback in that reference to be a non-Galois cubic with one transitive triple over each root and the local conditions of its §6. In particular a change in the indicated splitting labels retains all the coefficient and inertia comparisons there. The full image for the regularized class before splitting follows by varying the independent angular labels at another root of a cluster. The absence of additive subextensions over $L$ in at least one final boundary field follows by the successive probes, as in [C26/clean.md](../C26/clean.md). At the initial step every chart root belongs to $L$, since the two angular triples split on killing $b\pm\psi$.

Obtain a generic length-$(n+1)$ lift $Y$ by §1 and [C26/higher.md](../C26/higher.md) §3. Its base input can have bottom local errors in $A=M\chi^n$. Set $D_*=A^\vee(1)=M\chi^{n+1}$. The first remaining test is the pairing of these errors with the inflated $H^1(G,D_*)$ classes, allowing changes by local first Kummers. By local duality only classes which are themselves Selmer impose conditions, so (118) shows:
* The $\eta$ test occurs for $n$ odd and is automatic by the self-pairing through the even length $n+1$, as in [C26/higher.md](../C26/higher.md) §4.
* Only $\eta_3$ can remain, and only if $(-1)^{n+1}=\epsilon$.

These conditions are to be imposed jointly with the ray conditions whenever changing local lifts. A choice satisfying the inflated tests can be made into a global bottom correction $y_0$ with errors only at extra split places, exactly as in that reference. The first Selmer test at the seed for $\eta_3$ persists if the old conditions hold and all new scalar primes split in $L$.

For the second test use the symbols $r_{\ell,a},B$ of (1) in [C26/transfer.md](../C26/transfer.md), with boundary index $a$, equivariant angular weights $\ell_i\in A$, and $B$ the first derivative on $\Gamma_L$. The required ray tests are those assignments for which
$$
                     r_{\ell,a}=\nu|_{\Gamma_{k(a)}}
                       \quad\text{for all }a                         \tag{119}
$$
for a single $D_*$-valued additive character of $\Gamma_L$. The prescription of $\nu$ is unique by the clean boundary field. For the paired-prime method the obstruction at these tests is the ray demand (4) of that reference for the original correction columns. In particular if $\nu$ comes from a class on $k$, this is the ordinary sum against that class at the old local corrections by [C26/test.md](../C26/test.md) §3. Nothing here assumes all such $\nu$ descend to classes on $k$. Section 3 explains why no further test arises from skew maps.


## 3. Removing the skew obstruction in paired transfer

Here is the linear argument with all extra conditions. It applies also to other orthogonal modules for which the common-evaluation, duplicate and full-label probe inputs hold. Use the transfer columns of [C26/transfer.md](../C26/transfer.md) §§2–4. The finite space $H=H^1(\Gamma_{L,S},\mathbf F_3)$ includes all the entries of $B$ and of $y_0|_{\Gamma_L}$. The selected old corrections are fixed for the moment. On the pair-constant space of the duplicate construction, write $m_i\in A$ for the residue of each of the two copies of pair $i$, and $h_i$ for their common old scalar column. Include spanning pairs, with zero column and identity reference if needed. The graph equations are
$$
            \sum_j C_{ij}m_j=
             \big(B(\delta_i)+t_i^*\big)m_i-d_{a_i}(\delta_i)-y_0(\delta_i).
                                                                     \tag{120}
$$
Here $d_a$ is the regularization of the **new** $Y$ at $a$, the references $\delta_i\in\Gamma_{k(a_i)}$ fix the relevant labels, and the action of the group ring is on $A$. All allowed changes to the block matrix $C$ are the signed self-adjoint matrices, with $g^*=\chi(g)g^{-1}$ on the group ring. Its defect $C_{ij}-C_{ji}^*$ is fixed by the old columns $h_i,h_j$, including for $i=j$, by scalar reciprocity. In this statement a pair contributes the two source columns and the target is just one row per pair. Thus the defect is twice the one-source defect, also on the diagonal by the duplicate argument. The duplicate construction permits these choices simultaneously for any fixed finite array of columns, references and residue conditions.

By the annihilator calculation in §3 of that reference, the only conditions for solving (120) using this matrix freedom are obtained by contracting row $i$ against $T m_i$, summing over $i$, for
$$
               T\in\operatorname{Hom}_G(A,D_*),\qquad T^\dagger=-T .
$$
For clarity, if the annihilator has components $f_i\in A^\vee$, the matrix increments imply $f_i(gm_j)+\chi(g) f_j(g^{-1}m_i)=0$, also for matching indices by the available diagonal increments. Taking $g=1$ and using the spanning pairs shows that $m_i\mapsto f_i$ is well-defined linear and skew. The rest of the equations are exactly equivariance into $D_*$. For (117) these maps can include the $N_u$ with $\epsilon s u=-u$, and cannot simply be discarded.

The contraction of the left side of (120) equals
$$
       \tfrac12\sum_{i,j}\beta\big(Tm_i,(C_{ij}-C_{ji}^*)m_j\big).
$$
Thus it depends only on the columns and residues. Adding a group of pairs with identical column and zero total residue leaves **all** such contractions unchanged, by bilinearity and the fixed defects. This also leaves the old local corrections unchanged. On the right side the scalar $t_i^*$ has no effect by skewness.

Fix any two labels $a,b$, references $\delta\in\Gamma_{k(a)}$, $\delta'\in\Gamma_{k(b)}$ giving the same evaluation on $H$, and any $m\in A$. Use one old column realizing this common evaluation. Add six pairs in three groups of two pairs:
$$
 \begin{array}{c|c|c}
     &+m&-m\\ \hline
  1 &(a,\delta)&(b,\delta')\\
  2 &(a,\delta)&(a,\delta)\\
  3 &(a,\delta)&(a,\delta).
 \end{array}
$$
Each reference can be used at arbitrarily many separate primes. In (120) the $B$-term contributes the same value six times, hence zero, even if $T$ does **not** commute with $B$. The $y_0$ values cancel. The remaining change of the skew condition is, up to the chosen common sign,
$$
                \beta(Tm,d_a(\delta)-d_b(\delta')) .
$$
At the same time the changes of the ray equations are, up to a common unit, the values
$$
                \beta(m,r_{\ell,a}(\delta)-r_{\ell,b}(\delta')) .
$$
Indeed this is the expression (4) of [C26/transfer.md](../C26/transfer.md) enforced together with (120). It is a target on the proposed columns and labels before (120) is solved, and becomes the actual ray condition once (120) holds. Both changes come from the first group alone. Thus linear combinations of the two kinds of conditions annihilating all these changes must satisfy
$$
                       r_{\ell,a}-T d_a=\nu|_{\Gamma_{k(a)}}
                                       \quad\text{for every }a       \tag{121}
$$
after a harmless common rescaling of $T$. In fact the clean label realizes every evaluation on $H$, so equality of readings for equal evaluations defines one linear function of $H^*$, hence the common character $\nu$. Equivariance is needed only for the weights, not for $\nu$ in this deduction.

Apply now the last separated probe from [C10/angular.md](../C10/angular.md) §§5–7. Before splitting the preceding regularizations their images were full by the preparatory probe. In two clusters change only the splitting-field label at an old root other than the one being observed. The observed $r_{\ell,a}$ readings on inertia are equal: all changed labels over that other root have the same weight since they are conjugate over its field containing $L$, and the transverse orders inside each cluster agree. The same holds for $\nu$. The differences of the observed $d_a$ readings, in contrast, span $M$ by the inertia-fixed affine fibre calculation of §5 there. In brief the new lift picks one point of the old affine inertia-fixed torsor at each new label. Equivariance on its full translation orbit means that changing that label by a vector changes the chosen point by the same vector. A comparison to a local lift before the deformation converts this change into the change of the angular coefficient. The cluster valuation, prime to three, then gives exactly that vector times a unit in the regularized inertia at the other root. This argument applies to any lift $Y$ and the Chern pullback by the triple prescription of §6 there. Consequently (121) implies $T=0$.

It follows by finite linear algebra that the skew conditions can **always** be solved jointly with the ray demands provided the latter vanish on (119). Indeed the annihilator of the span of the six-pair changes is exactly the tests (119), with no skew component, and each desired linear combination can use arbitrarily many fresh copies of each six-pair group. The final simultaneous choice of cross readings and duplicate self readings is made after this finite array has been specified. Thus (120) is attainable and [C26/transfer.md](../C26/transfer.md) §4 gives the intended specialization, conditional only on the stated inflated and ray equations. This argument begins with a successful length-two input so that the first preparatory probe already has a free bottom coefficient to vary.


## 4. Only common characters extending to global Selmer classes matter

Let $\mathcal R$ be the space of characters $\nu$ on $\Gamma_L$ in (119). It is finite-dimensional since the weights have finite-dimensional parameter space and the clean orbit gives uniqueness. Include its ramification in the protected set $S_0$ before choosing the initial bottom correction. Write $\mathcal S_*$ for the first Selmer on the original $D_*$, at the base twist over the current field of constants. For $Z'\in\mathcal S_*$, put
$$
                \mathcal O(Z')=\sum_{v\in S_0}
                             {\rm inv}_v\,\beta(a_v\cup Z'_v),
$$
where $a_v\in H^1(k_v,A)$ is the required bottom correction at the old places. This is independent of its choice modulo first local Kummers. With the current input fixed, a sufficient arithmetic condition for the step, covering both tests above, is
$$
   \boxed{\quad\mathcal O(Z')=0
             \quad\text{for every }Z'\in\mathcal S_*
                      \text{ with }Z'|_{\Gamma_L}\in\mathcal R.\quad}       \tag{122}
$$
In particular this includes the inflated classes. No hypothesis that every common character globally descends is required.

Here are details. At finitely many new primes $p$ split in $L/k$, choose an inertia vector $m_p^0\in A$ for $y_0$, leaving its unramified part free. Use the local conventions for identifying tame inertia with $A$ and invariant pairing with the Frobenius reading via $\beta$, choosing the same primitive root of unity in each distinguished frame. Elsewhere outside $S_0$ take $y_0$ unramified, and on $S_0$ prescribe $a_v$ modulo the local first Kummer condition. By Poitou–Tate the equations to obtain a global $y_0$ are exactly
$$
        \sum_p\beta(m_p^0,Z'(\delta_p))=-\mathcal O(Z')
                                    \qquad (Z'\in\mathcal S_*),
$$
with $\delta_p$ the chosen Frobenius in $\Gamma_L$. Indeed the dual conditions at $p$ are unramified since precisely the inertia was prescribed, and away from $S_0$ all these are the good first local conditions.

Impose also $\sum_p\beta(m_p^0,\nu(\delta_p))=0$ for every $\nu\in\mathcal R$. All equations can be achieved simultaneously under (122). For the allowed choices of $\delta_p$, Chebotarev with prolongations realizes every element of the finite evaluation quotient of $\Gamma_L$ on these spaces. A linear relation on the attainable evaluations for arbitrary vectors $m_p^0$ must therefore have $Z'|_{\Gamma_L}+\nu=0$. The specified targets annihilate every such relation by (122). Finitely many separate primes suffice. The equivariance of $\nu$ follows from the action on the weights and uniqueness, although one can take all conjugates in choosing the finite quotient in any event.

Now take the correction columns in §3 to cancel $y_0$ precisely at these split primes, supported on their distinguished components over $L$, and no other old components. Such columns are provided by the clean orbit as in [C26/transfer.md](../C26/transfer.md) §2, enlarging its scalar source set after $y_0$ has been chosen. In (4) there, the total cost against a common $\nu$ is, up to a common unit, exactly $\sum_p\beta(m_p^0,\nu(\delta_p))$. To see this, replace each value of $r_{\ell,a}(\delta)$ by the value of $\nu$ on the reference. The reference on the scalar character space evaluates $\nu$ by the local cup with that column in the distinguished frame over $L$. The columns sum there to minus the given character with inertia $m_p^0$, and $\nu$ is unramified there. All zero-column spanning pairs add zero cost. Thus (119) is satisfied and §3 applies. The proof works even if the common character has nonzero transgression in global group cohomology.


## 5. Descent to the first labelled family

For clarity, retain the simple scalar zeros convention
$$
                     T(t)/T(0)=\prod_i(1-t/\theta_i)
                                           \pmod{\text{cubes}},
$$
and the first-digit convention $1+\lambda[T]$ for the common twist. The derivative $B$ always includes the scalar of the base input. Write $r_{\ell,i}$ for (1) of [C26/transfer.md](../C26/transfer.md), extending the formula on a split field also to tuples equivariant only over $L$. It has the linear description
$$
            r_{\ell,i}=-B\ell_i+
                      \sum_{j\ne i}(\ell_j-\ell_i)[1-\theta_i/\theta_j].
                                                                    \tag{123}
$$
The evaluation uses the geometric sum, with descent by orbits when the roots are not split. Changing the base input subtracts a common character from the normalized angular class. The scalar adjustment in $B$ cancels the additional scalar in the angular regularization. Thus identities modulo a single common character can be compared in any previous probe coordinates. In final formulae use the current base as the base of all preceding lines, with its image under the successive maps.

The following reduction is useful for any $n\ge2$. Descend (119) through the parameter operations in reverse order, as in [C26/test.md](../C26/test.md) §1, always after the current extensions of constants. A simple pullback with just one transitive block and no additive subextension over the previous field containing $L$ permits descent of both weights and identities by restriction. At a split of the length-$j$ regularizations, $2\le j\le n$, all the labels over any root are conjugate over its field containing $L$, hence have the same weight. Descent through the non-additive block above that splitting field gives
$$
                r_{\ell,i}-\nu=P_i d_{j,i}                          \tag{124}
$$
over the preparatory root field. This follows since the difference is killed on the field cut out by $d_{j,i}$. That character has full image by the preparatory angular probe, so $P_i$ is uniquely defined.

Let $m_i\in M\chi^j$ be the angular coefficients freely chosen at that preparatory step. At its split probe replace one coefficient in a cluster other than the tested root's coefficient. The inertias in (124) change by the differences of $\ell$ and $m$ respectively, multiplied by the same nonzero valuation. A fixed varied root permits all the chosen replacements including a basis. Any two tested roots can use a third varied one. Thus all $P_i$ coincide with $P_j\in\operatorname{Hom}_G(M\chi^j,M\chi^n)$ and $\ell_i-P_j m_i$ descends to a tuple $\ell^0$ on the preceding roots. The argument concerns absolute action on the original label fields over the current constants. The substitution of a common character at another base value does not affect these comparisons.

There is a potentially important commutation point here. We have **not** assumed the full residual endomorphism ring commutes with $B$. Denote the value at the current base of the preparatory angular addition by $a_j$. This is zero if the initial base has not moved. On each preparatory root field, (124) and $d_{j,i}=d^{\rm old}_{j,i}+a_j+r_{m,i}$ give
$$
       r_{\ell^0,i}-\nu-P_j(d^{\rm old}_{j,i}+a_j)
                        = (B P_j-P_j B)m_i .                         \tag{125}
$$
This identity descends to the field of the preceding root: all these are additive characters there, and the preparatory block extension for that fixed assignment has no additive subextension. Compare the descended identities for two assignments over that **same** preceding root. The left side is identical, while differences of the $m_i$'s span $M$. Hence $[B,P_j]$ vanishes on every preceding root field. In particular it vanishes on $\Gamma_L$ by the clean field condition there. This proves that the right-hand side of (125) is zero.

When $j\ge3$, the immediately previous labelled splitting probe of [C10/angular.md](../C10/angular.md) §§5–7 now forces $P_j=0$, by exactly the two-cluster argument used for (121). Consequently the same common-character identity descends further. The probes used here remain over the specified split local copies: one keeps the old charts, field and weight actions upon disjoint enlargements, and compares on the earlier lines after descending the identities, not by presuming that every later root field splits at the earlier probes.

We are left with just a tuple $\ell$ on the first labelled family of §1 and a matrix
$$
          P\in\operatorname{Hom}_G(M,M\chi^n),\qquad
                              [P,B|_{\Gamma_L}]=0,\qquad
                       r_{\ell,i}-P (d_{2,i}+a_2)=\nu .              \tag{126}
$$
The length-two family here precedes its free angular modification. It has the constant first mark $\eta$, and on $\Gamma_L$ its bottom class is the sum of its base value and a normalized angular class with coefficients $p_i$ at the boundary roots. In particular $d_{2,i}+a_2=Y_0+r_{p,i}$, where $Y_0$ is the current successful length-two bottom value **after** adding the preparatory modification. Indeed the first cocycle is literally zero over $L$, so the remaining class divided by $\lambda$ is additive with only these branches. With the first-digit sign convention above, the coefficients satisfy
$$
                      p_{g i}=g p_i-\eta(g) .
$$
This follows by conjugating geometric scalar inertia and using the common simple-zero exponent, with the inertia action on the length-two cocycle being $1+\lambda$. As in (123), to regularize that cocycle one subtracts the local coboundary of an element with residue $p_i$. The resulting correction in the bottom layer is the first derivative applied to $p_i$.

Write $l_i=\ell_i-Pp_i$. Then $r_{l,i}=\nu+P Y_0$, and $l_{g i}=\chi(g)^n g l_i+P\eta(g)$. On the initial labelled splitting of the six angular roots, the choices of an embedding of $L$ over a given geometric root are all realized with the separated cluster prescription of [C10/splitcurve.md](../C10/splitcurve.md) §7. Hold another root fixed and compare the inertias of $r_{l,i}$ there under two such choices. As before this forces equality of the two changed coefficients. Thus $l_i$ descends to the six chart roots themselves. Here the coefficient calculation is over $L$, where the labels have no further sign or linear action, and we use the affine transformation rule only afterwards. The identity descends through the final non-additive block to $L$. In particular, for any surviving test in (122),
$$
 \begin{split}
 &l_{g i}=\chi(g)^n g l_i+P\eta(g)
            \qquad(i\text{ one of the six geometric chart roots}),\\
 &r_{l,i}\text{ independent of }i,\qquad
              Z'|_{\Gamma_L}=\nu=r_{l,i}-P Y_0.                    \tag{127}
 \end{split}
$$
In this expression the base field and the base input are the **current** ones. The base bottom $Y_0$ includes the first angular correction at that input. All later angular and transfer bottom modifications have precision at least $\lambda^2$ and do not affect it. The derivation only needs (127) as a necessary test.


## 6. The six-root homogeneous weights are actual for $\epsilon=+1$

Now assume $\epsilon=+1$ and retain full rotations. For this paragraph add one of the slope-zero probes with split $L$, $H$ of order $d$ prime to three, $F,G$ and both input pairs units. Here $F,G,H$ are (3) of [result.md](result.md). This is the good split $v=0,a=0$ probe of [C25/probes.md](../C25/probes.md) §2. Retain it through the initial construction with the individual local orders. In subsequent near-seed six-root chart moves the inputs have only been multiplied by a common near-unit and the same order prescriptions can be retained. For [original.md](original.md) use all these primes among the old finite prescriptions.

The triples of the six-root chart are permuted through the two independent characters $b+\psi,\ b-\psi$, up to units. These are nonzero multiples of the separate coordinate characters $v_2,v_1$. Each triple has an involution-fixed representative, indeed all six roots are fixed by the chosen involution. Its stabilizer in $V$ is the respective coordinate kernel. A homogeneous tuple $l$ in (127) means $P=0$ there. The invariant space of that kernel on $M$ is $\langle z,e_i^0\rangle$, where $e_i^0$ is the corresponding **old coordinate vector** of $V$, $i=1$ or 2. Both vectors are fixed by the involution. Consequently for odd $n$ there is no homogeneous weight. For even $n$ there are initially four coefficients, two per triple.

At the retained $H$-probe the roots of the two triples form three matched pairs, with pair distances of valuation $d$ and other distances units. To check this, put $w=1+\sqrt{-3}\,z_1$ for the multiplier at parameter $z_1$. In the coordinate $w/\bar w$ the two triples are the cube roots of $\bar U/U,\bar V/V$. Both values are units, different from one modulo the probe, and their difference has order $d$. Thus Hensel gives exactly the stated pairing of roots. Use a fractional change fixing the base to avoid any root at infinity modulo this prime, with unit determinant. The probe is large and the six roots now have finite unit coordinates. In (123) the first derivative on inertia is $d I$ by $T=FH/G^2$ and good old reduction. Thus the inertia reading at either member of a matched pair $i,j$ is
$$
                      -d l_i+d(l_j-l_i)=d(l_i+l_j).
$$
For this calculation one can use the original chart base input, since the differences in (123) between roots are independent of that normalization. Requiring equality across the three pairs gives at least one nontrivial linear condition: a nonzero coordinate vector on one triple, with zero on the other, gives three different lower $z$ readings under the transitive rotation action. This proves a bound of three on the dimension.

All three dimensions are accounted for by actual first Kummers on $J$ over the six-root parameter field, with negative sign on the first class. The three families are as follows.

1. Take the Kummer of the rational first-kernel torsion $z$ over $K$. The inertia coefficients on the two triples are the same nonzero multiple of $z$.
2. Take the image under $g$ of the two actual elliptic points, with zero mixed input. On the first neighbour the map to the old first kernel is $Q$-contraction times $z$. Hence these inertia coefficients are nonzero opposite multiples of $z$, since the common elliptic slopes on the two moving outputs are $1,-1$ in some order.
3. Take the two actual elliptic points with the second negated, and the mixed torsion point whose first Kummer is $-D_W r$. Use their length-two Kummers and apply $p$ of [gluing.md](gluing.md) §2. The upper $Q$-contraction is identically zero since $x_+-x_-=b$ and $e\cdot D_Wr=b$ by (11). Thus $p$ gives an original first Kummer. At geometric inertia its middle component is $a y_0-r$, up to the common scalar inertia unit, with $a=1,-1$ on the two triples. It is nonzero. The first class has negative sign by the signed exchange of the two points, the positive sign of $r$ and the negative derivative.

For the last construction one may verify the signs with representatives over $K$ and then average. All three constructions extend across nonbranch points by properness on the smooth twisted family. Here the coefficients of an angular class are its values on geometric inertia in the uniform normalization of (123). Their signs are positive because inertia introduces the additional $\chi$. Each actual class on the $L$-line has the form of its value at the base plus the corresponding normalized angular class. At any of the branch points this class has zero regularization. Indeed, work over $L((\pi))$ with the simple scalar twist. After a totally ramified scalar cubic extension the abelian variety has good reduction, and the reduction of a rational point is fixed by the scalar deck action, hence lies in the first kernel. That first-kernel point is already rational over the original completion since $L$ splits the first module. Subtract it. On the formal kernel multiplication by $\lambda$ is an isomorphism in residue characteristic zero, with unique inverse commuting with descent over the positive field. Thus the local first class is precisely the torsion Kummer of its inertia vector. Subtracting its derivative as in (123) gives zero. This verifies the regularization assertion also for the third construction, which is a Kummer by the isogeny followed by the subgroup inclusion.

For each of the three tuples, $r_{l,i}$ is therefore minus the base value of the corresponding actual class on $\Gamma_L$, independently of $i$. The three tuples are independent from the displayed inertia readings. This proves that **every homogeneous weight satisfying (127)** yields, up to sign, the restriction of an actual global first Kummer at the current input. In the lifting obstruction (122) these restrictions cost zero, allowing adjustment by an inflated test. For even $n$ here there is no inflated Selmer ambiguity by (118), since $\epsilon=+1$.


## 7. The residual operators and an improvement at height three

Continue with $\epsilon=+1$. Write the old basis as in §1. In (127) a surviving $P$ has no scalar term. Indeed on either triple the positive stabilizer is a plane spanned by one of the first two axes and by the third. A scalar multiple of the middle of $\eta$ is a coboundary on this plane only if the scalar is zero, since the two diagonal entries of $D$ on that plane differ. The other terms from (117) have zero middle on $\eta$.

Write $P=N_w+c_* Z$. Then $s w=(-1)^n w$ and $c_*=0$ if $n$ is odd. Since $N_w\eta(v)=(v\cdot Dw)z$ and $Z\eta=0$, we have $P\eta(g)=(\chi^n g-1)Dw$ also for the involution. Thus the affine weight in (127) can be chosen to be the constant $-Dw$, up to the already settled homogeneous weights. On $\Gamma_L$ any remaining first test is, up to actual Kummers,
$$
                  B\,Dw-(N_w+c_*Z)Y_0,
                     \qquad [B,N_w+c_*Z]=0 .                       \tag{128}
$$
Here the overall unit and sign in $Dw$ track the convention for the rotation displacement and the chosen normalization of $\eta$ in §1.

The $Z$ term never gives a further obstruction. Indeed let $p_\pm$ be the two primitive maps to the elliptics, and $i_\pm$ the adjoint inclusions with vectors $w_\pm$. All readings below can be made over $K$. The first maps $p_\pm$ are the same functional with kernel $z^\perp$, and $i_\pm p_\pm\bmod\lambda$ are the same nonzero multiple of $Z$. Since $p_\pm\eta=0$ pointwise, dividing the projected cocycle $p_\pm x_n$ by $\lambda$ in lattice coordinates gives a length-$(n-1)$ elliptic cocycle $u_\pm$. It is Selmer by bottom exactness: its image in abelian variety cohomology is just the image of $p_\pm x_n$. The first reduction $i_\pm(u_\pm\bmod\lambda)$ is an original first Selmer class restricting on $\Gamma_L$ to a fixed unit times $Z Y_0$. The two individual classes can be averaged in the required sign with no change in this restriction, since $Z$ has positive operator sign. The pairing with $[x_n]$ is, by adjunction, the elliptic pairing of $[u_\pm]$ with $\lambda^{n-2}[u_\pm]$. It is zero for even $n$ since this power is self-adjoint and the pairing alternating. Restriction from $k$ to $K$ multiplies the relevant invariant by a unit.

The $N_{y_0}$ term in even steps is the reduction of an integral operator
$$
                        \mathcal N=(i_+p_+-i_-p_-)/\lambda
$$
up to a fixed unit. Indeed $w_\pm\equiv z\bmod\lambda$ and $(w_+-w_-)/\lambda$ has middle $y_0$. Expanding the two rank-one products modulo $\lambda^2$ gives the skew map with this middle and opposite transpose, since $\bar\lambda=-\lambda$. A possible lower multiple of $z$ in the difference cancels. The operator is defined over $K$ and preserves local Kummers. It is integral at three by the congruence of the two products, equivalently by factorization through $\lambda$ of their difference since it kills the first kernel. The same calculation applies with prime-to-three denominators. Choose a lift of $Dw$ as the cobounding vector for $\mathcal N\eta$, scaling the operator by the fixed unit. Then
$$
                    (\mathcal N x_n-\partial\widetilde{Dw})/\lambda
$$
is a length-$(n-1)$ Selmer cocycle. Its first reduction gives, up to sign, (128) with $w=y_0$, with no assertion that the resulting pairing is automatically zero for arbitrary $n$. A different choice of cobounding vector differs on the first kernel by a multiple of $z$, changing the test by a torsion Kummer.

**At the initial step $n=2$** we can ensure this is an actual class. We spell out the stronger choice of $x_2$ implicit in [original.md](original.md) §3.5. At the final twist there, take the global defective neighbouring length-three tuple consisting of the actual elliptic classes and the mixed third cocycle. Its image under $g$ lies in the original length-two group. Use actual local lifts of each component with the specified lower comparison. The bottom corrections in the mixed factor are $y_v\in H^1(K_v,M_W)$, with zero elliptic corrections initially. Let
$$
          d_v=e\cdot y_v,\qquad
          \mathcal D_v=\mathcal K_v(E_+)+\mathcal K_v(E_-)
                                      +e\cdot\mathcal K_v(W)
$$
as in [gluing.md](gluing.md) §3. We can find a global scalar $d$ with $d_v-d\in\mathcal D_v$ at all places. In fact the Poitou–Tate dual test for the scalar prescriptions modulo $\mathcal D_v$ is the intersection of the two elliptic first Selmers with $xe$ mixed Selmer, by self-duality. The positive-sign test has zero pairing by the exact argument of (115)–(116), using $y_v$ there. The other sign has zero pairing by conjugation. Here use the signed average of the global defective tuple and the local lifts. If averaging changes the original positive-sign computation, its conjugate has the same total, hence the zero conclusion is unchanged. The sign of the scalar discrepancy $d_v$ is negative since the mixed bottom at length three has first signs and $e$ has sign negative. Thus this argument indeed tests the positive scalar sign. One may also apply the positive-sign assertion separately to the two conjugate choices before averaging.

Add $\lambda^2 d e$ to the global mixed third cocycle. Apply $g$ to the three global components. At each place, change the three local bottom choices by arbitrary local first Kummers to match the scalar $d$ in the $Q$-contraction. This is possible by the just-proved statement about $\mathcal D_v$. The remaining bottom differences are killed by $g$, by (12). Consequently the resulting original length-two cocycle $x_2$ is Selmer, still reducing to $\eta$, and is the exact image under $g$ of a neighbouring length-three tuple with **actual elliptic components**. In this paragraph $K$ denotes the final positive field of [original.md](original.md).

On this $x_2$, the class $\mathcal N x_2$ in the cohomology of $J$ is zero. Indeed $\mathcal N g$ kills the mixed factor by orthogonality, and the two elliptic inputs have zero images in cohomology. The divided first cocycle above has this same image, so it is actual by Kummer exactness. This proves the $N_{y_0}$ assertion at $n=2$. In the later transfer step one only needs this identity at the input of the arithmetic lifting test, before the new twist has been selected. The angular corrections in the preparatory family vanish at that input.

In particular for $\epsilon=+1$ a sufficient test for an original third Selmer lift by this method is
$$
       \{w\in V:s w=w,\ [B(g),N_w]=0\ \forall\,g\in\Gamma_L\}
                                     =\langle y_0\rangle .           \tag{129}
$$
Indeed here $Z$ always commutes by the elliptic product interpretation, and so does $N_{y_0}$. Under (129), §6 and the present paragraph show that every class in (122) has zero cost, with no inflated Selmer ambiguity in this parity. The transfer therefore gives a **single twist** carrying an original length-three Selmer lift and the two actual elliptic points over one further extension of degree prime to three. Condition (129) is on an old first derivative, independent of the common scalar. At later steps, (128), the possible inflated test (118) and the explicit $\mathcal N$ pairing above give remaining conditions. No uniform exponent or rank conclusion is asserted.


## 8. Comparison with the first commuting family

For the first row of (71) in [C25/second.md](../C25/second.md), the test (129) is exactly the nonvanishing of $A$ on $\Gamma_L$, with $A=\beta(e,Jr)$ in the notation of that reference. Indeed on $\Gamma_L$ the first neighbour derivative is scalar, so remove that scalar by a twist. Write the neighbouring action as $1+\lambda^2 J'+O(\lambda^3)$. We have $J'+J'^\dagger$ scalar by polarization, and use the first and second digits in compatible Hermitian coordinates. For $m\in T_0$ the old first derivative satisfies
$$
                   Bm=(Q\cdot J'm)z
$$
by (12), and $Bz=0$. For $h$ its middle is the image of $J'Q$ in $Q^\perp/Q$, by $Q=\lambda h$ and $Q\cdot J'Q=0$. In these formulae a lift of a middle vector to $Q^\perp$ can be used in every pairing, since $Q\cdot J'Q=0$. In particular
$$
                [B,N_w]h=2(Q\cdot J'w)z,\qquad
                [B,N_w](z^\perp)=0 .
$$
The coordinate $y_0$ commutes identically, and the only additional positive middle direction for $(\epsilon,\delta)=(+,-)$ is $r$. Orthogonality of the elliptic axes gives $Q\cdot J'r=A$.

This complements (72) of that reference. Even if the two paired mixed readings there vanish, the original third lift follows from (129) unless the **entire skew second digit** of the mixed action is zero on the rotation kernel, since the other equalities are $D=0,\ C=kA$. In the first explicit family of [C25/descent.md](../C25/descent.md) §2, the remaining character $A$ is represented over the preseed field by
$$
                  A_0=\varphi(h/\nu)-\varphi(h/\bar\nu) .            \tag{130}
$$
Indeed there $A=\varphi(p)+\varphi(q)-[\zeta]$, $\varphi(p)=-[\zeta]-\varphi(h/\bar\nu)$, and $q=1/\bar p$ with the swapped symbols, giving the formula by (74). The additive sign is negative. In the cyclotomic case (130) is a rational cube class, and its vanishing on the rotation kernel is equivalent to its membership in $\langle\gamma\rangle$.
