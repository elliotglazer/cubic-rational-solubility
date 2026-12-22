# Simultaneous isogeny Selmer interpolation over conjugate fields

Proof, 21 December 2026. This extends the one-field argument in elliptic-interpolation.md. The common twist is a scalar in the smallest field. The method uses the full regular representation, including its nonsemisimple part, to allow conjugate rotation characters. It gives dimensions and independence at the first isogeny, with no assertion about higher isogenies.

## 1. Hypotheses

Let $M/k$ be finite Galois with group $\Gamma$, containing $\mu_3$. Write $\chi$ for the mod-three cyclotomic character and $\epsilon$ for a quadratic character nontrivial over $M$. Fix the same equianharmonic elliptic curve and isogeny as in the one-field note with plus coefficient $\mathbf F_3(\epsilon)$ and opposite coefficient $\mathbf F_3(\epsilon\chi)$. All linear algebra is over $\mathbf F_3$.

Choose finitely many representatives $a$ of **distinct** $\Gamma$-orbits of classes in $H^1(M,\mu_3)$, allowing zero. Write $H=H_a$ for the full stabilizer, $L=M^H$, and fix a class over $L$ restricting to $a$. This last condition matters if $3\mid |H|$. At each such representative allow also any collection of quadratic characters $\psi:H\to\{1,-1\}$, including the trivial character. Use only one from each pair $\{\psi,\psi\chi\}$, since the opposite isogeny is included. Consider the curves over $L$ obtained by the indicated cubic twist and the additional quadratic twist $\psi$, and their two arrows with coefficients
$$
                \epsilon\sigma_+,\quad \epsilon\sigma_-,
         \qquad \sigma_+=\psi,\quad \sigma_-=\psi\chi.
$$
If $\chi|_H=1$ the signs coincide and only one copy is used. Require that at every place the decomposition subgroup of $M/L$ have cyclic Sylow three-subgroup. In particular this holds if the stabilizers have cyclic Sylow three-subgroups.

Fix a sufficiently large old set $S$ on $k$ as in the one-field note and use all places above it. Include all ramification and bad reduction and kill the ideal class groups modulo three over the sign fields in all systems. On $M$ write $J$ for the old global space $H^1(G_{M,S},\epsilon)$ and $V$ for the sum of the corresponding old local spaces. Choose an identification of $\mu_3$ with the scalars on $M$. The resulting local pairing $\Omega$ on $V$ is alternating perfect, $J$ embeds as a Lagrangian, and
$$
                    \Omega(gu,gv)=\chi(g)\Omega(u,v).
$$
Here $g$ acts with the coefficient action on the class. Equivalently choose lifts with positive $\epsilon$. These assertions use local duality, reciprocity and Poitou–Tate as in §2 of the one-field note.

Take any $\Gamma$-stable subspace $X\subset J$. For each system over $L$ write $J_\pm,V_\pm$ for the old global and old local spaces with the above coefficients, and set
$$
                 X_\pm=\{x\in J_\pm:\operatorname{res}_M x\in X\}.
$$
Let $A_\pm\subset J_\pm$ be the original first-isogeny Selmers, defined by the old Kummer spaces $\mathcal L_\pm\subset V_\pm$, which are exact annihilators. As before write $d_\pm=\dim(X_\pm\cap A_\pm)$.

**Claim.** For each system choose independently
$$
              0\le r\le \min(\dim A_+-d_+,\dim A_--d_-).
$$
One $b\in k^\times/k^{\times3}$ locally a cube at $S$ gives dimensions $\dim A'_\pm=\dim A_\pm-r$ in every system, keeping the prescribed intersections with $X_\pm$.
 Restrict the new Selmers to $M$, identifying the coefficients with $\epsilon$, and include all their conjugates (one per left coset $\gamma H$, and the coincident signs only once). In any relation among these spaces modulo $J$, each summand separately comes from the prescribed intersection.

Optional marking. Let $\mathcal G$ be a finite Galois quotient of $G_k$ carrying $M$, $\epsilon$ and all the twisting classes and conjugates over $M$. Assume a central involution in the kernel over $M$ with negative $\epsilon$. Without a marking such a quotient is obtained from the rotations over $M$ and the independent sign. As in the one-field note, a cocycle $\theta$ with full translation image over the kernel of $\mathcal G$ can be required to have zero evaluation on selected Frobenius lifts at every prime supporting $b$ modulo cubes. For this assume the central involution acts by minus on the translation module and $X$ contains all the equivariant projections of $\theta|_{G_M}$ to the coefficient $\epsilon$ over $M$. Enlarge $S$ to include all ramification. The new primes will be completely split in $M$ and $\epsilon$, except for one auxiliary prime whose linear Frobenius is the negative central involution times a three-element.

## 2. Coordinates upstairs

Take a good prime $q_i$ of $k$ split in $M$ and $\epsilon$. Choose a prime $w_i$ above it in $M$ and compatible local coordinates there as in the one-field note. Transport the Frobenius and tame generator by $g$ to $w_{i,g}=g w_i$. A local pair of classes with coordinates $(u,m)$ and $(u',m')$ contributes
$$
                         \chi(g)(u m'-m u')
$$
to $\Omega$ with the chosen normalization. In fact the transport acts by $\chi(g)$ on the identification of the value group with $\mu_3$. Let $I$ be the diagonal matrix of signs $\chi(g)$ on the new coordinates indexed by $(i,g)$.

For each prime select a column $h_i\in V$ annihilating $X$. Require Frobenius at $w_i$ to evaluate on $x\in J$ as $\Omega(h_i,x)$. This permits a global class $z_i$ with residue one at $w_i$, unramified at the other primes outside $S$ and with old localization exactly $h_i$. Indeed prescribed residues are possible by Poitou–Tate since the opposite tests strict at $S$ vanish, and pairing with $J$ shows that the error in the old localization belongs to $J^\perp=J$. Subtract that error. The source $z_i$ is now unique, and its conjugate at $w_{i,g}$ has old column $g h_i$. Write $Z$ for the matrix of all these columns. The old and new coordinates of the global classes with new residue vector $m$ are
$$
        x+Zm,\qquad (Rx+Cm,m),\qquad
        R=I Z^t\Omega,\quad x\in J .
$$
Write $C$ for the Frobenius readings of all the sources at all the new sites. We use $R$ also on all of $V$ by the displayed formula. Reciprocity gives
$$
          C^t I-I C+Z^t\Omega Z=0 .
$$
Consequently
$$
          A=C-\tfrac12 RZ,\qquad A^t I=I A .
$$
Both $C$ and $A$ commute with the action on site coordinates by left translation.

For $b$ of valuation one at each $q_i$ the new Kummer conditions at these sites for a twisting class $a$ are $u=D_a m$ where
$$
          (D_a)_{i,g}=d_i+\ell_i(g^{-1}a).
$$
Here $\ell_i$ is a linear form on the span of all the conjugate twisting classes over $M$, and $d_i$ varies with the unit part of $b$. The local isogeny computation is §2 of the one-field note. Transporting the generators multiplies the tame Kummer reading of $b$ by $\chi(g)$ and similarly multiplies the Frobenius reading of $g^{-1}a$ by $\chi(g)$ to get that of $a$ at $w_{i,g}$. The two factors cancel. The underlying curve and the common scalar are defined over $k$, and $\psi$ is invisible at a split place. This gives the same $d_i$ for all the conjugates and both signs. Put
$$
        P_a=D_a-A .
$$
The local equations become
$$
              P_a m=R(x+Zm/2).
$$

## 3. Prime choices and the unknown self blocks

We may prescribe all the $h_i\in X^\perp$, all $\ell_i$, and every off-diagonal block of $A$ subject to left equivariance and $A^t I=I A$. Here a block consists of all positions over one prime of $k$. Indeed a Frobenius over $M$ of positive $\epsilon$ has arbitrary evaluations on independent rotation classes by independence after restriction across the degree-two sign. It may first be chosen to have zero translation, using fullness if marking. Over the joint kernel of the linear and translation data the only $J$ classes lost to evaluation are projections of the original translation. The proof is to factor a vanishing class through the translation, subtract this projection and apply inflation-restriction using the negative central involution, exactly as in the one-field note. The prescribed values on those projections are zero. On adjoining a prime, we can also prescribe the values of all earlier sources $g z_j$ at its Frobenius, since their distinct private inertia coordinates give independent restrictions on that same kernel modulo all old classes. Chebotarev over $k$ with a choice of lift gives the new prime and distinguished place. This determines the desired whole row block by translation, hence its transpose counterpart by reciprocity. The self block of $A$ may remain unknown until the site is chosen.

The constants $d_i$ are freely adjustable after all this. Take a scalar $b_0$ with the prescribed unit readings, valuation one at the selected sites, and a local cube unit at $S$. Write $(b_0)=(\prod q_i)\mathfrak d$. In the ray class group modulo cubes for a sufficiently deep modulus on $S$ and the selected sites, choose an auxiliary prime $q_*$ in the class of $\mathfrak d$ with linear Frobenius equal to the negative central involution times a three-element. The joint quotient of the ray field and $\mathcal G$ has exponent dividing three on their intersection, so a Sylow three-subgroup surjects onto this common quotient and the central involution acts there trivially. This proves compatibility. Translation can again be killed, since a negative involution times a unipotent has no fixed vectors on the translation module, and the translation image is full. As in the one-field note the ray condition changes $b_0$ into the desired scalar supported modulo cubes at the chosen sites and $q_*$. The decomposition degrees above $q_*$ in $M$ are odd, $\chi$ and all the $\psi$ are positive on the corresponding Frobenius powers, and $\epsilon$ is negative. Thus the two coefficient modules are locally acyclic at this auxiliary site in every system.

We now show that for computations with the inverse of $P_a$ we may use **any** constant self blocks having the prescribed adjoint symmetry and equivariance. The construction preserves one copy of each effective row in the residues and doubles its contribution to the output $Zm$.

First consider each required pair $(h_i,\ell_i)$ as a vertex type. Include a dummy type $(0,0)$. Use many vertices of each type, prescribing the off-diagonal blocks during prime choice. One may ensure that after learning the self blocks, any desired bounded configuration of allowed off-diagonal blocks can be chosen with all selected vertices of each type having the same self block, known before specifying the configuration.
 To see this, give each type $N$ vertices, and each oriented pair (one orientation per edge) an independent uniform color from the finite palette of equivariant blocks. The reverse color is forced by the adjoint rule. In each type select a most frequent self color, hence a subset of size at least $cN$ for fixed $c>0$. For any fixed such subsets and any fixed configuration on $d\ge2$ vertices there are $\gg N^2$ edge-disjoint placements. Greedy packing works since there are $\gg N^d$ choices initially and a chosen placement spoils $O(N^{d-2})$ choices. The probability all these placements fail is at most $\exp(-c' N^2)$ with $c'>0$ independent of $N$. The union over the $\exp(O(N))$ choices of subsets and the bounded configurations still has probability less than one for large $N$. Thus fix good colors before choosing primes. Discard unused primes from the support. The sources at the retained sites are unchanged and the scalar need only be chosen afterwards. This is the finite colored selection argument used also for the Prym calculations.

To implement the chosen effective matrix, pad it with harmless identity rows of type $(0,0)$ so that its size in blocks is $r>|\Gamma|$. Duplicate each effective row. The two actual diagonal blocks of $P_a$ are the same $U_i+D_i'$ with $U_i$ constant and $D_i'$ the diagonal of variable entries $\ell_i(g^{-1}a)$. If we need $B_i+D_i'$ on this row put $B_i-U_i$ between the two copies. The diagonal and antidiagonal subspaces of the pair, with respective vectors $(s,s)$ and $(t,-t)$, now have blocks $B_i+D_i'$ and $2U_i-B_i+D_i'$. Between separate pairs use half the desired effective cross block in each position. Thus the diagonal subspaces give exactly the desired matrix and the antidiagonal subspaces are uncoupled from them.

Use also $r$ pairs of dummy rows, each with the same constant self block $U$ before adjusting the scalar diagonal, and put zero on the diagonal subspaces of the dummy pairs by choosing the negative of the adjusted self block as the within-pair coupling. Their antidiagonal blocks are twice the adjusted self blocks. Prescribe the remaining couplings as follows. Couple the original antidiagonal subspaces to the dummy diagonal subspaces by the identity and its adjoint. This gives a block
$$
                         \begin{pmatrix}*&1\\1&0\end{pmatrix}
$$
which is invertible for every specialization. On the dummy antidiagonal subspaces alone arrange the block
$$
                      1_r\otimes 2U+T\otimes 1_{|\Gamma|},
$$
using a symmetric scalar matrix $T$ of irreducible characteristic polynomial of degree $r$. Its diagonal entries are obtained by the scalar adjustments just mentioned. Such $T$ represents multiplication by a generator of the field of size $3^r$, with respect to an orthonormal basis for a scaled trace form $(x,y)\mapsto\operatorname{Tr}(a x y)$. Its determinant square class as a form can be prescribed by the surjectivity of the norm, so the basis exists. The displayed block is invertible since eigenvalues of $2U$ have degree at most $|\Gamma|<r$. All changes of basis on pairs have Gram multiplier two, so the required adjoints are respected on returning to actual coordinates. This proves invertibility of all surplus blocks with no condition on $U_i$ or $U$. The right-hand side $R$ is duplicated on each original pair and zero on dummy pairs. Thus solving with it uses only the diagonal subspaces of the original pairs, contributing exactly the asserted factor of two on output.

## 4. Passing to each field without dividing by the stabilizer order

Fix $a,\psi$ and its stabilizer $H$. Use one representative $g$ per right coset $Hg$ of $H$ in $\Gamma$, with $1$ for $H$. This gives the places over $q_i$ of $L$.
 The old columns of the sources over $L$ for the two signs are
$$
               Z_{\pm,i,g}=\operatorname{cor}_{M/L}^{\pm}(g h_i).
$$
Indeed corestrict $g z_i$ with the indicated coefficient identification over $M$. The residue at the selected place is one, since only one summand contributes at a completely split prime. On restriction to $M$ the residue vector has entries $\sigma_\pm(\eta)$ at $\eta g$, $\eta\in H$, and zero elsewhere. Frobenius readings behave the same way. Every global class over $L$ with given residues is generated by these sources and $J_\pm$.

Write $\Omega_L$ for the old pairing between opposite signs, using the reverse order with its negative transpose, and
$$
        (R_\pm x)_{i,g}=\chi(g)\Omega_L(Z_{\mp,i,g},x).
$$
This is the global Frobenius reading on old classes, by reciprocity. It is defined on the entire old local space $V_\pm$. The projection formula gives
$$
  \Omega_L\big(\operatorname{cor}^{\mp}g h_i,
                    \operatorname{cor}^{\pm}g' h_j\big)
   = \sum_{\eta\in H}\sigma_\pm(\eta)\Omega(g h_i,\eta g'h_j).
$$
It follows that $R_\pm Z_\pm$ is exactly $RZ$ restricted to the subspace $m_{\eta g}=\sigma_\pm(\eta)m_g$, in the given coset coordinates. The actual Frobenius matrix is likewise obtained by restriction of $C$, so $P_{a,\pm}$ is the same restriction of $P_a$. The diagonal variables do commute with this $H$-action by definition of the stabilizer. Whenever $P_a$ is invertible, its inverse commutes with $H$ as well, and restriction of this inverse gives the required inverse even if $3\mid |H|$.

Thus for each sign the equations are
$$
  P_{a,\pm}m=R_\pm(x+Z_\pm m/2),\qquad
  x\in J_\pm,\qquad\hbox{old localization }x+Z_\pm m.
$$
Let
$$
                B_\pm=Z_\pm P_{a,\pm}^{-1}R_\pm .
$$
If $B_\pm^2=0$ on $V_\pm$, multiplying by $Z_\pm P_{a,\pm}^{-1}$ gives $Z_\pm m=B_\pm x$ uniquely since $1-B_\pm/2$ is invertible. Conversely
$$
              m=P_{a,\pm}^{-1}R_\pm(x+B_\pm x/2)
$$
is the unique solution. In particular there are no hidden classes with zero old parameter.

## 5. Choosing the old columns

Let $K_\pm\subset V_\pm$ be the kernels of restriction to $V$. Then $K_\pm\cap J_\pm=0$, since restricted global old classes localize injectively on $M$ and the coefficient has no global invariants there. Moreover $K_+$ and $K_-$ annihilate each other. Locally one may first pass by a prime-to-three extension to the fixed field of a Sylow three-subgroup in the decomposition group; this multiplies the pairing by a unit. If the coefficient still has no invariants over the top field the kernel is zero. Otherwise both signs over this intermediate field are trivial, and the two kernels inflate from the same cyclic three-group. They are contained in a common subspace of dimension at most one in the alternating scalar pairing, hence pair trivially.

Choose complementary spaces
$$
              V_\pm=J_\pm\oplus W_\pm,\qquad
              K_\pm\subset W_\pm,\quad W_+\perp W_- .
$$
Indeed $J_+\to K_-^*$ is onto because $K_-\cap J_-=0$. Hence $K_-^\perp\to V_+/J_+$ is onto.
 Take a section into it containing $K_+$ and then its annihilator on the other side. For coincident signs use a Lagrangian complement containing the isotropic $K_+$, obtained by extending a basis of $K_+$ dual to part of a basis of $J_+$ to a symplectic basis.

For $h\in X^\perp$ the possible values of $\operatorname{cor}^{\pm}h$ are
$$
                       (K_\mp+X_\mp)^\perp .
$$
Indeed their annihilator consists of the local classes downstairs whose restriction belongs to $X$. A restriction lying in $X$ comes from a unique old global class upstairs. It is $H$-invariant with the indicated twisted coefficient action by injectivity of global localization upstairs. It therefore descends by inflation-restriction since the coefficient has zero global invariants over $M$, and it remains unramified off $S$ because $M/L$ is unramified there. This proves the formula. All the corestrictions for the distinct characters $\sigma$ of this fixed $H$ can be prescribed independently within their images. To see this, dualize the combined map. The opposite restrictions for different characters land in distinct character eigenspaces of $H$ on $V$. Their sum is direct and its intersection with the $H$-stable $X$ is the sum of the respective intersections: the direct sum of the character spaces is itself semisimple, regardless of the order of $H$. This proves independence.

In particular we can require the corestriction for one particular character to be any element of $W_\pm$ representing a functional on $J_\mp/X_\mp$ and all others to vanish. Coincident signs of course get the same value. Different orbit representatives will be isolated by the matrix below, so we need no simultaneous trace condition between different stabilizers.

## 6. Interpolation and separation

We give the effective matrix explicitly. Take any monomial $f$ in linear functions of the twisting classes and the symmetric invertible matrix from §4 of elliptic-interpolation.md,
$$
   \mathcal P=\begin{pmatrix}0&T^t\\T&0\end{pmatrix},
    \qquad T_{jj}=1,\quad T_{j,j+1}=-f_j,\qquad f=\prod_j f_j ,
$$
with all other entries of $T$ zero. Its inverse has zero diagonal halves and the indicated top right corner entry is $f$. Give each position a copy of the regular coordinates indexed by $\Gamma$, using the same scalar constants on every copy, with $f_j$ on copy $g$ evaluated at $g^{-1}a$ at specialization $a$. A congruence by sum and difference on disjoint symmetric pairs of the variable part diagonalizes that part with entries of the permitted form $\ell_i(g^{-1}a)$. The same scalar change of coordinates applies to the columns on the right and the transpose to the rows on the left of the pencil. In detail, for $\mathcal P'=D^t\mathcal P D$ use $Z'=ZD$, $R'=D^tR$, so $Z'\mathcal P'^{-1}R'=Z\mathcal P^{-1}R$. These transformations commute with translation and the pairing signs. Thus §3 realizes this matrix, with the common output factor two and a fixed invertible coordinate change for reading residues.

A direct sum of such blocks, with one input and one output column on the two corner positions, realizes the corresponding off-diagonal contribution to $B_\pm$, plus its reversed contribution, multiplied on copy $g$ by any prescribed scalar function $f(g^{-1}a)$. Indeed a polynomial gives every function on the finite space, using products of the coordinate indicators $1-(x-c)^2$. Absorb the output factor two into the coefficients. For a given representative $a_0$ choose $f$ the indicator of $a_0$. Then every other orbit gives zero and at $a=a_0$ only the coset $H$ survives. On this coset the resulting map in sign plus has the form
$$
 z \longmapsto
   v_+\Omega_L(w_-,z)+w_+\Omega_L(v_-,z),
 \quad v_\pm=\operatorname{cor}^{\pm}h,\quad w_\pm=\operatorname{cor}^{\pm}h'.
$$
The minus map is obtained by exchanging the signs, with the pairing read in reverse order as in §4. With distinct characters use §5 to retain only $v_+$ and $w_-$ and the corresponding opposite term. With identical signs this gives symmetric sums, and taking $h=h'$ gives twice the square. The traces in other sign systems for the same representative can all be made zero. In each system the maps land in $W_\pm$, kill $W_\pm$ and $X_\pm$, and hence square to zero. The chosen columns can have arbitrary traces outside this system if isolated by the indicator. No division by $|H|$ occurs.

Choose $r$ functionals annihilating $X_+$ and independent on $A_+$, and likewise $r$ annihilating $X_-$ and independent on $A_-$. Pair them term by term via the preceding maps, using the same functionals for coincident signs. The old condition is
$$
                           x+B_\pm x\in\mathcal L_\pm.
$$
Testing with $A_\mp$ shows $B_\pm x=0$, by independence of the functionals on $A_\mp$. Consequently the solution space is $A_\pm\cap\ker B_\pm$, of the desired dimension, and contains the prescribed intersection.

Finally take further indicator blocks with only one column present on the last corner, the other columns being zero before congruence, to observe any functional on $J_\pm/X_\pm$ from the first corner of the residues. The zero diagonal halves of the inverse give zero contribution to $B_\pm$ even before inserting indicators. The actual input equals $x$ by the preceding paragraph. In each indicated system use a basis of these functionals. On restriction upstairs the recovered reading is supported on $H$, with values at $\eta\in H$ equal to $\sigma_\pm(\eta)$ times its value at one. This follows because the coordinate transformations use the same scalars for each $g$ and the restricted residues transform by that character. It is zero for every other selected system, including a distinct opposite character by the independent trace choice. The reading for a conjugate by $\gamma$ is correspondingly supported on $\gamma H$. The supports for different conjugates are disjoint. Any relation modulo $J$ has zero new residues and thus each solution has old parameter in its own $X_\pm$. Its residues then vanish identically since $R_\pm$ vanishes on these spaces by the original condition $h_i\in X^\perp$ and stability under $\Gamma$. The corresponding global class is precisely the retained old class. This proves the claim.

The requirement that the chosen cubic twist descend to its full stabilizer has not been removed here. In particular, if different twists coincide over $M$ but differ over their fields of definition, split primes cannot distinguish those twists by these diagonal readings. The auxiliary prime also cannot distinguish them since its coefficient cohomology vanishes. Such twists require a separate analysis.
