# Testing a non-removable higher discrepancy by one mixed observable at level two

Research draft, 22 December 2026. This strengthens fano-witness §§1–4. The level-two version handles **inflated and non-inflated** discrepancies by the same argument, without cyclicity of the line group and without assuming higher rigidity of the unknown tester. See fano-witness §§5–5b for the initial self terms, fano-witness-initial for initial affine notation, and fano-quadratic-tower for the proposed joint lifting machinery. Neither the full tower nor the prerequisite for the initial two-layer comparisons is claimed proved here.

## 1. A mixed observable that must vanish if a dual comparison lifts

Use $T_b=T\chi^b$, $T_{b,l}=T_b/\lambda^l$, with pairings as in fano-witness §1. For $j\ge2$ and a parity $p$, put $\mathcal K_j=\mathcal K_{j,p}$ for the $\mathcal O$-linear maps
$$
 \Pi:T\to T_p,\qquad\Pi^\dagger=(-1)^p\Pi,\qquad
 R_p(g)\Pi R(g)^{-1}-\Pi\equiv0\bmod\lambda^j .
$$
Let $D_\Pi$ be the discrepancy divided by $\lambda^j$ and reduced modulo $\lambda$, a cocycle for $\chi^{p+j}\operatorname{Ad}\rho$. These data are independent of scalar twisting.

Give $(j,p)$ any number of private marks $a$ on copies of $T_{p+j}$, with actual Kummer Selmer lifts $A$ through length $j$. Suppose the positive mark has a Kummer Selmer lift $X$ through $j+2$. Require local lifts to every higher precision considered, with the prescribed comparisons. Consider
$$
          \mathbb B_\Pi(X,A)=\langle\Pi X,A\rangle_{j+2}.
$$
The right side pairs $T_{p,j+2}$ with $T_{p+j,j+2}$. Its discrepancy $\mathbb C_\Pi$ has level at most two, so its pure observable $\mathcal I_\Pi$ is defined by the length-two global data and the indicated local comparisons.

**Necessary condition.** Suppose a residual test $y$ of sign $\chi^{p+1}$ has an ordinary lift $Y$ through $j+1$, and
$$
                       \lambda y=\Pi X_2
                       \quad\text{in } H^1(k,T_{p,2}).
$$
Then $\mathcal I_\Pi=0$.

Indeed put $Z=\lambda Y+\partial_p b-\Pi X$ with $b$ chosen so $Z$ is zero through two layers. The primitive of $\mathbb C_\Pi\cup X\cup A$ can be taken to be
$$
                    -\langle (Z/\lambda^2)\cup A\rangle_j .       \tag{1}
$$
Use compatible normalizations so $\langle\lambda^2 u,v\rangle_{j+2}=\langle u,v\bmod\lambda^j\rangle_j$ (adjust by a common sign if necessary). The identity follows from $\partial Z=-(\partial\Pi)\cup X$. The difference between the local value of the cross term and this primitive is the pairing of $\lambda Y+\partial b$ with the local full lift of $A$. Its invariant is zero by local Kummer duality. This proves the assertion, without any assumption on intermediate values of $Y$.

For a bilinear form $B$ with discrepancy $C$, the expression $B(W_{01},V_{12})+B(W_{12},V_{01})$ is
$$
                  -d[B_0(W_{01},V_{01})]+C_{01}(W_{12},V_{12})
$$
for transported cocycles. Thus the positive-first form differs from half the alternating cross term on the direct sum by a local coboundary plus a global two-cochain when $C$ has level at most two. The latter merely changes the primitive. We use alternating forms below.

## 2. What to prescribe

Define the nuisance subspace in discrepancy cohomology by
$$
 \mathcal N_j=\{[D_\Psi]:\Psi\in\mathcal K_j,\ 
                                    \Psi\equiv0\bmod\lambda^2\}.
$$
Use actual cohomology classes, not merely their restrictions. For each $(j,p)$ choose enough private marks to carry a basis of the dual of
$$
               \{[D_\Pi]:\Pi\in\mathcal K_j\}/\mathcal N_j .
$$
For a private mark carrying a functional $\vartheta$, prescribe **simultaneously for all maps** $\Pi$ the value
$$
                          \mathcal I_\Pi=\vartheta([D_\Pi]).         \tag{2}
$$
The right side lies in the three-torsion of the target. Although an individual observable a priori has higher order, its equations are additive. Tripling the level-two discrepancy kills it, yielding an invariant form, whose initial value is handled below.

If (2) holds and the tester lifts, §1 gives $[D_\Pi]\in\mathcal N_j$. Subtract an invisible $\Psi$ cancelling that class. The remaining discrepancy is a coboundary, removable by changing the map at order $j$ alone. Take the appropriate adjoint part, which preserves the previous reduction. Thus one advances from $\mathcal K_j$ to $\mathcal K_{j+1}$ while retaining the **same** two-layer map. Repeating through a fixed finite depth gives the conclusion of fano-stopping by compactness and Faltings. The intermediary maps need not match the higher values of any particular chosen dual lift.

## 3. Initial equations for an arbitrary level-two discrepancy

Now use the whole direct sum $E=M\oplus W$ of residual spaces with marks $\mathbf x=(x,a)$ as in fano-witness-initial. Put $V'=\mathbf F_3 e\oplus E$ with affine action by $\mathbf x$, and $D'=V'(\chi)$. A normalized first solution is
$$
 B=(\phi,q),\qquad q_g=\phi_g\mathbf x_g-\xi_g,\qquad
 dB=C_0,\quad C_0(g,h)=(0,f_g g\mathbf x_h).
$$
Here $f$ is the fixed first digit **before** the scalar change $\phi$. Use homogeneous indices for transported residual elements. In an $E(\chi)$ slot $q_{ij}$ denotes linearly transported $q$, whereas $B_{ij,E}=q_{ij}+\phi_{ij}\mathbf x_{0i}$ includes affine transport.

Take an alternating scalar-invariant form $\mathbb B$ on this system with discrepancy $\mathbb C$ of level at most two. Write
$$
 \mathbb C_g(u+\lambda u',v+\lambda v')
           =c_g(u,v)+D_g(u',v)-D_g(u,v').
$$
The residual $D_g$ is symmetric (use alternation and $\lambda^\dagger=-\lambda$). It is a cocycle with ordinary action on symmetric forms: the $\chi$ from the upper layer cancels the target multiplier. In a cross term of §1 its block is $D_\Pi$ via the nondegenerate residual identification, up to a uniform nonzero scalar.

On a global length-two solution use
$$
 D^\circ=\tfrac12\mathbb C_{01}(X_{12},X_{23}),
 \quad K(B)_{012}=D_{01}(q_{12},\mathbf x_{12}),
 \quad \widetilde D=D^\circ+\tfrac12 dK(B).
$$
For local full lifts write $\widetilde F=\tfrac12\mathbb B_0(W_{01},W_{12})+\tfrac12 K(B)$. Then
$$
             \widetilde D(B)-\widetilde D(B_0)
                      =\langle E_D\cup(B-B_0)\rangle,              \tag{3}
$$
where the ordinary dual two-cocycle on $V'^\vee$ is
$$
 E_{012}(a,v)=D_{01}(\mathbf x_{12},v)
        -aD_{01}(\mathbf x_{12},\mathbf x_{01}+\mathbf x_{12}/2).
                                                                  \tag{4}
$$

To verify (3), write $U=B-B_0=(u,p)$. Then $p_{13}=p_{12}+p_{23}+\mathbf x_{12}u_{23}$. Twice the difference in $D^\circ$ is
$$
 -D_{01}(p_{12},\mathbf x_{23})+D_{01}(\mathbf x_{12},p_{23})
                               -u_{23}D_{01}(\mathbf x_{12},\mathbf x_{23}).
$$
Indeed the changed second digit on the transported edge $12$ is $u_{02}\mathbf x_{12}-p_{12}$, and likewise with $03$ on $23$. Adding the change in $dK$ leaves $2D_{01}(\mathbf x_{12},p_{23})+u_{23}D_{01}(\mathbf x_{12},\mathbf x_{12})$, which is twice (4) applied to $U_{23}$. Alternatively (4) is the cup of $D$ with the symmetric-form cocycle $Y^P$ of fano-witness-initial §2: at $(g,h)$ take $g Y^{g^{-1}D_g}(h)$. This proves that $E_D$ is a cocycle.

## 4. Two local variations

At a pointed place allow $B$ to change by $d r$ for $r=(a,v)\in D'$. The full lift changes by scalar transport $\sigma^{-a}$ followed by subtracting the coboundary of $\lambda\widetilde v$ in the new representation. This gives precisely $d r$: the change in $\xi_g$ is $-a\mathbf x_g-\chi(g)g v+v$. Scalar transport alone preserves the full pairing. Integrating by parts on the changed coboundary, twice the change of the unshifted local term modulo coboundaries is $D_{01}(v_1+v_2,\mathbf x_{12})$. Here $v_i$ denotes the **linearly** transported value. The term with two changed primitives vanishes after integration by parts since both are divisible by $\lambda$. The change of $K$ is $D_{01}(v_2-v_1+a_2\mathbf x_{12},\mathbf x_{12})$. Together these give
$$
                \delta\widetilde F= E_{012} r_2\pmod{\partial},    \tag{5}
$$
with $r_2=(a_2,v_2+a_2\mathbf x_{02})$ in affine transport. In particular higher changes of the primitive do not matter.

At a new site let $r=(1,v)$ be a fixed centre in $V'$, so $\mathbf x_g=(1-g)v$. Use the local lift $W=(1-R)\widetilde v$ with the appropriate scalar action. A scalar variation $u$ gives $U=ur$. Integration by parts gives $\mathbb B(W\cup W)\equiv\mathbb C_{01}(\widetilde v_1,W_{12})$. The change on the right is $u_{12}D_{01}(v_1,v_2)$, since the terms in $u_{01}$ cancel. Here $v_1,v_2$ are linearly transported residual values and $v_1-v_2=\mathbf x_{12}$. The change in $K$ is $u_{12}D_{01}(v_1,\mathbf x_{12})$. Consequently
$$
    \delta\widetilde F=\ell_r\cup u\pmod{\partial},\qquad
    \ell_r(g)=\tfrac12 D_g(gv,gv).                               \tag{6}
$$
In particular $d\ell_r=E_D(r)$ on the stabilizer, also directly from (4). These formulas require only the displayed level bound on $\mathbb C$, however high the invariant part of $\mathbb B$.

## 5. Adjoining the equations at the initial stage

Consider a finite additive family of such pure observables and target values. Place all fixed data, original supports, a global $B_0$ and primitives of $\widetilde D(B_0)$ in the old ramification set. Existence of one global $B_0$ is the unpointed statement of fano-witness-initial §2. Use local pointing at every old place; as usual enlarge the finite set when needed with unramified target data at added good places.

Modulo the old pure observables of level one the new equations are elementary at three. Indeed tripling kills $\mathbb C$, yielding an invariant form. An invariant form involving witnesses contributes zero initially when the local input is a witness coboundary or when all inputs are scalar Kummers at a split active site, as in fano-witness §5. At a new fixed centre every lift is a coboundary and an invariant form contributes zero there too. For $X$-only terms retain their actual original compatibility requirement throughout.

First deal with the linear combinations for which $[E_D]$ is nonzero in global $H^2(k,V'^\vee)$. These are free equations after all support choices. Indeed with all current local classes fixed one may add a global cocycle $U$ in $D'$ with local primitives $r_v$ at the allowed sites. By (3),(5) the resulting change is the compact-support pairing of $E_D$ with $(U,(r_v))$ in $H^1_c$. This is exact even on the subspace of pure choices of local comparisons: the term $E_D r_v$ remains. At new sites this means transporting the chosen full centre lift by the same scalar and the appropriate higher coboundary; the residual centre is unchanged. This operation is on the actual global representative and the local comparisons, not on the target centre in its local cohomology class. Finite-set Poitou--Tate makes these changes surjective onto the dual of any basis of the nonzero independent classes in $H^2(k,V'^\vee)$, since their inflations from every sufficiently large ramification set remain independent there. Previously solved conditions for globally exact $E_D$ are unaffected once their primitives are included in the chosen ramification set. Thus we can postpone these changes to the end of the initial construction.

For each remaining combination take a global $z$ with $\partial z=E_D$. Subtract from the local shifted terms a fixed global primitive for $\widetilde D(B_0)$ and the cochain $z\cup(B-B_0)$. By (3) the result is closed. It is invariant under all changes (5) modulo coboundaries. At any fresh centre take the unramified-first sign for its residue on a scalar change, giving
$$
                         \ell_r(g)-z(g)(r).                      \tag{7}
$$
Consequently it belongs among the linear residue coordinates of fano-universal-jet §9, in addition to the existing affine linear and quadratic tests. Correcting the preliminary defects by the signed matrix of §10 uses sites split on the relevant finite old data, including $z,D$; there (7) is zero. The signed matrix corrections proceed unchanged.

More explicitly, use the **negative** of this pure coordinate when adding to the ramified-first residue convention of the old linear and quadratic tests, so that (7) enters with the displayed sign. Put $Y=y-\Omega(-,B_0)-z$. Then
$$
 dY=-\Omega(-,C_0)-E_D,\qquad
 \Omega(r,(0,f_g g v)) +Y(g)(r)+\tfrac12 D_g(gv,gv)=0          \tag{8}
$$
are the equations defining the hidden combinations, the latter for every $g$ fixing any permitted $r=(1,v)$. The differential formula and the old normalization of $Y$ also show that any change of $z$ by a cocycle is included among the previous linear tests. Therefore compatibility on the kernel of (8) is exactly what is required by finite linear algebra. To avoid a ramification-set ambiguity with global primitives, first take bases of the image and kernel of all $E_D$ in global cohomology and include all the primitive data for the kernel before forming the finite-residue problem.

## 6. The column argument

Assume full independent translations on $W$ over the finite old data of the actions (including $\rho,\chi,f$ and all $D$ in use). Let $N$ be this translation subgroup, represented by elements with trivial old readings and arbitrary $a(n)\in W$. By invariance, $\Omega$ is zero on $W\times E$ exactly as in fano-witness-initial. Formula (8) forces $Y$ to vanish on the kernel of all these data and all marks, by spanning the permitted centres. As the differential also vanishes when either argument is in that kernel, $Y$ factors through the finite joint group.

The restriction $Y_E$ of $Y$ to $E$ has differential
$$
     dY_E(g,h)= -\Omega((0,-),(0,f_g g\mathbf x_h))
                               -D_g(g\mathbf x_h,-).
$$
On $N$ it is therefore a linear map $P:W\to E^\vee$. For any $g$ and any $n\in N$, compare $gn$ with $(gng^{-1})g$. The right side for the latter pair is zero, and in the former pair the term with $\Omega$ vanishes since $f$ preserves $W$. Translation acts trivially on $E^\vee$. Hence
$$
           D_g(g a(n),-)=P(g a(n))-gP(a(n)).                  \tag{9}
$$
This holds simultaneously for every column in $W$, including cross blocks of two different witnesses. It treats discrepancies on the linear kernel and those inflated from the line group on the same footing. In particular every mixed block is a coboundary. On $W\times W$ one can take the symmetric part of the trivialization, and on $W\times M$ extend the given block by transposition. Thus every block involving a witness can be removed from $D$ at once by changing $\mathbb B$ by a scalar-invariant alternating form of level two. Indeed a symmetric matrix $P$ defines such a form by $P(u',v)-P(u,v')$. The change does not affect the observable on any actual global two-layer solution, since its local term then comes from one global two-cochain.

There is a minor point in using the last change **inside** the residue problem before existence of the actual global solution. For a level-two form the corresponding first local term is literally the restriction of the same two-cochain expression in $B$ available globally. Hence one can take that expression as the primitive, including the shift $K(B)/2$. In (3) its difference from an integration $z\cup U$ gives a natural degree-two cocycle in $U$. This is affine-linear in $U$ because the original quadratic form has no upper-upper term. The difference contributes only an old linear test and a coboundary, as checked in §6a. Thus no compatibility condition is lost by the removal.

### 6a. Exact removal of a residual symmetric coboundary

For $\mathbb B=P(u',v)-P(u,v')$ at level two we have $D_g=gP-P$. Put $z_E(g)=P(\mathbf x_g,-)$ and $z_e(g)=-P(\mathbf x_g,\mathbf x_g)/2$. Then $dz=E_D$ without requiring equivariance of $P$. Moreover
$$
        2\,\delta\widetilde F=d[P(p_{01},\mathbf x_{01})]
                                      +2\langle z\cup U\rangle.
$$
Indeed twice the unshifted variation is
$$
 -u_{12}P(\mathbf x_{01},\mathbf x_{12})-P(p_{01},\mathbf x_{12})
                                      +P(\mathbf x_{01},p_{12}).
$$
Adding $D_{01}(p_{12},\mathbf x_{12})$ gives the assertion using $p_{02}=p_{01}+p_{12}+\mathbf x_{01}u_{12}$. Thus the new test is identically zero for this choice of $z$, and any other primitive adds an old global linear test, proving the required compatibility already in the residue problem.

## 7. Consequence for prescribing the targets

In the proposed joint lifting, allow on **any ordinary pure form** a full level at most $j$ on every cross or self block involving a witness stopped at length $j$. In a block between two witnesses take the smaller bound. Carry all needed still higher pure forms on $X$ alone. Add on top of these ordinary forms the special mixed forms of §1, of level $j+2$ in the corresponding blocks, targeting (2).

For any hidden combination (8), equation (9) says the total mixed discrepancy in each witness column is a coboundary. Its ordinary contribution at level at most $j$ can be expressed at level $j+2$ by a map $\Psi$ divisible by $\lambda^2$. Since we require discrepancy level at most two, this map is in the underlying equivariance system through $\lambda^j$. If necessary take its appropriate adjoint part before comparing with the desired matrix discrepancy. The operation on the leading discrepancy is projection to the requisite symmetry, which commutes with the cocycle differential. Thus it is a nuisance class of §2. As a result the total **prescribed** value of the mixed target in every hidden combination is zero.

After removal by §6a, the remaining witness contributions have discrepancy of level at most one. Their initial values vanish for the following simple choice of original witnesses. Use only the dummy zero-reading packets of fano-witness §§5–5b, including independent spanning dummy residues for each witness and a spare zero on scalar inertia. Each has zero old column and zero action discrepancy reading, both at its own scalar sites and on all other witness packets. Its regular source at every other packet is zero. The full translation hypothesis follows from using private groups with linearly independent residual columns and a spare. Use the quadratic adjustment of fano-witness §5b on further disjoint dummy pairs to kill the witness-only first pure values. The assumptions on the first mixed values hold by (4) of that note: here all linear discrepancies vanish on the dummy Frobenii. Include in the initial adjustment all relevant forms after removal by §6a; this is still a fixed finite set.

For the residual hidden equations, if $D$ is supported only on $M\times M$, $E_D$ is pulled back from $x$ alone and has no witness component. The classification of fano-witness-initial §2 is unchanged: the comparison with a pure translation sees neither of these additional terms. The extra symmetric $P$ and $\ell$ tests are already killed by §3 of that note. The remaining hidden compatibility is exactly the earlier $x$-only augmented initial problem. At a witness dummy all $x$-only discrepancies are trivial on Frobenius, since the latter was imposed trivial on the relevant linear systems. One may include the necessary finite old primitives in that specification. Thus the old hidden compatibility is retained, assuming the original $x$-only augmented argument.

Finally the level bound on ordinary witness columns comes from the top affine comparison. At the last stage $m=j-1$ involving that witness the full form of the new ordinary affine obstruction has level $m+2=j+1$. Its leading matrix $P$ satisfies $P\mathbf x$ a coboundary, by the centre-translation identity of the top test. Restricting to independent translations over the old data forces its witness columns zero; the required adjoint sign forces the rows zero. Thus the needed new ordinary blocks have level at most $j$, and the bound is additive. The same reasoning applies at every earlier stage, and no new block involving the stopped witness arises later. The targets (2) are not new obstruction rows in those subsequent stages: they are **already prescribed observables** of discrepancy level two. One must keep their values under all subsequent perturbations.

The method therefore needs (i) the $x$-only augmented initial compatibility, (ii) the joint tower on the direct sum, freezing witnesses at successive depths and preserving the earlier level-two targets, and (iii) the initial two-layer comparison for testers surviving the final depth. The present note gives the mechanism converting (iii) into an actual Tate map on the assumption of (i)–(ii). It is important that the auxiliary marks used here are actual non-inflated residual characters over the original line field. In the joint lifting tower one enlarges the splitting field to include them, so the new combined leading mark is then inflated in the sense of the path argument.


## 8. Keeping the targets through subsequent switches

Enlarge $L$ to split *all* leading marks, including those stopped early. At the end of the joint affine start, include private fresh scalar supports of trivial old Frobenius and zero old column with every prescribed label $(1,w,z)$ of the joint affine space, as in fano-universal-jet §9. They are available as actual scalar reference inertias. Do not use the original dummy inertia conveying a nonzero residual witness as a reference inertia. The latter is ramified in the enlarged $L$.

In the path construction with only scalar references, the level-two targets are literally unchanged by all later switches constructed by regular sources over this $L$, under the indicated finite-data prescription. Here are details. Let $H$ be a finite quotient through which $\mathbf x,\chi,\rho,D$ and the original linear data for the relevant form factor, also mapping to the enlarged $G=\operatorname{Gal}(L/k)$. We need only take the original linear transformations modulo scalars on a scalar twist for this purpose: require that $H$ see the discrepancies, not the variable scalar. Thus the reference inertias are trivial on $\mathbf x,\rho,\chi,D$ and on this quotient. The fresh-site Frobenii can be kept trivial on these data since the additional commutators use inertias trivial on them.

The simultaneous first correction to the cochain $B$ is $U=\pi b$ for a regular cocycle with coefficients a sum of free $G$-modules, with $\pi$ sending the distinguished vectors to the corresponding joint columns $r=(1,w,z)$. The old restrictions are actual coboundaries of the regular cocycle, by the balance separately on each type and orientation, before applying $\pi$. Even when $E_D$ is not globally exact, $E_D\circ\pi$ on $H$ has a primitive $\gamma$: its restriction on the subgroup over $L$ is identically zero by (4), and the module is induced from that subgroup. Use the change $\gamma\cup b$ of the primitive in (3).

At a pointed old site, (5) cancels the primitive change by integration by parts, using the projected local primitive of the regular cocycle. Choose the scalar and pointed transports accordingly. At the fresh sites $\gamma$ vanishes, and (6) has zero residue since $D$ also vanishes. Unramified sites give zero as usual. Thus every such level-two observable retains its precise initial value. This argument uses the **joint** first-layer correction $U$, not unrelated corrections for the individual copies. It applies also to witnesses stopped at an earlier depth, provided their two-layer data are continued by the same joint graph. Additional finite auxiliary cochains for the path construction may ramify at the reference sites; the triviality assertion above is only for $H$ of (3)–(4).

## 9. The last frozen overlap and one more precommitted ordinary level

There is a further issue in conditioning all the path outputs with staggered depths. At the step $m\to m+1$ on the active marks, retaining all earlier ordinary equations on the just stopped witnesses of length $m$ can have degree $2m-3$. This is the same weight as the inflated stress and the ordinary preceding path. The following deals with the corresponding **symbol algebra**, conditional on the path and exact extraction formulas. It allows one more ordinary level, with a condition on its leading block.

Let $E_A$ denote the active space, including the original mark, and let $E_F$ be the sum of the just stopped witnesses. Shorter stopped coordinates have strictly smaller weight. For clarity we may include them as columns in the full frame as well, assigning zero preceding test there. Use all the centre labels $(w,z)$ and the enlarged splitting field. Extend an inflated active discrepancy $\Delta$ to the whole affine space by zero matrix columns on the frozen part. Its constant term can depend on frozen translations. The hub stress calculation on this full frame gives a trivialization
$$
 \Delta=\partial(c,S_{AA},U_{AF})
$$
if its top stress variations all vanish. Indeed the row directions can still be chosen arbitrarily in $E_A$ and the columns span the whole affine space. Project the active part of the preceding stress to obtain that formula; the zero frozen columns imply $U_{AF}$ is an intertwiner. The allowed symmetry part of $S_{AA}$ is absorbed as usual. Thus the additional residual test on the active space takes the form $U_{AF}x_F$. To include the frozen earlier equations in this conclusion, note that the stress does not change their ordinary path value: the incoming high vector is supported solely on active components, and the common outgoing endpoint is held fixed. As in the active case this comparison uses the difference with the zero-stress matrix on the same path.

Here is the next, ordinary path check. Write $\epsilon=(-1)^{m-2}$. Suppose the symbol with the extra mixed block $U=U_{AF}$ can be cancelled by the preceding raw terminal symbols on the **whole** frame. In the notation of fano-jet-affine §§1,8, for all endpoints $R,S$ this reads
$$
 \beta(d(R),e(S))+\epsilon\beta(d(S),e(R))
   =\beta(d_A(R),U d_F(S))+\epsilon\beta(d_A(S),U d_F(R))
                         +\text{active-active terms}.
$$
Here the active-active terms are of the same form with both directions active. The endpoint differences $d$ span $E_A\oplus E_F$. Testing a relation in one slot against all other slots shows that $e=P d$ for an operator $P$ on the combined space. Scalar and transport endpoints give equivariance and $P\mathbf x$ a coboundary exactly as in (14), without using its symmetry conclusion. The latter identity on the pure translations forces **every witness column** of $P$ zero. Comparing the mixed blocks of this bilinear identity gives
$$
                         P_{FA}=\epsilon U^\dagger .
$$
Thus $U^\dagger x_A$ is a coboundary, and $U^\dagger$ is zero on all active witness columns. If any included shorter stopped coordinate produced such an extra term, its row of $P$ is zero because no terminal symbol of that degree was admitted for that input. Its corresponding $U$ is zero. This argument uses only ordinary terminal path symbols and their transports; any further terms at that degree would need the corresponding comparison.

In view of this calculation, allow in the precommitted ordinary pure family one additional level on an $X$-witness block of a witness stopped at $j$: namely level $j+1$ with equivariant leading matrix $S$ from $X$ to the witness satisfying $Sx$ a coboundary. Do **not** increase any witness-witness level. This extra family handles precisely the exceptional mixed rows just found, as follows.

### 9a. The extra row is an ordinary pure observable

Let $B$ be a cross pairing of level $m+1$ between an active mark and a frozen mark, lifting the residual pairing $\beta(-,U-)$ with the requisite sign on the ordered slots. Then $C=\partial B$ has level at most $m$. For actual solutions through length $m$ in both slots, the pure observable of $B$ equals, up to the common sign convention, the sum of the ordinary next obstructions in the two slots against $U x_F$ and $U^\dagger x_A$, with the adjoint sign in the second slot. This follows directly by taking arbitrary global cochain lifts $V_A,V_F$ through level $m+1$. If $K_A,K_F$ are their top errors, then
$$
 \partial B(V_A\cup V_F)=C\cup X_A\cup X_F
                + B(K_A\cup V_F)-B(V_A\cup K_F).
$$
The last two terms are residual cups because the errors lie in the last layer. The differences with local full lifts in the first two-cochain are the sum of the two corresponding residual local errors cupped with the opposing mark. Products of two top errors vanish. This is exactly the ordinary compact-support obstruction rule. The sign from moving the uniformizer to the other side gives the possible adjoint sign, immaterial if the second test is a coboundary. In that case the second obstruction is zero by integration by parts, leaving precisely the active obstruction against $U x_F$.

Consequently a precommitted zero value on these pure forms, available already when both lengths are $m$, kills the remaining active row. The extra leading block has residual matrix $S=U^\dagger$ up to sign, so the condition is exactly $Sx$ a coboundary. These extra forms are still additive. At earlier steps they enter the augmented system at their respective discrepancy levels, as usual. They introduce no witness-witness high level.

### 9b. Separation of the additional ordinary level from the desired target

For this enlarged family §7 is to be read with a slightly enlarged $\mathcal N_j$: allow $\Psi$ divisible by $\lambda$ with $(\Psi/\lambda\bmod\lambda)x$ a coboundary. These changes preserve the comparison in cohomology since $\Psi X_2$ is then a coboundary. In the mixed column argument, the possible competitor now has this property before taking the adjoint part. It suffices that **the adjoint of every residual intertwiner annihilating $[x]$ also annihilates $[x]$**. Indeed this applies to the leading $S$ and makes projection to the required adjoint part harmless. A sufficient check is that every skew-adjoint centralizer of a three-Sylow annihilates $[x]$ upon restriction, since the skew component of $S$ is such a centralizer and restriction to the three-Sylow is injective. See fano-shifted-witnesses §6 for the finite checks on the indicated groups. In the independent cyclic nine case this follows already from the single Jordan block: an intertwiner restricts to a polynomial in the cyclic generator. It annihilates the nonzero class in the coinvariant line precisely when its constant term at the eigenvalue one is zero, which is unchanged on replacing the generator by its adjoint inverse.

Thus the overlap costs at most an order-one change preserving the two-layer comparison, under this finite-group condition. In particular the infinite-precision conclusion of §2 needs only that the **cohomological equality** with $\lambda y$ is retained at each step; the literal representative of the map modulo $\lambda^2$ may change. Compactness still applies, by taking one of the finitely many surviving reductions.

