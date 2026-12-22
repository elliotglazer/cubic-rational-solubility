# Removing the permutation discrepancy on the stable three-layer line

22 December 2026. Argument for review. This supplements [fano-coupled-permutation.md](fano-coupled-permutation.md). The point here is to dispense with its extra self-adjoint lift hypothesis, in the complementary case to [fano-coupled-third.md](fano-coupled-third.md).

## 1. Scope

Keep the full Sylow, one of its four signs, the full middle algebra and the integral line stable modulo $\lambda^3$ with the nonsplit third arrow. Retain all the other geometric, local and global arithmetic, finiteness and interpolation inputs of those notes. Assume the outer discrepancy $\nu$ in fano-coupled-third §1 is zero on $G_L$, where $L/k$ cuts out the sign and line action. Then the rational-point conclusion still follows.

Unlike fano-secondary-brauer, the argument for the exceptional pairing here does not need its value to be zero for *every* twist. It prepares three variants, with an independent scalar adjustment, before the large-prime operations. Either one already succeeds by another branch of the argument or the three values of the exceptional pairing differ by all three scalars.

## 2. What remains of the discrepancy

Write $T=\chi T_3(J)$ with its specified Hermitian form and use the lift $z$ of fano-coupled-third. Initially put $\Pi(x)=H(x,z)z$ in the linear-first convention. It is self-adjoint, induces $N$ on the two-layer module in a Witt basis constant to this precision, and has
$$
         R(g)\Pi R(g)^{-1}-\Pi
                  \equiv \lambda^2\delta(g)N\pmod{\lambda^3}.
$$
Indeed the transform modulo $\lambda^3$ is multiplication of $\Pi$ by the norm of the scalar of $R(g)$ on the lifted line divided by the similitude factor. This is the ratio of the scalars on the line and its dual top quotient. It is one modulo $\lambda^2$. Thus $\delta$ is an ordinary additive character, invariant under every scalar twist. It restricts to $\nu$ on $G_L$. By hypothesis it factors through $\Gamma=P\rtimes\langle s\rangle$.

On the rotations, a character of $\Gamma$ is a multiple of the sum of coordinates by cyclic invariance. This is possible only for $\epsilon\alpha(s)=1$ in the sign notation. In this case the self-adjoint residual map
$$
                  z\otimes u^\flat+u\otimes z^\flat,\qquad
                            u=e_1+e_2+e_3 ,
$$
is fixed by the permutation and by $s$, and its discrepancy on $r_v$ is $-2(\sum v_j)N$. Add an appropriate multiple of $\lambda^2$ times a self-adjoint lift of the map to $\Pi$ to remove the rotation character. If the remaining character is zero, the preceding note applies. Otherwise $\alpha=1$ and we are in the case
$$
         C(g)=R(g)\Pi R(g)^{-1}-\Pi
                 =\lambda^2 d\,p(g)N+\lambda^3 D(g)
                           \pmod{\lambda^4},                    \tag{1}
$$
where $d\ne0$ is a constant and $p$ is the top character of $\eta$. Use the same constant matrix representing $N$ modulo $\lambda^2$ in (1). The cochain $D$ is fixed independently of the scalar twist, as is the entire discrepancy $C$.

The sole needed change in fano-coupled-permutation is in the exceptional case of its §7 with $\theta'=\theta$, $X_\theta=NX_\eta$. In the computation involving $X_\omega$, the new $\lambda^2 d pN$ term vanishes against its two-layer lower lift by self-adjointness and $N X_\omega=0$. Thus that quadratic statement remains correct. For the pair involving $X_\eta,NX_\eta$ the absence of mixed quadratic terms only required equivariance modulo $\lambda^2$, as in fano-grid-third §6. It is the *constant* value of this pair which we have to control. In all other cases of that note the same proof works, without requiring a predetermined constant.

## 3. A primitive through the cyclotomic correction

All the following cochain calculations may be made after restriction to $K=k(\mu_3)$. The invariant of the original three-primary value is multiplied by two, harmless for vanishing. We continue to choose the twists and solve the Selmer problems over $k$. This restriction is only for the comparison of exceptional values.

Let $c:G_k\to\mathbf F_3$ be given by the action $1+3c$ on $\mu_9\otimes\chi$. Let $P_9$ be a cocycle with these coefficients reducing to $p$ modulo three. It exists: over $K$ this is Kummer surjectivity for $9$ to $3$, and corestriction followed by multiplication by the inverse of $[K:k]$ modulo three lifts the original class. The reduction agrees literally since $p$ is a character with trivial coefficient. Write
$$
               P_9=\widehat p+3u_9,\qquad q=-p^2/2 ,
$$
using the representatives $0,\pm1$ for the hat and pointwise products except when $\cup$ is written. Thus $u_9$ restricts to an additive character on $\ker p$. The cocycle and carry identities give
$$
         d q=p\cup p,\qquad
         q\cup p+p\cup q=c\cup p+d u_9 .                       \tag{2}
$$
In fact the carry $(\widehat p(g)+\widehat p(h)-\widehat p(gh))/3$ modulo three is $-(q\cup p+p\cup q)(g,h)$, by the two equal nonzero pairs.

Write $a$ for the first outside scalar digit of the chosen twist and $p+\lambda b$ for the top component of the two-layer lift $X$ of $\eta$ with the literal original residual cocycle. In this section restrict the formulas to $G_K$, so
$$
                d b=-a\cup p,\qquad b'=b-pa,\qquad
                d b'=p\cup a .
$$
The characters $a$ and $b$ as cochain coordinates over $k$ have the extra sign in their first digit; $b$ need not be a cocycle.

Put $\mathcal F(W)=\tfrac12 E_9(W\cup\Pi W)$ using additive notation and the conventions of fano-secondary-brauer §§1–2. On a four-layer cocycle $W$ reducing to $X$, the discrepancy in its differential is
$$
                       -\tfrac12 E_9(W\cup C\cup W).
$$
The same expression supplies the discrepancy term for a cochain lift of $X$. By (1) this is
$$
                   D_0+\kappa \big(
              p\cup p\cup b-b'\cup p\cup p+p\cup(pa)\cup p
                                  \big),                       \tag{3}
$$
where $D_0$ depends only on the fixed data and residual $\eta$, and $\kappa$ is a nonzero constant in the order-three target. To check the part depending on $a,b$, transportation of the second top value to the first frame gives at a triple $g,h,j$ the expression
$$
 p(h)\{p(g)[b(j)+(a(g)+a(h))p(j)]-b(g)p(j)\}.
$$
This uses the alternating form on two layers, with opposite signs on the two orders of the scalar and its next digit. The first-digit action commutes with $N$, and the remaining $\lambda^3$ term of (1) pairs only with the residual cocycles. This proves (3) up to the common convention of sign.

Here is an explicit primitive for the variable part:
$$
 \begin{split}
 S(a,b)={}&q\cup b+b'\cup q+(qa)\cup p+(pa)\cup q\\
          &-(ac)\cup p-c\cup b-a\cup u_9 .
 \end{split}                                                    \tag{4}
$$
Indeed the derivative of the first two terms is $p\cup p\cup b-b'\cup p\cup p+q\cup a\cup p+p\cup a\cup q$. Using $d(pa)=-p\cup a-a\cup p$ and expanding $d(qa)$, the next two derivatives give $(p\cup(pa)\cup p)-q\cup a\cup p-p\cup a\cup q-a\cup(q\cup p+p\cup q)$. The last three give $a\cup(c\cup p+d u_9)$ by $db=-a\cup p$. Now apply (2).

The fixed part $D_0$ is a cocycle, by (3) and the cocycle law modulo $\lambda^2$ (the error of a lift is already divisible by $\lambda^2$). For this verification it suffices to have one actual two-layer lift. Alternatively take a continuous cochain lifting the residual cocycle, compute the fixed part at the level of the action, and use the stated verification whenever the exceptional case arises. Choose a global primitive $B_0$ of $D_0$ on $K$ by cohomological dimension at three. The fixed expression $D_0$ is unramified away from a fixed finite set. When necessary the primitive can be allowed finitely many additional places, since it cancels out of the comparison.

For any twist with $X,NX$ both Selmer, choose local four-layer Kummer cocycles $W_v$ agreeing with $X$ on reduction. By the calculation of fano-secondary-brauer (3), the sum of the invariants of
$$
                 \mathcal F(W_v)-B_0-\kappa S(a,b)               \tag{5}
$$
computes the exceptional pairing over $K$ up to a fixed sign. In that calculation the equivariance of $\Pi$ on two layers is enough for the two defect terms: each derivative there is divisible by $\lambda^2$. The discrepancy term is now exactly (3), removed by (4) and $B_0$. The expressions to which we apply local invariants in (5) are cocycles.

At a fresh good place split in $L$ the residual $\eta$ and $p$ are literally zero. At one of nonzero scalar valuation, $X$ is a local coboundary by the scalar inertia argument, so take $W_v=dU$. Integration by parts in $\mathcal F(dU)$ leaves only a term using $C$ against $dU$. Here $C$ is divisible by $\lambda^3$ and $dU\bmod\lambda=0$, so this vanishes. The variable local correction in (5) is therefore
$$
                    \kappa(c\cup b+a\cup u_9) .                  \tag{6}
$$
At the same place for an unramified twist this conclusion holds on invariants as well: the local Kummer lifts and the two terms of (6) are unramified. Thus (6) computes the difference on any such sites upon ignoring the fixed primitive.

## 4. Preparing three variants

Choose the ordinary initial twist by the Fano and Brauer construction over $k$, after its disjoint initial extension as necessary. Denote the resulting parameter here by $t_0$, including the axis, scalar and parity sites. Keep those three kinds of sites ordinary, as in the preceding note. For the split scalar site and the two-power parity site require also $c=u_9=0$ on the local group. This follows by choosing Frobenius of order one or two on the further finite data, including $P_9$ and $c$. At the axis sites $p=0$. We will not need to kill $c$ there.

Except for these specified auxiliary sites include in a fixed pointed set every prime of bad reduction, all primes over three, all ramification of the fixed finite data including $P_9$, and the support of the initial twist modulo cubes. At a pointed place choose any actual local Kummer lift of $\eta$ with its literal residual cocycle. The old adelic points are needed in the other steps of the argument, but here it suffices that these particular lifts are locally Kummer. Another good pointed site will be added below. Impose these lifted local conditions, with the specified transports below, in the case $(*)$ as in fano-coupled-permutation §2. The proof there works for any such local Kummer choices: their tests on ordinary classes are unchanged. In particular no protected axis is relaxed.

Let $k_p/k$ be the cyclic cubic field of $p$. For a scalar change of first digit $\tau$ we will use a companion function $e$ satisfying
$$
                   de=-\tau\cup p .
$$
The column
$$
              \binom{e-p\tau}{\tau}
        \quad\text{has action}\quad
          \chi(g)\begin{pmatrix}1&-p(g)\\0&1\end{pmatrix}       \tag{7}
$$
and the condition says exactly that it is a cocycle on this module. It is useful to produce it by corestriction from a field on which $p=0$, putting a scalar Kummer class in the second coordinate. The first coordinate is then zero on inertia at a newly ramified distinguished split place with label one. At a place of zero local cohomology on (7) the column has the form $d(s_v,r_v)$, hence over $K$ one has $\tau=0$ and $e=-p r_v$ there.

Choose a new unramified good place $v_*$, with Frobenius in $\Gamma$ a positive permutation of order three and $p(\sigma)=1$. Here choose a lift $\sigma$ in its decomposition group mapping to local reciprocity of a uniformizer, using the compatible arithmetic Frobenius convention. The place is inert in $k_p$, and we add $v_*$ to the pointed set with an unramified Kummer lift. There exists a new split place $q_*$ of $k$ and a Kummer class $\xi$ over $k_p$ with the following properties:

* There is one place over $q_*$ with valuation one, and the valuation at every other new place is zero modulo three. The chosen Frobenius on the prescribed finite data is $\sigma^{-3}$.
* At the old places above $k$, its local classes are zero except at the place over $v_*$. There the class is the restriction of the chosen uniformizer of $k_{v_*}$.

To see this take the elementary ray quotient of $k_p$ at the finite old set, including the place over $v_*$. The local Artin image of that uniformizer over $k_p$ is the transfer of $\sigma$, namely $\sigma^3$ because this is an unramified extension of degree three. Choose $q_*$ with a distinguished place whose Frobenius is $\sigma^{-3}$ in the joint finite data, including the normal closure of the ray field. Chebotarev gives this choice, and $q_*$ is split in $L$ because the image of $\sigma$ there has order three. The uniformizer idèles at the two places now have product zero in the ray quotient. Unwinding gives precisely the class $\xi$. In particular this does not use a Frobenius specification at an old ramified place in lieu of its Artin image.

Apply the construction (7) to $\xi$ over $k_p$. Its old localization is zero also at $v_*$: the restriction of a scalar tensored with the second basis vector, on corestriction, gives the scalar times the trace of that vector in the two-dimensional unipotent representation. This trace is zero since $1+\sigma+\sigma^2=(\sigma-1)^2=0$ on that representation (the scalar character is placed on the Kummer class). At $q_*$ the first coordinate is unramified, using the specified place as the identity label. The second coordinate has residue one. Finally
$$
              c(\sigma^{-3})=0,\qquad u_9(\sigma^{-3})=-1,       \tag{8}
$$
since $(1+(1+3c(\sigma))+(1+3c(\sigma))^2)P_9(\sigma)=3\bmod9$. The choice of Frobenius normalizations can reverse the nonzero residue, which is immaterial.

Make three initial variants by adding $j=0,1,-1$ times this column, twisting by its second scalar component, with the chosen first-digit normalization. Each remains a valid initial twist. At $q_*$ the line data are trivial and the condition for $\eta$ holds, and all other changes are locally cubic at the old places. The extra support is an allowed place in the Brauer tests. The difference of the two ordinary dimensions has unchanged parity since the site is split. Include $q_*$ among fixed old sites in subsequent interpolation, with the ordinary local condition. From now on the growth, marker preparation and terminal commutator operations of fano-coupled-permutation can be carried out independently in each variant, excluding the finite initial sites from their supports.

## 5. The trace check for the later twists

For each of the later operations, including every physical duplication and padding, take the actual scalar twist as the corestriction of the scalar sources from $L$, and construct (7) using the very same sources. This is permitted by the balance assertion in fano-interpolation §3 and its terminal version in fano-higher §5. We record the following details.

First, in every balanced step the sum of the old columns upstairs is zero. The class (7) is consequently locally zero on that whole old set. At the new sites $e$ has zero inertia by the distinguished label since $p=0$. In the terminal step the sum of the old columns is instead supported on the **marker** sites, with unramified local values there. This is the commutator column of fano-higher §5: a sum of translates of unramified columns at the marker sites by rotation or permutation differences. Thus (7) is still locally trivial at all the initial places, and the possible extra first-coordinate values at the marker places are unramified. Elsewhere outside the initial set the first coordinate remains unramified, since every fresh support after the initial choice is split and the original finite data are unramified. Here for a general cochain $e$ the assertion means that it is inflated from the unramified quotient at each such place. At a support site where this assertion matters $p=0$ so it is an ordinary unramified character.

Second, over $L$ the function $u_9$ is a scalar character. Include its Frobenius readings on the finite data. In a balanced step the sum of these readings with the scalar twist residues is zero by the sum of the old columns, using the scalar pairing formula. In the terminal step it is still zero: the remaining column is unramified at the marker sites and $u_9$ is unramified there. Thus over the distinguished places we have, for the total first-digit change $\tau_j$ relative to $t_0$,
$$
             \sum_{q\ {\rm fresh}}
                \operatorname{res}_q(\tau_j)
                      u_9(\operatorname{Fr}_q)=-j              \tag{9}
$$
up to a uniform nonzero sign. Here “fresh” includes $q_*$ and all support sites after it, but no initial axis, scalar or parity sites. The normalization of the residue map is the Kummer one with the same choice of cube root upstairs in all these readings. Formula (9) uses precisely the distinguished labels of those sites.

When comparing several variants one can and does choose their fresh supports pairwise disjoint except for $q_*$. The labels in (9) then give a common choice of local embeddings for the whole comparison. They matter since $u_9$ on $G_L$ need not be invariant under all conjugations. For restriction to $K$ use these embeddings at one place above each fresh site and their conjugates by a fixed lift of $s$ at the other. Since $p(s)=0$, $u_9$ has the same value on the two conjugate Frobenius elements (conjugate the cocycle in the coefficient $1+3c$). The local Kummer residues in the two frames give the same invariant. Thus (9) gives twice the indicated value for the sum of the local cup invariants on $K$, with the fixed convention of sign. In particular it is still a nonzero slope in $j$.

Adding the columns (7) supplies $(e_j-p\tau_j,\tau_j)$ for each total change. Use the literal representatives with $a_j=a_0+\tau_j$, by choosing the twisting roots or changing the column by a coboundary. At the initial places it is a coboundary $d(s_{jv},r_{jv})$. **Choose the local transports in the pointed conditions using these primitives.** Indeed the scalar change of frame on the local two layers from the original twist to the new is multiplication by $1-\lambda r_{jv}$ to this precision: conjugating the action adds the scalar digit $\chi(g)r_{jv}-r_{jv}=\tau_j(g)$. It can be effected by the corresponding local choice of cube root. Changing a local primitive by an invariant merely changes such a root. Use the actual scalar root of unity for its higher lift. This choice is compatible with the sequence of operations. Choose the initial transports at each step from the local primitives of the added column; subsequent steps add them. In the terminal neutral selection its regular old input at every initial site is zero except for the effect of coboundary representatives, and one uses that same transport when retaining the pointed row. The timing of this last choice is detailed below.

## 6. The pointed row in the terminal switch

The following verification also applies to the pointed row of fano-coupled-permutation §2. A cup of $\eta$ with a **relaxed** class need not admit a global primitive, so one should not simply cite the ordinary two-Selmer variation for that row. The terminal construction supplies a direct substitute and specifies the required transport.

Use the ordinary scalar sources upstairs on $L$ in the terminal operation, now corestricted with the second vector of the affine module with action
$$
                  \chi(g)\begin{pmatrix}
                      \rho(g)&-\eta(g)\\0&1
                           \end{pmatrix}.                      \tag{10}
$$
This gives $(D-\tau\eta,\tau)$ with $dD=-\tau\cup\eta$ (here $\tau\eta$ is the pointwise product). Projection to the top is exactly the column in (7). Thus for initial places its local primitive gives the same $r_v$ as can be chosen for (7). In fact the entire column in (10) is locally zero in cohomology there, since the input sum is zero at those places upstairs. With a local primitive $(w,r_v)$, its first correction $D$ is $d w-r_v\eta$ in the signed kernel layer. This is precisely the chosen transport modulo a kernel coboundary. At a new split terminal site $D$ is unramified, the residual classes under test vanish literally, and there is no contribution to their pairing.

To compare pointed obstacles, add $\lambda D$ to the initial global cochain lift of $\eta$ when changing the twist. Its defect is unchanged by the identity $dD=-\tau\cup\eta$. Hence no choice of a new global primitive for pairing that defect with a fixed test is needed. Only the local differences at the **marker** places remain. There the sum of the terminal columns upstairs is the commutator column with the same nonzero scalar as in fano-higher §5. It is supported on unramified local inputs at the marker places. A factor $[g,\delta]$ with $g$ positive produces the following output in the first component:
$$
                -\eta(g^{-1})=\rho(g)^{-1}\eta(g)
$$
times that scalar, on the marker unramified column dual to the inertia selector $\delta$. Indeed the input on a local coefficient module is $(\rho(g)-1)$ on the marker residue, so the outgoing column acts by the group-algebra involution $g^{-1}-1$ on the target, exactly the transpose rule of fano-interpolation §4. Apply it to the second vector of (10). At the marker primes $\eta=0$ literally and the unmodified local cochain is an allowed local lift after transport. Thus the increment against $y$ is, up to the same common nonzero factor,
$$
                 \beta(\eta(g),\rho(g)y(\delta)).
$$
The marker-marker part has no column on this system. This calculation gives the very same linear functional as for an ordinary test, including its relative normalization, and works on all the axis-preserving relaxation. Consequently the choices in §§4–6 of fano-coupled-permutation set the pointed row to zero using precisely these transports. Formally the increment is known when the terminal commutator coefficients are chosen, independently of the later physical choices of primes. After their selection one uses the obtained local primitives. This resolves the issue of timing in §5.

There is no such difficulty on the relative projected test. Its second member is a lower class trivialized at every original old place, so the residual cup with the relaxed quotient class is zero in cohomology there. At every new split site before the terminal operation both first-layer local conditions are present on the corresponding lower and quotient modules. Thus the residual cup there is zero by local orthogonality; at other places the data are unramified. The ordinary restriction to $K$ and Brauer local-global theorem give the requisite global primitive in that calculation. The old-place cancellation uses the indicated lower trivialization; a local change of frame by a scalar times the lower cocycle is a kernel coboundary when that lower cocycle is a coboundary. More generally, with a local scalar primitive $r$, the sum of the transported local change $-r y$ and the scalar twist term on the given zero-cochain for $y$ is a kernel coboundary by the product rule. This proves the relative version there.

## 7. Comparing the three values

If a variant succeeds because $(*)$ fails, because $\theta'\ne\theta$, or because the correction in (22) of fano-coupled-permutation is nonzero modulo the negative Selmer, we are done. Otherwise take in each variant its pointed two-layer lift $X_j$ with $NX_j$ also Selmer. We compare the values **before** the final quadratic and cubic direction selection. In particular the total scalar changes through the terminal operation are exactly those in §§4–6.

At any fixed pointed place the difference of the local terms (5) is zero on invariants. Here are the details over $K$. The scalar frame conversion is an actual root of unity preserving $E_9$ and commuting with $\Pi$, so it leaves $\mathcal F$ unchanged. On two-layer top coefficients $a_j=a_0$ locally and
$$
                    b_j=b_{\rm local}-r_{jv}p .
$$
A kernel coboundary does not change this top digit, since its residual top coefficient is trivial on $G_K$. The substitution into (4) changes $S$ by $-r_{jv}(q\cup p+p\cup q-c\cup p)=-r_{jv}d u_9$, a coboundary. The allowed change of the local four-layer lift to match the chosen kernel coboundary also has no effect. Indeed take a further change by $d y$ with $y$ divisible by $\lambda$. Integration by parts in the two cross terms in $\mathcal F$ leaves expressions with $y,C,W$ in the three slots. At the relevant precision only $y/\lambda$ modulo $\lambda$, the term $\lambda^2 d pN$ of $C$ and the residual $\eta$ occur. Since the top of $y/\lambda$ is a fixed scalar over $K$, these terms are multiples of $p\cup p=d q$. The term quadratic in $d y$ gives no error since the two factors of $\lambda$ and $C$ have total order at least four. This proves the invariant comparison.

At an axis site $p=0$ locally and $\eta$ is a coboundary, since the axis fixes a line. Each local $X_j$ is a coboundary since its class projects to zero in the first Kummer group and scalar inertia confines the whole local three-primary torsion to the first kernel. Take $W_j=dU_j$ there. The top of $U_j$ modulo $\lambda$ is fixed independently of $j$ since two residual choices differ by a vector fixed by the nontrivial rotation, necessarily of top zero. The local $b_j$ is therefore also independent of $j$: it equals that top times the common $a_0$. The only nonexact term of $\mathcal F(dU_j)$ after integration by parts uses the residual $U_j,\eta$ and the order-three discrepancy $C/\lambda^3$, all unramified. Its difference is an unramified cocycle. At the separate scalar site and parity site the same argument uses $p=c=u_9=0$ locally, so no uniqueness of the top is needed; after restriction to $K$ the parity Frobenius has trivial line action. This verifies the contribution of all auxiliary sites. At the remaining places away from fresh support the changes are unramified. In particular any fixed primitive in (5) cancels from these comparisons.

It remains to sum (6). The $c\cup b_j$ term contributes **the same** for all three variants. To see this, take the companion $e_j$ in §5. For indices $j,l$ the difference
$$
                      (b_j-e_j)-(b_l-e_l)                       \tag{11}
$$
is a global cocycle, since $d b_j=-a_j\cup p$ and $d e_j=-\tau_j\cup p$. This assertion only concerns the difference; no initial two-layer lift for $t_0$ is being assumed. At pointed sites it is literally zero over $K$ by the transport formulas $e_j=-r_{jv}p$ and $b_j=b_{\rm local}-r_{jv}p$. At the axes it likewise vanishes. At the split scalar and parity sites $c=0$. Outside the fresh sites all other terms in the cup with $c$ are unramified. At the fresh sites $e_j$ is unramified and so is $c$. Applying global reciprocity to the cup of $c$ with (11) now proves the assertion.

The remaining term in (6) is the cup of $a_j$ with $u_9$ at the fresh sites, where both are characters and $u_9$ is unramified. Its variation from the fixed $a_0$ is precisely (9) with the nonzero normalization and the degree-two factor explained there. The three values of the exceptional pairing thus form an affine progression with nonzero slope in $\mathbf F_3$. One is zero, as required. In that variant all subsequent choices of fano-coupled-permutation §7 can be made preserving the zero value and the other required nonzero value. This proves the conditional claim.

Together with fano-coupled-third for $\nu|_{G_L}\ne0$, this removes the outer-diagonal condition altogether in the three-layer situation **under the stated nonsplit third-arrow and full-middle hypotheses**. It neither proves those hypotheses nor handles a line indefinitely approximable by stable lines at higher depths.
