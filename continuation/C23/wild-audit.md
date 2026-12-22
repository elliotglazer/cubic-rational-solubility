# C23. Audit of the additive wild chain

Snapshot 8983a79, C09, C16, C22, C24 working notes. I retain all marked lattice, first Kummer, analytic prime, and three-primary finiteness inputs of those notes. The first repair here is being incorporated by C03 in the two-prime argument. The second part is a shorter terminal inference **conditional on the stronger simultaneous projected matching of C22**, independent of the alternative toric profile.

## 1. Two-prime residue error and a repair

In C16/grassmann.md lines 72,96,98 the assertion that the two new residues of an odd character $c$ are equal by pairing with an old additive $a$, $F(a)\ne0$, is invalid under the displayed hypotheses. The correct formula is, up to the fixed tame sign,
$$
       (c(I_1)-c(I_2))F(a)=-\sum_{\rm old}\operatorname{inv}(a\cup c).
$$
The old additive space $H$ is relaxed, not subject to the annihilator conditions of an arbitrary dual test. Indeed $F(a)\ne0$ and injectivity of the localization imply that the old tuple of $a$ cannot vanish. As a scalar countermodel, take any functional $F$ on an old $H$ and an old tuple of odd readings extending $-F$ on $H$. With one prescribed new odd residue, this is precisely the Poitou–Tate compatibility for a character ramified on that new prime and unrestricted at the old ones. Additional local annihilator conditions constrain the old tuple, but they do not justify omitting it. Correct the proof as follows.

### Narrow the allowed pivots, without narrowing attainable final spaces

Require $F$ to be nonzero on $H\cap K_z$, in addition to killing $A=\langle s,\theta\rangle$. The spaces here include the local graph conditions at previous sites. This suffices for the $D$-coordinate in C16 line 96 because $D$ annihilates $K_z$ at all old places. Therefore its two residues agree; subtracting that common multiple of $\psi$ and using $v_1(U_z)=0,\ \tau(F_1)=1$ proves they are zero. The old $D$ vanishes locally at both new primes.

For the reachability check set
$$
  V=B^\perp/A,\quad T=((K_z\cap B^\perp)+A)/A,\qquad
                       B=\langle\tau,d,L\rangle .
$$
Use the fixed recording coordinates, with common scalar graphs elsewhere. Every current $H/A$ meets $T$ in positive dimension. Indeed $K_z$ contains the sum of the two additive elliptic conditions. Consequently
$$
 \dim(H\cap K_z)\ \ge\ h-k_1+
     \sum_v\dim K_{1,v}/(K_{1,v}\cap K_{2,v}).
$$
The sum tends to infinity at the split wild copies of C24. The final target $H_*$ has $U_z=0$ because the two odd elliptics intersect on $\tau-d$ and that line is excluded by the negative rational wild $F_e$ projection. Hence $(H_*/A)+T=V$. Starting with any $H/A$, reduce the excess dimension of intersection with $T$ by dropping one vector in that intersection and inserting any vector with projection outside the current image in $V/T$. Once the projection is surjective, the current space is described by $I=(H/A)\cap T$ and a graph $V/T\to T/I$. All subspaces $I$ of that dimension are connected by exchanges of one vector at a time. To change the graph, temporarily exchange $i\in I$ for $t\in T\setminus I$, retaining a chosen section of $V/T$. Exchange $t$ back for $i$ while retaining the section shifted by any linear functional times $t$. Such shifts span all changes of graph. At every step the hyperplane on the current space cuts its intersection with $T$. This is the required condition on $F$. If $T=I$ there is no graph to change. In the last $\theta$ witness of C24 §7, $w\in D_2$ belongs to $K_z$ and one may choose the temporary $x$ in $K_z\cap B^\perp$ outside $H_*$ when this is needed, using C24's spare filler dimensions. This keeps the intermediate projection surjective.

### A weak first pair avoids circularity

Keep $\psi$ fixed. For the provisional $C=(\psi,p)$ of C16 lines 68–78 require the old frame conditions but **no condition at the two fresh sites on $p$**. The absolute equation is unchanged. The scalar dual tests on the localization problem for $p$ now vanish at the new sites and are old. Take the old primitives $\partial Z_c=c\cup d$ as in C16. The closed expression $c\cup p-Z_c\cup\psi$ proves vanishing, by the prescribed opposite values of the old additive line-kernel characters. This solves the weak problem. It suffices for C16 line 104: in the reciprocity of $(Q,D)$ against $C$, the coefficient multiplying $p$ is $D$, already zero at both new sites. The other terms are exactly the old zero contributions and the two $Q$ residues times $\tau(F_i)$. Thus the first $Q$ residue vanishes without having solved the strong first-pair problem.

In the full dual test $B_{\rm test}=(P,Q,D)$ subtract the first residue of $P$ times $(\tau',0,0)$. This changes only the two $P$ residues, equally. This test has zero obstruction **independently** by C16's torsion-cup argument at line 72: pair an absolute lower lift of $d$ with the genuine two-layer torsion lift over $\tau'$, subtracting the specified genuine local lifts. The upper terms cancel and the only remaining term is exactly the scalar discrepancy against $\tau'$. At split old places a change by a multiple of $d$ contributes zero by the local hypothesis. The argument has no dependence on the missing equality of residues.

### Keep two private residues instead of one

After site 2 is fixed take $X$ as in C16, and take also an odd character $Y$ with residue one there, unramified elsewhere outside the old set. Such $Y$ exists by the old class-group hypothesis for Kummer characters. The first-site requirement $X(F_1)=0$ is imposed as before. One may impose $Y(F_1)=0$ too since the two private ramified directions have independent signs on the conjugates of inertia. Now write
$$
             B_{\rm test}=B_0+m(Y,0,0)+n(0,X,0).
$$
This is valid even though $P,Q$ need not be characters; the subtracted terms are genuine cocycles of the kernel dual and remove both outstanding residues. The old $B_0$ is unramified off the old set, and all its first-site readings and all values needed from $B_0$ at site 2 are fixed before choosing site 1. Indeed at both new sites the $D$ coordinate vanishes. Thus the homogeneous dual graph on $P,Q$ consists of the ordinary scalar graphs. Their slope at site 2 is already fixed, $t_2=X(F_2)$, by reciprocity with $\psi$ and $X(F_1)=\tau(F_2)=0$. Site 1 has zero residues after the subtraction of the torsion test and hence the graph requires just zero readings there. The old frame conditions are imposed on the whole test, not individually on $B_0,X,Y$.

The cases $m=n=0$ are exactly the old extendible tests of C16. For a basis of the remaining residue **subspace** of $\mathbf F_3^2$ choose full dual extensions of the tests with first entries $Z_j$, by the same scalar degree-two injection. The old frame condition on each whole test is what gives the local vanishing needed for this extension. Their first-coordinate inertia at 2 can be set to zero by subtracting multiples of $X$. The resulting obstruction values have a term $Z_j(F_1)$ with unit coefficient. All other terms are fixed: at site 1 only the $\psi$ residue is paired since the remaining test is zero there, and at site 2 the affine defects on $P,Q$ are the prescribed old $b^*,y$ readings. In particular neither defect involves the unknown $z$ graph correction.

Alter the first Frobenius by products of the two commutators
$$
                     [g_d,I_2],\qquad [g_\theta,I_2],
$$
where the positive elements have $(d,\theta)$ readings $(1,0),(0,1)$ respectively. Both preserve every old reading and both private character readings. On a full dual extension the commutator values are the translate minus the original value of the inertia functional with entries $(0,m,n,0)$. Acting on the affine basis $r,u,y,z'$ this changes only the first entry, by $-m,-n$ respectively up to orientation. These two functionals span the dual of the residue subspace. Hence the remaining values can be killed simultaneously. The actual first prime is selected only after these prescriptions by Chebotarev. This argument keeps the site-2-only $\theta$ witness of C24 §7 unchanged.

## 2. Direct terminal return when the two projected lifts match

Keep the notation of C23/result.md §10 and C22/terminal.md §§4–5. Use the two integral maps $\Pi=(-w^\dagger,B^\dagger)$. Their reduction reads $h,b^*$ up to units, and the reduction of $f:J\to Y^\chi$ is a fixed linear combination of these same two readings with independent vectors $Q,R$. Suppose that for the given terminal $X'_2$ there are global three-layer elliptic cocycles
$$
                   V'_3=(\lambda s'_2,D'_3)
$$
lifting $\Pi X'_2$ literally and matching **one and the same** local Kummer lift $X'_{3,v}$ of $X'_2$ on both projections at each old site. Over the positive subgroup it suffices to have cohomological agreement of the third digits since the remaining local coboundaries can be lifted using surjectivity on these two residual coordinates. Assume the projected first systems of C24 and the genuine $s-\theta$ of C23 §10. In particular $H^-[\lambda]=0$ and $f x'_2=0$ as there.

Choose an arbitrary global cochain lifting $X'_2$ through three layers. Adjust the last digit in $h,b^*$ to have projection $V'_3$, using simultaneous surjectivity of $\Pi$ on reduction. Call the result $Z_3$. Then **$f Z_3$ is a genuine Selmer cocycle** even though $Z_3$ need not be one. Indeed the differential of $Z_3$ is supported in the last digit, where its two projected readings vanish. Thus $f$ kills it. The same argument locally at old sites, applied to $Z_3-X'_{3,v}$, proves agreement with a Kummer lift after $f$. It is enough to check this over the sign extension by the local restriction–corestriction identity. At all good unused places the cochains can be unramified outside the designated set. At the three fresh places any local third Kummer lift of $X'_2$ has projected differences from $V'_3$ in the two scalar first Kummer graphs, since $V'_3$ there is itself locally Kummer. The two projected differences can be attained simultaneously by a last-digit Kummer on $J$: scalar ramification with split line action identifies the first Kummer with its unrestricted inertia reading in $M_J$, and $h,b^*$ are independent readings there. Their image already lies in the two scalar graphs by functoriality, so this achieves equality. This proves the local assertion at those places too.

The finite image of $f Z_3$ on $Y^-$ is killed by $\lambda$ since its truncation has image $f x'_2=0$. Hence that image is zero by $H^-[\lambda]=0$. Choose a global completed Tate Kummer $V$ agreeing with $f Z_3$ through three layers as cochains, lifting a coboundary to make equality literal. Now
$$
                 g V\equiv g f Z_3=\lambda^2 Z_3 \pmod{\lambda^3}.
$$
Thus $\lambda^{-2}gV$ is an integral Tate cocycle reducing to $\eta$. It is Kummer by saturation: $gV$ is Kummer and the quotient of Tate cocycles modulo coboundaries and Kummers injects into the torsion-free Tate module of the Weil–Châtelet group. This proves the return without computing any opposite radical.

A simultaneous matching hypothesis is essential here. One cannot adjust the $h$ projection after selecting the local $B^\dagger$ digits and assume they survive. In the stronger C22 approach, first use C16/oneprime.md to select the old scalar lower $A$ together with local $X_{3,v}$ realizing it. Use **those same** $B^\dagger X_{3,v}$ in the C09 ordered approximation. C22 §4 continues $A$ in the fixed scalar frames, and its §5 removes independent $\theta y$ corrections because $U_z=0$. The remaining $zK_z$ shifts from $w,w',\lambda F$ disappear on both projections to the required precision. This is the direct proof's intended input. If only the weaker local hypothesis of C16/terminal.md is used, its radical pairing proof is still needed.

### The last multiple of $\tau$

C09/terminal.md §8 gives the ordered comparison up to a last multiple of $\tau$ on the positive local group. That precision is enough even for the simultaneous version. Indeed take local two-layer Kummers $S_2,S'_2$ over $s,s-\theta$ and use the first Kummer
$$
            W_\tau=(w S_2-w'S'_2+\partial\widetilde b^*)/\lambda.
$$
The upper numerator is $z\theta-\theta z=0$. The two point contributions are genuine Kummers, so shortening with the chosen coboundary is a local Kummer; use the same geometric cobounding point divided at the lower isogeny step. The first $f$ image is $\tau R$, because $f w,f w'$ have order two and $f\widetilde b^*=R$ with first torsion digit $\tau R$. Equivalently $W_\tau$ has $h=0$ and $b^*=\tau$, just as in C16/terminal.md. Adding a suitable last multiple of $W_\tau$ to the local $X'_{3,v}$ therefore absorbs the extra term **without changing the other projection**. At additional good unramified sites an unramified pair of residual discrepancies lifts simultaneously because the map from $M_J$ to the two tested coordinates is surjective, and taking Frobenius coinvariants is right exact.

## 3. Audit log of the repaired chain

* I checked C16/c16move.tex after C03's edit. The provisional equation now has no condition at either new prime. Its dual tests already vanish there, and its sole later use in the $Q_*$ residue identity is insensitive to $p$ at both new sites. The normalized full tests are precisely the subgroup with zero first-site reading. To avoid a quantifier ambiguity, filter the finite list by that reading after a candidate first Frobenius is chosen. Do not require that a proposed Frobenius annihilate every possible test in advance. The commutator corrections preserve this filtered space. Neither normalized test imposes a new cut on the first scalar slope $t_1$.
* C24/grassmann.md's finite random-subspace proof has the necessary pivot margin after the rank estimates. In particular the local sum $M_z$ is all scalar characters at the quadratic wild sites, so $h+\dim M_z-n\ge 2N_P-1$. The upper bound on a conditional joint success after imposing the two row constraints only uses a loss of at most two on each individual row space. The rank-one union bound has cost at most $2\cdot3^{-6}$, and even $p_5>1/8$ gives the displayed positive lower bound. The last $\theta$ witness uses an odd projection of a commutator on the site-2 data. It does not alter the additive $b-b^*$ or ordinary character requirements, and the later corrections occur on site 1.
* C09/terminal.md §§2–3: the identities $x(Q\pm T_0)=\mp T(y(Q)\mp T/2)/x(Q)^2$ give the displayed moment ratio and $x(\lambda Q)=-(x(Q)^3+T^2)/(3x(Q)^2)$ gives the trace-zero plane. The global trace-zero vector determines the sign of the point after the ordering is fixed. The wrong local sign exchanges two distinct ordered neighborhoods. This remains true with $d=0$ locally because the labeling was chosen globally. The global division differs from the local comparison division by $E[\lambda^2]$, not by unrestricted $E[\lambda^3]$. This is precisely the last ambiguity just addressed.
* The plane class in the induced module has old local lifts, so the obstruction to a global lift vanishes by the Brauer injection for $\mu_3$. Local rescaling by base elements suffices by the diagonal exact sequence. That argument gives only an **elementary** Artin equality. C22/terminal.md §3 correctly imposes any higher Artin class by lifting the two Frobenii and adjusting their product in the relative abelianization. It would be incorrect to assume elementary equality implies equality at higher exponent. The cochains added in C09 §7 can have nonzero commutators on the line kernel. Only the exponent-three property on the positive subgroup killing $d$ is available after that step. C22's finite extension argument uses this weaker property.
* For the restricted-support injections in C09 §5 one can kill the class group outside the chosen set of the field $k(\mu_3,\sqrt[3]D)$ as well as that of the full line field, as indicated by C22. A strict class need not be locally trivial everywhere. Outside an enlarged old list of tests reimpose unramified local conditions on newly introduced good sites. Otherwise introducing new primitives can enlarge their own test spaces. The fixed compressed list in C22 avoids that cycle.
* The equations for $W_H$ in C22/terminal.md §1 are compatible with local duality because the dual map on roots of unity eventually vanishes at each of the finitely many contributing places. Finite dual exponent $3^a$ suffices. The commutator independence in §2 follows by extending a character from a subgroup of the abelianization to $\mathbf Q_3/\mathbf Z_3$ and then using $3w(g)=0$ in the old exponent-three quotient. It is essential there that $H$ be bilinear in additive characters.

## 4. Explicit residue countermodel and finite checks

To see the original problem in exact-dual scalar linear algebra, write $U=\mathbf F_3^8$ with standard basis $e_j$ and the corresponding dual basis. Set $H=\langle e_1,e_2,e_3\rangle$, $s=e_2,\theta=e_3$, $\tau=e_4^*, d=e_5^*, L=e_6^*$, $F=e_1^*|_H$, $w_1=e_4,w_2=e_7$. In the old coordinates and two fresh pairs of coordinates, write a class as $(x;m;f)$ with residues $m$ and Frobenius values $f$. Use the total pairing
$$
      \langle x,y\rangle + f\cdot r - m\cdot g
             \quad\text{against }(y;r;g).
$$
The full additive and odd global spaces can be modeled as
$$
 \begin{split}
  &(x+m_1 w_1+m_2 w_2;\ m;\ (F(x),-F(x))), &x\in H,\\
  &(y+(r_2-r_1)e_1^*;\ r;\ (y(w_1),y(w_2))), &y\in H^\perp .
 \end{split}
$$
They are exact annihilators, of dimensions five and seven. The switch $\psi$ uses $y=0,r=(1,1)$, so the new scalar slope is $(1,0)$. The odd class $y=0,r=(0,1)$ satisfies both fresh scalar graphs. Its old tuple is $e_1^*$, so the omitted old term against $e_1$ is one. With the first and fifth coordinates at different old places it annihilates permitted old changes supported on the $d$ line. With $M_z=\langle e_2,\ldots,e_8\rangle$ its old tuple even annihilates $M_z$. In that case $F$ fails the repaired pivot, as it must. With $M_z=U$ the repaired pivot is active but the old $d$-only test still has unequal residues. This is why one needs the extra $P$-residue control as well. This is a scalar countermodel to the invalid reciprocity step, not a claimed number-field realization.

`wild-check.py` verifies the exact-dual countermodel, all six possible subspaces of $(n_P,n_Q)$ for the simultaneous controls, and all initial-to-target paths for quotient dimensions $(\dim V,\dim(H/A),\dim T)=(3,2,2),(4,2,3),(4,3,2)$. In these checks 13, 130, 40 initial spaces reach every one of the 12, 117, 36 allowed targets respectively via the restricted pivots, with maximum shortest length two. The all-dimensional argument is the linear proof above.
