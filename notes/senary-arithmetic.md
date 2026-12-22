# The three-block arithmetic argument with no fixed subspace

Working proof, 21 December 2026. This uses the monodromy a geometric construction must supply. See senary-quadric.md for the candidate construction. Here the branch representation has no line already lifted from a fixed abelian variety to the kernel of the first Prym isogeny. The block sign line **in** the branch representation still matters.

## 1. Inputs

Let $k$ be a number field with nontrivial mod-three cyclotomic character $\chi$. Let $D/k$ be smooth projective geometrically integral with a marked $k$-point $b_0$, and $t$ a rational function with all orders multiples of three except for a set $\Omega$ of $3n$ geometric points, where the orders are one modulo three. Assume $6\mid n$ and $n$ is sufficiently large. Write $C_v$ for the smooth curve given by $u^3=t/v$, $v\in k^\times$, and
$$
            E_v^{\rm tor}:\quad vX^3+g(Y,Z)=0
$$
for a smooth plane cubic, $g$ a binary cubic with splitting group $S_3$ independent of $\chi$. The blocks of $\Omega$ correspond to its three roots. Require the following joint actions on the fixed kernel modules and marked cochain.

* The permutation action is $B=S_n^3\rtimes S_3$ with sign of the action on the blocks denoted by $\epsilon$.
* $T=J_D[3]$ is symplectic and of large dimension. The linear image is the product of $B$ with $\mathrm{GSp}(T)$ of multiplier $\chi$. Put $L=\mathbf F_3[\Omega]$, $U=L^0/\langle {\bf1}\rangle$ where the superscript means degree zero, and $L'=L/\langle{\bf1}\rangle$. Over those linear actions we have all the translations $\operatorname{Hom}(L',T)$ on the relative extension of $L'$ by $T$ for adjoining thirds of the sums of points in $\Omega$ relative to $b_0$. The restriction to $U$ is the first kernel extension below. Any choice of a degree-one letter gives the marked cocycle below.
* At $v=v_0$ suppose the companion cubic is everywhere locally soluble and there is a rational point of $C_{v_0}$ above $b_0$. Require also one large prime $q_*$ with $\chi=-1$ where there is good reduction away from a single ordinary collision of two branch letters, with $v_0$ the unit model of prym.md §4, the binary roots split, an additional simple rational branch, and $T^{\mathrm{Fr}}=0$. Only the ability to make the parity choice of §3 below is needed of the latter hypothesis.

We assume finiteness of the relevant 3-primary Tate–Shafarevich groups over $k$. Under these hypotheses there is $v$ such that $E_v^{\rm tor}$ has a rational point and $C_v$ has a zero-cycle of degree one.

## 2. Isogenies and local notation

Use prym.md §§1–4. We recall the maps for clarity:
$$
 P=\ker(\operatorname{Nm}:J(C_v)\to J_D),\quad Q=P^\vee,\qquad
 P\xrightarrow j Q\xrightarrow d P^\chi
 \xrightarrow{j^\chi} Q^\chi\xrightarrow e P.
$$
The composite is $[3]$, and the kernels are respectively $T,U,T^\chi,U^\chi$ independent of $v$. The marked norm-fibre class $\tau$ is a cocycle in $P[dj]$, an extension of $U$ by $T$. Its projection $\eta$ is the coboundary of a letter in $L'$ projected to $U$. As a $P$-torsor this is the norm fibre over $b_0$ in $\operatorname{Pic}^1 C_v$. At the initial parameter the cocycle is locally Kummer everywhere. At each new ramified place we prescribe a simple rational branch and $\tau$ zero in local cohomology, or the collision hypothesis of §1. At unramified good places the Kummer condition is automatic for an unramified cocycle, and $C_v$ has local index one by smooth reduction.

For the companion Jacobian $E_v$ use the CM isogenies $\phi:E_v\to E_v^\chi$ and its dual. The kernels are the lines of characters $\epsilon,\epsilon\chi$. Indeed the three points with $X=0$ are flexes, fixed by the order-three automorphism acting on $X$. Their differences generate its fixed line on the Jacobian. The linear part of an affine permutation of these three flexes is exactly its sign. The cocycle $c$ of one flex is independent of $v$, lies in $H^1(k,\epsilon)$, and maps to the class of the companion cubic. This also proves it is nonzero as a line-valued class by transitivity of $S_3$. Write $A,B'$ for the Selmer groups of $\phi$ and the dual. Local solubility supplies $c\in A$. We preserve it by prescribing a rational root at all newly ramified primes away from protected places.

At a good new prime write $s$ for Frobenius, $t_0=\dim T^s=\dim(T^\chi)^s$, $u,u'$ for the dimensions of the $+1$ and $\chi(s)$ eigenspaces of $s$ on $U$, and $r,r'$ for the ranks of the corresponding connecting maps from the first kernel sequence to the coinvariants of $T$ and $T^\chi$. If $\chi(s)=-1$ they are independently prescribable by the translation hypothesis. We will use this only for $s$ of order prime to three on $U$. If a letter is fixed one can make the marked $\tau(s)=0$ independently by the extra degree-one translation. A ramified twist changes local conditions as follows, for a choice of the new valuation prime to three:
* The common parts for $j,j^\chi$ have dimensions $r,r'$ out of $t_0,t_0$.
* The $d$ condition loses $u-r$ unramified dimensions and gains $u'-r'$ ramified dimensions. The $e$ condition loses $u'-r'$ and gains $u-r$. The common parts are the annihilators of the respective connecting kernels by the dual extension.
* At $\chi(s)=-1,\epsilon(s)=+1$ the old one-dimensional unramified condition for $A$ becomes zero, and for $B'$ the old zero condition becomes the whole one-dimensional space. For $\epsilon(s)=-1$ interchange $A$ and $B'$. This follows from the ramified CM twist having inertia invariants on the 3-primary torsion exactly $E_v[\phi]$, and the analogous dual statement. If $\chi(s)=+1,\epsilon(s)=-1$ both local cohomology groups vanish.

All unit twists at good primes have the original unramified conditions. Use multipliers with valuation one modulo three at the chosen prime and zero modulo three at others, which are cubes at every protected place. The ordinary ray class construction is available since the full fixed group has no quotient of order three: the symplectic derived subgroup is perfect, symmetric groups have no such quotient, and the translation group has zero coinvariants under the symplectic group. The evaluation prescriptions used below are checked separately on the kernel of the fixed data, where we may take commutators to retain the ray condition.


## 3. The parity and branch stages

We ensure that the integer
$$
            \dim S_j+\dim S_{j^\chi}+\dim S_d-\dim S_e
$$
is odd before the good-prime switches start. Here $S_u$ means the isogeny Selmer group of $u$. At any single good-prime switch its change modulo two is $u'-u$ by the local formulas, the Lagrangian parity theorem for the two polarization Selmer groups, and the Poitou–Tate dimension formula for the dual $d,e$ groups. This is even at our good primes. For $\chi=-1$ all our choices fix a letter and have $u-u'$ equal to the number of odd cycles minus two, an even number on $3n$ letters.

If necessary switch at $q_*$. At a simple collision the same formula on the transposition-invariant modules gives odd change since the collapsed set has one fewer letter and still a fixed letter with weight one. See prym.md §4 for the compact-type calculation. The norm condition persists since a separate simple rational branch is available and $T^{\mathrm{Fr}}=0$ makes $J_D(k_{q_*})$ 3-divisible. Explicitly the difference of the image of that branch and $b_0$ can be divided by three, then pulled back and subtracted from the ramification point. The root condition likewise persists. If the ray class of $q_*$ is nontrivial modulo cubes, compensate it at one good prime of inverse class. For example at that prime take $\chi=+1,\epsilon=-1$, the cycles from the second row below, $t_0=r=r'=u=u'=2$, and $\tau(s)=0$. This affects none of the Selmer conditions. The ray condition here protects the places other than $q_*$, while prescribing only a valuation at $q_*$. Nothing requires a particular unit there.

We next arrange $S_d=\langle\eta\rangle,\ S_e=0$. To justify detection set $w=(1,-1,0)$ block-constant in $U$, which spans the character $\epsilon$. Each nonzero $B$-submodule contains this line. If not block-constant, transposition differences and conjugates supply every within-block difference, hence every block sum as $3\mid n$. For a nonconstant block vector the transposition differences supply the assertion as well. Also $U^B=0$ since internal transpositions first force all block coordinates to be constant within their block, and the block transpositions then force the three values equal. The same holds with $\chi$.

On the finite fixed group the only classes in $H^1(U)$ are multiples of $\eta$, and there are none in $H^1(U^\chi)$. Indeed inflation from the permutation group with $\chi$ suffices since the symplectic kernel is perfect and the translations have zero symplectic coinvariants. For $H^1(B,U)$ use the exact sequences $0\to L^0\to L\to\mathbf F_3\to0$ and $0\to\mathbf F_3\to L^0\to U\to0$. The invariant degree map is zero, the stabilizer of a letter has no quotient of order three, and $H^1(B,\mathbf F_3)=H^2(B,\mathbf F_3)=0$ by the corresponding facts for symmetric groups and the extension by three internal symmetric groups. Thus Shapiro and the first sequence supply the letter cocycle and the second retains it. The independent $\chi$ kills the twisted group. A class outside these spaces restricts over the fixed data to a homomorphism with image containing $w$ in its grade. Taking a commutator with an element acting by $-1$ there supplies any increment on that line with no change to the ray data.

Here are the two choices for a switch with $\chi=-1$.
    
|target|block action and cycles|$u$|$u'$|$t_0$|$r$|$r'$|
|---|---|---:|---:|---:|---:|---:|
|$d$|identity, cycles $1,n-1$ on each|4|0|3|3|0|
|$e$|transpose two, cycles $2,2(n-1)$ there and $1,n-1$ on the other|2|2|2|2|1|

These permutations are of order prime to three. To realize $t_0$ choose $t_0$ symplectic pairs with eigenvalues $1,-1$ and use blocks of determinant $-1$ with neither eigenvalue on the other planes. The dot form on the eigenspace being targeted is nonsingular. Choose the one-dimensional connecting kernel there spanned by $m$ with $(w,m)\ne0$ and the opposite connecting kernel zero. The marked cocycle can have zero value, since a letter is fixed. The unwanted global class can have nonzero evaluation against $m$ by the preceding paragraph. This switch replaces the target local condition by a hyperplane, enlarging the opposite by one. Thus the targeted Selmer dimension drops by one and the opposite stays fixed by reciprocity with the detected class. Each switch retains a rational binary root and preserves all old local solubility hypotheses. Iterate until the stated dimensions are reached.

## 4. Companion and polarization stages

For the companion alone take the same respective permutations, with $r=u,\ r'=u'$ and $t_0=\max(u,u')$. Thus neither branch group changes. To decrease $A$ beyond $\langle c\rangle$ use the first row, and to decrease $B'$ use the second. The inflation groups for the two coefficient characters on the fixed data are respectively $\langle c\rangle$ and zero. Indeed the internal symmetric groups and the symplectic kernel have no quotient of order three, nor do the translations have invariant linear quotients there. The remaining $S_3$ contributes its natural affine cocycle on $\epsilon$, while $\epsilon\chi$ is killed by the independent sign. On the absolute kernel a class outside these inflation groups therefore has full image, retainable by a commutator. Make the unwanted evaluation nonzero. The targeted group loses one by the local condition, the other stays fixed by duality. This reaches $A=\langle c\rangle,\ B'=0$.

At this point the two polarization Selmer dimensions have equal parity by §3. Use $\chi=+1,\epsilon=-1$ with the transposed blocks of the second row. This gives $u=u'=2$. Choose $t_0=3$ via a fixed plane, a transvection plane and minus identity on the rest, and $r=r'=2$. Both polarization local conditions lose one unramified direction and both branch groups are unchanged. The companion cohomology at this prime vanishes. We can detect any one nonzero chosen class of each polarization group simultaneously, when present. To see this in full, put $G_{\rm lin}=B\times\mathrm{GSp}(T)$, and let $G_W$ add the translations on the extension of $U$ by $T$. On $G_{\rm lin}$ each of $T,T^\chi$ has zero $H^1$ by central minus identity. On $G_W$ the only possible extra classes come from equivariant maps on $\operatorname{Hom}(U,T)$, hence from $U$-invariants in the appropriate grade by absolute simplicity. There are none. On the subgroup fixing $G_W$ the marked cocycle restricts to the full extra $T$ of translations. It cannot be a linear combination of the other $T$-classes on that kernel. Otherwise subtraction would yield a cocycle on $G_W$ valued in the extension $P[dj]$ projecting to $\eta$. Its restriction $a$ to the translation group is $T$-valued and symplectically equivariant, hence evaluation $L\mapsto L(u_0)$ at some $u_0\in U$. Conjugation by $g$ gives
$$
 a(gLg^{-1})=g a(L)-(gLg^{-1})\eta(g).
$$
This would express $\eta$ as the coboundary $g u_0-u_0$, which is impossible. The two grades are inequivalent simple modules. Consequently the joint evaluation image on this subgroup is the direct sum of the required copies of the symplectic modules. There is no trivial quotient to conflict with the ray choice. Thus after making the marked cocycle zero at Frobenius we can still make the desired detections.

Each nonzero group drops by one, and a zero group rises to one if another switch is made, by self-duality, width one and parity. The larger dimension strictly decreases while positive since the dimensions have equal parity. Thus both vanish.

## 5. Conclusion

The two polarizations induce isomorphisms of the finite 3-primary Tate–Shafarevich groups by duality. Their orders are squares by the perfect alternating forms induced by the polarizations. The dual $e$ has trivial kernel there. Thus $d$ is surjective with kernel of order at most three and of square order, hence with trivial kernel. In particular the marked norm fibre is trivial. The resulting rational degree-one divisor class on $C_v$ is a genuine divisor class of a divisor over $k$, since the Brauer obstruction vanishes at every place by the local index-one conditions. This uses injectivity of the local–global map for the Brauer group of a number field. For the companion elliptic curve the same square-order argument applied to $\phi,\phi^\vee$ kills the distinguished class. This proves the claimed simultaneous conclusion.

