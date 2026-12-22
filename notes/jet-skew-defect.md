# First-order defects in the exceptional tests for the higher lift

Proof for audit, 21 December 2026. This supplements [jet.md](jet.md), [jet-relative-audit.md](jet-relative-audit.md) and [jet-exchange.md](jet-exchange.md). It uses the relative-complex convention of those notes. It works at even as well as odd steps, including a special argument at step two. It neither bounds a Tate–Shafarevich group nor establishes the geometric marking.

## 1. Statement

Use the notation and auxiliary prime hypotheses of jet.md. Take a semilinear CM lattice $D$, free over $\mathcal O=\mathbf Z_3[\zeta]$ with $\lambda=\zeta-\zeta^2$, and $F=D/\lambda D$. It is unnecessary for $D$ to be principally polarized. Write $D_a$ for the scalar cubic twist, and $D_2$ here for the untwisted reference module **of length two**. Require the comparison $0$-cochains at the old places to be zero on the residual layer as in jet-relative-audit.md §2. Allow the scalar changes at split old places of its §3 if applying the step-two argument below.

At step $n\ge2$, assume there is a solution through length $n$. A test on the top obstruction has coefficients in $F^*\chi^{n+1}$. The residual exceptional test is $y=Lx$ where $\Phi_0(v,w)=(Lw)(v)$ is equivariant with values in $\mathbf F_3\chi^{n+1}$ and
$$
                  \Phi_0(v,w)=\sigma\Phi_0(w,v),\qquad
                  \sigma=(-1)^{n+1}.
$$
Here and below one may take a subspace of the tests if allowing changes of the final local comparisons. Assume the full-image hypothesis for $x$ on the kernel of the **linear** data including $D_2$, the signs and any additional necessary fixed fields. This is the hypothesis of jet-exchange.md §1, and never means the kernel of the cocycle fields.

Say a residual form has a first lift if it lifts to an equivariant sesquilinear form, linear in the first variable and conjugate-linear in the second, on $D_2$ with values in
$$
           J/\lambda^2,\qquad J=\mathcal O(1)\chi^n .
$$
The action on $\mathcal O$ is semilinear with sign $\chi$. Impose the same symmetry with conjugation on the right. Symmetrization by $1/2$ makes the symmetry requirement automatic for a lifting of the given residual form. Equivalently the lift is a homomorphism to the conjugate $\mathcal O$-dual with these coefficients.

**Claim.** In addition to the nonexceptional tests of jet.md one can solve simultaneously for a complement in the exceptional space to the forms admitting a first lift. More precisely one can prescribe their values while solving all lower equations, working modulo any allowed terminal local changes. The argument does not say a form with a first lift always has zero obstruction. Form-by-form reductions, an actual integral map with the correct adjoint, or further arguments are needed for those. At step two one uses the allowed scalar changes described above.

In this assertion test representatives that differ by a global coboundary give the same obstruction on solutions of the lower equations. Distinct forms on $F$ give distinct exceptional classes since $x$ has full image on the kernel of the linear data. Take linear sections for every choice of a lift or representative used in the argument.

## 2. Dual lifts of the individual cocycles

Put $m=n-1$. Changing the solution through length $n$ by a relative degree-one cocycle with coefficients in $\lambda^m D/\lambda^{m+1}$ preserves all lower equations. On the last obstruction the variation is the Bockstein for the two successive layers with indices $m,m+1$. A local invariant $u_v\in(F\chi^m)(k_v)$, applied just to the comparing $0$-cochain, is one of these changes. It preserves the zero residual comparison since $m>0$. By local duality tests annihilating all these changes have $y_v$ lifting through the dual length-two module. This last assertion follows also by adjunction of connecting maps on the local Tate complexes.

In detail put $D^\natural=\overline{\operatorname{Hom}_{\mathcal O}(D,J)}$. Denote its natural pairing by $[V,W]$, conjugate-linear in $W$. On the successive layers in question the pairing
$$
            \left[\, \lambda^m V,W\,\right]_{\lambda^{m+1}}
                                  \quad(\bmod\ \lambda^{m+2})
$$
means reduction at length two followed by extraction of the coefficient of $\lambda$ after factoring out $\lambda^m$. It is a perfect $\mathbf F_3(1)$-valued pairing between the two length-two modules, the second being $D^\natural/\lambda^2$. The top submodule in the first pairs against the residual quotient in the second. Thus the dual lift required for $y$ is a cocycle $Y_2$ with values in $D^\natural/\lambda^2$.

Such a lift exists globally with ramification allowed at finitely many extra good places. Its obstruction in unrestricted $H^2(k,F^*\chi^n)$ is locally zero, by the preceding local invariants argument at old places and the existence of unramified lifts elsewhere. Its globally locally trivial subgroup is zero by Poitou–Tate. Indeed a locally trivial class in the dual $H^1$ restricts to zero on the kernel of the finite residual action by Chebotarev, and the central negative sign kills the inflation group. Add the finitely many necessary places to the old set, assigning compatible unramified targets for $X$. The exceptional space under consideration is finite and only shrinks under additional local tests. Bases can be chosen with all $Y_2$ unramified outside the resulting set. If preferred one can instead project out the full Bockstein variation globally and require $Y_2$ unramified off the chosen set by compact-support duality.

It is important that an individual *cocycle* $Y_2$ lifting $Lx$ exists, although no equivariant *form* lifting $L$ need exist. Adjust representatives so its reduction is literally $Lx$.

## 3. A relative product identity and the degree drop

Choose an arbitrary integral lift $\Phi$ of $\Phi_0$ satisfying $\Phi(v,w)=\sigma\overline{\Phi(w,v)}$, without requiring equivariance. Regard it as a degree-zero cochain on the hom module of sesquilinear forms with values in $J$. Then
$$
                              d\Phi=\lambda C .
$$
This equality holds independently of every scalar cubic twist since the two scalar factors cancel. Use bracket notation $\Phi(U,V)$ and $C(U,V)$ for cup followed by evaluation, with the indicated coefficient cochain first. Hence
$$
 d\Phi(U,V)=\lambda C(U,V)+\Phi(dU,V)+(-1)^{\deg U}\Phi(U,dV).
$$

For a choice of the auxiliary twists let $X,b_v$ be the cochains after elimination in jet.md §2. Use $t_v$ for the transported prescribed local cocycle, $e=dX$, $\eta_v=X_v-db_v-t_v$. Include all auxiliary primes in the relative pairing, with target zero. At these added acyclic primes extend the comparing cochains linearly to first order in each filtration by solving $h_v(X_v-db_v)=0$, with $h_v$ a lifted residual left inverse to $d$ on degree zero. Such left inverses exist by $H^0=0$ and $h_v d$ is invertible by the same finite series as in jet.md. When $e$ vanishes through any given length, $\eta_v$ vanishes through that length by $H^1=0$. This auxiliary filling has the same distinct-variable filtration bound as the original elimination. At the auxiliary primes the residual $b_v$ need not be zero.

In the relative complex of $J$ consider the degree-two cochain
$$
     \mathcal S=(\Phi(X,X),\ \Phi(b_v,X_v)-\Phi(t_v,b_v)).
$$
Direct expansion gives
$$
\begin{split}
 d_{\rm rel}\mathcal S
 &=\mathcal C+\mathcal E,\\
 \mathcal C
 &=\big(\lambda C(X,X),\
       \Phi(t_v,t_v)-\lambda C(b_v,X_v)+\lambda C(t_v,b_v)\big),\\
 \mathcal E
 &=\big(\Phi(e,X)-\Phi(X,e),\
       \Phi(\eta_v,X_v)+\Phi(t_v,\eta_v)-\Phi(b_v,e_v)\big).
\end{split}                                                   \tag{1}
$$
Here $e_v=d\eta_v$ because $t_v$ is closed. The sign of the local component uses the cone differential $(d,-d+\mathrm{res})$.

Modulo $\lambda^{n+1}$ project $J$ to the $\mathbf Z_3$-coordinate of parity $n$ in the basis $1,\lambda$. This quotient coordinate has the ordinary Tate action and length $d=\lfloor n/2\rfloor+1$ over $\mathbf Z_3$. On it conjugation acts by $(-1)^n$. Extend the compact-support trace on degree-three cocycles for $\mathbf Z/3^d(1)$ to a linear functional on all relative degree-three cochains. This can be done because $\mathbf Z/3^d$ is self-injective, or by extending one generator at a time using the elementary divisibility criterion. This functional kills all boundaries and agrees on top residual cocycles with the trace in $\mathbf F_3(1)$ times $(-3)^{\lfloor n/2\rfloor}$. Write $\ell_n$ for projection followed by this functional. Use the same functional for all parameter choices with a fixed set of auxiliary primes.

When $E=(e,\eta)$ starts in grade $n$, the value $\ell_n(\mathcal E)$ is twice the ordinary obstruction paired with $Lx$, embedded at the top grade. To check the local correction, the cone product of an absolute degree-one cocycle with a relative degree-two cocycle uses the negative local product. In (1) replacing $\Phi(t_v,\eta_v)-\Phi(b_v,e_v)$ by $\Phi(X_v,\eta_v)$ changes the result by a local differential, since $X_v-t_v=db_v+\eta_v$ and $d\eta_v=e_v$. Products of two errors or a top error with $\lambda C$ vanish. Finally $\sigma(-1)^n=-1$ and compact-support cup is graded commutative with absolute cup. The two contributions therefore agree.

Thus on lower solutions the desired test is represented, with the natural top-grade normalization, by
$$
                            -\tfrac12\ell_n(\mathcal C).             \tag{2}
$$
This formula defines a function **on all parameter choices**. Each term involving $l$ distinct variables has filtration at least $l+1$, except the fixed term $\Phi(t_v,t_v)$, which is independent of the choices by cancellation of the transports. The assertion includes the actual twisted action in the cup since each nonconstant scalar contributes a factor $\lambda$. In particular (2) has support at most $m$ on the input variables without requiring any prior vanishing of squarefree terms. Its mixed term of support $m$ is multilinear. These conclusions also apply at old split places to independently variable scalar transports.


## 4. Identifying a mixed coefficient of (2)

For $m$ distinct directions project to the part odd in each one, using representatives $0,1,-1$ and $(f(1)-f(-1))/2$ in the relevant coordinate. Since (2) has the asserted support bound, this extracts exactly the coefficient on those directions. To compute it from $-\mathcal C$ one may equally compute it from $\mathcal E$ by (1), since the functional kills boundaries for every choice of parameters.

Here is the extra precision needed on the $\mathcal E$ side. Use
$$
       R=\mathcal O/\lambda^2=\mathbf F_3[s]/s^2,\quad
       z_j^2=0\quad (j=1,\dots,m),
$$
where $s$ stands for the extra step $\lambda$ and the $z_j$ for distinct first-order changes. Give $s,z_j$ sign $\chi$, and negate them under conjugation. In the squarefree ring use $D_2$ with its action twisted by $\prod_j(1+z_j A_j)$, using the normalizations of jet.md. The reference $X_2$ is the reduction of the initial solution. The coefficient on a subset $I$ represents terms in grades $|I|, |I|+1$, with $\lambda^{|I|}$ factored out. In the actual inverse formula for the elimination, contributions odd in every indicated variable through these two grades are computed exactly by this formal operation. Indeed
$$
     \zeta^{a b}-1=\lambda a b/2+\lambda^2 a^2 b^2/2\bmod\lambda^3
$$
for signed representatives. A repetition or quadratic contribution in a single direction in the extra grade is even in that direction, and integral carries cost two grades. Inverse and projection operators use the appropriate two parities as in jet.md. This argument is about odd mixed differences of *cochains*, before evaluating arbitrary digits. A constant error of the reference has filtration at least $n$, so does not enter the indicated nonempty mixed coefficient. The same reasoning handles old comparison cochains and the acyclic local fillings.

For the selected tuple require
* the error vanish on every proper subset of the tuple through both its indicated grades,
* the error on the full tuple vanish through the first of those two grades.

These are formal equations only. Under them the only term of $\mathcal E$ at the indicated odd coefficient is the full-tuple error in the extra grade, paired twice against $Lx$. One checks this by the same relative product calculation in §3. Thus (2) has the mixed coefficient given by the relative trace pairing of the two-grade full-tuple error with $Y_2$. The value is independent of the choice of $Y_2$ since the residual full-tuple error is zero. For computations use the entire dual lift of $Y_2$ through the formal ring of the first $m-1$ directions. The extra coefficients of that lift do not affect the pairing because of the proper-subset requirements. This last observation facilitates the relative product calculation with the last variable.

## 5. Realizing those conditions for $m\ge2$

Prepare $m-1$ blocks exactly by the pool argument of jet.md §3, but through the extra grade for the first-factor module and the needed dual modules. More explicitly at a subset of size $l$ a two-grade error that has all proper errors zero is a relative cocycle for $D_2\chi^l$. Its zero class is equivalent to the vanishing of the two residual elimination projections, successively. For the implication from a zero class to a zero *eliminated cochain* in both grades one must take care: the higher coefficient can be changed by a lower-grade relative cocycle. This is the Bockstein ambiguity. The next paragraph specifies exactly how to avoid it when choosing the last variables.

In a preparatory pool one may impose both residual elimination projections to be zero directly, since they are linear in the new variable. Impose these for the reference and, separately, analogous formal lifts for bases of the residual dual modules in both parities. Also prepare the indicated $Y_2$ through both grades on all these subsets. The following distinction matters for subsets containing the last variable.

**The issue.** For a proper subset involving the last variable, mere vanishing under length-two dual tests permits a Bockstein from a lower-degree-one class to survive the chosen elimination. Therefore one cannot infer the second residual vanishing for an arbitrary fixed splitting from that test. Equivalently, replacing the last dual number coefficient by a chosen lift of each individual residual dual test is not justified when arbitrary residual tests do not lift. One could vary lower-grade cochains to deal with this issue, then verify all subsequent compatibility. Instead use the corrected product calculation below, requiring only residual vanishing on subsets involving the last variable.

**A procedure without that ambiguity.** In the squarefree ring on a chosen tuple of the first $m-1$ blocks let $P,Q$ be formal absolute cocycles lifting $X_2,Y_2$. As above one prepares these through the extra grade, with the transported prescribed local data for $P$ and transported initial restrictions for $Q$. Write the last variable $w$, the action it introduces as $1+w B$, and the eliminated full cochain as $P+w R'$, suppressing local components. Require only that the **residual** $w$-errors vanish for every subset, including the full tuple. The errors with $w$ in the extra grade may remain, so write those as $s w T$ with $T$ a formal relative cocycle on the first blocks at residual precision. The $w$-independent part is error free through both grades. In calculating $\mathcal E$ at the full mixed coefficient, all terms therefore use only the reduction $P_0$ of $P$ modulo $s$, the reduction of $\Phi$, and the $s w$-part of the error. The same local and global identity of §3 now gives twice the product of that error with $L P_0$. In this notation $L$ is applied to the D-component of each coefficient, with the target twist as indicated by the signs. The residual dual deformation $L P_0$ is a cocycle, since $L$ is equivariant and linear and the scalar twists commute with it.

The point is that one needs **$Q\bmod s=L P_0$ on the whole preparatory ring**, not merely at the origin. This is an available constraint during preparation. Use literally $L P_0$ as the prescribed lower dual cocycle. Correct only its extra coefficient, starting at $Y_2$. For each new subset with its proper subsets solved, the remaining error belongs to the top residual layer alone. Its cohomological projection is a linear function of the new direction. Include this as one more requirement when taking the kernel in the pool. This gives the desired $Q$ by induction with the indicated transported local targets, since locally $P_0$ has exactly the transported reduction modulo a coboundary and one may use $L$ of the comparing cochain on that layer. At acyclic places there is no local condition to solve beyond the automatic coboundary.

Consequently the mixed coefficient of (2) is computed by pairing the **whole** $w$-error with the whole $\overline Q$, using the coefficient of $s$ and of the product of all the earlier variables. The symbol $\overline Q$ here indicates the pairing's conjugate-linearity in the second argument. Since $Q$ is a cocycle through both grades, the differential of $R'$ disappears in the relative trace. In the relative local components the same calculation as jet-relative-audit.md §1 leaves the primitives $b_vP$ at old places for $B=db_v$ and $-B\cup t$ at acyclic places for $P=dt$. The global term is
$$
        B\cup G_J,\qquad
        G_J=\big[[P,Q]\big]_{s z_J},\qquad
        z_J=\prod_{j=1}^{m-1} z_j ,
$$
with cup understood. Its second factor has trivial coefficient, since $(n+1)+1+(m-1)$ is even. It is locally zero in cohomology because $J$ is nonempty and the transports cancel. Adjust a global primitive by characters at the earlier primes as in jet.md §4. Poitou–Tate on the trivial coefficient, or the Brauer group after adjoining $\zeta$, gives the primitive. The local-inertia adjustment is made after the usual fixed enlargement generating the class group modulo three. No first lift of arbitrary dual test classes was used.

For the residual $w$-constraints use the ordinary residual preparatory lifted tests of jet.md. The empty subset is imposed by its §5. On nonempty subsets use ordinary primitives for every residual dual basis, as in that note. An order-two initial Frobenius on all these finite fields gives zero for all of them. The commutators in §6 leave all proper-subset residual constraints fixed. They prescribe the new mixed coefficients with the full residual constraints still held at zero. There is no need to impose conditions on tuples using more than one variable from the last block because the support bound for (2) already holds with no assumptions.


## 6. Independent increments

Normalize the private inertias $\tau_j$ and choose $h,h'$ as in jet.md §6, in the kernel of the linear data including $D_2$, adjusting the first Kummer directions to zero by private inertia. This adjustment preserves $X_2,Y_2,x$ and all old residual dual tests. Put
$$
            l_J=[\tau_1,[\dots,[\tau_{m-1},h]\dots]],\qquad
            c_J=[l_J,h'] .
$$
On $l_J$ the cocycle values are $z_J X_2(h)$ and $z_J Y_2(h)$ through both grades, even though the preparatory lifts themselves need not be unramified at the indicated inertia. The final commutator fixes all the cocycle data and all primitive values for shorter tuples. For the top tuple, the increment of the primitive with differential $G_J$ is
$$
    \big[-[X_2(h),Y_2(h')]+(-1)^{m-1}[X_2(h'),Y_2(h)]\big]_s .       \tag{3}
$$
Indeed on the subgroup of the two entries of this last commutator, the primitive measures the negative antisymmetrization of the cup. The sign in the second term is from conjugating the $m-1$ squarefree variables. The corresponding residual increments for ordinary tests $w_0\in H^1(k,F^*\chi^{m+1})$ are
$$
       -(w_0(h'))(x(h))+(-1)^{m-1}(w_0(h))(x(h')).                    \tag{4}
$$
Primitives are normalized so the same common nonzero scalar from the final local Tate invariant may be omitted in these two formulas.

Use bases of $D_2$ and its conjugate dual and write $X_2=x+s x_1$, $Y_2=Lx+s y_1$. If $x(h)=0$, equation (3) becomes
$$
                    (-1)^m\,(y_1(h)-Lx_1(h))(x(h')) .
$$
This follows directly by conjugating the second argument and using $\sigma=(-1)^m$. If a linear combination of (3) were a combination of (4), we would thus have, after absorbing a sign into $w_0$,
$$
            y_1(h)-L x_1(h)-w_0(h)=0\quad\text{when }x(h)=0.
$$
All these cochains are additive on the kernel of the linear data, and the inertia adjustments do not change their values. Full image gives a linear $A$ with $y_1-Lx_1-w_0=A x$ there. Thus on this kernel
$$
                Y_2-s w_0=(L+sA)X_2 .
$$
Conjugate by arbitrary global elements. The left side is the restriction of a cocycle on the dual length-two module, since $w_0$ has precisely the required sign. The equality shows the linear map $L+sA$ intertwines the two actions on the image of $X_2$, and therefore on the full module by generation modulo $s$. This contradicts the absence of a first lift. This uses no decomposition into absolutely irreducible constituents.

Thus one can prescribe (3) independently with all (4) held at zero, for any linearly independent forms modulo the first lifts. Take an order-two initial Frobenius on the finitely many fields including the primitives. Multiply by products of the $c_J$. Chebotarev gives a last prime realizing the prescribed values. The empty-subset conditions (jet.md §5) are fixed because $m-1\ge1$ and the commutators use an earlier private inertia. Distinct tuples act independently on the indicated top products. This completes the mixed-coefficient prescription.

## 7. Step two

Here $m=1$ and there are no preparatory directions. Prescribe the first residual equation and the extra pairing together. For a candidate scalar character $B$, local transport $b_v$ with $db_v=B$ and the reference $X_2$, use the relative class
$$
 \mathcal B=(B\cup X_2,\ b_v X_2) ,
$$
with $-B\cup t$ at the new prime for $X_2=dt$ there. This is the first-order variation in the formal variable through the dual-number coefficient. The same formula applies at the old places when the starting local comparison is nonzero, by subtracting the appropriate relative boundary as in jet-relative-audit.md §1. Pair its residual projection with every residual test $w_0$ of the first equation. Also pair the full class with each $Y_2$ and take its $s$ coordinate.

At an old split place, changing $b_v$ freely changes these joint values by the local invariant of the corresponding scalar times
$$
                 G=[X_2\cup Y_2]_s + (x\cup w_0)
$$
with evaluation understood and a common sign immaterial. This is exactly multiplication of the target by a power of $\zeta$, permitted here independently at each split place. It follows that for every test on the joint values annihilating these changes the displayed $G$ is locally zero in cohomology. At nonsplit places $H^2(k_v,\mathbf F_3)=0$, and elsewhere everything is unramified. Choose primitives as in the empty-subset case in jet.md. For new Frobenius of order two on the data, the primitive gives zero. Multiplying by $[h,h']$ shifts the values by the sum of (3) and (4) with $m=1$. These commutators use only elements fixing the linear length-two data, so preserve the cocycles, and they fix the ray data. The independence argument of §6 applies unchanged. In particular any linear functional annihilating both the transport increments and these Frobenius increments has zero component in the additional test space. Hence the first projected equation can be kept zero while prescribing all the extra pairings, with the actual old transports chosen as necessary. The usual 3-primary ray choice supplies $B$ with the new prime as its only nontrivial valuation modulo three outside the old set, and local cube roots at the old set.

To check that these variations solve the *actual* second-step problem, the first residual equation is linear in $B,b_v$ and the reference solves it. Once its class is zero, elimination makes the residual first-order error cochain zero. Formula (2) in this case is a constant plus a linear function of $B,b_v$, since $\lambda C$ has only one further grade and the local transported products are fixed. Its variation can therefore be calculated by the odd part in a formal direction scaling $B,b_v$ together. At that odd coefficient (1) gives the trace of the relative variation paired with $Y_2$, because the residual error is zero. The terms from the changed unknown cochains disappear by the relative differential exactly as in §5. Thus the variation is the prescribed one, regardless of the terms even in the scalar direction in the original, uncorrected obstruction. Set it equal to minus the original additional test values.


## 8. Extracting an actual twist

For $m\ge2$ use $m$ blocks in §§5–6 with the diagonal tensor on arbitrarily many private tuples for each extra test, as in jet.md §7. The ordinary lower output through grade $m$ has zero full mixed terms across those blocks, since its only such terms are residual and the full-tuple residual constraints were imposed. Terms involving several variables in a block but missing another block do not matter. Each coordinate has bounded support size, and the probability of the lower-zero event is bounded below independently of the number of tuples by the digit-indicator argument in jet.md §7. On that event the values (2) are in the top subgroup. Use character expansion of the lower-zero indicator, extending characters of the top subgroup to the bounded output group for (2). A nontrivial character of the additional tests has negligible average even after multiplication by any character of the lower output, by the repeated Cauchy–Schwarz argument on the prescribed multilinear diagonal tensor. Thus realize the extra values, solving the lower equations. No conditioning on ternary supports is needed here.

Use the resulting twist as reference and add its new silent primes to the protected set. Apply the ordinary $n$-block construction of jet.md for the remaining nonexceptional tests. Include (2) on the additional exceptional tests as part of the lower output, now of support at most $n-1$ and zero at the reference. This again gives a positive lower bound for the enlarged lower-zero event. In this second construction it is enough to use the product identity (1) and its support bound. The two-grade commutator preparation is no longer needed. This finishes the stated claim, including for $m=1$ after using §7. Any claims about remaining forms with first lifts still need their own proof.

## 9. Application to the monomial lattice

Use [neighbor-skew.md](neighbor-skew.md), with its hypotheses on $K,\rho,\tau,\chi$ and the full-image hypothesis above. We consider only $K\ne0$ with every coordinate character nonzero. For this principally polarized lattice we identify forms with endomorphisms or maps to the $\chi$-twist by the Hermitian pairing. On a rotation or permutation element $g$ with $\chi(g)=1$ and with scalar signs removed, let
$$
               J_g Z=(g-1)\widetilde Z/\lambda\bmod\lambda
$$
for $Z$ fixed residually. This has values in the coinvariants. Common scalar slope terms commute with all the maps below. On fixed vectors $X,Y$ the pairing $\beta(Y,J_g X)$ is well defined and symmetric by first-order unitarity. A lift of $L$ requires
$$
         \beta(Y,J_g LX)-\beta(L^\dagger Y,J_g X)=0                 \tag{5}
$$
whenever $X,Y$ are fixed. Indeed the difference lies in the image of $g-1$ before taking the pairing.

Use the pole $t$, the middle coordinates, the bottom $u$ and the external coordinate $i$ of neighbor-skew.md. For a fixed vector in the root part, $(g-1)r\in3\Lambda$, so the nonscalar first discrepancy lands on $i$ alone. The nonscalar discrepancy for $i$ is represented in the root quotient by $(g-1)\ell$, $\ell=(1,-1,0)/\lambda_d$. Thus the nonscalar form $J_g$ on the fixed vectors pairs only between $i$ and root vectors.

* If a pure cyclic permutation $\rho$ is available, $i,u,t,\mathbf e$ are fixed. Then $\beta(u,J_\rho i)\ne0$ by the change of $(1,-1,0)$ by a nonzero multiple of $\mathbf e$ modulo three. Moreover $\mathbf e$ has a fixed integral lift. The exceptional skew map with $A(t)=i$, $A(i)$ a nonzero multiple of $u$, $A(u)=0$ fails (5) with $X=t,Y=u$. Thus the special step-two argument does not need the local exclusion of this map by a mixing prime. In the symmetric case subtract the identity as in neighbor-skew.md §7. The $i$-projection fails (5) with $X=i,Y=u$. With that coefficient removed, $t\mapsto u$ fails (5) with $X=t,Y=i$. The other possible directions for $K=\mathbf e^\perp$ or $\langle\mathbf e\rangle$ are the exchange with $\mathbf e$ and the middle form $\mathbf e\mathbf e^t$, and neither affects these two tests.
* If $K=\mathbf e^\perp$, with or without permutation, write $d=(0,1,-1)$, $g=n_d$. The vectors $i,\mathbf e,X=e_1$ are fixed and $\beta(\mathbf e,J_g i)\ne0$ because the middle contribution of $(g-1)\ell$ is proportional to $(0,-1,0)$ modulo $\langle d\rangle$. With $t\mapsto u$ already excluded or lifted, the possible additional symmetric terms are the $i$-projection, the exchange of $i$ with $\mathbf e$, and $Z\mapsto(\mathbf e\cdot Z)\mathbf e$ on the middle space. In (5) use the ordered input and testing pairs $(X,\mathbf e),(\mathbf e,i),(X,i)$ successively. Since $\mathbf e$ is isotropic and the middle-middle nonscalar discrepancy vanishes, these tests force the exchange, the $i$-projection and the middle rank-one term, respectively, to be zero. In particular no nonzero combination of these directions lifts to the first order.
* Without permutation, if $K$ is full or has a repeated nonzero coordinate after sign conjugations, neighbor-skew.md §7 supplies actual integral symmetric lifts except for the $i$-projection. Take an available rotation with first two entries nonzero, and after sign choices equal. Its discrepancy for $i$ pairs nontrivially with the fixed middle vector $(1,-1,0)$. This excludes the $i$-projection by (5). All the skew maps lift in these cases. A rank-two subgroup with three pairwise distinct signed nonzero coordinate characters is conjugate to $\mathbf e^\perp$, already treated.
* If $K=\langle\mathbf e\rangle$ and $\rho$ is present, the middle term $\mathbf e\mathbf e^t$ lifts by this same matrix on the internal coordinates. It preserves both lattices, commutes with the common scalar and permutation, and kills the external generator. The first-order single-element test above for the exchange with $\mathbf e$ no longer applies, but simultaneous commutation gives a contradiction as follows.

Use actual lattice vectors $t_0=\mathbf e/\lambda_d$, $u_0=\lambda_d m_1$, $i=\lambda(m_1-m_2)/\lambda_d$, and $m_j$ the three integral middle basis vectors. Together these give an $\mathcal O$-basis. Indeed the $\lambda_d m_j$ are expressible using $t_0,u_0,i$, and these vectors together with the middle ones span $R_0+\lambda\Lambda$. The Hermitian lengths of $i$ and $m_j$ are respectively $4$ and $2$ for the trace metric, and $i$ is residually orthogonal to the root part. Thus normalize the symmetric exchange as
$$
                       L i=\mathbf e,\qquad Lm_j=-i .
$$
Take $\rho$ sending $m_1$ to $m_2$ and $m_2$ to $m_3$. A lift commuting with the common rotation commutes with $\delta=\lambda_d$. In length two the identities are
$$
 \delta m_1=u_0,\quad \delta m_2=u_0-\lambda i,\quad
 \delta t_0=\mathbf e,\quad \delta i=\lambda(m_1-m_2),\quad
 \rho i=i-\lambda(t_0+u_0).
$$
The last identity is obtained from the integral equality $\rho i=-2i-\lambda(t_0+u_0)$. Write $\widetilde L m_j=-i+\lambda(a_jt_0+\cdots)$, with the dots on the other five basis vectors. The middle projection of $\delta\widetilde L m_j$ is $\lambda(-m_1+m_2+a_j\mathbf e)$ because modulo $\lambda$ none of the other five basis vectors maps to the middle under $\delta$. From $\widetilde L(\delta m_2-\delta m_1)=-\lambda\mathbf e$ this gives $a_2=a_1-1$. But $\rho\widetilde Lm_1=\widetilde L m_2$ gives $a_2=a_1+1$, a contradiction. This argument rules out even a lift without any symmetry requirement.

Combining these cases with the actual geometric lifts of neighbor-skew.md §§3 and 7 accounts for the exceptional forms in the simultaneous-conjugation monomial cases listed here. With a permutation the nonzero invariant subspaces $K$ are the full space, the augmentation plane, and the diagonal line, since $\rho$ is one Jordan block. Without a permutation individual coordinate sign changes as in neighbor-skew.md suffice.

These are statements about the auxiliary lifting problem. They do not remove other uses of a protected prime, for example exclusions inside Selmer groups of the elliptic factors.
