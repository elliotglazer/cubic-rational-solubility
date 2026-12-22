# First stage of direct specialization. An actual branch lift with prescribed local entries

This is a proposed replacement for the norm-plane part of the reversed construction, in the exceptional case $d=-2,\ U=-9,\ h=0$. It uses [C08/branch.md](../C08/branch.md), [C08/spin.md](../C08/spin.md), [C27/fixedbranch.md](../C27/fixedbranch.md), [C06/postspin.md](../C06/postspin.md) and the standing geometric and finiteness assumptions. It does **not** require a cubic prime theorem or impose global norm-plane representatives on $c$. Instead $M$ and the exchanged curves are to be chosen **after** solving the branch. Their simultaneous arithmetic is a separate step.

## 1. Inputs and conclusion

Use $k$ totally imaginary with $K=k(\zeta)$ quadratic. Sign classes are $H^1(k,\mu_3)$, ordinary ones $H^1(k,\mathbf F_3)$. Assume an equal number $f\ge1$ of rational completions above three and of completions $F_0=\mathbf Q_3(\sqrt[3]3)$, with no others above three. For descent one may take $3\nmid f$, so $[k:\mathbf Q]=4f$ is prime to three. Let $w,\gamma$ be independent fixed ordinary classes. Put
$$
             z=(-w,-\gamma),\qquad C=\langle w,\gamma\rangle .
$$
Use the local profiles of the reversed branch as follows.

* Above three $c=\gamma=0$ as local classes, and the actual local lift of $z$ may have $p=q=0$ by the triple $Z_i=i^2Y$ of [C08/donor.md](../C08/donor.md) and [C27/fixedbranch.md](../C27/fixedbranch.md). Fix these local identifications, using the local cube roots of $c$ over the nonsplit base completions.
* At a finite list of other places prescribe the local classes of $c$, taking all ramification of $w,\gamma$ into the list. Use only split ramification of $c$ at this step. Require $z$ in the ordinary branch condition, and $\gamma$ in the ordinary scalar condition for $E(\pm c)$. At unramified good places take the usual unramified conditions. At a non-three ramified split place the scalar condition and the pure first branch condition are the line of $c$ in both signs. The full branch plane is spanned by $(c,0),(U,c)$ over the split field. This follows from the two torsion columns and local dimension two. For example the old non-three profiles in [C07/result.md](result.md) §4.3 and the fixed-$\gamma$ choices of C08 have this form.
* Include a split place $r$ with $w\ne0$ unramified, $U=-w$, and $\gamma=-c$ ramified. This site will be used twice. It excludes $w$ from the ordinary scalar group and permits cancellation of an arbitrary pairing with $w$ by a multiple of $c$ there. The construction of such additional sites uses independent frame classes, as in [C27/fixedbranch.md](../C27/fixedbranch.md) §4.

Extra split sites used below have $u=U=w=\gamma=0$, and one final inert prime at which $c$ ramifies has the same zero readings. The assertion is that one can realize these local conditions with
$$
  X_e=\langle c\rangle,\quad Y_e=\langle\gamma\rangle,\qquad
  z\text{ Kummer on }B,\qquad
  (-w,-\gamma;p,q)\text{ an actual global second lift},             \tag{1}
$$
and $p=0$ in the fixed local comparisons at **all** places over three. Here $X_e,Y_e$ are the common scalar groups at $E(c),E(-c)$, and the second lift is on $B^\chi[3]$ with
$$
           dp=c\cup w+U\cup\gamma,\qquad dq=c\cup\gamma.           \tag{2}
$$
As usual an actual second lift means the cocycle is the boundary of a rational point under three, with the specified top. No prescribed unpaired or exchanged global point enters (1).

## 2. Preparing the private changes and the sign tests

First choose a large integer $N$, to be specified in §6 solely in terms of $2f$. Take private split primes $p_i$, sign classes $d_i$ and raw changes
$$
       d\pi_i^w=d_i\cup w,\qquad d\pi_i^\gamma=d_i\cup\gamma,
                               \qquad 1\le i\le N .
$$
They have the following normalization, which is simpler than [affine.md](affine.md) §4 since no further mixed readings are required at the $p_i$.

Use $E=L_wL_\gamma$. At each step choose $p_i$ split in $EK$ and in the entire conjugate-stable ray field of $E$ of a sufficiently deep modulus at the initial old sites and all earlier private sites. Impose splitting on $u,U$ and the fields of earlier $d_j,\pi_j^w,\pi_j^\gamma$. All conditions are simultaneous splitting in fixed finite extensions at that step, so use Chebotarev, taking distinct residue characteristics. A prime of $E$ over $p_i$ has a generator $\alpha_i$ arbitrarily near one on the old set and at earlier $p_j$. Take $d_i=N_{E/k}\alpha_i$. Its valuation is one at $p_i$ and zero elsewhere. It is trivial locally at the initial old and all other private places. Use the weighted primitive on the three embeddings of each intermediate norm, as in C08/spin. More explicitly for the character $\tau=w,\gamma$ take the three conjugate components of $N_{E/L_\tau}\alpha_i$ with cube roots whose product is the chosen root of $d_i$. If $A_m$ are their Kummer exponents on the permutation module indexed by $m\mapsto m+\tau_g$ with the sign twist, put
$$
       \Pi=\sum m A_m,\qquad
       \pi_i^\tau=\Pi-\tau d_i .
$$
Then $d\Pi=-\tau\cup d_i$, giving the stated differential. At old places the near-one components give precisely the transport $j_i\tau$ over $K$ from the local root offset $j_i$, as in [affine.md](affine.md) §§2,5. At every other $p_j$ these changes are zero, and away from the old list and own prime they are unramified.

Take the primitives $D_{ij},B_{ij}$ of [C06/postspin.md](../C06/postspin.md) (AF1) now. The local obstruction calculation there applies because of the preceding normalization. Include every additional ramified prime of these cochains in a fixed set $S$. The sign tests below are to vanish at all of these extra places, all $p_i$ and all original sites except their prescribed entries.

Use the local rational three-adic sign quotients
$$
     P_X(\mathbf Q_3)/X_e(\mathbf Q_3)=H^1(\mathbf Q_3,\mu_3)
$$
of dimension two each. Take the $2f$ standard basis vectors across those completions. For every vector add a multiple of $c$ at $r$ cancelling its sum of local pairings with $w$. This is possible because $w$ is a nonzero unramified character there and $c$ ramifies. The vector still pairs trivially with $\gamma$ because $\gamma=0$ at three and $\gamma=-c$ at $r$. All prescribed entries are in the pure first sign branch group.

Globalize each vector to a sign $a$ with one private split prime $q_a$ of valuation one, as in C06/postspin §§2–4. In particular require $w=\gamma=u=U=d_i=0$ there and zero among earlier sign tests. The abelian ray prescription of the generator is compatible with the two ordinary conditions by the cancellation just made. For the quadratic splitting and sign conditions one can use a ray quotient of 3-power order, or raise a generator with the prescribed cube data to a fourth power when clearing the quadratic part. More explicitly the elementary sign extension over $K$ has the inversion action and is disjoint, over $K$, from the abelian ray of $k$. For prescribing a single split support one may work with the ordinary 3-primary ray quotient and clear the remaining prime-to-three ideal-class and ray orders by an exponent one modulo three. The valuation at $q_a$ is then one modulo three, as required. The same device will be used at the inert terminal with the opposite quadratic choice.

Set $\pi_i^w,\pi_i^\gamma$ zero on the new Frobenius. Prescribe $D_{ij},B_{ij}$ there to implement **arbitrary specified mixed coefficients** for the test $a$, as in (AF3)–(AF4). The commutators there use only the independent $d_i,w,\gamma$ and preserve the generator ray over $k$. They are available here without any further nonabelian ray conditions. Require the new signs zero on the supporting primes of earlier ones and include each of these primes in $S$. Give $c$ the local ramified line of $a$ at $q_a$. The other signs are zero there. The space $\mathcal X$ of these $2f$ global signs now has the required full set of rational localizations. Except for localizations at $r$ and the private supports, it is zero away from those rational places on the prescribed set.

## 3. The common scalar ranks

Before the final inert prime use unramified conditions at the $p_i$, prescribing the local class $c_*(p_i)$ to be nonzero unramified. The scalar and pure first dimensions at the places above three are, in the notation of C27/fixedbranch,
$$
\begin{array}{c|rrrr}
 &X_e&Y_e&P_X&P_Y\\\hline
 \mathbf Q_3&0&2&2&2\\
 F_0&2&2&2&4 .
\end{array}
$$
All split ramification away from three replaces an unramified line by a ramified line, so the initial sign-minus-ordinary scalar index is $-1-f/2+f/2=-1$. The ordinary group contains $\gamma$, and $w$ is excluded by $r$.

For the sign exclusions, put the $d_i,\mathcal X,u,U$ on a protected list. No nonzero $d_i$ coefficient in a qualifying combination is possible by private ramification at its inactive $p_i$. One can require the whole span of $u,U$ to be excluded at earlier places where every $a$ vanishes, or add two good split sites with $w=\gamma=0$, independent $u,U$ evaluations and ramified $c$ to exclude the two sign coefficients. The latter option must respect the intended later local conditions on $M$. An alternative for independent $u,U$, using **only** sites already of the desired types, is given in the next paragraph. Once the $u,U$ coefficients are excluded, the rational localizations exclude every nonzero $\mathcal X$ combination.

In fact choose one split site with $w=\gamma=u=0,\ U\ne0$ unramified and $c$ ramified, with all the $a$'s zero there. Choose it before §2 if preferred. It kills the $U$ coefficient. At $r$ require $u=w\ne0$ as in the ordinary type $r$ model. Since the $a$'s there are on the $c$-line, $r$ kills the $u$ coefficient. For the extra site choose $M=c$ later, so the exchanged labels both equal $c$, the companion is $c$, and the omitted axis has zero top. The opposite paired line and the omitted line $c+U$ span the sign plane, permitting the lower match there. This proves the requisite sign exclusion without any restriction on the rational entries of the $a$'s.

Cut the scalar groups by ordinary split switches with $u=U=w=\gamma=0$ and all the $a,d_i,\pi_i^\tau$ zero there. When the sign dimension is positive the two old groups each have an element outside the protected lists, by the intersections just computed and the index. Require a nonzero evaluation on one such class of each sign. The two evaluations are independent by the split eigenspaces. The extra zero requirements on the $\pi_i^\tau$ can be met by the elementary commutators of C06/postspin §3, without changing any first readings. A ramified line now removes one dimension on each side, with no new inertia by reciprocity against the evaluated opposite old element. Continue to
$$
               X_e=0,\qquad Y_e=\langle\gamma\rangle .             \tag{3}
$$
The pure first signs $\mathcal X$ are retained. Include all switches in $S$.

Choose a global $c_*$ realizing the prescribed classes and unramified elsewhere except for one new inert prime $l$, of valuation one modulo three there. The 3-primary generator ray construction above allows the inert choice. The evaluations of $w,\gamma$ at $l$ are **automatically zero**. Indeed the old products with $\gamma$ are zero locally by the scalar condition; the old products with $w$ sum to zero by $c\cup w+U\cup\gamma=0$ locally and reciprocity for the global $U,\gamma$. The inert sign space has no unramified direction. Thus $c_*$ ramifies at $l$, its scalar sign condition is full and its ordinary condition zero. The index increases by one, and (3) becomes the scalar part of (1) by the torsion class $c_*$. At this site the two branch sign axes are full and the ordinary group is zero by restriction to the split quadratic field and the two independent torsion columns. In particular an unramified sign test at $l$ is zero.

The same ranks hold for $c_x=c_*+\sum x_i d_i$ with Boolean coordinates $x_i$. At a switched $p_i$ the line of $c_*+d_i$ is transverse to $d_i$ and $u=U=w=\gamma=0$. Pairing an admissible ordinary class with $d_i$ forces its local value to be zero there since all other symbols vanish. In this assertion the inert $l$ has $d_i=0$, and all other ramified sites have the prescribed trivializations. This proves the ordinary claim; the index and the new torsion direction prove the sign claim. The old $\mathcal X$ still qualifies everywhere.

## 4. The lower conditions and a free final Frobenius

First vary only the inert terminal $l$ and the resulting class $c_*$, keeping all of the prescribed local classes and every $\mathcal X$ test. At all places choose local actual second lifts of $z$ and at three choose $p_v=0$ as in §1. Allow the full opposite branch modification $X_{B,v}$ away from three and require the modification to have first coordinate zero above three. Its anti-diagonal annihilator $D_v$ is
$$
   D_v=W_{B,v}\quad(v\nmid3),\qquad
   D_v=W_{B,v}+(0,H^1(k_v,\mathbf F_3))\quad(v\mid3).
$$
Put $\mathcal D=\{(r_1,t):(r_1,t)_v\in D_v\}$. This contains $Y_B$. All tests are unramified off $S$ since they vanish at $l$. Their evaluations there are determined by the local classes on $S$, by reciprocity with $c_*$. Thus $\mathcal D$ is fixed. In particular one can first choose any terminal to define it. At an inactive $p_i$ both evaluations vanish by reciprocity with $d_i$, since the tests are unramified there and the sign ramifies there alone. The same reciprocity proof as in §3 shows that both entries still vanish after activation. Thus this fixed test description applies to every Boolean change.

For global solutions $p,q$ of (2) form
$$
        \mathcal P(r_1,t)=
        \sum_v\operatorname{inv}_v\{t\cup(p-p_v)+r_1\cup(q-q_v)\}.
                                                                    \tag{4}
$$
Global solutions exist by the local solutions and Brauer injectivity. The Poitou–Tate argument of reverselower:obstruction, with the modified conditions just stated, proves that (4) vanishes precisely when the global second Selmer lift can be required to have the specified $p_v$ at three. Its restriction to $Y_B$ is the usual primary row of $z$, up to a unit. The use of a literal first entry rather than a class at three is harmless. With the chosen local trivialization of $c$ one uses the same top cocycle at each comparison, and the permitted second changes are exactly the opposite Kummer cocycles. A local coboundary in the remaining difference can be removed as in reverselower. In the present computation the required equality at three is equality of the first **cohomology classes** after this normalization.

For each test $a=(r_1,t)$ choose an **ordinary** primitive
$$
                   dR_a=t\cup w+r_1\cup\gamma .                    \tag{5}
$$
The obstruction to (5) vanishes. At split places away from three it is zero by the anti-diagonal isotropy of $W_B$ with $z$ after identifying the two signs. At nonsplit places $H^2(k_v,\mathbf F_3)=0$ by local duality since $\mu_3(k_v)=0$. This includes every place above three. The global assertion follows by restriction to $K$, the Brauer local-global sequence there, and corestriction of degree two. Choose the primitives linearly on a basis and put their extra ramification into the fixed support, retaining unramified profiles for $c$ there. At any additional sites needed for a comparison keep $c$ in the original local class. One can first choose a reference $c_*$ after these primitives are fixed, since the test space was already determined by the initial ray, and refine its ray before the next variation.

Here is the exact comparison. Take two terminals $l,l'$, outside the ramification of the primitives, with the same ray data, and use $s=c_*'-c_*$. There are global signs **as cochains** $P,Q$ with
$$
                    dP=s\cup w,\qquad dQ=s\cup\gamma
$$
by subtracting the two global solutions. In inhomogeneous cochains the expression
$$
        t\cup P+r_1\cup Q-(ts)\cup w-(r_1s)\cup\gamma+s\cup R_a       \tag{6}
$$
is closed. Here $ts,r_1s$ are pointwise products. Indeed $d(ts)=-t\cup s-s\cup t$, so the first and third terms together have differential $s\cup t\cup w$; the other two supply $s\cup r_1\cup\gamma$, cancelled by the last. Apply global reciprocity. At old sites use restriction to $K$ and the identical local class of $c$. The changed local actual entries are $j(w,\gamma)$ for the root transport, with $s=0$ as a local cocycle over $K$. The sum of their symbols is zero by the local vanishing in (5). At the nonsplit three-adic places the prescribed $p_v=0$ is understood with the local $k_v$-root; with another embedding the comparison acquires just that same transport. At good sites away from the two terminals and the fixed support, subtract the unramified comparison of local actual lifts. Every extra term in (6) then has unramified invariant zero. At $l,l'$, the tests and $w,\gamma$ vanish; only the last term contributes. Thus up to a common nonzero scalar
$$
            \mathcal P'(a)-\mathcal P(a)
                 =R_a(\operatorname{Frob}_{l'})
                            -R_a(\operatorname{Frob}_{l}) .        \tag{7}
$$
The two valuations were chosen one modulo three, and the Frobenius convention is fixed throughout. The readings in (7) are well defined, because the first ordinary characters in (5) vanish there.

These differences can be assigned arbitrarily on $\mathcal D/(\mathcal D\cap C^2)$. In the ordinary first-level space of characters, the kernel on $\mathcal D$ of
$$
       (r_1,t)\longmapsto t\wedge w+r_1\wedge\gamma               \tag{8}
$$
is contained in $C^2$ by independence of $w,\gamma$, projecting to the tensor of the quotient by $C$ with $C$. The old type $r$ site gives
$$
                 \mathcal D\cap C^2=\langle z,(\gamma,0)\rangle .
$$
Indeed the plane there is spanned by $(c,0),(U,c)$, with $U=-w,\ c=-\gamma$, so the second coordinate has no $w$ part and the first $w$ coefficient is tied to its $\gamma$ part in the second coordinate. Both displayed vectors are admissible everywhere. Both lie in the kernel of (8). All determinant functionals on (8) arise from actual commutators. Over $K$ take elements with any two specified sets of readings on a basis of the ordinary character space involved in (5), possible by degree two and the independence of its basis. Their commutator has the corresponding alternating determinant readings on the $R_a$ by (5), up to the fixed sign. These generate the dual of the exterior square. Multiplying an admissible inert Frobenius by these commutators preserves the quadratic choice and the whole abelian generator ray over $k$. The readings add linearly by (5). Chebotarev thus supplies the new inert prime while retaining all the previously prescribed local data.

There is no missing constant condition. The row on $z$ is zero by alternation. The pure ordinary $(\gamma,0)$ is Kummer. Indeed the scalar sign group is generated by the torsion label $c_*$, so its kernel on Sha is zero. The ordinary scalar group has dimension one and its kernel on Sha has even dimension by adjointness and the square orders of the finite 3-primary groups, hence is zero. The CM embedding of either scalar factor maps its rational first-kernel direction to $e_1$ and intertwines the differences up to a sign, as in C27/fixedbranch §3. This proves the second automatic zero. Equation (7) now gives a terminal and a global solution of (2) which is second Selmer and has the required first lower entries at three.

## 5. The two primary pairings

The pure first sign and ordinary global branch groups $X_1,Y_1$ satisfy
$$
    X_1=\mathcal X+\langle c_*\rangle,\quad \dim Y_1=2f+1 .
$$
Indeed the projections differ from the common scalar conditions only by the two extra sign dimensions at each rational place and the two extra ordinary dimensions at each cubic place. Their global annihilator groups are contained in the corresponding opposite scalar groups and contain $\gamma$ and $c_*$, respectively, by the top $z$ and the torsion $(U,c_*)$. Here the vanishing at three is also direct. Thus the index formula gives the dimensions, and the explicit $\mathcal X$ has the full sign localization quotient. The same argument shows that
$$
 \begin{split}
       X_1/\langle c_*\rangle&\longrightarrow
            \bigoplus_{\mathbf Q_3} P_X/X_e,\\
       Y_1/\langle\gamma\rangle&\longrightarrow
            \bigoplus_{F_0} P_Y/Y_e
 \end{split}
$$
are isomorphisms. The kernels are the corresponding scalar groups and the dimensions agree. By C08/branch the primary pairings on the pure groups are sums of local alternating forms with precisely these scalar radicals. Consequently their ranks are $2f$ on both sides. The second projection bounds give
$$
   X_B=(X_1,0)+\langle(U,c_*)\rangle,\qquad
   Y_B=(Y_1,0)+\langle z\rangle .
$$
On the sign side the two torsion columns leave a kernel on Sha of dimension at most $2f$. Its primary rank gives the opposite inequality, and the full Cassels–Tate form restricts nondegenerately to this kernel. On the ordinary side the known Kummer direction $(\gamma,0)$ leaves dimension at most $2f+1$, and the primary rank gives at least $2f$. Its parity is even by adjointness and the square orders of the two finite 3-primary Sha groups. Therefore its dimension is $2f$, and its primary radical equals the Kummer subspace. By (4), $z$ is Kummer. These conclusions concern the first-stage branch and do not yet make the chosen second lift actual.

## 6. The mixed correction

For every Boolean $x$, use the global solution obtained for $c_*$ plus the raw changes $\sum x_i(\pi_i^w,\pi_i^\gamma)$. At $p_i$ with $x_i=1$, correct the two entries separately by multiples of $d_i$ to place them on the common line $c_*+d_i$, which is transverse to $d_i$. The local top is zero there. At the other private places these changes are zero. At all the fixed split switches and sign supports the raw changes are also zero by prescription. The earlier original local data compare by root transport. At the inert terminal there is no obstruction on the sign entries, and at other good places all changes are unramified. Thus this gives second Selmer lifts with identical prescribed comparison at three. The corrections have coefficients fixed independently in each direction since no other direction changes at that prime. The scalar and primary arguments of §§3,5 apply separately at each vertex. In particular $z$ is Kummer at each one.

The remaining obstruction on $a\in\mathcal X$ is the functional of C08/spin (1)–(2) using the ordinary third cochain with
$$
 d b=-\operatorname{carry}(\gamma)-\xi\cup\gamma
                -c_x^2\cup\gamma-c_x\cup q_x .
$$
Its mixed differences on the Boolean cube are exactly those of C06/postspin. To check the support hypotheses, at a $p_i$ and at the inert terminal each $a$ is zero. At old places the local second changes are the root transports just used. At its own $q_a$ the raw readings are zero, with $w=\gamma=0$ and the same local solution available. Other new switches have $a=0$. All additional ramification of $D_{ij},B_{ij}$ was included before choosing the tests. Elsewhere the comparison has unramified invariant zero. Hence (AF4) prescribes **every** mixed coefficient, cancelling the unknown correction multiples of $d_i$. The affine part is unrestricted and may depend on the terminal chosen in §4. In particular these choices can indeed be made in §2, before that terminal is known.

By [postlower.md](postlower.md) §5 with the full Boolean set there are, for all sufficiently large $N$ depending only on $2f$, mixed coefficients ensuring that every affine perturbation has a simultaneous zero in the $2f$ tests. Use such coefficients in §2. At one vertex the third row vanishes on the entire opposite Sha kernel. The class of the chosen second lift lies in this kernel since $z$ is Kummer. Nondegeneracy of the full pairing on the kernel, proved in §5, therefore makes this lift actual. This proves (1) under the stated inputs.

The local effect of this choice is worth recording. At a new split $c$-ramified site with $U=u=w=\gamma=0$, the actual first lower entry is on the line of $c$, since the top is zero. Choosing $M=c$ there permits correction by a paired torsion column. At a good new split $M$-ramified site with $c=w=\gamma=0$, $p$ is an unramified character. When $U=0$ and one needs $p=0$, it can be prescribed by Chebotarev using the sign commutator of $c,w$ in (2), independently of any ordinary commutator prescriptions and the first-level readings. Indeed use the $c$-direction with $U=0$ and the $w$-direction with $\gamma=0$; $c$ is independent of $U$ by its inert terminal ramification. At a nonsplit good terminal for $M$ an unramified sign is zero. The remaining global rank, lower and actual-lift assertions for $M$ are not part of this first-stage proof.
