# The fixed lower comparison from the first cubic alone

Use [affine.md](affine.md) and [C06/affine.md](../C06/affine.md). This is a proposed conditional construction. It removes the need to choose a nonabelian lifted Frobenius at the last prime of the second cubic **in this lower variation**. It needs the old and moving upper rank conditions, the local hypotheses below, and the full-family branch comparison. In particular it does not ensure the companion Cassels–Tate row or select the fresh factors of the third cubic.

Use
$$
 E=L_wL_\gamma,\quad L=L_y,\quad y=\gamma-w,\quad K=k(\zeta),
 \qquad \mu=[-2H/3],\quad c=[H/P],\quad M=[GHP].
$$
Keep $w,\gamma$ independent. The scalar pair of $\mu_*$ is already solved with $X_\mu=\langle\mu_*\rangle,\ Y_\mu=\langle y\rangle$ as in affine §6. The test $(r,t)$ pairs with the branch entries by $t\cup p+r\cup q$, where the variation of the two differentials is $\Delta c\cup w,\Delta c\cup\gamma$, respectively. Use the local upper profiles and coefficient identifications of C08/result.md.

## 1. A relaxed ordinary space and cuts independent of its definition

Fix a finite set $V$ of sites where the literal three-division scalar comparisons of $H$ are to be transported precisely. It may contain all current old places and is fixed before the extra cuts in this section. Define
$$
 \mathcal R=\{\rho\in H^1(k,\mathbf F_3):
            \rho_v\in Y(\mu_{*,v})\ \text{for }v\notin V\}.
$$
This is finite. It is unchanged by imposing additional conditions on the second and third cubics. In particular, at a new good site it requires only unramifiedness. Use $S\supset V$ containing the ramification and support sites, and enlarge it further as the fixed cuts and rank preparations are made. Let $A_S$ be the ordinary characters unramified off $S$ and $C=\langle w,\gamma\rangle$. Thus $\mathcal R\subseteq A_S$. Write $\mathcal D_S$ for the relevant fixed test space of reverselower:test, or any fixed subspace of it. The condition needed for this approach is
$$
 \big\{(r,t)\in\mathcal D_S:\
        r\in\mathcal R+C,\quad t+r\in C\big\}
                \ \subseteq\ C^2.                                   \tag{1}
$$

Here is a preparation for (1). Suppose the previously protected finite ordinary space $B$ includes $C$, and that a pair in $\mathcal D_S$ with $r\in B,\ t+r\in C$ necessarily belongs to $C^2$, by restrictions at previously fixed sites. Any subsequent rank enlargement of the protected list must preserve the exclusion below or be arranged afterwards. For each $\rho\in(\mathcal R+C)\setminus B$, choose a fresh good split prime with zero readings on $B$, nonzero reading on $\rho$, zero on $u,U$ and the desired previously protected sign list, and $\mu_*\ne0$ unramified. This uses sign independence of $\mu_*$ from those zero readings, for instance via the distinguished inert site $\mathfrak h$ of C06/affine §1. If the protected subspace has been enlarged by signs which are not zero at $\mathfrak h$, the independence must be checked separately. The number of required primes is finite and one may instead kill a basis successively. Use distinct rational characteristics and absolute degree one. At each take a type $P$ profile with $w=\gamma=u=U=0$ and $T=M_0=c$ a ramified line. This uses $H$ very deep of order divisible by three and $P$ less deep of positive order prime to three, as in C06/affine §3. For an unramified $r=\rho$, membership of the first test coordinate in the ordinary branch projection forces $r=0$ there. This contradicts the prescription. The new site imposes no change to $\mathcal R$, so these exclusions persist. Both older scalar and branch ranks may still need cutting after these new sites; use the construction **before** the final simultaneous cuts.

In the basic lists of C06/affine §4, the required exclusion on $B$ is as follows. At the $r_H$ inert $H$-only sites, the first coordinate vanishes, so all coefficients of the common $\psi_i$ must vanish. The corrected $F_l$ have zero evaluations there. Each of the remaining $\psi_0,\eta,F_l$ has a private type $G$ ramification, whereas the first branch projection there is unramified. Their coefficients therefore vanish independently. This proves the required exclusion for these lists. Additional ordinary candidates using such a private site obey the same argument. The inclusion $t+r\in C$ then deals with the second coordinate. This verification concerns the final fixed tests, including the conditions at the inert $H$-only sites.

## 2. The linear freedom of the local changes

At auxiliary places split in $EK$, the first-input change will give two valuations $s_v,t_v\in\mathbf F_3$, for the primitive of $w$ and the primitive of $\gamma$ respectively. Regard
$$
 S_1=\sum s_v\,\operatorname{ev}_v,\qquad S_2=\sum t_v\,\operatorname{ev}_v
$$
as linear functionals on $A_S$, with the common local invariant convention absorbed into each evaluation. The reachable pairs will be
$$
        S_1|_C=S_2|_C=0,\qquad (S_2-S_1)|_{\mathcal R}=0.           \tag{2}
$$
Their effect on the lower tests is
$$
                         S_1(t)+S_2(r).                            \tag{3}
$$
Indeed, abstractly the joint annihilator of these expressions consists of the tests $r\in\mathcal R+C,\ r+t\in C$. To see it, set $S_2=S_1$ first and then vary $S_2-S_1$ through the annihilator of $\mathcal R+C$. Under (1) we obtain every functional on $\mathcal D_S$ annihilating $\mathcal D_S\cap C^2$. Equally, one may arrange all choices of (2) on the fixed ambient $A_S$ and only afterwards restrict to any subspace satisfying (1). This latter observation is useful when the surviving tests depend on terminal ranks.

Realize a basis of $(A_S/C)^\vee$ by auxiliary primes split in $EK$ by Chebotarev. They may have $u=U=0$, $\mu_*\ne0$, subject to the same sign independence, by using the independent sign evaluations. Choose $H$ close to a scalar root with order divisible by three and $P$ a unit with $G$ also a unit, so $c=M=T=M_0$ is unramified. No such auxiliary site belongs to $S$ in the definition of $A_S$, and no test may acquire new inertia there. The only new residue requirements on a primitive over $E$ will be at these sites. The number of primes is fixed before the final input.

## 3. Construction of an individual row

For each pair (2) construct **one** row with its own new split degree-one prime $p$, in addition to the baseline. Use distinct rational primes, and write $\sigma_v\in\operatorname{Gal}(E/k)$ for the element with $w(\sigma_v)=s_v,\gamma(\sigma_v)=t_v$, up to a common sign depending on the indexing of lifted primes. Choose a prime $\mathfrak l_v$ of $E$ over each auxiliary $v$. Seek a generator $\alpha\in E^\times$ with
$$
   (\alpha)=\mathfrak p\prod_{v\ {\rm aux}}
                           (\sigma_v\mathfrak l_v)/\mathfrak l_v      \tag{4}
$$
where $\mathfrak p\mid p$ has degree one, with $\alpha\simeq1$ at all places over $S$. At the auxiliary sites require local components with exactly the indicated valuations and $N_{E/k}\alpha\simeq1$ there. More explicitly use the local tuple $(\sigma_v-1)\beta_v$ in multiplicative notation, where $\beta_v$ has one uniformizer component and all others one. If additional old sites needed for other rows are to be included, take them into the near-one prescriptions whenever they have already been selected.

Take a conjugate-stable ray field over $E$. The desired class of $\mathfrak p$ is the inverse of the Artin images of the specified tuples, including the uniformizer factors. This follows directly from the idelic description of a principal divisor with prescribed local approximations. Each tuple has Artin image of the form $(\sigma_v-1)b_v$ and lifts to a commutator over $k$. The product therefore fixes **every** abelian extension over $k$. Require $p$ to split on $A_S$ and $EK$, with $u=U=0$, zero on previously required sign tests, and $\mu_*\ne0$. The sign evaluations are independent of this ray except for their indicated linear dependencies: the Kummer extension of nonzero sign classes over $K$ has the inversion action, whereas $E/k$ has odd degree and the ray is abelian over $E$. In particular a sign direction cannot occur in the compositum of the ray with $EK$: over $E$ its extension with the involution would have nonabelian group. One can equivalently work with the maximal 3-primary ray quotient and raise the local prescription and divisor to an exponent one modulo three clearing the prime-to-three part. For (4) itself use the full ray and note that the commutator kills any common quadratic data. Thus these prescriptions are possible by Chebotarev at the chosen lift. The argument needs the stated sign independence if the protected list is enlarged.

Put $d=N_{E/k}\alpha$. Its only valuation is one at $p$, and its old and auxiliary local classes are zero. The weighted-root cochains $\pi^0(w),\pi^0(\gamma)$ from the two intermediate norms satisfy
$$
 d_{\rm coh}\pi^0(w)=d\cup w,\qquad
 d_{\rm coh}\pi^0(\gamma)=d\cup\gamma .
$$
At $S$ with the root offsets $j$ they have values $jw,j\gamma$ on restriction to $K$, as in C08/result.md. At the auxiliary sites their inertia coefficients are $s_v,t_v$ respectively, using the orientation of (4) giving these signs. This is the weighted-sum calculation on the valuations in that formula. At all other sites outside $S,p$ the changes are unramified. They are global sign cochains. The scalar groups for $\mu_*+d$ retain (4) of affine.md by the single private prime argument. The assumption on $p$ needed there for the ordinary direction is automatic since $y\in C$.

### Correcting the scalar lift independently

The ordinary three-division cochain of the first scalar family would change by $\pi^0(\gamma)-\pi^0(w)$. At the auxiliary sites this need not be unramified. Only for the scalar lift add a global sign character $\eta$ with
$$
 \eta_v=0\ (v\in V),\qquad
 \eta_v\in X(\mu_{*,v})\ (v\notin V\text{ and not auxiliary}),\qquad
 v(\eta)=s_v-t_v\pmod 3\ (v\ {\rm auxiliary}).                    \tag{5}
$$
For the second condition use the original local groups, in particular the unramified one at $p$. The obstruction to (5) by Poitou–Tate is exactly the functional $(S_1-S_2)|_{\mathcal R}$. This follows by pairing the prescribed local changes with the annihilator of the strict conditions at $V$ and the scalar sign conditions elsewhere. Thus (2) suffices. At $p$ correct the resulting cochain by one further multiple of $d$ to put the local character on the line $\mu_*+d$; the two lines $d$ and $\mu_*+d$ are transverse. This does not affect any other old or auxiliary place. The lift is then globally three-Selmer, hence actual by affine §2. At $V$ it compares precisely with the baseline. At newly added type $P$ cuts and auxiliary primes only a local unramified change of the scalar lift is allowed. At those places $y=0,\mu_*\ne0$ and the first inputs can approach the prescribed roots by affine §3. The entire construction is carried out for each pair (2) separately. There is no need to sum these corrections in the global scalar family.

**Do not** include $\eta$ in the branch cochains. They are separate lifting problems. This is what retains both controls in (3) despite having only one variable input.

## 4. Comparison and ordering relative to the quadratic family

Choose the reference and row branch cochains at the **same** final value of $P$, using the raw changes $\pi^0(w),\pi^0(\gamma)$. They are cochains for the difference of the branch obstruction problems. They need not themselves be locally Selmer. Pair against fixed ordinary tests unramified away from $S$. Assume the local lower comparisons at $V$ have the ordinary root transport of C08/result.md: changes $jw,j\gamma$ on the two entries, with the omitted change cancelling the paired root offsets as in that note. This can be imposed on any finite list where the actual input directions are close with coherent roots. At the added type $P$ cuts in §1, any deck offset changing the paired lower term by a multiple of $M$ is absorbed by the omitted line $M_0=M$. The same is true at the auxiliary unramified sites, where all entries can be chosen unramified. At the new row's private $p$ take $H$ deep and $P$ a unit giving $c_*(p)\ne0$. The old evaluations are zero there. The torsion line $M_0=T=c$ gives the required local comparisons, and the private sign class $d$ excludes any new inertia of either coordinate of the test by reciprocity and transversality. Any other row's private primes are treated by unramified choices when inactive. At the inert final $P$ prime both ordinary coordinates of the fixed tests vanish. At fresh $G$ sites the calculation of C08/result.md applies to unramified test coordinates.

Subtracting the two formulas of reverselower:functional leaves precisely (3), up to a common unit, from the auxiliary places. In particular the possible functional changes are independent of the final $P$-prime lift. No variation in its nonabelian Frobenius was used. This comparison needs the old local equality and unramified support hypotheses just stated. If some moving $G$-ramified tests survive, the argument is not yet applicable to them.

For each of these finitely many rows, prepare a separate Boolean family of affine §§4–7, taking the row's scalar label as its new baseline. On $V$ the target last coordinates in affine §7 may be those of the **original** baseline rather than the new row baseline, since its scalar three-division classes have just been corrected to agree. In that case the change only translates the affine constant of $J^H$. The target tuple of local discrepancies belongs to the sum of the local scalar groups. Retain all vertices with the requested last coordinates. The possible row values of (3) are unchanged on the retained vertices because their changes now have no auxiliary valuations. If the fixed tests, the baseline upper ranks and the full Boolean branch hypotheses hold as in affine §5, the row with zero fixed functional has an actual lift on some retained vertex irrespective of the unknown final $P$ column. One requires sufficiently many acceptable third-cubic choices for that row and the vertices to which this argument is applied. The construction neither proves that analytic selection nor supplies the separate companion row.


## 5. The companion row with an unknown change of ordinary basis

This section uses case B, so $\gamma$ is in the ordinary companion group everywhere. Keep the $\psi_i,F_l$ of C06/affine §4 including the subtraction of $\psi_1$ from each raw common probe. Write $\mathcal F=\langle F_l\rangle$. Require $u=U=w=\gamma=0$ at the private sites of the raw common probes and of the common $\psi_i$, as in that note. Use a slightly different pair of private sites for $\eta$:

* At the first site, take $w=\gamma=u=0,\ U\ne0$ unramified, of type $P$, with $T=c$ ramified and $\eta$ on that line.
* At the second site use type $G$, again with $w=\gamma=u=0,\ U\ne0$ unramified, $T$ ramified and $\eta$ on its line. Use the opposite nonzero readings of $U,\mu$ forced by the first site as in C06/affine. Require the restrictions of the other probes zero there.

The second site still excludes $\eta$ from $e$, and the first excludes it from $0$. Its reading at the last $P$ prime is zero by reciprocity with $c$. In particular the preceding rank calculation is unchanged. At the first private site an ordinary branch vector of first coordinate zero has second coordinate zero. Indeed the local opposite columns $(c,0),(U,c)$ give by duality that this second coordinate annihilates both $c$ and $U$, independent local sign classes. Hence a test $(r,t)\in\mathcal D_S$ with $r\in C$ cannot have $t$ equal to a nonzero multiple of $\eta$ modulo $C$: the omitted line $c+U$ is different from the line of $\eta$. In this statement $C$ vanishes at the site.

For the linear assertion of §2 we may therefore prescribe **also** $S_1(\eta)$ freely. Indeed in the putative dependence the pair satisfies $r\in\mathcal R+C,\ r+t+l\eta\in C$ for some $l$. The cuts of §1 forced that such a first coordinate $r$ belongs to $C$, independently of the second coordinate. The first private site now gives $l=0$. This proves independence of the additional prescription. Include the two private sites with $U\ne0$ among the exact transport sites in $V$ before making those cuts.

### A fixed primitive

Fix $N$ with
$$
                    dN=(u+U)\cup\gamma .                           \tag{6}
$$
It exists since the two twists $M_0,T$ have the same local ordinary first class $\gamma$, and $M_0-T=u+U$; equivalently require the known local vanishing of this fixed cup and use Brauer injectivity. Take all its extra ramification into the old set **before** choosing the probes. At the private sites of the raw common probes and the $\psi_i$ require $N=0$ locally. This is consistent with their sign and ordinary ray conditions. Over $K$, choose the two first readings of $u+U,\gamma$ independently (they have opposite eigensigns and are nonzero), and use their commutator to adjust the central $N$-reading without changing any first readings. Chebotarev supplies these sites, since the two first readings vanish on their chosen Frobenius and $N$ is unramified there. This argument applies in the independent $u,U$ case treated here. If $u+U$ vanishes globally one may simply take $N=0$. Include the full fixed $N$-ramification in the conditions where each of $\eta,F_l$ vanishes. Later cuts keep these ordinary probes zero at all additional nontrivial old profiles, except for the private data just specified. Their values at the norm slots are zero after the indicated common-probe subtractions. At auxiliary sites in §2 they may have arbitrary unramified values.

Choose global branch cochains $p,q$ solving the differential equations with no local condition yet. Define
$$
                   n=N-p-wc,\qquad
                   b_T=-k_*+n.
$$
The product $wc$ is pointwise. The cochain identities of reversebridge give
$$
         dn=u\cup\gamma+w\cup c,\qquad
         db_T=-T\cup\gamma,                                      \tag{7}
$$
since $dp=c\cup w+U\cup\gamma$ and $dk_*=M\cup\gamma+w\cup c$. The sign of the companion coordinate is that of the omitted-axis lift in reversebridge:axiscochains. In fact $b_T=b_0+N$ identically. All terms except the eliminated paired part of $b_T$ use only the fixed classes and $c$.

### A formal row before the moving evaluations are known

For $\rho\in\langle\eta\rangle+\mathcal F$, define
$$
          J_T(\rho)=\sum_v\operatorname{inv}_v
                                  \rho\cup(n-n_v).                 \tag{8}
$$
Use $n_v=0$ at the private places of these probes including the private $\psi_1$ site, since there $u=w=0$. At other fixed old nontrivial sites and all $H,P$ norm slots the probes vanish, so any primitive of the right side of (7) may be used. At remaining places the right side is unramified, and take any unramified primitive. An unramified two-cocycle has an unramified primitive since the unramified quotient has cohomological dimension one at three. This convention includes moving $G$ primes, where $c=\gamma=0$; one may take $n_v=0$ there. It also includes the auxiliary primes. The value of (8) is independent of these choices and of global character changes to $n$, and is defined even when $\rho$ is not in the final companion group. In particular it is independent of the choice of representatives producing the fresh $G$ primes, with $c$ fixed and the indicated common old profiles. At the other private primes of the first-input family the probes vanish by the zero readings prescribed in affine.md.

Whenever $\rho$ belongs to the final companion group and vanishes at the moving $G$ slots, (8) is its primary pairing against $\gamma$, up to a fixed unit. For at each private place $u=w=0$, both exchanged twists are the companion itself, so $-k_*$ is a local actual lift with the required top by adding the two local Kummer points. At remaining good unramified sites the paired cochains and the difference with a local actual companion lift can be taken unramified, by good reduction and the unramified first cocycles. At the other sites the test vanishes. This proves the assertion by the primary cochain pairing applied to $b_T$. No separate lifting hypothesis on the companion is being made.

For each $F\in\mathcal F$ one has the test $(0,F)\in\mathcal D_S$ and
$$
                         J_T(F)=-\mathcal P(0,F).                  \tag{9}
$$
Indeed at the private sites of $F$, including those used for the subtraction, $\gamma=w=u=U=0$. The local sign cochain $N$ is zero there. In reverselower:functional one may use $p_v=q_v=0$ and the actual local omitted entry $-k_*$, since the exchanged labels agree with $M_0=T$ and the top is zero. Here $F$ lies on the common ordinary line, so gives the stated test. At moving $G$ sites an unramified $F$ is allowed as the second branch coordinate even if it fails the omitted ordinary condition. Use unramified local branch lifts as in C08/result.md, with the omitted-axis and paired offsets absorbed there. At these and every remaining good site both $N$ and $wc$ are unramified, and the two invariant contributions in (9) cancel by (8) and $n=N-p-wc$. Every other test value is zero. This verifies (9) **without** assuming that $F$ separately survives the moving $G$ evaluations.

Finally, between the reference row and §3 the change of $n$ is $-\pi^0(w)-wd$. At the old private places the changes vanish, as $d=0,\ w=0$ there. The change at the new private $p$ does not contribute, and the only remaining invariants are the negatives of the auxiliary $w$-weights. Thus (8) changes by $-S_1(\rho)$. The further Boolean changes have no such weights and do not change the formal row. By the independent prescription above, one can impose simultaneously
$$
                       \mathcal P|_{\mathcal D_S}=0,\qquad
                       J_T(\eta)\ne0.                              \tag{10}
$$
As before this presupposes the automatic constant rows of the first equation. Equations (9)–(10) imply that **every** surviving $\eta+F$, with $F\in\mathcal F$, has nonzero companion pairing against $\gamma$. More generally any nonzero coefficient on $\eta$ suffices. This avoids predicting which linear combination with the common probes will be left by the third output.

If the upper ranks give $X_T=\langle T,c\rangle$, $Y_T=\langle\gamma,\eta+F\rangle$, this primary form is nondegenerate. The usual square-order comparison then annihilates the sign kernel on Sha, so $c$ is Kummer under the elliptic finiteness assumption. If the ordinary group is larger, (10) gives only a single symplectic pair and does not by itself suffice.
