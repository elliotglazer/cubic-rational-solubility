# C16 — Moving the scalar images while retaining the two-layer lift

**Superseded.** Use `c16move.tex` in this directory. The residue equalities below for a general relaxed test miss possible old local contributions. C23 identified the issue. The replacement uses a functional detected on the old $K_z$ condition, a weak provisional pair with no new graph constraints, and two independent commutators for the two remaining residues. The pivot corollary proves reachability of the required targets under the dimension and full-image checks of C24.

This is a proposed extension of `paper/grassmann.tex`, Lemma grassmann:formula, to the fivefold in the additive wild case. The key tensor decomposition in the proof was also found by C09. All characters and cochains below are modulo three. The assertion concerns one two-prime switch, and can be iterated subject to its stated hypotheses. It does not assume a universal affine interpolation result.

## Hypotheses and conclusion

Fix the working field $k$ disjoint from the sign field, the signed lattice and mark of `fano-additive-slopes.md` §1, and a global two-layer Selmer lift $X_2=\eta+\lambda\xi$ on a scalar $\tau$. Use the positive subgroup and the compatible signs over $k$. Put $s=\xi_h$ in the first-neighbor orientation of C16 §1, so that $s$ is the first elliptic additive projection. Use a representative with $\eta=d(b+b^*)+\theta y-d\theta z$ on the positive subgroup. The sign-compatible choices of lifts of these basis entries are in the first intersection lattice. On the line kernel the first action digit minus $\tau I$ is denoted by $f$.

Use the old recording set and any earlier scalar graph sites of grassmann:formula. Write $\Sigma$ for their union. The relaxed scalar images $H,H^\perp$ at the recording set are assumed injective as there. Auxiliary class-group places can be included with unramified conditions. Include the fixed ramification, and take $\Sigma$ large enough for the scalar absolute degree-two injection with prescribed support used in `paper/basejoint.tex`. The finite old data and all choices at old sites are held fixed except for actual local Kummer corrections.

For the old odd space $U_z$ use the dual of the sum of the two additive elliptic conditions and the pure additive $e$ condition of $F$ from `fano-additive-slopes.md` §1, imposing the current scalar graphs at all earlier switches. Assume the following.

1. The characters $d,\theta,s$ have $d$ odd and $\theta,s$ independent additive. Require
$$
                   \tau\notin U_z+\langle d,L\rangle .
$$
Here $L$ is the odd first digit from $b^*$ to $b$. With rational wild copies of both signs, $U_z$ vanishes on both since one has zero odd $F_e$ projection and the other zero odd $E_2$ condition. Their $d,L$ data agree and $\tau=\pm d$ differs, which verifies this requirement. The same exclusion holds for the C24 profile with the positive copies over $\mathbf Q_3(\zeta)$. Indeed an equality $\tau-a d-bL\in U_z$ has a rational restriction at such a copy. Restricting the $E_2$ test and taking local trace detects the rational odd component since the extension degree is two. Hence that rational component vanishes, as on the rational positive copy. The negative rational copy would then give the contradictory value for $a d+bL$.
2. Locally every $c\in U_z$ annihilates $\theta$, and $d\cup\tau=0$ in local cohomology. At split old sites with $d=0$ we may make the opposite first Kummer correction $\theta y$. These hypotheses hold on the default old profiles of C09 plus the positive wild repetitions, with zero line readings at all subsequent scalar sites. For the $\theta$ test use the local unramified condition, proportionality to $d$, or the additive elliptic or pure $e$ membership at the wild sites, preserved by restriction to the quadratic copies. Where $d=0$ and $\theta\ne0$ is unramified, $T=1$ in the default data and the true local axis $(w'-w)/\lambda$ gives $\theta y$ by the calculation of `fano-additive-vanishing.md` rule 4. At a split site one can use either sign. At nonsplit sites $H^2(k_v,\mathbf F_3)=0$.
3. The good split first Kummer graphs, local scalar identifications, and first-digit model of the cited sections hold. In particular on the line kernel, for $L(g)=0$,
$$
  f_g z=f_g y=0,\qquad f_g(b+b^*)\in\langle z\rangle .
$$
For $z,b$ use the true axes. For $b^*$ use the first-neighbor digit and the fact that the discarded coordinate is $z$. For $y$ one can instead use commutation with the integral lift of $N_d$ in C09 `firstlift.md`. Since $f_g$ is self-adjoint on the residual pairing and commutes with $N_d$, $f_g y=f_g N_d h=N_d f_g h$ has zero $y$ entry by $f_g z=0$, and its $z$ entry is zero by self-adjointness and $N_d^\dagger=-N_d$.

Take a functional $F\ne0$ on $H$, annihilating $s,\theta$, extended to all additive characters unramified outside $\Sigma$ with those same vanishings. Let $w\notin H$ be a new vector in the old additive localization space annihilating $\tau,d,L$ in the summed pairing. Extend it by zero at the other old sites. No local orthogonality of $w$ to $\theta$ is required. Extra odd or additive scalar classes may be retained if the required evaluations below are compatible.

Then the two-prime switch can give $\ker(F|_H)+\langle w\rangle$ as new relaxed additive image, its annihilator on the odd side, and preserve injectivity as in grassmann:formula. The new scalar is locally unchanged at all old places, and there is a lift $X'_2$ of the same first representative $\eta$ with **unchanged** additive scalar $s$. We allow old local changes in the opposite Kummer conditions described above.

## The affine correction

Write $u=b+b^*$, $z'=-z$. In the affine module $V$ with $g r=r+\eta_g$, the span of $r,u,y,z'$ on the positive group has
$$
 g r=r+d_g u+\theta_g y+d_g\theta_g z',\quad
 g u=u+\theta_g z',\quad g y=y+d_g z',\quad g z'=z'.
$$
Twist by the sign. This is the tensor of the two-dimensional module $A$ with basis $r,u$ of signs odd, additive and the additive Jordan block with character $\theta$. Equivalently in two copies of $A$, the action is
$$
                 g(C,Q)=(gC,\ gQ+\theta_g gC).
$$
Write $C=(\psi,p)$, $Q=(q,l)$ in this order. We seek a cocycle in this tensor. On positive elements its induced lift is
$$
 X'_2=X_2+\lambda\left(\psi\eta-pu-qy-lz'\right),\qquad \tau'=\tau+\psi .
$$
The first term in parentheses is the pointwise product. Indeed $\partial p=-d\cup\psi$, $\partial Q=-\theta\cup C$, and taking the differential of the product gives the switched scalar equation. All signs descend through the involution. The correction has zero $h$ entry.

At old sites require $C$ locally a coboundary. Subtract the coboundary of the same zero-cochain in the full tensor before prescribing $Q$. After that subtraction require $Q$ zero modulo the allowed $z$ shifts and, where specified above, $\theta y$ shifts. This is enough by the local scalar frame change. At a fresh split site $i$ put $t_i=\tau'(F_i)$ on a chosen arithmetic Frobenius with inertia $I_i$ normalized by $\psi(I_i)=1$. The line field is split and $L(F_i)=0$. On the old data impose
$$
                s(F_i)=0,\qquad (\xi_b-\xi_{b^*})(F_i)=0.
$$
The local graph equation, writing $P=pu+qy+lz'$, is
$$
            P(F_i)-t_i P(I_i)=\xi(F_i)+f_{F_i} P(I_i).
$$
The $b,b^*$ equations coincide, the $y$ equation has prescribed defect $\xi_y(F_i)$, and the $z'$ defect depends only on old data and $p(I_i)$. Thus after solving for $C$ we have two scalar graph equations for $Q$, with no condition on its two residues.

## Frobenius and scalar sources

Use the two sites of grassmann:formula with additive evaluations $F,-F$ and odd evaluations $v_1,v_2$. Take $v_2$ given by the old local vector $w$, and
$$
          v_1(\tau)=1,\qquad v_1(U_z)=v_1(d)=v_1(L)=0 .
$$
The choice of $v_1$ is possible by hypothesis. On all old additive **line-kernel characters** used below take the two evaluations opposite. This is consistent even when they are not global scalar characters. Indeed make the second choice first and take the first to have its inverse readings there, times an element odd under the involution in the abelianization of the line kernel. This leaves all the additive readings opposite. Additional odd prescriptions will be justified below. The line kernel here means the positive subgroup killing $d,\theta$.

One can arrange the two equal $b,b^*$ readings required above. Their difference on the line kernel is an additive character there. To adjust it use the commutator of a positive element with $\theta=1,d=0$ and an old scalar inertia difference of total scalar zero with nonzero $s$ reading, when such inertias are retained. More generally use an element in the line kernel with $s\ne0$, odd scalar readings $\tau,L$ zero. In this latter version also require its first-digit effects on the chosen $\theta$ generator to have zero $b-b^*$ contribution. This follows since that generator has residual mark $y$ and the first digit on $y$ is zero for the element with $\tau=L=0$. Indeed the lower difference on the commutator is the sum of the $(\rho_\theta-1)\xi$ term, with $b-b^*$ entry $-s$, and the first-digit term on the upper mark of the generator. There is no change to the ordinary scalar readings. Taking the additive part under the involution does not change the desired reading. For subsequent use choose both Frobenii with this difference zero.

Choose site 2 first and form the additive character $X$ with residue one there, no other new ramification and localization $w$ at the old places. The evaluation $v_2$ is exactly its Poitou–Tate compatibility. Require $X(F_1)=0$, available by private ramification. The scalar switch $\psi$ has both residues one and is zero at the old places by the opposite additive evaluations. Reciprocity with $\psi$ gives $X(F_2)=t_2$ since $\tau(F_2)=0$. The linear statements about the scalar images and injectivity are precisely the two-prime calculation of grassmann:formula. The remaining choices of the first Frobenius below do not change these conditions.

## Solving the first pair

In the true elliptic projection $B^\dagger X_2=(d,u_1)$, the new lower cochain is $u'_1=u_1+\psi d-p$. We want the old one unchanged modulo local frame shifts by multiples of $d$ at split old places, and the new Kummer graph at the two sites. These are exactly the requirements on $C$. An absolute lower cochain exists by local solubility and scalar degree-two injection. Equivalently solve $\partial p=-d\cup\psi$, which has zero local right side on the positive groups at the old and new places. Use unramified supports enlarged as above.

The Poitou–Tate tests on $p$ are odd scalar classes $c$, locally annihilating $d$ at the split old places and satisfying the two new scalar graphs. At a nonsplit old place the same local cup vanishes automatically. Their two new residues are equal by pairing against any old additive test with nonzero $F$. The torsion character $\tau'$ is one such test. Its value vanishes by the two-layer Weil cup of a global lower lift of $d$ with the actual torsion lift of $\tau'$, subtracting the specified local Kummers and using reciprocity. In this subtraction the upper entries agree, so only the product of the lower discrepancy with $\tau'$ remains. At a split old site a change by a multiple of $d$ has zero such value. The old prescribed lift itself is a genuine local Kummer, so this calculation is valid regardless of the frame choice.

After subtracting the common residue times $\tau'$ the remaining test is an old odd character $c$ vanishing at both new sites. For each old character locally annihilating $d$ take a primitive $\partial Z_c=c\cup d$, possible by scalar injection and the local vanishings. Its restriction to the line kernel is additive. The obstruction against this test is zero by the closed cochain
$$
                         c\cup p-Z_c\cup\psi .
$$
At old places $\psi=0$ after passing to the positive field, and the prescribed local shifts pair trivially with $c$. At the new sites $c=0$, and the remaining two evaluations of $Z_c$ cancel by opposite additive line-kernel readings. Elsewhere all entries are unramified. This proves solvability for $C$. In particular the argument uses the old primitive evaluations, since just killing the new values of $c$ would not by itself suffice.

## Simultaneous completion of the two pairs

Keep a provisional solution $C=(\psi,p)$ for use in a duality identity, but **allow $p$ to vary** in the final system. Fix only $\psi$. The kernel module is
$$
 R=\langle u,y,z'\rangle\otimes\chi,
 \qquad gu=u+\theta_g z',\quad gy=y+d_g z'
$$
on the positive subgroup. Seek the remaining three cochains together, with the old full-tensor frames and allowed local shifts specified earlier. The affine equation for this triple has local solutions everywhere. The absolute equation over the group unramified outside the old and new sites follows by degree-two injection for $R$ as justified below.

The dual tests are cocycles $B=(P,Q,D)$ of signs odd, additive, odd respectively on the three dual coordinates. On the positive group
$$
             \partial P=\theta\cup D,\qquad
             \partial Q=d\cup D .
$$
At old sites $D$ satisfies the $K_z^\perp$ restriction. At split old sites the dual test annihilates the local scalar frame $g r-r$ as an $R$-valued cocycle. At such a site with $d=0$ it therefore annihilates $\theta y$, as required also for the separate local shift. These are just the annihilators of the allowable differences of old local representatives when $\psi$ is fixed. At a fresh site the tests annihilate the homogeneous graph for the three entries. Since $f z'=f y=0$ and $f u\in\langle z'\rangle$, $D$ satisfies the scalar graph and once $D$ vanishes there so do the graph defects of $P,Q$.

The two residues of $D$ agree by the reciprocity calculation with $F$. Subtract the common multiple of $\psi$ from $D$. The resulting old character is in $U_z$ since $\psi$ has zero old class. Its first Frobenius reading equals the common residue times $\tau(F_1)=1$, while $v_1$ kills $U_z$. Consequently $D$ is old and has zero local class at both fresh sites.

The residues of $P$ are equal. One cannot simply cite scalar reciprocity here since $P$ need not be a character. For this assertion take a scalar additive old class $a$ with $F(a)\ne0$. To use reciprocity one would need $a\cup\theta$ to have a primitive pairing appropriately with $D$. Instead the following direct observation avoids any such extra condition. The old character $D$ satisfies $\theta\cup D=0$ locally everywhere and admits an old global primitive $P_D$ of this product. Subtract $P_D$; the resulting ordinary character has the same two residues, and scalar reciprocity with $a$ proves their equality. The existence of $P_D$ uses the local hypotheses stated above and scalar degree-two injection. Thus one can subtract the common residue times
$$
                           (\tau',0,0)
$$
from the test. This is an allowed test by $d\cup\tau'=0$ at old places, and its obstruction value vanishes by the already solved first-pair equation. Indeed it only reads the $p$ component and the old and new $p$ conditions are exactly those of the provisional pair.

To find the residues of $Q$, use $(Q,D)$ as an $A^*$-valued cocycle against the provisional $C=(\psi,p)$. At old sites $C$ is a coboundary. At the new sites $D=0$, and the two contributions are, up to the common orientation, the $Q$-residues times $\tau(F_i)$. Thus the first $Q$ residue vanishes. After subtraction of the preceding torsion multiple we obtain
$$
                      B=B_0+n_2(0,X,0).
$$
Here $n_2$ is the second $Q$ residue, and $B_0$ is unramified outside the old set with zero local classes at both new sites. The old frame tests are imposed on the whole sum. It is important not to impose them separately on these two summands.

First handle the tests with $n_2=0$. Every old test $B_0$ with those old conditions has an extension $(A_0,B_0)$ to a cocycle in the full tensor dual. Indeed its only obstruction lies in $H^2(k,\mathbf F_3)$ and is the local cup against the translation of $r$ at each old site. This vanishes by the frame tests at split places, by local duality at nonsplit places, and by unramifiedness elsewhere. Scalar degree-two injection gives a global solution unramified outside the old set. Concretely the differential of the first coordinate in the dual cocycle condition is the contraction of $g r-r$ with the transported kernel test, with the corresponding signs. The coordinate $A_0$ on the line kernel is an additive character there. Choose a finite spanning list of these old tests and of their extensions before choosing the two primes.

The obstruction value of such an extendible test is computed by pairing the prescribed local full-tensor lifts with the full dual cocycle and summing. To see this, subtract one global provisional solution of the absolute affine equation. The subtracted global cup has sum zero and the remaining cup is exactly the local discrepancy pairing with the kernel test. All old contributions vanish because the prescriptions are full-tensor coboundaries modulo the allowed shifts. At the two fresh places only $A_0(F_i)$ times the unit scalar residue remains, so the sum vanishes by opposite readings. This simultaneous argument is important. Solving the second pair after freezing $p$ would give a second primitive coordinate of odd sign whose evaluations against the two $p$ residues need not cancel.

There is at most one additional test modulo the preceding space. After choosing site 2 and $X$, take the initial first Frobenius prescription with all the old readings and $X(F_1)=0$. If there is any test with $n_2=1$, choose one
$$
                       B_* = B_{0,*}+(0,X,0)
$$
satisfying all old frame tests and all new graph conditions. This is a check on finite data already specified, since $B_{0,*}$ is unramified outside the old set and its two new local classes must be zero. The requirements at site 1 on the old readings can include the finite list of all such old kernel cocycles before checking this. In particular there is no dependence on a mutual symbol of the two new primes. Even when $B_{0,*}$ does not separately satisfy the frame tests, the **whole** $B_*$ has a dual extension with first coordinate $Z_*$ by the same degree-two injection, now allowing ramification at site 2. There the line and the translation are trivial. Make $Z_*$ unramified at site 2 by subtracting a multiple of $X$ in its first coordinate.

The resulting obstruction is, up to the common tame orientation,
$$
              Z_*(F_1)+Z_*(F_2)\ \pm\ \xi_y(F_2).
$$
Indeed $B_*$ vanishes at site 1, and at site 2 its only ramified contribution is the residue one of $X$, pairing with the prescribed $y$ defect. Which sign occurs on that fixed defect is immaterial to the available adjustment. Replace the first Frobenius by its product with a suitable power of $[g_\theta,I_2]$ where $g_\theta$ is positive with $\theta(g_\theta)=1, d(g_\theta)=0$ and $I_2$ has $X(I_2)=1$. This leaves every old reading and $X(F_1)$ unchanged. On the full dual cocycle its commutator value is the difference between the translate by $g_\theta$ of the inertia value and the inertia value itself, since the line action is trivial on $I_2$. The inertia value is the $y$-coordinate functional. Translation changes it by a unit multiple of the $r$-coordinate functional. Thus the adjustment changes $Z_*(F_1)$ by a unit without changing the test space. All other tests with the same residue differ by a test with $n_2=0$, already dealt with. Chebotarev on the finite quotient including this last extension now gives site 1. Poitou–Tate yields the required full solution.

## Degree-two injection on the three-dimensional kernel

For completeness, the absolute equation above only needs injectivity on the particular obstruction arising from the fixed scalar, but one has the full injection after the usual enlargement. The dual of $R$ on the positive group has infinitesimal actions taking the $D$ coordinate to $-\theta P^\vee-d Q^\vee$ in the two lower slots. An everywhere locally trivial first class on this dual factors through the line and sign field by Chebotarev on the kernel. On the positive elementary group it is zero on every cyclic subgroup up to coboundary. Its $D$ entry therefore vanishes. Its values in the remaining two slots are a linear function of $(\theta,d)$ taking every vector to its own span. Such a linear map is scalar, hence the class is a coboundary of the top slot. Restriction to the positive subgroup detects the original class. For restricted ramification choose the initial auxiliary set killing the class group modulo three of the line field and containing Frobenii detecting all its cyclic subgroups. A strict test in any enlargement has zero character on the line-field kernel by the class-group condition and local triviality at the enlarged set, and the same cyclic calculation applies. Poitou–Tate proves the needed degree-two injection.

This proves the conditional two-prime transport. The hypotheses on the proposed new vector $w$ and on $v_1$ have to be checked for each desired change. In particular this lemma by itself does not prove that all the required first-group dimensions can be reached.
