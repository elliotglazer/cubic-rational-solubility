# Fano pairing control when the first-digit algebra acts irreducibly

Research draft, 21 December 2026. Uses fano-ambient, fano-interpolation §§1–6 and the primary Brauer comparison of fano-brauer. This is a conditional arithmetic criterion. In particular I have **not** justified irreducibility of the first-digit algebra for an arbitrary cubic surface.

## 1. Statement and notation

Use the Fano fivefold, skew isogeny and sign of fano-ambient over a number field $k$ with $\chi\ne1$. Take $L/k$ to split the line action and $\mu_3$, $G=\operatorname{Gal}(L/k)$ the joint group and $S=\ker\chi$. In the main cases $S$ is a 3-group in its action on the lines and there is an order-two $x$ of sign $-1$. Let $M=J[\lambda]$, $M_\pm=M,M\chi$; $\beta$ is the symmetric form. Write $A_\pm$ for the two ordinary first-isogeny Selmer groups, $T_\pm$ for the global Kummers of the opposite rational $\lambda$-torsion, $U_\pm=A_\pm\cap \operatorname{inf} H^1(G,M_\pm)$. Keep a ramified scalar base prime split in $L$, as in fano-interpolation §1. Then $J_i(k)[3^\infty]=M_i^G$, $T_i$ has dimension $\dim M_{-i}^G$, and $T_i\cap U_i=0$ by restriction of its Kummer to the inertia at this prime. A complement to $U_i+T_i$ in $A_i$ is called the mobile space. The following argument permits arbitrary old local conditions as long as the two grades are dual and all retained classes are locally Kummer.

Suppose

* the marked class $\eta\in U_+$ is nonzero, and its primary Cassels–Tate row on $U_+$ is zero,
* the algebra $\mathscr A$ in fano-interpolation §2 is $\operatorname{End}(M)\times\operatorname{End}(M)$,
* there is an involution $x$ as above and one can retain the primary row in the first hypothesis at an optional parity prime above $x$ (see §§3 and 9).

Then, using only twists locally cubic at the protected places and supported at good primes fixing a line, one can achieve
$$
          \operatorname{rad} C_+=T_++\langle\eta\rangle,
          \qquad \operatorname{rad} C_-=T_- .                          \tag{1}
$$
Here $C_\pm$ are the primary alternating pairings. The old protected places include the scalar base prime. All twist supports after an optional parity change and initial preparation of the marked row are split in $L$. Assuming finiteness of the two Sha groups, (1) implies $\eta$ is globally Kummer. In fact the radical on $\Sha(J)[\lambda]$ is the image of $\Sha(J^\chi)[3]$ under the reverse isogeny, with kernel $\Sha(J^\chi)[\lambda]$. The whole 3-torsion on the source has even dimension by perfect alternation on the finite 3-primary group. Its kernel here also has even dimension by (1). So the image has even dimension and is at most one-dimensional by (1), proving vanishing.

One can use the primary computation of fano-brauer for the first hypothesis, subject to obtaining the specified adelic input. Details of the additional switch when $S=B$ are in §9. A separate issue is that the joint group may have reducible first-digit algebra; see §10.


## 2. Linear input from fano-interpolation

Use the old spaces $H_i,V_i,\mathcal L_i$ as there, with the old set large enough for the stated scalar localization hypothesis. Retain any strict kernels. For the discussion of matrices we can use all of $V_i$, not only global classes. Denote by $R_i,Z_i,P_i$ the **actual**, not effective, arrays of the split-prime construction, including all copies and dummy coordinates. In old coordinates $a$, with column $m$ of the new residues, the equations are
$$
 P_i m=R_i(a+Z_i m/2),\qquad a+Z_i m\in\mathcal L_i .
                                                               \tag{2}
$$
Adjoints on direct sums of $M$ are taken for $\beta$. Thus $P_- = P_+^\dagger$. The columns $Z_i$ and rows $R_{-i}$ are dual for the old pairing. In particular if $D_i=Z_i P_i^{-1}R_i=0$, then every old Selmer class has a continuation, with unchanged old coordinates and new residue vector $P_i^{-1}R_i a$. The projection back to old global classes is an isomorphism. The continuation is realized by adding the actual global sources. Inflations are unchanged as global classes. Torsion Kummers continue to the new torsion Kummers: the change of their cocycles is the scalar twisting character times the invariant torsion vector. The latter has precisely the corestricted source with all corresponding residues equal to that vector, by corestriction of the scalar sources to $k$ and the normalization of the twist from fano-interpolation §3. One can alternatively check independence of the continued mobile space from the new torsion and inflations by keeping the original split scalar base prime and its full torsion readings, as well as detecting localizations for all other classes modulo inflations.

### 2.1. A singular zero-input growth block

For any sufficiently large $r$ divisible by three use the effective $r$ rows of fano-interpolation §5 with zero inputs $h_i=0$, effective constant zero matrix and first digits zero. Make exactly the same duplications and dummy pairs as in that section. The original diagonal subspaces now have zero equations and provide $M^r$ of freely chosen new residues in each grade. Their old output is zero. The antidiagonal blocks are invertible, the dummy diagonal blocks are invertible, and their total contribution to $D_i$ is zero by the $r$ identical copies. Consequently both Selmer dimensions rise by exactly $5r$. The invertibility hypothesis there on the effective matrix is only used to solve for the original diagonal inputs, which in this application are zero. No inverses on that zero block are being used.

### 2.2. Reading the residues while making no effective change

Fix $h_0$ with $f_{h_0}=1$, and put $R_{0i}=R^i_{h_0}$. The free scheme of fano-interpolation §6 gives the following refinement. For any finite list of maps
$$
 \ell_i:V_i\longrightarrow M,\quad
 \ell_i=R_{0i}+\sum_j B_{ij}\widehat R^i_{h_j},\qquad
                         B_{ij}\in\operatorname{End}(M),                \tag{3}
$$
chosen independently in the two grades, one can obtain a single invertible preparation with $D_i=0$ and a designated actual split prime for each pair of maps, with **actual residue there on all $V_i$** equal to $\ell_i(a)$. Different designated primes may be placed in disjoint matrix blocks of $P_i$ and $P_i^{-1}$. Here disjoint means the corresponding off-diagonal blocks between the actual prime indices vanish, even though the old columns $Z_i$ need not be disjoint.

To see this, take a free word gadget $\mathcal P=\left(\begin{smallmatrix}0&T^*\\T&0\end{smallmatrix}\right)$ as at the end of fano-interpolation §6. Use input $h$ at the source corner, but zero input at the target corner. The inverse has the chosen word in the target-source block and zero source-source block, so its effective contribution to $D$ is zero. Append identity letters at the two ends of each word so the endpoint rows are untouched by the congruences diagonalizing the variable first-digit blocks. With several words on disjoint paths we may add their target readings into one distinguished endpoint by an invertible scalar row change of variables on the target endpoints. The inverse change is made on the equations, i.e. this is a congruence. No first-digit block occurs at those endpoints and their inputs are zero. Arbitrary linear combinations and both signs are possible by the full algebra hypothesis. Thus the desired sum is an actual antidiagonal reading $z$ in the notation of §6. In the first of the three copies the actual readings of that original pair are $R_{0i}\pm z$, because its diagonal variable $p$ is $R_{0i}$ there. The duplication in §5 makes two equal physical copies of each original coordinate; their unobserved antidiagonal variables vanish. Hence either copy of the plus member of the original pair has (3) exactly, without an extra factor. Use disjoint §5 paddings for disjoint gadgets. Identical copies use a common choice of self colors in that selection, so that corresponding designated self blocks of $P_i^{-1}$ are identical.

### 2.3. The accessible maps on the entire old local space

Let $N_i\subset V_i$ be the common kernel of the adjusted rows $\widehat R^i_h$ on the **whole** local space. Then
$$
                         R_{0i}(N_i)\ \subseteq\ M_{-i}^G.             \tag{4}
$$
Indeed for $a\in N_i$ let $w=R_{0i}a$. Every scalar reading of the restriction of $a$ to all old places of $L$ is the corresponding reading of the local restrictions of $f w$, so these restrictions are equal by local duality. The former is equivariant for $\rho_i$, and $f(gug^{-1})=\chi(g)\rho(g) f(u)\rho(g)^{-1}$, including transport between conjugate places. Thus $f(u)(w-\rho_{-i}(g)^{-1}w)=0$ on all old local groups upstairs for all $g\in G$. There is an old split scalar inertia with $f(u)=1$. This proves (4).

Conversely, every linear map $V_i\to M$ agreeing with $R_{0i}$ on $N_i$ has form (3). This is just factorization through the combined adjusted readings followed by extension of a linear map. On global old classes the preimage of $N_i$ consists exactly of inflations plus torsion Kummers, by fano-interpolation §7. Here and below a global strict kernel not detected by old localization is carried separately; it consists of inflations. At subsequent stages one may enlarge the protected set in advance. In particular the original set can contain split, good places detecting restrictions of all original classes to $L$ as required by that argument.

## 3. Dimensions and the prescribed rows between inflations

The preliminary scalar base prime and optional parity change are taken first. They keep all inflations locally Kummer that were so before the operation, since each of the chosen Frobenius elements has order prime to three in $G$. Conversely they cannot turn an excluded inflation into a Selmer class: none failed at the original good unramified sites. Choose a good prime with Frobenius above the sign-negative involution, with trivial class in the old ray quotient modulo cubes. To see existence, choose a lift of that involution in the compositum with this ray field and take its third power if necessary. The ray quotient has exponent three and the projection is still the involution. Its action on the 27 lines fixes a line because their number is odd.

At this prime, before twisting, the local unramified dimensions on the two sides are $p=\dim M^{x=1}$ and $5-p$ respectively. After a twist of valuation one they exchange, by the inertial torsion calculation of fano-interpolation §4 with the invariant torsion of the **target** used on each side. The global change of $\dim A_+-\dim A_-$ is $5-2p$ by Greenberg–Wiles. This is odd and the torsion dimensions are fixed. This switch is optional, so we can require the two integers
$$
                            n_i=\dim A_i-\dim T_i
$$
to have opposite parity. At this point arrange the zero row on $U_+$ as in §9. Any additional split switch, including one of unknown gain on the Selmers, leaves their dimension difference unchanged by the local formula and leaves all $U_i$ unchanged.

Now apply §2.1, choosing $r$ divisible by three of the needed parity and as large as necessary. We get
$$
 n_+\text{ odd},\quad n_-\text{ even},\quad
 n_+-\dim U_+\ge\dim U_+-1,\qquad n_--\dim U_-\ge\dim U_-.
                                                                    \tag{5}
$$
At this and the preparation stage preserve the zero row on $U_+$: for any needed cup primitive of two inflated classes, either use the Brauer argument or choose the split Frobenius elements with total reading zero on its restriction to $L$. In the latter case include that restricted scalar character in the old scalar space by enlarging the protected set before selecting primes. Then $\sum h_j=0$ in the growth and preparation ensures this vanishing by the primary variation identity of §6. The same observation preserves every primary value between inflations if desired.

## 4. Preparing the markers and gauge

Choose mobile representatives on both sides after (5), and work from here with cocycle representatives. Use §2.2 in a single preparation with $D_i=0$. Resume the notation $P_i,R_i,Z_i$ of (2) for this operation. All extra primes in this paragraph are split in $L$ and the normalized scalar twist has valuation one there. At each such prime old classes are unramified before preparation, so its assigned residue is literally the value of the continued cocycle on the chosen inertia. Throughout, the continued inflations are the same global cocycles.

First choose a gauge map of the form (3) whose image on the entire $V_i$ lies in $M_{-i}^G$ and that vanishes on the mobile representatives. This is possible by (4) and the independence of the mobile subspace modulo $N_i$. Make three identical disjoint copies, and at the three designated primes take the inertia generators in a fixed order with coefficients $1,1,-1$, meaning negative coefficient by inversion. Write $\delta_0$ for their product. It fixes the lines and the sign, has first digit the identity, and every inflated or mobile cocycle in either grade vanishes literally on it. Write $B_i$ for the corresponding linear combination of the residue selectors, so
$$
  \operatorname{im}(B_iP_i^{-1}R_i)\subseteq M_{-i}^G,\qquad
                        B_iP_i^{-1}B_{-i}^\dagger=0.                   \tag{6}
$$
The second equality follows since the three self blocks agree, the off-diagonal blocks vanish and $1^2+1^2+(-1)^2=0$ in the scalar field. The adjoint on the selectors only uses $\beta$, hence simply transposes scalar entries.

In separate disjoint gadgets realize arbitrary marker maps on the mobile spaces in both grades by (3). In particular we can take markers at which exactly one mobile basis vector in exactly one grade has prescribed value $m\in M$, and the other basis vectors have zero value. The basis and signs can be chosen independently. Use enough markers from the outset. The gauge-prime to marker-prime inverse blocks of $P_i$ are all zero.


## 5. A further neutral twist, with a specified Frobenius product

Let $\delta$ denote any marker inertia of §4. Let $c$ be a product of finitely many commutators
$$
      [h,\delta],\qquad [\delta,\delta'],\qquad [a,b]=aba^{-1}b^{-1},
                                                                    \tag{7}
$$
and their powers, with $h$ any absolute Galois element of positive sign. Suppose $c$ has value zero on all mobile cocycles. The product belongs to $G_L$, kills inflations, and has first digit zero: each marker inertia has scalar first digit, with no sign change under $h$.

I claim we can twist again at split primes so as to preserve dimensions and literally keep the chosen mobile and inflated global cocycles in the Selmer groups. Moreover the sum of the readings at the new primes of every designated primitive in §6 is exactly twice its reading on $c$. All this is done at once. Enlarge the old set for this second step to include the preparation primes. This retains the scalar injection and kills the upstairs scalar class group as required. We can include the finitely many extra good places where the cochains needed in §6 ramify. At places outside the original protected set and the two sets of new primes, all changes will preserve the unramified conditions.

At an actual preparation prime $p_j$ choose the distinguished split place in $L$ and its normalized inertia $\delta_j$. The functional of evaluating an old scalar class upstairs on $\delta_j$ is given by an unramified local column at that place, using the local pairing convention of fano-interpolation §3. Call the column $h_j^\delta$. Thus on lower classes the row simply reads residue at $p_j$, and the dual column adds the corresponding unramified value there. Take the gauge column $b$ by the combination of §4, with $f_b=1$, and the column $d$ giving evaluation on $c$ as follows. Each $[h,\delta_j]$ contributes $(\bar h-1)h_j^\delta$ where $\bar h$ is the image of $h$ in the finite group, since $h$ is sign-positive. Marker-marker commutators contribute zero to this scalar reading. Denote by $C_i$ for the moment the resulting row on the marker residues (elsewhere $C_i$ denotes the primary pairing). It is a sum of terms $(\rho_i(\bar h)-1)m_j$. In particular
$$
 B_iP_i^{-1}C_{-i}^\dagger=C_iP_i^{-1}B_{-i}^\dagger=0,\qquad
 C_i^\dagger M^S=0,\qquad \operatorname{im} C_i\perp M^S.              \tag{8}
$$
Here $M^S$ is the same subspace in both grades. The last two relations use preservation of $\beta$ by $\rho_i(\bar h)$. By (7) the first digit $f_d$ is zero.

For this step the balance (3) of fano-interpolation can be replaced by the two conditions actually used there: the total reading on restrictions of old scalar characters over $k$ is zero, and $\sum_g\chi(g)g\sum h_j=0$ on old local columns upstairs. Both hold for any total column proportional to $d$, since $c$ is a product of commutators and the displayed signed norm kills all $(\bar h-1)h_j^\delta$. In fact the scalar twist may be taken to be the corestriction to $k$ of the sum of the scalar sources, with its values identified in $\mu_3$ upstairs. Its old localization is zero already by corestriction, since $d$ is a sum of differences by elements fixing $\mu_3$. Its residue is one at every chosen split prime. This also gives the source identity for computing all diagonal unit terms.

Use $r$ effective vertices with $r$ sufficiently large divisible by three, the first three of type $b$, the fourth of type $d$, and the rest zero. Write $a=(1,1,1,0,\ldots,0)^t$ and $v=e_4$. Take a scalar symmetric invertible matrix $N$ with
$$
        Na=\mathbf 1,\qquad a^tNa=v^tNv=0,\qquad a^tNv=1 .
$$
For example use the leading identity of size three, every other column on its first three entries equal to $(1,0,0)^t$, and the remaining bottom-right block diagonal $(0,1,\ldots,1)$. The Schur complement of the identity is invertible, as its kernel equation first forces the sum of all coordinates to vanish and then all but the first coordinate to vanish. Set $P^0=N^{-1}-\operatorname{diag}(a)$ on the effective array, tensoring by the identity on the regular coordinates. This satisfies the required signed adjoint and kills the gauge vector since $N^{-1}\mathbf1=a$. After adding the first digits the inverse is $N$. Apply the actual §5 duplication and padding of fano-interpolation with $b$ as the auxiliary type of digit one. As there, the output is doubled, all auxiliary outputs cancel and their total $b$-column vanishes.

The resulting operation gives exactly the old local correction
$$
               2(B_{-i}^\dagger C_i+C_{-i}^\dagger B_i)m              \tag{9}
$$
on the unramified coordinates of the preparation primes and nowhere else. Indeed the two input rows are the inertia readings $B_i,C_i$ and their dual columns add unramified coordinates. The signs of the local pairing are fixed by taking a positive residue reading on the selected generator. Reversing that convention replaces the common scalar in (9) by its negative and does not affect the proof. Those unramified additions do not change the inertia readings, so the half-correction in fano-interpolation (2) does not feed back. The calculation here uses the full §5 operation with the $r$ effective vertices, not a statement merely about a submatrix of an inverse.

To check neutrality, impose the preparation equations (2) together with this correction. A general global class unramified outside the old and preparation primes still has a unique decomposition into an old class and the specified global preparation sources. The values at the original old places have no new correction. Thus the modified preparation equation is
$$
 P_i m=R_i(a_{\rm old}+Z_i m/2)
            +u(B_{-i}^\dagger C_i+C_{-i}^\dagger B_i)m
$$
for some fixed $u=\pm2$. Put $a'=a_{\rm old}+Z_i m/2$. Apply $B_iP_i^{-1}$: (6) and (8) give
$B_i m=B_iP_i^{-1}R_i a'\in M^S$. Thus the term $C_{-i}^\dagger B_i m$ vanishes. Apply $Z_iP_i^{-1}$: the original effective $D_i$ is zero, and the remaining term $Z_iP_i^{-1}B_{-i}^\dagger C_i m$ is zero by duality of (6) in the other grade with (8), **on the entire original local space**. Hence $Z_i m=0$ and $a'=a_{\rm old}$. Finally $C_i m=C_iP_i^{-1}R_i a_{\rm old}$ by (8). These formulas determine the unique $m$ for each old Selmer class, giving exactly the same dimensions.

For an inflation or a mobile representative, the initial $B_i m$ and $C_i m$ are zero. Its original $m$ therefore still works. Moreover at **every actual vertex** of the second operation both scalar evaluation and the old-cocycle evaluation on its assigned Frobenius are those of the specified element $1,\delta_0$ or $c$. For our chosen classes these evaluations of the cocycles are zero, so their new residues are all zero, and their literal global representatives remain Selmer. In selecting these primes one can prescribe the element in any fixed finite cochain quotient unramified at the new places and compatible with the specified scalar readings. The previous sources' cross readings remain independent because of their private inertias at sites unramified in this quotient. Thus the full Chebotarev and color argument is valid with these extra conditions. Any primitive evaluated at $1,\delta_0,c$ with the stated cocycles vanishing is additive on the common kernel and takes value zero at $1$. There are twice as many $d$-sites as the one effective $d$-vertex, and the number of $b$-sites is divisible by three. This proves the claim about the sum of readings.


## 6. Primary variation

Resume $C_i$ for the primary Cassels–Tate pairing. For two old Selmer cocycles $x,y$ in the same grade choose a continuous primitive $s_{xy}$ with
$$
                 d s_{xy}=\beta(x\cup y).
$$
It exists: after adjoining $\mu_3$ this is local Kummer isotropy and Brauer reciprocity, and restriction is injective. Values of all these cochains can be recorded in a finite quotient, by continuity and compactness. A scalar twist of valuation one at the fresh split sites, locally cubic at all protected places, for which $x,y$ vanish literally at all its chosen Frobenius elements and remain Selmer, changes their entry by
$$
                  u_i\sum_q s_{xy}(\operatorname{Fr}_q),
                 \qquad u_i\in\mathbf F_3^\times .                       \tag{10}
$$
Use the same polarization and valuation normalization at the sites. Indeed the change of the differential on a cochain lifting $x$ in the length-two module is a nonzero scalar times $b\cup x$ in the kernel layer, for twisting character $b$. On pairing with $y$ it has primitive a fixed unit times $b\cup s_{xy}$. Local comparison cochains may be taken identical at protected places and zero at the new sites, where the original residual cocycles vanish. All other local terms are unramified. The invariant of that primitive at the new site is the signed valuation times the indicated unramified reading. Changing global primitives by a global two-cocycle has zero total effect. This is the same primary comparison as in neighbor §3. In particular all auxiliary places where the chosen old cochains ramify are protected.

An inflation has zero cocycle values on $G_L$; its cup primitive against another inflation restricts to a scalar character there. This justifies the sum-of-columns argument in §3. For the final twist of §5 only readings on $c$ survive, with coefficient $2u_i$. Even when $s_{xy}$ is not a character of $G_L$, its restriction to the subgroup annihilating the cocycles is additive. The readings against two inflations on $c$ vanish because every commutator in (7) has one factor in $G_L$, and its other factor acts trivially on the scalar coefficients. Thus this last operation preserves all entries between inflations. Fresh torsion Kummers give zero rows automatically. They are independent from the retained classes because those have zero inertia at all new sites while a nonzero fresh torsion Kummer has nonzero inertia there.

## 7. Detecting all the other entries

For an inflated $x$ and a mobile representative $y$, the defining differential gives
$$
               s_{xy}([h,\delta])=-\beta(x(h),h y(\delta)).
$$
There is no contribution from $y(h)$ since $x(\delta)=0$ and $\delta$ has trivial linear action. Products add for this entry, since the restriction of $x$ to the line kernel is zero. For one specified mobile basis member in one grade choose markers giving arbitrary $m_h=y(\delta_h)\in M$ for lifts of every $h\in S$, and zero for all other mobile basis members in both grades. Impose
$$
                     \sum_{h\in S}(h-1)m_h=0 .                          \tag{11}
$$
The commutator product then has zero value on every mobile cocycle. The functionals
$$
               x\longmapsto\sum_{h\in S}\beta(x(h),h m_h)
$$
span the dual of the inflated subspace in that grade. In fact if $x$ annihilates all choices subject to (11), then $h^{-1}x(h)=(h^{-1}-1)v$ for some fixed $v$ by linear duality. Thus $x$ is a coboundary on $S$, and hence on $G$ by restriction of index two. This proves the assertion regardless of the shape of the unipotent residual module. These products therefore set all inflated-mobile entries independently.

The resulting changes of mobile-mobile entries can be read in advance on the finite cochain field. Use additional commutators $[\delta,\delta']$ from two selected markers. They do not affect the preceding entries and have primitive reading
$$
        -\beta(x(\delta),y(\delta'))+\beta(x(\delta'),y(\delta)).
$$
They allow arbitrary changes in every mobile-mobile entry independently, by nondegeneracy of $\beta$ and the independent assignment of values in both grades. Any product of these adjustments with the first products satisfies (7) with the required vanishing. We make every adjustment at the same final selection. The shape of $d$ in §5 is unchanged by these last commutators.

## 8. Completion

On the plus side, prescribe zero on $\eta$ against every mobile basis vector. Match all remaining inflated basis members bijectively with distinct mobile partners. On the minus side match every inflated basis member with a distinct mobile partner. Give these oriented edges value one and all other inflated-mobile entries zero. Pair all remaining mobile members in disjoint pairs, giving these edges value one and all other mobile-mobile entries zero. The sizes and parities in (5) give exactly these possibilities. The resulting form on the complement of $\eta$ and torsion in the plus grade, and of torsion in the minus grade, is nonsingular regardless of the original entries between the matched inflations. Indeed a radical vector first has zero matched-inflation coefficients by testing on their partners, then zero coefficients on the unmatched mobile part, and finally zero partner coefficients. This proves (1).

## 9. Initialization for $P,H,B,C_9$

Here assume the adelic preparation from fano-brauer §§3–5, and the same old protection throughout the initial twists. For $P$ first exclude any initially Selmer inflation outside $U(G)$ of fano-brauer §5. Indeed its restriction to $S=P$ is nonzero on an allowed support-one cyclic subgroup. At a good prime with that Frobenius the local class is unramified nonzero, whereas a ramified twist has Kummer subgroup transverse to unramified classes. To see transversality, use the inertia-fixed $\lambda$-torsion and divide it once: the inertia reading is a nonzero scalar times the torsion representative. Choose primes with inverse Frobenius in the compositum with the old ray field modulo cubes so the ideals together are principal modulo cubes with old local cube conditions. Both fix a line. Repeat, never affecting the admissible inflations because the relevant local restrictions are zero. For the other three groups there are no nonidentity allowed elements of the Sylow group. Restriction to $S$ suffices for these tests by the sign index.

Use the optional parity prime of §3 and the ramified split base prime. At this point all Selmer inflations in $U_+$ whose restrictions are in the comparison space $\mathcal C(S)$ of fano-brauer have zero pairing against $\eta$ by that argument. For $P,H,C_9$ this covers all remaining inflations. For $B$ at most one extra direction is possible. Its cup with $\eta$ has no primitive on the finite group by the lift obstruction of fano-brauer §5. An absolute primitive has therefore nonzero restriction even to the common kernel of the line and sign field and any fixed exponent-three abelian ray quotient. If the entry needs correction choose one otherwise unrestricted split prime in that kernel realizing the required reading and twist by a generator modulo cubes with the old cube conditions. Equation (10) applies to those inflations. This prime may change the sizes of the mobile spaces, which have not yet been fixed; use the growth of §3 only afterwards. This switch preserves the other entries of the marked row by the same comparison or because the other primitives may be taken to descend. These steps do not lose irreducibility of the first-digit algebra: on $G_L$ the only changes of first digits are scalar, and the algebra already contains the diagonal identity. The argument applies to all sign-negative involution lifts of these Sylow groups, including the independent sign.

## 10. The remaining representation condition

It suffices that $M$ be irreducible for the linear action of $G$ and all the self-adjoint first digits on $G_L$. Its commuting division ring is a finite field whose degree divides five. Degree five is impossible when a nontrivial three-group acts faithfully, as the linear group of a one-dimensional space over that field has order prime to three. Thus the representation is absolutely irreducible and generates the full matrix algebra. The same holds in the other grade; they cannot be isomorphic because their determinants differ on the negative sign (dimension five). The simultaneous algebra is consequently the product, by the elementary density theorem or the two distinct maximal two-sided kernels.

The following finite tests are equivalent to this irreducibility for the indicated Sylows. Use $h,e_1,e_2,e_3,z$ as in fano-independent. Put $u=e_1+e_2+e_3$.
* For $P,B,C_9$, exclude stability of each of $\langle z\rangle$ and $\langle z,u\rangle$ under the combined action. Indeed $g=r_{(1,0,0)}p$ acts by a single length-five block, so the only invariant subspaces form its full flag, with bottom terms as displayed. Closure under adjoints pairs dimensions one and four, two and three.
* For $H$, exclude stability of every line in $D=\langle z,u\rangle$ and of $D$ itself. In fact $D=M^H$ is totally isotropic. Any invariant subspace of dimension at most two lies in $D$. For a vector with nonzero pole the rotation differences modulo $z$ already give the two-dimensional augmentation plane in the middle, in addition to the original vector. A vector of pole zero whose middle part is not constant has differences giving $z$ by the augmentation rotations and a nonzero independent middle direction by $p-1$ (the latter is nilpotent, so that direction is independent of the given middle vector). Thus it too generates a space of dimension at least three. Again larger proper invariant subspaces are detected by adjoints.

This leaves precisely these possibly stable lower directions in these Sylows. There is no assumption in this note that every actual Fano fivefold has a large first-digit image. The argument does not apply without further work when the indicated representation test fails.

