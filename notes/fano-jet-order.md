# Free packets over the actual Tate order

Draft for checking. This is an intermediate construction. It allows the subsequent use of nontrivial higher Tate digits even when the first two digits have a common invariant isotropic line. It is not an assertion that the Galois order has full rational span for every cubic surface, or that a separate marked class has already been lifted to arbitrary depth.

## 1. The order and its regular lattice

Use the same number field, semilinear CM lattice $T$ of sign $+$, sign $\chi$ on $\mu_3$, deck scalar $\sigma$, uniformizer $\lambda$ and ring $\mathcal O=\mathbf Z_3[\sigma]$ as in fano-jet-general.md. The other lattice is $T\chi$. Let $K=k(\mu_3)$. Write $R$ for the initial Tate action, including any initial scalar twist. Let $\mathcal H$ be the Hermitian pairing and $\kappa$ the 3-adic cyclotomic character. The semisimilitude multiplier is $\nu=\chi\kappa$: coefficient conjugation for the sign changes the alternating Weil coefficient by $\chi$. In particular $\nu\equiv1\bmod3$.

Use the finite free $\mathcal O$-order
$$
          A=\mathcal O[R(g):g\in G_K]\subseteq\operatorname{End}_{\mathcal O}(T).
$$
For $k=K$ put $D=A$ and $\varepsilon=1$. Otherwise choose $\gamma\in G_k-G_K$, and put
$$
         D=A\oplus A\iota,\qquad
         \iota a= R(\gamma)aR(\gamma)^{-1}\iota,\qquad
         \iota^2=R(\gamma^2).
$$
Here $\iota$ is a formal semilinear symbol. This is associative by the action and square identities in the representation, or directly by its realization on $T\oplus T\chi$. The involution $\varepsilon$ taking $\iota$ to $-\iota$ and fixing $A$ gives $a\lambda=\lambda\varepsilon(a)$. There is an anti-involution $\dagger$ extending Hermitian adjoint with $\iota^\dagger=\nu(\gamma)\iota^{-1}$, as follows from the semisimilitude property. It commutes with $\varepsilon$.

Regard $D$ as a left $\mathcal O$-lattice with semilinear Galois action by left multiplication by the indicated elements $R_g\in D$, taking $\gamma$ to $\iota$. It has a useful biadditive pairing
$$
          \Psi(a,b)=\varepsilon(a)^\dagger b,\qquad
          \Psi(R_g a,R_g b)=\kappa(g)\Psi(a,b).
                                                               \tag{1}
$$
The target is the additive group of $D$ with **only cyclotomic action**. Also $\Psi(b,a)=\varepsilon(\Psi(a,b)^\dagger)$. These formulas hold on $D/\lambda^rD$ as well. Multiplication by any further scalar twist on the left preserves (1) and leaves the order unchanged. There is no need for $D$ to be a self-dual order.

Let $V=D/\lambda D$. Use a finite Galois splitting field $L/k$ of $V$ containing $K$ and the splitting field of the other residual representations in use. In general this must be **larger** than the field splitting $M=T/\lambda T$. In particular $V$ is not to be replaced by the image order on $M$. The Galois translates of $1$ span $V$ over $\mathbf F_3$ because the translates already span $D$ over $\mathcal O$. The reduction of a scalar inertia with action $\sigma$ remains the identity, with first digit one even on $D$. Since changing to a scalar twist multiplies all $R_g$ by scalars, $L$ works throughout.

For each sign $s$ and any $v\in T_s$, evaluation $a\mapsto a v$ is a homomorphism of Galois lattices for the initial and all further scalar twists. In this formula use the appropriate action of $\iota$ in sign $s$. The map is linear over $\mathcal O$ in $a$ and additive in $v$. In particular **one** universal cocycle gives simultaneous cocycles in both signs for arbitrary choices of $v$.

## 2. Claim

Fix a finite precision $b+1\ge2$ and an old set $S$ as in fano-jet-general for the enlarged field $L$. Fix one old unit-scalar inertia $\delta$ and, if required, an inflated mark with a pointed two-layer lift whose centre there is $w$.
 The bound $b$ and initial data are fixed before any packet count. For any $N$ choose a matrix $W\in M_N(D/\lambda^{b+1}D)$ with
$$
          W\equiv0\bmod\lambda,\qquad
          W_{ij}=\varepsilon(W_{ji}^\dagger).
                                                               \tag{2}
$$
After a sequence of scalar twists at split good primes only, one can arrange the following.

* The ordinary residual Selmers in either sign are the old ones together with $N$ fresh copies of $M_s$. There are similarly $N$ free copies of $V$ for the regular lattice. These are called packets. In this claim their local conditions are unramified at good unramified places and the actual scalar graph of fano-jet-affine (4) at the new ramified places. At $S$ take the usual Kummer conditions in sign $s$ and take zero for the auxiliary $D$ problem.
* There are $N$ good split **unramified** recording primes $p_i$ where the Galois action on the lattices and on roots of unity is trivial to the given precision. On residual classes the packet coordinates are exactly the Frobenius readings there, with old classes reading zero.
* On a direct summand of $\mathbf Z_3^N$ of codimension bounded independently of $N,W$, every coordinate vector $z$ admits an actual global cocycle $Z(z)$ in $D/\lambda^{b+1}D$ with zero old localization at $S$, the prescribed ordinary local conditions elsewhere off the recording primes, and
$$
              Z(z)(\mathcal F_{p_i})=z_i,\qquad
              Z(z)(\tau_{p_i})=(Wz)_i .                         \tag{3}
$$
Its residual cohomology class is the packet of values $z_i\cdot 1\in V$. One can choose additive lifts on this summand. Normalize tame generators and invariant identifications at all records compatibly for local reciprocity.
* The two-layer mark, when present, continues with unchanged old localizations and the same geometric centre $w$ at all added ramified sites. This statement does not concern higher layers of the mark.

## 3. Growth and recording primes

Take $N$ disjoint balanced physical blocks as in fano-jet-general §2 with the single scalar reference $\delta$.
 On the paired diagonal of each block use the scalar raw source matrix $C=uu^t$ where $u$ is paired, of sum zero and squared sum one. For example take one pair of ones, one of minus ones, and pad with extra pairs in multiples of three as in that note. Include spare pairs of zeroes. This kills the constant array. Complete the antidiagonal separately in each subtype so $1-C_r$ is invertible there for all representations needed, including $V$ and its dual, by the same finite color and irreducible-polynomial padding. Take zero cross readings. All new scalar ramification has unit residue. This support splits on $L$ and is locally cubic at $S$.

The residual equation for an old cocycle has the constant-array solution with its reading at $\delta$. This has zero old localization. The additional kernel on the paired diagonal is exactly $u\otimes M_s$ or $u\otimes V$, also of zero old localization. The same calculation holds for any **fixed** old condition, including zero and the unrestricted local condition. The mark retains a pointed first lift by the constant solution of fano-jet-affine (7).

In each block $i$ choose two distinguished active tame inertias whose $u$-values differ by one. The product $g_i$ of the first with the inverse of the second has trivial action on all the Tate lattices, because both act by the same scalar on the now twisted lattices. This holds also in $D$. Its cyclotomic action is trivial as well. On the residual Selmers it reads precisely the new $i$-th packet. This remains true on using no restriction at $S$ for the old condition. Moreover $g_i$ has zero reading on the two-layer mark by the equal centres.

Choose the recording primes $p_i$ by Chebotarev with Frobenius $g_i$ on the stated finite data, including the Tate actions to the prescribed precision, sufficient roots of unity and the finitely many old and packet classes just used, for all relevant signs and duals. The triviality assertions here and below only need the specified finite precisions. Require distinct residue characteristics away from $S$ and the ramified sites. At any record the local cohomology through the prescribed precision has free Frobenius and tame inertia coordinates. The graph of zero inertia is exactly the ordinary local condition.

At every later use of jets regard these recording sites as protected old places. Subsequent scalar changes have zero local character there, since the places split over the sign field and the twists are locally trivial. Use the identity transport at them. Keep the original $\delta$ available as the common gauge. All residual packets of $V$ and the dual packets vanish on $\delta$ because their original old localizations are zero and $\delta\in G_L$. They will persist literally.

## 4. Local orthogonality for the regular lattice

At any new active prime the scalar inertia generator acts by $\sigma$ and the Frobenius is congruent to identity mod $\lambda$. For $D/\lambda^a$ the scalar graph is the reduction of the integral cocycles
$$
         g\longmapsto (R_g-1)(\sigma-1)^{-1}v,\qquad v\in D .
$$
The inverse here acts on the left. The decomposition group has trivial $\chi$ and the nonintegrality is killed by $R_g-1$. These cocycles are torsion classes in $H^1$ of the integral lattice since they are rational coboundaries. Therefore their local cup under (1) vanishes, by torsion-freeness of $H^2$ with coefficients in the cyclotomic twist of the free $\mathbf Z_3$-module $D$. This follows by passing to the inverse limit in the local invariant isomorphism. At unramified primes the corresponding vanishing is immediate. At the original $S$ the classes in (3) are locally zero.

In particular in every residual grade the induced map to the Tate dual via (1) and any additive functional of the output sends the ordinary local condition to the dual one. At a fresh active site the dual local condition on the residual vector space is again the graph after transposing the first digit via the coefficient pairing. At the new auxiliary active sites the digit is exactly one, even on $V$. More explicitly both residual groups have arbitrary equal readings on Frobenius and inertia. At $S$ the dual condition to zero is unrestricted.

## 5. One obstruction step

Suppose (3) holds through length $r$ for a chosen subspace of columns with lifted $\mathbf Z_3$-basis, where $1\le r\le b$. At length one this has just been constructed for all columns. At length $r+1$ require the exact readings of (3), and retain all other local conditions.

The obstruction to the next step is the ordinary relative Poitou–Tate obstruction with correcting coefficient $V\chi^r$. Indeed a raw cochain lift has a differential in that coefficient and there are local lifts, including at records where both values are specified. Choose these, giving a relative degree-two class. The extension is possible exactly when its pairings with the residual dual classes vanish. Equivalently one first uses the strict-degree-two dual and then the cokernel of the old local equations as in fano-jet-general §5. At the record places the correcting condition is zero since both coordinates are specified, so the dual condition there is unrestricted.

In fact every global dual test is unramified at the records. Pair it with the residual packet classes of $V$ of arbitrary value at a single record and use reciprocity. The cup contributions away from the records are zero, and the values at records pair with their inertia readings. The sign in this argument deserves attention: the correcting coefficient is $V\chi^r$, so use the residual packets in **that** sign. The growth and recording arguments of §3 apply literally to each sign with any residual vector as generator. These classes are locally zero at $S$. It follows that the dual tests are precisely the ordinary residual dual Selmer with no restriction at the original $S$, consisting of:
 
1. all $N$ packets with arbitrary dual readings;
2. a space of dimension bounded independently of $N$ and of the number of later switches.

At the start the latter dimension is bounded by the relevant original unrestricted $H^1(G_{k,S},-)$ dimension. All further jet blocks are of constant reference $\delta$ and have invertible leading matrices, and therefore preserve this space by the residual continuation with unchanged localizations. This argument uses $S$ in the definition of the unrestricted dual **only for the original places**, not for later active sites retained as old during a jet construction.

### The packet part of the obstruction

Let $Z_j^0$ denote the residual $j$-th packet with value $1\in V$ on the recording Frobenius and zero values on the others, using the fixed source representative. A test on the $j$-th packet for an additive functional $\ell:V\to\mathbf F_3$ is
$$
         y_{j,\ell}:g\longmapsto
             \big(d\mapsto \ell(\varepsilon^{r+1}(Z_j^0(g))^\dagger d)\big).
                                                               \tag{4}
$$
This uses exactly the identity
$\Psi(a,\lambda^r d)=\lambda^r\varepsilon^{r+1}(a)^\dagger d$.
Thus (4) is equivariantly the indicated dual-grade test, taking the fresh graph to the dual graph by §4, and all packet tests occur because $a=1$ gives the arbitrary functional $\ell$. After further switches with zero gauge these packet representatives stay unchanged.

Write $B(z',z)\in V$ for the obstruction on testing the column $z$ against (4) in column combination $z'$ and evaluating against all $\ell$. The first variable here can run over the entire residual packet-index space. On the subspace with lifts through $r$, it is necessary that
$$
           B(z',z)=(-1)^r\varepsilon^{r+1}
                                          (B(z,z')^\dagger).
                                                               \tag{5}
$$
This is an identity for the actual obstruction **relative to** (3). Here is a proof. Take global raw lifts $\widetilde Z,\widetilde Z'$ and local lifts to length $r+1$. By changing representatives by coboundaries, the local lifts can be taken to equal the corresponding global restrictions through $r$. At the records use (3), elsewhere genuine local solutions. Their local cups under $\Psi$ have total invariant zero. Away from the records use §4. At the records the formula, up to a common choice of sign, is the sum of
$$
     z'_i(Wz)_i-
         \varepsilon\!\left((Wz')_i^\dagger\right)z_i ,
$$
zero by (2) and the centrality of the integer coordinates. All of these equalities are at length $r+1$.

Now take the differential of $\Psi(\widetilde Z'\cup\widetilde Z)$. It is the first differential against the second cochain minus the first cochain against the second differential. At the places the associated two terms use the differences of the local lifts from the restrictions of the two global raw lifts. Their relative signs agree with the differential formula by the cup Leibniz rule; the product of two correcting terms vanishes mod $\lambda^{r+1}$. Thus the equality of their relative traces follows by the preceding vanishing of the sum of the local cups.
 More explicitly write $a,a'$ for local corrections added to the raw lifts so that $da=-d\widetilde Z$ and $da'=-d\widetilde Z'$. The relative primitive for the first term is $-\Psi(a'\cup\widetilde Z)$, for the second it is $\Psi(\widetilde Z'\cup a)$. The difference minus the global primitive is precisely the negative of the local cup. Relative graded commutativity between degrees one and two has positive sign. Transposing the values of (1) on $\lambda^r V$ gives exactly the right hand side of (5).

## 6. Programming the packet obstruction

At this step use the higher switches of fano-jet-general with constant gauge $\delta$. The input columns vanish at the gauge, as do all the tests (4). We spell out the small extensions of that calculation needed here.

* No identification of the regular lattice with its dual is needed. Use the residual target of (4) as the test space, with ordinary evaluation as coefficient pairing. Source matrices in the correction and test sign are transposes for this pairing, by the same signed transpose rule. All scalar triple formulas and the cup with the test use only this duality. In particular the two terminal contributions give the two evaluation orders with the sign in (6) below.
* At the original places the condition of zero cohomology class can be used instead of Kummer. In the cochain projection for this condition it is safer to introduce the **local coboundary witness** as an extra input: the old equation is $X|_v-d p_v=0$, with $p_v$ in the local coefficient module. This avoids assuming that division by $\lambda$ preserves the subgroup of coboundaries. Carry that witness in the lift through all steps. The corresponding relative obstruction is precisely the one of §5, since the correction problem in each grade asks for a global correcting cochain and a correction to the local witness. At the records carry both coordinates through the prescribed precision (3), using identity scalar transport. There coboundaries vanish. At other previously added active sites use the graph equation (4) of fano-jet-affine with the local scalar unchanged. Its division property follows from the freeness of the inertia coordinate.
* One can leave **all old equations** unselected for the binary inverse as in fano-jet-affine §5. Use the chosen witness transport on the original places, and the fixed local record coordinates. The initial old lift is the one through $r$. For the final error extend all prescribed record coordinates one layer as in (3). These constant terms enter the ordinary old error but no positive degree. Keeping all earlier old errors zero suffices for genuine lifts through $r$. To read the last obstruction pair with (4). Every extra source has zero old output against that test by the gauge condition, so this last output has degree at most $2r-1$ as in fano-jet-general. The maximum old errors through grade $r-1$ have degree at most $2r-2$. The strict coordinate correction is unchanged, since the test vanishes on every new Frobenius. For clarity, projection onto the old local errors with a witness uses the equation on cochains: in the first offending grade the residual local discrepancy, after subtracting the chosen primitive of the strict error, is a cocycle. Project that cocycle to local cohomology, including the entire cohomology group at each strict or recording place. Vanishing permits correction of the witness in this layer. Alternatively retain the coordinates in the space of residual local cocycles itself (finite even before quotient by coboundaries) and require the stronger vanishing there in the lower stages. At the starting point those equations already hold.

Consequently the available variations at grade $r\ge2$, in the packet pairing of column $z$ and test index $j$, are the span of
$$
 \ell\Big(
   \varepsilon^{r+1}(Z_j^0(h'))^\dagger Z(z)^0(h)
      +(-1)^r\varepsilon^{r+1}(Z_j^0(h))^\dagger Z(z)^0(h')
       \Big),\qquad h,h'\in G_L .
                                                               \tag{6}
$$
This is formula (1) of fano-jet-general, with (4) substituted. There are only finitely many columns and tests for the chosen $N$, and one uses simultaneous variations for all of them.

At $r=1$ the same expression follows by the primary commutator argument. Here are details for the present conditions. For a packet and a test the scalar cup of the two residual representatives admits a global primitive by the scalar Brauer local-global principle and the local orthogonality. Use the group allowing ramification at the present sites, including the records. At the original sites the test packets are zero, and at the records both classes are unramified. Add an ordinary balanced block with reference $\delta$, changing one of its Frobenii on the primitive by $[h,h']$; the raw matrix on the paired diagonal is zero. To avoid special self colors one may use an entire duplicate pair for the modification and use the antidiagonal padding of fano-jet-general. Since the modification fixes the old scalar characters and first digits, its coefficient can be taken to be a unit modulo three. All inputs and tests remain literally unchanged and vanish at the fresh sites.

Indeed the change of the raw differential at length two is the new scalar $A$ cupped with the given column. The change of its local transport is minus a primitive $c_v$ of $A$ times the column. The cup with the test, compared to the global primitive using the product rule on $A$ times the scalar cup primitive, leaves only the new local invariant readings of the latter scalar primitive. To see the cancellation at an old place, locally $A=d c_v$ and $dH$ is the column cup test. Hence $d(c_v H)=A\cup H+c_v dH$. At the new places the two residual representatives are zero, and the scalar primitive is unramified. The total reading of the common baseline vanishes by the multiple of three. On the modified Frobenius the change is the alternating product on $h,h'$ because the action on the residual inputs there is trivial. This proves (6) up to a common nonzero scalar also in that case. The new support has the same line centre $w$ since the mark and its first correction are additive or zero on $G_L$, so the commutator does not change their readings.

For each $i$ the product $g_i$ of §3 and its conjugates have packet readings supported on that index and ranging over all Galois translates of $1$. These are elements of $G_L$, and the translates span $V$.
 Thus (6) supplies every matrix with symmetry (5) on the full index space. For an off-diagonal entry take the first reading supported at its column, of arbitrary value by linear combination, and the second supported at its row with value $1$. For diagonal entries this gives the symmetrization operator, onto since two is invertible. Restricting to the current subspace of columns gives every rectangular matrix satisfying (5) on that subspace: extend a basis, transpose the off-block part and set the complementary square block zero.

The starting obstruction satisfies (5). The variations therefore suffice to annul every packet obstruction simultaneously. To apply the extraction it suffices to request the independent entries in (5), since the omitted ones satisfy the same identity whenever the lower lifts exist. There remain only boundedly many old dual tests from §5. Their obstruction is a linear function of the current column over $\mathbf F_3$: carry the previous lifts, local witnesses and the target (3) additively on the chosen integral basis. Restrict to a lifted basis of the kernel of those finitely many tests. On it the extension criterion is satisfied, giving genuine lifts through $r+1$. This costs bounded codimension at each step. The number of steps is fixed by $b$.

All higher switches use ordinary constant-reference matrices of fano-jet-general, so the mark always has a geometric first continuation by the constant centre $w$ and the same old localizations by fano-jet-affine §3. This finishes the proof of §2.

## 7. Consequence for the actual two lattices

Suppose the prescribed $W$ acts on **both** $T_s$ to precision $b+1$ by entries divisible by $\lambda^b$. Evaluating (3) at arbitrary integral vectors of these lattices gives actual Selmer lifts of the selected packets through length $b$. Their next obstruction pairing against an arbitrary residual class is computed **only at the recordings**, because (3) is a global cocycle lift of length $b+1$ with all other conditions satisfied. In particular it vanishes against residual classes with no packet coordinates. On two selected packets it is the prescribed matrix of actions $W/\lambda^b$ paired by $\beta$, with the appropriate output sign, up to a fixed normalization unit. This last assertion is ordinary local duality between the inertia error and the unramified reading.

For example assume $A\otimes\mathbf Q_3=\operatorname{End}_{\mathcal O}(T)\otimes\mathbf Q_3$. Then for fixed sufficiently large $b$ one has $\lambda^b\operatorname{End}_{\mathcal O}(T)\subset A$. On two sets of equal size use
$$
                     W=\begin{pmatrix}0&B\\
                           \varepsilon(B^\dagger)&0\end{pmatrix}
$$
where the adjoint includes transposition. We may prescribe the divided leading action of $B$ arbitrarily on sign $+$ and, when $K\ne k$, independently on sign $-$. Indeed the even part in $D$ acts identically in both signs and the odd part by opposite maps; modulo $\lambda$ the action of $\iota$ is invertible and linear. Lift half sum and half difference after undoing that last action. Every entry can be taken divisible by $\lambda$ in $D$ by increasing $b$ by one. Only the action on the actual lattices needs divisibility by $\lambda^b$. Without the full-span hypothesis the conclusion still applies to all matrices in the divided image of $D$ to this precision.

In particular take finitely many types of square invertible single-vector blocks $B/\lambda^b$, each repeated many times. For each type we can retain all but boundedly many **hyperbolic pairs of indices** after the codimension loss in §6. In fact intersect the retained subspace with each of the two index halves for that type. In the resulting spaces the dot pairing on multiplicities has rank at least the original multiplicity minus twice the codimension. Choose mutually dual bases on nondegenerate subspaces. This gives complete paired blocks with the intended matrix, orthogonal across pairs and types. Their orthogonal complement relative to this retained pairing can be taken simultaneously in both signs by the same multiplicity decomposition. At grade $b$ all these packet pairs therefore give nonsingular summands of the actual derived pairings. All residual dimensions outside these pairs are bounded independently of their multiplicities.

This conclusion uses the full actual order only as an auxiliary lattice, never as an extra abelian variety or as a hypothesis on its Tate–Shafarevich group. It does not imply the full-span hypothesis.
