# Inflated Tate obstructions at a scalar rotation

Research proof for audit, 22 December 2026. Read **fano-secondary-digit** (SD), **fano-secondary-brauer** (SB), and **fano-interpolation**. I use the same geometric and cochain inputs. The point here is to remove the cyclic-vector requirement of SD at the *secondary* obstruction for the **independent scalar group**. Neither irreducibility of the Tate module nor any assumption on its first two digits is made.

## 1. Setup and conclusion

Use separate names $I=\langle z\rangle$ for the cyclic group of order three acting by the scalar rotation and $G=I\times\langle x\rangle$ for the joint line and sign field $L/k$, with $x$ the independent sign involution and $\chi$ the sign character. The residual coefficient module is $M$ with symmetric form $\beta$, $n=\rho(z)-1$, $n^2=0$, $\operatorname{rk}(n)=2$. Use an origin for which $\eta(z)=l$ is fixed by $z$ and $\eta(x)=0$. These facts can be read directly from the basis in **fano-scalar** §1, where $n e_i=-d$ and $l=e_2-e_1$. An origin change adds $n m$ to $l$, which is still fixed.

Write $T=\chi T_3(J)$, and let $P$ be a CM-linear self-adjoint, equivariant map on $T/\lambda^2$. Fix a self-adjoint lift $\Pi$ through precision four. As in SD put
$$
 C(g)=R(g)\Pi R(g)^{-1}-\Pi,\qquad D(g)=C(g)/\lambda^2\bmod\lambda .
$$
Assume $D$ is inflated from $G$. It is then inflated from $I$, since $x$ acts trivially on the value module of $D$. In particular $D$ cannot detect any Frobenius in $G_L$. The claim is that the exceptional value of $\operatorname{CT}(X,PX)$ at a pointed lift $X$ as in SB §2 either vanishes for a geometric reason or can be varied through all three values by a block preserving the first Selmers and pointed condition. As usual $PX$ must be Kummer-local for this test. The prescription works linearly on a whole space of $P$'s; for those with nonzero $D|_{G_L}$ apply the separate variation of SD afterwards. This argument presupposes the two-layer lift, including enough scalar reference centres for (11) below; it does not assert that all higher lifts can be imposed.

## 2. The six-dimensional affine module

Put $\mathcal D=\mathbf F_3\oplus M$ with
$$
   g(a,m)=(a,\rho(g)m-a\eta(g)),\qquad \mathcal V=\mathcal D\chi.
$$
It satisfies
$$
                 (z-1)^2=0,\qquad N_z=1+z+z^2=0.              \tag{1}
$$
A class of first-order affine changes has an upper left scalar change $a$ and an upper right change $m$, multiplied by $\lambda$. Conjugation by the old affine action on these changes gives precisely $\mathcal V$. Write
$$
              L(a,m)=\begin{pmatrix}a I&m\\0&0\end{pmatrix}.
$$
Two systems of two-layer affine actions with the same residual cocycle $\eta$ and linear parts differing by scalar twists thus differ on the left by $1+\lambda L(B)$ for a cocycle $B$ in $\mathcal V$.

Consider the construction of SD §4 with these six coordinates instead of using a regular module at first. For clarity, use the homogeneous simplicial vertices $(g,r)$ with $r\in\mathcal V$ and edge affine action
$$
        (1+\lambda L(g^{-1}(s-r)))R_X(g^{-1}h)
           \quad\text{on }(g,r)\longrightarrow(h,s).              \tag{2}
$$
The difference $F$ of the two 3-cocycles
$$
       D_X=-\tfrac12 E_9(X\cup C\cup X)
$$
with and without the changes in (2) is **linear** in the $r$-variables, invariant by simultaneous translation, and a cochain on the finite group $G$ with the indicated vertices. Indeed, $C$ starts at $\lambda^2$, one change costs another $\lambda$, and two changes vanish. Thus every unchanged entry in the difference needs only the residual action, cocycle and pairing, and the commutator uses exactly $D$. This includes changes in the transport on cup products. In particular the difference is independent of the chosen old two-layer action. The assertion that it is a cocycle follows on the absolute group by SD, then on the finite group by surjectivity and independence of the old lifts.

For the prism homotopy $H$ from $(g,r)\mapsto(g,0)$ to the identity, let $\Sigma HF$ denote evaluation of the 2-cochain $HF$ with every variable equal to a common input. The differential commutes with $\Sigma$, so $\Sigma HF$ is a homogeneous 2-cocycle with values in $\mathcal V^\vee(\chi)=\mathcal D^\vee$. Define
$$
 \kappa=[\Sigma HF]\in H^2(G,\mathcal D^\vee)
     =H^2(I,\mathcal D^\vee)=(\mathcal D^\vee)^I .              \tag{3}
$$
Restriction gives the middle identification by the independent sign and odd coefficients, and (1) gives the last. The representative for the last identification is
$$
       \kappa(d)=\sum_{j=0}^2(\Sigma HF)(z^j,z)(d)                \tag{4}
$$
using inhomogeneous notation. This is the norm-of-a-lift formula for cohomology of a cyclic group, with no ambiguous norm term by (1).

## 3. Geometric vanishing when $\kappa=0$

In this case choose $A\in C^1(G,\mathcal D^\vee)$ satisfying $dA=\Sigma HF$. We can arrange $A|_{\langle x\rangle}=0$: there $D=0$, hence the right side is identically zero and any additive homomorphism to the trivial module of exponent three vanishes. As in SD, let $\widetilde A$ evaluate the linear coefficient on the first vertex's $r$. Then
$$
                    K=HF-d\widetilde A                           \tag{5}
$$
is translation-invariant and $dK=F$. For a cocycle $B$ of changes write $K(B)$ for evaluation on the section $r(g)=B(g)$. Thus the primitive of $D_X$ for a new system is the primitive for a fixed old system plus $K(B)$.

Here is why one may use a fixed old system on the ground field of the original Brauer–Manin data, prior to the quadratic direction extension. Two-layer lifts without a prescribed scalar or local Kummer condition amount to splitting an extension with kernel $\mathcal V$. Indeed, start from the fixed untwisted linear part, the residual affine cocycle and arbitrary set-theoretic lifts; the defects are in $1+\lambda L(\mathcal V)$. If one has a lift on an extension of degree prime to three, the defect class is zero by restriction–corestriction. Alternatively it is already zero when one has such local two-layer affine systems on extensions of local degrees prime to three, since $\Sha^2(k,\mathcal V)$ vanishes. Its dual is a subgroup of $H^1(k,\mathcal D^\vee)$ trivial at all places. Such a cocycle restricts to zero on $G_L$ by Chebotarev and then its inflation is zero by taking a decomposition group containing $I$ and using restriction and transfer. Local systems are supplied by the chosen tangent points over degree at most two. Any fixed old affine system so obtained gives a scalar twist over the ground field by Kummer theory. Take its primitive $a_0$ of $D_{X_0}$ by cohomological dimension, and protect all needed places for this system, the maps and primitives, as in SB.

For the tautological higher division $W$ and scalar over the open quotient in SB, form the two-layer change cocycle $B$ from this fixed system. A Brauer expression is
$$
          \tfrac12 E_9(W\cup\Pi W)-a_0-K(B).                     \tag{6}
$$
Its differential is zero by (5). It is unchanged in cohomology by kernel-layer changes of division and scalar frame: the prism calculation of SD §4 applies to (5) because the constant-frame section evaluates $\widetilde A$ equivariantly and its differential contributes only a coboundary. For precision, with sections $r=B(g)$ and $r'=B'(g)$ differing by a coboundary, translate the latter by a constant so the two are equivariant for the same affine action $(g,r)\mapsto(hg,B(h)+h r)$. Translation invariance of $K$ means the change of $K$ is the prism of $F$ modulo a coboundary. Lift the endpoint frames to actual scalar multipliers and translations in $\lambda T/\lambda^4$ on the higher affine system. The same prism is the change of the quadratic term modulo a coboundary by its differential identity. Lifts differing only beyond two layers do not contribute, by the same identity and the order of $C$.

This expression is unramified at the generic branch curves. No nonidentity scalar rotation fixes a line, so on its decomposition group the image in $G$ lies in $\langle x\rangle$. Hence $D=\eta=0$ there, $K(B)=0$ by (5), and the quadratic term is a coboundary by the integration by parts in SB §1, using $W=d u$, $W\bmod\lambda=0$, $C\in\lambda^3\operatorname{End}$. The fixed ground-field correction is unramified there. Away from the branch use the étale construction in SB. This suffices for the same pushforward to the original cubic surface.

For the arithmetic comparison replace $b_0$ of SB §2 by $a_0+K(B_X)$ for the global affine lift $X$. The two identities there hold since the relevant differential uses only $X\bmod\lambda^2$. The same frame argument matches local pointed lifts. At every new scalar support the line action is trivial so that the preceding branch calculation applies verbatim, using the torsion calculation in SB §3 to take $W_v=du$. Unramified sites contribute zero. Thus the comparison gives
$$
                 \operatorname{CT}(X,PX)=0
                       \quad \text{if }\kappa=0.                  \tag{7}
$$

## 4. A regular norm probe

Suppose now that $\kappa$ is not zero. The problem with SD §2 is that $D$ cannot be evaluated nontrivially at any permitted split support. Instead we use a *good old* place $q$, with Frobenius $z$, sign positive. Fix the place $w$ upstairs on $L$ over $q$. All old data to be tested, including $X$, are required unramified there. Arrange that its Frobenius $F_q$ on the linear two-layer system is exactly $\rho(z)$ in the constant subring modulo $\lambda^2$. This can always be done. Normalize the lift of $x$ in the finite quotient to have zero first digit, by conjugation by $1+\lambda c$ or the sign averaging of fano-neighbor §1. For any lift with first digit $f$, conjugation by that lift of $x$ negates the digit while preserving $z$. Their quotient is in $G_L$ with first digit $2f$, so one can correct by a power. Chebotarev now gives the place. We choose $q$ after making all previously required lists and add it to the old set as an ordinary good place.

In scalar interpolation let $h_F$ be supported only at $w$, tame with uniformizer reading zero, normalized to evaluate all scalar characters on a Frobenius at $w$, i.e. $F_q^3$, by local cup. For the last normalization one may first choose $h_F$ and then the lift of Frobenius compatible with the chosen uniformizer. Its scalar evaluations have
$$
             f_{h_F}=0,\qquad X(F_q^3)=0.                     \tag{8}
$$
Indeed $R(F_q^3)=1$ at this precision, and the latter assertion follows by summing the action on $X(F_q)$, since $\rho(z)$ has norm zero and the two-layer ring has characteristic three. More importantly, the old output column of $h_F$ on **both** residual signs and on the affine module is zero, and likewise both reading rows. To see this, the Shapiro lift to the regular module $V=\mathbf F_3[G]$ locally at $q$ has tame value a unit times
$$
                      e_1+e_z+e_{z^2}                            \tag{9}
$$
and zero Frobenius value after a coboundary. Indeed the character over $w$ extends to the tame character at $q$ using its uniformizer, and the Shapiro class from the distinguished orbit is that tame character times (9). Projection of (9) to any of the three modules vanishes by (1). The dual reading statement follows either by reciprocity or directly by norm zero. The same scalar column projects trivially to $\mu_3$ as well.

For a chosen scalar reference $\delta$ at another good place of earlier scalar ramification, use the ordinary unramified old column $h_0$ there to evaluate inertia $\delta$ with digit 1. Use the sign and affine convention of SD and write $m$ for the translation coefficient of $X(\delta)$, i.e. $X(\delta)=\lambda m$. It is enough to have such references with $m$ spanning $M$ affinely. They can be inert or split: in either case over $L$ the unramified column evaluating inertia is available at a single chosen place. Use the following physical types, with all duplicates and normalizations of SD understood:
$$
            h_t=h_0+t h_F,\qquad
            n_t\equiv t\pmod3,\qquad t=0,1,2 .                \tag{10}
$$
The counts can be multiplied by any common nonzero scalar. The sums of counts are zero while the sum of the old columns is $-h_F$. The individual types and every translate are mutually isotropic: at the reference they are unramified, and at $w$ they use only the tame generator from the uniformizer over $q$. The evaluation on the old data is given by $\delta(F_q^3)^t$, in the sense of scalar characters over $L$, including the first digit and the restriction of $X$.

Here is a check of the weaker balance used in (10). The column sum need **not** be zero upstairs. The scalar twist is the corestriction of the sum of the individual sources. Its old localization vanishes because the projection of (9) to $\mu_3$ is zero. Hence $Ze=0$ in fano-interpolation §3, since restriction of this twist upstairs does give the corresponding signed sum, and all the diagonal arguments of §§3–5 apply. On the diagonal spaces of the duplicates take $P^0=0$, so the raw readings act as the scalar twist unit diagonal, using $RZ=0$. Make the antidiagonals invertible by the irreducible-polynomial construction there (add multiples of three pairs as needed). On both signs the remaining matrices are the identity, because of (8). For every old input the new residues are independent of $t$ and the output is zero, since all columns $Z_{h_t}$ in the residual and affine modules are identical to $Z_{h_0}$. The old residual Selmers, including strict or relaxed conditions at the earlier protected places, are preserved by the usual bijection.

More explicitly use the total regular source cocycle $B$ from the active vertices and the map
$$
             j_m:V\longrightarrow\mathcal V,\qquad
             e_g\longmapsto\chi(g)(1,\rho(g)m-\eta(g)).
$$
The scalar and affine systems change by $1+\lambda L(j_m B)$ on the left as in SD. They have the old pointed values up to kernel frame changes, since $j_m B$ is locally a coboundary at every old place. On the new support the residue of $X$ is $m$ and the same scalar combination appears at Frobenius, since the baseline value in (8) is zero and $X(\delta)=\lambda m$. Hence $X$ locally is the coboundary of a lift of $m$ at the two-layer precision. The continued tests for $P$ satisfy SD (5), by the very same calculation using $j_m$. At the old place $q$ one can and does choose $B$ locally to be the tame cocycle from (9) multiplied by a nonzero scalar, so the projected local change there is **literally zero**. These local normalizations of $B$ concern calculations of cohomology classes and can be made independently by local changes of frame.

## 5. The effect of the probe

Replace the argument of $F$ by the regular variables through $j_m$ and choose a primitive $A$ of $j_m^*(\Sigma HF)$ on the **finite** group $G$ with coefficients $V^\vee(\chi)$. This exists since the coefficient module is free, and $A$ can be normalized. Formula (5) now supplies the arithmetic change of primitive from SD, whether or not $\kappa=0$. At all the old places except $q$ the regular source is locally a coboundary, so the invariant changes cancel as in SD §4. At the new places the line and sign group is trivial; $D=0$ there and $A$ is zero on their decomposition groups. Thus both the primitive change and the quadratic invariant change vanish by SD §5. At $q$ the affine frame change is zero, so the quadratic expression is unchanged, and evaluation of the $HF$ term is zero because the entire projected input vanishes there. The remaining differential of $\widetilde A$ on the section is exactly the evaluation cup of $B$ with $A$, as in SD §4. This cup is a cocycle locally since $B$ is killed by $j_m$ there. Pairing its tame residue with Frobenius gives, up to one nonzero unit,
$$
  A(z)(N_z e_1)
   =\sum_{j=0}^2 dA(z^j,z)(e_1)
   =\sum_{j=0}^2(\Sigma HF)(z^j,z)(1,m)
   =\kappa(1,m).                                               \tag{11}
$$
Here the middle expression telescopes, and $N_z$ on the regular module in (11) denotes the norm, which is nonzero on $e_1$. Thus the cohomology class (3) is actually detected by a change of scalar parameter. No freedom in the self-symbols of new primes and no nontrivial line action at any new support is used.

Apply this for any affine spanning list of centres. Independent applications or a disjoint union with zero cross readings implement the sum of the desired changes. For the linear space of maps $P$ commuting through two layers and with $D|_{G_L}=0$, the functionals (11) span the annihilator of the kernel of $P\mapsto\kappa$. On that kernel (7) applies to the original values. Linear combinations of probes therefore make all these exceptional entries zero. On a larger space of maps, the tests (1) of SD then address the remaining entries: their common kernel is exactly $D|_{G_L}=0$, and the SD changes preserve all entries on this kernel. All assertions are about the transported two-layer tests; in particular there is no assumption that a new order-three Tate automorphism has been constructed.

## 6. Local requirements and scope

The affine spanning references can be prescribed after cutting the *relaxed positive* ordinary group to inflations by inert places as in SB §4. At a further inert identity-line prime their restrictions are zero and the relative prescription costs no extra obstruction, by the same argument as in SD §2. For the initial pointed lift one needs the geometric Brauer comparison against **all** positive inflations in the relaxed system, not only $\eta$. This is the separate primary comparison of fano-brauer. All positive inflations for a scalar rotation lift from the root lattice, since $1+z+z^2$ kills the root lattice integrally and restriction–transfer handles the sign. All nontrivial scalar rotations are line-free; the fixed-line issue for such a comparison is consequently absent.

The same norm probe calculation works on a cyclic subgroup with norm zero on the residual and affine modules if (8) is supplied. For a general noncyclic group this only detects restrictions of the cocycle (3) to such subgroups. I have not deduced the corresponding higher-precision simultaneous variation from this argument. The reason is that a new switch preserving the two-layer frame can still change higher lifts.


## 7. Precision concerning additivity

One may choose $\Pi$ additively on the group of pairs $(P,\Pi)$ with $D$ inflated. Both the norm calculation and the prism are additive in that variable. Alternatively, (11) by itself shows that $\kappa$ is independent of the representative through level four, since the left hand side of the variation of the Cassels–Tate value depends only on $P$, and all the needed changes can be tested on an affine spanning set. To prescribe values it suffices to use the group of pairs and the fact that the relevant values are killed by three when $P X$ is a multiple of $\lambda$.

