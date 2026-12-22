# C23. Matching with one elliptic axis retained

This is the global matching calculation for C28/packet.md §§1–2. The choice of local models and a simultaneous schedule satisfying the numerical conditions below are separate issues. The argument assumes the scalar H₃ inputs of paper/middlestart.tex, middleprobe.tex, middlefour.tex, middlemore.tex and normprimes:product including their analytic and finiteness hypotheses, with the specific changes detailed here. The switch always acts on the whole fivefold. No step gives independent twists on two factors.

## 1. The first groups

Write $\mathcal U=\bigoplus H^1(k_v,\mathbf F_3)$ for the old additive localization sum and $\mathcal U^*$ for its odd dual. Use the recorded set and independent nontrivial cyclotomic sign of middleprobe.tex. Let $\dim\mathcal U=N$, let $D\subset\mathcal U$ be the additive scalar condition of dimension $d$, and $R=\langle\alpha,\beta\rangle\subset D$ the additive two-space from the line group. Put $r=(\alpha,\beta)^t$. The scalar index in order $A_E,B_E$ is one, so the target relaxed additive image $H$ has dimension $N-d+1$. Require the two torsion digits $\tau,\rho$ independent as in middlestart.tex, with $\tau\in D^\perp$. Write $\sigma=\tau+\rho$.

Let $F=\langle f,U,V\rangle$ denote the packet plane, where $V$ is the genuine scalar inclusion and the $U$ coefficient is the residual scalar quotient. The plane metric after dividing by the middle norm is
$$
 G=\begin{pmatrix}g&0&0\\0&0&c\\0&c&0\end{pmatrix},\qquad gc\ne0.
$$
Work in the dual normalization with movement row $-(\alpha,\beta,0)$ and skew mark $Jr=(\beta,-\alpha)^t$ in $f,U$ coordinates, up to the allowed simultaneous sign and unit choices. The $B$ first group has local condition $L\subset\mathcal U^*\oplus F\mathcal U$, with $A$ condition $L^\perp$ paired using the metric. The torsion rows are
$$
  t_e=(\sigma,-G^{-1}(\alpha,\beta,0)^t),\qquad
  t_a=(-\alpha a_f-\beta a_U,\tau a),\quad a\in F
$$
in $B$ and $A$ respectively. In particular $t_V$ is pure. Write $\Pi=\pi_F L$, $\Xi=L\cap F\mathcal U$, $T=\pi_eL$, $E_0=L\cap\mathcal U^*$, $G_m=\pi_e(L\cap(*\oplus FD))$. Require the first marked row $(0,Jr,0_V)$ in $L$. The actual maps of C28 give
$$
                    VD\subset\Xi,\qquad \pi_U\Pi\subset D.      \tag{1}
$$
The second inclusion does not imply saturation of the projected lattice of local Kummers.

Use $\mathcal W=\mathcal U/D$, $\mathcal W_0=\ker\tau$ there, $\bar\Pi\subset F\mathcal W$ the projected space, $\bar\Pi_0=\bar\Pi\cap F\mathcal W_0$, $X=\operatorname{im}(\Xi\to F\mathcal W)$, $Z_0=FD/(\Pi\cap FD)$, $Z=Z_0/FR$. Put
$$
 p=\dim\bar\Pi,\ h=\dim X,\ z_0=\dim Z_0,\ z=\dim Z,\ j=z_0-z,
 \quad \ell=\operatorname{rank}(T\to R^*),\
 e_0=\dim E_0,\ g_m=\dim G_m/E_0 .
$$
Then $X\subset\bar\Pi_0$, $\dim\bar\Pi_0=p-\ell$ by the three torsion identities, and $\dim T=e_0+g_m+p-h$ by projecting first modulo $G_m$. We have $j\le2$ since the torsion plane, mark and $VR$ are four independent rows of $FR\cap\Pi$. The packet index in order $B_M,A_M$ is
$$
         d_M=e_0+p-z_0-(N-d)+2.                               \tag{2}
$$
Indeed the relaxed global space in grade $B$ has dimension $N+2\dim H$, the local condition has dimension $e_0+3d-z_0+p$, and the ambient dimension is $4N$. All dimensions here include first torsion.

## 2. The defect map and its exact rank test

Split $\mathcal U\to\mathcal W$ and write $u_D$ for the $D$ component in this splitting. For $x\in\bar\Pi_0$ choose $u\in\Pi$ lifting it and put $C(x)=[u_D]\in Z$. For $H$ the graph of $M:\mathcal W_0\to D/R$ modulo $R$, middlegraph:delta is now
$$
                \delta_M(x)=\phi M(x_f)-C(x),\qquad
                \phi:D/R\to Z,\quad a\longmapsto [fa].          \tag{3}
$$
Indeed (1) kills the $V$ output and the $U$ input. This simplifies the incidence test considerably. For **any** $X'\subset\bar\Pi_0$ put $X'_0=\ker(x_f|_{X'})$, $A=\operatorname{im}\phi$ and $\bar C=C\bmod A$. The maximum rank of (3) on $X'$ is
$$
 \operatorname{rank}(\bar C|_{X'})+
 \min\{\dim A,\ \dim\ker(\bar C|_{X'})-\dim(X'_0\cap\ker C)\}. \tag{4}
$$
To prove this, restrict first to $\ker\bar C$. There the codomain is $A$, the map is fixed on $X'_0\cap\ker\bar C$ with kernel $X'_0\cap\ker C$, and on any complement its values are arbitrary, by independent inputs to $M$. Extend $M$ linearly. The remaining quotient has the fixed indicated rank. In particular injectivity on $X$ requires both $C$ injective on $X_0$ and $\dim\ker(\bar C|_X)\le\dim A$. A pure $Vw\in\Xi$ with $w\notin D$ defeats this test. Conversely $X_0\ne0$ alone presents no contradiction.

The simultaneous requirements used below are injectivity on $X$ and surjectivity on $\bar\Pi_0$. Both hold for one $M$ if each maximum rank is sufficient. To see this set $K=\ker\bar C\subset\bar\Pi_0$ and $K_0=\ker(x_f|_K)$. First choose the values on $(K\cap X)/(K_0\cap X)$ independent modulo $C(K_0\cap X)$, using as many as possible independent modulo $C(K_0)$ too. This is possible by first extending a basis of $C(K_0)$ inside $A$, then using $C(K_0)/C(K_0\cap X)$ if needed. On a complement of $K_0+(K\cap X)$ in $K$ continue to maximize the rank. This achieves both bounds. In particular if $\phi=0$ both ranks are fixed, and when $h=z$ only injectivity on $X$ needs checking.

## 3. Graph selection

Assume sufficient split direct places of the second type in middlegraph.tex are available, with $r=0$, ramified $\tau$, unramified nonzero $\rho$, trivial lines, $E_0=G_m=T=\langle\sigma\rangle$ there and $\Pi=\Xi=FD$. These preserve the defect ranks, $\ell$ and the indices. Take $b$ arbitrarily large, of a parity to be fixed later, and set
$$
           n=3-d_M+h-z_0+b,\qquad s=2-\ell .
$$
Assume the two ranks of §2 are sufficient. The graph may be chosen with
$$
 H\cap D=R,\quad H^\perp\cap D^\perp=\langle\tau\rangle,\quad
 H^\perp\cap T=Q,\quad G_m=E_0+Q,\quad \dim(Q\cap E_0)=b,       \tag{5}
$$
where $Q\subset G_m$ contains $\sigma$. Let $B_0=Q\cap E_0$. One can include prescribed old components in $B_0$ as in middlemore.tex. If $\sigma\in E_0$ reserve one of its $b$ dimensions for $\sigma$ itself. Use independent fresh coordinates for a basis of $Q$, retaining the all-ones component of $\sigma$. This makes $\tau$ independent of $Q$ and $Q$ disjoint from $D^\perp$. Also $G_m$ annihilates $R$ by the $t_a$ formulas.

Here are details verifying the dimensions in the graph completion. Split the fresh additive coordinates into $A'\oplus B'$ with $A'$ the scalar condition, $(A')^*$ the middle line on each copy and $\tau$ on $(B')^*$. Lift every old $\mathcal W$ coordinate to the new $\ker\tau$ by a fixed compensator on $B'$, extending the old $D/R$ part of the graph arbitrarily on the extra direction. On $\ker(\tau|_{B'})$ reserve $n-s$ disjoint private pairs with zero graph values, using opposite nonzero $\tau$ readings on each pair. Use a complement to cover all old $D/R$ coordinates. Each prescribed annihilation by a basis vector of $Q$ now determines one coordinate in $A'$, taking the value zero on the private pairs. The remaining target for the map on the graph, dual to $(T\cap R^\perp)/Q$, has dimension
$$
        e_0+p-h-\ell-b=N-d-1-(n-s).
$$
The old part is already covered by the old $\mathcal W$ and $D/R$ choices, and the unused $A'$ coordinates complete an isomorphism exactly as in middlegraph:selection. The new coordinates do not change (3). This proves (5). In particular $H\cap E_0^\perp=H\cap G_m^\perp$.

The elementary Grassmann realization is the ordinary one of middlestart.tex, with the full retained rows $R,\tau,\rho$ and no additional signs. It needs the same independent dual evaluations and direct switch hypotheses. For the resulting first spaces,
$$
 \begin{aligned}
 B_M&=\{(e,u)\in L:e\in Q,\ u\in FR\},\quad \dim B_M=6-j+b,\\
 \dim A_M&=6-j+b-d_M,\qquad
 \dim(H\cap T^\perp)=n,\qquad \dim(H\cap E_0^\perp)=n+p-h.
 \end{aligned}                                                   \tag{6}
$$
Indeed a $B$ row has middle in $Q\subset G_m$. Subtracting a local row with this middle and plane in $FD$ puts its projected plane in $X$, where (3) is injective. Conversely every admissible matrix lifts with ambiguity $B_0$. For the last two dimensions take annihilators in (5). The $n$ pure additive middle rows include $R\cap T^\perp$ of dimension $s$, and the $n-s$ private pairs.

When $h=z$, these pure rows together with the three torsion rows give **all** $A_M$. More generally $\Pi+FH$ has codimension $3-\ell$ by surjectivity of (3) and the $\tau$ readings. The pure odd plane rows are exactly the plane components of the $t_a$ with $\alpha a_f+\beta a_U\in T^\perp$, including $t_V$. Thus all other $A$ middles, of count $z-h$, are independent modulo $R$ and the private rows. These assertions also follow directly by projecting the torsion relation. The fourth and higher tests in the next sections use no special feature of these extra mixed rows beyond that independence.


## 4. The two ordered letters and the third test

Assume from here on the local length-three comparisons from the actual graph, the old scalar lift hypotheses and the two-prime scalar controls of middlestart.tex and middleprobe.tex, including the old Artin sum, sign and pivot hypotheses. Use $\alpha$ as ordered character. One sufficient pure test condition is
$$
                         \phi(D/R)=0\quad\text{in }Z.             \tag{7}
$$
This includes $fD\subset\Pi$. Retain the actual local ordered first division at every deficit site. An invertible change of the two characters is also possible provided the unordered column of the skew matrix is used in (7) in place of $f$, and the movement row is transformed dually. The formulas below use the displayed original order.

Denote the initial scalar point data through three letters by $E_3=r+\lambda Y+\lambda^2 Z_E$. On the packet seek
$$
  m_e=\lambda\delta_J+\lambda^2 m,\qquad
  (p_f,p_U,p_V)=( (JE_3)_f-\lambda^2\eta_f,\ (JE_3)_U,\ \lambda^2\eta_g).
                                                                    \tag{8}
$$
These are the raw bottom units of C28/packet.md (3)–(4), with the normalized dual coordinates explained below. The choice of the $U$ letter is legitimate since $\pi=p_U+\lambda^{2b_{\rm long}-2}p_V$ for $b_{\rm long}\ge2$. It agrees with the true scalar projection through this precision. One uses *genuine* local lifts of the mark to obtain $E_3$ locally, from the $f$ scalar companion and the genuine projection $\pi$. The second and third plane equations in (8) hold for any permitted global scalar continuations by (3) of that note, or by transporting the local comparison on the graph. More explicitly, apply the two integral projections to any lifted cochain of the mark. The failed cocycle equation of the lift is divisible by $\lambda$, so the failed difference between its scalar and $f$ projections and its failed $V$ projection are divisible by $\lambda^3$. For the $U$ equation use $\pi$ as above. Altering the plane continuations as in (8) does not change these conclusions, since the projected middle is zero modulo $\lambda$ and the first plane digit is scalar. The middle equation through the second letter is the prescribed equation for $\delta_J$. At the third letter it is precisely middleprobe:c for $S=J$, with $B_1$ restricted to the $f,U$ columns. Indeed the middle row has movement $-(r^t,0)$ and the $V$ entries vanish through two letters.

The allowed global changes at the last letter are arbitrary odd middle characters and all of $FR$. For the first two coordinates this uses the two genuine additive scalar classes. A change on $V$ can be made on the packet side itself by the genuine inclusion of $\lambda^2 R$ and undone after solving, so the prescribed $V$ coordinate in (8) really is fixed. The annihilator consists of tests $(\mu,w_v)\in L_v^\perp$ where $\mu$ is global additive and the plane functional annihilates $FR$ in the total sum. As in middlelocal:PT all auxiliary scalar tests are removed first by the frozen lemma. By (5) a middle coefficient in $H\cap E_0^\perp$ belongs to $G_m^\perp$, so admits a local partner in $F D^\perp$. These are the zero odd row tests, since the last differences of both scalar continuations belong to $D$ and the $V$ comparison has no difference. All remaining tests can be taken pure plane and restrict on $FD$ to $Z^*$.

These latter tests vanish. In fact the ordered $\alpha$ discrepancy at the third letter is invisible by middleaxis:ordered. The same proof applies on its $U$ column here. At a split place $\Pi_v$ contains $F\tau_v$ by the $t_a$ Kummers, and at a nonsplit place the sign argument of that lemma applies. The remaining $\beta$ discrepancy lies in $fD$ and vanishes in the total test by (7). This proof uses (7) in the global quotient by $FR$, so does not require the stronger pointwise inclusion $fD_v\subset\Pi_v$.

For a test with partner in $FD^\perp$ the primitive and the terminal controls are exactly middlelocal:kernel. To see the hypotheses, pairing against $t_f,t_U$ at split places gives $\mu\cup r=0$ locally because the plane partner annihilates $D$, and at negative places degree two with additive coefficients vanishes. Where $r=0$ the local marked second plane is scalar Kummer over zero and pairs trivially with the partner. Thus both equations
$$
          dL_\mu=\mu\cup r,\qquad dV_{\mu,J}=\mu\cup\delta_J+L_\mu^t J\cup r
$$
are soluble by its pivot argument. The primitive in middleprobe:theta has not changed, and the fixed part uses the first two entries of $B_1$ only. The two torsion tests with middle in $R$ vanish automatically, and $t_V$ is already a pure plane test. The preliminary switch supplying a compatible old ordering and any simultaneous primary prescriptions is specified in §5. At private and split switch sites the usual adjustment by $\tau d$ is still legitimate. The graph coboundary of its top vector with $r=0$ accounts for this shift through three letters using (3) of C28/packet.md.

## 5. Primary and secondary pairings

Assume **$d_M$ odd**. In this and the next section use the same primary and secondary pairing, finiteness and degree-two injection hypotheses as middlemore:criterion, now on the scalar and the self-dual-at-three packet, together with the graph of C28. Set
$$
 \mathscr C=\{S=S^t\in M_2(\mathbf F_3):(Sr,0_V)\in\Xi\},\qquad c_0'=\dim\mathscr C .
$$
The pure plane subspace of $B_M$ has basis the marked row, $VR$, and the rows of $\mathscr C$, by subtracting the skew part and the pure $V$ coefficients. Choose a complement $N_B$ to these and torsion $t_e$. It has dimension $2-j+b-c_0'$, and its middle readings are independent modulo $\sigma$, hence modulo $\tau,\rho$ by the direct coordinates. If $\sigma\in E_0$, the pure matrix part of torsion after subtracting $VR$ is in the pure matrix subspace already. In that case one uses $B_0$ modulo $\sigma$ in $N_B$. In either case the count is unchanged. The two rows $VR$ are genuine by the true inclusion, since the scalar classes become genuine by the ordered point and alternating parity of middleprobe.tex.

Use on $S\in\mathscr C$ the trial with middle $\lambda\delta_S$, $\delta_S=-r^tSr/2$, plane $(S(r+\lambda Y),0_V)$. Define its local discrepancy $\omega_{S,v}$ as in middlemore.tex. Write $\mathscr C_0$ for the kernel of its total primary pairing against all $B_M$, $c_0=\dim\mathscr C_0$. This is fixed by the old lower comparisons. Common shifts by $r$ add a multiple of an allowed pure plane class. Direct places with $r=0$ contribute zero. Keep the old portions of $Q$ fixed, and add any further $B_0$ directions with only direct support. As in middlemore.tex assume for every $S\in\mathscr C_0$ that there are local additive $\gamma_v$ with
$$
   \omega_{S,v}+\langle\gamma_v,\pi_e(-)\rangle=0
     \quad\text{on }L_v\cap(*\oplus FD_v),\qquad
   \sum_v\langle\gamma_v,Q_v\rangle=0.                           \tag{9}
$$
The second identity means annihilation of each global tuple of $Q$. This hypothesis is vacuous if $c_0=0$. When using extra old $E_0$ coordinates to test membership in $\mathscr C_0$, fix these coordinates before computing $c_0$.

Take $b$ sufficiently large with $b-j-c_0$ even. Set aside $c_0$ private additive rows as the desired $A$ radical modulo torsion, plus $s$ different private rows to pair off a basis $\nu_1,\ldots,\nu_s$ of $R\cap T^\perp$. The preliminary switch of middlefour.tex at “A preliminary switch” works for all $s=0,1,2$. For detail, the old additive tests $a$ setting the $\alpha$ second letters are taken locally scalar at every private pair. Their classes and those of all private $\mu_i$ are independent modulo $R$, by the nonzero distinct private cosets of the latter. The products $\nu_l\cup\mu_i$ vanish in local cohomology by disjoint support. Choose positive elements dual to $\nu_l$ on $R$, and positive elements trivial on $R$ dual to each $\mu_i$ among the $a,\mu$ list. Their commutators change the corresponding pair-primitive readings one by one, preserve the old scalar and line conditions and the pairings against the $a$'s. Triviality of the latter factor on $R$ makes its line image central. We can thus set the $\nu_l$ pairings with the $s$ designated rows to the identity and with the other private rows to zero. No prescribed value of the pairing between $\nu_1,\nu_2$ is needed. The same switch sets the old $\alpha$ cosets and preserves the scalar $\alpha,\beta$ primary pairing by the central line primitive. For the terminal choice keep both $L_{\mu_i}$ readings zero for each private $\mu_i$ as in middlefour.tex and use middlelocal:kernel for all other zero odd row tests. This preserves the preliminary pairings just assigned.

On $B_M$, the marked row, $VR$ and torsion are radical. Use positive elements dual to the independent odd middle readings of $N_B$ and zero on the additive characters and on $\tau,\rho$. Their commutators over the ordered field give free alternating entries on $N_B$ by gen:change and preserve all pure entries. The standard alternating completion of middlemore:criterion now leaves exactly $\mathscr C_0$ in addition to the four displayed radical rows. Indeed after splitting off the nondegenerate part on $\mathscr C$, pair the remainder modulo $\mathscr C_0$ against independent rows of $N_B$, then make the complementary even-dimensional block nonsingular.

On $A_M$ subtract torsion on mixed representatives to kill their old odd plane evaluations at the first norm prime, as in middlegraph.tex. Their middle projections remain independent modulo $R$ and all the private pairs. Positive commutators dual to these and the private projections, zero on $R$ and odd characters, give every alternating entry away from the $\nu_l$ by gen:change. For a mixed product use the primitive of the entire residual pairing, locally exact by isotropy after splitting and trivial additive degree two at negative places. These controls do not affect the earlier readings involving $R$. Pairing the $\nu_l$ off first is valid even if there are arbitrary entries among them. Set the designated $s$ by $s$ private block and its pairings with all other rows except the $\nu_l$ to zero. The resulting $2s$ block has shape $\left(\begin{smallmatrix}*&I\\-I&0\end{smallmatrix}\right)$ and removes all its unspecified cross terms by adding private rows to the remaining representatives. The remaining dimension modulo torsion, the paired rows and the reserved $c_0$ rows is $3-j+b-d_M-2s-c_0$, even by the choices. Make that part nonsingular. Thus precisely the reserved private rows remain modulo torsion.

Use middleprobe:corrected for the symmetric rows of $\mathscr C_0$, first obtaining global old corrections by the primary radical and continuing them by the frozen lemma. The secondary computation on the private rows sees just the first two plane columns of every correction. Indeed the upper movement row in the third-letter equation is $-(r^t,0)$ and the original symmetric trial has $V=0$ through the first letter. This gives the same $C_0,C,L_i,V_{i,S}$ formulas as middleprobe:c and middleprobe:LV. In particular the transfer supplying $S_{\alpha\alpha}$ and the triple commutators for the other two matrix coefficients give a perfect pairing with $\mathscr C_0$, and the skew entry can be set to zero independently. The operations for the remaining zero odd row tests are those of middlelocal:kernel with the private readings retained. The simultaneous checks with the fourth controls use only the stated two-dimensional formulas and the original fivefold residual action.

It follows as in middlefour.tex, after the secondary pairing, that $\lambda^2 D_A=\lambda^2 D_B=0$ on the finite three-primary obstruction groups of the packet. Explicitly, the survivors through length three are torsion on $A$ and at most the marked row in addition to torsion and the two genuine $VR$ on $B$. On quotienting by genuine Kummers their sizes are $|K_i\cap\lambda^2D_i|$ where $K_i=D_i[\lambda]$. The $A$ intersection vanishes and the $B$ intersection has dimension at most one. If $3D_A\ne0$, take the last nonzero $3^m D_A$ with $m\ge1$. It has square cardinality by the perfect alternating pairing on $D_A$ and maps injectively by $\lambda$ into $K_B\cap 3D_B$ since $3^{m+1}D_A=0$. This is impossible. Thus $3D_A=0$, and $3D_B$ lies in $K_B$. The same square cardinality argument now gives $3D_B=0$. Thus the marked first class is genuine, and the primary radical modulo genuine classes on $B$ is spanned by $\mathscr C_0$. The issue left is the *specified* length-two truncation, not just its first class.


## 6. Fourth comparison with just one separate scalar

For $S\in\mathscr C_0$ assume (9). As in middlemore:criterion globalize the middle correction $\gamma_S$ modulo $G_{m,v}^\perp$ using (5), extending the discrepancy functional off $L_v\cap(*\oplus FD_v)$ to obtain local plane corrections in $FD_v^\perp$. Thus
$$
       (\lambda\Delta_S,(Sr,0_V)+\lambda((SY,0_V)+w_v)),
       \qquad \Delta_S=\delta_S+\gamma_S
                                                                    \tag{10}
$$
is locally Kummer on the packet. Subtract the $V$ entry of $w_v$ using the genuine scalar inclusion. This preserves (10) with that entry zero, since it is an odd scalar Kummer. At the private places take $w_v=0$ as usual.

The two normalized dual coordinates of the original fivefold are
$$
        d=(g\,d_f,-c\,d_g)
         =\lambda^{-2}\big(g(p_{\rm sc}-p_f),-c\,p_V\big).        \tag{11}
$$
Indeed the cross term on the short axes is the negative scalar metric, and on the long axes it is $(-1)^{b_{\rm long}+1}u_g$ divided by the middle norm, in C28's notation. These give precisely $g,-c$. The top-top and bottom-bottom terms of the residual form are zero. Thus the original fivefold action and its pairing in $(d,m,p)$ are **exactly** those of middlefour.tex, with a two-dimensional top and dual bottom. The zero $V$ entry through two letters in (10) is essential here.

Continue (10) locally through length three and the matching $f$ scalar
$(Sr)_f+\lambda(SY+w_v)_f$ through length three. Formula (11) gives a local $d_S$ such that $x_S=(d_S,\Delta_S,Sr)$ is a residual cocycle of the original fivefold. The first equation of middlefour:cochains is therefore locally soluble. The second one is solved as in middlemore:criterion. At split sites where $r\ne0$ change the local $d_S$ modulo scalar Kummers by pairing against $Jr$. At split sites where $r=0$ the two middle coefficients are orthogonal by (10), the local marked lift and scalar isotropy on the plane over zero. At negative sites additive degree two vanishes. At the private sites use the division of the middle kernel point of the original fivefold and choose $d_S$ modulo scalar Kummers accordingly. The pivot with zero mark supplies the two tests against $\tau$. Thus one obtains old global cochains
$$
            d d_S=-r\cup\Delta_S-D_{\rm line}\cup Sr,\qquad
            dP_S=[x_S\cup\eta].                                  \tag{12}
$$
The residual line matrix $D_{\rm line}$ and bracket here are those of middlefour.tex, unrelated to the scalar condition $D$.

For the solution (8) continue locally by one more letter, and extend the genuine $f$ scalar globally to that precision. Formula (11) now gives a two-letter lift $\eta+\lambda X_v$ of the mark, with $X_v=(d_v,m,JY)$ and the same local equation middlefour:local as in that paper. To compute the obstruction against $(0,Sr,0_V)$ omit the fourth coefficients on $f,V$ except the matching genuine $f$ scalar. The remaining failure in the residual equation is supported on the two bottom coordinates and, by (11), equals the negative of the packet plane failure multiplied by $G$ and restricted to the $f,U$ test rows. The fourth $U$ coefficient is immaterial because it pairs with the $V$ test entry, which is zero. Thus middlefour:function gives the required invariant, with the same fixed scalar primitive and sign convention. This argument does not require a globally chosen continuation on the $U$ axis at precision four.

For clarity, the local independence calculation now subtracts only **one** scalar pairing. Fix the lower letters. Divide differences of the continued packet and scalar lifts by $\lambda^2$, writing $a+\lambda a'$ for the scalar difference, $b'+\lambda b''$ for the packet $U$ difference and $m'+\lambda n'$ for the packet middle. The packet plane difference in $f,U,V$ coordinates is
$$
       (a,b',0)+\lambda(a'-\partial d_1/g,\ b'',\ -\partial d_2/c).
$$
Here $\partial d$ is the difference of the normalized fourth choices in (11). Pair this difference against (10), putting the trial first and conjugating it, then subtract the scalar pairing with the $f$ entry of the trial weighted by $g$. Both pairings vanish by local Kummer orthogonality after sign restriction. The $U$ first coefficient of the trial sees only the $V$ difference through the first digit, since the plane first action is scalar, the $V$ trial coefficient vanishes and the $U,U$ metric is zero. The correction $w_v$ therefore cancels on $f$ and contributes zero on $U$. With the first lower-left movement column $-G^{-1}(r,0)^t$ the remaining coefficient of $\lambda$ is
$$
    -\Delta_S(g_1)m'(g_2)-(Sr(g_1))^t
                   \big(\partial d(g_2)+r(g_1)m'(g_2)\big)
          =-[x_S\cup\partial X_v](g_1,g_2).
$$
This is the required independence of the unknown higher choices. Common lower shifts change $X_v$ by a multiple of $\eta$ and vanish by (12). At private sites the top vector coboundaries of the original fivefold give the other shifts as in middlefour.tex.

All terminal readings from (12) use just the original two top letters and the original residual action. In particular the imposed first component of $d_S$ kills the $J e_\beta$ term and the $\alpha$ inertia letter vanishes by the ordering. The transfers and commutators at the end of middlefour.tex and middlemore:criterion therefore apply unchanged to the restricted symmetric space. The equations for the other primitives are those verified in §§4–5. This sets the fourth tests to zero. By adjointness the matched length-three class then annihilates the whole image $\lambda D_A$, so its truncation through length two is genuine. A genuine continuation differs at the bottom by a first $B_M$ class, whose plane is in $FR$ by (6). Undo $V$ by its true inclusion, absorb $f$ in the genuine scalar continuation, and leave $U$ and the middle free as in C28/packet.md (4). Formula (3) there now recovers the marked Kummer on the original fivefold.

## 7. Scope

The sufficient conditions are the graph, sign and scalar hypotheses of §§1,3–4, both ranks of (4), (7), $d_M$ odd, (9) on the remaining symmetric rows, and the cited arithmetic and finiteness hypotheses. They do not impose $j=0$, nor a nonzero value of $\ell$, nor a lower bound on the odd index $d_M$. They do require the two ranks of (4). In the frequent case $fD\subset\Pi$ this means that the fixed map $-C$ must be injective on $X$ and onto $Z$ on $\bar\Pi_0$. Missing $U$ directions with no corresponding input deserve special attention. This is a conditional reduction. It has not established these local ranks or an index schedule for every surface.


## 8. A missing U direction detected at the second scalar letter

There is a useful replacement for surjectivity in §2. It applies to the exceptional $\beta\ne0$ local profile at three under the additional local second-letter calculation in C13 and C28. Here are precise hypotheses independent of that calculation. Retain the assumptions through §§3–6 except surjectivity. Suppose there is a set $I$ of **negative** places with
$$
    \rho_v=0,\quad D_v^\perp=\langle\tau_v\rangle,\quad
    L_v=\langle\tau_v\rangle\oplus\langle f,V\rangle D_v,\quad \alpha_v=0\qquad(v\in I).
                                                                    \tag{13}
$$
Allow $\tau_v=0$, in which case $D_v=\mathcal U_v$. At any $v\in I$ require $\delta_{J,v}$ to annihilate $\tau_v$ when the latter is nonzero. A cyclic line image suffices since $\delta_{J,v}$ is then a multiple of $\beta_v$ when $\beta_v\ne0$. If $\beta_v=0$ one needs the indicated annihilation explicitly. At all other recorded places assume $FD_v\subset\Pi_v$ and $\Xi_v\subset FD_v$. Thus $h=0$, and the only defect is on the $U$ axis at $I$. Write $D_I=\bigoplus_{v\in I}D_v$, $R_I=\operatorname{im}(R\to D_I)$, $t=\dim D_I/R_I=z$. This includes $t=1$ for one $\mathbf Q_3$ with two-dimensional $D_v$ and $\beta_v\ne0$.

Every pure middle $(m_v,0)$ with $m_v\in D_v$ belongs to $L_v^\perp$ at $I$. Lift it to a local Kummer through two letters on $A_M$, project by $\pi$ and take the second letter. This gives a **well-defined linear map**
$$
                    \varphi_v:D_v\longrightarrow D_v .
$$
Indeed the first projected letter is zero. Two local Kummer lifts differ in their second letter by a $B_M$ Kummer, whose $U$ component is zero by (13). For the cohomological ambiguity one may fix a literal middle first cochain. The projected residual scalar is the odd kernel, with no rational kernel element at a negative place. Thus the next scalar letter is independent of a coboundary adjustment on the first cochain. Equivalently any first invariant on the packet projects to zero on that odd kernel. The first digit of the $\pi$ projection on the ordinary packet is exactly the $U$ coordinate. The needed local hypothesis is
$$
                   \operatorname{im}(\bigoplus\varphi_v)+R_I=D_I . \tag{14}
$$

Here is the revised graph. Formula (3) is zero everywhere since the support of every projected defect is in $I$ and $\bar\Pi$ has no input there. Take $b$ arbitrarily large as before and keep the formulas for $n,s$ in §3. Take $b$ large enough that $n-s\ge t+s+c_0$. Only **unmodified** pairs below use the disjoint-support assertion and both $L$ readings of §5. Select $t$ of the $n-s$ private pairs and modify their middle rows by adding old $m_i$ supported at $I$, with $\varphi(m_i)$ a basis modulo $R_I$. Denote these new rows by $\mu_i^\circ$. The changes lie in $D$ and annihilate $T$ as well as $\tau,\rho$. Thus they are achieved by specifying those old $D/R$ values on the reserved graph inputs. These conditions still leave the graph completion in §3 unchanged, including (5) and (6). On all other private pairs retain the zero old values.

The pure odd plane now includes the extra rows $V\gamma$ with
$$
               \Gamma=\{\gamma\in H^\perp:\
                         \gamma_v\in D_v^\perp\ (v\notin I)\}.
$$
These satisfy
$$
                  \Gamma/\langle\tau\rangle
                         \ \simeq\ (D_I/R_I)^*.                  \tag{15}
$$
Indeed a functional on $D$ supported at $I$ extends to one annihilating $H$ exactly when it kills $R$, and its ambiguity is $H^\perp\cap D^\perp$. At $I$ the $U$ projection of every $B$ row is zero and elsewhere it belongs to $D$, proving the pure plane assertion. Together with the $\tau$ plane rows coming from $t_a$ over $R\cap T^\perp$, these account for the full pure odd plane since $\Pi+FH$ now has codimension $3-\ell+t$. Equivalently $A_M$ is generated by torsion, the $n$ pure middles and the $t$ extra rows $V\gamma_i$ by the dimension in (6). The transfer at preliminary and terminal places preserves these rows. Subtract a multiple of $t_V$ at the first norm prime as usual, which does not affect (15).

The decisive point is the exact **primary** entry
$$
       \langle V\gamma,\ (\mu,0)\rangle_{\rm prim}
        =\text{unit}\cdot
             \sum_{v\in I}\operatorname{inv}_v
                         (\gamma_v\cup\varphi_v(\mu_v)).          \tag{16}
$$
Here $\mu$ is any of the pure additive middle rows. To prove this take a global cochain lifting $(\mu,0)$ one letter and set its $U$ component to zero identically. Its differential has zero $U$ component modulo $\lambda^2$ by the genuine projection $\pi$ and the prescribed residual plane. The global relative pairing with $V\gamma$ is thus literally zero by adjunction. The local defect in that coordinate is the second scalar letter of a genuine Kummer over zero, hence in $D_v$. It pairs to zero off $I$, and on $I$ gives (16), with the same unit everywhere from $c$. This proof uses no global scalar Kummer property of $\gamma$. In particular the block against the $\mu_i^\circ$ is nonsingular. The block among the $V\gamma_i$ need not be known. For one extra row it is zero by alternation alone.

Here is the alternating completion, including the possibility of an unknown block among the $V\gamma_i$. Designate $s$ further private pairs for the $\nu_l$ and $c_0$ more for the secondary controls. Keep $\mu_i^\circ$ separate from all these rows. Carry out the preliminary switch with the same $a$'s and the same $\nu_l$ prescriptions on the **unmodified** pairs as in §5. They are independent also from the $\mu_i^\circ$, since the latter retain private non-scalar coordinates. At the terminal primes apply middlelocal:kernel to the $\mu_i^\circ$ among the general tests, without requiring the supplementary $\beta$ readings on them. Use the ordinary positive commutators on $\ker r$ to set their primary block among themselves to zero and all their primary entries against the other private pairs to zero. Indeed they have independent additive projections modulo $R$, their products are locally exact at the common negative places by additive degree two, and the relevant pair-primitive commutators preserve the lower prescriptions involving $R$. The $V\gamma_i$ also pair to zero against unmodified private pairs by (16). Their entries against the $\nu_l$ can be arbitrary. First split off the $\nu_l$ and their designated private pairs with matrix $\left(\begin{smallmatrix}*&I\\-I&0\end{smallmatrix}\right)$, clearing the other cross terms by adding those private pairs. This leaves the $V\gamma_i,\mu_i^\circ$ block unaltered and nonsingular by its invertible cross matrix and zero $\mu^\circ$ block. The other private entries can now be prescribed as in §5, leaving exactly the $c_0$ reserved private rows as radical. The dimension remaining after the $2s,2t,c_0$ reservations is even by the same parity condition.

The pure plane tests in §4 still vanish by the actual ordered $\alpha$ point. The unmodified private rows are the only ones needed for the secondary and fourth computations. All other steps in §§4–6 are unchanged. In particular one does not need a new scalar direction, nor a second ordered point, for (13)–(14).

For (9) at the sites of (13), a symmetric row with $Sr\in\Xi$ has $Sr=kJr$ locally because its $U$ component vanishes and $\alpha_v=0$. Subtract $k$ times the marked lift. Its remaining plane is the second letter of a scalar Kummer above zero, hence belongs to $FD_v^\perp$ and annihilates the local $B$ plane. Its remaining middle $\delta_S-k\delta_J$ annihilates $\tau_v$ since $\delta_S=0$ for $Sr=kJr$ and $\delta_J$ satisfies the stated hypothesis. Thus the zero local correction works.

A sufficient local check for (14), due to C28, is as follows at $b_{\rm long}=2$. On the sign field suppose an integral torus inclusion $w$ has $\pi w=0$ and $w=V+\lambda h e\bmod\lambda^2$, $h\ne0$. For each $a\in D_v$ take local toric and true elliptic completed Kummers $b,c$ with common first value $a$ and coinciding through $\lambda^2$ under these identifications. Then $(wb-\iota c)/\lambda$ is locally Kummer with first $ha\,e$, by shortening a genuine Kummer with first cocycle zero. Its projection is $-\lambda c$ since $\pi\iota=\lambda^2$. Projecting onto the required sign using the quadratic averaging idempotent preserves these specified letters. This gives $\varphi_v(ha)=-a$. The availability of the toric inclusion, the normalized toric Kummers and (13) are local hypotheses here, not consequences of the graph.

The file `packet-check.py` checks 1,800 finite rank examples against (4) and 26,244 specializations of the fourth coefficient identity. It does not test local Kummer hypotheses or the analytic input.


## 9. Signed index schedules for negative short norm

This section assumes the original Brauer–Manin family and the original field and sign hypotheses of middlestart.tex, the negative short norm and the residual H₃ setup of C28/packet.md, including its **local Kummer and marked comparison** assumptions at the specified sites below. It separates the index bookkeeping from those geometric inputs. In particular it does not deduce a local marked comparison just from a Kummer dimension.

For an extension of degree $n$ over $\mathbf Q$ of signature $(r_1,r_2)$, use the two indices
$$
 d_E=1-r_1-r_2+\sum_{v<\infty}d_v(E),\qquad
 d_M=2-3r_1-4r_2+\sum_{v<\infty}d_v(M).
$$
Here the finite indices are the local Kummer dimensions minus the residual kernel dimensions in order $A_E,B_M$. At negative places these kernel dimensions are $1,3$, and at split places $1,4$. These formulas are the isogeny index formula used in tamebalance:indices. The constant terms count global first invariant dimensions in opposite grades. Split places away from three have indices $(0,0)$ and split places over three contribute half and twice their local degrees. These assertions also follow directly from the local duality and (2). A fresh good negative place with trivial lines and ramified scalar contributes $(-1,-2)$, since $D=0$ and $L$ is one odd middle line. One can take as many such places as needed and one positive correcting site using the same ray-class argument as in tamebalance.tex or middlestart.tex. All global fields below are chosen with the prescribed étale completions and disjoint from the fixed fields as in middlestart.tex. Everywhere the scalar choices are local inputs for **one** global scalar. Direct auxiliary places and graph switches are then added in the order of that paper.

### 9.1. The local long movement is nonzero at three

Here $b_{\rm long}=2$, $\alpha_3=\rho_3=0$, $\beta_3\ne0$ in the notation over $\mathbf Q_3$. Assume the following data of C13/C28.

* At $\mathbf Q_3$ take $C=0$ in cube classes, so $\dim D=2$, and at the unramified cubic $D_3/\mathbf Q_3$ take $C=[3]$, so $\dim D=3$. Both have (13) and (14), including the actual marked comparisons. On the cubic the residual line image is cyclic noncentral, since the unramified cubic kills the unramified additive character while the ramified $\beta$ remains nonzero. At $\mathbf Q_3$ the torsion digit vanishes.
* The old tangent comparisons at three have zero invariant for middlestart:Brauer. Here is C13's sufficient test, stated on the sign cover. Suppose the primitive toric vector of $K'$ has $w_e,w_g$ units and $w_f\equiv0\bmod\lambda$. Its normalized eigencharacter is one modulo $\lambda^2$, so the $f$ row implies $R_{fe}=0\bmod\lambda^3$ since $R_{fg}$ is divisible by $\lambda^3$, $R_{ff}-1$ by $\lambda^2$. In the division of the middle kernel point the first entries are then $\tau e+\mathrm{unit}\cdot\beta V$, with **second $f$ entry zero**. Pair this Kummer through two letters against the marked lift with first $f\beta$ and second middle $\delta_J$. The middle term is a unit times $\tau\cup\delta_J$ and the $V$ term a unit times $\beta\cup Y_U$. There is no additional first-digit contribution since the first action on $f$ is scalar when $\alpha=0$, and the residual $f$ is orthogonal to $e,V$. The latter cup is zero since $Y_U$ is an odd scalar Kummer above zero by $\pi$ and $\beta$ belongs to $D$. Hence $\tau\cup\delta_J$ has zero invariant by local orthogonality. The argument works over every local tangent extension, dividing by the sign degree as needed. On $\alpha=0$, the primitive $z_{\alpha\beta}$ is a fixed nonzero multiple of $\delta_J$ modulo linear terms in $\beta$, by $d\delta_J=\alpha\cup\beta-\beta\cup\alpha$ and the pointwise primitive of the symmetric sum. Thus the mixed invariant vanishes, and the diagonals vanish by the self-pairing argument of middlestart:unram. The two new wild choices give zero as well, by the zero digit or the noncentral cyclic calculation.

Take a totally imaginary field of degree four. At every old finite prime away from three use the full degree-four tangent times sign algebra, with the comparisons of C28/packet.md §§4,6, retaining the local invariants. At three use exactly the two fields just specified. The local indices are $(1,1)$ on the rational copy and $(2,4)$ on the cubic by (13). The global indices before fresh decrements are
$$
             d_E=1-2+1+2=2,\qquad d_M=2-8+1+4=-1.
$$
One fresh negative decrement gives $(1,-3)$. Here $z_0=2+3=5$, $j=1$ and $t=4$. Thus §8 requires **four** modified private pairs, available by the arbitrary $b$ in §3. The only original terms at three have been replaced by terms with the same zero sum. The other old terms have common multiplicity under the sign algebra. This supplies precisely the Artin input of middlestart.tex, with the same independent residual characters.

### 9.2. No local movement at three

Here is a separate schedule conditional on the compact donor calculation of C13. At three use one odd field $D_0$ of degree $el$, absolute ramification index $e$ an odd multiple of three, residue degree $l$ odd arbitrarily large, killing the old cubic data and all required constants after adjoining the sign. Write $q=(e+1)l/2$, $w=(e-1)l/2$. The desired first local profiles in the notation above are
$$
 \begin{array}{c|cc|cc}
      &d_v(E)&d_v(M)&h&z_0\\ \hline
 e'=e_{\rm mid}&q-1&4q-2&0&0\\
 e'=f+c'V &q-1&2el-2&w&q
 \end{array}
$$
Here $e_{\rm mid}$ denotes the middle basis vector. For example the first row follows from $L=e_{\rm mid}D(-C)^\perp\oplus FD(C)$ with additive scalar dimensions $q,w$ for $C,-C$ and $\dim\mathcal U_v=el+1$. The second follows with the $-C$ axis moved to $e'=f+c'V$, the middle and two perpendicular axes using $C$, and $D(C)\cap D(-C)=0$. The quantities $h,z_0$ refer to this site only. In the second row use $\beta$ as ordered character in place of $\alpha$ after the corresponding basis choice, so the unordered column is on $U'$ perpendicular to $e'$ in the hyperbolic block. Formula (3) is still tested in the original $f,U,V$ coordinates. Since $VD\subset\Pi$, $fD$ maps onto the full defect and the $f$ projection of $X$ is injective. Thus (3) is injective on $X$ for an appropriate graph and can be made onto by sufficiently many coupled split inputs with nonzero $f$ component. The latter are available by repeating the original tame tangent and sign algebras at a prime with ramified movement. The original $\alpha$ is nonzero globally and zero at three, so such a prime exists. The places of ramified movement have the required direction by C28/packet.md (6). The use of this row requires (7) on **all** sites in the new order.

In both rows assume the remaining old wild choices have $h=z_0=0$ and satisfy the marked and symmetric comparisons. Take $M_0$ copies of the original tangent times sign algebra at every original finite prime, with $M_0$ sufficiently large and prime to three. At three add the field $D_0$ above. At every original tame prime add one field of odd degree $el$ killing the line, opposition and other needed cubic data, using a ramified scalar and the zero marked comparison from the split lines. This is possible with $e,l$ sufficiently divisible by powers of three as in tamebalance:indices. Take global degree $n=4M_0+el$, one real place and the rest complex. At any old wild place with $\alpha=\beta=\rho=0$ where one uses rational $C=0$ copies instead of part of the old algebra, require the original invariants zero and the new actual comparisons. The literal degree-four split algebra version below avoids this replacement.

Let $k_-$ be the number of negative tame fillers. Each contributes $(-1,-2)$, the positive ones zero. The initial indices are
$$
 d_E=(l-1)/2-k_-,\qquad
 d_M=\begin{cases}2l-1-2k_-& e'=e_{\rm mid},\\
                 -1-2k_-& e'=f+c'V.
       \end{cases}
$$
Indeed the retained wild copies contribute $(2M_0,8M_0)$, infinity contributes $(-(n+1)/2,-2n-1)$, and the single odd donor contributes the table. Take $l\ge2k_-+3$ and add $(l-3)/2-k_-$ good negative decrements. Then $d_E=1$, $d_M=2+l$ or $2-l$, both odd. If instead $4M_0$ rational wild copies of indices $(1,3)$ with $h=z_0=0$ are used, the initial indices increase by $(2M_0,4M_0)$ and that change is absorbed by $2M_0$ more decrements. For the literal split algebra the old invariant sum is retained with the same multiplicity. The odd donor and tame fillers all have trivial lines. These schedules assert only the index consequences of the indicated local profiles, not that a compact profile exists in every case.


## 10. The smaller local test for an ordered column

Here is the refinement of (9) analogous to middlemore:ordered, including the isotropic scalar V. For this variant require the **pointwise** unordered inclusion. Write
$$
    \beta'=\beta+k\alpha,\qquad U'=U+k f+l V .
$$
Use $\beta'$ as the ordered scalar, $\alpha$ as the remaining one. Thus in the old coordinates $Jr=(\beta,-\alpha)=(\beta',0)-\alpha(k,1)$. Assume $U'D_v\subset\Pi_v$ everywhere; equivalently $(U+kf)D_v\subset\Pi_v$ since $VD_v\subset\Xi_v$. Use compatible actual ordered first divisions at all sites where this refinement is required. The scalar ordering, transfers and cochains use the new order throughout, with the plane coordinates changed dually. For clarity the local argument below uses the old coordinates in (8), (11), with integral lifts of the same fixed base-field matrix of determinant a unit. The change of the skew pairing in two dimensions is its determinant factor on J; this is absorbed in both marked coordinates.

Replace the first part of (9) at such places by the test on
$$
                    L_v\cap(e\oplus U'D_v).                      \tag{17}
$$
At split places also impose the two provisions of middlemore:ordered:
* the first equation in (12) must be locally soluble for the indicated additive middle correction;
* when $r_v=0$, the class $\Delta_S\cup\delta_J$ must vanish locally.

It suffices to test the corrected functional additionally on the division rows $(-r^t d,\tau d)$ for $d=f,U$ at split places, and at $r_v=0$ on the row $(\delta_J,JY,0_V)$. Indeed the first obstruction for continuing the plane components of the corrected trial, after subtracting a local Kummer lift with the same first coefficient, is exactly the connecting homomorphism for the two-letter extension on the difference class. Its pairing against a kernel vector is the pairing against that vector's division row up to a fixed sign by adjointness. The V division row causes no obstruction by the projection argument below. Continuing the plane equations and subtracting the soluble scalar equations now gives the first equation in (12) by (11). In the second provision the scalar terms over zero pair to zero by local isotropy, leaving the stated cup. Alternatively verify these equations directly. In either case prescribe the middle correction additionally on their middle components. All these components belong to $G_{m,v}$, so (5) and the second part of (9) suffice to globalize the middle prescription modulo $G_{m,v}^\perp$ as before. At nonsplit places the equations in question have additive degree-two target, which vanishes.

In the third-letter argument use the ordered scalar continuation itself. In fact the ordered third discrepancy lies in $\langle\tau_v\rangle$ after the compatible identifications on the sign field, by middleaxis:ordered. This is harmless at split sites by the kernel divisions and at negative sites by sign projection. The unordered discrepancy lies on $(U+kf)D_v$ and therefore projects to $\Pi_v$. Thus the pure tests vanish even if **no** global third scalar matrix changes are allowed. For precision, with just the middle variable to choose the annihilator consists of tests with global middle restriction in $H\cap E_0^\perp$ and arbitrary local plane partners; the frozen assertion uses only this middle character. As before (5) gives a partner in $F D^\perp$, to which middlelocal:kernel applies, and the difference from any other partner is a pure test. This establishes (8) with the ordered continuation unchanged. This stronger assertion avoids losing the ordering through an arbitrary $FR$ adjustment. It is why the pointwise inclusion is used here.

In the fourth calculation one need not find a local $w_v$ in (10) at the refined sites. The separate provisions already give (12). The uncorrected plane in that trial always pairs to zero against the true $V D_v$. Indeed $\pi$ is adjoint to the inclusion up to a unit, and applied through $\lambda^2$ to the middle-corrected trial gives the $U$ entry of $S(r+\lambda Y)$, a scalar Kummer. The corresponding pairing is therefore zero by scalar duality. This proves in particular the assertion for the V division row at a split place. Thus (17) is equivalent to the same condition with $U'$ replaced by $U+k f$. This takes care of the V correction l, without requiring a choice of V letter on a global symmetric lift.

Undo the common scalar shifts as in §6. The ordered comparison gives $\partial Z_{\beta'}=0$ modulo $\langle\tau_v\rangle$. Set it literally to zero by adding the matching coboundaries of $\lambda c$ on the scalar and the corresponding plane vector on M, as in middlemore:ordered. In the original graph this is just the coboundary of the vector with the indicated top and with zero middle and bottom, since both projections are multiplied by $\lambda$. Consequently the invariant against $x_S$ is unchanged. On dividing the differences of four-letter lifts by $\lambda^2$ their first plane entry is now
$$
                  (a,b',0)=(k b',b',0),\qquad b'\in D_v .
$$
Here $b'=-\partial Z_\alpha$, $a=\partial Z_\beta$, with the sign convention of (8). The difference belongs to the local Kummer space. Its pairing against the middle-corrected trial with no $w_v$ vanishes by (17), because the only possible discrepancy of that trial is in its last letter. At a negative place take the descended component, or average after the sign-field coboundary correction; the invariant only sees that component. The subtraction against the scalar f continuation now uses the uncorrected scalar trial. The coefficient calculation of §6 is unchanged. All higher old choices have therefore disappeared with the smaller test. In particular no additional hypothesis of vanishing against the whole $fD_v$ is used.

The same reasoning with the original order gives (17) with f replacing $U'$ when $fD_v\subset\Pi_v$ everywhere. At sites where the original (9) is available one can continue to use it, together with actual local comparisons as in §4.
