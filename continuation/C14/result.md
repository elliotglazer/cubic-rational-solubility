# C14. When can the second additive row have middle coordinate?

**Latest checkpoint, 22 December.** [branch-field.md](branch-field.md) §§1–7 and [C23/artin.md](../C23/artin.md) give a conditional solution of the active rank-one exceptional branch with arbitrary numbers of coupled inputs, including unramified $\alpha$ at three. The hypotheses include the ordered rational local comparisons specified there, two split copies of one tame rank-one completion with $\alpha=0,\beta\ne0$, the common signed graph, ordinary Schinzel and the stated three-primary finiteness assumptions. The two copies carry different local values of $y$. The final first groups are $A_E=\langle\alpha,\beta\rangle$, $B_E=\langle\tau,y\rangle$, $A_P=\langle t_f,t_g\rangle$, $B_P=\langle t_e,(0,g\alpha)\rangle$. There is no required mixed row, fourth test, or bound on the number of additional middle tests.

The new step is to obtain a preliminary ordered pair at common index one before changing the field. Write $M=L_yJ_\alpha,\ M'=MJ_\beta$ and let $z_0$ be its ternary norm coordinate from [C18/two-points.md](../C18/two-points.md). Over an extension of degree $1\bmod6$ split at the old places, all coefficients of $z_0N_{M'/M}(1+TX)$ can be kept in the same ternary space with all 27 geometric roots distinct. A smooth point at a generator of $J_\beta$, a separating tangent curve and local Abel sums give this extension. One new equal decrement makes both indices zero. Keep $y$ fixed in the rebuilt graph, prescribe independent middle tests $\mu_i$ with $dz_i=\mu_i\cup\beta$, and vary the sheet of $\beta$ at private scalar places. Over $M'$ the $z_i$ are characters, so Artin reciprocity prescribes their remaining readings for one ordinary prime-value polynomial. The paired scalar points on the final twist and one-dimensional parity make $\beta$ genuine. The last shifts on $f\beta,g\beta$ then pay the two remaining tests as in [C15/paired.md](../C15/paired.md) §5. The program check_branch.py verifies four first-order parameter models and 24 simultaneous graph models, up to eleven extra middle tests. These are finite checks only.

For the alternative with exactly four middle tests see [paired-graph.md](paired-graph.md) §4 and [C18/absorption.md](../C18/absorption.md). For the ordinary branch without an active exceptional completion see [ordinary.md](ordinary.md) §§1–5 with [C15/positive.md](../C15/positive.md) and [C15/g-defect.md](../C15/g-defect.md). The actual coupled third summand vanishes for the corrected two-letter trial by the normalized Frobenius calculation there. The simultaneous graph uses $q=2,\epsilon=0$, with the effective odd correction fixed before selecting $\gamma$. Any old internal-$g$ split-sign plane defect can be kept by matching its equal-dimensional $f$-axis projected and missing spaces. The higher comparison sums, original tangent hypotheses and ordered norm prime input in this branch are separate from those in the paired branch. The 24 simultaneous checks of ordinary.md §6 cover both choices of the effective correction and up to three old defects. The next question is whether the active argument can dispense with the ordinary prime-value conjecture.

**Status correction and later results, 22 December.** The index-zero terminal assertion in aone.tex lines 1057–59 is unjustified. See scalar-audit.md §1 for a finite countermodel. Every terminal argument below invoking that assertion requires an additional, separate scalar genuineness hypothesis. The conditional first-space graphs and local calculations do not depend on it. The working replacement is the single scalar radical of scalar-audit.md §4 or ordered-graphs.md §1, with the terminal computations of C15. For the detailed new local arguments at three see wild-change.md (ramified first character) and isolated.md (one isolated pair). See ordered-graphs.md §2 for a second first-space option with a flagged outstanding scalar gauge.

Snapshot 8983a79. I use §§102–103 (paper/aone.tex, alocal.tex), and the conventions of grassmann.tex, jointgraph.tex, middlegraph.tex, middledirections.tex. The two new conclusions here are an obstruction to the mixed variant and a simultaneous **conditional** construction for two first-space patterns. Neither conclusion proves existence of suitable local input for every surface.

## 1. A necessary test before choosing any global graph

Write $E=E_0=\{c:(c,0)\in L\}$, $\Pi=\pi_F L$, $\Xi=L\cap FU$, with $U$ the sum of the additive local spaces, $U^*$ the odd sum, $D\subset U$ the scalar condition and $F=\langle f,g\rangle$. Write
$$
 C:\Pi\longrightarrow U^*/E,\qquad C(v)=[a]\quad ((a,v)\in L).
$$
This is the actual middle cost, well defined place by place. In aone:zerogroups, $g\beta\in\Pi$. The middle projection $J=H^\perp$ of relaxed global odd classes must meet $E$ trivially, as the three displayed plane projections in $B_P$ are independent. Thus a nonzero $h$ above $g\beta$ requires $C(g\beta)\ne0$. More precisely $C(g\beta)$ and $C(f\alpha)$ must be independent since the latter is a unit times $[\sigma]$, $\sigma=\tau+\rho$, and $h,\tau,\rho$ are independent. A pure $g\beta$ at every place gives an extra global Selmer row on **any** twist satisfying the specified additive hypotheses. This observation survives arbitrary choices of $H$. Adjoining a global pure-middle row and adding it to $g\beta$ cannot give the asserted three-dimensional $B_P$.

Likewise $C(f\beta)$ must be outside $\langle [\sigma], C(g\beta)\rangle$ whenever $f\beta\in\Pi$. Otherwise $f\beta$ also lifts globally. In particular, if every place has $\beta_v$ proportional to $\alpha_v$, then $C(g\beta)=0$ by purity of the marked first row. More generally places supporting a nonzero middle cost must have $\beta_v\notin\langle\alpha_v\rangle$. These are local tests on the actual projections. A count of dimensions omits them.

## 2. A simultaneous construction with no plane defects

The following version is sufficient, with no necessity claim for the auxiliary transversality assumptions. Assume the local and relaxed setup of jointgraph:global with $D^\perp$ opposite scalar, both relaxed maps injective, and indices $d_E=\dim A_E-\dim B_E$, $d_B=\dim B_P-\dim A_P$ already chosen. All tests and constructions are over $\mathbf F_3$. Put
$$
 W=U/D,\quad w=\dim W,\quad P=\Pi/FD\subset F W,\quad p=\dim P,
 \quad T=\pi_e L,\quad G=\pi_e(L\cap(U^*\oplus FD)).
$$
Require
$$
 FD\subset\Pi,\qquad \Xi\subset FD. \tag{1}
$$
Then $P\xrightarrow{\sim}T/G$ via the middle cost, because its kernel is the image of $\Xi$. The torsion rows and mark are locally present, and $g\tau,gy$ are pure in $L^\perp$, where $\tau,y\in D^\perp$ are independent. In particular the map on $P$ evaluating both plane components against $\tau,y$ has only the two $f$-readings. Require rank two on these readings. Call its kernel $P_0$, of dimension $p-2$. On $T$ use the evaluation maps induced by $\alpha,\beta$ as local additive classes. Require both to kill $G$, which for $\alpha$ follows from $t_f$. Also require
$$
                              y\notin T.                       \tag{2}
$$
This last convenient hypothesis can be supplied at a direct sum split place with $\rho$ unramified nonzero, $\tau$ ramified, $b=0$ there, and $y$ a nonzero multiple of $\tau$. Indeed $T_v=\langle\tau+\rho\rangle$. This choice assumes the evaluations $\rho\ne0,b=0$ are compatible. When $b$ is a nonzero multiple of $\rho$, this example is unavailable.

Here are two applications of one construction.

* **Mixed.** Take $d_E=d_B=0$, $R=\langle\alpha,\beta\rangle\subset D$, and $r=2$. Let $S\subseteq G$ contain $E,\sigma$, all local middle corrections for $gD$, and, at split places with $\alpha_v=y_v=0$, the local $\beta_v$ identified with an odd class. All local terms in this definition are extended by zero. Require
$$
 C(g\beta),[\sigma]\ \text{independent in }G/E,\qquad
 C(f\beta)\notin S/E,\qquad
 \beta|_{P_0}\ne0.                                             \tag{3}
$$
Here the last map uses $P_0\to T/G$. This gives aone:zerogroups with $j=0$, including the three local properties about $\mathcal U$ and independence of the indicated odd rows.
* **Pure.** Take $d_E=1$, $d_B\le0$ even, $R=\langle\alpha,\beta,\gamma\rangle\subset D$, $r=3$. Assume $gR$ is locally pure and $u_*=(\beta,fy)\in L^\perp$ locally. In particular $\beta$ kills $G$ and $P_0$. Require
$$
               [\sigma],C(f\beta), C(f\gamma)
                         \text{ independent in }G/E.           \tag{4}
$$
Use $S=E+\langle\sigma\rangle$. Arrange $\gamma$ on the old sites perpendicular to $\rho,b$ and add a private pair as described below so it is detected by $E$. This gives $A_E=R,\ B_E=\langle\tau,y\rangle$, and
$$
 A_P=\langle t_f,t_g,u_*,v_*,(\mu_i,0)_{1\le i\le -d_B}\rangle,\qquad
 B_P=\langle t_e,(0,g\alpha),(0,g\beta),(0,g\gamma)\rangle .
$$
The $\mu_i$ are private and independent modulo $R$, and $\mathcal U\cap R=\langle\alpha,\beta\rangle$. This is the stage **before** aone:privatepair. No assertion about its required two private charges or the remaining fixed tests is implicit.

In both cases take $\rho\ne0$, and $\alpha,\beta$ independent. The existing local data must come from one comparison at each old place with its specified $y_v$, including any needed pure second trials. The construction produces a global $y$ with those prescribed localizations, without assuming it is initially global. All assertions about annihilation by $\alpha,\beta$ or prescribed costs are assertions for the sum of local dualities. For a direct sum such as $G$, annihilation is place by place.

### Supplementary places and the arithmetic setup

Use arbitrarily many additional direct sum places of the second kind of middlegraph.tex. As in middlestart.tex, choose them split with positive Frobenius trivial on the lines, $\rho_j\ne0$ unramified and ramified scalar $\tau_j$. The middle line is $\sigma_j=\tau_j+\rho_j$, both plane lines are $D_j=\langle\tau_j\rangle$. Write $U_j=A_j\oplus B_j$ with $A_j=D_j$, $\sigma_j=A_j^*$, $\tau_j=B_j^*$, normalizing evaluations to one. Use $y_j=0$ here. Then $b_j=c_j\rho_j$. If $b,\rho$ are independent we can take the $c_j$'s arbitrarily, in particular take many of both values 0 and 1. Otherwise omit $b$ as an extra constraint. These prescriptions are compatible on the positive line kernel because the two additive characters account for the full line quotient and the two signs separate additive from odd characters. At these places $P,G/E,T/G$ do not change and $E$ gains $A_j^*$. Thus all old tests (1)–(4) are unchanged. Any additional primes needed to obtain the global initial $\tau$ are included in the old data. In the argument of middlestart.tex on the initial scalar, the functional to be cancelled need only annihilate the line characters $\alpha,\beta$, and these belong locally to $D$. The extras with lines split can have zero comparison. The chosen relaxed dimension must be $\dim H=w+d_E$ as in that argument.

In the pure case allow an old part of $\gamma$ on two identical coupled places with opposite values. Take the additional private part on $A_j$ at a pair of identical new sites with opposite values (in normalized coordinates), with the same $c_j$. It pairs to zero with $\rho,b$ in the sum and is detected by $E$. Use $b_j=0$ at the pair if needed for the pure second trials. The torsion comparison on $g$ then has zero extra second middle and plane, since $\alpha,\beta,b$ vanish. This gives the second $g$-trial above a local multiple of $\tau$. For (4), two coupled split places where $C(f\alpha)$ is nonzero and $\beta/\alpha$ takes different values force independence for the first two entries. Opposite $\gamma=\pm\alpha$ on two identical copies of one such place gives the third independent entry. These are sufficient local tests. Two such places do not follow from a global rank count.

### Constructing the additive tests

Write $J=H^\perp$. We shall have $H\cap D=R$, $J\cap D^\perp=\langle\tau,y\rangle$, and $J\cap E=0$. Since $\dim L=\dim E+2\dim D+p$, the index identity is
$$
 \dim E=w-d_E+d_B-p,\qquad
              \dim(H\cap E^\perp)=p+2d_E-d_B.
$$
The second equality uses $J\cap E=0$, which will be enforced. Define a space $Y$ with this latter dimension as follows.

In both cases start with $\alpha,\beta$.
In the mixed case add a test $\theta$ on $T$ killing $S$ and reading one on $C(f\beta)$. Add $p-3$ tests killing $G$ whose restrictions together with $\beta$ form a dual basis on $P_0$ (with $\beta$ as one of the basis vectors). Hypothesis (3) gives $p\ge3$. In the pure case add two tests killing $S$, dual to $C(f\beta),C(f\gamma)$; then $p-2$ tests killing $G$ dual to $P_0$; and $-d_B$ private tests zero on the old part. These choices exhaust the indicated dimensions.

Extend the nonprivate tests as functionals from the old $T$ to $U^*$ annihilating $y$, possible by (2). The new tests should have only $B_j$ components at the supplementary places, ensuring they still kill $E$. Use these components to annihilate $\tau$ and also $b$ when independent of $\rho$, since the rows of values are the constant row and $(-c_j)$. Annihilation of $\rho$ follows from annihilation of $\sigma,\tau$. Use additional disjoint pairs with opposite $B_j$ components and equal $c_j$ to give every new test a distinct private coordinate modulo $D$, disjoint from the $\gamma$ pair. For the private tests these are their only components. Thus $Y\cap D=\langle\alpha,\beta\rangle$. In the mixed case all these tests annihilate $S$, so the two local annihilation requirements in §102 hold place by place once $\mathcal U=Y$.
### Completing one graph

In the mixed case fix an old representative $h_o\in T_o$ of $C(g\beta)$, and give $h$ supplementary components $h_j=d_j\sigma_j$; choose the row $(d_j)$ outside the span of the constant row and $(c_j)$. This is a legal choice at every such site. It annihilates $Y$. The desired annihilators of $H$, in addition to $\tau,y$, are now
$$
     \sigma,\qquad h\text{ in the mixed case},\qquad
                      b\text{ if independent of }\rho .        \tag{5}
$$
Their restrictions to the supplementary $A$ components are independent. In the pure case they annihilate the chosen $\gamma$. They also annihilate all of $Y$. On the old coordinates $\sigma_o$ and, if used, $h_o$ are independent modulo $E_o$. The subscript $o$ here excludes all $m$ supplementary places, including the $\gamma$ pair.

Let $W^0=\ker(\tau,y\mid W)$. Write $H=R+\operatorname{graph}(M)$ for a section over $W^0$, taking a vector representative of each lift in $U$. On the images of $Y$ modulo $D$, use its specified lifts. We need the evaluations of $H$ on $E$ to be onto $E^*$, subject to (5).

First choose the old $D_o$ components of this graph. Before setting the supplementary $A$ components, the list of readings is
$$
 E_o,\quad \sigma_o,\quad h_o\text{ if used},\quad
                 b_o-\sum c_j B_j^*\text{ if used}.
$$
It is onto on $U_o\oplus B$ subject to $\tau_o+\sum B_j^*=y_o=0$. Indeed $y_o\notin T_o$, $\sigma_o,h_o$ are independent modulo $E_o$, and the two supplementary rows $1,c$ are independent when the last constraint is used. Modulo the image of $D_o$, surjectivity is already automatic on $W^0$. To cover that image as well, take sufficiently many fresh vectors in the common kernel of the rows $1,c$ on $B$, disjoint from the previously used inputs of $Y$. Set their $D_o$ coordinates to preimages of a basis of the missing image. This respects $Y$, on which the displayed readings all vanish. The displayed list on the graph is now onto.

Next use as many linear coordinates on the supplementary $A$ components as there are rows in (5), to make (5) zero. Surjectivity just proved gives the old $E_o$ readings and these constrained supplementary $E$ readings independently. The remaining supplementary $A$ coordinates are arbitrary. In the pure case the private $\gamma$ already gives one independent vector there, because all constrained readings of its supplementary part vanish and $E_o$ kills its old part. Use the free coordinates to complete an isomorphism $H/Y\to E^*$. This is possible by the dimension identity, extending the already assigned zero readings on $Y$. Concretely the kernel of the surjective constrained readings modulo $Y$ has the remaining dimension, and the vector $\gamma$, when present, has an already specified nonzero image in that dimension. This proves $J\cap E=0,\ H\cap E^\perp=Y$. The scalar assertions follow by projection to $W$.

### Exact threefold intersection

The space $V=\Pi\cap FH$ maps onto $P_0$ with kernel $FR$: any lift in $FH$ of an input in $P_0$ belongs to $\Pi$ by (1). Its vector $v$ lifts into $B_P$ precisely if $C(v)$ vanishes on $Y$, since $(H\cap E^\perp)^\perp=J+E$. The lift then is unique. In both cases the chosen tests killing $G$ and dual to $P_0$ (including $\beta$ in the mixed case) force the input in $P_0$ to vanish. For $v\in FR$, in the mixed case $\theta$ kills $gR,f\alpha$ costs and detects $f\beta$. In the pure case the two dual tests exclude $f\beta,f\gamma$. All claimed survivors lift by their specified middle terms. This proves the asserted $B_P$ exactly. The displayed $A_P$ rows belong locally and globally and are independent by projection and the scalar independence. Their dimension equals $\dim B_P-d_B$, which proves equality. The odd independence claims in the mixed case follow from the supplementary rows $1,c,d$, the independence of $\sigma,h$ modulo $E$, and $y\notin T$. The same argument with no $h$ gives independence of $\tau$ modulo $y,\rho$ in the pure case.

Finally apply grassmann:formula retaining $\alpha,\beta$ and $\rho,b$ (using a basis for the latter span). They are actual unrestricted global characters throughout. The new $H$ contains the former and annihilates the latter and the initial $\tau$. Positive line-kernel prescriptions have exactly the required compatibility since the whole additive line quotient is $\alpha,\beta$, the sign is independent, and the new ramification is private. At switch places $\alpha,\beta,\rho,b$ vanish, so all first conditions are direct sums of the same scalar line. Thus one pair $H,J$ controls the full first spaces on one twist, and the full additive middle tests localize exactly to $Y$. At such places $y$, and $\gamma$ if used, may be nonzero multiples of the new scalar torsion digit. The pure second trial on $g$ then follows from the first-kernel torsion trial since $b,\alpha,\beta$ vanish, up to a permitted pure $gD$ difference. For $y$ use the comparison on the $f$ torsion vector multiplied by $\lambda$, allowing its actual middle correction as in the auxiliary-switch paragraph of aone:mixed. This does not require $\gamma,y,h$ to be known globally before the graph operation.

## 3. Local source of a nonzero middle cost away from three

Assume the ordered diagonal setting at a split finite place $v\nmid3$. Work in the orthogonal coordinates where the middle and the two diagonal plane axes have equal norm modulo three. This normalization holds for the label dot product on $e=(1,1,-1,-1)$, $f=(1,-1,1,-1)$, $g=(1,-1,-1,1)$, up to the two diagonal alternatives. All three norms are $1\bmod3$. It is essential here to use the actual normalized plane metric.

Assume $\alpha_v=0,\ \beta_v\ne0$, and the scalar Kummer condition contains $\beta_v$. If $\tau_v\ne0$, then $D_v=\langle\tau_v\rangle$; $t_g$ already makes $g\beta_v$ pure since the grades identify. For $\tau_v=0$ the scalar line is unramified and $\rho$ is unramified by aone:oppaway. Therefore inertia $R$ on the threefold is $1\bmod\lambda^2$. Under the semistable inertia hypotheses used in scalaraway:all and middlemore:away, $R=1$ or its difference from the identity has square zero and rank one. In the former case the unramified condition gives purity. In the latter, the leading digit of $R-1$ cannot be skew (odd rank), so $R=1\bmod\lambda^3$. The fixed lattice is the orthogonal complement of a primitive isotropic $z$. Its reduction $z=(z_e,z_f,z_g)$ has **all three entries nonzero**, by equality of the three reduced norms.

Let $\theta$ denote the Frobenius eigenvalue on the quotient by the fixed lattice. By the argument of middlemore:away (its toric quotient input is used here), $\theta=1$ or $v_\lambda(\theta-1)=1$. In the latter case every first Kummer is unramified and $g\beta_v$ is pure. In the former the exact first space is
$$
        \Lambda=z^\perp\otimes\mathrm{unr}
                   +\langle z\rangle\otimes\mathrm{ram}.
$$
Indeed the two unramified directions come from solving $(Q-1)x$ on rational inertia invariants, where it is invertible, and a rational $Q$-fixed lift of the quotient vector can be scaled to have $(R-1)x=z$, giving the ramified direction. This uses the same torsion calculation as middlemore:away. Here $E_v=0$, $C_v(g\beta_v)=-(z_g/z_e)\beta_v\ne0$. Additionally $G_v$ is the unramified middle line and $P_v$ is one-dimensional. Necessarily $y_v=0$, since $gy_v$ is pure and the scalar line is unramified. This local summand of $P$ lies in $P_0$ and $\beta$ evaluates nontrivially on it via its ramified middle. This simultaneously supplies the first and third conditions of (3) if $[\sigma]\ne0$ elsewhere: at this site $\sigma_v=0$, since $t_e$ with $\alpha_v=0$ is pure middle. The middle terms for all $gD_v$ are unramified, as required in defining $S$.

At two coupled split tame places with $\alpha\ne0$ and distinct values of $\beta/\alpha$, the second condition of (3) follows provided $S$ is the minimal stated subspace. In the coupled formula of middledirections:coupled the unramified projection has direction $f$, so $gD_v$ is pure. The middle cost of $f\alpha$ is nonzero and $E_v=0$; the cost of $f\beta$ is the corresponding local multiple. This shows exactly where two different slopes enter.

These local computations isolate candidate sources; they do not yet guarantee that such an exceptional inertial line and the required original Kummer comparisons occur simultaneously. In particular $\alpha,\beta$ independent globally is insufficient to cite this case without checking the localizations.
### The exceptional unramified central comparison

In the nontrivial rank-one inertia case just considered, the alternative $\theta\ne1$ in fact drops out in the ordered model. The first Frobenius digit $\mathrm{diag}(\rho(Q),0,0)$ preserves the reduction of the inertia-fixed hyperplane: invariance under $Q$ implies invariance under $(Q-1)/\lambda$ on the saturated fixed lattice. Since all components of $z$ are nonzero, $\rho(Q)=0$. Thus $Q\equiv1\bmod\lambda^2$, forcing $\theta=1$.

One can take a local comparison with $y=Z=0$ in this case. At $\alpha=\tau=0$ the mark on Frobenius is $(0,\beta,0)$ in bottom, middle, top coordinates. In the graph lattice write the threefold projection after multiplication by $\lambda$ as $(\lambda m,p)$. A lift with this reduction requires $m\equiv\beta,\ p\equiv0,\ d\equiv0\bmod\lambda$. Take $p=-\lambda gY$ solving the *integral* orthogonality equation to the primitive isotropic generator, possible since $z_g$ is a unit. Use $d=0$. This vector lies in the inertia-fixed fivefold lattice, since the scalar is unramified. Solve $(Q-1)x$ equal to it on the rational inertia invariants. The resulting torsion difference cochain is unramified, has the prescribed reduced mark, and its scalar $f$ entry is identically zero. In particular it gives all necessary local continuations including $y=Z=0$. This argument does not require a division in a variable number field.

## 4. Tame places with ramified $\alpha$. A second obstruction

In the same norm-one diagonal setting, take $\alpha(I)=A\ne0$, $\beta(I)=rA$ on a tame inertia generator. The local sign splits. Assume $\alpha,\beta$ both lie in the scalar line as required for aone:zerogroups. Take Frobenius killing both. Write $t=\tau(I)$ and $B=b(I)$. Then $t\ne0$ and $\tau(Q)=0$. The normalized first digit on $e,f,g$ is
$$
 N=\begin{pmatrix}\rho(I)&-A&0\\-A&0&0\\0&0&0\end{pmatrix}.
$$
The two nonzero eigenvalues reduce to elements of $\mathbf F_3^\times$ by the tame eigenvalue argument of scalaraway:all. Their product is $-1$, hence they are $1,-1$, giving $\rho(I)=0$. The actual inertia operator has three distinct eigenvalues in $\mu_3$, one equal to one. Thus it has order three. The first Frobenius digit vanishes by commutation. After scalar division its second digit is skew and commutes with the symmetric $N$, which has distinct eigenvalues, so it vanishes as well. In particular $b(Q)=0$. The coupled formula of middledirections:coupled now gives the ramified part of the first Kummer condition as
$$
                 x_e=-(A/t)x_f .
$$

A scalar torsion lift of $\tau$ on $g$ acquires second-letter corrections $(B,f\beta(I))$ on inertia and zero on Frobenius. Indeed the graph identifies the threefold plane block with the scalar block minus $\lambda^2G^{-1}D$ through the second digit. Thus the $f,g$ entry is $+\beta$, and the middle entry is $b$ by middleprobe:digits. Subtract $-A/t$ times this torsion lift from the marked comparison through two letters. Its inertia correction has middle $\beta(I)+AB/t$ and $f$ entry $y(I)+A\beta(I)/t$. The ramified relation therefore forces
$$
                         y(I)=rt-B.                            \tag{6}
$$
The pure two-letter $g\alpha$ trial requires $B=-rt$, by the same ramified relation. For the trial $V_2=(0,g(y+\lambda Z))$ above $gy$, subtraction of $y(I)/t$ times the torsion lift shows that the required second middle on inertia is
$$
                   \frac{y(I)}{t}(B+r t)=(r^2-B^2)t.           \tag{7}
$$
The $g$-difference on the second letter lies on the ramified scalar line and is locally pure; the other differences have zero Frobenius. Thus (7) is exact. In particular one cannot cite dimension or first-letter purity as proof of the two-letter assertion. At a single switch of frame $\beta\mapsto\beta+c\alpha$ the slope changes at every site at once.

## 5. Corrected two-letter trial for the mixed variant

The following modification of aone:mixed applies when the old pure $V_2$ fails. It is conditional on the remaining cochain, terminal-prime, global graph, and finiteness inputs of §102. The substantive new freedom is a second middle letter and a genuine scalar correction on either plane axis.

Keep the hypotheses of §2 mixed **except** for the pure $V_2$ through two letters. Assume that for the given scalar $y,Z_v$ there is a local two-letter Kummer
$$
                   (\lambda k_v,\ g(y+\lambda Z_v))
                          \quad \text{in grade }A,
$$
where $k_v$ is odd, and that the resulting cost $k=(k_v)$ lies in $G$. Here and below equality of local higher representatives is up to permissible local coboundaries. At the tame coupled places (7) is such a cost. Use $k_v=0$ when the pure trial works. Keep the pure *first* $gy$ hypothesis. We seek
$$
   V_2=(\lambda\nu,\ g(y+\lambda Z)+
                  \lambda(f\delta+g\epsilon)),\quad
       \delta,\epsilon\in\langle\alpha,\beta\rangle             \tag{8}
$$
with a global odd $\nu$. Here $\nu$ is a new symbol, distinct from the additive tests of §§1–2.

If $[k]$ belongs to $\langle [\sigma], C(f\beta), C(g\beta)\rangle$ modulo $E$, take $\delta,\epsilon$ cancelling it by $C(f\delta+g\epsilon)$ and set $\nu=0$. Otherwise take $\epsilon=0$ and $\delta=c\beta$, choosing $c$ to annihilate $k+C(f\delta)$ on the test $\theta$ of §2. It annihilates every other chosen test because $k\in G$, and $\alpha,\beta$ annihilate $G$. Give this cost a representative $\nu_o\in T_o$ and lift it globally exactly as for $h$ in (5), using one more independent row on the supplementary $A$ coordinates. The proof applies verbatim because $\nu_o$ is independent of $\sigma_o,h_o$ modulo $E_o$. This ensures that $\nu$ and $h$ are independent modulo $y$ and can both have zero reading at the terminal primes. On all new graph sites $\nu$ is on the local middle line, which is sufficient in (8). In either case (8) is locally Kummer with the specified scalar $Z_v$. It is an actual global two-letter Selmer class at the terminal twist, once $Z$ is supplied by the ordered point. No global $\nu$ is asserted if the stated cost condition fails.

### Secondary pairing when $\nu\ne0$

The third middle cochain $K$ for (8) satisfies
$$
 dK=-b\cup y+\alpha\cup\delta-(\tau+\rho)\cup\nu .              \tag{9}
$$
This comes directly from middleprobe:digits. The third $g$ equation is the scalar one over $y+\lambda(Z+\epsilon)$, since $D_{gg}=0$, the first $g$-coupling vanishes in either direction and the middle first letter is zero. The $f$-defect does not pair with $w=(h,g\beta)$. A cochain $K$ exists by local continuation and degree-two injection. At a terminal scalar twist the scalar $\epsilon$ is genuine by the argument in aone:mixed. Therefore in computing the secondary pairing with $w$ one can extend the $g$ entry in (8) by actual scalar points, and use (9) on the middle. With $l_v$ the actual local third middle and $c_v$ the third $g$ difference from this scalar trial, the sum is
$$
       \mathcal N=\sum\operatorname{inv}_v
             \left(h\cup(l_v-K)+G_{gg}\,\beta\cup c_v\right) .  \tag{10}
$$
Only this sum is needed. Before obtaining global scalar points its local version uses local scalar continuations. Changes of scalar continuations pair to zero with $\beta$, and changes of threefold continuations pair to zero with $w$.

For the preliminary auxiliary switch paying the $\beta$-test take $\nu(p)=h(p)=0,\ y(p)=\tau(p)=1$ and the other prescribed zero readings of aone:mixed. Thus $\nu,h$ stay fixed. The new sites use $\delta=\epsilon=\nu=0$ locally and the same torsion comparison as §102. Calculate the baseline (10) only **after** this switch. At the ordered terminal operation require $\nu=h=y=0$ locally at the new sites. At the old split sites any common frame change adds a multiple of $\nu_v$ to $l_v$. This has zero pairing with $h_v$: both belong to $G_v$, isotropic there because local lifts with plane entries in $FD_v$ pair trivially, and $D_v$ is isotropic. At nonsplit sites the cup of two odd classes is zero in additive degree two; after restriction to the sign field the invariant of the same cup remains zero. The third $g$-difference is unchanged under a common frame because the entries match through the second letter. In particular this comparison also applies with the terminal $Z$ obtained using the ordered point.

Choose a primitive $dz=h\cup\nu$ over the old set, by the same local vanishing and degree-two injection. Write $\xi$ for the terminal scalar change and $K'$ for the new middle primitive. Then
$$
 d(K'-K-(\xi\nu))=\nu\cup\xi,\qquad
 h\cup(K'-K-(\xi\nu))+z\cup\xi
                            \quad\text{is closed}.
$$
The product in parentheses is pointwise. At old places $\xi=0$ on the local sign group, using restriction and division by two at nonsplit places. At new places $h=\nu=\beta=0$. Reciprocity on the closed cochain gives the change of (10), up to the common pairing normalization, as the sum of the new readings of $z$ weighted by the twist residues. Indeed at new sites only the second summand of the closed cochain survives, while the change of (10) is the negative of the old first summand. The same computation uses restricted cochains at nonsplit sites, where the two representatives of the scalar change differ by a coboundary. Positive commutators dual to $h,\nu$, zero on $y$ and all additive characters, vary this reading freely over the nonnormal cubic of $y$. They leave all scalar primary and lower gauge readings unchanged, since the only odd-odd term of the latter is $b'\cup y$. Both test elements have $y=0$. Thus the terminal choice can impose $\mathcal N\ne0$ on the same twist.

### Secondary pairing when $\nu=0$

Now $dK=-b\cup y+\alpha\cup\delta$, independent of the twist with $y$ held fixed. Formula (10) still applies, with $Z+\epsilon$ for the $g$ continuation. If $b\ne0$, after paying the $\beta$-test take the switch $c=1,d=0$ in aone:mixed. The commutator dual to $b,y$ still varies $K$ freely. If $b=0$ and $\delta$ has nonzero $\beta$-coefficient, use the same switch with commutator dual to $\alpha,\beta$. Here the $\beta$-test stays unchanged because $d=0$. In the last case $b=0,\ \delta\in\langle\alpha\rangle$, $K$ can be taken a multiple of the square primitive of $\alpha$, zero at all new sites. The $B_3$ commutator argument for $b=0$ in aone:mixed therefore applies unchanged. Indeed both $\delta,\epsilon$ vanish at all auxiliary sites, and the $g$ trial on the old sites still agrees to two letters with its scalar trial. With $b=0$ a first-kernel coboundary on $g$ has zero third middle and the same third $g$ entry on both sides, as in §102.

In every case the final addition of $\lambda V_2$ to the matched class adds $\lambda^2\nu$ to its middle and adds the genuine scalar combination $\lambda g(y+\lambda Z)+\lambda^2(f\delta+g\epsilon)$ to its plane. Thus the remaining terminal argument is the one in aone:mixed. This extension concerns the mixed variant only; replacing a pure two-letter trial in aone:criterion changes that proposition's fourth-letter comparison and requires a separate argument.
## 6. No middle cost for $g\beta$ at the original completions above three

Assume the ordered diagonal setting of §103, $\beta_v\in D_v$ and the marked comparison at the original completions. Work over $H=K$ or $K(i)$ as in scalarplane.tex and alocal.tex, with depth $v(\lambda)=1$. Use the assertions alocal:beta and alocal:deepfull as inputs for the indicated local families. Then
$$
                         (0,g\beta_v)\in L_v.                  \tag{11}
$$
This conclusion concerns first letters. It needs no independently chosen global frame at these places, since the residual $g$-axis is unchanged under the allowed lift adjustment.

If $\alpha_v\ne0$ is unramified, alocal:beta gives $\beta_v$ proportional to $\alpha_v$, so use the marked first letter. If $\alpha_v$ is ramified, alocal:deepfull gives (11). Indeed the ordered ramified case is in the two isolated opposite pairs situation by alocal:beta and scalarkummer:ramified, with $h\ne0$, and the scalar membership gives the required input. The case $\beta_v=0$ is automatic.

It remains to prove (11) for $\alpha_v=0,\ \beta_v\ne0$, which is not covered by the nonzero-$h$ hypothesis of alocal:deepfull. By alocal:beta the character $\beta_v$ spans the unramified line $U_0$. The scalar coefficient class $C=[c]+[x\bar x]$ is a unit since the torsion character $\pm C$ and $U_0$ are both in the scalar Kummer space and the unramified line annihilates exactly the units. Both $p,q$ vanish over $K$, since restriction through the degree at most two is injective. Thus $[x]=[y]=[x-1]=[y-1]$. Normalize $v(s)\ge0$, and $s\equiv1\bmod 3$ in the unit case as in §103. The nonintegral case is excluded: depth $-1$ or $-3$ of $x,y$ would give $x/(x-1)$ equal to one plus a term of depth 1 or 3, respectively, a noncube over $K$ (the residue equation at depth three on $\mathbf F_3$ has zero image). For larger pole depth alocal:beta proves $\beta_v=0$. In the integral cases below $[x\bar x]$ is a unit, so one can and does choose $c$ to be a unit.

* Suppose $v(s)>0$. Then $x,y$ have common residue $1/2=-1$, and $v(x-y)\ge6$. The isolated pair calculation of scalarplane:one gives the pure first pair direction $f_1\mathscr D(C)$, hence $f_1 U_0$. To get the second, take the infinity disk with $u=1/T,\ z=1/(Wu)$ in the equation $W^3=cT(T-1)(T-x)(T-y)$. Then
$$
                  u=c z^3(1-u)(1-xu)(1-yu).
$$
Choose $z$ of depth one, solving near $u=0$ by the unit derivative. Varying its leading coefficient gives every nonzero leading coefficient of $u$ at depth three, so one can arrange $[1-u]\ne0$ using the residue trace description of the last unit line. In the three evaluation coordinates of scalarcluster.tex the first two functions are
$$
          (1-xu)(1-yu)/(1-u),\qquad (1-xu)/(1-yu).
$$
Both are one modulo depth four by $1-x-y\equiv x-y\equiv0\bmod\lambda$, and hence are cubes. The last function is $1/(1-u)$. The point minus infinity thus gives pure $f_2U_0$. This suffices for either diagonal $g$.
* Suppose $v(s)=0$. In this integral case $v(y)=v(x-1)\ge3$ by scalarplane:one. Equality would make $[x/\bar x]=p+q\ne0$, since $x=1-\bar y$ and conjugation negates the leading depth-three term. Hence the two gaps have depth $>3$, and since $x$ is a cube and $p=q=0$, they are cubes too. Their common depth is at least six. The isolated pairs $(0,y),(1,x)$ give both internal differences on $U_0$: this follows from the first part of scalarkummer:twin, or directly from points near each branch with the other pair's factors constant modulo cubes. Their scalar coefficients are $C$. The same infinity-disk calculation just used gives a third independent vector. Indeed $x\equiv1,\ y\equiv0\bmod\lambda$, and in the four label entries $[T-t_i]=[1-t_i u]-[u]$ the two entries in each close pair agree while the two pairs differ by $[1-u]\ne0$. Projection modulo constants gives the differences of the two pair sums. Together with the internal pair differences these span the entire three-dimensional label space on $U_0$. This gives (11) in either diagonal orientation.

Restriction and normalized corestriction descend (11) to the original local grade. The additional completions in alocal:donors split the lines, so $\beta$ is zero there. For the original-plus-line-split schedule the only possible mixed source is now the exceptional tame inertia in §3, since at every tame split place with $\alpha_v\ne0$ the scalar line forces proportionality, and the remaining cases were handled there.

### Reproducible independent checks

Run $\texttt{python3 check.py}$ in this directory. For seeds 7, 23, 101 it constructs finite-field witnesses satisfying the simultaneous intersection tests in §2. For $(d_E,d_B)=(0,0),(1,0),(1,-2)$ the dimensions $(\dim A_P,\dim B_P)$ are respectively $(3,3),(4,4),(6,4)$ in all three runs. The script checks full annihilators and exact intersections, the private test support, the exceptional $g\beta$ obstruction, and the 36 choices of $A,t,B,r$ in (6)–(7). Its $N$-summands for the pure variants are formal local vector spaces of the required excess. These finite checks do not produce arithmetic donors or identify a cubic surface.
## 7. Allowing defects on the $f$-axis and all ranks at index zero

Here is a common generalization useful for C15. Retain the notation of §2, including the supplementary coordinates and assumption $y\notin T$. Replace (1) by
$$
 FR\subset\Pi,\qquad gD\subset\Pi,\qquad
 X=\operatorname{im}(\Xi\longrightarrow FW)\subset fW,\qquad
             \dim X\le z:=\dim FD/(\Pi\cap FD).
$$
Write $P=\operatorname{im}(\Pi\to FW)$, $p=\dim P$, and $Z=FD/(\Pi\cap FD)$ of dimension $z$. The actual object $P$ now maps onto $T/G$ with kernel $X$. Keep $\alpha,\beta$ annihilating $G$. The $f$-readings of $\tau,y$ on $P$ have rank $q\le2$, and $P_0$ is their kernel. For the two original cases in §2 take $q=2$. The $g$-readings vanish by the pure $g\tau,gy$ hypothesis as before. The graph section on $W^0$ must first be selected on a subspace of its old inputs to address the defect.

Choose a fixed linear lift of $W$ into $U$, and write $M:W^0\to D/R$ for the remaining part of the section. For $x\in P_0$ choose $u\in\Pi$ above it. In the old coordinates use the map
$$
 D_M(x)=(1\otimes M)x-u_D\quad\bmod\Pi\cap FD \ \in Z ,
$$
where $u_D$ is the component from this splitting. As $FR\subset\Pi$, this is well defined. It depends only on the old $D$-components of $M$. The projection of $V=\Pi\cap FH$ into $P$ is exactly $\ker D_M$, with kernel $FR$. First require $D_M$ to be injective on $X\cap P_0$. This is possible by prescribing the image of a basis of their $f$-inputs, since $fD\to Z$ is onto. For surjectivity, if the map is not already onto, require sufficiently many pairs of identical split $f$-coupled places as in middledirections:coupled, each with identical $\tau,y$ readings. Their differences of unramified $f$-inputs belong to $P_0$ and are independent of the inputs from $X$, as pure plane rows at such sites project to zero in $FW$. These differences allow arbitrary remaining images in $Z$, as in middlegraph:selection. In the mixed case with the exceptional place in §3, choose $M=0$ on that place's complementary scalar direction in $W^0$ before completing the old inputs. Its local plane projection remains in the kernel, since its own $FD$ gives no defect. Thus
$$
          K_0=\ker D_M,\qquad \dim K_0=p-q-z,\qquad
                         K_0\hookrightarrow T/G .
$$
Use $K_0$ everywhere in §2 where the dual tests on $P_0$ were chosen, including the nonzero $\beta$ restriction in (3). The exceptional site supplies this as before. The dimension formula for $E$ is now $w-d_E+d_B-p+z$, reducing the required number of tests by exactly $z$. Nothing else changes for $q=2$. In completing the graph first fix $M$ only on the old inputs from $P_0$; they are disjoint from every new prescribed test input by the private $B$ coordinates. The proof of surjectivity on old $E_o$ and the constrained readings still works, since it uses the surjective quotient modulo the image of $D_o$ and arbitrary values of $D_o$ on further fresh $B$ inputs. The supplementary $A$ coordinates subsequently chosen do not affect $D_M$.

This applies, for instance, to the negative-excess donors of scalardonors:main whose entire defect lies on $f$, using $h\le z_0$ there and $FR=0$ on the extra donors. If a donor has defects on $g$, this proof does not simply move them to $f$. The location is essential for the higher-letter conditions.

### All ranks for a pure index-zero graph

Now set $d_E=d_B=0,\ R=\langle\alpha,\beta\rangle$, and assume the pure $gD$ and local $u_*=(\beta,fy)$ hypotheses. Allow $q=0,1,2$ as above. Put $a=2-q$. Fix $a$ independent odd rows $n_i\in E$ on distinct fresh coordinates, each with a private $A_j^*$ reading. If desired these can have prescribed **old** $E_o$-components because $E$ annihilates $\alpha,\beta$. Choose the new coefficient rows independent modulo the ones used in (5). Choose a lift $h$ of $C(f\beta)$. If $C(f\beta)$ is independent of $[\sigma]$, use the independent supplementary $h$-coordinates of §2; if $C(f\beta)=c[\sigma]$, use $h=c\sigma$, with $h=0$ allowed. In this statement assume $[\sigma]\ne0$. A zero class $[\sigma]$ would already force the extra pure middle row $\sigma$ and requires a separate count.

Apply the same construction, omitting $\theta$ and using
$$
                   Y=\langle \alpha,\beta,
                         (p-q-z)\text{ duals on }K_0\rangle.
$$
All duals kill $G$. The identities from $t_f,u_*$ show $\alpha,\beta$ vanish on the image of $K_0$ in $T/G$. The target dimension of $Y$ is $p-z+a$, because now $J\cap E=\langle n_i\rangle$ is intended. Explicitly, in the graph completion reserve $a$ supplementary $A$-coordinates for the condition $n_i=0$ on $H$, eliminating the same $a$ coordinates from the target $E^*$. Their values are fixed by the old $E_o$ readings. The remaining free and constrained coordinates complete $H/Y$ isomorphically onto $(E/\langle n_i\rangle)^*$, by the proof of §2. This realizes the desired intersection with $E$. Every $FR$ row lifts since $Y$ kills $G$, and every input from $K_0$ is excluded by its duals. Therefore
$$
 \begin{split}
 B_P &=\langle t_e,(0,g\alpha),(0,g\beta),(h,f\beta),
                                            (n_i,0)\rangle,\\
 A_P &=\langle t_f,t_g,u_*,v_*,
               (0,f\ell):\ell\in\langle\tau,y\rangle,\
                      f\ell\text{ annihilates }P\rangle .
 \end{split}
$$
The last pure $f$-space has dimension exactly $a$. These rows satisfy the local conditions by construction, and equality follows by independence and the index. In particular rank one forces one extra row on each side. At rank two the graph has dimension four on each side, with no private rows yet. In either case any subsequent private-pair operation is a separate step.

## 8. A zero-defect negative-index donor at a nonsplit tame prime

Suppose the opposition $\rho$ ramifies at a rational prime $p\ne3$ nonsplit in the sign. Take an odd unramified local extension of degree nine. Every additive character is unramified at the original nonsplit place, since the residue cardinality is $-1\bmod3$; degree three kills the images of both additive characters and hence the lines. The further degree three kills any remaining constant two-cocycle invariant from aone:four after the line splitting. The sign stays nonsplit and the opposition remains ramified.

Choose the local scalar $\tau=-\rho$. The scalar opposite torsion line is nonzero and the additive condition $D$ is zero by local duality. The opposite threefold torsion rows force the entire grade-$B$ plane to vanish. On the sign extension before scalar twisting, normalize the common scalar to zero. The inertia first digit on the threefold is $\operatorname{diag}(\rho(I),0,0)$. By the argument of scalaraway:all, its nonzero eigenvalue splits off over the lattice, and inertia is trivial on the anisotropic complementary plane. The nontrivial eigenvalue is a cube root of unity, so the scalar inverse twist kills it exactly, not just to first order. The rational image of $R-1$ after twisting is then the plane summand, whose saturated reduction has zero middle coordinate. For any local torsion representative $x$, $(R-1)x$ integral has zero middle reduction. Local Kummers away from three are exhausted by torsion, so a surviving pure middle has zero inertia. The middle is odd, and its unramified space is zero at the nonsplit place. Thus $L_B=0$. Restriction and transfer through the sign field have not lost information here.

This completion has $d_E=-1,\ d_B=-2$ locally and **excess $-1$** with no plane defect. Use $y=0$ and the zero comparison from a fixed line. Other copies of the same local degree can use the usual equal-decrement filler. Thus an odd number of the new copies and the zero-excess donors of alocal:donors can supply the negative odd total excess needed for the pure branch independently of the direction of $g$. This is conditional on such a nonsplit ramified opposition prime. A nonzero opposition character by itself does not guarantee that support condition.
### Why the original ordered situation supplies at least one coupled place

For independent $\alpha,\beta$ over $\mathbf Q$, the space of additive cubic characters ramified only at three has dimension one by the same Kronecker–Weber argument as scalardonors:coupling. Thus at least one character ramifies away from three. Such a place splits the sign by the tame relation. The original completion degrees of the tangent and sign construction are powers of two, so these characters and any independent local restrictions survive there. If $\beta$ ramifies and $\alpha$ is unramified nonzero, they cannot lie on a common scalar line. If $\beta$ ramifies and $\alpha=0$, aone:oppaway gives unramified $\rho$. After removing the scalar on inertia the first digit is zero, so the unipotent rank-one calculation of §3 kills the second, skew digit. On the plane this gives $\beta(I)=0$, a contradiction. Thus $\alpha$ ramifies at some tame place, and §4 shows it is necessarily coupled in the norm-one ordered diagonal model. There $\sigma\notin E$ and $f\tau$ has nonzero reading on $P$. In particular the all-ranks graph in §7 never needs rank zero under these hypotheses. At rank one every new $n_i$ can therefore have prescribed private coordinates independent modulo $\tau,\rho,b,y,h$, where $h$ is either independently lifted or a multiple of $\sigma$.
## 9. Keeping $F$ when the two-letter $g\alpha$ trial fails

This is the variant of §7 requested for the index-zero comparison. Use $d_E=d_B=0,\ R=\langle\alpha,\beta\rangle$, $\alpha,\beta$ annihilating $G$, $y\notin T$, $gD$ locally pure, $g\tau,gy$ locally pure in $L^\perp$. Drop the assumption $u_*=(\beta,fy)\in L^\perp$. Here for simplicity assume (1); the same argument works in §7 if $P_0=K_0+(X\cap P_0)$. For instance that equality holds if $X\subset P_0,\ \dim X=z$ and the chosen $D_M$ is injective on $X$. Use $q,a$ as in §7 with $[\sigma]\ne0$.

The restriction of $\alpha$ to $P_0$ is zero by $t_f$. The restriction of $\beta$ need not vanish. Keep the desired $B_P$ with $F=(h,f\beta)$ and $a$ private $n_i$ as in §7. Then $A_P$ is spanned by $t_f,t_g,v_*$, the $a$ pure $f$-rows of §7, and one more row of the following type.

* When $\beta$ vanishes on $P_0$, its functional on $T/G$, pulled back to $P$, factors through the readings $f\tau,fy$. Thus choose $r\in\langle\tau,y\rangle$ with $(\beta,fr)\in L^\perp$, using the metric and cup order in the factorization. This is the required row, and the graph proof of §7 applies unchanged.
* Otherwise use $\beta$ as one of the duals on $K_0$ and only $p-q-z-1$ additional duals. Fill the released test position with a new private test $\mu_0$ killing the whole of $T$, supported on opposite $B_j$ coordinates at a fresh pair of equal $b_j/\rho_j$. Its row $(\mu_0,0)$ is then the additional row in $A_P$. The kernel on $P_0$ is unchanged because the needed dual basis is still present.

In either case all $FR$ costs are killed on $Y$, and the same dimension calculation proves equality on both sides. The $n_i$ can be placed independently of all these private coordinates. If $h$ is a multiple of $\sigma$, subtract the corresponding $t_e$ row, changing $f\beta$ to $f(\beta+c\alpha)$.

### Simultaneous correction of the trial over $g\beta$

Suppose the local scalar lift $\beta+\lambda Y_{\beta,v}$ gives a local threefold lift
$$
               (\lambda k_{\beta,v},\, g(\beta+\lambda Y_{\beta,v}))
$$
where $k_\beta\in U$ annihilates $G$. This is a requirement of a local lift with this plane, before imposing global compatibility. Its middle is defined modulo $T^\perp$ by local duality. At a coupled tame place §4 gives
$$
               k_\beta(I)=rA(B/t+r),\qquad k_\beta(Q)=0 ;
$$
it lies on the ramified line and indeed annihilates $G_v$. Assume the placement of $k_\beta$ allows $\langle k_\beta,y\rangle=0$ in the global sum, as holds if its support is limited to the tame coupled places. Assume also the permitted scalar second-letter changes along $g$ are pure in the opposite grade, so a changed $Y_\beta$ does not alter the condition.

If $k_\beta|_{K_0}$ is independent modulo $\langle\beta|_{K_0}\rangle$, choose it as one of the prescribed duals of the graph. Use exactly its given old coordinates in $E_o^\perp$. By the preceding orthogonality it annihilates $y$, and the supplementary $B_j$ coordinates used to adjust $\tau,b$ and to ensure independence are in $T^\perp$ there. Its final global additive lift $\widetilde k_\beta\in H$ is therefore a valid middle correction at every place. If instead $k_\beta|_{K_0}=c\beta|_{K_0}$, then $k_\beta-c\beta$ kills all of $P_0$: both functionals vanish on $X\cap P_0$. By the factorization just used there exists $\eta\in\langle\tau,y\rangle$ with $(c\beta-k_\beta,f\eta)\in L^\perp$. Consequently use middle $c\beta$ and add $f\eta$ to the second plane. In both cases all plane corrections are genuine scalar combinations once the ordered point has been obtained. At graph-switch sites a continued $\widetilde k_\beta$ or $\eta$ belongs to the required direct scalar line, and $\beta=0$, so the trial remains valid. This is stronger than choosing an arbitrary global correction by local duality, which by itself would not constrain the plane part to be scalar.

The same argument allows a finite list of prescribed costs killing $G$ and $y$: take a basis of their restrictions on $K_0$ modulo the restriction of $\beta$, use that basis among the duals, and factor the remaining differences through $f\tau,fy$. This statement treats only second-letter solvability and does not identify the resulting primary or secondary entries.

### Extended tests

The updated check.py also tests split $f$-defect summands for the mixed graph and both pure index-zero ranks. Three seeds in each of six models give 18 successful simultaneous examples. For the index-zero pure graphs the two first dimensions are $(5,5)$ at rank one and $(4,4)$ at rank two as predicted.
