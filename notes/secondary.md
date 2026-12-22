# Controlling the secondary Cassels–Tate pairing by three changes of cubic twist

Working proof for independent audit, 21 December 2026. This is a proposed new argument. It depends on the primary construction and [the prime lemma](diagonal-grid.md). It neither proves finiteness of Tate–Shafarevich groups nor addresses general cubic surfaces.

## 1. Statement and starting data

Use [the diagonal notation and primary comparison](diagonal-independent.md). Write $k=\mathbf Q(\sqrt{73})$, $K=k(\zeta_3)$, $\chi$ for the mod-3 cyclotomic character, $\delta$ for complex conjugation over a real place of $k$. Take real cube roots in defining $a_x\in Z^1(k,\mu_3)$, so $a_x(\delta)=0$. Use additive Kummer notation, and identify $\mu_3^{\otimes2}$ with $\mathbf F_3$ by the chosen primitive root. All cochains are continuous, normalized and inhomogeneous. In particular $(df)(g,h)=g f(h)-f(gh)+f(g)$. Products of cochains below are cups unless explicitly described as pointwise.

Let $D_m:y^2=x^3+16m^2$ and $E_m:y^2=x^3-432m^2$ with isogenies $\phi:E_m\to D_m$ of kernel $\mu_3$ and $\psi:D_m\to E_m$ of constant kernel $\mathbf F_3$. The primary pairing $C_m$ is the pairing on the $\phi$-Selmer group $S_m\subset k^\times/k^{\times3}$ from $0\to\mathbf F_3\to D_m[3]\to\mu_3\to0$. The secondary pairing $H_m$ is the usual alternating pairing on $\operatorname{Sel}_3(D_m)$ from $0\to D_m[3]\to D_m[9]\xrightarrow{3}D_m[3]\to0$ and the Weil pairing. It kills the image of $D_m(k)/3$. All pairings take values in $\frac13\mathbf Z/\mathbf Z=\mathbf F_3$.

Assume the following starting data.

* $s$ generates a prime of $k$ split in $K/k$, away from 6. The twists $m_0,m'_0$ have valuation 1 modulo three at $s$, and are unramified outside a finite set $\Sigma$ of old places including $s,2,3,\infty$. Let $P$ consist of classes supported at the finite old places other than $s$.
* For $i=1,2$, writing $m_{01}=m_0,m_{02}=m'_0$, the primary Selmer group is $U_i\oplus\langle m_{0i}\rangle$ with $U_i\subset P$, and the dual Selmer group is zero. Every class of $U_i$ is a cube locally at $s$ by the local condition. Include the old support of all these classes in $\Sigma$.
* Write $V=\operatorname{rad}(C_{m_0}|_{U_1})$ with basis $x_1,x_2,x_3$ and suppose $\operatorname{rad}(C_{m'_0}|_{U_2})=\langle b\rangle$. The proof of the variation assertion works for any fixed finite dimension of $V$.

We vary the twists simultaneously to $(m,m')=(m_0 t,m'_0 t)$ using products of new primes. For every grid entry the primary Selmer spaces, dual vanishing and primary pairings on $U_i$ stay as above. Thus $V$ lifts uniquely in cohomology to $\operatorname{Sel}_3(D_m)$ under the projection to $S_m$ by the radical theorem and the zero dual Selmer group. Denote its lift by $\widehat V_m$.

**Claim.** There exists such a product $t$ realizing any prescribed alternating form on $V$ as $H_m|_{\widehat V_m}$, using the indicated identification. In particular choose the form with $H_m(x_1,x_2)=H_m(x_1,x_3)=0$ and $H_m(x_2,x_3)=1$ on lifts. Then $x_1$ and $b$ are soluble on the two sides, conditional on finiteness of the 3-primary Tate–Shafarevich groups of those $D$ curves.

Indeed the full 3-Selmer dimensions are 4 and 2. The rational 3-torsion dimension is 1, as $k$ is real. The usual dimension formula and even dimension of $\Sha[3]$ under the finiteness hypothesis imply that the rational point image has dimension at least 2 on both sides. Thus the second side consists of rational point classes. On the first side $H_m$ has rank at least 2 by prescription. Its radical is exactly the rational point image of dimension 2. The class $m$ has a rational lift and is in the radical, since $m$ is soluble, and $m$ together with $V$ accounts for the entire 3-Selmer group by the primary radical assertion. Hence the lift of $x_1$ is in the full radical. Projection of rational point classes gives the desired soluble torsors. The proof does not require that the secondary pairing detect all nonsoluble classes in general.

## 2. Uniform coordinates and the prime grid

Put $\mathcal O=\mathbf Z_3[\zeta_3]$, $\pi=\zeta_3-1$, so $\pi^2=-3\zeta_3$. Over $K$ the Tate module of $D_1$ is free of rank one over $\mathcal O$ by complex multiplication, or by torsion-freeness and rank over the discrete valuation ring. Write $D_m[9]$ as $\mathcal O/(\pi^4)$ and $D_m[3]$ as $\mathcal O/(\pi^2)$ via compatible coordinates. The quotient is reduction and the kernel inclusion is multiplication by 3. Under the isomorphism $D_m\to D_1$ using $\sqrt[3]{m^2}$ the action of $G_K$ is by
$$
\rho_m(g)=\rho_1(g)\zeta_3^{c a_m(g)},\qquad c=2\in\mathbf F_3^\times .
$$
See [Koymans–Smith (4.1)–(4.4)](https://arxiv.org/pdf/2405.09311#page=28). In particular $\rho_1\equiv1\bmod\pi^2$ since the 3-torsion of $D_1$ is defined over $K$ (the abscissae are $0,-4,-4\zeta_3,-4\zeta_3^2$). The coordinate modulo $\pi$ on $D_m[3]$ may be chosen to coincide with the fixed Kummer quotient. Choose its splitting to be anti-invariant under $\delta$ by averaging in characteristic 3, and extend the resulting generator to the Tate module. The coefficient of $\pi$ on the kernel is then $\delta$-invariant. The Weil pairing on $D_m[3]$ is a fixed unit times the determinant of the two coordinates, equivalently a fixed unit times the coefficient of $\pi$ in $z\overline{w}\bmod\pi^2$, since $\overline{\pi}\equiv-\pi\bmod\pi^2$. These normalizations are independent of $m$ because the displayed isomorphisms preserve Weil pairings. Only comparisons over $K$ use the full Tate module coordinates.

Write the base lift of $x\in\{x_1,x_2,x_3\}$ as $a_x+\pi\gamma_x$, choosing the lower cocycle $a_x$ exactly by a coboundary. On $G_k$ the differential is $d\gamma_x=-c\,a_{m_0}\cup a_x$, with target $\mathbf F_3$. In particular $\gamma_x(\delta)=0$. The lift can be taken unramified away from $\Sigma$ because the module and local Selmer classes are unramified there. In what follows use $x$ also for $a_x$ in cochain formulas.

Choose a finite auxiliary set $T$ of inert primes outside $\Sigma$ such that classes supported on $\Sigma\cup T$ map onto the full product of the old local cube-class spaces. The inert generator argument of [the primary construction](diagonal-independent.md) supplies this. Namely, use the class number one of $k$ for all valuations, and prescribe local unit classes by narrow ray conditions, choosing signs independently above 3 and positivity at infinity to achieve norm $-1\bmod 3$. At $T$ the classes $x$ are automatically cubes. Include a finite set of places detecting the unit group modulo cubes among the marked places of the prime lemma, enlarging $\Sigma$ before choosing $T$ if necessary. Extra good places in $\Sigma$ impose the usual unramified condition and do not enlarge the old Selmer spaces.

Use [the single-prime lemma](diagonal-grid.md) with old places $\Sigma\cup T$ and an increasing list of previously selected primes. For each new generator $t_i$ of a split prime $q_i$ it gives the following.

1. $t_i$ is a cube at the marked places. The old classes $P$ are cubes at $q_i$, while $s$ is a noncube there. All the new generators are cubes at each other's primes.
2. For each $x$ there is a cochain $p_{i,x}=c\ell_{t_i,x}$ on $G_k$ with $d p_{i,x}=-c\,a_{t_i}\cup x$. Its restriction over $K$ is unramified outside the marked places and $q_i$, and zero at both places over every selected prime, including its own. At the original marked places its restriction is a multiple of $x$.
3. We may require $\gamma_x$ zero on both decomposition groups over each $q_i$. Also require all primary cochains $g_{uv}$ for basis pairs in either $U_i$, with $dg_{uv}=a_u\cup a_v$, to vanish there. Indeed the prescribed Frobenius $\sigma=[\delta,\tau_s]$ for tame inertia $\tau_s$ as in the lemma kills these cochains. For $\gamma_x$ use $x(\tau_s)=x(\delta)=a_{m_0}(\delta)=0$ and the trivial action of $\delta$ on the upper coordinate. For $g_{uv}$ both $u,v$ are cubes at $s$ and their cochains can be chosen unramified there. These conditions use only quotients of nilpotency class at most two over $K$. They persist under products of commutators of two commutators of $G_K$. The prime lemma permits these perturbations.

For any product of distinct selected generators the claimed Selmer assertions follow directly. After subtracting a multiple of the new twist to kill the $s$-valuation, a Selmer vector is supported on $P$ and the selected primes in the product. At each such prime its other factors are cubes, whereas the twist divided by that generator is a noncube unit, forcing the generator's exponent to vanish by the local line condition. Thus the remaining vector is in $U_i$, and conversely all $U_i$ occur. The dual group stays zero by the Greenberg–Wiles ratio since the new primes are split and no old conditions change. The primary pairings on $U_i$ stay fixed by comparison (B) in the primary construction and condition 3.

Fix once and for all embeddings for each place of $K$ used in local computations, with conjugate choices related by $\delta$ above split places. Color each selected prime by the restrictions of the finitely many $p_{i,x}$ over $\Sigma\cup T$. There is a fixed finite bound $B$ on the number of colors, independent of how many primes have been chosen, since each restriction is a multiple of $x$. Use three disjoint axes, each with a pool of primes of a single color within that axis, and two distinct fixed padding primes of that same color. A choice on an axis means its variable prime times the two padding primes. Write $t$ for the product of the three such choices, totaling nine distinct prime generators.

The cochain
$$
x+\pi\left(\gamma_x+\sum_{q_i\mid t}p_{i,x}\right)
$$
is then a 3-Selmer lift. The differential is correct. At old places over $K$ the cochains agree literally with the old lift since three times a color is zero. The local identifications of curves use the chosen cube roots and are defined over those completions since the product is a local cube. At all selected primes the entire cochain is zero over $K$, even if a prime is not in the product. At all other places outside $\Sigma\cup T$ the cochain is unramified at good reduction primes away from 3. Local membership descends by restriction and corestriction of index prime to 3. This proves the lift assertion with literal equalities where they are needed below.


## 3. Two-axis primitives before choosing the third axis

Use the first two monochromatic pools with reference primes $q_{10},q_{20}$ and $n$ other choices per axis. Choose these two pools first, possible by pigeonholing arbitrarily many prime-lemma choices. For each ordered pair $i,j$ of nonreference choices put
$$
A=c\,a_{t_{1i}/t_{10}},\qquad B'=c\,a_{t_{2j}/t_{20}}.
$$
Below use the letter $B$ for $B'$ in cochain formulas only. Put $p=p_{1i,x}-p_{10,x}$ and $q=p_{2j,x}-p_{20,x}$ for the corresponding changes of lift, and $p',q'$ for the changes for $y$. Thus $dp=-A\cup x,\ dq=-B\cup x$ and similarly for $y$. The cochains $p,q,p',q'$ vanish over $K$ at all marked and selected places, and $A,B$ vanish at the marked places.

Put $R_{12}=\mathbf F_3[z,w]/(z^2,w^2)$ with $\bar z=-z,\bar w=-w$. For $g\in G_k$ the underlying ring action $g_0$ sends $z,w$ to $\chi(g)z,\chi(g)w$. Define the module action
$$
g\cdot u=\chi(g)\Psi_{12}(g)\, g_0(u),\qquad
\Psi_{12}(g)=(1+zA(g))(1+wB(g)).
$$
It is an action since each Kummer cocycle has character $\chi$. The conjugate module has the factor $\overline\Psi_{12}=\Psi_{12}^{-1}$, so multiplication of a module element and a conjugate-module element is equivariant into $R_{12}$ with underlying action $g_0$. The notation $P\cup\bar Q$ includes the action on the second cochain in the cup; it does not mean an untranslated pointwise product.

Complete
$$
P=x+zp+wq+zwP_{12},\qquad Q=y+zp'+wq'+zwQ_{12}
$$
to cocycles for this module, on $G_k$. The coefficient of $zw$ has character $\chi$. Its obstruction for $P$ over $K$ is
$$
(AB)\cup x+A\cup q+B\cup p,
$$
where $AB$ is pointwise multiplication. It is a 2-cocycle since the lower coefficients already satisfy the cocycle identity. It vanishes at the marked places and the first two pools, and is unramified elsewhere over $K$. Thus it is locally trivial, and hence globally trivial by the Brauer reciprocity sequence over $K$ and restriction-corestriction. The same holds for $Q$.

Choose $P_{12},Q_{12}$ unramified outside $\Sigma\cup T$ and the first two pools and zero on the chosen old decomposition groups over $K$ at $\Sigma$. To justify these normalizations, first subtract ordinary Kummer cocycles of $k$ to remove inertia at all extraneous primes. Away from 3 the inertia component of the top coefficient is a homomorphism to $\mu_3$ when the lower coefficients are unramified. The other factors in its differential are zero on arguments involving such inertia. A uniformizer character detects this one-dimensional tame component, and class number one permits independent corrections without other new valuations. At $\Sigma$, $A,B$ are zero over $K$, so the top coefficients are ordinary local Kummer cocycles there. Their restrictions descend from local cohomology over $k$ as follows. Globally the formal representation is defined over $k$. Locally the characters $A,B$ are coboundaries over $k_v$ and the restrictions of $p,q$ over $K$ vanish. At split places one can prescribe either embedding independently at the level of $k_v$, as explained next.

**Choice of representatives at the marked places.** The preceding descent statement needs care if a chosen cube root of $t_{1i}/t_{10}$ is not fixed by $G_{k_v}$. At a split place it is fixed, and at an inert or ramified place it may change by a power of $\zeta_3$. To ensure literal descent, refine the finite color in §2 by recording at each chosen old embedding the restrictions of $a_{t_i}$ to $G_{k_v}$ as well, and the restrictions of all $p_{i,x}$ to $G_{k_v}$. There are finitely many possibilities: $a_{t_i}$ is a local coboundary, and for fixed $a_{t_i}$ the difference of two such $p_{i,x}$ is a continuous local character to $\mathbf F_3$, a finite group of choices by local class field theory. Use at split places a fixed decomposition group of $k_v$ above one completion and its $\delta$-conjugate for the other. At nonsplit places use the local group containing the chosen subgroup over $K$. With this refinement the differences $A,B,p,q$ vanish literally on the chosen $G_{k_v}$ at $\Sigma\cup T$, so the needed prescribed values for $P_{12}$ are local Kummer cocycles over $k_v$ there. At a split conjugate place the restrictions of $P_{12}$ over $K$ transform by sign: the action of $A,B$ is trivial there, and the cocycle conjugation formula has no extra term because the whole local group acts trivially on $R_{12}$ there, while $A(\delta)=B(\delta)=0$. This makes both conjugate restrictions zero after killing the first. Use the surjectivity furnished by $T$ to subtract global Kummer cocycles supported on $\Sigma\cup T$ to kill these restrictions at $\Sigma$. No vanishing of $P_{12},Q_{12}$ is needed at $T$.

Form the 2-cocycle with trivial coefficients on $G_k$
$$
G=[P\cup\bar Q]_{zw},
$$
where brackets extract the indicated monomial. At the old places of $\Sigma$ over $K$ this is zero by the chosen top normalizations. At $T$ and at the first two pools both cocycles have only top coefficients locally, so their product is zero. It is unramified everywhere else over $K$. Hence there is a cochain $g:G_k\to\mathbf F_3$ with $dg=G$ by the same reciprocity and restriction argument. We may take $g$ unramified over $K$ outside $\Sigma\cup T$ and the first two pools. Indeed remove unwanted inertia by an ordinary character over $K$ using $\operatorname{Cl}(K)[3]=0$, as in [the primary construction](diagonal-independent.md). At these extra primes $P,Q$ vanish on inertia and inertia acts trivially, so $G$ is zero on pairs involving inertia, and $g(\delta h\delta^{-1})=g(h)$ for such inertia elements $h$. In the last assertion use the cochain equation and $G(\delta h,\delta^{-1})=G(\delta,\delta^{-1})$. Average the correcting character over $\{1,\delta\}$ and extend the invariant character from $G_K$ to $G_k$ by zero on $\delta$. This gives the specified normalization. It is enough that all cochains factor through a quotient unramified outside the indicated places over $K$; the differential identities give this property once inertia is killed.

Make these choices independently for every pair $(i,j)$ and every ordered basis pair $x=x_\alpha,y=x_\beta$ with $\alpha<\beta$. There are only finitely many. They are fixed before any third-axis prime is chosen.

## 4. Computing the third mixed difference

Now make third-axis choices by the same prime lemma, with a reference prime, a variable prime and two fixed padding primes of one color. How to ensure enough different third-axis choices of one color is addressed in §6. Put $C=c\,a_{t_{3k}/t_{30}}$, and let $r,r'$ denote the corresponding changes in the lifts of $x,y$. Write $\Delta_{123}$ for the alternating sum on the eight vertices of this choice versus the three reference choices, with the all-variable vertex carrying sign $+1$.

Work over $K$. Use the ring $R=\mathbf F_3[z,w,l]/(z^2,w^2,l^2)$ with the same involution on each variable. Use the twisted module with action $\Psi=\Psi_{12}(1+lC)$ and its conjugate, defined just as in §3. Let
$$
X=x+zp+wq+lr,\qquad Y=y+zp'+wq'+lr'.
$$
These are cochains with $d_\Psi X,d_\Psi Y$ of degree at least two. We claim that the global 3-cochain obstruction in the Cassels–Tate formula has mixed difference a fixed nonzero scalar times
$$
\mathcal T=[d_\Psi X\cup\bar Y]_{zwl}. \tag{4.1}
$$

Here are details linking the actual 9-torsion to the formal computation. At each of the eight vertices let $f$ be a cochain lifting the chosen 3-Selmer cocycle of $x$ to $\mathcal O/(\pi^4)$; let $\eta$ be the chosen 3-Selmer cocycle of $y$. The global obstruction is $(d_m f/3)\cup_{e_3}\eta$ with the actual translated second cochain. In terms of the three Boolean indicators $u_1,u_2,u_3$ of the choices, take
$$
f=f_0+\pi(u_1\widetilde p+u_2\widetilde q+u_3\widetilde r),
$$
using any integer lifts of the differences taking zero to zero. The base $f_0$ is the same for every vertex and lifts the reference 3-cocycle. An identical affine formula modulo $\pi^2$ holds for $\eta$. This choice avoids arithmetic carries from lifting sums separately at each vertex. The action on $f$ has the form
$$
\rho_{\mathrm{ref}}(h)\prod_{i=1}^3(1+u_i(\zeta_3^{A_i(h)}-1)),\quad
(A_1,A_2,A_3)=(A,B,C).
$$
Every factor involving an indicator brings one $\pi$, with leading residue $A_i(h)$ after division by $\pi$. The action on the translated second cochain uses the same formula evaluated on the product of the first two group arguments. On conjugating, each leading $\pi$ changes sign. The reference action is 1 modulo $\pi$.

Each Boolean coefficient of $d_m f$ is divisible by 3 because all eight reductions are cocycles. The terms of degrees 2 and 3 in the indicators, modulo the next power of $\pi$ respectively, are the corresponding homogeneous terms of $d_\Psi X$ multiplied by $\pi^2$ and $\pi^3$. For example the $u_1u_2$ leading term is $(AB)\cup x+A\cup q+B\cup p$. The translated $\eta$ modulo $\pi^2$ has degree at most one in the indicators. Consequently only the degree-three coefficient paired with its constant term and the degree-two coefficients paired with its degree-one terms can contribute to the mixed difference. Repetition of an indicator here would cost at least four powers of $\pi$ before division and so contributes zero. The coefficient extracted by the Weil pairing after division by $3=-\pi^2/\zeta_3$ is the coefficient of $\pi$, up to one common unit, so only the leading terms just described survive. These observations prove (4.1), including the translation on the second factor. No identification of the entire ring $\mathcal O/(\pi^4)$ with a characteristic-three algebra is made.

An exact cochain identity now evaluates (4.1). Put $U=zwP_{12}$ and $V'=zwQ_{12}$. Replacing $X,Y$ by $X+U=P+lr,\ Y+V'=Q+lr'$ changes (4.1) by
$$
d[U\cup\bar Y]_{zwl}.
$$
Indeed the products containing $d_\Psi X$ with $V'$, $d_\Psi U$ with $V'$, or $U$ with $d_{\bar\Psi}\bar Y$ have degree at least four. On the other hand
$$
d_\Psi(P+lr)=l\big(d_{\Psi_{12}}r+C\cup P\big).
$$
Here the cup $C\cup P$ translates $P$ by $\Psi_{12}$, as follows immediately by applying the differential. Thus the modified expression is
$$
d[r\cup\bar Q]_{zw}+C\cup G
$$
using the cocycle identity for $Q$ and associativity of the cup. It follows that
$$
\mathcal T=C\cup G+dW,\qquad
W=[r\cup\bar Q]_{zw}-[U\cup\bar Y]_{zwl}. \tag{4.2}
$$
The first cup in $W$ uses the two-axis module, the second uses the three-axis module. Since $dg=G$, a primitive for $\mathcal T$ is $-C\cup g+W$.


## 5. The local terms and the fourth commutators

For clarity, use [Morgan–Smith, Definition 3.2 and Proposition 3.3](https://arxiv.org/pdf/2103.08530#page=11) on each vertex. A local summand for the restricted secondary pairing is the invariant of
$$
\big((f-\Phi_v)/3\big)\cup_{e_3}\eta-\epsilon_v,\qquad
d\epsilon=(d_m f/3)\cup_{e_3}\eta.
$$
Here $\Phi_v$ is a local Kummer lift whose reduction is the specified 3-cocycle. One can adjust a lift by a coboundary to have equality of cocycles. The sum over $K$ is twice the pairing over $k$ by [Morgan–Smith, Corollary 4.9(3)](https://arxiv.org/pdf/2206.13403#page=14), using point norms for corestriction of local Kummer images. In the mixed sum one may replace the mixed $\epsilon$ by the common unit times $-C\cup g+W$. The difference is a global 2-cocycle with values in $\bar K^\times$, and global reciprocity kills its summed invariants.

At $\Sigma\cup T$ the actual local modules are identified by the chosen cube roots, and the local Selmer cocycles and their lifts $f$ coincide literally. Use a common $\Phi_v$ there so the alternating local lift terms sum to zero. At every chosen prime $\eta$ vanishes for all vertices. At every other place choose unramified local lifts, possible by good reduction away from 3, with unramified adjustments to match the representative. There the full mixed cochain with the new primitive factors through the unramified quotient and its invariant is zero.

The correction $W$ vanishes at $\Sigma\cup T$ since $r=0$ and the $l$-part of the translated $\bar Y$ is zero. It also vanishes at every chosen prime since $r$ and $Y$ vanish there. The character $C$ is zero at $\Sigma\cup T$ and all the chosen primes except the two exchanged on axis three. At each of those last two, $P$ and $Q$ locally have only top coefficients and $A,B$ are zero, so $G$ is zero and $g$ is an unramified character. The two conjugate places of $K$ above each such prime give equal invariants. In detail $P(\delta)$ and $Q(\delta)$ have only top coefficients by the real cube roots and the order-two relation, giving $p(\delta)=q(\delta)=0$ and likewise for $y$. For $h$ in the relevant decomposition group over $K$, $P(h),Q(h)$ also have only top terms. Thus $G(\delta,h)=G(\delta h,\delta^{-1})=G(\delta,\delta^{-1})=0$ and $g(\delta h\delta^{-1})=g(h)$. The character $C$ has the natural $\mu_3$ transformation, so naturality of the local invariant gives the equality.

Evaluation of the cup with a uniformizer detects the unramified Frobenius value, with the same nonzero scalar at all these primes. Altogether, for each coordinate $(x,y)$,
$$
\Delta_{123} H_m(x,y)
 =\lambda\left(g_{ij,xy}(\operatorname{Frob}_{q_{3k}})
              -g_{ij,xy}(\operatorname{Frob}_{q_{30}})\right), \tag{5.1}
$$
where $\lambda\in\mathbf F_3^\times$ is independent of all choices. Frobenius is evaluated at a chosen place over the indicated split prime. Both primes on the right are outside the ramification support chosen in §3. In deriving (5.1) the factors of two from restriction and splitting cancel. It suffices even if the scalar is known only up to sign, as long as the identifications are fixed.

For each new third-axis prime we now prescribe simultaneously the $g_{ij,x_\alpha x_\beta}$ values at Frobenius for all $1\le i,j\le n$ and $\alpha<\beta$. These prescriptions are unconstrained.

To prove this fix one coordinate $(i,j,\alpha,\beta)$. Work on $G_K$. Choose four elements $u,v,u',v'$ as Kummer basis directions for
$$
A_i,\quad x_\alpha,\quad B_j,\quad x_\beta
$$
respectively, meaning each is one on the indicated character and zero on the other members in the full family $\{A_i\}_i,\{B_j\}_j,\{x_\gamma\}_\gamma$. Such elements exist by independent new valuations, basis independence, and prime-to-three restriction. Put $h=[u,v]$ and $h'=[u',v']$, with $[u,v]=uvu^{-1}v^{-1}$. All the foregoing Kummer characters are zero on $h,h'$, so the action on $P,Q$ there is trivial. On commutators $p_{i,x}$ in the notation of §3 (the difference, not the individual prime cochain) evaluates as the determinant of the values of $A_i,x$ by $dp=-A_i\cup x$. The same holds for the second-axis $q$ using $B_j$. Consequently, among all first- and second-axis difference cochains on all the basis vectors, only $p_{i,x_\alpha}$ is nonzero on $h$, with value one, and only $q_{j,x_\beta}$ is nonzero on $h'$, also with value one.

Since the zeroth coefficients of $P,Q$ vanish on both these commutators, their top coefficients do not contribute to $G(h,h')$ or $G(h',h)$. Specifically,
$$
G(h,h')=-p_x(h)q_y(h')-q_x(h)p_y(h').
$$
On the subgroup where the Kummer characters vanish, $P,Q$ are additive, so $G$ there is a bilinear function of their values. Thus $dg=G$ gives
$$
g([h,h'])=-G(h,h')+G(h',h).
$$
This is one on the intended coordinate and zero on all the other coordinates, because the ordered basis pairs have $\alpha<\beta$. Moreover $P,Q$ vanish on $[h,h']$ for every coordinate, so multiplying an arbitrary Frobenius lift by this fourth commutator adds its $g$ values literally, with no cross term. It preserves all the conditions of the prime lemma and §2, including the previously chosen third primes, as their extra cochain conditions use only class-two quotients over $K$.

Start with $\sigma=[\delta,\tau_s]$ in the prime lemma and multiply by the appropriate product of such fourth commutators. Use Chebotarev in the finite Galois compositum through which all the finite data factor, choosing a place giving the actual requested Frobenius element. Each continuous finite cochain factors as a function through some finite quotient by compactness. Exclude finitely many bad primes and repeat as needed. At each new prime $x,y,A,B,p,q,p',q'$ vanish on its local group over $K$ by §2, as required for (5.1). This proves the claimed simultaneous control without positing independent splitting of unrelated fields.

## 6. Avoiding the unknown lower-order terms

Let $\mathcal A$ be the additive group of alternating forms on $V$, of order $Q=27$ for dimension three. Let $B_0$ be the uniform bound on colors in §§2–3. Choose $n$ large enough that
$$
Q^{n^2}/B_0-3> Q^{2n}(Q-1)^{n^2}.
$$
A solution exists because $\log(Q/(Q-1))>0$. Choose the first two pools with this many nonreference choices on each axis and the required reference and padding choices as in §3.

By §5, choose one third-axis prime for each possible $n$ by $n$ array of elements of $\mathcal A$ given by the $g$ values, maintaining all the prime-lemma conditions sequentially. There is a single color containing at least $Q^{n^2}/B_0$ of these primes. Reserve any two of that color as padding and one as the reference. There remain at least $Q^{n^2}/B_0-3$ distinct arrays.

Write $H(i,j,k)$ for the actual alternating form on the three choices. Formula (5.1) implies, on $1\le i,j\le n$, that
$$
H(i,j,k)=\lambda M_k(i,j)+D(i,j)+R_k(i)+S_k(j).
$$
Here $M_k$ is the prescribed array, $D$ is common to all $k$, and $R_k,S_k$ are arbitrary functions. Indeed expand the eight terms in the mixed difference and put the terms supported on reference-axis-three vertices and the reference $g$ array in $D$. The remaining terms involve a reference on the first or second axis and have the indicated row or column form. This bookkeeping allows any changes whatsoever to the lower-order terms caused by the chosen primes.

If some desired element of $\mathcal A$ never occurred, then, for each choice of the two functions $R_k,S_k$, there would be at most $(Q-1)^{n^2}$ possible arrays $M_k$, since at each entry one value would be forbidden. There are at most $Q^{2n}$ choices of the two functions, contradicting the displayed inequality. This proves the prescription claim.

## 7. Scope of the result

The argument uses a base primary configuration as an explicit hypothesis. In particular it requires the specified three-dimensional primary radical in $U_1$ and one-dimensional radical in $U_2$, or the analogous finite odd-dimensional first radical for a larger alternating-form prescription. For the latter case use a maximal-rank alternating form with one-dimensional radical spanned by the desired $x_1$. Finiteness of the relevant 3-primary Tate–Shafarevich groups is used only at the extraction of points. Establishing the starting configuration in every required diagonal case is a separate obligation. The finite prime grid is an existence argument, with no feasible computational size claimed.

**Choice of lifts for §5.** Choose $f_0$ by composing its reference 3-cocycle with one fixed set-theoretic section sending zero to zero. Choose the integer lifts of the differences in §4 by the same zero-preserving convention. Thus these cochains factor through unramified quotients at every prime outside the indicated union. The local representatives $\Phi_v$ there can be selected unramified since the local Kummer images are the unramified subgroups.
