# The exchanged pair when the fixed phase is a cube

C06 · 22 December 2026 · working memo for snapshot 8983a79.

The [short overview](overview.md) summarizes A–K and the later developments [L](fixed.md), [M](equal.md), [N](five.md) [O–V](ramified.md) and [W](donor.md), including the remaining gaps and the scope of the computations.

## Statement A

Use the frame, signs and omitted-axis numbering of paper/reversebridge.tex. Assume $K=k(\zeta_3)$ quadratic, the frame permutation $i\mapsto\chi i$, $w=[A_2/A_1]\ne0$ ordinary and $u=[A_0]=0$, $U=[A_0 A_1 A_2]\ne0$ in sign cohomology. For the moment assume $h=-[d^3-A_0 A_1 A_2]$ independent of $U$. Assume the original equation has a Brauer-orthogonal adelic family and the hypotheses for the local schedules of Proposition reverseeuler:main (including their asserted case $k=\mathbb Q$). Retain finiteness of the 3-primary Tate–Shafarevich groups of the elliptic curves and principally polarized abelian surfaces used in reverselower:main and the working analytic and geometric inputs cited below.

A sufficient extra condition for solubility is **some finite place away from 3 with $w\cup h\ne0$**. More generally, it suffices that the original degree-eight local inverse-section data of reverseconic:local, with both orientations, satisfy
$$
   W_B\cap\langle w\rangle^2=0 \quad\text{jointly at the old places}.
   \tag{A}
$$
Here this means that no fixed nonzero pair of multiples of the same global $w$ is locally admissible at every one of these places. This is a reduction to the existing working lemmas, not an independent verification of the analytic prime theorem, Fano bridge, or all old local arguments. No primary Kummer conclusion on separate unrelated twists is used.

## Why the old hypothesis suffices

The following are identities of local cups over a split completion, written with the common alternating symbol after choosing $\zeta$. Write the cubic label of the companion as $T$ and its required class as $c$. Put $\gamma$ for the ordinary omitted-axis class. The two exchanged points have labels $T\pm w$ and Kummer classes $\gamma\pm c$. Since the torsion boundaries are the labels, local duality gives
$$
 T\cup c=0,\qquad (T\pm w)\cup(\gamma\pm c)=0.
$$
Consequently $w\cup\gamma=0$. The branch columns and the local Kummer assertion on $z=(-w,-\gamma)$ give
$$
 c\cup w=-U\cup\gamma,\qquad c\cup\gamma=h\cup w.
 \tag{1}
$$
At a place away from 3 with $w\cup h\ne0$, these remain nonzero as appropriate on passing to any of the degree-eight local field factors, all extensions of 2-power degree. There the symbol is perfect on a two-dimensional space. Hence $\gamma=r w$, $r=\pm1$, $c\cup w\ne0$, and $(h+U)\cup w=0$. At each split completion the two conditions on a branch pair $(a w,b w)$ from the torsion columns $(c,-h),(U,c)$ are
$$
        -a\,w\cup h+b\,w\cup c=0,\qquad
         a\,w\cup c+b\,w\cup U=0 .
 \tag{2}
$$
In the opposite binary orientation $c$ is negated, while $w,U,h$ stay fixed. The two comparisons can be made on a common field by adjoining both square roots for the conic inverse, with the embedding of $K$ fixed. This costs only degree a power of two. Subtracting (2) forces $a=b=0$. In fact a nonzero symbol $w\cup c$ at any one original factor suffices, including over 3. Alternatively nonzero symbols with $h$ and with $U$, possibly at separate places, suffice by adding the two orientations. These calculations use the branch antidiagonal residual form in reverseupper.tex. When $w\cup h\ne0$, case A of reverseupper:probes necessarily occurs since $c\cup\gamma\ne0$.

At a fresh good split place away from 3 with $w$ nonzero unramified, no admissible ramified $c$ is possible. Indeed $c$ ramified forces $T$ ramified, $c\in\langle T\rangle$, and $\gamma\in\langle T+U\rangle$ from the scalar lines. Now $w\cup\gamma=0$ forces $\gamma=0$, contradicting (1). This explains the loss of the nonzero-$w$ type $r$ triple in reverseupper:probes.

## Upper ranks and simultaneous local conditions

Use reverseconic:local and reverseeuler:main without change, preserving disjointness from the field of the constants and both old orientations. In reverseupper.tex make just the following changes to the independent case.

* Omit both nonzero-$w$ type $r$ triples. All type $x$ changes require $w=0$ and allow arbitrary $U,h$. The type $r$ pressure place $p_*$ has $w=U=0$ and $h\ne0$, $c=T=-\gamma$ ramified. This is the original case of reverseconic:table and gives the same simultaneous lower lifts there. All $u=0$ requirements are automatic. The ray sums are unchanged.
* The pressure probes at $p_2,p_*,p_1$ still exist. Require $w=U=\theta=0,\ h\ne0$ at $p_2$, use $c=\nu_2$ there. At $p_*$ require $\nu_2=-h\ne0$ with $w=U=\theta=0$. Choose $\nu_1=c$ there, zero at $p_2$, with one private place $p_1$ where $w=\theta=0$, $U\ne0$, $\nu_2=-h\ne0$, $c=\nu_1$. The only nonzero old assignment for the new sign generator is at $w=0$, so the ray restriction is compatible. The resulting pair is the second branch column at $p_2$ and the first at $p_*,p_1$. Hence $L(\nu_2)\ne0$ as before.
* In reverseupper:intersection, the private type $s$ sites remove the coefficients of $I,\psi_0$ on the ordinary side, and (A) removes both coefficients of $w$. On the sign side there is no $u$ to exclude. The private site of $\theta$ removes its two coefficients if present. After subtracting $\Delta^2$, a pair $(a\nu_1+b\nu_2,d_1\nu_1+e\nu_2)$ has $b=0$ from the first column at $p_2$ since $h\ne0$ there. At $p_1$ the first coordinate in the basis $c,U$ forces second-column coefficient zero. The second coordinate gives $d_1=0$, $e=a$. Thus the two intersections are exactly those of reverseupper:intersection.
* Both ordinary and sign changes at type $x$ can now be selected exactly as in the independent case of reverseupper.tex. The two entries $U,h$ of its slope matrix vary independently modulo the protected sign space $\langle\Delta,\theta,\nu_1,\nu_2\rangle$ by their independence and the private supports. The type $s$ changes impose no further restriction on the constants. The three common probes, omitted-axis pair and companion probes with $w=0,\ U\ne0$ when required retain their original local assignments and evaluation rows. In particular the five terminal rank table of reverseupper:end is unchanged.

Thus we obtain the target groups of reverseupper:target, including $X_B=\langle(c,-h),(U,c)\rangle$ and $Y_B=\langle z\rangle$, and the same class $\gamma$ at fixed exceptional input. The lower tests $\mathcal D$, as defined in reverselower:test, satisfy reverselower:space. A test in $\mathcal D_{\rm c}$ reduces modulo $z,(0,\gamma)$ to $(i\gamma,nw)$. At $p_*$ the branch columns are $(c,-h),(0,c)$ and the unpaired line is $\langle c\rangle$. Since $w=0$, $\gamma=-c$, membership forces $i=0$. Consequently only $W=(0,w)$ can remain. Its membership in $\mathcal D$ is independent of the global search. At every new branch ramification site $w=0$, at the good type $s$ sites the branch is unramified, and the original and auxiliary old local conditions are fixed.

## Changing the exceptional ray to move the pure $w$ test

Here is the additional argument. It applies whenever the only test of concern is $W=(0,w)$, all new ramified branch sites have $w=0$, and the terminal sites have the values above. In particular $U\ne0$ is essential. This calculation is distinct from the $J_1$-variation of paper/reversedependent.tex. In that variation the ray **over** $K(w)$ was held fixed.

Suppose $W\in\mathcal D$. Compare two exceptional inputs before varying the four linear primes. Write the second cochain $p$ as in reversebridge:cochains, so $dp=c\cup w+U\cup\gamma$. On $G_K$ put
$$
  \mathcal B=p\cup w-c\cup(w^2/2)-U\cup(w\gamma),
       \qquad d\mathcal B=-U\cup w\cup\gamma .
 \tag{3}
$$
Products without cups are pointwise. For the differential, use $d(w\gamma)=-w\cup\gamma-\gamma\cup w$ and $d(w^2/2)=-w\cup w$. Denote differences between the two searches by $\Delta$. For any global $E$ over $K$ with $dE=w\cup\Delta\gamma$, one has a closed cochain $\Delta\mathcal B-U\cup E$. Put $\mathcal B_v$ for the expression (3) with the simultaneous local lift. By reciprocity, reversing the cups involving the difference of the two lower lifts in reverselower:functional gives
$$
  2\Delta\mathcal P(W)
        =\sum_{v\ {\rm of}\ K}\operatorname{inv}_v
                     (\Delta\mathcal B_v-U\cup E).
 \tag{4}
$$
Indeed $p-p_v$ is already a cocycle in each individual search.

Take a fresh auxiliary prime $v$ of $K$ above a split prime of $k$, split also in $L'=K(w)$, with $U$ nonzero unramified. Such primes exist by the opposite signs and nonvanishing of $w,U$. Impose good unit data at this prime and its conjugate. In the three split components of $L'/K$ over $v$ take $\beta_v=(\varpi^j,1,1)$, for $j=0,1,2$. Take $\beta=1$ at the conjugate place and all remaining fixed places. The following input prescription is the relative ray calculation of reverselower:rays applied to the exceptional input over $K$.

Fix a sufficiently deep Galois-stable ray field over $L'$. Lift an initially allowed input prime class over $K$, split in $L'$, to it. Multiply the lift by the 3-primary ray image, with the factors in the modulus removed, of $\sigma\beta/\beta$ for a simultaneous approximation to the indicated entries. Here $\sigma$ generates $\operatorname{Gal}(L'/K)$ with $w(\sigma)=1$. The multiplier is a commutator, so preserves all abelian data over $K$. These can include the full needed congruences in $K$. For the two input generators $v_0,v_j$ the designated primes above their supporting primes now have a quotient principal after the prescribed local correction and a power $e\equiv1\bmod3$ killing the prime-to-3 ray part. Choose the 3-primary multiplier to the $e^{-1}$ power if necessary. This gives $a\in L'$ with
$$
 \mathrm N a=(v_j/v_0)^e,
 \qquad a\simeq\sigma\beta/\beta\ \text{at the auxiliary components},
 \qquad a\simeq1\ \text{at the other fixed places}.
$$
Its divisor elsewhere is the indicated $e$th power of the quotient of designated lifts. For the exact norm, first obtain the identities up to a unit, then correct it by a scalar $3^{n-1}$th power as in reverselower:rays. Include finitely many additional good primes detecting units of $K$ modulo $3^n$th powers in advance. The Kummer injection for $K$ containing $\mu_3$ is justified in reversedependent.tex, paragraph after reversedependent:E, by the cyclic cyclotomic norm calculation. For this correction the sum of the auxiliary valuations is zero and the auxiliary norm can also be taken sufficiently close to 1. No variable fields are used on the linear outputs.

For clarity about availability of prime generators, each prescribed Chebotarev class in the fixed extension over $K$ supplies $\gg X^{[K:\mathbb Q]}/\log X$ prime ideal inputs of comparable norm, omitting those of relative degree greater than one. The fixed ray over $K$ gives generators in the required congruences and the unit theorem places them in finitely many balanced boxes. One may use a subbox of multipliers at each such box giving the required output signs by surjectivity of cubing at the complex embeddings of $K$. The exceptional-set bound in reverseprimes:main thus still allows any fixed finite list of simultaneous searches with this common input. Choose the three inputs distinct.

Incorporate the ratio of the small multipliers to power $e$ into $a$ so its norm is now $(F_j/F_0)^e$. A factor from $K$ does not affect the weighted cochain when identical roots are used on its three entries. Take
$$
 E=-(V_a-V_{\bar a})/2
$$
with the weighted Kummer cochain following reverselower:norm, bar acting trivially on $k(w)$ and with the product roots of $F,\bar F$ prescribed as in reversedependent:E. Thus $dV_a=-w\cup[\mathrm N a]$, and $dE=w\cup\Delta\gamma$. At the fixed places other than the auxiliary ones this gives $E=-j_\gamma w$ with $j_\gamma=(j_F-j_{\bar F})/2$, the offset of the chosen global roots from the near-one identifications. The actual local comparison in reversedependent.tex gives
$$
             \Delta p_v=j_c w-j_\gamma U,
       \qquad j_c=j_x+j_y-j_D+j_F+j_{\bar F}.
$$
This includes the branch adjustment by $-j_\gamma(U,c)$ and the omitted-axis adjustment by $j_\gamma M_0$ needed to keep the prescribed pair of points. In (4) the term $j_cw\cup w$ is zero in cohomology, and the two $j_\gamma$ terms cancel.

At the exceptional primes of either search $U=w=0$, and likewise at the split linear outputs. At the inert linear output the local data on the branch are unramified with $c=\gamma=0$, and $U=0$ there. All remaining good unramified places contribute zero. At the auxiliary prime $w=0$ gives $\mathcal B_v=0$, while $V_a=-[\mathrm N\beta_v]$ and $V_{\bar a}=0$ on valuations. Indeed summing $i\,[\sigma^i(\sigma\beta/\beta)]$ gives $-[\mathrm N\beta]$. At its conjugate the weighted difference has the opposite sign and the local cubic pairing reverses under conjugation, since $U$ is a class from $k$ and the identification uses the same $\zeta$. Thus the two auxiliary contributions in (4) add to
$$
                     -\operatorname{inv}_v(U\cup[\varpi^j]).
$$
This ranges over all three values because $U$ is unramified nonzero. The calculation works also when some of the moving outputs coincide, since at split output sites $U=w=0$, and at the other varying good sites the branch terms are unramified.

Choose the input giving $\mathcal P(W)=0$. The further common-input linear changes of reverselower:variation preserve this value, kill $\mathcal P$ on the quotient by the constant tests, and allow the independent companion pairing. In case B the exclusion reverselower:extra still holds at the private $w=0,\ U\ne0$ type $x$ site. The quoted finite-kernel parity argument, with opposite torsion columns, and reverselower:obstruction now give the simultaneous actual lifts of reversebridge:target on **one** choice of $T,c,\gamma$ and one conic. Descend the point through the degree-prime-to-three extensions as in reverselower:main.


## Statement B — removing (A) for independent $U,h$

In Statement A drop (A) and the extra cup condition. Assume when needed that the schedule with branch **sign minus ordinary** index $-1$ of reverseweak.tex, “Choice of indices” and reverseweak:small, is available. Both schedules are asserted for the initial field $\mathbb Q$ in those papers. This extension of Statement A is again relative to the cited working inputs.

### Protected classes and indices

Let $R\subseteq\langle w\rangle^2$ be the joint ordinary branch intersection on the original local factors, and write $d_0=\dim R\in\{0,1,2\}$ (unrelated to the Hesse coefficient). These choices can be made before completing the local schedules. All extra scheduling data have $w=0$, and all new branch-ramified places have $w=0$. At other new places the full unramified plane is available. Thus exactly $R$ survives among the constant $w$ pairs. Take index $+1$ when $d_0=0$, already proved, and $-1$ for $d_0=1,2$. Before the five terminals aim for branch spaces
$$
 \begin{split}
 X_B&=\Delta^2+\langle\nu_*\rangle+\bigoplus_{j=1}^e\langle (0,r_j)\rangle,\\
 Y_B&=P^2+R+\bigoplus_{j=1}^{d_0}\langle y^{(j)}\rangle,
 \qquad y^{(j)}=(s_j,t_j),\quad e=\begin{cases}0&d_0\le1,\\2&d_0=2.\end{cases}
 \end{split} \tag{5}
$$
Their dimension pairs are $(7,6),(7,8),(9,10)$ respectively. Keep the scalar indices $-1,-1$ and the pressures $\theta$ when present and $\nu_*$ from A. Insert the following probes after those pressures and before the three common probes. Use disjoint private supports, imposing vanishing of earlier probes at later private sites and prescribing new probes trivial at all preceding sites.

### Two extra sign classes when $d_0=2$

Take $r_1$ of one fresh split prime support $p_1'$ with $w=U=0$, $h\ne0$, trivial local class at the preceding set. Use type $x$ with $T=c=r_1$. The pair $(0,r_1)$ is the second branch column and no nonzero multiple of $r_1$ on the first axis alone is admissible, since the first column has nonzero unramified second entry $-h$ off the ramified line of $c$. Also $L(r_1)=0$ since $\gamma=0$ at its support.

Choose a fixed ordinary cochain $J$ on $G_k$ with $dJ=-U\cup r_1$. At the prescribed places one factor vanishes and elsewhere the product is unramified, so the class vanishes by restriction to $K$, Brauer injectivity and corestriction. Add any extra places of ramification of $J$ to the fixed set with compatible unit data. Choose $r_2$ exactly as $r_1$ with a new prime $p_2'$ where $r_1$ vanishes and $J(\mathrm{Frob})\ne0$. This is compatible with all fixed ray restrictions on its generator. In the kernel of the signs the independent sign characters $U,r_1$ have arbitrary readings, by the private support of $r_1$. A commutator of two elements with independent readings acts trivially on the sign and abelian ray data but shifts $J$ by a nonzero determinant. On Frobenius with $U=r_1=0$ this value is conjugacy independent. As in the original generator prescription, the abelian condition for $w$ is compatible by trivial assignments at all preceding places.

The **opposite** Cassels–Tate pairing of $(0,r_1),(0,r_2)$ is nonzero on the eventual branch. Indeed in the sequence $B[3]\to B^\chi[\lambda^\chi]$ the lower first coordinate for $(0,r_1)$ has differential $-U\cup r_1$ by the second column of reversebridge:columns with both signs twisted. Use $J$ for this entry. Both lower entries may be chosen as a global cocycle lift by local Kummer membership and Brauer injectivity, and one can replace the first by $J$ since their difference is an ordinary character. With this global lift no primitive remains in the cochain definition of the pairing. Only the first lower entry is seen by the pure second test, by antidiagonal duality. At $p_2'$ the top is zero and we can take zero local lift, giving a nonzero invariant against the ramified $r_2$. Everywhere else the test is zero or both the global first entry and local lift are unramified. Here we require both $r_i$ to vanish at future split branch sites, including the three split linear terminals by prescription and the exceptional terminal by $L(r_i)=0$. This is compatible with the choices below. Type $s$ sites keep good branch reduction. Thus there is exactly one nonzero term, independent of subsequent choices of $c$.

### Private ordinary pairs

For each $j$ set $(s,t)=(s_j,t_j)$. Take $t$ ordinary ramified at one split prime $p$ alone and zero at preceding places, by choosing $p$ split on all old sign classes in the Poitou–Tate prescription before reverseupper:probes. Kill all earlier ordinary probes and $w$ there as well. Take type $x$ with $c=T=t$ and $U=h=[2]=[3]=0$. Prescribe $s=0$ there. Next take two families of two split primes each. On one family prescribe $h/U=1$, on the other $h/U=-1$, with $U\ne0$ and $t=-h$ in the chosen components. Kill $w$ and preceding protected classes except for $t$. Within each family impose identical evaluations on all sign classes unramified outside the set through $p$. The requirements are compatible by independence of $U,h$, private supports, and independence of sign from ordinary readings over $K$. Use the opposite nonzero inertia coefficients within each family to realize the single ordinary character $s$, zero on the preceding set through $p$. Use type $x$ with $c=T=s$ at these four places. Here $(s,t)=(c,-h)$ is the first branch column. At $p$ the second column realizes $(0,t)$.

Both $s,t$ have zero evaluation on the four split terminals. At $p$ choose the conic coordinate $y$ and coefficient $b$ cube units, giving $y,D,s_{\rm conic},r$ cubes and $[x]=T=t$. At each further pair make the same cube-unit choices. Then the classes of $y,D,s_{\rm conic}$ vanish, $[r]=[3]$ is identical within the pair, and $[x]=T+[4]-[r]$ by the formula for $T$. The symbols against $s=T$ cancel by opposite inertia. The unramified $t=-h$ has the same value at the two places, hence its symbols also cancel. The choices of $b$ are legitimate by the finite-field argument of reverseupper:rows because the coefficient cube classes are trivial when $w=u=0$. The rows now follow from reciprocity as in that argument. Keep the probe characters zero at later branch changes. Subsequent type $s$ changes can only affect the inert column. At any good coefficient places the inputs are units. As in the original row calculation, the prescribed triviality at the fixed places includes those over $2,3$.

Two checks at the four new places are important. If a constant matrix $\left(\begin{smallmatrix}a&b'\\d'&f\end{smallmatrix}\right)$ sends $(s,t)=(c,-h)$ into the local branch plane, the first coordinate forces column coefficients $a,-b'h/U$. The second gives $f=a$, $d'=-b'h/U$, so the two ratios leave only a scalar matrix. Also an ordinary pair in $\mathcal D$ with first component zero at those places must have second component in $\langle T+U\rangle$, since the first coordinates $c,U$ of the branch columns are independent. No nonzero fixed linear combination $\alpha t+\beta s=-\alpha h+\beta c$ belongs to this line in both families. Indeed it would require $-\alpha h/U=\beta$ for both ratios. Both statements persist after adding multiples of $w,\gamma$ since those are zero there.

### Simultaneous cuts and final ranks

Enlarge $H_X$ in A by the $r_i$, and $H_Y$ by all $s_j,t_j$. Their respective intersections with the branch groups squared are the right sides of (5). For the new sign classes this follows from the $h\ne0$ private sites, for the ordinary classes from the just-proved scalar matrix test, and for the residual multiples of $w$ from the definition of $R$. All older exclusions still apply by the private supports. In particular $U,h$ are still independent modulo $H_X$. Hence the independent-case branch cutting argument in reverseupper.tex works to these targets. When either side is oversized both are, so there is an ordinary evaluation fixing $H_Y$ at zero and nonzero on an excess class, and a sign evaluation fixing $H_X$ at zero, nonzero on an excess class and avoiding preservation of the selected ordinary line by the slope matrix if necessary. This is the same avoidance of two proper subspaces. The type $x$ graph then strictly cuts both dimensions.

The scalar cuts by type $s$ require no protection of these additional probes because the branch stays unramified. No extra scalar target is imposed. Impose also vanishing of $r_i$ in choosing the sign basis evaluations on $\Delta$ at the three split linear outputs. This is possible by private supports, and their evaluations at the exceptional prime are zero by $L(r_i)=0$. The sign and ordinary branch ranks at the terminals are still seven and six. Indeed $P^2,\Delta^2,\nu_*$ attain these, while $w$ and all ordinary private pairs vanish at the four split terminals. Thus the final groups have the following upper bounds, attained by the indicated independent classes:
$$
 \begin{split}
 X_{B,f}&=\langle(c,-h),(U,c)\rangle+\bigoplus_{j=1}^e\langle(0,r_j)\rangle,\\
 Y_{B,f}&=\langle z\rangle+R+\bigoplus_{j=1}^{d_0}\langle y^{(j)}\rangle.
 \end{split} \tag{6}
$$
The dimensions are respectively $2+e$ and $1+2d_0$, by subtracting the rank and adding at most the unused opposite slots as in reverseupper:end. The opposite torsion columns have independent terminal valuations. The first ordinary class $z$ has a new valuation in $\gamma$, and the other independent classes are forced by the old tests. The scalar targets and companion pairing prescriptions are unchanged.

### Simultaneous ordinary pairings

Use the exceptional ray argument in A for $W$ if needed. The only other constant terms vanish as in A. At fixed exceptional input require an invertible matrix of pairings of $R$ against the $d_0$ new ordinary probes. More precisely, the variation of the pairing of $(a w,b w)$ against $(s_j,t_j)$ is the central comparison with multiplier $\tau_-=\Delta c$ on
$$
                     w,\quad a\,t_j+b\,s_j. \tag{7}
$$
This follows exactly by the cochain calculation for reversescalar:moving. In both lower coordinates the only changing derivative of the fixed top is $\Delta c$ times that top. The antidiagonal contraction gives the indicated combination. Its cup with $w$ vanishes globally by the disjoint private supports and Brauer injectivity after adjoining $\zeta$. For the change in local lifts at fixed places, at the supports of $s_j,t_j$ the class $w=0$ and at the other preceding places the test vanishes. At later good places of type $s$ the branch and changes in $c$ are unramified. At the split terminals both inputs vanish. This proves (7) up to a common unit or the common sign of the pairing.

All entries (7) for a basis of $R$ can be imposed independently of vanishing of $\mathcal P$. Indeed by linearity of reverselower:variation, any dependence would give a test in $\mathcal D$ with first component in $\langle w,\gamma\rangle$ and second a nonzero combination of the indicated $a\,t_j+b\,s_j$ modulo that span. The two private families for each $j$ exclude precisely this, by the second check above. In companion case B the same argument applies with its extra $\eta$ included, using also its own private type $x$ sites unaffected by the new probes. In case A the independent commutator argument on $\ker w$ is unchanged. In particular the additional primitive fields for (7) are abelian over $k(w)$ and can be included in the fixed congruences before the input search, exactly as in reverselower:variation. The prior nonzero opposite pairing is unaffected.

### Why the extra opposite classes cause no lifting gap

The ordinary branch pairing kills $z$ by $\mathcal P=0$. For $d_0=1$ the imposed cross pairing makes its radical equal to $\langle z\rangle$. For $d_0=2$ one must also account for the internal alternating blocks on $R$ and on the ordinary probes. Impose zero pairing between the two new probes as follows. The same comparison as for (7) uses a primitive of
$$
             s_1\cup t_2+t_1\cup s_2 .
$$
Both cups vanish in cohomology by disjoint support and local vanishing at each other's supporting places. This includes all places over 3. The change in the local lift terms vanishes by the same disjointness, zero readings at split terminal primes, and unramified branch data at the inert terminal. The multiplier is again $\tau_-$ and the linear variation is the central reading of that primitive. On $\ker w$ take a commutator of two elements with readings respectively supported on $s_1$ and $t_2$ among all ordinary private classes and the companion probes. These choices are available by their private ramification, which also gives independence modulo $w$. The commutator changes this primitive by a nonzero determinant while fixing every extension abelian over $k(w)$ and the companion primitive. It acts trivially on all abelian data. The finite group generated by the ordinary characters and primitives is a 3-group, so the simultaneous prescription at $q_x$ is allowed in reverseprimes:main. Thus on the complement to $z$ the alternating form has an invertible off-diagonal block and a zero probe block. This makes it nondegenerate regardless of the internal pairing of $R$.

Once the ordinary pairing has rank $2d_0$, the first-isogeny kernel on the finite ordinary Tate–Shafarevich group has dimension between $2d_0$ and $1+2d_0$. The opposite kernel has dimension exactly $e$ by (6), the torsion boundaries and the computed nonzero opposite pairing when $e=2$. It is therefore even. The square-order argument forces the ordinary kernel to have dimension $2d_0$. The Kummer subspace has dimension one and lies in the radical, hence equals $\langle z\rangle$.

For the final adjustment, the stronger condition that all of $X_{B,f}$ be Kummer in reverselower:obstruction can be replaced by the condition that its **first-coordinate projection** be realized by Kummer classes. Indeed actual lifts of $z$ differ from the globally simultaneous, locally actual lift by a class in $X_{B,f}$, but only its first lower coordinate $p$ occurs in reversebridge:equal. By (6) that projection is realized by torsion boundaries, since the extra $r_j$ are pure second. Adjust by those actual boundaries and correct a lower coboundary if necessary. The unpaired opposite group is entirely torsion Kummer. This yields the same single-twist conclusion as in A.



## Statement C — a zero second character

Keep $u=0$, $U\ne0$, $w\ne0$ over $\mathbb Q$, and now take $h=0$. Normalize $d^3-U=1$ multiplicatively. Keep the same provisional inputs and finiteness assumptions as above. Put $s_3=\min(6,\max(0,v_3(27U)))$. The following conditions suffice:

* there is a denominator prime $p\ne3$ of $d$,
* as in Corollary reverseconstant:denominator,
$$
 \frac{s_3}6-\frac12
 <
 \sum_{q\ne3,\,v_q(d)<0}\frac1{[\mathbb Q_q(\zeta,w):\mathbb Q_q]},
 \tag{8}
$$
with equality also allowed for $s_3=5$.

Here the novelty is removal of the independence of $u,U$ in that corollary **for $u=0$** under the denominator hypotheses. Refer to the stated corollary for the contribution at 3, in particular its reliance on reverseweak:decrement at equality. As in A and B the entire argument is conditional on those inputs.

At the denominator $p$, $U=d^3(1-1/d^3)$ is a cube locally, and the branch Jacobian has split multiplicative reduction with the marked kernel on the component group after the indicated extension. Use the split component place of reverseeuler:component, killing all constants and $[2],[3]$ and enlarging the residue field as needed. With $c=T=0$ there the plane $W_B$ on both sides is precisely the full second axis. We need two kinds of copies.

1. Use at least three identical copies of the component data with $\gamma$ nonzero unramified and the simultaneous lower lifts in that lemma. Then $(i\gamma,nw)$ in $\mathcal D$ has $i=0$ by its first coordinate. For the single sign pressure take $\nu_*=(0,n)$, where $n$ is ramified at one such place, trivial at the other prescribed sites and supported at just one additional type $x$ prime with $U=w=\theta=0$. Set $c=n$ at the new prime. The assignments are compatible because $w=0$ at the component place. Thus $L(n)\ne0$. The component plane excludes $n$ on the first coordinate.
2. Take sufficiently many disjoint fixed copies with the same full second axis but $\gamma=0$. To ensure this use the scalar choice of reverseconic:scalar with $m$ a sufficiently small cube. Then all five conic functions $x,y,D,s,r$ are cubes locally since $2$ was killed. For example $x=m+1,y=m-1$, $D=2,s=2m$, and $F=A(m+1)$ for the scalar $A$. The paired lifts are opposite with unpaired and branch lifts zero. The assignments are stable on sufficiently small neighborhoods. These copies will replace the nonzero $h$ choices in the probes.

Take the index schedule of A or B according to $d_0=\dim R$. All these fixed extra places can be included in multiples of constants' splitting degrees and triples where needed before growing the total degree. The same argument as in reverseconstant:denominator makes the ordinary first-axis index $<-40$ using (8), with the number of fixed extra copies bounded independently of the growing degree. At all remaining nontrivial places one may use the single large split padding factors in that proof, and all split switches of type $x$ preserve the first line and its scalar index. As in reverseweak:small the schedule for one rather than three nonsplit contributions also works at a potentially multiplicative prime above 3. The algebra of the inverse line and both binary orientations are still included.

### Modifications to (5)

For the extra pure-second sign classes $r_i$ when $d_0=2$, prescribe each ramified at its own copy of kind 2 and zero at all other old places. Use a single new type $x$ support for each as in B with $w=U=0$, $c=T=r_i$. At that prime the plane is the scalar line of $c$ in both coordinates. The copy of kind 2 now excludes its first coordinate. Its terminal pressure is zero. The primitive $J$ for $-U\cup r_1$ still exists because $U$ vanishes also at the new old support. At the kind-2 copy supporting $r_2$, $r_1=0$, and the contribution of $J$ against the chosen $r_2$ is fixed before selecting the private prime $p_2'$. If necessary choose the extra places where $J$ ramifies before constructing $r_2$, taking zero there except at its designated copy. The same commutator on $U,r_1$ moves the last invariant through all three values, so the total opposite pairing can be made nonzero. In this argument we only need $r_2$ to be zero at the supporting places of $r_1$, and conversely. They have been prescribed disjointly.

For an ordinary pair $(s,t)$ used against $R$, choose two fresh type $x$ places with equal evaluations on all sign characters unramified outside the preceding set, $U\ne0$, $w=0$ and all previous probes killed. The sign requirements on $U$ are permitted by private supports. Prescribe opposite nonzero inertias of $s$ at these two places, $s=0$ at the preceding set, and take $T=c=s$. Require $t=0$ at this pair. At two identical copies of kind 2 assign $t$ opposite nonzero local values, and zero elsewhere at the old places. Now use one more pair of type $x$ places with the same restrictions on $U,w$ and previous probes, but with $s=U\ne0$. Take opposite nonzero inertias of $t$ there and $T=c=t$, so $(s,t)=(U,c)$. Require also one additional private split prime for $t$ if needed to realize the exact Poitou–Tate row from its old assignments. Concretely, choose the second pair first with identical evaluations on the sign group unramified outside the set through the first pair. On this sign group the inertias cancel. Choose the additional prime $p_t'$ by prescribing its sign evaluation, multiplied by a fixed nonzero inertia, to cancel the functional of the old data of $t$ on this whole group. This functional vanishes on $U,[2],[3]$ and all protected sign classes: these are zero at the two kind-2 copies. Take $w=s=0$ there by independent ordinary evaluation. Poitou–Tate then supplies $t$. At $p_t'$ use $T=c=t$ with $U=0$. All five ordinary terminal evaluations on the split columns are zero, by reciprocity as in B. The kind-2 factors have cube inputs, $p_t'$ allows $y,b$ cube units and $x$ of class $t$, and each of the two new pairs cancels its own symbols. The $s$ evaluation at the second pair is just the common unramified $U$ reading.

A constant matrix preserving $(s,t)$ has vanishing lower left entry from the first pair since $c,U$ are independent, vanishing upper right entry from the kind-2 copies, and equal diagonal entries from the second pair. For the exclusion following (7), first consider $\alpha t+\beta s$ on the first pair: $c=s$ there and $W_0=\langle c+U\rangle$, so $\beta=0$. The second pair gives $\alpha=0$ in the same way. Here and in (7), $\gamma=w=0$ at these places. Choose different copies for each probe and keep the same disjointness as in B. All comparisons in B continue to apply, including the internal probe pairing. In particular the ordinary probes vanish at each other's old and new supports and $w$ is zero at their own supports.

### Cutting the invariant line

Use $H_X=\langle \Delta,\theta,n,r_1,r_2,U\rangle$ with omissions as appropriate, and $H_Y$ as in B. Before constructing $\Delta,P$ insert a separate split type $x$ test with $U\ne0$ and all preceding probes zero, $w=0$. Choose the subsequent probes zero there as well. This removes both $U$ coefficients from $X_B\cap H_X^2$ by transversality. The intersections are therefore precisely (5), by the private checks just made. Both spans have dimension at most 12.

For completeness apply the translated first-axis cut of reverseweak.tex. Let $\ell$ be the first axis. Among all projections of branch pairs to the second coordinate that lie in $H_Y$ and admit local lifts, pair an arbitrary collection of their local first entries with the opposite scalar group $X_\ell^*$ and take the invariant sum. The functionals are well-defined by scalar orthogonality and linear in the projection. The common kernel $D_\ell$ in $X_\ell^*$ has dimension at least $41-\dim H_Y>\dim H_X+2$ by the index bound. At a new type $x$ place killing $H_Y$, with $U=1$ and all other protected sign generators zero, any new pair with projection in $H_Y$ has second entry zero there. It was locally admissible in projection before the switch. Its possible first valuation therefore annihilates the evaluation of $D_\ell$ by reciprocity, using zero as the old local lift of the zero projection. Choosing a nonzero evaluation on $D_\ell$ prevents any new ramification. Choose the ordinary evaluation to remove an excess such pair until this translated subgroup is precisely the protected one. Thereafter if the full group exceeds the target, detect an excess in its second projection. The resulting image contains a vector off $\ell$, which is the only invariant line of the nonzero nilpotent slope at $U=1$. Choose a sign evaluation detecting an excess on $X_B$ and nonzero on $D_\ell$, by avoidance of two proper affine subspaces using (5). The local decrease of reverseupper.tex works without regrowing the translated subgroup. This reaches (5). The scalar steps, terminal ranks, ray argument including (3)–(4), pairing prescription and final projected argument in B now prove C.


## Statement D — all low indices for the zero second character

With the same assumptions as C, the conclusion also holds for $s_3\le3$, **without** a denominator hypothesis. In particular this handles integral $d\not\equiv1\bmod3$. Here is a construction allowing all the residual ordinary tests at once. It also gives a reusable sufficient condition at larger index.

### The pressure alternative

In the direct sum of local ordinary pairs at the original factors let $W$ be the product of the branch planes and $R=W\cap\langle w\rangle^2$. Set $d_0=\dim R$. Define $\delta=1$ if $(\gamma,0)\in W+\langle w\rangle^2$ and $\delta=0$ otherwise. In the former case choose $Z_*=(\gamma+a w,bw)\in W$ for constant $a,b$. Put $m=d_0+\delta$. The prescribed local class $\gamma$ is used at this point. As in reverseweak, all extra old data used below have $\gamma=w=0$. All subsequent changes either have $\gamma=w=0$ or are unramified on the branch with $\gamma=0$. Thus $R,\delta$ are unaffected, including when adding the $U\ne0$ private test of C. In the final group $R$ is present. When $\delta=1$, $Z_*$ is present too since at $q_r$ we have $\gamma=-c,w=0$, with $(c,0)$ a column. At this prime $z,Z_*$ have independent valuations. If $w$ is zero on every old factor, $R$ in this notation means the full formal coefficient plane, since the global character is nonzero.

When $\delta=0$, choose the sign pressure pair $\nu_*=(\nu_1,\nu_2)$ in the product of local opposite branch spaces with
$$
  \sum\operatorname{inv}(w,\nu_1)
  =\sum\operatorname{inv}(w,\nu_2)=0,\qquad
  L(\nu_2)=\sum\operatorname{inv}(\gamma,\nu_2)\ne0 .
$$
It exists by ordinary finite-dimensional duality and the antidiagonal form. Thus the two ray conditions in the free argument of reverseweak are achieved **without** the nonzero-$w$ type $r$ triple. Complete $\nu_2$ with a split private prime $p_2$, $w=\theta=0,\ U\ne0$, and $T=c=\nu_2$. Complete $\nu_1$ with its old assignments, $\nu_1=U$ at $p_2$, and a prime $p_1$ with $w=\theta=\nu_2=0,\ U\ne0$ and $T=c=\nu_1$. The first ray remains admissible as $w=0$ at $p_2$. At $p_1$ a protected pair of combinations of $\nu_1,\nu_2$ must have zero coefficient of $\nu_1$ in its second entry. At $p_2$ its first coefficient on $\nu_1$ must equal its second coefficient on $\nu_2$. After subtracting $\nu_*$ the remaining pure first multiple of $\nu_2$ is excluded by pairing with $z$ at the original factors since $L(\nu_2)\ne0$. In the case $\delta=1$ omit this pressure.

### Indices and copies

Seek, before the terminals,
$$
 \begin{array}{ll}
 X_B=\Delta^2+\langle\nu_*\rangle+
              \sum_{i=1}^e\langle (0,r_i)\rangle,&\dim X_B=7-\delta+e,\\
 Y_B=P^2+R+\sum_{j=1}^{m}\langle(s_j,t_j)\rangle,&
              \dim Y_B=6+d_0+m .
 \end{array}
 \tag{9}
$$
Here and below missing symbols are omitted. The required difference is $1+e-2m$.

* If $s_3=3$, take $e=0$. The discriminant of $J'$ has valuation nine in the given model. Its reduction is potentially good supersingular, and after an odd-degree extension taming inertia the order must be four. Indeed a good-reduction ramification degree must make the discriminant valuation divisible by twelve, so has factor four, and the tame order divides four as in reverseeuler:main. Use the tame schedule there when $m=0$. For $1\le m\le3$ the required sum of $b_v$ is $D=3-2m$. In the table reverseeuler:table take $I=0$ and odd $f\ge3$. When $\epsilon_*=1$ use one weak and one trivial row with $t=-1$. The totals are $(-f,-f,1-2f)$. Add $f+1-m$ good inert rows of type $(1,1,2)$ and $m-1$ of type $(1,1,0)$. When $\epsilon_*=-1$ use $f$ weak rows with $t$ summing to $D$, and $|D|$ trivial rows with signs opposite to $D$. This gives $(0,0,D)$ directly. These schedules have even total degree and otherwise use the same padding and disjointness. Add arbitrarily many split copies $F$ of reverseweak:local.
* If $s_3<3$, necessarily $v_3(d)\le-1$. Use $e=\max(0,2m-2)$, hence difference $+1$ or $-1$, and use the schedules in reverseeuler:main and reverseweak:small. The split copies $F$ now come from reverseweak:small, with $L_1$ of dimension at most one, $L_2=L_1^\perp$, $D_1=L_1$, and $W_B=L_1\oplus L_2$. For the $e$ extra opposite classes of (9), take $(0,r_i)$ using disjoint copies with $r_i\in L_2\setminus L_1$ locally and zero otherwise, and one private prime each as in C. These copies replace the full second-axis copies in the argument for these sign probes. In particular $U=0$ and $\gamma=0$ on their supports. For $e=4$ one can prescribe the entire alternating matrix on these probes inductively. Before the $i$th private prime form the primitives of $-U\cup r_j$, $j<i$, as in B. On $G_K$ the classes $U,r_1,\ldots,r_{i-1}$ are independent by the private valuations. Commutators with readings on $U$ and the individual $r_j$ move the desired entries independently and fix all abelian data over $K$, including the ray generator condition. Contributions at the new copy are fixed independently of this choice. Prescribe the direct sum of two nondegenerate alternating blocks. This also proves the $e=2$ assertion at these copies.

In either case choose enough additional copies to give the translated first-axis index $<-60$ exactly as in reverseweak. Use the fixed originals, inert places and one large split padding factor per remaining place. All these copies have the two scalar and full branch baseline contributions. The individual strict decrement is the assertion of reverseweak:local or reverseweak:small. The extra copies below are disjoint from the sign probes, and all protected classes previously constructed are taken zero on them.

### A probe with three independent lower tests

Write $W=W_B$ now for just a single split copy, and $D_1$ as in reverseweak:local. For $s_3=3$ take $(b_1,b_2)\in W$ with $b_2\notin D_1\cup L_2$ as there. For $s_3<3$ take $(0,b_2)\in W$ with $b_2\notin L_1=D_1$. For each ordinary probe $(s,t)$ prescribe $(b_1,b_2)$ and its negative at identical copies, then $(b_1,-b_2)$ and its negative at the reversed copies ($c$ replaced by $-c$). Reversing the indices indeed sends $W$ to $\{(x,-y):(x,y)\in W\}$. These are the four local choices from the constrained construction in reverseweak, including the opposite local restrictions at identical copies.

Use two successive pairs of new split type $x$ primes with $U\ne0$, $w=0$ and all earlier protected classes zero except as specified. Realize $s$ with the given old restrictions and opposite nonzero inertias at the first pair. Take $T=c=s$ there and require $t=0$. Realize $t$ with its given restrictions, zero at the first pair, and opposite nonzero inertias at the second pair. Require $s=U$ there and use $T=c=t$. For each realization, the Poitou–Tate prescription fixes the difference between the two sign evaluations on the full current old sign space. This difference vanishes on $U,[2],[3]$ and all previous protected sign characters, since these vanish at the copies and $t$ vanishes at the first pair. Thus the displayed equal nonzero $U$ and the other conditions are possible, with the ordinary readings independent. The prescribed pair is respectively the first and second column. At the two prime pairs the symbols against the five terminal inputs cancel for the same reason as in C. They also cancel at each pair of identical old copies. Keep each probe trivial at the later private supports.

For a constant matrix sending $(s,t)$ back to the branch at these places, the first pair forces its lower left entry zero and the second forces equality of the diagonal entries. Subtract this scalar. The remaining pure first multiple of $t$ is excluded by $b_2\notin D_1$ at the first copy. Moreover no nonzero combination
$$
                   (\rho t,\alpha t+\beta s)
       \tag{10}
$$
belongs to $\mathcal D$ even modulo $\langle w,\gamma\rangle^2$. At the first pair $t=0$ and the branch has no nonzero pure second class, whereas $W_0=\langle c+U\rangle$ excludes $s=c$; hence $\beta=0$. At the second pair $t=c$ and $(\rho c,0)$ is a branch column multiple. Subtracting gives $\alpha=0$ the same way. The old copy now excludes $\rho\ne0$ by $b_2\notin D_1$. Each check is at a place where $w=\gamma=0$ and all other probes vanish.

### Global comparison and conclusion

Use the two protected spaces of B and C including all present probes and $U$. Their dimensions are at most 14. After the private tests the intersections are precisely (9), by the preceding checks and the original definition of $R$. The translated first-axis cut in C and ordinary scalar cuts apply with these targets. Terminal ranks are $7-\delta$ and six, so the final dimensions are $2+e$ and $1+2m$. Indeed these upper bounds are attained by the torsion columns and opposite probes on one side, and by $z,R$, the $m$ ordinary probes, and $Z_*$ when present, on the other.

In $\mathcal D_{\rm c}$ reduce as before to $(i\gamma,nw)$. We may need a combination without either summand separately admissible. Evaluate the sum defining $\mathcal P$ on the two summands separately using the **same** chosen simultaneous local and global lifts. The individual sums need not be choice-independent. Their linear combinations on actual tests are. Call the individual sums $P^*(\gamma,0)$ and $P^*(0,w)$. Use the orientation choice and the $\xi_0$ adjustment of reverseweak, “The exceptional row”, to give $P^*(\gamma,0)=0$. That calculation uses just the closed cochain for $q'\cup\gamma-c\cup\gamma^2/2$, the matching old lifts and the type $r$ formula, here needed only at $q_r$. All other extra old places have $\gamma=0$. Impose $\xi_0(\mathrm{Frob}_{q_r})=0$ before the input variation. The extra protected ordinary probes have private support away from $\xi_0$, so the scaling argument is unchanged. The same fixed old lifts can be used in (3)–(4): at old places choose the compared lifts by the offsets there, and the branch change by the torsion column for $j_\gamma$. This does not affect the first sum since $c\cup\gamma$ vanishes locally for $h=0$, and reindexing contributes a multiple of $\gamma$. Thus the exceptional ray gives $P^*(0,w)=0$ as well. Neither cochain comparison requires separate admissibility of its test. At fixed exceptional input the subsequent changes preserve both sums by reverselower, “Comparison at the terminal primes”, and (4).

The ordinary pairings of $R$ against the probes use (7). For $Z_*$ use that same variation for the $w$ terms, together with the extra row corresponding to $(t,0)$ from the last paragraph of reverseweak. This last comparison uses the difference of the first lower entries $-q'$ for the $\gamma$ part, with differential $-\Delta c\cup\gamma$. It needs no local admissibility of $(\gamma,0)$ separately: subtract the global cochain differences for the $w$ parts as in (7), and all local terms are zero where the probe and either top have disjoint support, with unramified terms elsewhere off the split terminal places. At those terminals the probe is zero. Thus the rows for a basis of $R$ and the optional $Z_*$ are independent of $\mathcal P$ and the companion by (10) and the private companion sites. Prescribe an invertible $m$ by $m$ matrix of these pairings. Prescribe zero on the internal probe block as in B, using one commutator with readings supported on $s_i,t_j$ for each $i<j$. These determinants independently move the alternating entries while fixing the abelian data over $k(w)$ and the companion commutator. All these are fixed finite fields before choosing the common input as in B.

The resulting ordinary radical is $\langle z\rangle$. The opposite isogeny kernel on the finite Tate–Shafarevich group has dimension $e$ and the ordinary one has dimension between $2m$ and $2m+1$. The square-order argument makes the latter exactly $2m$. The first-coordinate adjustment in B gives the actual simultaneous lifts on a single twist. This proves D relative to the cited inputs.



## Statement E — the dependence $u=U\ne0$

Return to the rational frame, with $w\ne0$ and the same working hypotheses as A. Suppose $u=U\ne0$, $h$ independent of $U$ in sign cohomology. Assume $w\cup h$ has nonzero invariant at some finite place **away from three**. In multiplicative notation put
$$
 t=\frac{27U}{d^3-U},\qquad s_3=\min(6,\max(0,v_3(t))).
$$
A sufficient extra condition for solubility is any of
$$
 s_3\ge3,\qquad
 \frac12-\frac{s_3}6
 <\sum_{q\ne3,\,v_q(t)>0}\frac1{[\mathbb Q_q(\zeta,w):\mathbb Q_q]} .
 \tag{11}
$$
Equality in the second condition works if $0<s_3<3$ using the weak comparison in reverseconstant:denominator. This is the other invariant axis from D. In particular all split changes of type $x$ now have $U=0$.

### Consequences of the local cup

Pass to the split field factors at the indicated place as in A. Put $C=\operatorname{inv}(c\cup\gamma)=\operatorname{inv}(h\cup w)\ne0$. The scalar label equations give
$$
          w\cup c=U\cup\gamma,\qquad
          w\cup\gamma=-U\cup c ,
$$
since the paired labels are $T+U\pm w$, the omitted label is $T-U$ and $T\cup c=0$. Write $w=A c+B\gamma$ in the two-dimensional local space. Then $U=-B c+A\gamma$ and
$$
              \operatorname{inv}(w\cup U)=(A^2+B^2)C\ne0 .
$$
These calculations apply in either orientation. In particular the intersection of the original ordinary planes with $\langle w\rangle^2$ is zero using (2) and both orientations. The intersection of the opposite planes with $\langle U\rangle^2$ is also zero. Pair $(iU,jU)$ with $z$ in both orientations to get $j=0$ and $i\,U\cup\gamma=0$. The second torsion column further gives $i\,U\cup c=0$, so $i=0$. The companion is in case A since $c$ is locally in the sign space and $C\ne0$.

Put $\delta=1$ when some $(\gamma+a w,bw)$ belongs to the product of the original branch planes, and zero otherwise. When present one may take $a=0$: transporting the other orientation by $(x,y)\mapsto(x,-y)$ gives $(-\gamma+a w,-bw)$ as well, so $(a w,0)$ is admissible and $a=0$. This use of both orientations works by restriction to their compositum and injectivity on local obstructions under extensions of 2-power degree. Write $Z_*=(\gamma,bw)$ when $\delta=1$. At $q_r$ we have $h=0$ as well as $u=U=w=0$, because $L(h)=0$ by the paired orientations and all additional places have $\gamma=0$. Thus $(\gamma,0)$ is admissible there, and $Z_*$ is in the final ordinary branch group when present.

### A supply of local copies

At the split auxiliary copies we require $U=h=w=[2]=[3]=0$, $\gamma=0$, and $W=W_B$ with the pure second line $L_2$ of dimension $<N=\tfrac12\dim H^1$. Then there is $(b_1,b_2)\in W$ with $b_1\notin L_2$, since the first projection has dimension $2N-\dim L_2$. The same assertions apply on the sign side by the split identification. Use these choices.

* For $s_3>3$ take a split extension at three giving good or split multiplicative reduction, with $c=T=0$ and scalar data. The second direction uses $\nu$ and its image has dimension $1+n(1-s_3/6)$ on good models of absolute degree $n$, or zero in the toric-$Q$ multiplicative case. For the latter $v_3(t)>6$, $v_3(j(J'))=3v_3(j(J))<0$, so the map from $J$ to $J'$ cubes the Tate parameter. The dimension is strictly below $N$. For $s_3=3$ take reverseweak:local, normalizing over the initial local field after killing $h$. In either case arbitrarily many copies make the ordinary second-axis scalar index $<-60$.
* For $s_3<3$ and (11), there is at least one $q\ne3$ with $v_q(t)>0$. At each such $q$ the curve is split multiplicative after adjoining $\zeta$, with $Q$ in the torus. Indeed $U/d^3$ has positive valuation and $(d^3-U)/d^3$ is a cube. In the normalized model $y^2-3d'xy-y=x^3$ the reduced cubic has a node away from $Q=(0,0)$ and the tangent slopes split over $\mathbb Q_q(\zeta)$ (equivalently $\mu_3$ is in that field and the smooth rational point $Q$ forces the torus split). One can therefore take the fixed auxiliary copies at such a $q$, killing the constants and $[2],[3]$, with $c=T=0$ and $W$ the full first axis. For the remaining growing padding at $q$ only adjoin $\zeta,w$, and use the scalar model at a sufficiently small cube. Then $c=\gamma=0$, $T=-u,\ M_0=U$. The paired lifts are opposite, and the local ray and lifting conditions hold. Use multiples of three of each padding choice. The second-axis dimension is zero. At three use a single large split factor on the good or Tate models as in reverseconstant:denominator. The total ordinary second-axis index is
$$
   n\left(\tfrac12-\tfrac{s_3}6-
      \sum_{q\ne3,\,v_q(t)>0}
                   [\mathbb Q_q(\zeta,w):\mathbb Q_q]^{-1}\right)+O(1)
$$
for increasing total degree $n$. At equality with $0<s_3<3$ both curves have potentially good supersingular reduction by the two $j$ formulas of reverseconstant. Use many weak copies at three. In the comparison there the second pure quotient uses $\nu$ twice after the diagonal quotient by $R_0$, so its determinant valuation is $1-s_3/6$. The same bounded-depth comparison with reverseweak:decrement gives $1+n_v(1-s_3/6)-2$ at each such copy. Thus the index can again be made $<-60$.

Use the branch difference $1-2\delta$ and both scalar differences $-1$ from the original schedules. In all cases the new copies are split, and the previous padding and disjointness argument applies.

### Branch probes and cuts

As in D, when $\delta=0$ choose a sign pair $\nu_*$ at the original factors with $W(\nu_i)=0$ and $L(\nu_2)\ne0$ by duality (here $W(\cdot)$ denotes the ray sum). Also assign the split local pair $(b_1,b_2)$ at one extra copy from the preceding paragraph. This does not alter any sum. Take $\nu_1$ first, with a single additional prime $p_1$ satisfying $U=w=\theta=0,\ h\ne0$ and $T=c=\nu_1$. Put $\nu_2=-h$ there, and complete $\nu_2$ with one more supporting prime $p_2$ where $\nu_1=U=w=\theta=0$, $T=c=\nu_2$. These prescriptions use independence of $h,U$ and the private supports. They realize respectively the first and second columns. After subtracting $\Delta^2$ and removing $\theta$ by its type $s$ site, a protected sign pair is a matrix applied to $\nu_*$ plus a pair of multiples of $U$. At $p_1$ the local condition has columns $(c,-h),(0,c)$, with $c,h$ independent, and $U=0$. The matrix is lower triangular with equal diagonal entries. Subtracting that scalar multiple leaves a pure second multiple of $\nu_1$ in addition to the $U$ terms. The chosen copy excludes it since $b_1\notin L_2$ and $U=0$ there. The two $U$ terms were already excluded at the original sites.

When $\delta=1$ omit the pressure. Instead take a single ordinary pair $(s,t')$ with old restrictions $(b_1,b_2)$ and their negative on identical copies, and zero on all preceding places. Construct $t'$ first with two additional type $x$ primes where $w=U=h=0$ and $T=c=t'$; take $s=0$ there. Construct $s$ with two more type $x$ primes where $U=w=0,\ h\ne0,\ t'=-h$ and $T=c=s$. Use opposite inertias within each pair. As in D the prescribed difference of sign readings vanishes on $U,h,[2],[3]$ and all earlier protected sign characters, and the ordinary evaluations are independent. All split terminal rows of these two probes are zero by cancellation at the identical copies and within the two pairs, as in D. The matrix argument of the preceding paragraph applies verbatim to this pair. Moreover
$$
                   (t',b s)\notin\mathcal D+\langle w,\gamma\rangle^2 .
$$
Indeed at the last pair of primes the first component $t'=-h$ is unramified nonzero, and the whole first projection is $\langle c\rangle$ with $c$ ramified. This argument is independent of $b$.

With $H_X$ including $U$ and $H_Y$ including $w$ as in D, the protected intersections are now exactly
$$
   X_B=\Delta^2+\langle\nu_*\rangle,\qquad
   Y_B=P^2+\langle(s,t')\rangle
$$
as targets with the indicated omissions. For the sign intersection $U$ was handled at the original factors. For the ordinary one the private type $s$ tests below first remove $I,\psi_0$, and the original factors exclude the $w$ pair. Apply the translated cut of C interchanging the two axes. Use $U=0,h=1$ at every step. Independence modulo $H_X$ follows from the private supports. The unique invariant line of the nonzero nilpotent slope is the second axis. This gives the two targets, and all paired and scalar classes can be kept just as in D, subject to the scalar probe adjustment next.

### The fourth omitted-axis evaluation

Here the original method of taking a type $x$ place with $u=0$ and $U\ne0$ is unavailable. Use the local cup at the start instead. Prescribe $\psi_0=\gamma$ at one factor with $\operatorname{inv}(c\cup\gamma)\ne0$, and zero at all other preceding places. Realize this ordinary character with one further ramified split type $s$ prime by the Poitou–Tate prescription on the current full old sign space. Choose $M_0=\psi_0$ there. No constant restrictions at that prime are needed. Then $\psi_0\in Y_0$ but $\psi_0\notin Y$ by the original cup, and neither branch coordinate accepts it at its private type $s$ site. The difference of the $s,D$ terminal columns on this row is nonzero. In fact the test of $[m_{\rm conic}]=M_0-U-c$ against $\psi_0$ on all old places gives
$$
  \sum_{\rm old}\operatorname{inv}(\psi_0,[m_{\rm conic}])
       =-\sum_{\rm old}\operatorname{inv}(\psi_0,c)\ne0 .
$$
The $M_0$ terms vanish by local duality, the $U$ terms by reciprocity, and the private place has $c=0$. Later type $x$ steps take $\psi_0=0$, and type $s$ changes have $c=0$. Include the original copy in this computation only once on the nonzero assignment, regardless of how many copies were used for the local preparation. Thus the row is independent of the three common rows.

For each companion probe $\eta_i$ take just a pair of type $s$ sites with $U\ne0,w=0$, identical evaluations on the old sign group, opposite nonzero inertias, and $T=\eta_i$. Here $M_0=T-U$ distinguishes the two scalar lines. Choosing $x$ a cube unit gives $[D]=[2]$, $[r]=2u$ and $[s]=[D]+T+u$, so all five evaluations cancel within the pair. No private type $x$ exclusion is required in companion case A. All requirements on protected readings at later sites are the same as before. In particular sign evaluation of $\theta$ at the private supporting prime of $\psi_0$ need not be prescribed zero for a branch test since the branch there is unramified. For preservation of the companion **one must** also ensure $\theta$ lies in its local ramified line at that prime. We address this compatibility below.


Use **different** original factors for $\theta$ and $\psi_0$. The two orientations supply them, or take further copies as in reverseconic:local. Prescribe $\theta=0$ at the one used by $\psi_0$, and $\psi_0=0$ at every other original and subsequent place through the construction of $\Delta,P$. Consequently the Poitou–Tate prescription for the private prime of $\psi_0$ is zero on $\theta$ and on $\Delta$ by disjointness of the old assignments. These classes are therefore preserved there. The branch is unchanged. At the private primes of $\eta_i$ choose all preceding protected evaluations zero. These choices also explain why one cannot simply take both scalar pressures at the very same old place.

### Terminal comparisons

The scalar cuts of reverseupper and its terminal rank table now apply, with sign rank $7-\delta$ in the branch row. The resulting branch spaces are exactly the two torsion columns and the ordinary span of $z$ with the additional $Z_*,(s,t')$ if $\delta=1$.

As in D evaluate $P^*(\gamma,0)$ and $P^*(0,w)$ with the same lifts. First move $P^*(0,w)$ by the exceptional ray of A. Now independently move $P^*(\gamma,0)$ by the $J_1$ commutator of reversedependent, “Changing the exceptional prime”. Its proof applies since $h,U$ are independent; for the comparison cocycle use $\tau=0$, $\xi=h$. The differential is $-h\cup w\cup\gamma$ without any relation expressing $h$ by $u,U$. Both exceptional inputs have $h=0$ locally by $L(h)=0$ above, as needed for the local formula at $q_r$. The commutator over $K(w)$ fixes the full relative ray there, so it preserves $P^*(0,w)$ by (4) with auxiliary valuations zero. Equivalently take the entire nine-element list in advance. These computations with chosen lifts make $\mathcal P$ vanish on every actual constant test, even for a linear combination whose summands do not belong to $\mathcal D$ separately.

Finally use reverselower:variation and the companion case A commutator. If $\delta=1$, the additional ordinary pairing of $Z_*$ with $(s,t')$ uses the comparison of reversedependent, “The additional pairing”, with $\tau=b$ and $\xi=h+bU$. The fixed primitives there exist by local membership of $z,Z_*$ and Brauer injectivity, with no independence hypothesis on $u,U$. The extra functional is independent by the exclusion for $(t',b s)$ above. Specify it nonzero. Thus the ordinary radical is $\langle z\rangle$, the opposite group is entirely torsion Kummer, and the same square-order and matching argument as in A proves E on a single twist.



## Statement F — a toric place in lieu of the nonzero cup

In E replace the condition on $w\cup h$ by the existence of a rational prime $p\ne3$ such that
$$
        v_p(t)>0,\qquad v_p(U)\not\equiv0\bmod3,\qquad
                 w\ \text{unramified at }p .
 \tag{12}
$$
Keep (11), including its allowed equality case. It is important that $U$ remain **ramified** after killing $w$. All previous conditional inputs are retained.

### Two scalar choices

Work at split copies over $\mathbb Q_p(\zeta,w)$. This is unramified over $\mathbb Q_p$, $h=0$ there and $Q$ is toric. Choose $a$ nonzero unramified in the local cube group. Use reverseconic:scalar with these choices of $m_{\rm conic}$.

1. At copies of kind I use sufficiently small $m_{\rm conic}$ with class $U+a$. Then $c=\gamma=0$, $T=a$, $M_0=a-U$. The branch plane is the full first axis. On the companion the ordinary condition is $\langle a\rangle$ and the omitted-axis line is $\langle a-U\rangle$.
2. At copies of kind II use sufficiently large $m_{\rm conic}$ with class $U$. Then $\gamma=0$, $c=T=U$, $M_0=0$. The companion condition holds by the torsion label and the omitted-axis condition is the unramified line. The two branch columns span $\langle U\rangle^2$.

Indeed the scalar curves of trivial label have good reduction away from three (use the Fermat cubic also over 2), and nonzero ramified labels give their own line by split local duality. Both choices have the literal opposite paired lifts and zero branch and omitted-axis lifts. The ray argument is by invariance in the split quadratic algebra. In the formula of reverseconic:scalar with $A=\bar A$ the literal $F$ is $A(m_{\rm conic}+1)$, which is invariant, so the conclusion there is unchanged. Take enough disjoint copies of both kinds before growing the degree in E.

Use the scalar $\theta$ as in the original case A or omit it in case B. Take $\psi_0$ as in E with the sole nonzero old assignment now $a$ at a kind-II place. The pairing against $c=U$ is nonzero. The old restriction of $\theta$ can be zero there. The fourth terminal row and preservation argument of E apply.

For a companion probe $\eta$ assign $a,-a$ at two identical kind-I copies, then use the pair of private type $s$ primes of E. The difference of the two sign evaluations prescribed by these old assignments is zero on $U,[2],[3]$ by cancellation, and zero on $\Delta,\theta$ by the disjoint choices. Thus $U\ne0,w=0$ is allowed at the two primes. The split terminal rows are zero as in E. At a kind-I copy the test $(0,\eta)$ is excluded modulo the constants since $w=\gamma=0$, the branch is pure first and $a\notin\langle a-U\rangle$. This is the needed companion exclusion in case B. In the paired-lift proof of reverseupper:central one uses the **change** of the local half-sum on these supports. On both kinds of support of $\eta$ we have $w=\gamma=c=0$, so the change vanishes by $\Delta k_*=j_T\gamma-j_c w-j_\gamma M$ with $j_\gamma=0$ for a common input. The same trivial companion lift of $\gamma=0$ can be used in each search. This substitutes for the coincidence of the three scalar twists in the original proof. The case A commutator requires only the usual disjoint supports.

### Residual spaces

Let $R,d_0,\delta,Z_*,m$ have the meanings of D at the original factors, now with $h$ independent of $U$. At the kind-I copies a sign pair of multiples of $U$ must be pure first. Write $\epsilon=1$ if $(U,0)$ belongs to the original sign branch conditions and zero otherwise. All new prescribed sites preserve this test when present, including type $x$ sites since $U=0$ there. The large padding away from the original factors in E either kills $U$ or gives the full first axis. Thus the final constant sign space is at most $\epsilon$-dimensional. Also $L(U)=L(h)=0$ by the original opposite orientations.

Use the pressure construction in E if $\delta=0$, with the local old prescriptions of D orthogonal to the two $w$ directions. Take the extra test copy for the matrix argument with $U=0$, obtained by killing the remaining constants at a toric site of (12). All ordinary probes $(s,t')$ of (9) can be made as in E with the old values of $s$ now $a,-a$ at two identical kind-I copies and $t'=0$ there. The two assignments cancel on $U,h,[2],[3]$, and all earlier protected sign probes other than $U$ vanish there. Use two type $x$ pairs as in E. They give all three independent row exclusions of (10): at the last pair $s=c,t'=-h$ and $c,h$ independent force $\rho=0$ by the first projection, then $\alpha=0$ by the pure second and omitted lines both equal to $\langle c\rangle$. At the old kind-I copy $\beta=0$ follows from the distinct omitted line. This same copy excludes the pure second off-diagonal matrix entry as in E. Assign all probes disjoint old restrictions, in particular from the companion sites. Thus the $m$ by $m$ ordinary CT matrix can again be made invertible with zero internal probe block. For $Z_*$ use the comparison in E and the $w$ terms of D, since the extra constant first component $a' w$ adds just the usual fixed $w$ variation. Equivalently the opposite orientations allow subtraction of $(a'w,0)\in R$.

Set
$$
      e=\max(2\epsilon,2m-2,0).
$$
In (9) retain $e-\epsilon$ pure second sign probes and include the one additional class $(U,0)$ if $\epsilon=1$. Before the terminal cuts take difference $1+e-2m$. This is $1,-1$ or $3$. For $3$ one needs the sum of $b_v$ to be five. In the multiplicative schedules add two copies of the first nonsplit field and compensate negative scalar terms by inert $(1,1,0)$ rows. In the tame schedules take odd $f\ge5$: for $\epsilon_*=1$ use five weak and one trivial row with $t=-1$, then $3f$ inert $(1,1,2)$ rows. For $\epsilon_*=-1$ use $f$ weak rows of sign sum five and five trivial negative rows. In the good schedule use five real places, $f_*\ge5$ and $(f_*-5)/2$ inert $(1,1,0)$ places. The degree parities are unchanged. These modifications concern only the preliminary schedules, with all constants killed.

Choose the pure second probes $(0,r_i)$ on private split type $x$ primes as in B with $U=w=0,h\ne0$ and $T=c=r_i$. These sites exclude any first-coordinate multiple. They can be taken zero on the old set and at each other's supports. When $\epsilon=0$ prescribe a nondegenerate alternating matrix on them as in D. When $\epsilon=1$ prescribe such a matrix on all except $r_1$, keeping their entries with $r_1$ zero by the same simultaneous commutators. The protected sign intersection is now exactly as claimed: after testing the pressure and the pure second probes, only the $U$ pair can remain, and the kind-I and original factors leave precisely the $\epsilon$-dimensional space. The translated second-axis cuts and scalar cuts of E therefore work unchanged. The sign and ordinary terminal ranks and bounds are as in D, with dimensions $2+e$ and $1+2m$ at the end.

### The remaining opposite pairing

Suppose $\epsilon=1$. We need a single nonzero primary sign pairing between $(U,0)$ and $(0,r_1)$. On changing the four linear primes with common exceptional input its variation is the central test on $U,r_1$ with multiplier $\Delta c$. Indeed the derivative of the first lower component of the first lift changes by $-\Delta c\cup U$ and the second test sees just that component. At fixed places where $r_1\ne0$, the top $(U,0)$ is zero. Conversely $r_1=0$ at the old sites where $U\ne0$. At all split terminal primes both tests vanish by the sign prescriptions and $L(U)=L(r_1)=0$. At the inert terminal the branch is unramified. The cochain comparison of reverseupper:central thus gives the indicated primitive of $U\cup r_1$, which exists by these disjoint supports.

This sign Heisenberg test is allowed by reverseprimes:fixed, also with the other elementary sign readings. Here are the details of that extension of its finite-group argument. Over $K$ take independent sign coordinates extending $U,r_1$. Their Heisenberg field and the remaining coordinates have group $H_3\times V$, since the Heisenberg abelianization is already the first two coordinates. Using an ordinary primitive over $k$ gives an involution inverting the sign coordinates and fixing the Heisenberg centre. The resulting group $(H_3\times V)\rtimes C_2$ has no nontrivial quotient of 3-power order, hence is disjoint from the ordinary 3-group prescriptions. For irreducibles with trivial central or trivial $V$ character use the two cases of reverseprimes:fixed. Otherwise the two inverse nontrivial $V$ weights form a free orbit. Induce the irreducible on $H_3\times V$ of one weight, itself induced from $\langle X_0,Z_0\rangle\times V$ as in that proof. At $X_0$ the fixed cosets still give values differing by a nontrivial cube root, verifying reverseprimes:relative. The tensor product with any ordinary factor is handled by the identity in that factor. The central value at $q_x$ is therefore movable independently of all ordinary and linear sign restrictions. The other entries fixed on the pure second probes are unchanged since their primitive moduli involve only $U,r_i$, and their tests have zero evaluations at the moving split primes. This gives the required opposite pairing. Its row with $r_1$ and the nondegenerate block on the remaining probes make the full opposite block nonsingular, irrespective of the other entries of $(U,0)$.

The exceptional and ordinary comparisons of D and E now give $\mathcal P=0$ and the indicated ordinary rank. The opposite kernel on the finite Tate–Shafarevich group has dimension $e$, and the projected sign adjustment from B still works: the only extra first coordinate is $U$, already realized by the second torsion boundary $(U,c)$. Thus F follows on one twist.


## Statement G — two scalar choices at three

In E replace the condition on $w\cup h$ by
$$
                 s=v_3(t)>3,\qquad 3\nmid s .
 \tag{13}
$$
There is no further local hypothesis on $w$, including at three. Keep the **global** independence of $h,U$ and all the working hypotheses. Here $s$ is not capped at six. This covers $s=4,5,7,8,\ldots$.

We construct split copies playing the two roles in F. Choose $K_0$ an unramified extension of $\mathbb Q_3(\zeta)$ large enough for the unramified steps below. Take $F/K_0$ totally ramified cyclic cubic of break two killing $w$. If $w$ is ramified, use its own extension. Indeed the associated Kummer class before the unramified enlargement is anti-invariant, hence has valuation zero modulo three, and among the ramified unit layers of depths one and two only depth one has negative sign. If $w$ is unramified, kill it in the unramified step and adjoin a cube root of $\zeta$, of depth one over $K_0$. Thus $v_F(3)=6$. The break computations here use reverseweak:local, “Local fields and isogenies”. Write $\Delta=U/(d^3-U)$ multiplicatively, of valuation $s-3>0$. Then $v_3(d^3-U)=3v_3(d)$, so $U$ has valuation nonzero modulo three on $K_0$. Its Kummer extension has break three there. Restriction to $F$ gives break $2+3(3-2)=5$. Therefore $U$ has a representative $v=1+\beta$ of exact cube depth $9-5=4$ in $F$, that is, $v_F(\beta)=4$.

### The second pure line is deep

At $c=0$ write the split branch space $L_1\oplus L_2$ as in reverseweak. We claim that $L_2$ lies in the image of $1+\mathfrak m_F^5$. For $s>6$ it is zero since on the split multiplicative model $Q$ is toric and $\nu$ preserves the Tate coordinate with surjective map on multiplicative representatives. Splitting the Tate model costs at most a quadratic extension, with injective restriction.

Let $s=4,5$. There is a Galois good-reduction extension $M/F$ with upper ramification breaks at most two. Here are explicit details of this bound. Over $K_0$ adjoin a cube root of $1+\Delta$ if necessary to normalize $d^3-U=1$. This has break at most one since $v_{K_0}(\Delta)\ge2$. For $D=1+\Delta$ complete the square and translate the quotient equation in reverseweak:local. Scale in weights two and three by $3d'$ with $(d')^3=D$. The resulting model of $J'$ is
$$
          y^2=g(x)=x^3+P x+C,\qquad
   P=-\frac{D+8}{48D},\qquad C=\frac{D^2-20D-8}{864D^2}.
$$
Both coefficients are rational over $\mathbb Q_3$.

For $s=4$, $v_3(P)=0$ and $v_3(C)=-1$. The inverse of a root of $g$ satisfies the Eisenstein polynomial $3C X^3+3P X^2+3$ up to unit scaling. Its derivative at that inverse has valuation $4/3$, by the term $6P X$. Hence its discriminant has valuation four, so after unramified extension it generates a cyclic cubic with different exponent four, of break one. Over $K_0$ the break is two by the tame quadratic step (equivalently use the difference of the two uniformizers as below). Translation by the original root of valuation $-1/3$ gives good reduction, since the new linear coefficient is a unit and the quadratic coefficient is integral of positive valuation.

For $s=5$ write $\Delta=9r$ with $r$ a unit. Then $g(X-1)$ is Eisenstein with linear coefficient $3+P$ and constant coefficient $-1-P+C$ both of valuation one. Indeed $(3+P)/3\equiv-r$ and $32(-1-P+C)\equiv3r^2\bmod9$. Its discriminant has valuation three. Its splitting field over $K_0$ is cyclic cubic after the unramified enlargement. The differences of conjugate translated roots have valuation $1/2$ by the discriminant and transitivity. If $z$ is a root of $g(X-1)$ then $z^2/\pi_{K_0}$ is a uniformizer there, and its difference from a conjugate has valuation $6(1/2+1/3-1/2)=2$ upstairs. This gives break one. Translating by $z-1$ and scaling by a fourth root of three gives good reduction: the linear coefficient has valuation one by the two root differences, the quadratic one valuation at least one.

Adjoin these extensions, their Galois closures and the indicated tame scalings to $F$. They give good reduction also for $J$ by isogeny. In the compositum over $K_0$ the upper breaks are at most two by passage to quotients. Over $F$ the bound persists since the inverse Herbrand function for $F/K_0$ fixes $[0,2]$. This proves the claimed good-reduction assertion. In particular this proof does not kill the class $U$.

On the good models the derivative valuation of $\nu$ is $i=1-s/6\le1/3$, and reduction is supersingular by the two $j$ formulas. Any ramified Kummer class for this map over $M$ has break at most $3v_M(3)i/2$. Indeed the two nonidentity kernel points have formal valuation $v_M(3)i/2$, by factoring the degree-three formal map. A point can be taken formal modulo the image since the reduction groups have order prime to three. On passing to its cubic division field a formal preimage is displaced by a kernel point of valuation $3v_M(3)i/2$, so the break is bounded by this number, just as in reverseweak:local. A character over $F$ of break $j\ge5$ would still be ramified over $M$ with break
$$
                  \psi_{M/F}(j)\ge e(M/F)(j-2)+2
                             >v_M(3)/2 ,
$$
by the bound on upper breaks. This is impossible for a class of $L_2$. Thus the claimed depth follows.

In particular $U\notin L_2$, and $L_1=L_2^\perp$ contains every class of depth at least five, as well as $U$ by the second torsion column. For the depth pairing, if $a,b$ both have valuation at least five, $1+a+b$ differs from $(1+a)(1+b)$ by a cube since the quotient is of depth at least ten. The Steinberg relations for $-a/(1+b)$ and $-a$ then give $(1+a,1+b)=0$.

### The split scalar tests

For a scalar label $T$ write $W(T)$ for its split scalar Kummer line or space. With $v$ as above, away from the flexes
$$
                U\in W(T)\quad\Longleftrightarrow\quad
               T=[v(1+v x^3)]\quad\text{for some }x\in F
 \tag{14}
$$
by the model $l_0l_1l_2=\tau Z^3$ and its tangent ratio. The flexes add at most $\pm T,0$ to the Kummer classes, irrelevant to the following two tests.

Take $a$ of exact depth five. Then $U\notin W(a)$. For $x$ or $1/x$ of positive valuation the right side of (14) has exact depth four, by dividing by the cube of $1+x$ or using the reciprocal expression with $v^{-1}$. At a unit $x$ with $1+x$ a unit,
$$
 \frac{v(1+v x^3)}{(1+x)^3}
 =1+\frac{\beta(1+2x^3)+\beta^2x^3-3x(1+x)}{(1+x)^3}.
$$
This has exact depth four unless $x\equiv1$, in which case its depth is at least six. At $x\equiv-1$ put $l=v_F(1+x)$. For $l=1$ the normalized expression has depth one, and for $l\ge2$ the original expression has valuation four. None yields $a$.

At kind-I copies choose $m_{\rm conic}$ sufficiently small with class $a+U$, so $T=a$, $c=\gamma=0$ and $M_0=a-U$. We have $M_0\in L_1\cap W(M_0)$ but $M_0\notin W(a)$ by (14) and the torsion line $\langle a\rangle\subset W(a)$. Since $W(a)$ is self-orthogonal of half dimension, choose
$$
              \eta_{\rm loc}\in W(a),\qquad
              \operatorname{inv}(\eta_{\rm loc},M_0)\ne0.
$$
Then $\eta_{\rm loc}\notin W(M_0)+L_2$. Thus $(0,\eta_{\rm loc})$ is excluded from $\mathcal D$ at this copy. Also $(0,U)$ is excluded from the branch.

For kind II choose $m_{\rm conic}=v$, giving $c=[\beta]$, $T=c$, $M_0=c-U$, $\gamma=0$. We claim $U\notin W(c-U)$, so $c\notin W(c-U)$ either. By (14) otherwise $1+v x^3$ has class $[\beta v]$. Its valuation forces $x=-1+r'$ with $l=v_F(r')\ge2$. The ratio to $-\beta$ is
$$
             1-\frac v\beta(3r'-3(r')^2+(r')^3).
$$
For $l=2$ it has depth two, for $l\ge3$ depth at least five. It cannot have class $U$ of depth four. This proves the claim. By local duality take $\psi_{0,\rm loc}\in W(c-U)$ with nonzero cup against $c$.

### Use in F

Use separate copies of kind I with opposite $\eta_{\rm loc}$ for the companion, and the kind-II value for $\psi_0$. At these split three-adic copies the scalar and full branch indices remain at baseline. Define $\epsilon$ of F by admissibility of $(U,0)$ at **all** fixed places including kind II, since the branch there need not contain it. For the old sign pressure test and the ordinary paired probes $(s,t')$ use separate copies killing the constants and giving good or split Tate reduction at three, with $c=T=0$. The second pure line on those copies is contained in $W(0)$: in the supersingular case the same formal argument bounds its break by at most $v_F(3)/2$, and the trivial CM image is the depth-$3v_F(3)/4$ space by reverseweak:local after the indicated enlargements. In the multiplicative case the line is zero. The first pure line has dimension greater than $N$ by E. Hence choose $s_{\rm loc}\in L_1\setminus W(0)$, $t'_{\rm loc}=0$ for each ordinary pair, with opposite signs at identical copies. This excludes the pure second multiple in the matrix test and the last coefficient $\beta$ in (10) exactly as in F. These copies also work for the old sign pressure test. All remaining steps of F use only the properties just verified. This gives G.


## Statement H — the remaining nontrivial local units at three

The condition (13) of G can be replaced by $v_3(t)>3$ and $[U]\ne0$ in $\mathbb Q_3^\times/\mathbb Q_3^{\times3}$. The only additional case is $s=v_3(t)\in\{6,9,12,\ldots\}$, for which $U$ is represented by a noncube unit at three. We keep all other hypotheses including independence of $h,U$ globally.

Use $F$ of G with absolute ramification six and **odd** residue degree. More explicitly, if $w$ is ramified take $\mathbb Q_3(\zeta,w)$, and otherwise take $\mathbb Q_3(\zeta_9,w)$. The residue field $\mathbb F_q$ has $q=3$ or $27$. The unit classes $U$ and $[2]$ both have exact depth eight: they have depth two over $\mathbb Q_3(\zeta)$, hence break one, which persists after unramified extension and the cubic of break two. Let $\pi$ be a uniformizer in $F$.

For $s>6$ the second pure line at $c=0$ is zero as in G. For $s=6$ it is contained in the unramified line. Indeed both $j$-invariants have valuation zero, and the curves have potentially good ordinary reduction. Inertia on an auxiliary Tate module then acts through the automorphism group of the good ordinary special fibre, of order two in characteristic three. For example after completing the square the cubic of an ordinary curve has nonzero quadratic coefficient; comparing that coefficient under coordinate scaling forces scale squared equal to one, and then the linear coefficient forces translation zero. Thus good reduction is attained after a prime-to-three extension, where $\nu$ is étale by differential valuation zero. Its Kummer condition is unramified and this descends by the same prime-to-three restriction. In either case $L_2$ excludes $U$, and $L_1$ contains the units.

Use the kind-I test in G with $a$ of exact depth **one** instead of five. To see $U\notin W(a)$, use (14) with $v=1+\beta$ of depth eight. When $1+x$ has valuation $l=1,2$ for a unit $x$, the comparison with $(1+x)^3$ has depth at least $\min(6-2l,8-3l)\ge2$. For $l\ge3$ the original expression has valuation eight. For the remaining $x$, inversion if necessary shows depth at least two. This proves the test.

### Constructing kind II via the residue field

Take a prospective companion class $c=[v]$ with $v=1+\beta$ now of exact depth **five**. Let $S(c)$ be the set of scalar labels $T$ for which $c\in W(T)$. On labels in the depth-eight subgroup, (14) applied with $c$ in place of $U$ says that $T$ is the class of $v(1+v x^3)$. Torsion exceptions are impossible. If $x$ or its inverse has positive valuation this class has depth five. For a unit with $l=v_F(1+x)=1$, comparison with $(1+x)^3$ gives exact depth two. For $l\ge2$ the valuation is five. When $l=0$ the normalized expansion of G has depth five unless $x\equiv1$. Thus the depth-eight labels can only come from $x=(1+z)/(1-z)$ with $v_F(z)\ge1$. Up to multiplication by a cube the exact expression is
$$
  2\left(v(1+3z^2)+\frac{v\beta}{2}(1+3z+3z^2+z^3)\right)
      \equiv 2\left(1+3z^2+\frac{\beta}{2}z^3\right)
                                \pmod{\pi^{10}} .
$$
Here $v(1+\beta/2)=1+3\beta/2+\beta^2/2$, and depth ten consists of cubes. Write $a_0=\overline{3/\pi^6}$ and $b_0=\overline{\beta/(2\pi^5)}$, both nonzero. Via the depth-eight quotient by depth nine, the image is precisely the translate by $[2]$ of the image of
$$
                       d\longmapsto a_0d^2+b_0 d^3 ,
                       \qquad d=\overline{z/\pi}.
$$
Every value of this polynomial occurs at a nonzero $d$, since zero also occurs at $-a_0/b_0$. Holding such a $d$ fixed and varying $z$ by a multiple of $\pi^2$ varies the depth-nine coefficient arbitrarily: the term $6z\Delta z$ has valuation nine with nonzero residual multiplier and all other changes have higher valuation. Thus the image in the depth-eight subgroup is the full inverse image of the stated residue set. This also accounts for any collapse of residue coefficients in the last unit layer.

The image $S$ of $y\mapsto y^2+y^3$ on $\mathbb F_q$ is proper since $0,-1$ collide. It has exactly $q-1$ ordered collisions of distinct inputs: specifying a nonzero difference $d$ fixes the sum to be $-d^2$, giving exactly one ordered pair. By Cauchy–Schwarz $|S|\ge q^2/(2q-1)>q/3$. Hence $S$ is not an affine $\mathbb F_3$-subspace. It contains two points with their third affine-line point missing. Indeed closure under the operation $(x,y)\mapsto-x-y$ would give closure under additive inverses and addition since $0\in S$.

Our residue polynomial has image $(a_0^3/b_0^2)S$. Because $q$ is an odd power of three, $-1$ is nonsquare. Varying $b_0$ and allowing the two orientations of a line realizes every direction for this missing-third-point configuration. Use the nonzero direction given by $U$ modulo depth nine. Thus we can choose $\beta$ and $T$ with
$$
                 T,T+U\in S(c),\qquad T-U\notin S(c).
$$
For $T+U$ take the $x$ supplied above and set $m_{\rm conic}=1+v x^3$. Then $[m_{\rm conic}-1]=c$, the scalar companion label is exactly $T$, and $c$ satisfies the companion condition but fails the omitted-axis condition of label $T-U$. These are the kind-II data of G, including a choice of $\psi_{0,\rm loc}$ by duality. All other simultaneous steps are unchanged. This proves H.


## Statement I — local index improvements away from three

For E through H define
$$
      \mathcal Q=\{q\ne3:v_q(t)>0\ \text{or}\
                                3\nmid v_q(U)\}.
$$
The right side of (11) can be replaced by
$$
                  \sum_{q\in\mathcal Q}
                         \frac{1}{[\mathbb Q_q(\zeta):\mathbb Q_q]}.
       \tag{15}
$$
The same equality condition applies. Also F needs only $3\nmid v_p(U)$ and $w$ unramified at some $p\ne3$, regardless of the valuation of $t$ there. These are claims for $u=U$ with $h$ independent of $U$. For the index changes we must work without killing $w$ on growing sets of local factors.

### Toric primes, $v_q(t)>0$

Work over $F=\mathbb Q_q(\zeta)$. Take the given split coefficient components $A,\bar A$ and a sufficiently small $m_{\rm conic}$ in the conic formula (not necessarily in the equal-coefficient scalar formula). Writing $\lambda_0=A/\bar A$, the tangent values are
$$
    H=\frac{\lambda_0(m_{\rm conic}^2-1)}{m_{\rm conic}+\lambda_0},
     \qquad
    H'=\frac{m_{\rm conic}^2-1}{\lambda_0m_{\rm conic}+1}.
$$
Both are close to $-1$. Thus $c=\gamma=0$, and the companion and omitted constraints hold. The branch has full first axis, so $z=(-w,0)$ is allowed without killing $w$. The opposite plane has full first projection as well, so any lower discrepancy is absorbed by a local branch Kummer adjustment. Take such copies in multiples of three for the ray sums. Their second-axis local dimension is zero.

### The other ramified primes of $U$

Suppose $3\nmid v_q(U)$ but $v_q(t)\le0$. Then $v_q(U)<3v_q(d)$, $v_q(t)=0$, and $h=-U$ locally. Over $F=\mathbb Q_q(\zeta)$ the labels $U,h$ are still ramified. After adjoining a cube root of $U$ the elliptic curves have good reduction: one can normalize $d^3-U$ to one and the discriminant is a unit. The inertia representation of $J'$ before the extension is nontrivial, since it is already nontrivial on the three-torsion by $h$. Thus on the Tate module its eigenvalues for a generator of this inertia quotient are $\zeta,\zeta^2$.

If $c=\pm U$, the augmentation lattice of the triples has the same two inertia eigenvalues. Therefore $V_3(B)^I$ has dimension two, where $I$ is inertia. This implies a nonzero **unramified** local branch Kummer class. Indeed the saturated lattice $T_I=(T_3 B)^I$ is preserved by the difference map, of determinant of valuation one there since its square is $-3$. The group $D_I=(T_I\otimes\mathbb Q_3)/T_I$ embeds in $B[3^\infty]^I$ and is stable under Frobenius. The difference on it is surjective with kernel of order three fixed by Frobenius, since the whole residual branch kernel is split here. The Frobenius invariants of $D_I$ are finite as they are rational local torsion. Hence their cokernel for the difference also has order three. A nonzero cokernel representative has an inertia-fixed division point in $D_I$; its displacement is unramified and nonzero, since zero displacement would give a division in the Frobenius invariants. The branch plane already contains the ramified column $(U,c)$. Orthogonality forces its nonzero unramified direction to have both coordinates nonzero, on the other diagonal. Thus the projections onto both coordinates are full and both pure lines are zero.

When $w=0$ this case supplies the two local roles in F. For kind I take $m_{\rm conic}$ sufficiently small of class $U$. Then $c=\gamma=T=0$, $M_0=-U$, and both pure branch lines are $\langle U\rangle$ by the columns $(0,U),(U,0)$ at $c=0$. The companion condition is the unramified line. For kind II use the original choice of F with $c=T=U$; also take copies with $[m_{\rm conic}-1]=-U$ near one, giving $c=-U,T=U,M_0=0$. These two orientations exclude both constant sign directions. For the branch probes requiring $b_1\notin L_2$ use $(U,U)$ on kind-II copies with $c=U$. Here $b_1$ also lies outside $W_0+L_2$ since $W_0$ is unramified. Paired opposite old assignments at identical copies cancel on all constants as before. When testing the protected intersection, first exclude the two $U$ coefficients on a spare pair of opposite copies where all pressure probes vanish, then use the designated copy. This proves the extension of F by passing first to $\mathbb Q_q(\zeta,w)$ if $w$ is unramified.

For the growing index copies over $F$ itself, we still need to allow $w$ nonzero.

* If $w=\pm U$ choose the split component so that $w=U$. Take $c=\gamma=U$, $T=-U$. Indeed take $[\lambda_0]=-U$ with positive valuation, $m_{\rm conic}=\lambda_0 r^3$, and choose $r$ near $-1$ with $[1+r^3]=U$. This is possible by Hensel since $q\ne3$. The displayed tangent values have classes $-U,0$ respectively, and the labels follow. Then $z=-(U,U)$ is the negative second column, $M_0=U$ and both scalar tests hold by torsion. The opposite first projection is full, hence the lower adjustment is available. For the other orientation take $[m_{\rm conic}]=U$ with $0<v(m_{\rm conic})<v(\lambda_0)$ and $[\lambda_0]=-U$. The tangent classes are $U,0$, giving $c=\gamma=-U$, still $T=-U$ and $z=-(U,c)$. One may use both orientations.
* If $w,U$ are independent locally, $w$ must be unramified. To see this, use the original local conditions after the extensions of degree a power of two. With the notation of E we have $C=\operatorname{inv}(w\cup U)$, so $A^2+B^2=1$. If $A=0$ then $U$ is a nonzero multiple of $c$ and $h=-U$. In this case the two columns may coincide up to scalar, but $z$ must pair to zero with both. More directly, $T\cup c=0$ and $T-U$ pairs to zero with $\gamma$, forcing $T=U$. Thus $M_0=0$ and $\gamma$ is unramified, and so is $w=B\gamma$. If $B=0$ the same relations give $T=0$, hence $c$ and $w=A c$ unramified. Unramifiedness descends through extensions of degree prime to three.
* For $w$ unramified nonzero take $c=w,\gamma=U,T=0$. To realize this choose $[m_{\rm conic}]=U-w$ with negative valuation and choose $[\lambda_0]=-w$ with valuation greater than $-v(m_{\rm conic})$. Then $H,H'$ have classes $[\lambda_0m_{\rm conic}]=U+w$ and $[m_{\rm conic}^2]=w-U$. The companion class is unramified, $\gamma=-M_0$ and $z$ is the negative first column. The two columns $(w,U),(U,w)$ already span the full branch plane with zero pure lines, so the same lower adjustment applies.

All choices use the freedom to multiply the two coefficient components by cubes. Use triples of identical assignments for the rays, and include any nonzero $\gamma$ assignments among the original factors when defining the pressure alternative. They all have $L(h)=L(U)=0$ locally. If a newly added nonzero-$\gamma$ assignment changes companion case B to A use the case A pressure on an unused copy. In the construction of E the original cup already gave case A. In F and its extensions the separate kind-II factor for $\psi_0$ remains free of $\theta$. In applying the exceptional comparison with $h$ independent the argument uses $L(h)=0$ and the fixed input offsets, without requiring old orientation cancellation of the individual $P^*$ sums. Paired orientations on the original inverse-section factors still suffice for the exclusions used in E.

Each growing copy described here contributes $-1$ to the second-axis scalar index relative to the ordinary unramified baseline, at cost exactly $[\mathbb Q_q(\zeta):\mathbb Q_q]$ in degree. This proves (15) with the same split padding argument. In particular any one such prime split in $\mathbb Q(\zeta)$ suffices for the index condition, as do any two nonsplit ones.


## Statement J — a neighborhood of the diagonal specialization

In E replace the nonzero cup by
$$
          [U]\ne0\text{ over }\mathbb Q_3,\qquad
                                v_3(d^3/U)>15 .
       \tag{16}
$$
This has $s_3=3$, and again assumes global independence of $h,U$. There is no condition on $w$ at three. This threshold is a sufficient bound for a local comparison. It is unlikely to be sharp.

### Comparison of two pure tests with $d=0$

Take $F=\mathbb Q_3(\zeta,w)$ if $w$ is ramified, and $\mathbb Q_3(\zeta_9,w)$ otherwise. Its absolute ramification is six. At $d=0$ the Jacobian $J$ is isomorphic over $F$ to the CM curve $E(U)$. Indeed the model $U x_0^3+x_1^3+x_2^3=0$ of reversebridge gives $Y^2=X^3-432U^2$ by $X=-12U x_0/(x_1+x_2)$, $Y=36U(x_1-x_2)/(x_1+x_2)$. Since $-432=16(\sqrt{-3})^6$ this yields the indicated label, and $Q$ generates the CM kernel. Thus $J'$ is also $E(U)$ with $R_0$ generating its CM kernel. The two maps $f_\pm$ in reverseeuler identify the local branch with the product of CM twists of labels $U+c$ and $U-c$, commuting with the differences up to signs. Both $e_i$ have nonzero projection on both factors by reverseweak:local. In particular,
$$
  L_1(0)=W(U),\qquad
       (0,U)\in W_B(c)\ \Longrightarrow\
                   U\in W(U+c)\cap W(U-c).
       \tag{17}
$$
The argument below transports exactly these two tests to the parameters of (16). In $L_1(0)$ the zero refers to $c$, not the curve parameter.

Put $D_0^3=-U$, $z=d/D_0$, $q_0=1+z^3$. The Tate model $y^2-3dxy-(d^3-U)y=x^3$ is obtained from the three tangent forms of reversebridge, equivalently by scaling the normalized model of reverseweak in weights two and three. For example in terms of the $m_i$ the original affine coordinates are $-(d^3-U)x_0/m_0$ and $-(d^3-U)\zeta m_1/m_0$. This identifies the unscaled model over $F$. Use the normalized quotient with $a_4=-15d(d^3-U)$ and $a_6=-(d^3-U)(27d^3+7(d^3-U))$. After completing the square, scaling both curves by $D_0$ and the quotient additionally by $\sqrt{-3}$, the models are
$$
 \begin{array}{ll}
 J:&Y^2=X^3+(9/4)z^2X^2+(3/2)zq_0X+q_0^2/4,\\
 J':&Y^2=X^3-(3/4)z^2X^2-(3/2)zq_0X+q_0(4z^3+q_0)/4 .
 \end{array}
$$
The marked $Q$ is $(0,-q_0/2)$; the kernel $R_0$ on $J'$ has representatives $(z^2,\pm1/2)$. For the latter use the $x$-coordinate $-3d^2$ before scaling: the normalized $\phi$ sends either of the three-division points off its kernel to this coordinate, as one sees from $x(\phi P)=x+a_1a_3/x+a_3^2/x^2$ and $3x^3+a_1^2x^2+3a_1a_3x+3a_3^2=0$. Substitution yields the displayed $Y$ values.

Adjoin $b^3=1/4$, $\varpi^4=3$ and use $X=-b+\varpi^2 X'$, $Y=\varpi^3Y'$. Both models have good reduction and agree with their models at $z=0$ modulo every element of valuation at least $r=v_3(z)-1/2$ in the sense of congruence modulo the ideal $\{x:v_3(x)\ge r\}$. More explicitly the limiting cubic has unit linear term $3b^2/\varpi^4$ and zero constant. All changed coefficients have valuation at least $r$ in their differences, the worst possible contribution being $3zq_0/\varpi^6$ up to units. In the formal parameter $-X'/Y'$ the marked points agree to the same depth: their parameters are $2\varpi b/q_0$ and $\mp2\varpi(b+z^2)$ respectively. The descent actions have identical coordinate formulas, since the scalings and translation are independent of $z$; their translations are integral since $b$ and any cube-root-of-unity multiple of it agree to valuation $1/2$. This gives the same group law and Galois action on reductions modulo that ideal.

For clarity about the bound on the field, testing a class of $L_1(0)$ means asking if $g\mapsto a_g Q$ is a coboundary on $J$. Trivialize $a$ by a cubic extension and include the roots just used and $D_0$. For the other test lift a point representing $(0,U)$ to a sum-zero triple on $J'$. Its displacement would be of the form
$$
                   (i\,U_g+\alpha_g)R_0 ,
$$
where the common coefficient $\alpha$ satisfies the cocycle law dictated by permutation of the entries ($d\alpha=\pm c\cup U$ according to indexing). Conversely any such displacement gives the required local branch class. The triples of readings $(c_g,U_g,\alpha_g)$ multiply by a triangular law, so the kernel cuts out a Galois extension of degree dividing $27$. It already contains $D_0$. Include $b,\varpi$ as above. In either test the resulting Galois field $M/F$ has $3$-part of degree at most $81$, even for an arbitrary choice of $\alpha$. There is no need to adjoin every character at once. A point solving the displacement is defined over $M$, since the prescribed cocycle is zero on its absolute Galois group.

A solution on one curve now gives a solution modulo depth $r$ on the other by the congruence and smooth lifting of points. For triples lift two entries and take the third to be minus their sum. The error is a cocycle of the finite Galois group valued in formal points of depth $r>4+1/2$. It is a coboundary in the full group. Indeed on these odd formal group laws $[3](X)=3X+O(X^3)$, so multiplication by three bijects the subgroups of depths $l$ and $l+1$ for $l>1/2$ by successive approximation. Division by the group order is thus unique there after losing at most four in depth. The usual averaging of a cocycle, negating the sum of its values and dividing by the group order, gives the cobounding point. This commutes with the sum-zero and Galois actions. The same argument works in reverse. It proves that the first test in (17) and membership of $(0,U)$ in the second test agree with the $d=0$ answers under (16).

### The case of valuation nonzero modulo three

The class $U$ has depth four by G. Write $U=[1+\beta]$, $v_F(\beta)=4$. We use the kind-II construction of G with $c=[\beta]$. It also excludes $(0,U)$ by (17): the label $U-c$ has valuation two modulo three, whereas the right side of (14) has only valuations zero or one, as proved in G.

For kind I first note that $W(U)$ contains all classes of depth at least eight. By self-duality it suffices to check that it contains only classes of depth at least two. A nonunit class $b'$ of valuation nonzero modulo three cannot belong to $W(U)$, since $b'(1+b'x^3)$ has nonzero valuation modulo three. For $b'=[1+\delta]$ of exact depth one, examine the same expression with this representative. Unless $x$ is a unit of residue $\pm1$ it has depth one, also using inversion for $x$ of negative valuation. At residue $-1$ its valuation is one. At residue $1$ use the expansion with $x=(1+y)/(1-y)$ in H: the constant part inside parentheses is $1+3\delta/2+\delta^2/2$, and the first nontrivial term has depth two, strictly before the other terms and before $[2]$ of depth eight. This proves the claim, using the same Steinberg pairing argument as in G.

Choose $T$ in the depth-eight subgroup with $U\notin W(T)$. Indeed (14) can have depth at least eight only at $x=(1+y)/(1-y)$ with $v_F(y)\ge2$. At $v_F(y)=1$ the term $\beta y^3/2$ is of depth seven and unique at that depth. For $v_F(y)\ge2$ the depth-eight residue is fixed, namely that of $[2(1+\beta^2/2)]$, so choose a different residue. Then $T-U\in W(U)=L_1(0)$ but $T-U\notin W(T)$. This gives the kind-I test of G with $c=0$.

### The unit case

Now $U=\pm[2]$ over $F$ with depth eight. Write $\pi=\zeta_9-1$ if available. More generally, when $w$ is ramified choose a uniformizer with $\overline{3/\pi^6}=-1$; this already holds for any uniformizer over residue field $\mathbb F_3$ since $\sqrt{-3}\in F$. We need the depth-eight residue $\lambda_2$ of $[2]$ to satisfy that $\lambda_2/a_0$ is nonsquare, where $a_0=\overline{3/\pi^6}$. This follows directly. Choose $b'$ of valuation two so $(b')^3/3$ has residue one. Because $[3]$ has depth four by the computation of G, one may take $(b')^3/3\equiv1\bmod\pi^4$. The class of $2$ has representative $(-2)/(1-b')^3$. Its leading difference from one is $3b'$ at depth eight, since $-2-(1-b')^3=-3+3b'-3(b')^2+(b')^3$. Thus $\lambda_2/a_0=\overline{b'/\pi^2}$ has cube $a_0$, a nonsquare. The latter is $-1$ also for $\pi=\zeta_9-1$ by the cyclotomic polynomial.

There is a class $b_*$ of depth five with
$$
                  b_*\in W(U)\cap W(-U),\qquad
                  b_*\notin W(0).
$$
Use the depth-five computation of H with residue polynomial $a_0 d^2+b_0d^3$. Its image must contain $0,\lambda_2$ and miss $-\lambda_2$. After scaling to $x^2+x^3$ the desired nonzero included value is nonsquare and the desired missing one is square. Every nonsquare is represented: for $c$ nonsquare the separable cubic $x^3+x^2-c$ has nonsquare discriminant $4c$, hence Frobenius transposes two roots and fixes one. There is a missing nonzero square since the image is proper and contains zero. Choose $b_0$ giving that missing square. H supplies full lifting to depth nine. Hence the asserted $b_*$ exists.

For kind I take $T=c=0$ so $M_0=-U$. The class $b_*$ lies in $L_1(0)\cap W(M_0)$ but outside $W(T)$ and gives the dual companion exclusion as in G. For kind II take $T=U$, $c=b_*$, so $M_0=0$. The scalar $m_{\rm conic}$ exists as in H using $b_*\in W(-U)$.

Finally supply a separate copy excluding $(0,U)$. Write $U=[1+\beta]$, $\beta_0=\overline{\beta/\pi^8}$. In (14) the only way to attain a label of exact depth two is $v_F(1+x)=2$, as in H. Its leading coefficient must be
$$
                     a_0 y^{-2}-\beta_0 y^{-3},
               \qquad y=\overline{(1+x)/\pi^2}\ne0 .
$$
This set contains zero and omits at least one nonzero residue. Choose $\delta_0\ne0$ so that one of $\pm\delta_0$ is omitted and $a_0/\delta_0$ is nonsquare, using odd residue degree. Put $v=1+\delta$ with $\overline{\delta/\pi^2}=\delta_0$ and $c=[v]$. Then at least one of $U\pm c$ does not admit $U$, excluding $(0,U)$ by (17). We can realize this copy with $T=c$ by setting $m_{\rm conic}=1+v x^3$ of class $U$ with $x=\pi^2 y$. After comparison with $(1+x)^3$, the leading coefficient at depth eight is $\delta_0\bar y^3-a_0\bar y$. This additive map is invertible since $a_0/\delta_0$ is nonsquare. Varying $y$ by a multiple of $\pi$ then prescribes the depth-nine term by the nonzero linear coefficient. This proves the required choice with all scalar and local lift conditions.

Use the weak split copies of D killing the constants for the remaining branch probes in F. Here $L_2\subset W(0)$ and $\dim\operatorname{pr}_1 W_B>N$, so we may take $(b_1,b_2)$ with $b_1\notin W(0)$; in particular $b_1\notin W(0)+L_2$. The second-axis index is strictly decreased. This completes the reduction of J to F.


### Sharper threshold for J

One may replace the strict inequality in (16) by
$$
                            v_3(d^3/U)\ge8 .
$$
The change uses a different quotient for the pure second test, and a trace estimate. Here are details so that the extension degrees and precision do not rely on an arbitrary Heisenberg primitive.

Use $C=\operatorname{Res}^1J$ on the triples corresponding to $c$, with signs split, and write $D$ for the cyclic difference. There is a surjective homomorphism $C\to B$ defined geometrically by choosing a sum-zero triple $Z$ with $DZ=P$ and sending $P$ to $[(\phi Z_i)_i]$. The choices differ by $\Delta J[3]$ whose image is diagonal $R_0$, so this descends. The kernel is $\Delta\langle Q\rangle$: if all $\phi Z_i$ are the same multiple of $R_0$, then $Z_i=a R+j_i Q$ with $\sum j_i=0$ in $\mathbb F_3$, so $j_i$ is affine in $i$ and $DZ$ is a diagonal multiple of $Q$. Conversely these triples realize all such multiples. Finally $\Delta R$ maps to $\pm e_2$ by taking $Z_i=-iR$. Thus the pure second test is equivalent, up to a common sign, to asking whether a cocycle
$$
              \Delta(U_gR+b_gQ)
$$
is a coboundary on $C$. By the flex formula the equation is $db=-U\cup U$. Thus $b=U^2/2+B_0$ with $B_0$ an ordinary character. For **each** possible $B_0$ a sufficient comparison field is generated over $F$ by cube roots for $c,U,[2],B_0$ and $\varpi$. The first test of (17) uses just the corresponding field for $a,U,[2],\varpi$.

Use only the good $J$ model above. The point $R$ also agrees to depth $r=v_3(z)-1/2$ in that model: choose the flex with $x_1=0,\ x_2=D_0 x_0$, changing $R$ by a multiple of $Q$ if necessary. Then $m_0=D_0(1+z)x_0$ and $m_1=\zeta D_0(1+\zeta z)x_0$. Before the final good scaling the coordinates are
$$
     X=-(1-z+z^2),\qquad
     Y=-q_0\zeta^2(1+\zeta z)/(1+z)-(3zX+q_0)/2 .
$$
Here $v_3(Y|_{z=0})=1/2$, $v_3(X|_{z=0}+b)=1/3$ and each coordinate difference has valuation at least $v_3(z)$. In the parameter $-\varpi(X+b)/Y$ the difference therefore has valuation at least $v_3(z)-5/12>r$.

For either test the new finite Galois field $M/F$ has upper breaks at most nine by the unit and valuation calculation of reverseweak:local and passage to quotients. If $\mathfrak d$ is the exponent of its different upstairs and $e_{\rm rel}$ the relative ramification, then
$$
   \frac{\mathfrak d}{v_M(3)}
       =\frac16\int_{-1}^9(1-|G^t|^{-1})\,dt<10/6 ,
$$
using the different formula in upper numbering. There exists $\theta\in M$ of trace one with $v_3(\theta)\ge-\mathfrak d/v_M(3)$ by the trace ideal formula used in reverseweak:decrement. Linearize formal points by the formal logarithm at depth $>1/2$. For this bound, the normalized invariant differential has integral coefficients on the good model, so the degree-$j$ term of its integral has denominator valuation at most $v_3(j)\le(j-1)/2$. The logarithm and its inverse therefore preserve every depth $>1/2$ by successive approximation. The action on the logarithm is semilinear, also for permutations on the triples. For an error cocycle $x_g$ in logarithm coordinates a cobounding point is
$$
                       -\sum_g g(\theta)x_g .
$$
Its depth is $>r-10/6\ge1/2$ under the improved bound. It has sum zero for the triples. This replaces the division by $|G|$ in J and proves the claimed sharpening.


## Statement K — the conductor-three case with $u=0$ and $w$ ramified at three

Use C07/result.md §§2 and 4 and the hypotheses there, including its extended sign prime comparison, the analytic and geometric bridge inputs and its exact finiteness assumptions. Take $d=-2$, $U=-9$, $h=u=0$ in cube classes, $w\ne0$ ramified at $3$. Assume local solubility of the original surface. Then the construction of C07 §4 gives a rational point with the modifications below. This is a new application of the relative exceptional ray in A. In particular it does **not** rely on a nonzero primitive for $u\cup\alpha_i$.

### Local and upper steps

If $w$ is proportional to $\kappa_9$ globally use the branch point of C07 §4.5. Otherwise take the imaginary quadratic working field $k$ of §4.2 and $K=k(\zeta)$, with the same two $\mathbb Q_3$ factors and $m=6,12$. The sign companion dimension is two at each, the omitted-axis sign dimension zero, the pure first branch sign condition is the unit line and its ordinary analogue is the unramified line. In particular $\gamma$ belongs to the latter and is nonzero at three by the ramification of $w$. We are in companion case A. At a ramified $w$ site away from three the valuation test of §4.3 forces $U=0$ locally, since $u=0$ and $w\ne0$ there. Use exactly the last case of that paragraph, including its lower lift calculation. At other places and the extra inert prime use the choices there. The cubic and quadratic rays are verified in §4.3 using only the displayed labels and orientations.

Use §4.4 with its rank parameter four. Omit the nonzero-$w$ type $r$ triple entirely. The only use made of it in the scalar cuts was to exclude $u$ and $w$. The former is identically zero; the latter is excluded from $Y_1$ by the ramified value at the two places above three. The common and private ordinary probes all vanish there, and $I,\psi_0$ are still separately excluded at their type $s$ sites. The $U$ test and all private type $x$ sites with $U\ne0$ are still available since $u=0$. Protect the four sign probes $\alpha_i$ at their type $s$ sites, with $w=0,U\ne0$ and $T=\alpha_i$ there, and their split terminal evaluations zero. Thus the scalar and branch cuts give
$$
  X_1=\langle c\rangle,\quad Y_1=\langle\gamma\rangle,\qquad
  X_B=\langle(c,0),(U,c)\rangle,\quad
  Y_B=\langle z,(\gamma,0)\rangle ,
$$
as well as $X_0=\langle M_0\rangle$, $Y_0=\langle\gamma\rangle$, $X=\langle T,c,\alpha_1,\ldots,\alpha_4\rangle$ and $Y=\langle\eta_1,\eta_2\rangle$. All new branch ramification has $w=0$; the old nonzero-$w$ ramification is prescribed and unchanged between searches.

### The moving companion row from changing the exceptional input

First impose $\mathcal P(\gamma,0)=0$ using the scaling of C07 §4.5 before changing the exceptional input. This is available by independence of $w,\kappa_9$ and the private ramification of the ordinary probes. The resulting value is independent of the exceptional input within the prescribed ray over $K$: the old contribution is unchanged, and the exceptional term is the fixed reading of $\kappa_9$ times the fixed valuation of $c$.

For each specialization, work over $K$. Let $p_\pm$ be the actual global lower entries of the paired points. As in C07 §4.5 put $D_*=(p_+-p_-)/2$. Since $u=0$,
$$
                 dD_*=-j_1(T\cup c+w\cup\gamma).
$$
The class $w\cup\gamma$ vanishes: the paired labels give the two local equations $(T\pm w)\cup(\gamma\pm c)=0$ and the companion gives $T\cup c=0$. Subtract, then use Brauer injectivity. Choose a primitive $E_\gamma$ with $dE_\gamma=w\cup\gamma$. Therefore
$$
                    D_*+j_1 E_\gamma
$$
is a global lower entry above $c$ for the companion. In comparing to a new exceptional input take $E_{\gamma'}=E_\gamma+E$, with the cochain $E$ of A having $dE=w\cup\Delta\gamma$. This uses a new primitive for each input only in the cochain calculation. No variable extension is imposed on a linear output.

The CT comparison against $\alpha_i$ is especially short. The old place with $\alpha_i$ ramified is its private split type $s$ site. There $w=0$, so $E=-j_\gamma w=0$ on the fixed local data. The paired half-difference itself is a local actual lift above $c$ there because $u=w=0$ and the twists coincide. We may take that lift as the local companion lift separately in each search. Thus there is no change at this site. At the other earlier nontrivial data the probe vanishes. At any remaining fixed good sites the paired comparison and companion choices are unramified, and $E=-j_\gamma w$ is unramified. At the four split terminal sites $\alpha_i$ is zero, and the inert terminal likewise has trivial sign reading. All other ordinary good sites contribute zero by unramifiedness of the local changes. It follows, up to a common nonzero factor, that
$$
       2\Delta\operatorname{CT}_{X}(c,\alpha_i)
          = j_1\sum_{v\ {\rm auxiliary\ of}\ K}
                            \operatorname{inv}_v(E\cup\alpha_i).
       \tag{18}
$$
At the auxiliary primes the non-$E$ terms are unramified as above. Global reciprocity makes the choice of $E_\gamma$ immaterial. In particular (18) is valid even if both individual companion classes and their geometric lower entries change.

Choose **five** auxiliary split places of $k$, split in $K(w)$, away from the fixed conductors, with evaluations forming the dual basis to
$$
                         U,\alpha_1,\alpha_2,\alpha_3,\alpha_4
$$
on the chosen components. The classes are independent by private support and $[U]\ne0$. The $w$ restriction is independent because it has opposite sign under the involution. The conditions are compatible by Chebotarev. At each such component use the local tuple $(\varpi^{j_i},1,1)$ of A, independently for $j_i=0,1,2$. On valuations $E$ is a fixed nonzero multiple of $[\varpi^{j_i}]$ at that component and its negative at the conjugate. In (18) the two invariants add since the invariant scalar identification by $\zeta$ also reverses sign. This is the same change as that of (4) with $U$ replaced by $\alpha_i$ up to a unit. Consequently the changes of these four companion rows and $\mathcal P(0,w)$, if the latter is a test, are independently onto. After the two alternating tests and $(\gamma,0)$, this is all of $\mathcal D_{\rm c}$. Membership of $(0,w)$ is fixed by the old data because the four split terminal sites have $w=0$ and the branch is unramified at the inert site.

Use the $3^5$ exceptional ray changes of A, each preserving the abelian data over $K$. For **each** input allow the entire finite list of linear comparisons at fixed input, using the same prime theorem and the signed central extension of C07 §4.5 on just the $\alpha_i$. The common-input changes preserve (18) since $\Delta\gamma=0$ and we can set $E=0$; this is precisely the $u=0$ instance of the half-difference calculation there. They also preserve the constant lower row by reverselower:variation. Hence we can kill $\mathcal P$ on its whole space and the four pairings with $c$, and prescribe a nondegenerate alternating block on the $\alpha_i$ plus a nonzero ordinary companion pairing. These are simultaneous choices by the same independent sign and ordinary primitive comparisons as in C07 §4.5. The rank-four and rank-two argument and the two auxiliary CM elliptic factors of C07 §4.6 now give the claimed actual lifts, on the same conic, and the point. In particular no inference from vanishing of the ordinary rank-two branch pairing alone is made.
