# Dormant marked witnesses for the finite stopping test

Proof draft, 22 December 2026. Read with fano-singular-rigidity.md, fano-stopping.md and fano-quadratic-tower.md. The purpose of the witnesses is to get past the unknown lower lifts in §5 of fano-singular-rigidity. Their own length requirement stops **two layers below** the positive mark at the digit in question. This is a conditional approach pending the joint lifting argument, not a completed construction.

## 1. Detection with no conditions on the higher values of the moving tester

Use $T=\chi T_3 J$ and the positive semilinear action $R$, with $\sigma=1+\lambda\bmod\lambda^2$ on normalized scalar inertia. Put $T_a=T\chi^a$ for an integer $a$, so only the parity matters. Write $T_{a,l}=T_a/\lambda^l$. We use the perfect pairing of $T_{a,l}$ and $T_{a+l,l}$ into the $3$-primary roots of unity, normalized to give a fixed nonzero multiple of $\beta$ on the last layer of the first versus the first layer of the second. This convention follows by identifying the second coefficient with the Cartier dual of the first via the polarization and $\lambda^\dagger=-\lambda$. Local Kummer conditions are exact annihilators.

Fix a parity $p$, the parity of $m$ in fano-stopping (3), and an integer $j\ge2$. Suppose $\Pi:T\to T_p$ is $\mathcal O$-linear, of adjoint sign $(-1)^p$, and commutes with Galois through $\lambda^j$. Thus
$$
 C(g)=R_p(g)\Pi R(g)^{-1}-\Pi,\qquad
 D(g)=\lambda^{-j} C(g)\bmod\lambda
$$
define an order-$j$ discrepancy and a residual matrix cocycle. Both are independent of the scalar twist. Use a fixed normal extension $L$ splitting the lines and sign; $D|_{G_L}$ is additive.

Take a positive Kummer Selmer lift $X$ through $j+1$ with prescribed leading cocycle $x=\eta$. Suppose that a test $y$ of sign $\chi^{p+1}$ has an ordinary lift $Y$ through $j$, and
$$
             \lambda y=\Pi X_2 \text{ in }H^1(k,T_{p,2}).
$$
Choose $b$ to realize the comparison and put
$$
 Z=\lambda Y+\partial_p b-\Pi X,\qquad
 u=Z/\lambda^2\in C^1(k,T_{p,j-1}).
$$
This gives the exact identity
$$
           \partial u=-\lambda^{j-2}D\cup x.                     \tag{1}
$$
In particular $u$ is a cocycle over $L$. There is **no** hypothesis on $u\bmod\lambda$ nor on any intermediate digit. We do not divide the equality in cohomology; $Z$ is literally zero through length two.

Put $t=\chi^{p+j-1}$. Take any witness $A$ through length $j-1$ in the dual coefficients $T_{p+j-1,j-1}$. It must be a global cocycle. Its leading term $a$ is to be a projected regular source,
$$
 a=\pi b^*,\qquad
 b^*\in Z^1(k,U),\qquad
 U=\mathbf F_3[G]\otimes M,\quad G=\operatorname{Gal}(L/k),\quad
 \pi(e_g\otimes z)=t(g)\rho(g)z,
$$
where $G$ acts on the first factor only. Prescribe these restrictions.

* Away from a finite set $S$ of old places and the active scalar sites, require all coefficients, lifts and sources to be unramified, including the indicated $3$-primary finite quotients.
* At $v\in S$, write $b^*=\partial d_v$ locally. Require $A=\partial \widetilde d_v$ with $\widetilde d_v\bmod\lambda=\pi d_v$. The chosen primitive matters. Neither $X$ nor $Y$ needs to be zero here.
* All remaining active scalar sites are split in $L$ and of good reduction before scalar twisting, away from three. There $A,X,Y$ are ordinary Kummer lifts. Write $a(\tau_q)=m_q$ and $X_2(\tau_q)=-\lambda w_q$ at normalized inertia, in the geometric convention.

Then necessarily
$$
                  \boxed{\sum_q\beta(m_q,D(F_q) w_q)=0.}                   \tag{2}
$$
Only the original sites where $m_q\ne0$ occur. **Subsequent wholly split scalar sites with $a=0$ need no restriction on their readings on the separate scalar components of $b^*$.**

Here is the proof. In the residual pairing, $\langle D\cup x,\pi(-)\rangle$ is a cocycle on $G$ with values in $U^*(1)$, a free $G$-module. Choose a normalized primitive $\gamma$ there by Shapiro. Then
$$
                    \langle u\cup A\rangle +\gamma\cup b^*
$$
is closed on $k$, with $\gamma$ normalized in the dual pairing on the top layer. At $S$, modulo coboundaries the first term equals $\langle\partial u,\widetilde d_v\rangle$ and the second equals $\langle\partial\gamma,d_v\rangle$; they cancel. At other unramified places the local invariant is zero. At split scalar places $\gamma$ vanishes identically. The equations there are literal local coboundary equations $X=\partial v$, $\lambda Y=\partial v'$ through $j+1$, where $v\bmod\lambda=-w_q$. Indeed on such a site the entire rational three-primary torsion is killed by $\lambda$ because the inertia multiplier differs from one by a uniformizer. Local Kummer classes are obtained from these torsion points and a one-layer larger division, and their images with zero residual are coboundaries. In the formula for $X$ use such a division in $\lambda^{-1}T$ if necessary; since $x$ vanishes on the decomposition group and inertia has valuation one, the chosen division for $X$ belongs to $T$. Now
$$
 Z=\partial_p(v'+b-\Pi v)+C\cup v .
$$
The coefficient in parentheses is divisible by $\lambda$ by testing inertia. Consequently $u$ differs from $-\lambda^{j-2}D w_q$ by a local Kummer cocycle (a coboundary with primitive in $\lambda^{-1}T$). The latter unramified correction pairs with $A$ by the displayed summand in (2), with a common nonzero sign and scale. Local duality and reciprocity prove (2). If the chosen $\tau_q$ differs by an inverse from the generator fixed by the local invariant, insert the corresponding sign in each summand; in the packets below all residues of the scalar are $+1$ in a common transported convention.

Thus the cost of detecting an equivariance error at order $j$ is a **separate** marked lift only through $j-1$. The witness need not itself satisfy any special rigidity. This avoids assuming that the additive correction called $z'$ in fano-singular-rigidity §5 vanishes.

## 2. The finite test and the independent or coupled cyclic nine case

Use the finite vector space of matrix-valued functions on a fixed quotient of $G_L$ detecting all of the linear data at the precision of interest, excluding the variable scalar (which drops out of every discrepancy). For $j\ge2$ define
$$
 \mathcal K_j=\{\Pi:T\to T_p\text{ linear with adjoint sign }(-1)^p,\ C_\Pi=0\bmod\lambda^j\},
 \qquad
 \mathcal N_j=
 \{ D_\Pi|_{G_L}:\Pi\in\mathcal K_j,\ \Pi=0\bmod\lambda^2\}.
$$
These are additive groups and the latter is an $\mathbf F_3$-subspace; representatives through $\lambda^{j+1}$ suffice. For a functional $\Theta$ on such functions use the linear combination of moments
$$
                          \sum_i \beta(m_i,D(F_i)w_i).               \tag{3}
$$
Suppose through a fixed bound $d$ one has witnesses in §1 for a basis of the annihilator of $\mathcal N_j$ for each $2\le j<d$ and both needed parities. It suffices to use a basis separating the quotient of the actual discrepancy space by $\mathcal N_j$.

Suppose for now that a discrepancy of a map in $\mathcal K_j$ vanishing on $G_L$ can be removed by changing the map at order $j$ alone. Given any initial comparison at order two, (2) forces its discrepancy at order two to belong to $\mathcal N_2$, hence allows correction with the two-layer map fixed. More generally, having reached $\mathcal K_j$, subtract an element zero through two layers cancelling the restriction to $G_L$, then remove the inflated discrepancy by the assumption. This gives $\mathcal K_{j+1}$ with the given two-layer map. The induction uses solely the two-layer comparison with $y$ at every step. The intermediate maps need not give any comparison with its chosen higher lift.

The assumption holds when the positive-sign image on the lines is cyclic with generator acting cyclically on $M$. In particular this covers the order-nine case with a single Jordan block of size five and either compatible sign action. Let $s$ be a positive-sign lift of the generator. The reduction of $R(s)$ is cyclic, so any map commuting with $R(s)$ modulo $\lambda^j$ is a polynomial in it modulo that precision: determine the polynomial on a cyclic basis vector, then use its orbit basis, which remains a basis over the local coefficient ring. Lift the coefficients to $\mathcal O$. The result commutes with $R(s)$ exactly and still commutes modulo $\lambda^{j+1}$ with every element of $G_L$, since the change is divisible by $\lambda^j$ and the residual action there is trivial. Hence it commutes with the whole positive-sign subgroup through the new precision. If necessary average with the action $P\mapsto R_p(g)P R(g)^{-1}$ for one negative-sign coset representative, then take the indicated adjoint part. Both operations retain the previous reduction and the new congruence. This proof does not require a group-theoretic splitting over the cyclotomic involution.

The initial comparison at order two still requires (14) of fano-jet-affine, followed by the inflation correction in fano-singular-rigidity. Its possible wrong-adjoint ambiguity at order one is absent in independent $C_9$ for $p$ even by the central negative sign. For coupled sign or the other parity that ambiguity has to be addressed separately. At all later steps we only change the map at order at least two, so the adjoint adjustment is free.

By compactness from fano-stopping we may take $d$ large enough to conclude an actual equivariant map with the specified reduction. A positive solution through $d+2$ and the two-layer comparisons for all the required surviving tests now imply Kummer membership of the original mark. This conclusion is conditional on the stated witness construction and the other prerequisites, not on a uniform bound for Tate–Shafarevich.

## 3. Producing all leading moments

For the sign $t=\chi^{p+j-1}$ the residual test $a$ in §1 is exactly the kernel vector in (4) of fano-singular-rigidity, with $m_i$ its residues. Use its paired blocks with zero raw readings between different packets and the mutually isotropic old columns. Every $\Theta$ annihilating $\mathcal N_j$ is realizable by (3), with the following qualification at $j=2$ concerning the adjoint sign.

Indeed, by §§3–4 of that note the only constraints on the combined moments are
$$
             \sum_i\beta(m_i,[S,f_i]w_i)=0
$$
for $S$ intertwining $\rho$ with $t\rho$ and $Sx$ a coboundary for $t\rho$. For $j\ge3$, lift $S$ arbitrarily and take the map $\lambda^{j-1}S$. It has the right equivariance through $j$, and on $G_L$ its discrepancy at order $j$ is $[f,S]$. Projecting onto the required adjoint sign of the order-$j$ discrepancy amounts to projecting the map onto the required adjoint sign before taking its discrepancy. Thus that projection belongs to $\mathcal N_j$. More explicitly, unitarity up to scalar implies $D^\dagger=(-1)^{p+j}D$ and $f^\dagger=f$, so $[f,S]$ has the relevant symmetry exactly from the part $S^\dagger=(-1)^{p+j-1}S$. Extend the functional by zero on the opposite symmetry. For $j=2$, $S$ of the required parity with $Sx$ a coboundary may be accommodated by allowing the order-one changes $\lambda S$ **which leave the comparison with $X_2$ unchanged in cohomology** in the definition of $\mathcal N_2$. This relaxation does not affect any subsequent argument. In independent $C_9$ for $p$ even all such $S$ are zero anyway.

In this way the moment requirement and all the lower congruence conditions are simultaneous linear problems. The new residual witnesses are locally zero with specified primitives at $S$, as required: the old columns of the regular $b^*$ cancel by balance, and the leading $a$ is chosen as their actual projection. One may append any number of type-zero dummy vertices with arbitrary leading residues in balanced triples; these ensure independent translation directions for the enlarged residual module. The signed graph criterion of fano-singular-rigidity applies to the **whole** chosen input, including all dummy vertices.

## 4. The first pure observable between the positive mark and a witness

The next step is to obtain the required lifts, not just leading values. Here is a compatibility check for the strategy of applying fano-quadratic-tower to a vector of marks simultaneously, with levels truncated at different depths.

For local lifts $W_X,W_A$ of the positive mark and one witness, consider any scalar-invariant equivariant-to-leading-order biadditive pairing $\mathbb B$ of their lattices with $\mathbb C=\partial\mathbb B$ of level at most one. By “level one” here we mean that $\mathbb C$ factors on the residual coefficient in both variables. Its pure mixed observable on the leading marks has
$$
 F=\mathbb B(W_X,W_A),\qquad D=\mathbb C\cup x\cup a,\qquad
 \mathcal I=\sum_v\operatorname{inv}_v(F_v-P),\quad\partial P=D.
$$
Use ordinary transported cups throughout. By the same projection as in §1, with the sign of the primitive reversed when necessary, one may take $P=\gamma\cup b^*$ with $\partial\gamma=\langle\mathbb C\cup x,\pi(-)\rangle$. Where $W_A=d\widetilde d_v$ at $S$, $F$ differs from $\mathbb C(x,\pi d_v)$ by a coboundary (apply the differential to $\mathbb B(W_X,\widetilde d_v)$), exactly as $P$ does. At split scalar sites use $W_X=d v$, $v\bmod\lambda=-w_q$. Integration by parts leaves $-\mathbb C(v,a)$ and $P=0$ there. Hence up to the common normalization
$$
                   \mathcal I=\sum_q \mathbb C(F_q)(w_q,m_q).       \tag{4}
$$

This vanishes for all pairings of level at most $j$ when the witness targets order $j$. To see this, identify the pairing of actual level $b\le j$ with a matrix $P:T\to T_{p+j-1+b}$ modulo $\lambda^b$ via the duality convention of §1. Scalar invariance makes this an $\mathcal O$-linear matrix. Its discrepancy has order at least $b-1$. Multiplying by $\lambda^{j-b+1}$ gives a map to $T_p$ commuting through $\lambda^j$ and with discrepancy at order $j$ precisely the function in (4), up to sign and the pairing normalization. If $b\le j-1$ this map is zero modulo $\lambda^2$ as required. For $b=j$ the situation requires care: its leading matrix $S$ intertwines $\rho$ with $\chi^{p+1}\rho$. In independent $C_9$ for $p$ even this forces $S=0$, so the preceding argument applies without qualification. In general we must ensure that the relevant symmetry part satisfies $Sx$ a coboundary, or that (4) vanishes on the additional maps by some other means. Projecting to the discrepancy symmetry of §3 as there costs nothing because the functional was extended by zero on the other symmetry.

Why this cutoff? To lift the witness itself through $j-1$, the highest ordinary step of the tower is $m=j-2$, using full forms through level $m+2=j$. Only the $X$-only forms need to be carried to a higher precision from the outset. Once the witness target depth is reached, one would freeze all its actual lift equations, with their then strictly lower weights, during subsequent steps of the $X$-only tower. This weight separation and the initial joint affine construction are additional tasks; §4 only settles the first mixed pure compatibility in the indicated independent case.


### 4a. Removing the qualification on the highest mixed form

There is a useful refinement if the augmented tower is run on a **direct sum of marks**. It is enough to precommit a system of pure forms bounded by the maximum precisions, closed under addition, containing the forms demanded by the lifting induction. In particular on the coordinates of a witness to be stopped at length $j-1$, the **highest** level $j$ in its block need not be unrestricted. At the last stage $m=j-2$, a genuinely new level-$m+2$ term is introduced only by turning a leading affine test into a pure observable. Its leading matrix $P$ must satisfy $P\mathbf x$ a coboundary, where $\mathbf x$ is the full vector of leading marks. This is exactly the translation condition on $c$ in (14) of fano-jet-affine, or the condition that $b^{(0)}+\partial\Omega$ have dropped one level in (5) of fano-quadratic-tower. All subsequent changes of the discrepancy by coboundaries at this stage affect only level $m+1$ or below.

Arrange that the witness marks have independent full translation image over $G_L$, by private dummy sites with spanning residues for each. The condition $P\mathbf x$ a coboundary then implies that **every column on any witness is zero**. Indeed on $G_L$ a coboundary is zero and the first mark is zero. The prescribed adjoint sign kills the corresponding rows as well. Thus we need precommit only the pure forms in which each block involving a witness stopped at length $j-1$ has level at most $j-1$, not $j$. This is an additive condition. At earlier levels, if a combination of higher forms cancels to a lower form, the restriction to these rows and columns still holds. At later levels after stopping that witness, no mixed form involving it is introduced. This observation removes the $b=j$ qualification in §4 for the proposed joint strategy; one still has to check the full induction and the exact initial affine system.

## 5. Self and cross pure observables among the witnesses

Here is a way to impose **all** first-level pure compatibility conditions involving only the witness marks, including at the bad old sites. The device does not yet lift the witnesses. Each witness has its own packet, disjoint from all others. Introduce all the scalar places before freezing their pointed full local lifts. At an old place prescribe the pointed lift of $a$ to be the coboundary of a lift of the given primitive of its regular source projection. At a split scalar packet each $W_a$ is the Kummer lift obtained from a division in $\lambda^{-1}T$: choose the division so its residual inertia is $m_q$. If $m_q=0$ take $W_a=0$. The residual graph equation gives the right Frobenius automatically.

Use the notation
$$
 \mathcal I_\mathbb B(a,a')=
    \sum_v\operatorname{inv}_v
       \big(\mathbb B(W_a\cup W_{a'})-P\big),
          \qquad \partial P=\mathbb C\cup a\cup a',
          \qquad \mathbb C=\partial\mathbb B
$$
for two witness coordinates, possibly identical, and a scalar-invariant $\mathbb B$ for which $\mathbb C$ has level one. Keep only the prescribed alternating full form on the direct sum, so interchanging the two variables in its quadratic evaluation contributes the symmetric polarization. First note:

* A pairing with $\mathbb C=0$ contributes zero. At old sites one input is a coboundary. At split scalar sites the equivariant map at the required precision preserves local Kummer classes: the divided representative in $\lambda^{-1}T$ maps to one of the same kind. Apply local duality. Thus the observable depends additively only on $\mathbb C$, and is killed by three.
* The choice of the integral lift of the primitive at an old place makes no difference by integration by parts, since the residual change is zero. At a split scalar site where $\mathbb C(F_q)=0$ this independence also holds. The latter sites will be the only ones used to change witness values after their initial choice. Hence the observable on these **additional** residual inputs is a genuinely quadratic function over $\mathbf F_3$.

First treat forms for which $\mathbb C$ is inflated from $G$. Write $a=\pi b^*$. Since $U$ is free there is a zero-cochain $\gamma$ on $G$ with $\partial\gamma=\mathbb C\circ(\pi,1)$. The global primitive is $P=\gamma(b^*\cup a')$. The contribution at old sites cancels: use integration by parts on the first variable of $\mathbb B$, with its chosen primitive, and use $b^*=\partial d_v$. Both terms give $-\mathbb C(\pi d_v,a')$ modulo coboundaries. At a split scalar site $\mathbb B$ is equivariant, so the local first term vanishes. The remaining contribution is a bilinear expression in the local regular-source readings and the projected residue and Frobenius of $a'$. In particular it is zero across distinct packets with no raw cross symbols.

For a witness with a self term, replace its packet by three copies of the **same prescribed paired-diagonal packet**, with no cross symbols. Use the residues with multipliers $1,1,-1$ in these copies. Their linear witness moment (3) is unchanged. Their three self contributions for an inflated form are identical, hence add to zero. Here the actual regular-source readings on the paired diagonal agree by construction. At places with $m=0$ away from the packet the contribution is zero because the second argument is zero in the split residual group. Extra completely split packets of the type below do not change this conclusion for any inflated form.

### 5a. The dummy bilinear symbol

Introduce auxiliary residual witnesses $e_i$ in the direct sum of all witness components, supported at new paired scalar sites split in $L$. Their scalar sources have zero old column, and the raw matrices have zero cross readings between all different packets and zero readings on the paired diagonal in each. In particular at every such site all the original witnesses are zero, $f=0$, $D=0$ for every linear discrepancy of present interest, and $\mathbb C=0$ for every pairing in use. We can give $e_i$ any vector $v_i$ on both physical members of its pair. Every combination of the $e_i$ therefore satisfies the leading local graph equations. The positive mark has an arbitrary line centre there; the raw first equation is satisfied by choosing the reference trivial on all its prior data.

For one such $e_i$, the two-cocycle $\mathbb C\cup e_i$ (a linear functional on the remaining slot) has a global primitive $H_i$. Indeed on $L$ cup $\mathbb C$ with the individual distinguished scalar sources: they are zero at every old place, $\mathbb C$ vanishes at every new place in their support, and elsewhere the cup is unramified. Triviality of the scalar everywhere locally trivial second group over $L$ follows from the ordinary global Brauer injection, since $\mu_3\subset L$; with restricted ramification use the class group enlargement from fano-interpolation. Apply the projection formula for corestriction. Include the primitives on the initial finite list of forms in the fields controlled by subsequent Chebotarev choices.

For a later pair $e_l$ the observable on $e_i,e_l$ can now use $P=H_i\cup e_l$. There is no first local term at a split place because the supports are disjoint. The old contributions cancel by integration by parts on the second variable using its fixed primitive. Thus the observable, up to sign, is the value of $H_i$ at the two new Frobenii paired against $v_l$.

One may shift these Frobenii on the fixed finite data by $[h,\tau_i]$ for any $h\in G_L$, where $\tau_i$ is the chosen inertia at one distinguished prime in the earlier pair. This keeps all the residual and raw readings in the prescription: every old scalar character on $G_L$ is additive, and all original data unramified at the earlier prime are unchanged. On $G_L$, $\partial H_i=\mathbb C\cup e_i$ with both arguments additive. Since $\mathbb C(\tau_i)=0$ this changes the indicated value by
$$
                    \pm\,\mathbb C(h)(v_i,v_l).                   \tag{5}
$$
The sign is immaterial and the factor two from the later pair is a unit. The values for any earlier $e_{i'}$ on a different pair are unchanged, since $e_{i'}(\tau_i)=0$. Use products of such shifts as needed. This is a calculation on the original distinguished slots; no division by a group order is involved.

The choice of pairs here uses the same unknown-self-entry device as fano-interpolation §§3–5. For clarity, use a finite ordered set of intended pairs. For each physical slot take many candidates with the specified higher readings on earlier selected data. The raw symbols to other candidates in the slot and to its twin can be chosen freely by powers of their inertias; those inertias are trivial on the **earlier** $H_i$ and the other prescribed earlier data. After selecting the paired diagonal with zero represented raw entries, take the needed primitives $H_i$ for that selected pair and proceed to the next slot. Order all inactive extra candidates outside the active support. Any finite auxiliary primes needed to kill a class group are included among the old places and kept out of the support. This permits any prescribed list of off-diagonal symbols (5). We use no control of the individual diagonal quadratic values or of any of the linear interactions with the original witnesses.

### 5b. Simultaneous choice by a quadratic sum

Fix a basis for the image of the allowed $\mathbb C$ on $G_L$, valued in bilinear forms on the direct sum. The inflated case was killed already. For every nonzero functional combination of these basis coordinates its $\mathbb C(h)$ is nonzero for some $h\in G_L$ and has some nonzero value on $v,v'$. Provide an arbitrary number $r$ of disjoint ordered dummy pairs of these types, with cross symbol (5) for matched pairs and all other off-diagonal symbols zero. Use separate supplies for each of the finitely many nonzero combinations. The matrix of the polar form of that combination on this dummy input space then has an $r$-by-$r$ nonsingular off-diagonal minor, irrespective of its unknown diagonal. In using the polar form, the two opposite orders of a cross term agree: the full form is alternating and the two degree-one arguments exchange sign, modulo exact terms. Equivalently expand the quadratic observable with the usual factor $1/2$. Thus each nontrivial scalar combination has rank at least $r$.

For the whole vector of initial marked data $a_0$ add $\sum s_i e_i$, $s_i\in\mathbf F_3$. The values of the observables on this vector are a fixed constant, plus unknown linear terms, plus the quadratic system just constructed. Every nontrivial Fourier coefficient of its distribution is bounded by $3^{-r/2}$, by the ordinary quadratic Gauss sum over $\mathbf F_3$ (or by squaring and summing on the radical). For $r$ sufficiently large relative to the fixed dimension of the target its distribution has strictly positive mass at zero. This supplies a choice of the $s_i$ killing all witness-only first pure observables, including all cross terms. The dummy sources do not affect the desired linear moments because their $D$ readings are zero. Likewise no mixed first observable of §4 is affected. This procedure does not require independence of *all* matrix components of every $\mathbb C(h)$, only one nonzero evaluation for each nonzero scalar combination.

## 6. Work outstanding

The detection step §§1–3 and the first pure compatibility checks §§4–5 are distinct from the joint lifting assertion. Still required are a proof of the initial two-layer simultaneous construction on $(\eta,a_1,\ldots,a_b)$ (including all the linear and quadratic conditions on the affine system), and the corresponding joint tower with the indicated cutoffs. Also note that a frozen witness of length $j-1$ itself supplies a residual class with a long lift. A stopping argument must use a **strictly larger** depth, and ensure that any subsequent survivors have the required starting two-layer comparison. This note makes no assertion that all of these steps have been achieved.

