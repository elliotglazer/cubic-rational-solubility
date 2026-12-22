# Even discrepancies of positive arm length at a scalar rotation

Research proof for audit, 22 December 2026. Read with **fano-scalar-odd-jets** (OJ), **fano-probe** (FP), **fano-jet-affine** (JA) and **fano-stopping**. The main observation is that the inflated failure of a self-adjoint map to lift, after a positive number of full higher layers have already been reserved, is detected by **differentiating the norm element** on two arms. At the last level with no arm length to spare one must instead use **fano-scalar-inflated**. This note proves a degree calculation on the tested output, not the entire simultaneous higher-precision induction.

## 1. Assertion and assumptions

Use the scalar line field $L/k$ with independent sign, line action $I=\langle z\rangle$ and $N=z-1$ as in OJ §1. When the same symbol $z$ occurs as an operator use $\rho(z)$. Fix an even positive lift length $m$, a self-adjoint CM-linear integral test map $\Pi$ commuting with the action through $\lambda^r$, $r\ge2$ even. The one-step obstruction at $m$ has a test $y$ on the residual negative grade represented by
$$
         \lambda y=\Pi X_2 \quad\text{in }H^1(k,T/\lambda^2)
$$
for the already prepared first lift. Use the lifted-pairing interpretation of FP §6 in whatever ordinary or relative problem is being solved. In particular we require that the tested equality and allowed local choices are meaningful there, including after continuation of the affine centres. Put
$$
 C(g)=R(g)\Pi R(g)^{-1}-\Pi,\qquad D_g=C(g)/\lambda^r\bmod\lambda,\qquad
                         s=m-r .
$$
Assume $s\ge2$ and $D$ inflated from $I$ (inflation from $I\times\langle x\rangle$ is the same since $r$ is even). If the action through the next precision can be made equivariant by changing $\Pi$ above precision $r$, write $[D]=0$.

On the off-locus extension of the obstruction given below, the bound on the number of binary inputs is $2s$. For chosen disjoint paths of $2s$ variables each, the top values can be prescribed by linear combinations of
$$
                D\longmapsto \beta(a,(N D_z+D_z N)b)             \tag{1}
$$
for any two vectors $a,b$ drawn from the spanning differences of scalar reference centres. Their joint kernel is **exactly** $[D]=0$. All switches are over split good places, keep the affine first lift through the usual local transports, and continue the residual Selmer spaces. No higher-level equation is being discarded. Comparing this calculation to all equations of competing degree is a separate requirement.

The filtered inverse hypotheses are the ones of JA with its scalar references, and the natural local pointed coboundaries for pure sources as in FP §3. The originally protected sites use pointed conditions on their entire available precision. Other old scalar sites have trivial line action, and good unramified sites have their ordinary unramified condition. In using an unrestricted lift with ordinary Kummers also at protected nonsplit sites, one would need an additional argument replacing the pointed condition there.

## 2. A finite-module computation and a primitive

Write the orthogonal space as $M=U\oplus \langle l\rangle\oplus W$ with $U=NM$, $l=\eta(z)$ and $W$ a dual isotropic complement, Gram matrix
$$
 \begin{pmatrix}0&0&1\\0&b_l&0\\1&0&0\end{pmatrix}.
$$
The symbol 1 on the outside blocks denotes the two-by-two identity. In these coordinates $N$ has only the top-right block $J$, an invertible skew two-by-two matrix. The cocycle condition on $D$ gives $N D_z N=0$ by applying $1+\operatorname{Ad} z+\operatorname{Ad}z^2$. Note the further constraint
$$
             \operatorname{tr}D_z=0,                              \tag{2}
$$
since conjugation did not change the trace of $\Pi$. Self-adjointness of $D_z$ follows from $r$ even. Hence
$$
 D_z=\begin{pmatrix}K&b_l q&B\\ c^t/b_l&d&q^t\\0&c&K^t\end{pmatrix},
 \qquad B=B^t,\qquad 2\operatorname{tr} K+d=0.
$$
The anticommutator $N D_z+D_z N$ vanishes exactly if $c=0$ and $\operatorname{tr}K=0$, because $J K^t+KJ=(\operatorname{tr}K)J$. In that case also $d=0$ by (2), and $D_z$ is a coboundary $z R z^{-1}-R$ with $R$ self-adjoint. Indeed in $[N,R]-NRN$ take the bottom-left symmetric block of $R$ equal to $J^{-1}K$ and its middle-column bottom block $h$ with $Jh=b_l q$. The top-right symmetric block can then be prescribed by the map $A\mapsto J A^t-A J$ applied to the top-left block of $R$. It is surjective since its kernel is the scalars. Conversely a coboundary gives zero anticommutator by this formula. These corrections commute with the residual sign involution. This proves the kernel assertion for (1).

We also need a global 1-cochain $R_0$ with
$$
                         dR_0=D\cup\eta .                       \tag{3}
$$
On $I$ the right side has cyclic invariant
$$
         \sum_{j=0}^2 D_{z^j} z^j l=N D_z l\in NM.
$$
Consequently its cohomology class there is $u\operatorname{Bock}(\alpha)$, where $u=N D_z l$ and $\alpha(z)=1$; the Bockstein uses the trivial additive sequence modulo nine. On the absolute Galois group over $k(\mu_3)$, the scalar Bockstein of $\alpha$ is a cup of $\alpha$ with the mod-three cyclotomic digit $b$ defined by $\chi_9=1+3b$. Indeed $H^1(\mu_9)\to H^1(\mu_3)$ is onto by Kummer theory, and changing from the trivial lift of the action to $\chi_9$ changes the connecting map by $b\cup\alpha$. If $u=Nw$, the cochain $wb$ has differential $u\alpha\cup b$. Thus the right side of (3) is a coboundary there and hence over $k$ by restriction–transfer. Choose $R_0$ unramified away from the old places, enlarging those as needed. In particular choose the new reference scalar inertia sites *after* this finite list, with $R_0$ zero on their inertias. The same proof with Kummer lifts can be made unramified away from three and the line field by adding any further required places to the initial list.

Use the positive affine convention $V=\mathbf F_3\oplus M$ of JA and write $\mathcal V=V\chi$. Set
$$
     \Delta_g(a,w)=D_g w-a(R_0(g)+D_g\eta_g),
              \qquad \Delta\in Z^1(k,\operatorname{Hom}(V,M)).
                                                                  \tag{4}
$$
For the cocycle assertion use $dR_0(g,h)=D_g\rho_g\eta_h$ and the affine action on $V$. At every variable prime we arrange $\Delta$ literally zero on its local group: the reference inertia is zero for $D,\eta,R_0$, and all changes to the indicated Frobenius belong to the normal subgroup generated by fresh inertias. This is an old finite condition. At every old scalar site the restriction to the sign field has $D=\eta=0$, and $R_0$ unramified. Nothing requires $R_0$ to descend to $I$.

## 3. Labels and a norm interaction

Use a single ordinary long arm $Q_1,P_1,Q_2,\ldots,P_{s-1},Q_s$ with its standard seed and transmission templates, as in OJ §§2–3, leaving off its last scalar block. On the terminal $Q_s$ record the balanced probe $p$ of nonzero squared sum. A second arm consists of one **seed** $H$ whose probe $p'$ reads another difference of centres. Thus $\sum p'_i=0$ on each reference type and $\sum p'_i w_i$ is the given difference, up to a fixed unit, on the actual first centres of $H$. The normalization at the seed is precisely the displacement construction of JA §4.

Introduce all $H$'s last. For its own $Q_s$, let $\delta$ be the weighted product of distinguished private tame inertias with exponents $p$. Choose $\gamma$ over $z$ with zero readings on all earlier regular sources, and use the Frobenius change
$$
          ([\gamma,\delta][\gamma^2,\delta])^{p'_i}
$$
at vertex $i$ of $H$, as in OJ §2. Equalities of projected source matrices, all scalar and affine data, and the projected triple symbols are unchanged by OJ §3; in particular all triples involving $H$ are zero. Within $H$ keep the two-reference seed graph. The Fourier degree is computed on disjoint copies of this construction. Distinct paths have no interactions in the templates.

Here is the needed consequence for the maximal sources. The grade-$i$ coefficient on $2i-1$ labels is a balanced residual source, with its local first-order frame if $i=1$ and pure-source local primitives otherwise. Modulo arrays constant on each type, the only way such a source can have a nonzero $p$-reading at $Q_s$ is to traverse **all** the long arm starting at grade one and ending at grade $s$. This follows by tracing the triple chain as in OJ §5: neither an ordinary block nor any $H$ can start a nonconstant reading there. In particular $Q_s$ does not itself have an initial displacement. An array constant on each type of $H$ gives zero $p'$-reading, although a seed inverse at a later stage could produce a nonconstant reading there. This latter possibility costs too many labels to contribute alongside a nonconstant long-arm reading.

## 4. Degree and the only mixed term with a first coefficient

Take the filtered representative of the tested obstruction from FP §6:
$$
 \mathcal F(W)=\tfrac12 E(W\cup\Pi W),\qquad
 D_X=-\tfrac12 E(X\cup C\cup X),\qquad
                   \mathcal I=\sum_v\operatorname{inv}_v(\mathcal F(W_v)-a_X),
                     \quad d a_X=D_X .                          \tag{5}
$$
Here $E$ is the polarization on $T/\lambda^{m+2}$. All order bounds refer to additive filtered summands before digit extraction. I use the linear primitive and invariant extensions, and the cohomologous local representatives FP (10)–(11). I describe the needed normalization of the projected old inverse below. As in FP §§3,6, write the order-$j$ term of $X$ as using at most $2j-1$ binary labels for $j>0$. A contribution on $2j-1$ labels for $j\ge2$ is a pure source with its local primitives. At $j\ge3$, a contribution on $2j-2$ labels modulo pure sources can only arise by a weight-one differential on a source in order $j-1$ of maximal support. Keep the old local variables of all pure sources equal to their own local primitives, apart from the unramified reference outputs in FP §3. On balanced arrays even these outputs vanish. This choice is made in the leading inverse as in JA; no adjustment of a previously nonzero obstructing coordinate is assumed.

Because $C$ has order $r$, in (5) and the protected local corrections the two variable orders can add up to at most $s+1$. At old scalar sites $D$ vanishes as a cochain, so $C$ has order at least $r+1$. The division on inertia in FP (11) therefore allows only total support $2(s-1)$ there. At the new active sites $D$ is also zero, so including the site label allows at most $2s-1$ as in FP §6. Orders involving the next digit of $C$ and a single variable in the global or protected terms cost at most $2s-1$ as well. Thus the only possibilities for at least $2s$ distinct labels are the following.

* A source in order $s+1$ with the other factor $\eta$. A single such source with its local primitives is zero in the output as in FP §7. Here we may simply use (3) and its reversed cup version: pairing a cocycle with $D\cup\eta=dR_0$ is exact up to the local primitives, and at every fresh site $R_0$ is zero. At a reference site any unramified source output pairs to zero with the unramified $R_0$. In particular the possible support $2s+1$ is absent.
* Two maximal positive orders $i,j$ with $i+j=s+1$.
* In support exactly $2s$, a weight-one change at a block acting on a maximal order-$s$ source, including the corresponding order-$s+1$ primitive paired with $\eta$. This has to be combined with the terms for $(i,j)=(1,s),(s,1)$, rather than being discarded.

Here is the calculation of that combination. Work on two disjoint lists of labels, one contributing a first affine input $B=(a,w)$ on its block, the other an order-$s$ maximal $M$-valued source $Z$. Sum over all such partitions when taking a coefficient. Transport the two relevant consecutive digits as a dual-number module
$$
       M_\epsilon=M+\epsilon M,\quad
       R_\epsilon(g)=(1+\epsilon a_g)\rho_g,\quad
       g\epsilon=\chi_g\epsilon,\quad \epsilon^2=0.
$$
Indeed $\lambda^s$ is an even power and $\lambda^r D$ is the top part of $C$. After these factors only one more precision is available. Any old first-digit matrix, in contrast to the displayed scalar change, costs this precision without adding a label, so does not occur in the mixed terms. Up to a common unit the alternating pairing at these two digits is
$$
          e((x,u),(z,v))=\beta(x,v)-\beta(u,z).
$$
Take
$$
              X_B=\eta+\epsilon(a\eta-w),\qquad
              Z_B=Z+\epsilon V_1 .
$$
These are cocycles in $M_\epsilon$; for $X_B$ this is the positive affine equation, for $Z_B$ the mixed derivative $d V_1=-a\cup Z$. The latter primitive really exists by OJ §3. Use the uncorrected prescribed primitive arising from the projected inverse, allowing any source additions and the old global adjustments. All primitive computations on this pair of inputs can be made separately by linearity. The weight-one change on a maximal source and the grade-one/high-grade mixed products of (5) are exactly the first-order part of the two expressions
$$
                  e(Z_B\cup D\cup X_B),\qquad e(X_B\cup D\cup Z_B).
                                                                  \tag{6}
$$
For example the $a_g\rho_g\eta_h$ term in transporting $\eta$ and the corresponding transport on $Z$ are included by the dual-number action. This is also why the global scalar transport is not an extra term to be bounded separately.

Put $U=R_0+\epsilon\,a R_0$ using pointwise product. Then
$$
                      D\cup X_B=d_B U-\epsilon\,\Delta\cup B,    \tag{7}
$$
where $d_B$ uses the dual-number action. Indeed the first-order value on $(g,h)$ of the left side minus $d_B R_0$ is
$$
 -D_g\chi_g\rho_g w_h+(a_g+\chi_g a_h)D_g\rho_g\eta_h-a_g\rho_g R_0(h).
$$
Subtracting $d(aR_0)$ leaves $-D_g\chi_g\rho_g w_h+\chi_g a_h R_0(g)$, as claimed by (4) and the affine transport of $V$. Therefore the first ordering in (6), in relative cohomology, is the negative of
$$
                        \beta(Z\cup\Delta\cup B).               \tag{8}
$$
The other order gives the same term: reversing three factors of degree one gives a minus sign, and the alternating pairing and self-adjointness of $D$ give another minus. In particular the coefficient is a unit, not zero.

Here are details of the relative interpretation and of the extension away from the lower solution locus. On the protected sites $Z=d r_0$ and the first-affine system is just the transported residual system up to a frame coboundary. Write $r_Z=r_0+\epsilon r_1$ for the corresponding local primitive used in the mixed terms. On a true local solution $Z_B=d_B r_Z$. Modulo a local coboundary, the two local terms accompanying (6) in FP (10) are
$$
                    e(r_Z\cup D\cup X_B),\qquad e(X_B\cup D\cup r_Z).
                                                                  \tag{9}
$$
To check the two-order sum, write $X_B=V_B+d_B r_B$ with $V_B$ the scalar transport of the residual system and $r_B\in\epsilon M$. The mixed products of the last term of FP (10) give $e(r_Z D\,d_B r_B)+e(r_B D\,d_B r_Z)$. Replace the latter by $e(d_B r_B\, D r_Z)$ modulo the differential of $e(r_B D r_Z)$. This yields (9), including when $Z_B-d_Br_Z$ is nonzero in the first-order layer since it pairs trivially with $r_B$. At old scalar places take $r_Z$ by the old local divisions; (9) has zero $D$ there. At the fresh sites $D=R_0=0$.

For the first order in (9), the $d_B U$ part of (7) contributes, modulo a coboundary,
$$
                e((Z_B-d_Br_Z)\cup U)                            \tag{10}
$$
after subtracting the global primitive $-e(Z_B\cup U)$. For the other ordering use the usual cup homotopy to commute the global factors into the first order, interchanging $D$ through the pairing by self-adjointness. The corresponding local correction is again (10) plus a fixed linear expression in the error $Z_B-d_B r_Z$. To be explicit about this last assertion, use the cochain homotopy $J$ between the two trilinear cup maps with the reversal and tensor signs included, so their difference is $dJ+Jd$ on the tensor product of cochain complexes. It is given by composing the ordinary cup-one homotopies on neighboring factors. On $(Z_B,D,X_B)$ it gives the global primitive correction $J(Z_B,D,X_B)$; on $(r_Z,D,X_B)$ its local difference is the same correction plus a coboundary and $-J(Z_B-d_Br_Z,D,X_B)$. All the arguments here are cocycles except the explicitly differentiated local trivialization. The latter extra term uses only $D,\eta$ and the first-order error, since the error itself is divisible by $\epsilon$. On fresh sites all these corrections vanish.

### Normalizing the penultimate term at old places

There is a useful way to remove (10) and the extra homotopy error without subtracting anything on the true solution locus. Normalize the projected inverse so that, in each highest mixed term with the scalar at one block and a balanced source at another, the old local first-order discrepancy is zero modulo unramified reference outputs. This uses the following check. Write $a$ for the scalar on block $i$ and $Z$ for the source on block $j$, with $i\ne j$. Choose $V_1$ with $dV_1=-a\cup Z$ and first remove any fresh inertia by the global sources. It is unramified in the residual sense at every fresh place since the two inputs vanish on one another's blocks. At an old place write $a=d t$ and consider
$
                       V_1+t Z.
$
This is a cocycle. Its old cohomology tuple belongs to the sum of the unrestricted old global image and the old unramified reference output spaces of sources. To prove this membership it suffices by Poitou–Tate to pair with **all** unrestricted global old residual dual cocycles $y$ having zero values at every reference inertia. Indeed the latter condition is exactly annihilation of the old unramified outputs, by projection from the distinguished places. Each such $y$ vanishes at all fresh places by the prescribed Frobenii, without imposing any Kummer condition on $y$.

As in OJ §4 the required pairing is, up to sign, the sum against the residues of $a$ of a primitive for the cup of $Z$ and $y$. Equivalently take the primitive with slots exchanged when the $Z$ block is newest. No projected pair symbols were prescribed in this construction, so this pairing is zero. In detail the baseline is constant on each type, and all ordinary adjustments by commutators of two fresh inertias have zero value, since the old $y$ is zero on both. On a norm link the commutator can contribute a nonzero primitive reading (this is exactly the effect used in OJ). But if the scalar is at the newest $H$, summing here uses the entire $p'$ and hence gives **zero**, unlike the last scalar block of OJ. If the scalar is at $Q_s$ its reading at $\delta$ is zero by the sum of $p$, and the exchanged primitive changes by a norm, hence zero. In these assertions no inflation hypothesis on $y$ is needed: $y(\gamma)$ can be arbitrary, $y$ is zero on fresh inertias, and the entire change of the primitive on the word is multiplied by the physical weight since the word is trivial on the old $y$ and the projected inputs. This proves the membership.

Subtract the old global summand and use the natural local primitives at pointed sites. If $Z=d r_0$ locally, the correction $t Z$ differs from $-a\cup r_0$ by a coboundary, so this gives precisely the asserted local normalization of $Z_B-d_B r_Z$. At reference sites one may normalize after restriction to the local sign field, where the residual action is trivial, both $a$ and $Z$ vanish, and the remaining $V_1$ is unramified. Thus (10) and the homotopy error there have invariant zero. Any further residual source additions integrating the fresh equations again only give those unramified outputs and the specified local primitives. In particular this avoids equating the actual first-digit isogeny action on an ordinary-site division with the dual-number transport at that site. On protected places the primitive of $Z$ is the natural one in the leading inverse, so (9) applies directly.

This normalization can be included in a single fixed linear inverse, using representatives of the old local cohomology modulo its full global image as in FP §3. Here are the conditions needed for that implementation. Include the subspace of unramified reference outputs in the chosen complement to the old global image. This is allowed when all $M\chi$ tame values at those references are independently supplied by the old *unrestricted* negative group for positive outputs, and conversely in the opposite grade. For the present odd correction $V_1$ only the latter condition on positive classes is relevant. In particular using **inert** identity-line scalar references, unramified outputs in $M\chi$ are automatically zero since Frobenius is $-1$. There is then no issue at all for $V_1$. For the other grade the required tame values in $M\chi$ at a finite additional list of inert reference sites are freely available by making the usual prior cuts on the positive group, or one can keep the extra old coordinates of JA §5. In this note use inert identity-line scalar references for all seeds and ordinary blocks. At such sites the $V_1$ normalization says simply that its local residue is zero. The natural old primitive prescription and its choices of old cohomology complements are made before solving the higher equations, as in FP §3. On the homogeneous source directions this leaves the projected fresh readings unchanged up to type constants, since a changed old global solution has only type-constant readings. Their propagation is already included in §3.

It remains to evaluate (8) with $Z$ locally trivialized at the old places, and no contribution from (9) at variable sites. In particular the $s=2$ case has not required an extra order of vanishing or a missing one-arm primitive. For $i,j\ge2$ the corresponding computation is simpler: two maximal sources with no scalar transport cost give their direct three-term cup with $D$ between them and the same local source trivializations. One uses their respective signs and the usual fixed unit in the residual coefficient. Possible multiplicities or a different choice of that unit in these latter terms will not matter below since they vanish.

## 5. Evaluation of the projected triple

Consider the value of (8) with the indicated relative local primitives. Choose a primitive
$$
                       dL=\beta(Z\cup\Delta,-)
$$
with values in the dual of $\mathcal V$ with sign, contracted against the third argument. Such a primitive exists by OJ §3: $Z$ is locally trivial at old places, $\Delta$ vanishes at fresh places, and the strict dual kernel is zero for this module by cyclic restriction. Use primes and old *unrestricted* characters in the finite field list as needed. Taking $L\cup B$ for the global primitive shows that the only contributions are, up to one fixed sign, the values of $L$ at the Frobenii of the first-affine block against the residues of $B$. Indeed at old places $L-r_0\cup\Delta$ is a cocycle and $B$ is locally exact, which gives exactly the cancellation with (9) after (7). On the support of $Z$, $B$ is zero, while outside the listed places all terms are unramified. Interchanging the two outer arguments is allowed by the same relative cup identity, so we can take the newest block as reading slot. For the two ordinary maximal sources $i,j\ge2$ use instead the same calculation with $D$, no scalar translation, and the appropriate signs. There is no need to divide by the order of the splitting field.

Changes by ordinary commutators of two earlier inertias have zero effect since $\Delta$ vanishes at those inertias. Baseline readings are constant by type and the arrays are balanced. The only remaining contribution uses a norm link. When $H$ is the reading block, let $h=Z(\delta)$ at the earlier $Q_s$. We have $\Delta(\delta)=0$ and $Z(\gamma)=0$. The formula for $dL$ gives that the change of $L$ on $[\gamma,\delta][\gamma^2,\delta]$ is the sum of terms pairing the transported $h$ with $\Delta_\gamma,\Delta_{\gamma^2}$, up to one sign. In detail a single commutator contributes
$$
       (\gamma-1)L(\delta)
               \ \pm\ \beta(\rho(\gamma)h,\Delta_\gamma(-)).
$$
Here $\beta$ is transported against the module of the reading slot. This follows by applying the displayed differential successively to $\gamma\delta$, $\gamma\delta\gamma^{-1}$, and $\gamma\delta\gamma^{-1}\delta^{-1}$, using $\Delta_{\gamma^{-1}}=-\gamma^{-1}\Delta_\gamma$ and $\Delta_\delta=0$. In the sum of the two commutators the terms in $L(\delta)$ disappear by the norm identity. The sign of the commutator power and its coefficient $p'_i$ are common on each physical vertex; the word itself is trivial on the projected argument and on the old data. The weighted residue of the first affine input is
$$
                    \sum_i p'_i(1,w_i)=(0,a).
$$
Thus the $R_0$ and translation columns of $\Delta$ do not enter this evaluation. Its value is a common unit times
$$
     \beta(z h,D_z a)+\beta(z^2 h,D_{z^2}a)
     =\beta\big(a,(D_z z+D_{z^2} z^2)h\big)
     =\beta\big(a,(N D_z+D_zN)h\big).                            \tag{11}
$$
For the last equality expand $D_{z^2}=D_z+zD_z z^{-1}$, use $z=1+N$, $N^2=N D_zN=0$ and work in characteristic three.

The long arm makes $h$ a fixed nonzero multiple of the prescribed initial difference $b$. There is no other contributing order split: any ordinary positive-order source on the earlier terminal $Q_s$ must use **at least $s$** stages for a nonzero $\delta$ reading. The sum of orders is $s+1$. If $Q_s$ itself is the first-affine source, its $\delta$ reading is zero, so the exchanged slot cannot contribute either. A source on any block different from this $Q_s$ has zero reading on its $\delta$. All terms of degree $2s$ are therefore the claimed disjoint monomials. In particular their linear span, with independent copies, is the dual of the possible inflated discrepancy classes from §2.

## 6. Boundaries of the argument

* Probes with disjoint labels are required for the degree extraction. Treating arbitrary raw scalar crossings as though they were zero is invalid; projected reciprocity, the exact norm identity on $V$ and its dual, and the balanced weights on **both** linked endpoints are used above.
* The calculation assumes the pointed two-layer frame and the admissible local comparisons of FP. If an exceptional test is not Kummer at a nonsplit protected site, the relative interpretation has to use that site pointed, not ordinary.
* In a simultaneous proof, a lower output at the same support degree or a linear combination agreeing on all leading symbols must be treated as part of the filtered family. This note asserts (11) and the indicated degree bounds; by itself it makes no independence claim for a list of competing mixed outputs on a different collection of paths.

