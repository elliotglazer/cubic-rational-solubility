# Linear control of both lower entries after choosing the working field

This note is conditional on the finite local profiles stated below. Its use with [C06/rr.md](../C06/rr.md) requires attention to the number of lower tests. The last section explains a serious obstruction in the proposed application. In particular this is **not a global existence theorem**.

## 1. Data

Use [affine.md](affine.md), [lower.md](lower.md) §5 and [C06/postspin.md](../C06/postspin.md). Work over the final field $k$ with $K=k(\zeta)$ quadratic. The scalar ordinary label is $\gamma$, independent of $w$. Put $C=\langle w,\gamma\rangle$. A finite family of sign classes $d_i$ with private split places $p_i$ has already been chosen, with the two sign cochains
$$
 d\pi_i^w=d_i\cup w,\qquad d\pi_i^\gamma=d_i\cup\gamma .
$$
The $d_i$ are trivial locally at the old places apart from their own $p_i$, and unramified at all other good places. Both cochains have the agreed transport $j_i w,j_i\gamma$ at the old places, zero at the other private places and unramified at the remaining good places. These assertions refer to restrictions over $K$ with the root conventions of affine §§2–5. Include every place where transport is needed in the old set $S$, along with the $p_i$ and the ramification of all comparison primitives. The same conditions can be used after extending the earlier working field. At extra places over a $p_i$ require the local data killed or otherwise covered by the same comparisons. One may kill a finite list of local cubic characters and cochains by a finite local extension there when constructing the further field.

Write $A_S=H^1(k,\mathbf F_3)_{\mathrm{unr}\text{ off }S}$. For a fixed terminal search and column the classes $c$ vary by $\sum x_i d_i$ in the Boolean family. Assume all fixed lower tests $(r,t)$ have both entries in $A_S$, after the exclusion of possible moving inertia as in [C06/affine.md](../C06/affine.md) §6. Include the local restrictions at the eventual inert terminal slot by reciprocity with $c$. Thus the preassigned test space $\mathcal D_0$ is independent of these Boolean coordinates. At the $p_i$ require $u=U=w=\gamma=0$, inactive $c$ unramified nonzero and active $c$ on the ramified line $c_*+d_i$ transverse to $d_i$. The usual reciprocity test with $d_i$ then removes both entries there, provided that $d_i$ annihilates both entries at every other place. This is automatic at unramified pairs, at the new sites below where $d_i=0$, and at other old places with the prescribed trivializations. The same test removes possible new inertia on switching a $p_i$.

Assume the actual local lower conditions of lower §§4–5, the corrected common probes $\mathcal F$ there, and the separate $\eta$ private data of lower §5. The two properties used are
$$
  (r,t)\in\mathcal D_0,\quad r\in C,\quad t\in C+\langle\eta\rangle
               \quad\Longrightarrow\quad t\in C,                  \tag{1}
$$
and $J_T(F)=-\mathcal P(0,F)$ for $F\in\mathcal F$. Here the formal $J_T$ of lower (8) uses the primitive $dN=(u+U)\cup\gamma$. Assume $u+U$ and the $d_i$ are independent on the sign side, or use $N=0$ for $u+U=0$. The question in this note is how to assign the linear part of $\mathcal P$ on fixed tests and of $J_T(\eta)$ **after** the $d_i$ have been found.

## 2. A pair of extra primes

Fix $\ell\in(A_S/C)^\vee$. Choose a new good split prime $q$ with all ordinary and sign classes unramified off $S$ trivial at $q$. Freely prescribe the unramified readings
$$
            \pi_i^w(q)=a_i,\qquad\pi_i^\gamma(q)=b_i,\qquad N(q)=0 .
$$
These conditions make sense at a chosen lift in $K$, and we take a fixed local orientation. There are independent moment adjustments on the chosen Frobenius. Over $K$ take elements having the individual first readings for $d_i$, and separate elements having the individual readings for $w,\gamma$. Their pairwise commutators adjust exactly the corresponding $\pi_i$, by the indicated cup differentials. One further commutator using $u+U,\gamma$ adjusts $N$ without changing the others. All are invisible on the first readings. This construction is compatible with abelian prescriptions over $k$ and elementary sign prescriptions over $K$. It makes no claim about further prescriptions over larger intermediate fields.

At $q$ choose a global sign $\delta$ and a global ordinary class $\chi$ of nonzero inertia at $q$, both trivial throughout $S$ and unramified elsewhere. This follows from the scalar Poitou–Tate sequence with zero local conditions at $S$ and unramified conditions everywhere else, relaxed at $q$ by prescribing just the valuation or inertia. The obstructions are precisely the evaluations at $q$ of the opposite classes unramified off $S$, already zero. Their local lines agree under the split identification, by reciprocity and the alternating local Hilbert pairing.

Choose a second good split prime $q'$ giving $\ell$ on $A_S$, with
$$
   \chi(q')=-1,\quad \delta(q')=1,\quad
   u=U=w=\gamma=d_i=0,\quad
   \pi_i^w(q')=\pi_i^\gamma(q')=N(q')=0 .
$$
Take all previously protected signs unramified off $S$ zero there as well. The first readings are compatible because of the separate inertia at $q$, independence of the two eigenspaces, and $\ell(C)=0$. The commutators just used at $q$ again allow the rest. For many pairs require both primes to annihilate all previous private $\delta,\chi$, and the new private classes to vanish at all previous primes. In the first step annihilate the entire enlarged unramified-off-old-places spaces to permit this stricter prescription. In the second step only the stated evaluations and those on the original $A_S$ are needed.

At both primes use type $P$ with the first input a unit, $P$ a simple ramified output and $G$ a unit. At $q$ choose the ramified line of $c$ equal to that of $\delta$. At $q'$ choose any ramified line. Since $w=\gamma=0$, the scalar component of the second input at a root of $P$ is a cube. Thus $G/H$ is a cube, $M=T=M_0=-c$, and the three scalar lines and both branch axes are the same ramified line under the split identification. The unit part is adjustable by the simple-root digit of $P$. At these sites one can use $p_v=q_v=0$ for the branch with top zero and the actual omitted lift $-k_*$, by lower §5. In a fixed finite array use primes outside the resultants. For an individual column, the other columns and all third cubics are units at these sites, provided the projective roots of the chosen second cubic are disjoint from those of the other forms. These other columns impose the ordinary unramified conditions there.

## 3. The change of tests is explicit

First consider any of the ordinary scalar groups or one coordinate of a lower test at the changed sites. Reciprocity with $\delta$ forces zero inertia at $q'$. Indeed the symbol vanishes at $q$ by the chosen common line, at the old places by triviality of $\delta$, and elsewhere by unramifiedness. At an inert terminal an unramified sign is trivial. At possible moving split $G$ places use the hypothesis of no new inertia. For proving that hypothesis via old signs $\Delta_0$, those signs stay zero at $q,q'$ by construction, so the original reciprocity argument is unchanged. The unramified value at $q'$ must now be zero because its line is ramified.

Subtract the unique multiple of $\chi$ removing inertia at $q$. The result belongs to the original space, since $\chi$ is zero on the old set and the old conditions at $q,q'$ were unramified. More precisely, for a resulting old character $\rho\in A_S$ the vanishing at $q'$ forces the original changed character to be
$$
                    \rho^\sharp=\rho+\ell(\rho)\chi .             \tag{2}
$$
Conversely (2) satisfies all these conditions, including the line at $q$. At an inert terminal the condition of zero ordinary value is preserved. For this last assertion use reciprocity with the final $c$ and $\chi$: all symbols other than the terminal one vanish, since $\chi=0$ on the old sites, $\chi$ lies on the chosen line at $q$, vanishes at $q'$, and has unramified symbols elsewhere. Here one assumes one unknown terminal prime and the remaining nonunit $c$-places in the old or specified set. This argument applies also to several pairs with the pairwise zero requirements. Moving $G$ evaluations, when needed for the final scalar ranks, must use the **changed** classes (2).

For signs the same reasoning with $\chi$ at $q'$ removes all new inertia there. After removing a multiple of $\delta$ at $q$, every old protected sign surviving the original conditions has value zero at $q'$ by the prescriptions. Thus that multiple must be zero. This proves stability for the fixed sign spaces supported on $S$, before the moving slots. The new torsion direction $c$ itself need not be unramified on the old set alone. At the inert terminal the argument for it is the usual index and torsion argument after the fixed ranks have been prepared. One must apply this change to the preterminal groups and then impose the moving ranks, not assume that all unprotected signs at unknown terminal slots vanish at $q'$.

In particular the fixed lower tests transform as $(r,t)\mapsto(r^\sharp,t^\sharp)$, with (2) summed over the pairs. This transformation is the identity on $C$ and on the earlier local values. The companion probes transform by the same formula. At the new $q$ the character $\chi$ is on the common line, $N=0$, and all the local hypotheses for lower (9) hold. At $q'$ the transformed tests vanish. Thus (1) and the formal relation with $\mathcal F$ continue to hold for the transformed lists.

## 4. Prescribing the linear coefficients

For each fixed second input compare the global cochains using the **raw** changes $\pi_i^w,\pi_i^\gamma$. These solve the difference of the differential equations regardless of their local Kummer status. In the lower sum of reverselower:functional all old-site contributions cancel by the prescribed transport, and the $p_i$ have zero evaluations by §1. At the inert terminal the transformed ordinary evaluations vanish. At remaining good unramified places, including moving third-cubic places subject to the no-new-inertia condition, the changes and tests have unramified pairings. At $q'$ both tests vanish. Consequently the difference in the $i$-th Boolean direction is exactly
$$
           \epsilon_q \big( a_i\ell(t)+b_i\ell(r)\big),           \tag{3}
$$
where $\epsilon_q\ne0$ is the local pairing unit of $\chi$ with the chosen unramified sign generator. The formal companion difference at $\eta^\sharp$ is $-\epsilon_q a_i\ell(\eta)$. The pointwise product in $n=N-p-wc$ gives no additional term at $q$ because $w=0$. The same calculation holds with arbitrary other Boolean coordinates fixed. Hence these differences are linear coefficients with no mixed terms.

Repeat for a basis of $(A_S/C)^\vee$. It suffices to use a basis on the span of the test coordinates, the companion probes and $C$, extended to $A_S$. Equations (3) now yield, for each $i$, every functional on
$$
      \mathcal D_0/(\mathcal D_0\cap C^2)\ \oplus\ \mathbf F_3\,\eta .
$$
Indeed an annihilating relation $(r,t),\lambda$ would require $r\in C,\ t-\lambda\eta\in C$, so (1) gives $\lambda=0$ and then $t\in C$. This proves the assertion by duality. It includes independent choice of the companion coefficient. It asks no nonabelian prescription at the inert terminal. It presumes the constant rows in $C^2$ vanish, for example by the type $r$ exclusion and the automatic rows of the earlier argument.

Use the nonzero $a_i,b_i$ only for a first block $x$ of directions. Put them all zero for a second block $y$. Once $x$ passes the lower tests, the actual Selmer comparison for the $y$-block may start from a locally Selmer global solution furnished by these tests. The raw changes for $y$ are zero at the new sites. At its own $p_i$ a second-block change may need a correction $m_i d_i$, as in affine §5. The corrections are independent within the block by the pairwise vanishing at the other $p_j$. Thus [C06/postspin.md](../C06/postspin.md) applies to the mixed coefficients in $y$, subject to its other hypotheses. Sign tests there vanish at the new sites. Conversely require zero raw readings of **both** blocks at the private sign-test primes and other subsequent type $P$ sites. There is no need to control mixed terms between $x$ and $y$. All the $x$-dependence of the final condition may be included in its unknown affine part in $y$.

## 5. Dense subsets and order of choices

Here is an elementary way to use a bounded collection of old local precision requirements before assigning these coefficients. Suppose the original Boolean family has two blocks of sizes $N_1,N_2$. Give each vertex $(x,y)$ one of at most $C_0$ colors. The color may encode local input directions to any fixed finite precision, provided its size bound is independent of $N_1,N_2$. There is a monochromatic rectangle $S_1\times S_2$ with
$$
 |S_1|\ge 2^{N_1}/C_0,\qquad
 |S_2|\ge 2^{N_2}/(C_0 2^{2^{N_1}}).
$$
For each $y$ record a most frequent color and its full set of $x$'s. Pigeonhole this record. One need only retain the directions in the rectangle in the subsequent array.

Suppose the vector of linear conditions from §4 has dimension $d$. If $|S_1|>4\cdot3^{2d}$, there is a linear map from the first block to $\mathbf F_3^d$ that hits every output with frequency at least $1/(2\cdot3^d)$ on $S_1$. Take a random affine map. Distinct inputs have independent uniform images, so Chebyshev and a union bound prove the assertion. Dropping the constant permutes the outputs. The prescribed coefficient construction can therefore deal with an arbitrary unknown constant in the lower equations and can impose $J_T(\eta)=1$ at the same time.

For a second system of dimension $D$, let $S\subset\{0,1\}^N$ have density at least a fixed $\alpha>0$. For sufficiently large $N$ depending on $D,\alpha$, a vector of homogeneous quadratic polynomials on $\mathbf F_3^N$ has the following property. With **any** affine vector added, every specified output occurs at least $|S|/(2\cdot3^D)$ times on $S$. Choose the coefficients uniformly and independently, including the diagonal. For any nonzero output character and any fixed scalar linear phase, the fourth moment of its normalized exponential sum on $S$ is at most $81/|S|^2$. In fact the surviving quadruples satisfy
$$
              xx^\top+yy^\top=zz^\top+tt^\top .
$$
The image of the left matrix is exactly the span of $x,y$, including in rank one because $-1$ is not a square in $\mathbf F_3$. Likewise on the right, so each fixed $x,y$ leaves at most $9^2$ choices of $z,t$. A union bound over at most $3^{D+N}$ choices of character and linear phase shows all such sums can be made smaller than $1/(2\cdot 3^D)$, since $3^N/4^N\to0$. Fourier inversion proves the stated frequency. On the Boolean set the diagonal terms are linear and can be discarded. This is precisely the freedom of the mixed construction, even if the linear part is unknown.

Thus when $d,D$ have uniform prior bounds, choose $N_1$ and then $N_2$ sufficiently large. After restricting to the rectangle one obtains a permitted fraction
$$
                        \delta\ \ge\ 1/(4\cdot3^{d+D})             \tag{4}
$$
at every successful terminal, independent of the coloring. The fraction refers to the retained rectangle. The second-stage output estimate holds separately for each passing $x$. To invoke it one needs the local comparisons only on retained directions. Equivalently their lower comparisons are restrictions of affine maps, and their second-stage obstruction values must be restrictions of a common quadratic polynomial with the prescribed mixed coefficients. When the formal zero vertex is absent one may anchor the global lift at any passing retained vertex. The coordinate differences from that vertex still range in $\mathbf F_3$; reversing a Boolean coordinate changes the corresponding mixed signs and adds a linear term. This is the same polynomial in the original coordinates. The cochain proof uses only differences from the anchor and the corrections at the disjoint private sites. At a private site with the anchor already active, choose the correction coefficient by the same transversality to the **inactive** unramified line, since $d_i$ is ramified. No local argument at an unretained direction is needed under these comparison hypotheses.

## 6. Why the proposed supplementary sextics are insufficient

The pure first condition $P_X=\{a:(a,0)\in X_B\}$ must be distinguished from $\operatorname{pr}_1 X_B$. Locally the lower test space is $D_v=W_{B,v}+(0,Y_{0,v})$. By anti-diagonal local duality,
$$
  \dim D_v-\dim W_{B,v}
     =\dim\operatorname{pr}_1 X_{B,v}
                  -\dim(\operatorname{pr}_1 X_{B,v}\cap X_{0,v}).   \tag{5}
$$
Indeed the intersection of $W_{B,v}$ with the second axis annihilates the full first projection of $X_{B,v}$, not just its pure first part. In the split supplementary data of [C06/sextic.md](../C06/sextic.md), $P_X=X_0=U_5$ of dimension four. The further local computation in C08 reports a first projection of dimension seven. Under that calculation each such place adds **three** to the local difference in (5). For fixed global classes the Poitou–Tate dimension formula gives exactly the sum of the local changes as the increase of the ordinary-minus-dual index. Bounded dual dimension and bounded prior branch index cannot absorb arbitrarily many such changes. In particular (4) cannot currently be applied with a bounded $d$ through an arbitrarily high degree enlargement having this supplementary type.

The linear construction above remains valid for any fixed list with the stated local hypotheses. What remains open in the array application is a way to avoid this growth or satisfy its additional rows without spending one independent Boolean condition per row. The simultaneous rank requirements on the moving third output remain separate.
