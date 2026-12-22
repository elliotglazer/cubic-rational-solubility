# C25. Varying the projected obstruction without global mixed lifts

22 December 2026. Use the hypotheses, notation, construction and seed of [variation.md](variation.md), including the coherent actual elliptic lifts and their local compatibility (15) in [C12/relative.md](../C12/relative.md). Let $\Phi$ on $S_P$ be the obstruction (31) of [C12/projected.md](../C12/projected.md). The trace is the one in paper/mastersetup.tex, subsection “The trace convention”, of the project snapshot 8983a79. No Sha hypothesis is needed here.

**Claim.** In the variation search of (19), include also the old projected tests and their finite data as detailed below. All of $\operatorname{res} S_P$ survives in $S'_P$ and, for $Y\in S_P^+$,
$$
 \Phi'(\operatorname{res}Y)=n\Phi(Y)+\kappa
   \sum_i\mu_i\bigl(\psi(g_i)Y_r(h_i)-\psi(h_i)Y_r(g_i)\bigr),\tag{22}
$$
with a single convention-dependent nonzero factor $\kappa$. Hence one can simultaneously prescribe the changes on all the inherited projected tests subject precisely to annihilating
$$ \{Y\in S_P^+:Y_r\in\langle c,b_0,\psi\rangle\}.\tag{23}$$
This uses no global lift of $Y$ to the mixed Selmer. This is variation on the inherited space only, and the same prime choices simultaneously govern (19). In particular this does not assert independent control of the two formulas.

## 1. The cup and the relative trace

Put $C_0=y_0$ to free the letter $C$ for a cochain. Over $K$ take
$$ C=\beta((\psi r)\cup Y)=-\psi\cup Y_r,\qquad
 D=K_C=K(\sqrt[3]{C_0},\sqrt[3]{\bar C_0}).$$
Over $D$ the character $c$ vanishes. Hence at each place there, $X=\psi r$ locally and $Y$ has a local mixed lift with this prescribed projection. Local Kummer self-duality gives vanishing of $[C]$ at every place of $D$. Thus $C|_D=dP_Y$ by the Brauer injection over $D$, with normalized continuous primitives chosen linearly. Include $D$, the fields of these primitives, the old elliptic divisions through length two, the mixed cochains for (31), all $S_P$ coordinates and their conjugates in the finite Galois field $F$ of variation.md **before** choosing the probes. No exactness of $C$ over $K$ is needed. Old places include all their bad places. At probes and new output primes $\psi$ and the full $Y$ are literally zero locally. This proves the survival of the projected tests, using the unramified condition elsewhere and the seed comparison at old places.

Here is the precise relative construction used below. On $K$ let $S$ now denote the old set of places, and $Q$ the new probes and output primes. At $Q$ both factors of $C$ vanish as local cochains. Elsewhere outside $S$ they are unramified. Over a finite extension $E/K$ consider $a\in E^\times$ with orders divisible by three outside $S,Q$, and at each $w$ above $S$ specify a cube root $d_w$ of $a$ in $E_w$. Choose a global geometric cube root $\alpha$. Identify $\mu_3$ with $\mathbf F_3$ by $\zeta$, use $\xi=d\alpha$ in Kummer notation, and at old places write $j_w=\alpha/d_w$ additively in $\mathbf F_3$. Use the trace
$$
 \Xi_E(a;(d_w))=\mathfrak t_E\bigl(\xi\cup C,(F_w)_w\bigr),\qquad
 F_w=\begin{cases}j_w C& w\mid S,\\
                       0&w\mid Q,\\
     \text{any unramified primitive of }\xi\cup C&\text{otherwise}.
        \end{cases}\tag{24}
$$
Here and below pull back $C$ from $K$. The unramified choices exist and are immaterial by cohomological dimension one of the unramified quotient. At old places $\xi=0$. A change of global root adds the same constant times $C$ to the old terms and a global two-cocycle to the comparison. The terms elsewhere are zero or unramified, giving no change by reciprocity. Thus the trace is additive on multiplicative inputs with their local roots. It kills a global cube supplied with its global root at all old places. The norms satisfy
$$
 \Xi_E(a;(d_w))=
 \Xi_K\left(N_{E/K}a;\left(\prod_{w\mid v}N_{E_w/K_v}d_w\right)_v\right).
 \tag{25}
$$
As in the trace convention, this is the projection formula for a cup with the pulled-back absolute class and the compactly supported comparison. We include a cochain verification in §4. The choices of $d_w$ matter if $C$ is not locally exact.

## 2. The change in the obstruction

Set $a=T'/T_0\in K'^\times$. Use homogeneous representatives normalized by a $k$-linear form $l$ equal to one at the seed, nonzero on the boundary. At the old places take $d_w$ the cube root of $a$ close to one. Let $R_E$ denote the seed pair of actual elliptic length-two representatives and $N$ a global mixed cochain as in (31) with $p(R_E,N)=\eta$. Here the subscript $E$ denotes the elliptic pair, not the extension in (24).

We need a slightly more rigid choice of the new elliptic representatives than merely equality of simultaneous phases. For the two first elliptic divisions at the seed fix the actual two geometric values $a_+,a_-$ of the normalized cube roots $g$ in C12/relative.md §1. On the new points, choose the first division of the plus point with value $a_+ z$. For sign $\epsilon=+1$ choose the minus value $a_-\bar z$. For $\epsilon=-1$ choose it to be
$$ a_-\frac{\bar x}{\bar x_0\bar z}.$$
These are the required cube roots, since in the latter case the second point has $y$-coordinate $-\bar x^3/\bar y$. The derivative of multiplication defining the isogeny is nonzero and the three division choices act simply transitively on these three root values as in that note. After the local identification using $d_w$ each of the two chosen divisions is therefore the continuation of the corresponding old one, individually. Indeed the ratio of each prescribed root to its scaled continuation is a cube root of unity sufficiently near one. This uses compatible old embeddings, and it holds for every prolongation by the same identity. The next division choices change the length-two cochains only by coboundaries in the bottom constant kernel, hence trivially over $K'$. To continue actual local cochains at an old place one may divide the small point increment twice in a sufficiently small neighborhood of the identity. This is valid also above three, by first taking the increment sufficiently small.

In a global twist identification using $\alpha^3=a$, the action through length two changes by $1+\kappa_0\lambda\xi$ with $\kappa_0\ne0$. The old and new upper elliptic coordinates agree over $K'$. Thus having chosen the new actual elliptic pair $R'_E$, we may take $N'=\operatorname{res} N+\lambda u e$ for a scalar cochain $u$ enforcing $p(R'_E,N')=\eta$, by the bottom formula (12) of C12/gluing.md. The new $e$ correction disappears in projection to $P$. The differential of the mixed cochain in (31) therefore changes its contracted three-cochain by $\kappa_0\xi\cup C$.

At an old place use the same mixed local lift as before in the $d_w$ identification. The preceding individual root comparison shows that it satisfies the new (15) there, with no simultaneous translation adjustment. Changing this identification to the global one multiplies the local lift by $1-\kappa_0\lambda j_w$. This follows by applying the same deck action to $d_w/\alpha$, the inverse root ratio. The global-minus-local contraction in (31) consequently changes by $\kappa_0 j_w C$. At new ramified branches the test is zero, and at other good places the old and new comparisons are unramified. The influence of the $e$ correction is zero throughout. Summing and using the base-change trace on the old obstruction gives
$$ \Phi'(\operatorname{res}Y)-n\Phi(Y)=\kappa_0\Xi_{K'}(a;(d_w)).\tag{26}$$

## 3. Boundary norms and commutators

On the plane cubic $D_c$ in variation.md let $\mathcal H$ be the divisor cut by $l=0$. The rational function $t=T/(T_0l^3)$ has divisor $\mathcal B-3\mathcal H$ and $t(O)=1$. The interpolating meromorphic function has divisor $Z-nO$ for the degree-$n$ point $Z$. These divisors are disjoint by construction and $n>3$. Weil reciprocity on the smooth proper curve gives the equality of elements in $K^\times$
$$ N_{K'/K}a=N(Z)(t)= f(\mathcal B)/f(\mathcal H)^3.\tag{27}$$
Here $N(Z)(t)$ means the product of the values at the conjugates of $Z$, and $f(\mathcal D)$ means the product over the geometric divisor with multiplicities. In particular $f(\mathcal H)$ is a global scalar. Every individual boundary point has field **exactly** $D$ over $K$. Its coordinates recover both $\alpha_1=w_1/z_1$ and $\alpha_2=w_2/z_2$ in the boundary description of variation.md, because the intersection vertices were excluded. These generate the two required cubic root fields over $K$. Thus $f(\mathcal B)$ is a product of norms $N_{D/K}f(b)$, one for each boundary orbit over $K$.

Crucially (27) is compatible with the choices of local cube roots. By construction $f$ is arbitrarily near $1$ at old places, so every value $f(b)$ and $f(\mathcal H)$ is near $1$ there. Choose the local cube roots of $f(b)$ near one. Their norms, divided by $f(\mathcal H)$, and the norm of the chosen $d_w$ are both the unique near-one cube root of the same element. By (24)–(25) we conclude
$$ \Xi_{K'}(a;(d_w))=\sum_{b\bmod G_K}\Xi_D(f(b);(\text{near-one roots})).\tag{28}$$

On $D$ use $dP_Y=C$. A global primitive of $\xi_b\cup C$ is $-\xi_b\cup P_Y$, where $\xi_b$ is the Kummer character of $f(b)$. At old places $j_w C$ has zero invariant since $C$ is exact there, and $\xi_b=0$. At the fresh output primes the primitive has zero Frobenius reading by splitting in $F$. At a probe all boundary places but the selected one have unit values. On the selected place $P_Y$ is a local unramified character because both factors of $C$ vanish. Its reading on the chosen commutator of $g_i,h_i\in G_D$ equals
$$ \psi(g_i)Y_r(h_i)-\psi(h_i)Y_r(g_i),$$
by the same identity as in variation.md §5. The valuation is $\mu_i$. This counts one place per chosen probe over each of the two primes of $K$ there. Indeed the boundary is split, and the section has exactly one boundary value of nonzero order at the underlying $k$-prime. The other component gives the same reading for positive $Y$ since $\psi$ and $Y_r$ are positive. The tame invariant and (26)–(28) prove (22), absorbing the factor two into $\kappa$. The span assertion follows as for (20) in variation.md by taking $\psi(g)=1$ on $G_D$ and $h\in G_D\cap\ker\psi$.

## 4. Projection formula with the local root choices

Here are details for (25). Use the homogeneous cochain model with $G=G_K$, $J=G_E$, using the same free resolution on $G$-tuples for both groups. Equivalently all cochain identities may be checked in finite quotients containing the data. Choose $s:G\to\{\text{roots of }a\}$ satisfying $s(hg)=h s(g)$ for $h\in J$, by specifying one root on each left coset representative. The Kummer cocycle in this model is $s(g_1)/s(g_0)$ and the norm-root function is
$$ s_N(x)=\prod_{t\in J\backslash G} t^{-1}s(tx).$$
This is $G$-equivariant, has cube $N_{E/K}a$, and its differential is exactly the transfer of the Kummer cocycle. Transfer on tuples is the sum of the translates. Hence it commutes strictly with cupping on the right by the pulled-back $G$-cochain $C$.

For a local decomposition group $V\subset G$, the components are indexed by $t\in J\backslash G/V$. Use $V$-tuples for the subgroup $V_t=t^{-1}Jt\cap V$ and the map $x\mapsto tx$ into the global tuples. For the corresponding old component the local zero-cochain
$$ x\longmapsto t^{-1}s(tx)/d_w$$
is $V_t$-invariant as a $\mu_3$-valued cochain, with differential the restricted Kummer cocycle. The chosen $d_w$ is viewed in the local field at this embedding. Cup this zero-cochain with $C$. On $V_t$-tuples it is just the old term in (24). Transferring and summing these local zero-cochains gives exactly $s_N(x)/\prod_{w\mid v}N_{E_w/K_v}d_w$, by the double-coset partition of $J\backslash G$. At the probes and outputs the right cup factor is identically zero on every local tuple, so the zero choices transfer to zero.

For completeness at a remaining good place the subgroup's local Kummer character is unramified. In the $V$-tuple model choose an unramified representative by pulling back a homogeneous cocycle from $V/I_v$ for the image of $V_t$. It differs from the restricted representative by $du$ for a zero-cochain $u$, since they give the same character. Use an unramified primitive for the unramified product plus $u C$ as the local term. On the subgroup tuples the two representatives give the same character literally, so $u$ is constant there and the resulting local term is unramified. Under transfer the unramified terms are unramified since their arguments depend only on the images of the tuples modulo inertia. The sum of the transferred $u$ also factors through the unramified quotient, as its differential is the difference of two unramified representatives on $V$-tuples. Here the norm has orders divisible by three at these places. This treats places where the underlying field extension itself ramifies. The transferred traces now agree by the local formula $\operatorname{inv}_v\operatorname{cor}_{w/v}=\operatorname{inv}_w$, proving (25).

The remaining obstruction after (22) includes genuinely new projected tests over $K'$, which are not restrictions and cannot be inserted in (27) as fixed old cup factors. This limitation is independent of the mixed lower scalar and rank issues in (36) of C12/projected.md.

For clarity about the homogeneous comparison in §4, choose a common system of left-coset representatives containing $1$ and put $s(t)=\alpha$ on these representatives. For each local double coset take its representative from this system. Restriction on subgroup tuples along $x\mapsto tx$ then uses exactly the conjugate root $t^{-1}\alpha$ prescribed by the corresponding local embedding. Comparing this homogeneous argument with the ordinary restriction of global cochains uses the prism between the two vertex maps $x\mapsto tx$ and $x\mapsto txt^{-1}$ into $G$. On connecting edges the Kummer cochain is zero since $s(t)=s(1)$. On old places its restriction to all edges is zero, while on the new ramified places both additive factors of $C$ are zero on subgroup edges. Thus the homotopy of the three-cup has zero local term at these places. Elsewhere any terms from the homotopy on subgroup tuples are unramified because all remaining edge values are unramified characters or fixed connecting-edge constants. This verifies the identification with the ordinary local framing of (24).
