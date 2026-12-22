# C17. Completing the reducible H cases of the norm–trace pencil

**Update.** See [current.md](current.md) and the later [TeX supplement](reducible.tex) for the four-polynomial criterion, the number-field extension, and the unconditional examples.

This continues the conditional arithmetic arguments in [C21/result.md](../C21/result.md), [exceptional.md](../C21/exceptional.md), [commutator.md](../C21/commutator.md), [plane.md](../C21/plane.md) and [C30/phi.md](../C30/phi.md). The ingredients from those notes used below are identified explicitly. In particular neither the high-N hypotheses nor the geometric Picard identification in this directory are needed.

## 1. Statement and inputs

Consider over $\mathbf Q$
$$
 X:\quad N_D(u)+H(z,\ell)=0,\qquad
 \ell=-\operatorname{Tr}_D(u)/3,\qquad
 H(S,T)=pS^3+ST^2+rT^3,\quad p\ne0 .
$$
Use $H(s)=H(s,1),\ G=H-1,\ J=H+\Delta_H/(27p^2)$, where $\Delta_H=\operatorname{disc}H$. Suppose H and G separable and **H reducible**. D can be taken to be a cubic field, G and J irreducible, by [result.md](result.md) §4. That reduction when J is reducible uses local solubility and the prime-to-three descent theorem there.

The following gives a conditional finite test for $X(\mathbf Q)\ne\varnothing$. The arithmetic assumptions are

* (E) finiteness of the three-primary Tate–Shafarevich group for every elliptic curve over $\mathbf Q$,
* ordinary Schinzel for the finite lists of irreducible univariate integral polynomials used below. It is sufficient to allow up to six polynomials, each of degree at most nine, with total degree at most eighteen, positive leading coefficients and no fixed prime divisor of the product.

There is no need for a nonabelian version of Schinzel or a finiteness assumption over varying number fields in the argument here. This claim is contingent also on the underlying elliptic descent and Cassels–Tate proofs cited from C21, including its root-difference formula. I spell out the modifications needed for reducible H.

Write $\delta,h,g,j$ for the signs of D,H,G,J and $\chi$ for the cyclotomic sign, with $j=\chi h g$. Equality of two cubic fields or triples in the discussion of collisions means isomorphism, equivalently equality of splitting fields for irreducible cubics. Use the orientation
$$
 a=H(s),\quad A=E_a^\delta,\quad B=E_{1-a}^{\chi\delta},\qquad
 \phi:A\to B,\quad \nu:B\to A,\qquad
 V=\mathbf F_3(\delta),\quad V^*=\mathbf F_3(\chi\delta).
$$
Here $E_a$ is $z_0z_1z_2=a(\sum z_i/3)^3$ with origin the zeroth coordinate flex. The primary and dual Selmer spaces $U,U^*$ use $V,V^*$ respectively. The fixed rotation class w of D lies in $H^1(\mathbf Q,V)$, and its primary Kummer condition is solubility of the corresponding fibre of X. We use the local table (2) of C21/result.md at good places away from a fixed old set. At a prime of H the primary condition is zero and the dual full. At G the reverse holds. At any other good prime including a primitive pole of s both conditions are unramified. Relative to unramified conditions the H change does nothing if $\delta(q)=-1$, and otherwise drops the primary-minus-dual dimension by one. The G change does nothing if $(\chi\delta)(q)=-1$, and otherwise increases that difference by one. Here and throughout, a prime of H or G refers to a zero at primitive binary coordinates outside the fixed exceptions. All uses of a terminal change have valuation one.

## 2. The basic old tests

Use an old set S as in C21, containing infinity, 2,3, all small primes through at least 50, the fixed bad primes of the cubics, isogenies, root fields and coefficient data, all ramified places of D, and any further fixed exceptions required in the indicated branch below. Include one finite place where w is nonzero, found for instance by Chebotarev. Seek simultaneous local choices $s_v$ with $a\ne0,1$ and w primary Kummer. A rational point on X allows a rational point on a smooth such section by density. Put $M=\mathbf Q(\sqrt h)$ in the case $h\ne1$. For a character x and element C over a field L use $(x,C)_{S,L}$ for the sum over all places of L above S of the local cyclic-algebra invariants. For $V$-valued x this notation is used after restricting to a field killing its sign and fixing a generator. Require also these tests where applicable.

1. If $\delta=1$ and H splits completely with roots $t_0,t_1,t_2$, require
$$
               \left(w,\frac{s-t_1}{s-t_2}\right)_{S,\mathbf Q}=0.      \tag{A}
$$
2. If $\delta=h\ne1$, number the two conjugate roots $t_1,t_2\in M$ and require
$$
               \left(w,\frac{s-t_1}{s-t_2}\right)_{S,M}=0.              \tag{B}
$$

The s in these sums is the chosen local value at each place. These tests are necessary by reciprocity. Indeed for a rational point on a smooth fibre, at each further H-prime w vanishes by the strict condition, and elsewhere these ratios are units at all unspecified primes. Conjugating the generator in (B) negates both the w coefficient and the ratio class, so neither destroys the test.

For $\delta=1$ write the rational irreducible binary factors of H as $H_i$, without the scalar leading coefficient. In homogeneous coordinates let $W_i=(w,H_i(S_v,T_v))_{S,\mathbf Q}$. The sum of the $W_i$ is zero by solubility of the old sections, since $H(s_v)$ is a norm from D and the leading scalar contributes zero in total. A simultaneous *local* rescaling $(S_v,T_v)\mapsto c_v(S_v,T_v)$ changes these sums by $\deg(H_i)(w,c)_{S,\mathbf Q}$. Thus all $W_i$ can be made zero. For degrees $1,2$ one free scalar suffices, while for degrees $1,1,1$ condition (A) makes the three entries equal. The scalar is supplied by local duality at a place where w is nonzero. This rescaling assertion concerns the free parameter line. We give extra checks when it is replaced by a plane.

As in C21/primary.md §1 these are finite local tests. Finite division points and cochains can be expressed over the compositum of local extensions up to an explicit bound from the finite permutation representations. Cyclic-algebra tests use the local norm condition or a finite Hilbert-symbol computation. Existence over all permitted local parameters reduces to a finite disjunction of first-order tests over the completions. No compactness assertion for the complement of the singular parameters is needed. The same applies to the further finite tests in §6, which use only a fixed plane and a finite Galois descent on its fibres.

## 3. Ordinary cuts, detectors and terminal primes

Perform the cuts from C21/result.md to reach
$$
              U=\langle w\rangle,\qquad
              U^*=0\ \text{or}\ \langle b_G\rangle.                   \tag{C}
$$
Here $b_G$ is the G rotation class, and its occurrence requires $g=\chi\delta$ and survival of the old dual conditions. Indeed the H rotation is zero and H splits over the sign fields. Thus every primary class outside the w line can be read at a prime splitting D and H over the sign fields. On the opposite side the only uncut class is the indicated rotation of G. The cuts are at fresh places with the evaluation tests (A),(B) unchanged. For instance at a new H-test w is zero, and at a G-test the ratio is a unit. The signs and Weierstrass models may be tested over a common multiquadratic field F containing all discriminants and $\zeta_3$; restriction on first cohomology is injective and the restricted characters have their indicated signs.

If $b_G$ remains in (C) and $J\ne D$, the extra dual detector of C21/exceptional.md applies. In detail choose a fresh prime splitting the sign fields and D with J reading nonzero. Such a prime exists by the independence of the J and D rotations over F. Proportionality there would give identical signs and proportional affine classes by restriction through degree prime to three. All H-roots are available there. The H change at this prime keeps U and adds a dual class y ramified at the prime. At either of two distinct H-root choices the abstract groups are the same, by the local table. The lifting test for $b_G$ against y in [C21/exceptional.md](../C21/exceptional.md) changes by a nonzero scalar under this switch. This uses its formula (5) and the Cardano evaluation immediately following, which require **only separability of H and access to the two roots**, together with the fixed norm from G obtained from the old $b_G$ conditions. At all later H-primes y is unramified and at G-primes it is zero. We will keep y in the final group. The outputs can be chosen separately for the two local alternatives, and it suffices that the test is nonzero for one. In that specialization the dual Sha kernel has dimension two. If no detector was needed it will have dimension zero, except that the alternative of §6 gives a known Kummer line instead.

We use the following elementary version of the auxiliary character construction. To add a private primary class x at a G-prime $\ell$, take $\ell$ splitting the sign fields, G and all the *opposite relaxed classes* of the current old set, meaning $V^*$-classes unramified away from the set with no restriction there. Poitou–Tate gives a V-class ramified there, zero at the old places, and unramified elsewhere, by prescribing nonzero ramification and zero old localizations. The obstruction is precisely pairing against those relaxed classes. Since the current opposite space is among them, the G change adds just this x. The dual construction interchanges the roles. Additional splitting requirements on a finite set of already chosen abelian readings over F may always be imposed. These are auxiliary characters, not new twists of the underlying surface.

A useful version has one prescribed ratio reading. Take two distinct H-roots $t_i,t_j$ in F. If $J\ne G$, one can make
$$
       \frac{r_0-t_i}{r_0-t_j}\quad\text{a noncube at }\ell             \tag{D}
$$
for a selected root $r_0$ of G while satisfying the preceding splitting requirements. Over $F_G$ the differences of the Kummer characters of these ratios at two G-roots are the J character up to sign. This is exactly the cross-ratio identity of C21/exceptional.md over the field where all the G-roots split, so no correction for their permutation is present. The difference is nonzero by $J\ne G$. Conjugate an element of $G_{F_G}$ with this nonzero difference by an element over F moving $r_0$ to the other root. Their commutator fixes $F_G$, gives a nonzero reading in (D), and is killed by every additive character over F. Choose the prime by Chebotarev on the finite quotient containing the indicated fields. Either nonzero value, as well as zero, can be obtained by taking powers. This also permits varying the ratio while keeping given abelian readings unchanged, by multiplying an existing element fixing $F_G$ by the commutator.

For all the simultaneous specializations we use the line and content argument of [C21/normic.md](../C21/normic.md) §4. To recall the necessary features, take $(S,T)=v_0+Nv_1$ on the free binary parameter line or $v=v_0+Nv_1$ on one of the planes below. All irreducible rational homogeneous factors under consideration are distinct and of total degree at most eighteen. Include bad coordinates and reductions among the old places. At each further prime a unit choice for every factor exists by the polynomial degree bound. Choose $v_0$ first by weak approximation and integral congruences. Where the product vanishes modulo a further prime at $N=0$, require it nonzero at $N=1$ by prescribing $v_1$. Integral Hilbert irreducibility on $v_1$ preserves the degrees and irreducibility on the line, since generically after inverting N one can replace $v_1$ by the free coordinates $v_0+Nv_1$. Take $v_1$ sufficiently small at the prescribed finite places to keep every ball fixed. The real local cohomology is zero.

The sign of a terminal prime for a factor of odd degree can be made negative for any given nontrivial quadratic character. If necessary extract one auxiliary prime of that negative sign with a simple root of the factor, avoiding all the other factors, by the odd index of the root stabilizer and Chebotarev. This changes only the required output sign and gives unramified conditions in the uses below. Strip fixed local contents and real signs and apply the stated ordinary Schinzel assumption. We obtain exactly one further large distinct prime of order one per factor. For a factor split over a quadratic sign field into two conjugate geometrically integral factors, a degree-one prime of its univariate specialization away from the resultant must split the quadratic field. Indeed otherwise it would simultaneously divide both conjugate factors. The same observation holds for the larger orbits used below. All old local choices refer to a single final value of the parameter.


## 4. The free binary parameter

This section handles everything except the following two configurations.

* $h=\delta=\chi,\ J=G$.
* H splits completely, $J=D$, and $b_G$ survives in (C). Here $g=\chi\delta$ automatically.

Indeed in the case where the dual detector is called for, $J=D$ implies $h=1$ by $j=\chi h g=h\delta$. In the use of (D) with $\delta=h\ne1$, the exception $J=G$ forces $h=\chi$.

**If $\delta\ne1$**, choose negative $\delta$-sign for every odd-degree H output and, when there is a quadratic factor with $h\ne\delta$, also for that factor. For the last assertion one needs the negative auxiliary prime in §3. The root field of the specialized quadratic is exactly M, since the binary line is an invertible rational linear substitution in the argument of H. Its root stabilizer therefore contains a negative element for $\delta\ne h$. If all H outputs have been covered, there is no extra primary cut.

Otherwise $\delta=h\ne1$ and the quadratic terminal cannot be neutralized. Add a private primary class x at a G-prime $\ell$ as in (D) with $i,j=1,2$. Choose s close to $r_0$ at $\ell$. Let $C=(s-t_1)/(s-t_2)$. At the two places of M over $\ell$, x is ramified and C is a noncube unit. The two nonzero pairings are equal since conjugation negates x and inverts C. The old pairings with w still sum to zero by (B). All later unspecified primes except the quadratic H terminal give zero for both w and x, because C is a unit there, and the characters unramified. In particular any auxiliary H-root used for a negative sign is on the linear factor, and C is also a unit there. Reciprocity over M therefore forces w zero and x nonzero at the quadratic terminal. In detail C has valuation one at one split place and minus one at the other, so the sum is a nonzero multiple of the unramified reading. The terminal change removes precisely x, with no dual growth.

**If $\delta=1$**, use the homogeneous old choices with all $W_i=0$ from §2. There are $c=2$ or 3 rational H factors. All c terminal H-primes split D by reciprocity applied separately to $H_i(S,T)$ and w. Here the old set includes the controlled cuts and detector. At any added H-prime w is zero and at a G-prime the H factors are units in the prescribed primitive coordinates. Thus the old conditions persist and each unknown terminal contribution is the sole remaining one for that factor. At any other prime where the homogeneous pair is primitive and all H factors are units, there is no contribution.

Insert $c-1$ private primary characters at G-primes. We describe their rows on the c prospective H terminals. Each x is zero at the previous old places, and unramified away from its own prime. At other new G-primes the H factors are units. Thus its row is, up to a common nonzero scalar, the negative of the pairings against the residues of $H_i(S,T)$ at its own prime, by global reciprocity. All rows sum to zero since $H(s)=1$ there modulo the prime and the total degree is three (the leading scalar contributes zero by reciprocity against x). For the first character, require the relevant root values to be cubes before a local rescaling. This is possible by choosing a prime split also in the finitely many radical fields of the nonzero $H_i(r,1)$ at a G-root r. Equivalently in the two-factor case simply vary the scale to get a nonzero row. Varying the scale by a noncube gives the nonzero row $(\deg H_i)_i$, up to scalar. For three factors, take the second prime as in (D). This use is valid since $h=1$ implies $j=\chi g\ne g$. The two relevant entries differ and the row is independent of $(1,1,1)$. The local scalings are free in binary coordinates and survive all line congruences. The rows therefore have rank $c-1$.

The c H changes remove the $c-1$ auxiliary classes while retaining w, so the dual grows by exactly one. The torsion boundary $[a]$ is that additional class by its new valuation. If a dual detector distinguished two H-root choices, the prime carrying it was fixed before the private characters. Those characters are zero there, and w is zero there, so the independence and retention assertions work for both choices.

**The G terminal and conclusion.** The single G terminal can be given sign $\chi\delta=-1$ if that character is nontrivial. Otherwise $\delta=\chi$, and the primary torsion boundary $[1-a]$ of new valuation forces primary growth by one at that terminal without dual loss. One can apply the changes in the order H then G since the terminal primes are distinct. The tested dual pair when present survives throughout, including this last change. The final primary Sha kernel has dimension at most one. The dual Sha kernel has dimension zero or two, the latter by the nonzero alternating test of §3 in one of the two specializations. Under (E) their dimensions have the same parity by the square-order argument of C21/result.md. Thus the primary Sha kernel vanishes, and w is Kummer on one smooth section. This proves sufficiency of the old tests in this range.


## 5. A quadratic H factor with $\delta=h=\chi,\ J=G$

Use the plane construction [C21/plane.md](../C21/plane.md) §1 in the original orientation $A=E_H^\chi,\ B=E_{1-H}$. Its proof requires G and J to have the same irreducible cubic field. The H fibres need only be nodal, and hence the proof applies unchanged to H separable with a rational root. The difference here is in the factors of the homogeneous pullback and the extra **scalar** class this supplies.

Let $K=\mathbf Q(\zeta)$, and use the two conjugate H-roots $t_1,t_2$ in K, $t_0$ rational. Write $P_i$ for the sections on B with components proportional to $(-u_i-r_j)(s-r_j)/(3r_j^2+1/p)$ in the notation of C21/plane.md, and $P'_i$ for their companions on A. Let $\beta_0$ denote the affine cocycle in (11) there on B. In this case the image $\nu\beta_0$ is zero because the H rotation is zero. Thus there is a lift $y(s)\in H^1(\mathbf Q(s),\mathbf F_3)$ through $\ker\nu$. Its ambiguity is a rational Kummer class. We need the following more precise description on restriction to K, with one fixed nonzero multiplier:
$$
               y(s)=\pm\left[\frac{s-t_1}{s-t_2}\right]+c,
                         \qquad c\in K^\times/K^{\times3}.                \tag{E}
$$
Indeed over the splitting field of G above K the cocycle $\beta_0$ is zero. The comparison using [C30/phi.md](../C30/phi.md) (2) provides a section W on A over that field, equal up to sign to $P'_1$, such that $\nu Z=dW$ on the Galois group over K for the cocycle Z defining $\beta_0$. This is the telescoping calculation of C21/secondary.md §1 with the other rotation zero. Choose $\widetilde W$ lifting W through $\nu$, and take $Z-d\widetilde W$ as the scalar cocycle over K. Over the cubic splitting extension it restricts up to sign to the isogeny boundary of $P'_1$. Evaluate $z_1/z_2$ at this point on the split coordinate cubic of A. The divisor is three times the difference of the two coordinate flexes, generating the kernel, and the value at the origin is $-1$, a cube. By the explicit formula of [C30/phi.md](../C30/phi.md) the only moving factors of the value are $(s-t_1)/(s-t_2)$. Over K the remaining difference is therefore constant, as one sees by restriction to the geometric function field or by comparing valuations of rational functions. Averaging over $\operatorname{Gal}(K/\mathbf Q)$ preserves this ratio character since the roots and the cube roots of unity are both interchanged. This gives (E) for a rational lift. Equivalently, the possible change by the rational isogeny boundary of A is zero here since the kernel on A has sign $\chi$. Include all bad primes of the constants and the finitely many exceptional parameters of the generic calculation if necessary, choosing sections off the latter. The section and cocycle formulas give the same evaluations on every smooth parameter on this open.

Reduce to (C). At each old place choose an ordinary cyclic class $k_v$ cancelling $\beta_{0,v}$ in $H^1(B)$, for instance $-y(s_v)$. Its local pairing with w is independent of this choice since w is primary Kummer. The sum is zero by (B) and (E), because the constant has total pairing zero by reciprocity over K, and w is the restriction of a global class unramified off the old set. The degree-two restriction here multiplies the rational sum by two. At later cuts one may take $k_v=0$ since $\beta_0$ is locally soluble.

The next steps use §§3–4 of [C21/plane.md](../C21/plane.md). We detail which conditions change. When $g=1$ one may also use $\beta_j=\beta_0+j b_G$, otherwise use just $j=0$. If a choice is already locally soluble at every old place, fix that choice and set $k=0$. Otherwise Poitou–Tate realizes the cancelling $k_v$ by an ordinary cyclic k with one fresh ramification at a prime splitting D and the sign fields. The only required vanishing on the relaxed opposite at that prime is on w, since H contributes no rotation. To see this, prescribe the linear functional of the old local pairings on the relaxed opposite and read it by a Frobenius in the kernel of the D rotation, possible by the elementary abelian character quotient over the sign fields. The prescribed private ramification then cancels it. Use this prime as an H-test. It adds one new dual class. This class is independent of k modulo the G rotation, since a dependence would make some $\beta_j$ locally soluble at all old places, exactly as in C21/plane.md §3. Thus a G-test splitting G and k removes the new dual class. In this branch put $j=0$.

The descended plane of the torsor $\beta_j+k$ splits over $\mathbf Q$ by local solubility, as in C21. The H and G pullbacks have the following factor degrees.
$$
\begin{array}{c|cc}
 &H(S,T)&G(S,T)\\ \hline
 k=0&3,6&3,3,3\\
 k\ne0&3,6&9 .
\end{array}
$$
Here s is the ratio of rational cubic forms S,T on the split plane. The degrees 3 and 6 are the nodal member at $t_0$ and the two conjugate nodal members at $t_1,t_2$, all geometrically integral. No new irreducibility hypothesis is imposed. At extra bad places of the plane take good scalar parameters, which carry local points of this torsor by the unramified condition. The new local conditions prior to selecting the auxiliary primes are still (C).

If a dual $b_G$ remains, $g=1$. Use a dual detector at one H-test prime splitting D and the sign fields with $b_G$ nonzero. In this case $J=G$, and the change between two H-root choices is nonzero by the formula of §3. One may insist that the private dual character be zero at all previous prescribed places. The relaxed opposite restricts to characters of sign $\chi$, so it does not contain the sign-one G reading. Chebotarev and Poitou–Tate apply as in §3. At both H-root choices the dual condition is full. They are legitimate local parameters for the plane, including in the presence of k, since $\beta_j$ is locally soluble there and an unramified k is allowed.

In the $k=0$ branch use two further private dual characters at H-test primes as in C21/plane.md §4. They give two independent rows of readings at the three prospective G output primes and the detector row, if present, may be taken zero there. For clarity on this use when H is reducible, on *each* of the three geometric nodal fibres the orders of the first two G factors at the three flex base points are the counts of the component indices $i,i+1+j,i+2j$, $i=0,1$, as in that note. The two rows are independent modulo three. The two functions on the normalization therefore have independent cube classes over the algebraic closure. The geometrically integral degree-nine cover adjoining their cube roots with any residue twists has bounded genus and has a smooth point off the excluded locus over every sufficiently large chosen residue field by the Weil bound. This prescribes the two residues on the chosen H-root branch, even if G does not split there. The sum of the three entries is zero by pairing with $[1-a]$, as $1-a$ is a local cube at these private H-primes. At a detector site fix the row to be zero for each of the two H-root choices, so the lift test compares those choices without changing any of the other contributions. The local points can be lifted transversely to exact valuation one. In the $k\ne0$ branch there is only one G factor and no two additional rows are used.

Specialize by §3. The H terminal of degree three can be made harmless by negative cyclotomic sign. The degree-six H terminal splits K. It retains w by (B), since up to this last prime all contributions to the ratio pairing vanish or have the fixed old sum. At auxiliary H-tests w is zero, and the harmless H terminal is on the rational factor. Thus the new H change adds just one dual line. It is given by
$$
                               y(s)+j b_G+k
$$
with the middle term omitted when $g\ne1$. Indeed by (E) this class is ramified at the quadratic-factor terminal, independently of all the previously made classes. It is an actual global Kummer since the plane has supplied a rational point of the indicated twisted fibre. The G outputs remove just the two additional private rows in the first branch and none in the second. To verify this directly, the G outputs impose zero on the dual space at one or three primes, while the displayed Kummer class remains, and the nonzero rows already give the necessary lower bound on the drop. The independent torsion line $[1-a]$ of new valuation on the primary side forces the complementary growth by one. Thus the primary Sha kernel has dimension at most one. The dual Sha kernel is zero or two by the dual pairing when present and the displayed Kummer line. The parity argument of §4 again proves the assertion.

This branch uses no test beyond (B). In particular the cancellation by k does not require a pairing with a nonzero H rotation.


## 6. All H-roots rational and $D=J$

The remaining collision is $H$ split, $D=J$, with the dual $b_G$ in (C). Thus $g=\chi\delta$. We cannot require an H-prime both splitting D and reading the J rotation nontrivially. Instead the following plane supplies a genuine dual Kummer. In one of its two branches there is **one further finite old test**.

### 6.1. The plane and the additional test

Use the original A with twist $\delta$. Let $Q$ be its geometric rotation point, and $P_i$ its geometric line sections as in [C30/phi.md](../C30/phi.md), using $u_i$ for the J-roots, indexed compatibly with D, and the rational roots $t_j$ of H. For a rotation $\sigma$ and a reflection $\tau$ when present,
$$
 \sigma P_i=P_{i+1},\quad \sigma Q=Q,\qquad
 \tau P_i=-P_{-i},\quad \tau Q=-Q.
$$
The difference from §5 is that the coordinates indexed by H do not rotate. Define an affine action by adding $P_0$ to the images under each of $\sigma,\tau$. This is a descent datum since $P_0+P_1+P_2=0$, $\tau P_0=-P_0$, and the translation for the conjugate of the affine rotation by the affine reflection is $-P_2$. Denote the torsor by $\beta$. Its class is killed by three, since the affine reflection cocycle is a coboundary by $P_0=\tau P_1-P_1$, and restriction to the fixed field of that subgroup has index three. In the cyclic case it already splits over the cubic extension. Its image under $\phi$ is $b_G$ up to sign as a class on B. To check this over the sign fields, use $\phi P_i=\epsilon(P'_{i+1}-P'_{i-1})$ from C30, and the coboundary of $-\epsilon P'_1$ where the $P'_i$ are the sections on B. On a rotation the extra summand in this coboundary is $\epsilon b_G Q'$, and on elements fixing the J-roots only this summand remains. Restriction through the sign fields detects the equality.

Allow also translation by a V-cocycle k, writing the torsor as $\beta+k$ since translation by $kQ$ adds that scalar class. The same nine sections as in C21/plane.md §1 are stable:
$$
             A_n=nQ,\qquad B_n=P_0+nQ,\qquad C_n=-P_2+nQ.
$$
Before adding k, the affine rotation cycles these three letters at fixed n. The reflection exchanges A and B and fixes C, negating n throughout. Contracting the six lines $B_n,C_n$ and retaining the three flexes gives the same geometric plane pencil as in that note. The component line l at $t_i$ contains $A_l,B_{l-i},C_{l+i}$. The affine rotation sends it to $l+i$, and the reflection sends it to $i-l$; k adds its reading to l. Thus the projective descent proof of C21/plane.md §1 applies. The three H triangles are now individually rational as fibres. The line orbits in triangle i are the orbits of the signed affine action with translation class
$$
                               k+i w.                                  \tag{F}
$$
In fact a reindexing l by a constant removes the reflection translation i in the untwisted formula. The pullback of G is always the product of three conjugate geometrically integral nodal cubics, hence irreducible of degree nine.

At all good places outside the fixed set $\beta$ is locally soluble on sections having w primary Kummer. For good fibres use unramifiedness and Lang, and at G-primes the line sections reduce to smooth points of the nodal member as in C21/secondary.md §1. At an H-prime w is zero by the strict condition, so the D rotation is trivial over the sign fields and $\beta$ is zero there. These arguments apply equally to primitive poles, which have smooth reduction. When arranging the old choices, include all fixed bad data of $\beta$.

If $\beta$ is locally soluble for the chosen parameters at every old place, use $k=0$. The descended plane splits by Brauer–Hasse–Noether. For building an actual decision test, the plane form is fixed independently of the parameters. Test its splitting first, omitting this branch if nonsplit. Let $M=\mathbf Q(\sqrt\delta)$ when $\delta\ne1$, or $\mathbf Q$ otherwise. In the triangle at $t_0$, write $L_0,L_1,L_2$ for the lines containing $A_0,A_1,A_2$ respectively, in linear coordinates over M. When $\delta\ne1$ take $L_2$ conjugate to $L_1$. Enlarge S once for the fixed plane data. As well as the basic tests of §2, require points $p_v$ on these old smooth plane fibres off the base, satisfying
$$
                    (w,L_1(p_v)/L_2(p_v))_{S,M}=0.                   \tag{G}
$$
If some chosen old section instead has **nontrivial local** $\beta$, do not impose (G), and proceed by §6.2. These alternatives and the earlier possibility that $b_G$ fails a local dual condition are a finite disjunction, with a common fixed S. All the section and local point tests are computed on those same old choices.

Here is the necessity of (G). On any rational smooth section giving a point of the original X, the class $wQ$ is zero in $H^1(A)$. Over M the D rotation gives a cyclic cubic extension L. On the smooth plane fibre C of $\beta$ the divisor of $L_1/L_2$ is
$$
                            N_{L/M}(A_1-A_2)
$$
by the three-letter cycle at fixed n. Under $\operatorname{Pic}^0(C)=A$, the class of $A_1-A_2$ is $-Q$. It is a $(\sigma-1)$-difference of a point of $A(L)$ because $wQ$ is zero; any cobounding point is fixed over L. This point is represented by a degree-zero L-divisor D' on C since $C_L$ has the point $A_0$. Thus $A_1-A_2-(\sigma-1)D'$ is principal over L. Taking norms shows $L_1/L_2$ is a norm of a function up to a single scalar in $M^\times$. Its local cyclic symbols sum to zero for any family of local points on the smooth fibre. This calculation off the support extends by local constancy where the displayed ratio is defined. Outside S at all good primes the contributions vanish. Here the lines themselves are defined over M, so one must also check possible reduction to a base point.

At an unspecified good place of M with nontrivial w, choose local points **on the proper transform of the fibre** and reduce on the blowup of the nine simple base points. None of the base points is rational over the residue field, since the order-three Frobenius cycles the three letters at each n. Thus no local point reduces to a base point. A zero of either line on reduction then requires the parameter to reduce to $t_0$, an H-prime where w is zero. Outside this case the ratio is a unit. At a place with trivial w the symbol is zero anyway. This proves (G) by taking the rational section and local points of $\beta$, available away from S by the preceding paragraph. The test can use points over the rational completions because the hypothesis on $\beta$ and the local triviality argument are over $\mathbf Q$.

### 6.2. A private twist when an old fibre of $\beta$ is not soluble

Keep (C) with $U=\langle w\rangle,U^*=\langle b_G\rangle$. At the old places choose $k_v\in H^1(V)$ killing $\beta_v$, which is possible by the old dual Kummer condition on $b_G$. Take $k_v=0$ at the added control places. Then
$$
                         \sum_{v\in S}\operatorname{inv}_v
                                      (k_v\cup b_G)=0.                \tag{H}
$$
Here S includes those controls. To justify (H) without assuming a global Kummer on a prospective section, use the following detail. Choose any rational smooth parameter matching the old choices with w locally Kummer at every new H-prime. Such a parameter exists by the *free binary* H terminal construction of §4, used only to retain w. It does not require a dual detector for that purpose. In the split-H case the only ingredients needed for this preliminary use are (A) when $\delta=1$, and the negative H signs otherwise. The dual $b_G$ is locally Kummer everywhere on this parameter since it is zero at all G-primes and unramified at all primes of good reduction, with full dual condition at H. Lift $\beta$ through $A[3]$, adjusting by a global ternary boundary to project to $b_G$ up to sign. The local corrections in the alternating lifting formula of C21/exceptional.md for $B(b_G,b_G)$ represent $\beta_v$ modulo the primary Kummer image. They contribute zero outside S by local solubility just proved. Alternation gives (H).

Choose a private prime $\ell$ splitting G and the sign fields, and realize these $k_v$ by a global V-class k with one extra nonzero ramification there. As in §5, (H) gives precisely the Poitou–Tate compatibility, since the only relation among relaxed dual readings on the kernel of G is $b_G$. Use this prime as a G-test. The twist $\beta+k$ is locally soluble there by the full primary condition. In the case $\delta=1$ impose one more requirement on the Frobenius at this step:
$$
        \left(k,\frac{s-t_1}{s-t_0}\right)_{S\cup\{\ell\},\mathbf Q}=0.   \tag{I}
$$
The old part is fixed. Choose the local residue branch $s\equiv r_0$ of G and prescribe the needed reading of $(r_0-t_1)/(r_0-t_0)$ by the commutator of (D), multiplying the initially prescribed Frobenius by an appropriate power. This is possible since $j=\chi g\ne g$; the commutator does not disturb any relaxed dual reading and k is prescribed to have nonzero ramification with fixed normalization. In particular the same choice works for (H) and (I).

The G-test adds one primary class x. It is independent of k modulo w. Otherwise $x=a_1 k+a_2 w$, $a_1\ne0$ by ramification, and old primary membership of x,w implies that $\beta$ was locally soluble everywhere on the old choices. Thus one may kill x by an H-test splitting D and k. The twist has local points there, and k and w give zero contribution to all the indicated sums there. This recovers (C) and now the plane of $\beta+k$ splits. At extra bad places of its coordinates use good parameter choices, which are locally soluble for the twist by unramifiedness. All three H triangles are irreducible cubic factors over $\mathbf Q$, since their rotation characters in (F) have the private ramification of k over the sign fields.

For $\delta\ne1$ make all three H terminals harmless by negative signs. For $\delta=1$ we verify the individual w constraints, since S,T on the plane are now cubic forms and arbitrary local rescaling of their values is no longer available. Write $F_i=S-t_i T$ and $W_i=(w,F_i)_{S,\mathbf Q}, K_i=(k,F_i)_{S,\mathbf Q}$ at the chosen plane points, including all further fixed exceptions in S. The old condition (A) and the local norm of $H(s)$ give $W_0=W_1=W_2$, using the same sum calculation as in §2. By (I), $K_1=K_0$. By (F), $F_i$ is a constant times the norm of a linear form from the cyclic cubic field cut out by $k+i w$. Indeed its three linear factors are one orbit with that translation action. Taking S large enough for the constants, reciprocity on these constants gives
$$
                            K_i+i W_i=0.
$$
Hence $K_0=K_1=0$, and all $W_i=0$. These verifications use only ratios of the prescribed parameter, so any old plane points with those parameters work.


### 6.3. Terminal changes on the two planes

In the private-twist case with $\delta=1$, the three H terminals all split D by the three just-proved $W_i=0$ conditions and reciprocity. Insert two private primary characters at G-primes as in §4. For the all-equal nonzero row, choose the first prime splitting the given fields and all radicals of the $r_0-t_i$. On the normalization of the nodal G member at $r_0$, T has the nine simple base points as its divisor, since the pencil has reduced base and each member is smooth there. One may prescribe its nonzero residue class modulo cubes by the Weil bound on the geometrically integral cyclic cover, trivializing the cubic form by the cube of a linear form. The genus is bounded by tame Riemann–Hurwitz, and finitely many excluded points can be avoided. This argument works even when the base points are not rational. Lift a smooth point transversely to exact order one at G. The entries on $F_i$ are therefore all equal and can be made nonzero. For the other prime use (D) to make the $F_1/F_2$ reading nonzero. This gives the rank two needed in §4. At both sites the factors $F_i$ are units, so neither w nor k contributes a new sum. The harmless H sign changes in the $\delta\ne1$ case require no private rows.

It remains to describe the $k=0$ plane. For $\delta=1$ its five H factors are
$$
                         L_0,L_1,L_2,F_1,F_2,
$$
with $F_i=S-t_i T$. We may take the product of the first three equal to $S-t_0T$ by a constant adjustment. The two cubics $F_1,F_2$ are, up to scalars, norms of linear forms from D, giving zero old w sums. The sum of the three old readings of the lines is therefore zero by the H norm condition. Test (G) makes all three readings equal. At an old place with w nonzero, rescale the plane representative by an element giving the desired local pairing with w. This adds the same amount to all three line readings and does nothing to the two cubic readings. We can thus make all five sums individually zero. Global reciprocity will force w to vanish at all five H terminals.

Insert four private primary characters at G-primes. At the first three require splitting of the radicals of all nonzero constants $r_0-t_i$, as well as the previous relaxed readings. On the normalization of the nodal member,
$$
             F_i=(r_0-t_i)T,\qquad L_0L_1L_2=(r_0-t_0)T .
$$
Each $L_j$ restricts with its own three simple base zeros, disjoint from the other two triples. Thus $L_1/L_0,L_2/L_0$ are independent modulo cubes over the algebraic closure. As in §5 the geometrically integral degree-nine cover gives arbitrary nonzero residue classes for these ratios, and rescaling the representative gives arbitrary residues for all three lines. The three rows can be prescribed as
$$
             (a_0,a_1,a_2,a_0+a_1+a_2,a_0+a_1+a_2)
$$
with first three entries the three basis vectors. For the fourth row take the prime from (D), making the last two entries unequal. This is available because $j=\chi g\ne g$, even though $D=J$. Therefore the row rank is four. The row values come from the private-prime pairings by reciprocity exactly as in §4. All other fixed places have zero localization of the corresponding private character or unit factors there.

For $\delta\ne1$ the $k=0$ plane instead has four H factors, of degrees $1,2,3,3$. Only the quadratic $L_1L_2$ terminal cannot be neutralized by the sign. Its prime splits M. Condition (G) retains w there by reciprocity over M. At the new primes of the other factors the ratio is a unit, since the factors are coprime on the specializing line outside the prescribed exceptions. A single private primary character at a G-prime splitting the sign fields and all relaxed dual readings is cut by that same terminal. To see this choose the residue on a nodal G member where $L_1/L_2$ is a noncube, as permitted by its simple zeros. The two local contributions over the private prime add rather than cancelling, since conjugation negates the character and inverts the ratio as in (B). All other old contributions are zero. This proves the required cut.

In all branches of §6, G has one degree-nine terminal, harmless if $\chi\delta\ne1$, and otherwise enlarging the primary dimension by one via $[1-a]$. For $\delta=1$ the H terminals remove all the artificial primary rows and supply only $[a]$ on the dual side. For $\delta\ne1$ no dual growth occurs at H. The plane specialization is a rational point of $\beta+k$ on the selected smooth fibre, and therefore $b_G$ is also dual Kummer by its image under $\phi$. Thus the dual Sha kernel is zero, the primary one has dimension at most one, and parity gives the desired primary Kummer w.

## 7. Scope and checks

Except when all H-roots are rational and $D=J$, the finite tests (A),(B) and local solubility suffice under the stated inputs. In that last collision the extra test (G) applies only in its specified branch. The proof uses no effective numerical height bound on rational points or on Schinzel values. All choices of k, auxiliary characters and plane models are made before taking the final specialization. The two exceptional planes of §§5 and 6 are alternative arguments in disjoint cases. The result does not remove the simultaneous prime hypothesis.

The preliminary free-binary specialization in (H) has a separate logical purpose, namely verifying compatibility of local pairings. One must not use a local-solubility assertion about the final plane to justify the choice of its own twist. Likewise the assertions at new H-primes in §6 are made only when the primary condition on w is known there.


The dependency-free [reducible_checks.py](reducible_checks.py) verifies all 81 line and section incidences for the affine generators and their translations, the three rank-two tables of §5, all 54 four-row choices of §6 with prescribed last-two difference and sum constraint, and the constant norm identities. It also checks the exact example of [ratio.md](ratio.md) and 230 finite-field instances of the Fermat identity used there. These calculations do not verify the Selmer arguments or the analytic premises.

## 8. An unconditional example rejected by (A)

Take D to be the unique cubic subfield of $\mathbf Q(\zeta_{43})$, and consider
$$
          N_D(u)=S^3-ST^2,\qquad T=\operatorname{Tr}(u)/3 .
$$
Changing S to $-S$ puts this in the normalized pencil $p=-1,r=0$. Write $s=S/T$ in the displayed orientation. Here $G(s)=s^3-s-1$ and the third cubic $J(s)=s^3-s+4/27$ are irreducible by the rational root test and the same test after putting $x=3s$. The sign of J is nontrivial so $D\ne J$.

Every completion has a point.

* At 43 use $u=1$ and lift the simple root 10 of $s^3-s-1$. At 2 and at the real place D splits, so one can use a nonzero element of trace and norm zero with $S=0$. Splitting at 2 follows from $2^{14}\equiv1\bmod43$.
* At 3, if D is inert its completion is the unramified cubic, generated by a root of $X^3-X-1$ since this polynomial is irreducible separable modulo 3. That root has trace zero and norm one, so take $S=1$. A split completion is already handled.
* At every remaining prime $q\ge5$ choose a residue s away from the zeros of H and G, possible by degree for $q\ge7$, and using $s=3$ at 5. The corresponding unramified norm–trace plane cubic has smooth reduction of genus one and hence a residue point by the Weil bound. Hensel lifting supplies a local point.

There is no rational point. It suffices to exclude one on a smooth section with $T\ne0$ by density. For any such point $s^3-s$ is a norm. At odd primes away from 43 the symbol
$$
                    (w,(s-1)/(s+1))
$$
is zero. Indeed at an inert prime the norm has order divisible by three, so at integral s the three distinct linear factors have each order divisible by three. At a pole the ratio is a unit. The split places need no calculation.

At 43 normalize u integral and S integral with the pair primitive. This extension is totally ramified with common residue field. If u is a nonunit, T reduces to zero, hence S does too, and $v_{43}(N u)\ge3$ forces $u\in43\mathcal O_D$, contrary to primitivity. Therefore T reduces to the nonzero residue of u and $N u\equiv T^3$. It follows that $s^3-s-1=0$ modulo 43. The sole root is 10, since the remaining quadratic $X^2+10X+99$ has discriminant $-296\equiv5\bmod43$, a nonsquare. Thus the residue of the ratio is $9/11\equiv36$, and $36^{14}\equiv6\ne1\bmod43$. It cannot be a norm, since a norm unit in this totally ramified cubic reduces to a cube. The nonzero local invariant at this unique place contradicts global reciprocity. No finiteness or prime-values premise is used here.
