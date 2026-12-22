# C08 • Pure first classes on the unquotiented triple

Use `paper/reversebridge.tex` with $h=0$, $K=k(\zeta)$ quadratic, $U\ne0$, $w\ne0$. All Selmer groups are for the fixed branch twist $c$ unless indicated. Write $A=\operatorname{Res}^1_{L_c/k}J'$ (called $C'$ in `paper/reverseweak.tex`), $B=A/\Delta\langle R_0\rangle$. In this note $A$ never denotes an elliptic coefficient. The difference $D(Y)_i=Y_{i+1}-Y_{i-1}$ satisfies $D^\chi D=[-3]$. Take $\widetilde Q$ rational, $\nu\widetilde Q=Q$. Then $A[D]=\Delta J'[3]$ in coordinates $\widetilde Q,R_0$ has characters $1,\chi$. The two coordinates of $B[D]$ are both ordinary.

## The radical identity

For a completion $F$ denote the Kummer space of $D:A\to A^\chi$ by $W_A\subset H^1(F,\mathbf F_3)\oplus H^1(F,\mu_3)$. Write $W_B$ for the ordinary branch space. Its pure first local group $P=\{y:(y,0)\in W_B\}$ equals $\operatorname{pr}_1 W_A$. In fact a geometric point $\Psi\in B$ with displacement $y e_1$ lifts to $Z\in A$ with displacement
$$
                  gZ-Z=\Delta(y_g\widetilde Q+r_g R_0).
$$
The second coefficient is a sign cocycle, and conversely such a point gives the required $\Psi$. This works over $k$ as well as locally.

The local space $W_A$ is self-annihilating for the symmetric pairing
$$
           ((y,r),(y',r'))\longmapsto
           \operatorname{inv}(y\cup r'-r\cup y')
$$
up to a unit. To check the duality, represent $A^\vee$ by triples modulo constants. The integer difference from this quotient to the sum-zero triples with the sign twist is unimodular, by setting entry zero to zero. This identifies $A^\vee\simeq A^\chi$ and takes the dual of $D$ to $-D$, since on the three-entry product the transpose of the difference is its negative. On the kernel the pairing is the Weil pairing on $J'[3]$ up to a common power. Indeed over the algebraic closure the matrix on the augmentation lattice has elementary divisors $1,3$. Under the dual kernel identification the same generator of the cyclic order-three lattice quotient is used on both Tate directions of $J'$. The isogeny pairing is consequently the ordinary three-Weil pairing multiplied by the nonzero pairing of the lattice generator with the dual generator. This also follows by diagonalizing the integer matrix by left and right unimodular transformations and using $[3]$ in the second slot. Local isogeny duality gives the assertion.

Put $L=\{y:(y,0)\in W_A\}$, $T=\{r:(0,r)\in W_A\}$. Thus $T=P^\perp$. For $y\in P$ choose $r(y)$ with $(y,r(y))\in W_A$. The local form
$$
           b_F(y,y')=\operatorname{inv}_F(r(y)\cup y')
$$
is well-defined, alternating by isotropy and of radical $L$. Denote by $Y_1$ the global group with local conditions $P$, embedded in $Y_B$ as the first coordinate.

**Proposition.** The restriction of the primary ordinary Cassels–Tate pairing on $Y_B$ to $Y_1$ is $\sum_F b_F$ up to one common unit. Its radical is exactly $\operatorname{pr}_1\operatorname{Sel}_D(A)$. In particular
$$
 \operatorname{rank}\operatorname{CT}_B|_{Y_1}
   =\dim Y_1+\dim\operatorname{Sel}(T)-\dim\operatorname{Sel}_D(A).
$$
The same statements hold on the sign side on twisting $A,B$ by $\chi$. No finiteness of Sha is used in these identities.

*Proof.* Choose $V\in A^\chi$ with $D^\chi V=Z$. The value of $gV-V$ after applying $D^\chi$ is the diagonal displayed above. Thus modulo diagonal terms it equals $(-i y_g\widetilde Q-i r_gR_0)_i$, by the formula for the difference on triples. The diagonal terms are in $\Delta J'[3]$. After quotienting by $\Delta R_0$, the second lower entry $q'_F$ of this actual lift is $-r_g$, relative to $L_1=(-i\widetilde Q)$ in `reversebridge:second`. For a pure top $(y,0)$ the global cochain for this lower entry has zero differential since $h=0$ and can be taken zero. A global primitive in the other coordinate exists by local solubility and Brauer reciprocity, and it does not enter the pairing against a pure first test. The anti-diagonal pairing in `reversebridge:columns` and the local formula of `reverselower:obstruction` now give the stated sum. On twisting, the same proof uses the zero differential in the second coordinate. For a nontrivial coefficient sign in the first obstruction one can restrict to $K$, apply Brauer injectivity there and corestrict. The annihilator of the prescribed $r_F$ modulo $T_F$ under Poitou–Tate duality is tested by exactly $Y_1$. Thus the sum vanishes on every test if and only if there is a global $r$ with $(y,r)$ in $\operatorname{Sel}_D(A)$. Its kernel on projecting to $y$ is $\operatorname{Sel}(T)$. This proves the formula.

At a split good prime of residue characteristic different from three where $c$ ramifies, $W_A$ is spanned by $(c,0),(0,c)$, using the two triples $(-i\widetilde Q)$ and $(-iR_0)$ as divisions of the diagonal torsion. Thus the local form is zero at every such switch. At an unramified good prime all terms are unramified. The rank can arise at the fixed bad places, even when the switch slopes do not change it directly.

## A split place with full graph

Normalize $d^3-U=1$ over $\mathbb Q$. Let $q\ne3$ divide $d^2+d+1$ with $d$ integral at $q$ and $d\not\equiv1$. Then $q\equiv1\pmod3$ so $\zeta\in F=\mathbb Q_q$. The models from `reverseweak` are
$$
 J:y^2-3dxy-y=x^3,\quad
 J':y^2-3dxy-y=x^3-15dx-27d^3-7.
$$
Each has multiplicative reduction because the discriminants are $27U,(27U)^3$ and $c_4$ are $9d(9d^3-8),81d(d^3+8)$, units at $q$. The point $Q=(0,0)$ is smooth on $J$, hence toric, and the torus splits since $Q$ is rational of order three and $3\nmid q+1$. The point
$$
                      (3(d+1),-4)\in J'
$$
generates the ordinary line $\widetilde Q$. Indeed $\psi_3(x)/3$ on $J'$ factors as
$$
 (x+3d^2)(x^3-27dx-27(d^3+1)).
$$
The point lies on the curve, has order three, and cannot be in the sign kernel of $\nu$ over $\mathbb Q$. It reduces to the node, since both partial derivatives are multiples of $d^2+d+1$. It is therefore a component point. The point maps to $Q$ up to changing its sign.

Take $c=0$ locally. The split integer difference on triples has elementary divisors $1,3$, so $W_A$ becomes the ordinary $[3]$-Kummer image on $J'$ with the same two directions up to a common unit. Its first projection $P$ is the $\phi$-Kummer image by applying $\nu$ to a three-division, and the pure first $L$ is the Kummer image under $J'\to J'/\langle\widetilde Q\rangle$, by the criterion of triviality after inclusion into $H^1(F,J')$. On a split Tate curve killing a toric subgroup gives cubing on multiplicative coordinates and the full local image; killing a component subgroup gives identity on multiplicative coordinates and zero image. Consequently
$$
                      P=H^1(F,\mathbf F_3),\quad L=T=0 .
$$
The local graph is invertible of rank two on $P$. Both the ordinary and sign versions are the same here. Each copy decreases the scalar index of **each pure coordinate of $A$** by one and increases the index of the projected $Y_1$ by one, relative to unramified conditions. This distinction is necessary.

There is no need to split $w,u,U$ at this place. In the two components take $h_+=-1+x$ and $h'_+=-1+x'$ for sufficiently small nonzero $x,x'$ representing $M+w$ and $M-w$ respectively, with $x\ne x'$. Then $c=\gamma=0$, and the paired labels and points exist by the ratio formulas. One can take $T$ arbitrary. The omitted axis and companion conditions are trivial and the branch class $(-w,0)$ lies in the full first image. At $c=0$ the opposite branch projected first coordinate is likewise full by `reverseeuler:branch`, so the lower match is automatic. For additional copies in the fixed-$\gamma$ argument, take triples to cancel both ray sums. In the original conic inversion one may take $xx'$ square by adjusting the representatives by cubes and making them small. This gives the same $m$-square condition there.

For integral $d$ with $d\equiv1\pmod3$ and $d\notin\{1,-2\}$ such a prime always exists. Indeed $v_3(d^2+d+1)=1$ and $d^2+d+1>3$. For rational $d=a/b$ in lowest terms in that congruence the identical argument uses $a^2+ab+b^2$, prime to $b$, except when this positive integer is three. The reduced fractions then are $1,-2,-1/2$ (enumerate $|b|\le2$). This does not address those two smooth exceptions with this place.

## Cutting the unquotiented Selmer groups

Write $S_+,S_-$ for the Selmer groups on $A,A^\chi$ and $P_\pm,L_\pm,T_\pm$ for the global groups defined by the preceding local spaces for each sign. In $S_+$ the coordinates have order ordinary, sign; in $S_-$ the order is sign, ordinary. Use the same notation for prescribed local profiles before a global twist is selected. Then
$$
 Y_1=P_+,\quad X_1=P_-,\qquad
 \operatorname{pr}_2 Y_B\subset T_-,\quad
 \operatorname{pr}_2 X_B\subset T_+ .
$$
The last two inclusions follow locally from the anti-diagonal pairing and $T=P^\perp$.

Here is an abstract cut, valid for either sign of the first-axis indices of the projected branch groups, provided **all four pure indices of $A,A^\chi$** are sufficiently negative. Let $H_o,H_s$ be fixed finite-dimensional spaces of global ordinary and sign characters containing $w,\gamma$ and $u,U$ respectively. Suppose the intersection of each $S_\pm$ with the corresponding ordered product of $H_o,H_s$ is a protected subspace $V_\pm$. Assume
* The parities of $\dim S_\pm$ equal those of $\dim V_\pm$.
* For each of the four pure scalar groups $L_+,T_+,L_-,T_-$, the difference between that group and its scalar orthogonal Selmer group is less than $-\dim H_o-\dim H_s-5$.

Use split good primes annihilating both $H_o,H_s$ at which the local $c$ changes from unramified to valuation one, with free unit coordinate. Then both $S_\pm$ can be cut to $V_\pm$. This step uses only the local profile, not a claim of realization at a global twist.

*Proof.* The new $W_A$ is the product of the ramified line of $c$ on both coordinates, as explained above. Both pure indices are preserved, and the intersections with the protected product are unchanged. A local switch preserves parity of each full Selmer dimension. Indeed by Poitou–Tate the localized image of the relaxed group at the switching prime is a maximal isotropic plane for the symmetric local form. Its intersections with the old and new planes give their two dimensions modulo the same strict group. Since those planes are complementary, a plane meeting the old plane in a line meets the new plane in a line: its new projection is the annihilator of the old line, and a vector above that projection has old component in the old line by isotropy. A plane meeting the old plane trivially is the graph of an alternating bilinear form of size two over the new plane and has even intersection with it. This proves parity.

First cut all four translated spaces, two per full group, obtained by requiring one chosen coordinate in the corresponding $H$ and leaving the other free. Consider one such space with fixed coordinate type $a$ and free coordinate type $b$. For each global character in $H_a$ locally admitting lifts in the full local products, choose such local lifts. Pair the free entries with the scalar orthogonal Selmer group for the pure $b$ conditions, summing local invariants. These linear functionals are independent of the lifts, and their common kernel has dimension greater than $\dim H_b+5$ by the index assumption. At the switching prime the fixed coordinate vanishes. A putative new class with that coordinate still admits lifts for the old conditions, using the zero lift at that prime. Pairing its global free entry with that common kernel and using reciprocity forbids any new valuation if the opposite evaluation on the kernel is nonzero. Hence this translated space cannot grow. If it exceeds $V_\pm$, some free entry lies outside $H_b$, and a nonzero evaluation there removes that class. Impose these conditions simultaneously. At most two proper linear exclusions per side are needed for the free entries, and at most four further exclusions per side of codimension at least five for the large kernels. The sum of the excluded proportions is less than one. Ordinary and sign evaluations can be chosen independently over $K$ as in `reverseupper`. Thus the translated cuts terminate.

Maintain the same large-kernel exclusions thereafter. The two projections of $S_\pm/V_\pm$ to the corresponding spaces modulo $H_o,H_s$ are now injective. Whenever nonzero it has dimension at least two by parity. Choose the ordinary evaluation nonzero on each nonzero quotient, then choose the sign evaluation independent of the ordinary one on each such quotient. Each step again requires at most two proper linear exclusions and the previously counted large-kernel restrictions. An oversized full group loses two dimensions with no regrowth by its own full opposite evaluation. When one group is already at target, its evaluations vanish and the relaxed plane is a graph from the two valuation coordinates to the unit coordinates. The intersection with the new graph of slope $a I$ is zero away from the roots of a monic quadratic in the unit choice $a$, so at least one of the three unit choices prevents growth. This proves the cut.

At the switching places with all four fixed labels trivial, realize the free slope by $T=c$, taking $h_+,h'_+$ small in class $c$ and with nonzero difference. The opposite torsion lifts match as in `result.md`. Thus these local changes are available in that specialization. The two scalar elliptic targets and their interactions with this cut are separate conditions.

## Four terminal primes with fixed $\gamma$

The following criterion accounts for the two Frobenius product constraints in `result.md`. Let $P_0$ have three independent ordinary generators $\psi_i$ and $\Delta$ four independent sign generators $\delta_i$, with $\gamma\notin P_0$. Suppose the preterminal groups, now including the single additional ramified $\gamma$ prime and all initial data, satisfy
$$
                 S_+=P_0\times\Delta,\qquad
                 S_-=\Delta\times(P_0+\langle\gamma\rangle).
$$
The preceding cut is a sufficient way of obtaining these equalities, **provided** its intersections and parities hold. In particular this excludes $(\gamma,0)\in S_+$.

Use the four split simple output primes of $H,P$ in `result.md`, with $u=U=w=\gamma=0$ there. Make the evaluations on $\Delta$ invertible, possible for the inverted sign extensions provided $\Delta$ is independent of the fixed sign vanishings. For the ordinary evaluations on $P_0$ each of the two pairs of columns has a prescribed sum. These sums are equal: the global ratio $H/P$ represents $c$, and at the old places $\psi_i$ and the local $c$ are orthogonal. Indeed $(\psi_i,0)\in W_A$ and $(0,c)\in W_A$ by the branch torsion, or use local duality on the pure conditions. Therefore reciprocity gives the sole relation
$$
           e_{H,1}+e_{H,2}=e_{P,1}+e_{P,2}=:b\in P_0^* .
$$
For $b\ne0$ these columns can have rank three by choosing $e_{H,1},e_{P,1}$ independent modulo $b$. Here the ordinary abelianization over either input field presents no further relation on the individual $P_0$ evaluations when $P_0$ is independent of $w,\gamma$. Explicitly the first lift may be multiplied by any element over $E$ and the second by its inverse. This is compatible with the subsequent ray commutators.

A private prime of $\psi_i$ as in `reverseupper:probes` can provide $b\ne0$. There $u=U=w=\gamma=0$ and $\psi_i$ has inertia. Take the two ratios $h_+=c a^3,h'_+=c b'^3$ with $c$ small of prescribed ramified class and $a,b'$ units. Then $T=c$ as classes, $[P]=[\operatorname{Im}h_+]-M=[(a^3-b'^3)/(2j)]$. This unit class can be arbitrary at sufficiently large split residue fields: for every nonzero target $t$ the smooth Fermat cubic $a^3-b'^3=2jt z^3$ has a point off the coordinate axes by the Hasse bound once the residue field is large. Hence the prescribed ordinary sum can be made nonzero without changing the local Selmer conditions. The private primes can be taken after fixing $\gamma$ with $\gamma$ split there. For the first three, the paired sign and ordinary generators supported at that prime and zero at the preceding places are supplied by the ray and localization argument in `reverseupper:probes`. A fourth sign generator alone suffices for the fourth column. None of this asserts that the protected intersections hold in a given case.

Each $S_\pm$ then has preterminal evaluation rank seven on eight transverse scalar slots. Each loses seven old dimensions and gains at most one by self-duality. Consequently
$$
       S_{+,f}=\langle(0,c)\rangle,\qquad
       S_{-,f}=\langle(c,0),(0,\gamma)\rangle.
$$
Here $(0,c)$ and $(c,0)$ are the boundaries of the two diagonal torsion directions in the appropriate sign, while $(0,\gamma)$ comes from $\gamma\in T_-$, forced by the local branch label $z$. In particular $T_{+,f}=\langle c\rangle$, $T_{-,f}=\langle\gamma\rangle$. Extra primes of $G$ change no branch conditions because $c=0$ there. The projected inclusions at the start give
$$
         Y_{B,f}=Y_{1,f}+\langle z\rangle,\qquad
         X_{B,f}=X_{1,f}+\langle(U,c)\rangle.
$$
By the radical identity the primary pairing on $Y_{1,f}$ is nondegenerate, and the one on $X_{1,f}$ is nondegenerate modulo $\langle c\rangle$. If the row of $z$ vanishes, it is the entire ordinary radical. The opposite radical consists precisely of the torsion boundaries $(c,0),(U,c)$. With finite 3-primary Sha on the two branch surfaces, the ordinary kernel has even dimension since the opposite kernel has even dimension (the images of adjoint isogenies have the same size, and both Sha orders are squares). Its dimension is between $\dim Y_{1,f}$ and $\dim Y_{1,f}+1$, hence the lower endpoint. This proves $z$ Kummer under these hypotheses **even for arbitrarily large $Y_{1,f}$**.

The opposite conclusion is equally important. Its Kummer group now equals the two torsion boundaries, although its Selmer group may be much larger. A lower equality only modulo that Selmer group, as supplied by the first part of `reverselower:obstruction`, no longer proves the equality by actual points. A further test is necessary.
