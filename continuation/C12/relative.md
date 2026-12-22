# C12. Reducing the remaining comparison to the mixed threefold alone

Use the fixed final field and the single twist of [support.md](support.md) and [gluing.md](gluing.md), with their hypotheses. The following sharpens the sufficient criterion (14). We use the geometric direction data in support.md §2, with the inverse functions chosen on the direction cover **before** specializing any old places. The notation $\mathcal K_w$ is that of gluing.md §2. As there, work over $K=k(\zeta)$ for the calculation, so the first residual modules are constant. Use the signs of paper/mastersetup.tex for descent. The factor denoted $W$ here is $W_*$ there.

## 1. A coherent choice of two divisions

There are fixed **global actual elliptic** length-two cocycles $R_E=(R_+,R_-)$, reducing to the chosen pair $x_+,x_-$, with this property. At every place $w$ there are local actual mixed length-two cocycles $R_{W,w}$ reducing to $X_W$ such that
$$
                          p(R_E,R_{W,w})=\eta                         \tag{15}
$$
as cocycles. Here $p$ is the map of gluing.md (12).

To prove this first consider $E_a:y(y+a)=x^3$. Write $A_0=(0,0)$. The function $y$ has divisor $3(A_0)-3(O)$. Thus $y\circ\lambda$ has a rational cube root $g_a$: the degree-zero divisor $\lambda^*((A_0)-(O))$ is principal by $\lambda^\dagger=-\lambda$ and $\lambda A_0=0$. For the rationality and the constant, normalize the function at $O$, with parameter $x/y$. There $y$ has leading coefficient one and $g_a$ must have leading coefficient the reciprocal of the tangent multiplier of $\lambda$. This normalization is rational and gives $g_a^3=y\circ\lambda$. Translation by $A_0$ acts on $g_a$ by a primitive cube root, since otherwise it descends through $\lambda$ and $y$ is a cube. Under $(x,y,a)\mapsto(d^2x,d^3y,d^3a)$, the normalized root is multiplied by $d$, hence the translation character is the same on both models. In making this assertion the two $\lambda$-actions on the models agree: the conjugation of the coefficients and the conjugation of the deck generator each invert the cubic root. Orient the generators on the two targets compatibly as in result.md §1, so translation by the two elliptic components of $Q$ gives the same character. Equivalently, this equality is exactly what the common Kummer sign for the two $[y]$-coordinates means. If necessary negate one model and its generator together.

Over the function field of the direction cover the geometric cobounding point on the common variety has image $(\widehat P_+,\widehat P_-,\widehat P_W)$ in $J'$. Thus $\lambda\widehat P_\pm=P_\pm$ are the elliptic points used in support.md §2. The ambiguity in the common lift projects to a multiple of $Q$, so the ratio
$$
        \rho_{\rm geo}=g_+(\widehat P_+)/g_-(\widehat P_-)
$$
is independent of that ambiguity. Its cube is $Y_+/Y_-$, with $Y_\pm$ the two actual elliptic $y$-coordinates. This ratio of coordinates has the following **exact** expressions on the input charts of result.md:
$$
 \begin{array}{c|cc}
 &\alpha^3& Y_+/Y_-\\ \hline
 \epsilon=+1&B/\bar B&\alpha^3(s/\bar s)^3\\
 \epsilon=-1&-B^2&\alpha^3\big(N(u)N(s)/\bar x\big)^3 .
 \end{array}                                                         \tag{16}
$$
In the second row $u=lD$, and the negative conjugate point has coordinate $-\bar x^3/\bar y$, giving (16) by (4). Denote by $R_{\rm par}$ the expression cubed in the last column after the factor $\alpha^3$. On the geometric inverse we can and do take $\alpha=\rho_{\rm geo}/R_{\rm par}$ **once**. It lies in the algebraic closure of the constant field by (16). This step fixes the otherwise possibly different cube-root choices at the old places.

For the final specialized global points choose divisions $\widehat P_\pm$ whose $g$-ratio is $\alpha R_{\rm par}$. There are precisely three choices, related by simultaneous translation. Take any further divisions and their coboundaries to obtain $R_E$. At the original old places, use fixed prolongations to the algebraic closure of constants and the coherent inverse in support.md. Under the nearby twist identification, the specialized ratios approximate the geometric ones. Simultaneous scaling cancels from the ratio. Since the division maps are étale and the old points avoid the deleted sets, the chosen global divisions differ from the nearby continuations of the two geometric divisions by **the same** translation $j_w\in\mathbf F_3$. Indeed both ratios have the same cube after continuation and are arbitrarily close to the same nonzero value, so coincide. All comparisons take place above the chosen old directions separately, including every split copy in the final extension. The labels of a continued division cocycle are unchanged under the local twist identification after a sufficiently small perturbation: choose a small open subgroup of the local points and take the unique near-zero successive divisions of the increment inside a sufficiently small neighborhood. This is valid even above three in characteristic zero.

The geometric common point has a further lift through $J'\to B_{\rm common}$ as in gluing.md §3, giving (15) for geometric elliptic and mixed representatives. The comparison just proved changes the two lower elliptic representatives by the bottom Kummer of $j_w$ times both generators, since any final division ambiguity is in the constant first kernel. Their contraction against $Q$ therefore changes by $j_w((\tau+\psi)+(\tau-\psi))=2j_w\tau$, up to the uniform overall sign. This lies in $e\cdot\mathcal K_w(W)$ by (11), so it is canceled by a bottom actual mixed Kummer. This proves (15) at the original old places.

At other places with unramified twist and good reduction the elliptic differences lie in the unramified lines and $e\cdot\mathcal K_w(W)$ contains the whole unramified line. At a fresh ramified prime the two elliptic lines are generated by $\tau\pm\psi$. The projection $e\cdot\mathcal K_w(W)$ contains $\tau,b_0,\gamma$ by (11) and symmetry. It contains $\psi$ as well: (5)–(6) give either $\psi=0$ or $b_0=\pm\psi$ locally. Thus either elliptic bottom discrepancy can be canceled there. Use the local common Kummer of support.md and gluing.md §3 to start the comparison at these places. At infinity there is no odd-primary obstruction. This finishes (15).


## 2. Projected Selmer conditions

Put $P=\langle r,t\rangle=e^\perp$ in the mixed residual module $M_W$, and use the orthogonal projections with respect to $\operatorname{diag}(1,-1,1)$. Let $S$ denote the full first Selmer group of $W/K$ and $U$ its first torsion Kummers. Use the **projected local conditions**
$$
 \begin{split}
 S_P&=\{Y\in H^1(K,P):Y_w\in\operatorname{pr}_P\mathcal K_w(W)
                      \text{ for every }w\},\\
 S_e&=\{d\in H^1(K,\mathbf F_3):d_w\in e\cdot\mathcal K_w(W)
                      \text{ for every }w\}.
 \end{split}
$$
Use the natural residual signs for $S,S_P$ and the scalar signs for $S_e$; in particular $e$ has sign $-\epsilon$, so $d\in S_e^\epsilon$ gives $d e$ of sign minus. We have
$$
 \operatorname{pr}_P S^+=S_P^+\quad\Longrightarrow\quad
                           e\cdot S^-=S_e^\epsilon.                  \tag{17}
$$
Here and below an equality of spaces denotes surjectivity or equality of actual images as written.

Indeed for $d\in S_e^\epsilon$ choose $p_w$ with $d_we+p_w\in\mathcal K_w(W)$, unramified at almost all places. Average to give the tuple $p_w$ sign minus. To find a global $p$ in these cosets modulo
$L_w=\mathcal K_w(W)\cap H^1(K_w,P)$, the dual Poitou–Tate tests are the $Y\in S_P$. This follows from $L_w^\perp=\operatorname{pr}_P\mathcal K_w(W)$ by exact local Kummer self-duality over $K$, using paper/mastersetup.tex, subsections “The lattice and its signs” and “The trace convention.” One can use a finite set with all old and twist ramification and all primes above three, imposing unramified conditions elsewhere. After identifying $\mathbf F_3$ with $\mu_3$, conjugation negates the scalar invariant sum from two residual arguments, so only $Y$ of sign plus matters. By the hypothesis write $Y+z_1e\in S^+$. The test sum of the cups of $p_w$ with $Y$ equals minus that of $d_we$ with $z_1e$, and the latter is zero by reciprocity. Thus global $p$ exists, and averaging gives sign minus. This proves (17).

If $X_W$ is globally Kummer, use the fixed $R_E$ of §1 and any actual global length-two mixed lift $R_W$. By (15) and (12),
$$
                  d=(\eta-p(R_E,R_W))/z\in S_e.                      \tag{18}
$$
This improves the larger scalar condition $S_\Sigma$ of (14). As in gluing.md §3, the obstruction modulo $\mathcal D$ has scalar sign $\epsilon$. Thus (17) lets us test it using the actual $e$-projection of the **opposite** first mixed Selmer.

## 3. An automatic part of the mixed primary row

On these same twists, with no Sha assumption, the primary pairing of $X_W$ with every pure $e$-Selmer class vanishes. Moreover the pairing factors through the projection of the test to $P$.

To see this take any continuous global **cochain** lift $R_W^0$ of $X_W$ through length two. Correct its bottom $e$-coordinate pointwise to arrange
$$
                             p(R_E,R_W^0)=\eta .
$$
This uses (12) and equality of the middles. The differential $\partial R_W^0$ belongs to $\lambda P$, since $p$ commutes with the differential and the other two cochains are cocycles. By (15) the differences $R_W^0-R_{W,w}$ belong to $\lambda P$ as well. The primary formula of paper/negativerank.tex, paragraph “Cochain comparison,” uses the contracted cups of $\partial R_W^0/\lambda$ and $(R_W^0-R_{W,w})/\lambda$ with the test. For a pure $e$-test these vanish on cochains, so take the global primitive zero. This proves the assertion. By conjugation invariance of the Cassels–Tate pairing itself, $X_W$ also pairs trivially with $S^-$. The difference from the sign in (17) is that here one argument in the cochain formula is the **bottom** layer, which has the additional sign of $\lambda$.

In particular suppose
$$
             S_P^+=\operatorname{pr}_P U^+ + \langle\psi r\rangle .  \tag{19}
$$
Then (17) holds, and $X_W$ is in the full primary radical. Indeed any positive test differs from a sum of a torsion Kummer and a multiple of $X_W$ by a pure $e$-test. The primary pairing is alternating and kills torsion Kummers.

On the CRT twists with the fresh primes of gluing.md §1, and $\gamma\ne0$, the displayed sum (19) is direct and $\operatorname{pr}_P$ is injective on $U$. For if $D_W m$ has zero $P$-projection or $P$-projection proportional to $\psi r$, scalar inertia at a fresh prime forces $m\in\langle e\rangle$. Now $\operatorname{pr}_P D_W e=-b_0r-\gamma t$ by (11), and $\psi\ne0$. Thus under (19)
$$
           S^+= U^+ \oplus \langle X_W\rangle\oplus
                     \{d e\in S^+\}.
$$
The condition $\gamma\ne0$ follows if the rotations lie in no coordinate plane, with the disjointness requirements on the extensions as in support.md.

## 4. Sufficient mixed criterion

Assume finite mixed $\mathrm{Sha}(W/K)[3^\infty]$, and the hypotheses above. A sufficient test on the **one** constructed twist is (19) together with
$$
 \begin{gathered}
 \text{the primary pairing on the pure }e\text{ part of } S^+
       \text{ is nondegenerate},\\
 \text{the primary pairing on }S^-/U^- \text{ is nondegenerate},\qquad
                     e\cdot S^-\subset D_0^\epsilon .                \tag{20}
 \end{gathered}
$$
Indeed §3 shows that the full primary radical modulo torsion is the single line of $X_W$, giving genuine Kummer status by the even-dimensional argument in gluing.md §3. Then (17)–(18) put the last scalar obstruction in $\mathcal D$, so (13) applies with $a=0$. This uses no elliptic rank, elliptic Sha, or elliptic primary-pairing hypotheses. If $S^-=U^-$, both conditions involving $S^-$ are automatic. One can instead use any known global Kummer projections in place of $D_0^\epsilon$.

The unresolved arithmetic issue is to attain such projected dimensions and primary pairings, or a weaker sufficient control, while retaining the constructed points over the same field. The argument does not imply that classes newly arising over the last polynomial extension satisfy (19)–(20).
