# C08 • A mixed comparison for actual branch lifts with fixed γ

This is a conditional refinement of `result.md` and `branch.md`. It addresses a specific defect in using `reverselower:obstruction` when the opposite branch Selmer group is larger than its Kummer subgroup. It does **not** address moving lower tests ramified on the third output $G$. Throughout use $h=0$ and the same signs and orientations as `paper/reversebridge.tex`.

## Hypotheses and scope

Use the two independent norm inputs $H(d'),P(v)$ of `result.md`, $E=L_wL_\gamma$, $c=H/P$, $T=GHP/u$, $G=\operatorname{Im}(C(vd')^3)$. Assume the full Frobenius version of Corollary `normprimes:product`. Use the four split simple terminal primes of `branch.md`, with fixed evaluations on the ordinary and sign spaces unramified outside an old set $S$ including the $\gamma$ prime. The sign evaluations on $\Delta$ are invertible; take the generators of $\Delta$ supported at private split primes, with $w=\gamma=u=U=0$, $T=c$ ramified there. In particular the two copies of $\Delta$ lie in the old opposite branch spaces, and the first in the opposite omitted-axis spaces.

We use the following hypotheses after imposing any fixed rays above $E$ and ordinary abelian conditions over $k$ needed for the first comparison in `result.md`.

1. The functional on the fixed tests $\mathcal D_S$ vanishes. The same old local profiles and the four terminal evaluations will be retained throughout. Impose the lower equality $p+b_0+k_*=-wc$ at $S$ only, and the branch Kummer condition elsewhere. The resulting dual tests are exactly $\mathcal D_S$. Indeed at $S$ the allowed changes use the intersection in `reverselower:obstruction`, elsewhere the full opposite branch group. Both copies of each $\delta\in\Delta$ are allowed off the four terminal primes. Reciprocity and the invertible evaluations therefore force both test coordinates unramified at the four primes. At each such prime both coordinates must then vanish. At $G$ the branch is unramified and imposes no condition on either unramified coordinate. This proves the assertion about the tests. Poitou–Tate consequently gives one globally defined $[3]$-Selmer lift of $z$ on $B^\chi$, with the local paired lower equality at $S$.
2. For the resulting searches $z$ is actually Kummer on $B$, and $\mathrm{Sha}(B^\chi)[D^\chi]$ is nondegenerate under the full Cassels–Tate pairing. Its elements are represented by the pure first sign classes $(a,0)$ in a fixed space $\mathcal X$ unramified off $S$ and vanishing at all four terminal primes. This follows, **conditional on the preterminal hypotheses there and finite 3-primary Sha**, from the four-prime criterion of `branch.md`. Indeed $X_1$ before the terminal primes has evaluation rank four by $\Delta$, and its scalar orthogonal $T_-$ has rank three by $P_0$. Thus its final group is the old kernel $\mathcal X$ plus the new $c$, the latter a torsion boundary. $\mathcal X$ is fixed whenever all the old sign evaluations are fixed. We only need the two explicitly stated conclusions of this hypothesis.

**Conditional conclusion.** Some finite choice of the two inputs has a branch lift coming from an actual rational point, retaining the lower equality locally at all old places and all four terminal primes. This includes any number of opposite pure classes. It gives neither actual points on the omitted axis nor the equality at all $G$ primes. The only third-order comparison needed below is mixed in the two inputs. No distribution for a single cubic spin is used.

## The third coordinate

Use $D$ for the triple difference. Over $K$ let $Q_*=\widetilde Q$ be rational, $\nu V=R$, $3V=R_0$, $gV-V=U_gQ_*+\xi_g R_0$. Also let $3V_1=Q_*$. Take the lifts of $L_1,L_2$ in `reversebridge:second` under the next difference to be
$$
             M_1=(-V_1-i^2Q_*)_i,\qquad M_2=(-i V)_i
$$
using $i=0,1,-1$. The first triple sums to zero and the second has the required difference modulo $\Delta R_0$. Then $3M_j=-e_j$. Under Galois action the $e_2$ correction in $M_1,L_1$ is zero, in $L_2$ it is $c$, and in $M_2$ it is $-\xi-c^2$, by the integer carry in `reverseweak`. The $L_1,L_2$ corrections in $M_2$ are $U,c$, and the $L_1$ correction in $M_1$ is $c$. Thus for a global $[3]$-Selmer lift with coordinates $(-w,-\gamma;p,q)$, $dq=c\cup\gamma$, the new bottom $e_2$ cochain $b$ in a lift through $D$ satisfies
$$
          db=-\operatorname{carry}(\gamma)-\xi\cup\gamma
                         -c^2\cup\gamma-c\cup q.                    \tag{1}
$$
The carry is for integer representatives $0,1,-1$ and pointwise powers are used. In fact write the lift with first terms $-\widehat w M_1-\widehat\gamma M_2+pL_1+qL_2$. The first carry on the second generator contributes $+\operatorname{carry}(\gamma)e_2$ to its differential, giving the indicated sign. The fixed terms of (1) will cancel.

The local actual lifts give local solutions $b_v$, and a global cochain solution exists by local triviality, Brauer injectivity over $K$ and restriction/corestriction. Up to a fixed unit the extra pairing against $(a,0)$ is
$$
                J(a)=\sum_{v\text{ of }K}\operatorname{inv}_v
                           (a\cup(b-b_v)).                         \tag{2}
$$
This is the same cochain formula as `reverselower:obstruction`, on the sequence $0\to B[D]\to B[D^3]\xrightarrow{D} B^\chi[3]\to0$ instead. The dual kernel pairs the two directions crosswise. Here $D^3$ denotes the three successive alternating differences. Restriction multiplies the value by two. Equivalently (2) pairs the Weil–Châtelet image of the $[3]$-lift with the image of $(a,0)$ under the Cassels–Tate pairing of $B^\chi$. Since the image maps to zero under $D^\chi$ by the Kummer hypothesis on $z$, vanishing on $\mathcal X$ proves it zero by hypothesis 2. This is exactly what is needed for an actual branch lift.

## A grid with additive first two coordinates

Take one baseline $H_0,P_0$ as above (the subscript denotes input choices here). We will choose finitely many $H_i$ with disjoint new primes and a single further $P_1$. Write
$$
          t_i=[H_i/H_0],\qquad s=[P_0/P_1],\qquad
          c_{ij}=c_{00}+t_i+j s\quad (j=0,1).
$$
The same formulas apply to the representative ratios when cube roots are chosen multiplicatively. All local inputs at $S$ are taken arbitrarily close to those of the baseline. Require each $H_i$ input close to the original at both $P_0$ primes, and the $P_1$ input close to the original at all $H_i$ primes. Avoid additional intersections, including primes of norms of the other input, by unit choices as in `result.md`. These conditions are made in the order baseline, all rows, then last column.

For a row $i>0$ take
$$
       W=EK(\sqrt[3]{a}:a\in\mathcal X).
$$
The $H_0$ primes split in $W$. Using the same lifted Frobenius over $L_{w-\gamma}$ as at the baseline for each of the two $H_i$ primes in a sufficiently deep invariant ray field of $W$ gives $\alpha_i\in W^\times$ with
$$
       N_{W/k}\alpha_i=(H_i/H_0)^e,\qquad e\equiv1\pmod3 .
$$
It is near one at $S$ and both $P_0$ primes, with divisor elsewhere on the matched lifts of the two pairs of primes. The compatibility over the input field holds because the baseline itself satisfies it. Include also a $k$-ray with modulus supported at the old and $P_0$ places. The identical ray condition gives a generator for each individual matched quotient of prime ideals of $k$, near one at those places. The norm-unit adjustment of `result.md` works with $[W:k]=2\cdot3^m$ by taking $n$ large enough for the $3^{n-m}$-th power to kill the old local 3-power roots, and by raising the generator and desired power to the fourth power if needed to clear the factor two. The resulting correction is a power of a base-field unit and the exponent remains one modulo three. Choose all needed unit-detecting places away from the changing supports. All fields at this stage are fixed before any row is chosen.

Use the relative norm primitive for $t_i\cup w$ and $t_i\cup\gamma$ as in `result.md`, taking both norms from $W$. Denote the second one by $\pi_i^0$. Make analogous primitives from $E$ for the column $s$ using the ratio $P_0/P_1$, with second one $\rho^0$. The column uses the unchanged lifts in a ray field of $E$ with modulus including all $H_i$ supports. Only a commutator invisible on this ray field will later be prescribed. At $S$ the two entries change by $j_t(w,\gamma)$ and $j_s(w,\gamma)$ respectively, where $j_t,j_s$ are the root offsets. The row change vanishes at the $P_0$ primes since $w=\gamma=0$ there. The column change similarly vanishes at all $H_i$ primes.

Here and below lifts and changes can be taken on $k$: the relative norms to $L_w,L_\gamma$ are over $k$, and the weighted-root formula has the sign action when extended from $K$ (exponents are acted on by $\chi$). It also suffices to check local conditions and compute (2) over $K$ for these global changes by restriction/corestriction.

Correct each row primitive by global sign characters, separately for its two entries. At each now inactive $H_0$ prime cancel the valuation of the total second coordinate being considered by a multiple of the generator of the matched quotient over $k$. This is zero in local classes at $S$ and at $P_0$. At the active $H_i$ primes put the new entries on the line of $c_{i0}$ by adding a combination of $\Delta$, with evaluation zero at both $P_0$ primes. This is possible by the invertible four-column evaluations. It is allowed at the old private primes since the local top is zero and both entries on the line of $c$ are allowed, with the first also on the omitted-axis line. In particular the corrected second change has the form
$$
        \pi_i=\pi_i^0+\delta_i',\qquad d\pi_i=t_i\cup\gamma .
$$
All changes are sign cochains. For the column correct in exactly the same way by matched $P_1,P_0$ quotient generators, near one at all $H_i$, and by $\Delta$ with evaluation zero on the two $H$ columns. Write $\rho$ for the corrected second change. The column vanishes at every $H_i$ prime by the identical evaluations. In choosing the $P_1$ primes require the row changes and $t_i$ zero there as at $P_0$; the Frobenius argument below preserves this.

It follows that the **sum** of the chosen row and column changes to $p,q$ gives a global branch $[3]$-Selmer lift at every cell. The differential is linear in $c$ for these two entries. At a terminal prime only the change in its own direction is visible, so the preceding checks apply literally. At all other good places the changes are unramified. The lower match at $S$ is unchanged by `result.md`, with the additional private corrections in the common allowed lines. At a terminal prime with $w=\gamma=u=U=0$, any choice of the now admissible first lower entry is on the line of $c=\pm T$. Local matching there follows by the opposite torsion comparison in `reverseconic`, since offsets of the paired first divisions also change the lower sum only by this line.

## The mixed cochain and its Frobenius readings

Fix a basis element $a\in\mathcal X$ and a nonbaseline row. Suppress its index, writing $t,\pi$. Choose global ordinary cochains
$$
                   dR=a\cup t,\qquad dU=a\cup\pi+R\cup\gamma.      \tag{3}
$$
The letters $R,U$ in this calculation denote cochains, not the cubic or the fixed frame parameter. Here is a construction with the local normalizations needed below. Take the norm of $\alpha_i$ from $W$ to $L_\gamma k(\sqrt[3]a)$, a degree-nine field over $k$. Its nine embeddings have indices $(m,n)\in\mathbf F_3^2$ acted on by
$$
                (m,n)\longmapsto(m+\gamma_g,\chi_g n+a_g).
$$
Use the Kummer exponent cocycle $A_{mn}$ on this permutation module with the sign twist, choosing roots so that their product is the prescribed $e$-th power of the root of $H_i/H_0$. Within each $m$ their product is the chosen root on $L_\gamma$, which is compatible by transitivity of norms. Define
$$
 t=\sum A_{mn},\quad \Pi=\sum m A_{mn},\quad
 R=-\sum n A_{mn},\quad V=-\sum mn A_{mn},\quad
 \pi^0=\Pi-\gamma t,\quad U^0=V-R\gamma.
$$
Then $d\Pi=-\gamma\cup t$, $dR=a\cup t$, and
$$
       dV=a\cup\Pi-\gamma\cup R+(a\gamma)\cup t .
$$
For the last identity, shift the weighting $-mn$ by the affine index action and multiply by $\chi_g$. The constant term of the shifted weight is $-\chi_g a_g\gamma_g$, and enters the differential with the opposite sign. Thus the final summand has a **plus** sign (compare the minus printed in §3 of `notes/reverse-scalar-spin.md`). Since
$$
 d(R\gamma)=-R\cup\gamma-\gamma\cup R+
                 (a\gamma)\cup t+a\cup(t\gamma),
$$
one gets $dU^0=a\cup\pi^0+R\cup\gamma$. This constructs ordinary cochains on $k$, so both places over a split prime contribute equally to the final mixed comparison.

For the added character $\delta_i'$ the class $a\cup\delta_i'$ is locally zero. At the matched quotient supports $a=0$, at old sites only the private corrections need attention, and there $a$ and those corrections lie on the same ramified line. Elsewhere the cup is unramified. Restriction to $K$, Brauer injectivity, and corestriction give a global primitive, to be added to $U^0$ to make $U$. It can be taken unramified at the two $P_0$ primes by adjustment by a global ordinary character with any necessary inertia there, allowing an extra prime of ramification as in `reverseupper`. At any such extra primes impose near-identical column data. The other entries in (3) are already unramified at $P_0$, with $t=\pi=R=0$ by the near-one norm prescriptions and $a=\gamma=0$. At old places after restriction to $K$ one has $R=-j_t a$ by the root offsets and the weighted sum, since all individual components are near one.

Let $B=b_{i1}-b_{i0}-b_{01}+b_{00}$, with the same letters subscripted by $v$ for local choices. By (1),
$$
        dB=(ts)\cup\gamma-t\cup\rho-s\cup\pi .
$$
The following is a global 2-cocycle, with the juxtaposed products pointwise:
$$
       a\cup B-R\cup\rho-a\cup(s\pi)+U\cup s-R\cup(s\gamma).     \tag{4}
$$
Indeed $d(s\pi)=-s\cup\pi-\pi\cup s+(st)\cup\gamma+t\cup(s\gamma)$, and substitution of (3) cancels the terms. Existence of the four global $b$ cochains follows from the four actual local $[3]$-Selmer conditions. There is no assumption of separate solubility for individual quadratic terms.

At the old places other than the private corrections, reindexing by $i\mapsto i+j$ sends $M_2$ to $M_2-j L_2-j^2e_2$ modulo $\Delta R_0$, sends $L_2$ to $L_2-j e_2$, and contributes nothing to $e_2$ from $M_1,L_1$. Thus $b_v$ changes by $-j q_v+j^2\gamma$. Its mixed change is $B_v=-j_t j_s\gamma$. With $s=0$, $R=-j_t a$, $\rho=j_s\gamma$, the old local version of (4) using $B_v$ has zero invariant. At a private correction site $w=\gamma=0$ and all top entries vanish, so choose the local third lifts additively for the two changes, giving $B_v=0$. The term $R\cup\rho$ has zero invariant because the correction is on the same line as $a$. At the $H$ supports $a=0$, $s=\rho=0$. At the $P$ supports $a=t=\gamma=R=\pi=0$. Remaining good terms have zero invariant by unramifiedness, including every $G$ site since this calculation involves only the branch. At the extra ramification of the added primitive for $U$, $s=0$. Therefore reciprocity on (4), compared with (2), gives up to a fixed unit
$$
       J_{i1}(a)-J_{i0}(a)-J_{01}(a)+J_{00}(a)
               =\pm\sum_{q\mid P_0P_1\ {\rm fresh}}
                      v_q(s)\, U_{i,a}(\operatorname{Frob}_q).       \tag{5}
$$
The sign is immaterial for the independent prescriptions. The cochain $U_{i,a}$ is an unramified character at these primes. In the displayed valuation $s$ is represented by $P_0/P_1$.

## Simultaneous prescriptions

After all rows and their corrections have been fixed, include in a common finite Galois extension all entries of (3), the first row primitives and the ray data on $E$ needed for the column. Include also the ordinary and sign evaluations to be retained and the ray over $k$ for the individual matched quotient generators. For each $P_1$ prime start with the Frobenius class of the corresponding $P_0$ lift. This makes every product requirement over $L_{w+\gamma}$ valid by the baseline. The $P_0$ primes are unramified in these fields by construction, and no modulus here includes those two primes. The extended system of cochains has finite image and is realized on a common finite extension by continuity. Ordinary and sign evaluations fixed at the outset need only be those from $S$.

Take elements $g,h\in G_{EK}$ with respective independent readings on the list $(a_1,\dots,a_m,t_1,\dots,t_N)$, selecting $a_l$ alone for $g$ and $t_i$ alone for $h$. Here $a_l$ are the basis of $\mathcal X$. These readings are possible since the $t_i$ have private ramification at $H_i$, and the sign characters are independent of the two ordinary characters over $K$. Choose $\sigma$ over $K L_{w+\gamma}$ with $\gamma(\sigma)=1,\ w(\sigma)=-1$ and all sign readings zero. The commutator $[g,h]$ is invisible on every ray over $E$. It has $R_{i,a_l}$ reading $\pm1$ and all other such readings zero, by the determinant of $a,t$ in (3). Its $\pi$ readings are zero, since $\gamma(g)=\gamma(h)=0$. Thus
$$
                           [[g,h],\sigma]
$$
alters $U_{i,a_l}$ by a unit and no other $U$ in (5): on the subgroup generated by $[g,h],\sigma$ the $a\cup\pi$ term vanishes and the determinant of $R,\gamma$ is exactly the desired single entry. All first and second readings, all $E$ rays, all required sign values and ordinary values remain unchanged. The element is a commutator **over the input field** $L_{w+\gamma}$, as both arguments fix that field. Multiplying the choice at one $P_1$ prime by its powers is therefore permitted by the full product condition. The resulting readings do not depend on lift conjugacy at primes with $a=t=\gamma=R=\pi=0$, since the differential (3) gives no correction to $U$ on conjugating such an element. The column can now be selected by `normprimes:product`.

Use $3^{\dim\mathcal X}$ rows including the baseline. Their initial values $J_{i0}$ need not be equidistributed or even known effectively. Having fixed them, prescribe (5) so that the differences $J_{i1}-J_{01}$ run through the entire dual of $\mathcal X$, assigning zero to the baseline difference. One row then satisfies $J_{i1}=0$ regardless of the unknown column value. This proves the conditional conclusion.

## Limitation and tests

The main unproved hypotheses are the full branch criterion in `branch.md`, notably absence of a forced pure $(\gamma,0)$, and simultaneous control of the third output $G$ for the scalar Selmer groups and the unrestricted lower equation. The argument here isolates the opposite-branch correction at fixed places. It does not solve those hypotheses.

The local shifts in (1), the weighted-sum signs in (3), the formal closedness of (4) and the single-entry commutator in (5) are directly checkable in the truncated finite cochain groups. See `spin_checks.py` for finite tests; these do not certify the analytic input or any of the global Selmer hypotheses.
