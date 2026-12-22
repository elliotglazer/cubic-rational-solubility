# C23. Ordered fourth comparison through the cubic permutation module

This supplement concerns [nu.md](nu.md) §§2–10 and [packet-nu.md](packet-nu.md) §§1–2 with **two independent global signs**. The affine-cubic notation is adapted from C09/terminal.md §2, but the argument below is for the whole fourth obstruction, with a potentially nonzero dual-bottom class. We use the residual graph module and cochain conventions of middlefour.tex:415–620 and the ordered variant middlemore:ordered. All other local, graph, order, finiteness and prime hypotheses of those applications remain in force.

## 1. The precise change

Let $A=\alpha$ be the ordered character, $r=(A,\beta)^t$, and $J$ the marked skew matrix. The scalar first groups are $(\langle A,\beta\rangle,0)$ and the threefold or packet is matched through three letters with the **actual** ordered continuation of A. Use the usual common scalar identifications. Write $M$ for the fivefold residual graph, in the order (dual,middle,top), with symmetric form $[\ ,\ ]$ pairing dual and top perfectly. In the notation of middlefour.tex its top and dual have character $\nu$, its middle is ordinary. Let $b_1,b_2$ be the dual vectors characterized by
$$
                 [b_i,J e_j]=\delta_{ij}.
$$
In particular each $\langle b_i\rangle$ is stable, with character $\nu$. The marked cocycle $\eta$ has top $Jr$.

For each symmetric test S keep the usual old middle correction $\Delta$ and the ordered smaller test on $L_v\cap(e\oplus J e_2 D_v)$, with the ordinary provision on the middle cup at $r=0$. In the packet use (17) of packet.md §10 in this order. Require the first equation of middlefour:cochains **only modulo $b_1$** at places where $A_v$ is nonzero as a cohomology class. At places where $A_v=0$ require its full local solubility. In particular this latter requirement has **not** been removed when $A_v=0$, $\beta_v\ne0$ and $\nu=\chi$ locally.

The projected equation follows in the usual ordered setting directly from the smaller test. Indeed it suffices to check where $H^2(k_v,\nu)\ne0$, thus $\nu=\chi$ locally. Then $\tau_v\in D_v$ by division of the scalar first-kernel point. The division of the plane kernel vector $J e_2$ has first row $(-r^tJ e_2,\tau J e_2)$ in the coordinates of middlemore:ordered. This row belongs to the smaller test space, with the same interpretation in the packet after removing a true V component as in packet.md §10. By the adjoint connecting-homomorphism calculation of that lemma its pairing with the discrepancy measures the obstruction to continuing the plane through the next letter against $J e_2$. The scalar trial itself continues, giving exactly the projected equation for $d_S$. One can equivalently perform this calculation over the sign field and use restriction and corestriction. This argument **requires** the smaller test, including the stated division row. It does not supply that test.

The remaining assertion is that this relaxation still gives the fourth comparison and all three final symmetric controls of nu.md. The key point is that the last calculation depends on a choice of cube roots for the ordered norm. Once the omitted component is allowed, discarding the last ordered coboundary on its own would be unjustified.

## 2. The scalar normalization including one higher division

Work first with the ordinary model
$$
 E:y^2=x^3+b^2,\qquad b=t\sqrt{D_0},\qquad
 T=(0,b),\qquad D_0\in-3d_\nu k^{\times2},
$$
using $\lambda=\zeta-\zeta^2$ on the curve. Thus $b$ has sign $\chi\nu$. A different orientation of $\lambda$ only changes the common normalizations. Take $P=\lambda Q,\ Q=\lambda R$, with ordered labels $Q+jT$, so
$$
          gQ=\chi_g(Q+A_g T),\qquad
          u_j=2t/x(Q+jT),\qquad gu_j=u_{A_g+\nu_g j}.
$$
Use the usual open locus with no zero denominators, attainable by arbitrarily small translations when choosing orders. Choose cube roots $a_j^3=u_j$ and let $n=\prod_j a_j$. Define
$$
                  F(R)=-\frac{y_R-b\lambda}{y_R+b\lambda}.
$$
Then
$$
         F(R)^3=u_1/u_2,\qquad F(R+T)=\zeta^\kappa F(R)       \tag{1}
$$
for a fixed $\kappa\in\{\pm1\}$. Indeed
$$
 x(\lambda R)=-\frac{x_R^3+4b^2}{3x_R^2},\qquad
 y(\lambda R)\mp b=\left(\frac{y_R\pm b\lambda}{\lambda x_R}\right)^3
$$
by the addition law. Also $x(Q\pm T)=\mp2b(y_Q\mp b)/x_Q^2$. The quotient under translation by T is therefore a constant cube root of unity. If trivial, F would descend to Q and the divisor $(-T)-(T)$ would be principal, which it is not. Scaling over the algebraic closure makes $\kappa$ independent of t.

There are unique choices of R above Q and of $R_0$ above T satisfying
$$
              F(R)=a_1/a_2,\qquad
              F(R+R_0)/F(R)=u_2/n.                             \tag{2}
$$
The assertion for $R_0$ follows by cubing and (1), and the quotient does not depend on which R above Q was used. Translating back gives $F(R-R_0)/F(R)=n/u_1$. Consequently $F(R+j R_0)=a_{j+1}/a_{j-1}$ for each j.

Write $g a_j=\zeta^{p_{A_g+\nu_g j}(g)}a_{A_g+\nu_g j}$, so p is a cocycle in the three-sheet permutation module twisted by $\chi$. Put
$$
 w=-\kappa p,\qquad s=\sum_i w_i,\qquad y_1=\sum_i i w_i .
$$
Write $gR_0=\nu_g(R_0+\tau_g T)$ and $gR=R+A_g R_0+Y_g T$ in $E[3]$ differences. The equalities are valid at this precision since $\lambda^2=-3$. In these conventions
$$
                     \tau=s,\qquad Y=A s-y_1,                  \tag{3}
$$
where $A s$ is pointwise. To verify the second equality apply g to $F(R)=a_1/a_2$. The left side is $F(gR)^{\nu_g}$ since $b\lambda$ has sign $\nu$. The exponent on the right after removing $(a_{A_g+1}/a_{A_g-1})^{\nu_g}$ is $\nu_g(\sum i p_i-A_g\sum p_i)$. For the first equality apply the same computation at $R+R_0$, subtracting the equation at R. The new exponent on the right differs from the previous one by $-\sum p_i$, whereas the left changes by $\kappa\tau_g$. This proves (3) as a **cochain** identity. In particular $dY=-s\cup A$.

For later use, changing roots by $a_i\mapsto\zeta^{c_i^{\rm raw}}a_i$ gives $w\mapsto w+dc$, $c=-\kappa c^{\rm raw}$. Put $a=\sum c_i$, $l=\sum i c_i$. Then
$$
                     R_0\mapsto R_0+aT,\qquad R\mapsto R-lT . \tag{4}
$$
This follows immediately from (1)–(2). The arbitrary next division above R contributes just an ordinary coboundary to the third letter. In particular, with all three roots fixed one has fixed R as well, rather than merely the class of the third letter modulo multiples of $\tau$.


## 3. The global primitive

Choose
$$
 x=(d,\Delta,Sr)\in C^1(k,M),\qquad d_M x=b_1 H
$$
with $H\in Z^2(k,\nu)$. Here d denotes the dual part of x, in contrast to $d_M$ denoting a differential. This is possible by the projected equation of §1 and global degree-two injection, using sign restriction as usual. The $b_1$ coefficient of d may be taken zero. The projected coefficient is globalized with local adjustments as below by the zero opposite scalar first group of nu.md, since the adjustments are prescribed only modulo $D_v$. Put
$$
             B=[\eta\cup x],\qquad dB=-A\cup H .
$$
In the untwisted permutation module $\mathcal P=\operatorname{Map}(\mathbf F_3,\mathbf F_3)$ on the three sheets write $h(i)=i$, so $gh=\nu_g(h-A_g)$. Then
$$
                  \mathcal C=B\,1-Hh\in Z^2(k,\mathcal P).       \tag{5}
$$
The term in the differential of $Hh$ on the constant vector is $-A\cup H$, proving the assertion.

We show $\mathcal C$ is locally exact. If $A_v\ne0$ the affine action is transitive: a nontransitive subgroup on three letters fixes a sheet, making A a coboundary. Thus the local cubic is a field $L_v$. By Shapiro the obstruction belongs to $H^2(L_v,\mathbf F_3)$. If $\chi$ is locally nontrivial it stays nontrivial in this cubic and the group vanishes. Otherwise the sum map on the three sheets gives corestriction to $H^2(k_v,\mathbf F_3)$, an isomorphism by the local invariant formula. But $\sum_i\mathcal C_i=0$ identically, so the class is zero.

If $A_v=0$ in cohomology, arrange a genuine local cocycle $x_v$ with the same top and middle by the full equation. As in middlemore.tex:203–228 choose its dual part modulo scalar Kummers to make $[\eta\cup x_v]$ locally exact. At split $\chi$ and $r_v\ne0$ this is the nonzero linear functional given by $Jr_v$ against the full dual plane modulo $D_v^2$. At $r_v=0$ use the middle cup provision with locally zero top representatives. At nonsplit $\chi$ the target vanishes. These statements can be checked with coordinates centered at a fixed local sheet. For clarity, a local change of origin by j amounts to $h\mapsto h-j$ in (5), so replacing B by $B-jH$ does not affect the test where H is exact. Equivalently one can restrict to the signs before checking (5); on that subgroup A is literally zero. Use the indicated choices for the projected coefficient of x globally modulo $D_v$, and the direct local Kummer choice at the private places. The remaining projected difference with $x_v$ is a scalar Kummer and its pairing with $Jr_v$ has zero invariant by scalar duality at split places. The $b_1$ difference is arbitrary: changing $x$ to $x+b_1 u$ changes $\mathcal C$ by $-d(uh)$, since the changes in B and H are $A\cup u$ and $du$. Thus the local exactness of $[\eta\cup x_v]$ proves the required assertion for x. Where the mark itself has been normalized by a local coboundary, this calculation can first be made after sign restriction and a simultaneous change to the centered representatives. In particular for $r_v=0$ the two top representatives are zero on that subgroup and only the middle cup remains.

One can make all adjustments at the finite set of places required here. More explicitly first solve the projected equation, enlarge the prescribed places by the support of this solution, then use the Poitou–Tate tests for prescribed cosets modulo the scalar condition, with the scalar condition itself outside that set. The opposite first group is zero. At a new good unramified place outside the prescription, changes satisfying the scalar condition are unramified. Thus no additional ramified obstruction is created. At places with $A_v\ne0$ there was no restriction on the projected coefficient. Consequently Shapiro and degree-two injection over the cubic field give a fixed old cochain
$$
                          dW=\mathcal C,\qquad W\in C^1(k,\mathcal P).
                                                               \tag{6}
$$
All cochains here are fixed before the terminal norm. Include their finite supports in the old set, with unramified local data wherever the input is good and unramified.

## 4. A fourth primitive keeping the ordered Kummer

Recall the action-normalized equation of middlefour:local. For the terminal scalar and local two-letter continuation of the graph mark put $X_v=(d_v,m,JY_{\rm vec})$ with $Y_{\rm vec}=(Y,Y_\beta)^t$ and write
$$
                   d_{M\chi}X_v=C_0-s\cup\eta .               \tag{7}
$$
Here the fixed two-cochain $C_0$ has zero top. This follows also directly from the scalar equation on Y. For the global trial $X^0$ the same equation has an additional defect E supported on the dual coordinates. As in middlefour.tex the bracket with x sees only its top $Sr$ against E. Use the order with X first in the cup. The permutation modules have the dot product with the second factor untwisted. By (3),
$$
                  w\cup\mathcal C=s\cup B+Y\cup H .           \tag{8}
$$
Indeed the h term in $g\mathcal C$ is evaluated on $h-A_g$ with coefficient $\nu_g$. Choose a fixed scalar two-cochain $\Theta$ with $d\Theta=-[C_0\cup x]$. The right side is closed since the top of $C_0$ is zero, and the primitive exists by degree-three vanishing. The expression for the new test is
$$
                 \Theta+[X_v\cup x]-w\cup W .                 \tag{9}
$$
It is closed. In fact its differential on the global trial is precisely $[E\cup x]$, by (5)–(8), proving the usual fourth obstruction formula up to the common sign of changing cup order. The difference from the local continuation pairs only with $Sr$ on the dual defect. This is the same local correction as in middlefour:function since the top of x is closed and the two orders of cup on the residual dual and top interchange up to sign. The analogous calculation for the packet uses exactly its graph identity (11) of packet.md. No unknown fourth scalar coefficient appears in (9).

### Changes of roots and the last ordered coboundary

Write $b(l)$ for a graph vector with top $J e_1 l$ and other coordinates zero. With the coherent framing given by (2), the change (4) has the following effect at the precision of (7):
$$
             w\mapsto w+dc,\qquad
             X_v\mapsto X_v-a\eta-d_{M\chi}b(l).              \tag{10}
$$
The first term is the change of common first scalar basis by $1+\lambda a$, because $R_0$ changes by $aT$. The second term is exactly the coboundary from changing R by $-lT$: in the projected scalar and threefold lattices the graph vector with top $J e_1 l$ is multiplied by $\lambda$ in each projection, as in middlemore:ordered. In particular the ordered top changes by $-aA-d_{\chi\nu}l$ in agreement with (3). These are compatible choices of the frame and matching local coboundaries in both projections.

The change of (9) modulo an ordinary coboundary is
$$
       -a B + l H + c\cdot(B1-Hh)=0 .                          \tag{11}
$$
This calculation uses $d_M x=b_1 H$. It would fail if one discarded the ordered coboundary while holding w fixed. Other changes by graph coboundaries with top orthogonal to $b_1$ already pair trivially.

At the old places fix actual ordered local vectors and roots as in §2. A sufficiently close terminal vector admits corresponding local roots after the same scalar identification. More explicitly the three ratios to the prescribed roots of the norm coordinates can be chosen close to one by the cube map near one; for the finitely many embeddings this can be done equivariantly on the ratios, since the sufficiently near-one cube root is unique. Formula (2) fixes the same local choice of R through this deformation. Hence, after the compatible changes (10), the ordered third letter agrees **literally** up to an ordinary coboundary from the final division above R. That last coboundary changes X by a graph coboundary with zero top. One may also see this by lifting the near-identity point differences by the local analytic inverse to the fixed finite isogenies, at the finite precision in question. Over the sign field these choices are the ordinary Kummer coordinates. Restriction and projection give the signed assertion. The terminal construction must keep the ordered scalar continuation, as it does under the pointwise hypothesis of middlemore:ordered and packet.md §10.

With the roots and first two comparisons thus held fixed, the old-place independence proof is the subtraction of the two local pairings in middlefour.tex:544–586 and middlemore:ordered. The first plane of the divided difference is in $J e_2 D_v$ since the ordered third difference is zero. Therefore the smaller test suffices. The omitted dual coefficient of x is not used in this subtraction, since the difference of X has zero top. Any private freedom on the **other** column from the kernel torsion row likewise pairs trivially using the local projected Kummer choice of §3. At such a place the ordered roots are kept fixed, or are changed together using (10). Thus old values of (9) are known in advance, including the effects of deliberate scalings of the orders. In particular a scaling of the trace-zero vector by a base element $u$ changes w by $-\kappa\kappa_3(u)1$ and contributes the corresponding known pairing with the ordinary character $\sum_i W_i$; the latter is a character by (5). Its value need not be assumed zero.


## 5. Terminal readings and independence

Use the representatives and product prescription of nu.md §4 with all the cochains here included in the common finite normal extension. The first-choice conditions there are unchanged. The extra cochains impose no abelian prescription: the second representative is first chosen to pay the full abelianized product over the cubic, and the elementary alterations are the same commutators over the cubic as there. The fields from (5)–(6) have the same successive three-group kernels over the signs. In particular the auxiliary $o$ may use the same order-two lift. Any pre-scaling used to correct a sign or make the transfer of nu.md §10 is included both in the product prescription and in the old sum of (9), using the final observation of §4. This is done before the independent fourth alterations below.

At a representative f for a terminal prime above the fixed sheet 0 take pure extra involution on the lines, $\chi=+$ and $\nu=-$. Then $A(f)=\beta(f)=0$, the mark is zero, and the middle $\Delta(f)$ vanishes by the ordinary additive prescriptions. The projected x is unramified dual only, and vanishes on $f^2$ because the dual has negative sign. As in nu.md §7 one can compute after the unramified quadratic sign extension and divide by two. The local $X_v$ may be taken zero for the zero graph comparison on this subgroup. More generally after setting its ordered comparison through (10), any dual-only or middle change has zero pairing with x there. The fixed unramified terms give zero. The actual norm root cocycle w has inertia on sheet 0 only, with the fixed nonzero residue: the ordered prime in the cubic has valuation one, and the other sheets have valuation zero. Thus (9) at the new prime reads a common nonzero multiple of
$$
                               W_0(f^2)/2 .                     \tag{12}
$$
At $o$ the same quantity is zero. Here $W_0$ denotes evaluation at sheet zero. To avoid a dependence on the initial choice of inertia labels, the same assertion follows by restriction to the sign extension on which all sheets are fixed and applying the tame invariant formula separately to each sheet. The only ramified sheet is the distinguished degree-one one.

On $G_L$, the stabilizer of sheet 0, one has
$$
              dW_0=[\eta\cup\bar x],\qquad
                      \bar x=x\bmod b_1 .
$$
Indeed $A=0$ as a cochain there, $\eta$ takes values in $b_1^\perp$ and $\bar x$ is an honest cocycle even globally. The line action, $\eta$ and $\bar x$ all vanish on $f^2$ in the sense that the action is trivial and both values are zero. Hence (12) is unchanged by conjugation inside $G_L$, by applying this differential to products. This explains why no prescription on either a full $d_S$ or the two other entries of W is needed.

For completeness use both-positive elements $g_\alpha,g_\beta$ dual to $A,\beta$ as in nu.md §§7–10, and $z=[g_\alpha,g_\beta]$. Use the three inner words
$$
             N_1=[g_\alpha,z],\qquad
             N_2=[g_\beta,z],\qquad
             N_3=g_\alpha^3 .
$$
All lie in $G_L$ with trivial line action and zero mark. They kill first characters and all primitives of products of first characters. Their values on $\bar x$ are dual vectors, equal modulo $b_1$ to
$$
              -D_z S e_1,\qquad -D_z S e_2,\qquad
              -e_1 S_{11},
$$
respectively, with the common orientation of middlefour.tex. For the first two this follows since the value of the symmetric middle primitive on z is zero and the central action is $D_z$ on tops. For the last it is the square of the nilpotent action of $g_\alpha$ on the top. These calculations require only the quotient cocycle. In particular $D_z$ is the nonzero skew matrix from the Heisenberg action. Now $[g_\beta,N_i]\in[G_L,G_L]$ kills the line action, the mark and $\bar x$, and changes $W_0$ by a signed unit times the pairing of $J e_2$ against the displayed vector. The three resulting functionals are nonzero multiples of $S_{12},S_{22},S_{11}$. This follows also directly by comparing the two orders of multiplication in $dW_0$; the term involving $\eta(N_i)$ is zero and the dual vector is fixed on the positive subgroup. Passing to the square of the terminal representative doubles each contribution. All preceding controls have the same preservation check as in middlemore.tex:250–268, using the vanishing on the inner words of the first characters and their pair primitives. Thus one may kill the fourth tests on any subspace by these three abelian-product-preserving alterations.

The point of the argument is that **only the projection of the dual-bottom cochain paired with the unordered column enters the terminal commutators**. Ordered information about its other component is replaced by the three coordinates of the actual cubic radical. This gives no assertion at a defective place with $A_v=0$ where the full local equation fails, and no assertion if the smaller local test cannot itself be met. In particular the choice of which scalar is ordered matters.


## 6. Removing the full equation also where the ordered class vanishes

This is a **strengthening** of §§1–5. It replaces the second part of §3 by a higher-root primitive. Use the same hypothesis on the actual ordered continuation, and require only the $b_2$ projection of the dual-bottom equation everywhere. That projection was deduced in §1 from the smaller test. In particular even at $A_v=0$ the $b_1$ projection need no longer be soluble. The observation making this possible is that w, unlike an arbitrary two-letter scalar cochain, lifts to an honest Kummer at **every** root order on the same three sheets. The ordinary-cochain device is analogous to C22/terminal.md §§1–3.

### 6.1. The old higher primitive

Keep $x,H,B,\mathcal C$ of (5), solving the $b_2$ equation by degree-two injection. At private sites with zero line data make the same projected choices modulo scalar Kummers, using the usual unrestricted linear globalization with zero opposite scalar first group. No adjustment to annul the remaining degree-two classes is needed. Let $N=3^a$ and $m=N/3$. Write
$$
               \mathcal P_N=\operatorname{Map}(\mathbf F_3,\mathbf Z/N)
$$
with the same permutation action. For a sufficiently large fixed a there is a normalized cochain $W_N$ with
$$
                         dW_N=m\mathcal C .                     \tag{13}
$$
Indeed use Shapiro over L. Only finitely many places of L have a nonzero localization of the ordinary $\mathbf F_3$ class $[\mathcal C]$. At each of these places choose a so large that all its $3$-power roots of unity have order dividing m. At infinity the odd-order groups vanish. Local duality identifies the map induced by $1\mapsto m$ on degree two with the dual of $\mu_N\to\mu_3$, $\xi\mapsto\xi^m$, on local invariants. This is zero at the indicated places. Global degree-two injection for $\mathbf Z/N$ now proves (13). For this last step, global duality reduces the kernel to the everywhere locally trivial subgroup of $H^1(L,\mu_N)$. Over $L(\mu_N)$ this subgroup vanishes by Chebotarev. Fixed-field inflation gives zero as well: a class inflated from the finite cyclic cyclotomic group and locally trivial restricts to zero on a decomposition group mapping onto it, again by Chebotarev and injectivity of inflation. Take the same N for the finite list of symmetric tests.

This construction is before the terminal prime choice. Enlarge the prescribed set by the finite supports of (13) and of the fixed primitive in §4. At added good unramified places use the earlier unramified local conditions and actual comparisons, choosing the ordered vectors from those local lifts. For clarity, when the preliminary scalar length-two lift is already fixed, its unramified restriction is locally Kummer; realize that restriction with actual points and compatible first divisions. At such good places the entire local first and higher Kummer conditions are unramified. Thus the unramified fixed lifts (including the symmetric trial where needed) admit the indicated comparisons by local lifting. These added places require no extra test on unramified local freedom. Require the prescribed balls for the norm plane to be small enough for the high Kummer classes, all finite identifications and the abelian conductor in the enlarged prime prescription. These are finite choices after N is fixed. They impose no distribution assertion beyond the terminal norm theorem. One may equivalently include the fixed cochain supports before the preliminary second-letter arrangement when they are known at that stage.

### 6.2. The scaled test and the old orders

Fix $N$-th roots of the $u_i$ used in §2, compatibly with the chosen cube roots. Their Kummer cocycle multiplied by $-\kappa$ is denoted by $w_N$, in $\mathcal P_N\otimes\mu_N$, so its image under the m-th power on the root coefficient and reduction on entries is w. Equivalently it is the three-sheet Kummer with values in $\mu_N$ whose coordinatewise m-th power is w. Use the natural inclusion $\iota:\mu_3\hookrightarrow\mu_N$. By (13) the scaled local fourth expression is
$$
              \iota\bigl(\Theta+[X_v\cup x]\bigr)
                            - w_N\cup W_N .                     \tag{14}
$$
Here only w and W use the high roots. In particular no lift of A, $\beta$, Y or x to a higher ordinary character is being assumed. Since $w_N\cup m\mathcal C=\iota(w\cup\mathcal C)$, the differential on the global trial is exactly $\iota([E\cup x])$. The same local correction and reciprocity argument as §4 gives the original fourth invariant in $\frac13\mathbf Z/\mathbf Z$ by summing (14), since inclusion in the multiplicative group preserves the Brauer invariant.

The higher roots introduce no choice ambiguity. A change $w_N\mapsto w_N+dc_N$ changes the last term by $c_N\cdot m\mathcal C$ modulo a coboundary. This is precisely the inclusion of the last term of (11) for the corresponding cube-root change c. Thus (10)–(11) still cancel. The old comparison with literally known R uses the higher roots just as in §4, by taking the balls sufficiently small. The transfer by base scaling now uses the known ordinary $\mathbf Z/N$ character $\sum_i (W_N)_i$, and its old contribution is retained.

### 6.3. Abelian product and the last digit

On the stabilizer of the distinguished sheet,
$$
              d (W_N)_0=m [\eta\cup\bar x].
$$
In particular $(W_N)_0\bmod m$ is an ordinary character over L. Keep the **full** finite normal quotient for (13), including its higher three-parts, in the product theorem. The section §5 argument proves that the local reading is the same nonzero orientation factor times
$$
                            (W_N)_0(f^2)/2                      \tag{15}
$$
in $\mathbf Z/N$, identified with $\tfrac1N\mathbf Z/\mathbf Z$ by the ordinary local reciprocity convention. The factor is the unit coming from the sheet valuation and the sign in the definition of $w_N$. No local inclusion of all N-th roots of unity is needed: evaluating an unramified $\mathbf Z/N$ character on the Kummer of a uniformizer gives its Frobenius value up to the fixed choice of reciprocity. The conjugation check works unchanged since both the differential and its conjugation terms are multiplied by m.

Choose the two representatives satisfying the **whole required product in the abelianization over L**. The projection to the old quotient is precisely the earlier product since the same vector choices and all their scalings are used. If the old representatives have already been chosen, the kernel of the new quotient map surjects onto the kernel on abelianizations, because commutators lift. Thus their product can be corrected in the full abelianization without changing the old representatives. This is the higher-Artin observation of C22/terminal.md §3. In the direct choice of nu.md §4 one simply pays the full product on the second representative and makes all further alterations in the commutator subgroup over L. None of these claims asserts an order-N Artin vanishing.

The sum of prescribed terms of (14), including (15), is now known to lie in the subgroup of order three. Indeed multiplying by three leaves just the evaluation of the ordinary character $(W_N)_0\bmod m$ on the normalized ordered plane idèle, by the local Shapiro formula. The fixed old local entries and the two prime ideals have exactly the prescribed abelianized product. Equivalently this is the reciprocity identity for the high Kummer w paired with $W_N\bmod m$. Thus the sum multiplied by three is zero already at the representative stage, before an actual global prime is chosen. The three commutators of §5 alter (15) by m times the same independent functionals on S. They have zero effect on the full abelianized product. They therefore cancel **the entire remaining sum** in every symmetric direction. Select the actual norm after these simultaneous alterations.

This proves the announced strengthening under the two-sign terminal assumptions. One still needs the ordered smaller local test itself, the ordinary third-letter hypotheses, and ordered **actual** scalar control through the first division, with the same scalar continuation in the comparison. In particular the argument does not permit an uncontrolled global third-letter shift on that column. No distribution of a new residue symbol at a prime of polynomial values was used.

### 6.4. Finite checks

[permutation-check.py](permutation-check.py) and [its log](permutation-check.txt) test the scalar rational-function and translation identities at 22,428 nondegenerate finite-field points and the kernel framing at 19,116 choices of kernel division. They check 2,916 signed modular instances of (8), (11) and the moment change. They do not test the degree-two or prime assertions.


### 6.5. Keeping the actual ordered third continuation

Here is one explicit check on the order assumption, due to C13. Suppose $J e_2D_v\subset\Pi_v$ pointwise, with the corresponding harmless V change in the packet, and **every locally admissible matrix plane in $Fr$ is the plane of a global first B row**. This is the matrix property of the graph in packet-nu.md §1 and the indicated graphs in C13/direct.md. Start with the actual ordered continuation, with the local cubics and roots matched as in §§2,4. The unadjusted third discrepancy in the plane belongs locally to $\Pi_v$: its ordered entry is zero up to the kernel division coboundary, and the other entry is in $J e_2D_v$. If one uses the middlelocal:PT formulation permitting global changes of the scalar third letters by a matrix times r, the resulting successful correction has plane $J M r$. Its local membership in $\Pi_v$ follows by subtracting the unadjusted discrepancy from the successful one. Thus it is the plane of a global first B row. Subtract $\lambda^2$ times this row from the three-letter comparison and revert the scalar matrix changes. The middle is free and all local Kummer conditions persist. This recovers the actual ordered continuation literally, which is the input used in (7)–(14). The alternative fixed-column formulation in packet.md §10 gives the same result.
