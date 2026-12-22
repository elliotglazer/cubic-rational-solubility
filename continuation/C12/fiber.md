# C12. Exact elliptic quotient and the smaller residual modules

Continue [original.md](original.md) §3 with the same hypotheses. There is a stronger choice of the second original Selmer lift than is needed for that note. Its elliptic quotient can be prescribed, including the local lifting **inside the same fibre**. This matters if one wants to continue the argument on an affine translate of the mixed lattice.

## 1. Removing all pure-$e$ tests

Replace the scalar space $H_\cap$ throughout original.md §3 by
$$
          H_e^+=\{x\in H^1(K,\mathbf F_3)^+:\ xe\in S_W\}.
$$
The proof of (112) and its following intersection calculation uses only the pure mixed local condition on $xe$. At a good scalar-ramified probe $x$ from the fixed elementary data is unramified, hence zero by the mixed inertia graph. The chosen probes span the fixed evaluation quotient. Thus $H_e^+\cap\mathcal A(C)=0$, including after the preliminary disjoint base extensions splitting the probes. Take $V$ in §3.3 to be unramified away from $S$ with just the **mixed** old condition at $S$. The same fixed representatives of the six boundary polynomials are used. The Chebotarev choice and inert interpolation in §§3.3–3.4 then give
$$
                      {\rm cor}_{K'/K_*}x=0
                                 \qquad(x\in H_e^+(K')).            \tag{131}
$$
Indeed (115) and the corestriction calculation both use only this condition. Consequently for the global mixed third cocycle with possible local errors and actual local corrections $y_{w'}$ of §3.5 we have
$$
       \sum_{w'}{\rm inv}_{w'}\, \beta(y_{w'}\cup x_{w'}e)=0
                                        \qquad(x\in H_e^+(K')).
$$
Use signed averages of the tuple and the corrections if needed. The signed sum remains zero since both the original calculation and its conjugate are zero. The scalar correction $e\cdot y_{w'}$ has negative sign, since $e$ does and the coefficient layer $\lambda^2$ has positive sign. The sum on negative scalar characters is therefore automatically zero.

Scalar Poitou–Tate now gives one global $d$ with
$$
                d_{w'}\equiv e\cdot y_{w'}
                          \pmod{e\cdot\mathcal K_{w'}(W)} ,
$$
where $\mathcal K_{w'}(W)$ is the mixed first local Kummer space. These are the usual unramified prescriptions outside a finite set. Their dual condition is precisely $xe\in\mathcal K_{w'}(W)$ by local self-duality and the unit norm of $e$. Thus the preceding sum gives all the required dual tests, and we can average $d$ negatively. Add $\lambda^2 d e$ to the global mixed third cocycle, and adjust the actual local mixed third lifts by bottom local first Kummers. The new differences from local actual lifts are then
$$
                    \lambda^2 y'_{w'},\qquad
                        y'_{w'}\in H^1(K'_{w'},\langle r,t\rangle).
                                                                    \tag{132}
$$
In particular the two actual elliptic lifts are **unchanged even locally**. This is stronger than the scalar correction in [transfer.md](transfer.md) §7. It does not say the mixed third lift itself is Selmer.

## 2. Relative second lift

Apply $g$ to the global tuple of the two actual length-three elliptic Kummers and the mixed cocycle of (132). The combined upper lies in $Q^\perp$, so the result lies in the original length-two subgroup and reduces to $\eta$. All the local differences in (132) are killed by $g$ on the bottom because $Q\cdot r=Q\cdot t=0$. Hence the original length-two Kummer at each place comes from an actual local point $P_{J,w'}$ satisfying
$$
                    \lambda P_{J,w'}=g(P_+,P_-,P_{W,w'}).
$$
The two elliptic arguments are the same fixed global points $P_+,P_-$. More precisely, if $R$ is the tuple of chosen local $\lambda^3$-divisions, the point is $P_{J,w'}=\lambda^2 g(R)$, rational because its coboundary vanishes. Here and below prime-to-three denominators in a map are read in the completed local point groups. The geometric subgroup statement follows equally from the lattice model.

For the precise meaning on lattices, let $T_W$ be the mixed lattice on the neighbour and $T_E$ the sum of its elliptic lattices. Then
$$
 \begin{split}
          T_B&=T\cap(T_W\otimes\operatorname{Frac}\mathcal O)
              =\{w\in T_W:\bar w\perp e\},\\
          T_C&=\operatorname{pr}_E T
              =T_E+\mathcal O(e_++e_-)/\lambda .
 \end{split}                                                        \tag{133}
$$
For the first equality description, a mixed vector of $T$ has zero top modulo $T_0$ because $\lambda h\bmod\lambda T'=Q$ has nonzero elliptic components. It is therefore in $T_0$ and the condition is exactly $e$-orthogonality. Conversely every such vector is in $T_0$. Projection of $T_0$ onto $T_E$ is surjective by choosing the mixed $e$-component, and adding $h$ gives the second formula. Equivalently multiplying both elliptic coordinates by $\lambda$ gives the familiar sublattice of $\mathcal O^2$ of pairs congruent modulo $\lambda$.

In particular $T_B$ is saturated in $T$, giving the exact sequence of all quotient lattices $0\to T_{B,n}\to T_n\to T_{C,n}\to0$, where $n$ denotes reduction modulo $\lambda^n$. Write $j_E:E_+\times E_-\to C$ for the map of lattices $T_E\subset T_C$; the composite of $g$ with projection to $C$ on the elliptic pair is $\lambda j_E$. Fix $\alpha=j_E(P_+,P_-)$, with divisions obtained by applying $j_E$ to the chosen elliptic divisions. The global second cocycle just constructed projects exactly to this second quotient Kummer, with the same property for the local actual lifts through **all** further orders at the input. Indeed the chosen local second division $g(R)$ projects to $j_E$ of the chosen elliptic second division. The mixed component of $g$ projects to zero and the local changes in (132) have no elliptic part. This statement includes a compatible quotient identification, or a choice of cobounding cochains, which is useful when taking the kernel of (133). One must keep the division by $\lambda$ here: $\lambda\alpha$ has an evident global lift, whereas the existence of one for $\alpha$ itself is not assumed.


## 3. Residual duality and the inflated tests

Write $P=\langle r,t\rangle$ in the old middle, and $u(v)=\operatorname{pr}_P v$ for the orthogonal projection of a rotation displacement. In the conventions of [transfer.md](transfer.md) (117), the first modules of $B$ and its ordinary polarized dual, before the Tate sign, are
$$
    A=\langle z\rangle\oplus P,\qquad
    D=M/A^\perp=M/\langle z,y_0\rangle=\langle h\rangle\oplus P .
$$
Indeed the first image of $T_B$ contains $z$ by the mixed direction $\lambda e$, and the two other generators project to $r,t$. The pairing on $A\times D$ is induced by $\beta$. The only nontrivial rotation actions are
$$
        (R_v-1)m=(u(v)\cdot m)z\quad(m\in P\text{ in }A),
             \qquad(R_v-1)h=u(v)\quad\text{in }D.                   \tag{134}
$$
These give the following elementary consequences for the full rotation assumption.

* The kernel of global localization in degree one vanishes for either module in either sign. In fact an everywhere locally trivial class is inflated from the line field by Chebotarev. For $A$ a cocycle vanishing on all cyclic subgroups has zero $P$-part, and its remaining additive $z$-part kills $\ker u$. It is a coboundary by the nondegenerate pairing on $P$. For $D$ every cocycle on $V$ has zero $h$-part, because commutation would give $x(v)u(v')=x(v')u(v)$ for its top character $x$, impossible for nonzero $x$ since $u$ is onto. Thus the cocycle is an additive map $V\to P$ modulo scalar multiples of $u$. Vanishing on each cyclic subgroup forces this map to vanish on $\ker u$ and preserve each projected line, hence be such a scalar multiple. Restriction from $G$ to $V$ is injective on these first cohomology groups. The degree-two localization kernels therefore vanish by duality as well.
* The intertwiners $A\to D$ over $V$ are precisely arbitrary linear maps $P\to P$, killing $z$. Indeed for each $m\in P$ use a nonzero displacement orthogonal to $m$ in (134) to force the image of $m$ to have zero top. The image of $z$ then vanishes by another displacement. In particular the skew subspace before sign invariants has dimension one.
* For the dual first Selmer of $D$, the only possible inflated classes at the retained coordinate probes are the images of $\eta,\eta_3$ in (118) of [transfer.md](transfer.md). In fact the **dual variety itself** has injective Kummer inertia there: the good untwisted variety has acquired primitive scalar inertia, so all rational primary torsion is first-kernel torsion, and its first Kummer has inertia a unit times its vector. Thus an inflated, hence unramified, local Kummer must vanish. In the additive description $T:V\to P$ this forces $T$ on each coordinate axis to be proportional to $u$ on that axis. The first two axes project onto the $r$-line and the third onto the $t$-line. The three coefficients modulo the scalar multiple of $u$ are spanned by the two indicated classes. Both have positive sign here.

Here the correct dual system is that of $B^\vee$, with its own local first Kummers. For example the class $\gamma t$ representing $\eta_3$ up to a unit is Selmer there precisely when at each positive completion some $\gamma t+a_v e$ is a mixed first Kummer. To see this, $T_B\subset T_W$ has quotient the $e$-coordinate and the dual isogeny $W\to B^\vee$ has first-kernel line $e$. Its map of first modules kills $e$ and is the identity on $P$ in the displayed pairing. The image of $\gamma t$ in $H^1(B^\vee)$ vanishes exactly when its image in $H^1(W)$ comes from that line, by the cohomology sequence. The same criterion applies to any $P$-valued additive class.

By a relative length-$n$ Selmer lift we mean one with fixed projected quotient divisions on $\alpha$, such that its local Kummer representatives come from points with exactly that quotient and with the specified projected divisions. Work with cocycles modulo coboundaries in the kernel for this definition. When two local representatives have this property their difference is a Kummer on $B$, by subtracting the points and their divisions. Conversely any such Kummer can be added. After fixing a quotient to the next length, the local lifting difference is a bottom first Kummer of $B$ by the usual bottom exactness applied to this difference. Pointwise compatible prolongations exist locally by lifting one division and then adjusting it by a kernel point of multiplication so that the projected division agrees, using surjectivity of the lattice quotient at every level. Thus an everywhere relative Selmer input admits at least a global cohomology lift with fixed quotient and possible local errors, by the degree-two assertion above.

For the pairing of these errors with the dual Selmer, the image of $\eta$ is automatic when it occurs. Indeed for length $n$ lifted to $n+1$, that test occurs when $n$ is odd. Use the global lift in the original $J$, with the ordinary alternating Weil pairing through length $n+1$ even. Subtract the local self-pairings of the actual local lifts. The bottom-square terms vanish and the equal cross terms are twice the pairing against $\eta$, which on the errors in $A$ uses exactly its image in $D$. This gives the assertion by reciprocity. The test on $\eta_3$ is a separate condition if that class is Selmer.


## 4. Generic relative lift and transfer

One can use the same deformation lemmas as in [transfer.md](transfer.md) §§1–5 on this affine problem. Here are the changes needed for the exact quotient. Over the six-root parameter line take the fixed elliptic sections and their compatible divisions in $C$ with the given divisions at zero. On the first module the projection of $\eta$ equals this quotient Kummer **pointwise** with the compatible phase of [relative.md](relative.md) §1. Indeed in $T_C/\lambda T_C$ the sum $e_++e_-$ vanishes, so it is precisely the difference $x_+-x_-=b$ that is specified. Representatives at zero and over the line can be taken compatibly by the identity of degree-one ratios there.

At a boundary root with field containing $L$, the projected section is in the formal kernel after passing to the scalar cubic cover. In detail the reductions of the two elliptic sections are first-kernel torsion points with **equal** coefficients, by the equality of their first inertia labels and the common primitive scalar inertia. The homomorphism $j_E$ kills this diagonal first-kernel point by (133). Thus on the branch disk the projected point admits compatible divisions at every level by the unique formal inverse in residue characteristic zero. These descend since formal division commutes with the arithmetic and deck actions over the positive field. We may use these divisions as a trivialization of the quotient torsor at the branch, comparing to the fixed global divisions. With that trivialization a relative class on this disk is an ordinary $T_{B,n}$ torsor. In more explicit terms, take the cobounding cochain for the projected Kummer supplied by those local divisions, lift that element of $T_{C,n}$ to $T_n$, and subtract its coboundary from the given cocycle. This puts the cocycle in $T_{B,n}$. The choice of lift changes its class there only by an ordinary coboundary. The first cocycle on geometric inertia remains zero.

Hence the regularized boundary character at length $j$ has coefficients in $A\chi^{j-1}$ over the split line field, by precisely the same inertia subtraction as [C26/higher.md](../C26/higher.md) §2. Vanishing of that character means the relative class is zero with this trivialization, giving a relative local lift. The generic obstruction to simultaneous lifting through one more level and keeping the prescribed quotient has coefficients in $A\chi^j$. Indeed the module surjection is
$$
            T_{j+1}\longrightarrow T_j\times_{T_{C,j}}T_{C,j+1}
$$
with the indicated kernel, by (133). For fixed cocycle representatives the obstruction is the differential of any cochain lift on this fibre product. The same description holds for the corresponding finite étale torsors on the open line. Split the regularized characters as in [C26/higher.md](../C26/higher.md) §2. The obstruction now vanishes on the punctured branch disks and hence has zero residues. The projective bundle calculation of its §3 eliminates the constant component by §3 above and the relative Selmer input at zero, and eliminates the Chern component by parameter pullback of degree divisible by three. This works also at $j=1$ on first splitting the six roots over $L$. The relative first class on those disks is zero because the linear first action over $L$ is trivial and $\eta$ vanishes there. At the input any difference between a resulting second relative lift and §1 is a bottom class on $A\chi$; add it as a constant bottom class, as in [transfer.md](transfer.md) §1.

For $j\ge2$ the preparatory angular modifications now use the three coefficients of $A$ instead of five. Take the zero label and three basis labels over each root with all individual replacements. Their sums over the geometric roots vanish after choosing the block multiplicities divisible by three. The separated and subsequent splitting probes of [C26/clean.md](../C26/clean.md) and [C10/angular.md](../C10/angular.md) work verbatim in the affine fibre after the above quotient trivialization. In particular the compared inertia-fixed origins form a torsor under the three-dimensional bottom of the **kernel**, and the regularized characters before splitting have full image in that kernel. The argument comparing with a local lift at a probe can be performed inside the same prescribed fibre, using the local degree-two vanishing for the unramified lift at the smooth base input and the same geometric Chern calculation as in [C10/angular.md](../C10/angular.md) §5.

At a fresh transfer prime split in $L$ and close to a branch, the projected section still has the formal trivialization on the scalar cubic cover by good reduction and the zero reduction just proved. Take its unique formal $\lambda$-division $\alpha'$. There is an integral map $C\to J$ on the lattices given by $\lambda^2$ on the elliptic rational plane, since $\lambda T_C\subset T_E$ and $\lambda T_E\subset T$. Apply it to the formal point $\alpha'/\lambda$. This gives an actual formal origin over $\alpha$ with compatible formal divisions, by uniqueness and descent over the positive field. Thus the local Kummer comparison in the trivialized fibre is exactly the one for $B$. On the good unramified complement a local lift of $\alpha$ to $J$ exists because the fibre is a torsor under the good abelian scheme $B$, with a point on the finite residue field by Lang's theorem, lifting by smoothness. Choose unramified divisions matching the quotient by surjectivity on geometric torsion. Subtracting this local origin gives the ordinary good unramified comparison on $B$. Near the input one can lift the varying $\alpha$ continuously from the old local origins by smoothness in characteristic zero, and transport the projected divisions by étaleness.

Accordingly the paired transfer of [transfer.md](transfer.md) §§2–4 applies with newest kernel $A\chi^n$, dual $D\chi^{n+1}$. In (120) the derivative is $B_A$ on $A$. In the regularized angular tests it is the dual derivative $B_D$ on $D$, the adjoint of $B_A$ under their pairing. Both are the restriction and quotient of the original first derivative over $\Gamma_L$. The skew calculation only used the perfect pairing and the labelled probe, so gives (122) with the relative local corrections and the true first Selmer of $B^\vee$.

## 5. The apparent extra endomorphism disappears

Here is the reduction of (122) at all steps. The descent of [transfer.md](transfer.md) §5 through the higher preparatory and splitting probes is unchanged, now producing $B_D P_j-P_jB_A=0$ by the same two-label comparison in (125). At the first labelled family we have (126) with a map $P_2:A\to D$ intertwining the indicated signs, which by (134) kills $z$ and is just a map $P\to P$. Each test has weights $\ell_i\in D$ at the first labelled roots. Use a representative of the length-two lift on the original $M$. Over $L$ its bottom has constant term $Y_0$ and angular coefficients $p_i\in M$ in the normalization of [transfer.md](transfer.md) §5. The regularization $Y_0+r_{p,i}$ takes values in $A$ on the root field. In fact after the fixed quotient trivialization the regularization in $A$ maps to precisely that regularization in $M$, by functoriality and triviality of the first linear action over $L$. Include the common constant of the first angular modification in $Y_0$ as in (126).

Use the old displacement convention $h\mapsto h-v+\text{lower}$ of [result.md](result.md) §3 in the next computation. At each geometric chart root the $h$-coordinate of $p_i$ equals the common elliptic slope $a_i=\pm1$. Indeed the projection to $C$ of the bottom inertia of $x_2$ is determined by the prescribed actual elliptic divisions, and the common upper labels give the coefficient of $\lambda h=Q$ at that inertia. Explicitly, projecting a lattice representative of $x_2$ onto $T_E$ gives the elliptic Kummers modulo $\lambda^2 T_C$. Since $\lambda^2 T_C\subset\lambda T_E$, their first coordinates are fixed. On geometric inertia the representative is $\lambda p_i$, whose projection modulo $\lambda T_E$ has the same coefficient on each elliptic line, equal to the $h$-component of $p_i$.

In changing a label by a rotation fixing the underlying chart root, the affine law in [transfer.md](transfer.md) §5 gives
$$
      \operatorname{pr}_P(p_{\sigma i}-p_i)=
         -(\psi(\sigma)+a_i b(\sigma))r-a_i\gamma(\sigma)t .         \tag{135}
$$
The same formula gives the change also when the geometric root moves within its triple. On the stabilizer we have $\psi+a_i b=0$. Compare the two labels on the separated **initial** probe as in (127). The equality of the changed readings is
$$
                    \ell_{\sigma i}-\ell_i=
                        P_2\operatorname{pr}_P(p_{\sigma i}-p_i).
$$
To see this use a tested root elsewhere in the same cluster, so that the change on the right is exactly the changed inertia coefficient in $d_{2}$ times the nonzero cluster order. In particular there is no need to apply $P_2$ to a non-kernel class. First vary the first or second coordinate axis in the stabilizer with $\gamma=0$. By (134) this forces the top of $\ell_i$ to vanish. Next vary $\gamma$, forcing $P_2t=0$. It follows that the weights are $P$-valued and constant on each of the two triples.

It remains to consider $P_2r$. For this calculation write the triples in the coordinate $w/\bar w$ of [transfer.md](transfer.md) §6 as
$$
                 \zeta^j\beta_1,\qquad\zeta^j\beta_2
                     \quad(j\in\mathbf F_3).
$$
Use the common bracket orientation of [C25/angular.md](../C25/angular.md) §3. The shifts of the two indices are exactly $\psi+b,\psi-b$. In this orientation the slopes are respectively $+1,-1$, because $x_\pm=[Y_\pm]$, $\tau+\psi=-[AT]$ and $\tau-\psi=-[\bar A T]$. Thus (135) makes the $r$-coefficient of each triple of $p_i$ an affine function of $j$ of slope **minus one on both triples**. Changing the common convention scales these two slopes by the same unit. Since $P_2t=0$, the part of $P_2\operatorname{pr}_P p_i$ relevant to the tests already descends to the six chart roots. When descending the remainder of (126), use the $P$-component of the original derivative applied to $p_i$. Its contribution from $h$ is fixed on each triple, its contribution from $y_0$ is zero since the elliptics are orthogonal to the mixed directions, and the $z$-contribution is zero. The $P$-contribution factors as $B_D P_2\operatorname{pr}_P p_i$ by the commutation already proved. Consequently the whole projected expression descends to $L$, by the absence of additive subextensions in the initial labelled blocks.

At the $H$-probe of [transfer.md](transfer.md) §6 the matching of the two triples is $j\mapsto j+j_0$ for a fixed $j_0$. The derivative on inertia is scalar. Comparing the regularized readings of (126) at two different matched pairs, the weight contributions are identical since they are constant on the two triples. The constant terms in $Y_0$ cancel. The projected $p$-contribution changes by $-2d(j-j')P_2r$, up to one common unit. Here $d$ is the order of the close pair and the calculation uses the sum of the matched coefficients exactly as in [transfer.md](transfer.md) §6. Since three is odd and $3\nmid d$, we conclude
$$
                                  P_2=0.                              \tag{136}
$$
This step used the exact elliptic quotient to fix the two $h$-coefficients and the equality of the two index shifts in (135) with the respective angular characters. For a general lift of the **original** class without this prescribed quotient, its $h$-coefficients on the two triples need not be those slopes.


## 6. A fixed list of relative tests

Use $D_W=\tau I+B_W$ for the mixed derivative of [gluing.md](gluing.md), and put $H_0=\operatorname{pr}_P B_W|_P$. On $P$ over $\Gamma_L$ the dual derivative is $\tau I+H_0$. Indeed the dual map from the mixed lattice maps $r,t$ into $D$ on the same coordinates, killing the $e$-coordinate, and sends their torsion derivatives to those on $D$.

With (136), the two constant weights $\ell_F,\ell_G$ on the triples give regularizations
$$
 \begin{split}
       r_F&=-(\tau I+H_0)\ell_F+(\tau-c)(\ell_G-\ell_F),\\
       r_G&=-(\tau I+H_0)\ell_G+(\tau+c)(\ell_F-\ell_G)
 \end{split}                                                        \tag{137}
$$
on $\Gamma_L$, at the current base input. To verify the angular factors, on the six-root line use the multiplier $w$ of the inputs. At a zero of $\operatorname{Im}(U w^3)$ the normalized second polynomial has value $H/(\bar U G)$ modulo cubes, since $Uw^3$ is real there and $\operatorname{Im}(V/U)=H/N(U)$. At a zero of the second output the normalized first polynomial has value $-H/(\bar V F)$. These expressions use the current base inputs, with the multiplier based at one. A fractional linear change of the multiplier modifies each cubic normalization by a cube. Over $L$ the two classes of $A,\bar A$ in (3) agree, as do those of the chart constants $B_{\rm par},\bar B_{\rm par}$. In the orientation of [C25/angular.md](../C25/angular.md) §3, $\tau=-[A]-[FGH]$ and $c=[B_{\rm par}]-[F]+[G]$ there. The angular scalar digit is the **negative** bracket, as seen from $\tau$. The two values just computed therefore have digits $\tau-c,\tau+c$. This proves (137).

Consequently equality of the two regularizations means
$$
      H_0|_{\Gamma_L} w=0,\qquad
      \nu=(\tau I+H_0)(\ell_F+\ell_G)+c w,\qquad w=\ell_F-\ell_G .   \tag{138}
$$
The first summand of $\nu$ is the restriction of a dual torsion Kummer. The signs require $s w=(-1)^n w$. For such a $w$, write
$$
       B_W w=b A_w+\psi H_w+\gamma C_w,\qquad
              Y_w=\operatorname{pr}_P(cw-\psi A_w-bH_w) .           \tag{139}
$$
These constant vectors exist since $B_W w$ vanishes on $\Gamma_L$: its $e$-coordinate is fixed by $b,\gamma$ by symmetry of the derivative and (11). In the full rotation case the three coefficients are unique. On the positive field $Y_w$ defines a dual first cocycle with values in the invariant $P$. Its restriction is $cw$, with the desired sign. It is the image of the mixed test in [C25/commutator.md](../C25/commutator.md) (59).

At each retained coordinate probe, $Y_w$ is a first local Kummer on $D$. Indeed on the first two axes $c=a\tau,\ b=-a\psi,\ \gamma=0,\ a=\pm1$, so the whole mixed expression in (139) is the torsion Kummer $aD_W w$. On the third axis $c=b=\psi=0$. Thus, for a Selmer candidate $Z'$ in (122), subtract the torsion class of (138) and then $Y_w$. What remains is inflated and satisfies the coordinate-probe conditions. By §3 it is a linear combination of the images of $\eta,\eta_3$. We are not assuming that $Y_w$ by itself is Selmer at every other place.

In particular for the sign pattern $(\epsilon,\delta)=(+,-)$, a sufficient condition at **each** step $n\to n+1$ is that the relative lifting functional vanish on the following spaces intersected with the actual dual first Selmer:
$$
 \begin{array}{c|l}
   n\ {\rm even}&
             \langle Y_r\rangle\\
   n\ {\rm odd}&
             \langle \eta_3|_D,\ Y_t\rangle .
 \end{array}                                                       \tag{140}
$$
Omit $Y_w$ whenever the common-kernel condition of (138) fails for that vector. The image of $\eta$ is already Selmer with automatic zero pairing. The vanishing on actual dual torsion Kummers follows from the calculation of §7 below. It does not require a global point of $J$ lifting $\alpha$.

The preliminary assumptions and quantifier order are those of [transfer.md](transfer.md). Equation (140) gives a sufficient list of arithmetic tests for the **relative** transfer, with both specified elliptic arguments retained at every local lift. The list does not grow with the number of primes or the height. Its values may change with the twist. In particular this reduction does not prove that the listed pairings vanish.


## 7. A genuine third Selmer on the mixed subvariety of $J$

This statement uses only §§1–2 and the initial construction of [original.md](original.md), without the higher transfer assumptions. Use the isogenies
$$
               q:B\longrightarrow W,\qquad j_W:W\longrightarrow B
$$
given by the inclusion $T_B\subset T_W$ and multiplication by $\lambda:T_W\to T_B$ respectively. Both composites are $\lambda$. The first map of $j_W$ kills precisely the plane $P=\langle r,t\rangle$ and sends $e$ to $z$ up to the fixed unit. Let $N_3^\circ$ be the corrected mixed third cocycle of (132). Then
$$
       \boxed{\quad b_3=j_W N_3^\circ\in\operatorname{Sel}_{\lambda^3}(B),
          \qquad q b_3=N_2,\qquad
          [\eta]=\iota_* \lambda[b_3]\ \text{in }H^1(K',J).\quad}     \tag{141}
$$
The equality with $N_2$ uses the ordinary subgroup inclusion of the second kernel into the third, and $\iota:B\to J$ is the mixed inclusion. Indeed every bottom local error in (132) is killed by $j_W$. Thus $b_3$ is a genuine Selmer, and its image under $q$ is $\lambda N_3^\circ$, giving the second quotient. The image of the actual elliptic classes is zero in abelian variety cohomology. Applying $\lambda$ to the resulting original second class gives the last equality.

Here is also the interpretation for the relative torsion tests in §6. Choose compatible elliptic divisions $D_{E,j}$ of the fixed pair and put
$$
         Q_j=g(D_{E,j+1},0),\qquad
         \operatorname{pr}_C Q_j=j_E(D_{E,j}),\qquad
         \lambda Q_{j+1}=Q_j .
$$
In particular $\lambda Q_0$ is rational. For an original relative length-$j$ cocycle $x_j$ with the prescribed projected divisions, set
$$
                                b_{j+1}=x_j-\partial Q_j .
$$
This cocycle lies in $B[\lambda^{j+1}]$: the projection cancels and both terms are killed by that power. If $x_j$ is relatively Selmer, then $b_{j+1}$ is Selmer, since subtracting $Q_j$ from a local division of $x_j$ leaves a point of $B$ whose $\lambda^{j+1}$-multiple is rational. These identities apply in particular to the global defective lift through one further level and to its compatible local lifts. Their bottom errors are unchanged and the reduction relation is $\lambda b_{j+2}=b_{j+1}$. The pairing of those errors with the dual Selmer is therefore the ordinary lifting pairing for $B$ with $B^\vee$, so vanishes on actual global dual classes, in particular the torsion Kummers used in (138). This explains why the absence of any assumed global lift of $\alpha$ causes no extra torsion cost.

## 8. A rank-one stopping test on $B$

Use the joined first Selmer $S_B$ over the positive field, the torsion Kummers $U_B$, and let $R_B$ be the image of the second Selmer in $S_B$. Equivalently it is the left radical of the primary pairing with the first Selmer of $B^\vee$. We do **not** assume $B$ principally polarized. Under finite mixed three-primary Sha, one sufficient condition on this very twist is
$$
           \dim(S_W/U_W)\ \text{odd},\qquad
                        \dim(R_B/U_B)\le1 .                           \tag{142}
$$
Indeed the odd parity on $W$ gives odd free Eisenstein rank over the positive field by the signed square-order argument of [gluing.md](gluing.md) §3, using finiteness on $W$. Thus the isogenous $B$ has free rank at least one. The actual first Kummers modulo torsion of $B$ are contained in $R_B/U_B$ and have that rank. Under (142) every first class lifting one further level on $B$ is therefore actual. The first image of $b_3$ is actual. Subtract a global actual third lift of this first image. The difference comes from a second Selmer of $B$ by the subgroup exactness argument in [tower.md](tower.md) §1, valid here also with nonconstant first module: use a lifted coboundary to arrange equality on the first cocycles. That second class again has actual first reduction. Thus $\lambda[b_3]=0$ in the cohomology of $B$. Apply (141) to obtain the required Kummer conclusion for $\eta$. Equivalently one can use $R_B/U_B$ of dimension at most a known free-rank lower bound, without the first clause. No finiteness for either elliptic factor is needed in this argument.

The parity in (142) can be retained from [C25/result.md](../C25/result.md) under the following finite-place choices. Use the odd specialization there. At each later marked-curve field extension keep all old finite places and real places split with odd total degree as in [fixed.md](fixed.md) §2. At later polynomial extensions the old finite places are repeated an odd number of times. The new scalar ramification before the inert step is split in the cyclotomic field by the correction and splitting prescriptions of [C25/direct.md](../C25/direct.md) and [C25/secondary.md](../C25/secondary.md). For the inert step take all ray approximants positive at real places as in [C25/height.md](../C25/height.md) §8. There are an even number of new inert scalar primes in this step, by quadratic reciprocity in the marked quadratic extension for each root polynomial and the valuation-one resultant calculation. More explicitly its quadratic Artin sign at the probe places is $(-1)^{nN_i}$, where $N_i$ is the number of inert probes assigned to this polynomial and $n$ the odd final degree. All other prescribed signs are positive. The number of further prime factors has this same parity, so the total count including the split copies of the probes is even.

One may preserve the parity of the archimedean contribution in each monic polynomial interpolation without requiring that all roots be real. In the notation of [original.md](original.md) §3.4 fix the remainder $R$ and take $h=n-\deg G\ge4$. At each real embedding choose a degree-$(h-1)$ polynomial $A_\infty$ separable and coprime to $G$, with zero or one complex conjugate pair so that $G A_\infty$ has an even number of such pairs. Choose the lower coefficients of the monic $H_1$ by the same finite congruences and integrality conditions so that $H_1/Y\to A_\infty$ as $Y\to+\infty$; a translate of a full lattice gives bounded coefficient errors, prescribing the real targets simultaneously. Then $P/Y\to G A_\infty$, and its extra root is real at each real embedding, by continuity of the other $n-1$ simple finite roots. Thus the number of complex pairs replacing two real places is even. Complex places of the base simply repeat an odd number of times. No real approximation of the actual points is used here. With the signed index formula of [C25/result.md](../C25/result.md) §4 the total mixed parity is therefore unchanged at every step.

This leaves the **second** clause of (142) open. It is a test on the mixed subvariety inside the original lattice. It differs from the primary rank bound on the self-dual mixed lattice of the neighbour in [tower.md](tower.md). In particular the height-three input of (141) holds throughout the first exceptional commuting family under the hypotheses of the original inert construction, irrespective of the second derivative.
