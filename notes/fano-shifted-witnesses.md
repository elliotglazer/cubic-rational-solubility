# Shifted witnesses and the mixed order-two symbol

Proof draft, 22 December 2026. This note refines **fano-witness** (FW) by spending one further layer on a dormant witness. It gives the order-two calculation for **fano-quadratic-tower** (QT). The construction of the higher layers takes as inputs the ordinary prime and extraction arguments in **fano-jet-affine** (JA), **fano-scalar-odd-jets** (OJ) and QT. The point here is that there is a way to force the missing order-$j$ discrepancy *even when it inflates*. No comparison with the intermediate digits of a moving test is assumed.

## 1. A necessary extra pure observable

Use FW's duality convention
$$
 T_s=T\chi^s,\quad T_{s,d}=T_s/\lambda^d,\qquad
 E_d:T_{s,d}\times T_{s+d,d}\to\mathscr M=\mu_{3^\infty}.
$$
The transfer of $\lambda$ across the pairing changes sign. Dividing out powers of $\lambda$ on the two inputs reduces the length by their total and gives the pairing of the resulting lengths up to the corresponding fixed unit. This follows by constructing $E_d$ from the polarized Tate pairing and $\lambda^{-d}$. All cups below are transported cups. Use local Kummer duality in these coefficients.

Fix $p\bmod2$ and $j\ge2$. Let $\mathcal K_j$ be the CM-linear maps $\Pi:T\to T_p$ of adjoint sign $(-1)^p$ commuting with the old semilinear action through $\lambda^j$. Write $C_\Pi(g)=R_p(g)\Pi R(g)^{-1}-\Pi$, independent of the scalar twist. Suppose $X$ is an actual positive lift of $x=\eta$ through $j+2$. Add another marked variable
$$
       A' \text{ of sign }\chi^{p+j+1}\text{ through }j+1,
             \qquad A'_1=0\text{ literally}.
$$
In particular $A'=\lambda A$ for a genuine cocycle of sign $\chi^{p+j}$ through $j$. At originally pointed places take local $W_{A'}$ a coboundary with primitive divisible by $\lambda$. At ordinary scalar sites split in the line-and-sign field take a coboundary with integral primitive. At other good places use an unramified lift. Thus everywhere $W_{A'}=\lambda W_A$ for a full local Kummer lift $W_A$: at a scalar place the divided primitive is in $\lambda^{-1}T$ and represents the Kummer of a point killed by $\lambda$. Use the ordinary Kummer lifts $W_X$ for the principal coordinate. All reductions are taken on the actual pointed representatives, allowing the usual simultaneous frame changes.

Consider the scalar-invariant alternating form on the sum with mixed block
$$
       \mathbb B(X,A')= E_{j+3}(\Pi X,A').
$$
The reverse block is the negative transpose and the two diagonal blocks are zero. Its differential $\mathbb C$ has level at most three. The associated pure observable is
$$
 \mathcal I_\Pi(X,A')=\sum_v\operatorname{inv}_v
 \{ E_{j+3}(\Pi W_X\cup W_{A'})-P\},\qquad
 dP=E_{j+3}((C_\Pi\cup X)\cup A').                              \tag{1}
$$
This version with only one cup order gives exactly QT's alternating convention. Indeed the half-symmetrization differs by the differential of the half-pointwise pairing plus a term from $C_\Pi$ on the common edge, defined globally on the two marks through three. Subtract the latter from the primitive too. Explicitly
$d[E_{j+3}(\Pi X_{01},A'_{01})]=E_{j+3}(C_{\Pi,01}X_{12},A'_{12})-E_{j+3}(\Pi X_{01},A'_{12})-E_{j+3}(\Pi X_{12},A'_{01})$,
with both edges transported to vertex zero. Formula (1) depends only on the marks through three, with their local frames, by QT §7.

**Forced vanishing.** If $Y$ is an ordinary Kummer Selmer lift in sign $\chi^{p+1}$ through $j+1$, with leading cocycle $y$ satisfying
$$
                 \lambda y=\Pi X_2\quad\text{in }H^1(k,T_{p,2}),
$$
then $\mathcal I_\Pi(X,A')=0$.

To prove this choose $b\in T_p$ giving the indicated comparison and put
$$
       \lambda^2 u=\lambda Y+d_pb-\Pi X\pmod{\lambda^{j+2}} .
$$
This defines an actual cochain $u$ in $T_{p,j}$ and $\lambda^2 d_p u=-C_\Pi\cup X$ to the indicated precision. Use
$$
                  P=-E_{j+3}(\lambda^2 u\cup \lambda A)
$$
as global primitive. In each local difference substitute $\Pi W_X=\lambda Y+d_pb-\lambda^2 u$ through $j+2$, which suffices since $W_{A'}=\lambda W_A$. The term with $u$ cancels identically because it only uses $W_A$ through $j$. The term with $b$ is a coboundary. The remaining term is up to a fixed sign $E_{j+1}(Y\cup W_A)$, with both inputs Kummer through $j+1$. Its invariant is zero by local duality. We used no global lift of $A$ beyond $j$, and no higher congruences between $Y$ and $\Pi X$.

## 2. Assigned values and exact separation

For the scalar case take any of the signed groups of **fano-scalar** §1. Thus the three-Sylow is $I=\langle z\rangle$ and the cyclotomic sign is nontrivial. There is no independence hypothesis on it. For both parities define
$$
 \mathcal N_j=\{\Pi\in\mathcal K_j:\Pi\bmod\lambda=0\},
      \qquad \mathcal H_j=\mathcal K_j/(\mathcal K_{j+1}+\mathcal N_j).
$$
This quotient is a finite vector space over $\mathbf F_3$, seen by the discrepancy $C_\Pi/\lambda^j\bmod\lambda$ modulo those of $\mathcal N_j$. Use one private $A'_i$ of the indicated sign and length per member $L_i$ of a basis of the dual of $\mathcal H_j$. On the mixed form (1) for this witness request the inhomogeneous target
$$
                        \mathcal I_\Pi(X,A'_i)=L_i(\Pi)/3.        \tag{2}
$$
All other ordinary pure constraints retain target zero. It suffices to use the additive family generated by the ordinary forms and these auxiliary mixed forms. Include every auxiliary form already in the advance list, subject to the same bound on its differential at each stage as in QT. In particular the relevant inhomogeneous targets enter only upon passing from length two to three.

Here is the compatibility check. On every block involving a witness stopped at length $j+1$, take the ordinary forms of level at most $j+2$. This includes every ordinary form introduced by an affine lifting test at $m\le j$. Once stopped, only the ordinary equations on the still active coordinates are introduced. Earlier equations are retained with their targets. An ordinary contribution to the same mixed block, expressed at level $j+3$, is a matrix $Q$ divisible by $\lambda$, without an internal adjoint constraint. If an auxiliary combination and this contribution have differential of level at most two, then
$$
          C_{\Pi+Q}=0\bmod\lambda^{j+1}.
$$
In particular $Q$ commutes through $j$. Taking its $(-1)^p$-adjoint part does not alter the preceding congruence of $\Pi+Q$, since the Galois action on the Tate pairing is a similitude and $\Pi$ is self-adjoint. This proves $L_i(\Pi)=0$. It also proves that (2) is consistent under all additive relations among the full forms and is zero on all forms of discrepancy level at most two, including those obtained after adding or subtracting a level-four ordinary form at the order-two stage. Distinct witnesses have disjoint mixed blocks. At later stages every auxiliary target already belongs to an earlier constraint, and an affine change in the active coordinates is an ordinary form with zero target. In particular the reduction to a lower pure observable in QT §6 retains the *prescribed* value on both sides.

Every $Q\in\mathcal N_j$ can be replaced through the comparison by an actual equivariant map of the required adjoint sign. Indeed $Q=\lambda S$, with $\bar S$ intertwining the residual signs and commuting with $I$. Thus $\bar S\eta_z\in\ker N=NM\oplus\langle\ell\rangle$ where $N=z-1,\ \ell=\eta_z$. For even $p$, $\bar S$ is skew, so $\bar S\ell\in NM$ by nonisotropy and orthogonality. For odd $p$ subtract a multiple of the identity so that the same containment holds. Since restriction to $I$ is injective on the cohomology of the signed group, this proves $Q X_2=0$ in cohomology in the first case, and $QX_2=\alpha\lambda X_2$ for some $\alpha\in\mathbf F_3$ in the second. The comparison is therefore maintained by subtracting $Q$ and adding, when needed, $\alpha\lambda\,\mathrm{id}$, an actual skew map with the required semilinear sign. This is why the larger $\mathcal N_j$ is harmless.

If the marks can be lifted with (2) through a fixed precision $d+2$ as above, a moving $Y$ surviving sufficiently long forces $L_i(\Pi)=0$ for every $i$ by §1. Therefore one can improve any comparison map through $j$ to one through $j+1$, leaving the comparison on $X_2$ unchanged. Iterating from the two-layer comparison and choosing $d$ by compactness gives the actual equivariant map of the finite stopping criterion. This is a conditional implication given the two-layer comparison for the surviving test, not an assumption of exact equivariance of any chosen intermediate matrix.

## 3. Setting the initial witness centres without perturbing the base

Start at a solution through length two of the principal equations and all their required pure forms with differential of level at most two. The additional coordinates are initially zero. Use the first-level construction of **fano-augmented-base**, including all *additional* mixed forms with differential of level at most two. None has an initial nonzero contribution involving a new coordinate. The underlying finite data (including the chosen global primitives and old representations through the required precision) should be fixed before making the new changes.

Add private packets of split, good scalar sites with distinguished Frobenius trivial in these data. Take zero old scalar columns upstairs, zero effective signed graph on their paired diagonals, and no readings between packets. For $X$ use any one geometric centre $w$; for the vector of witnesses take arbitrary first centres. The joint first residue is the affine column $(1,w,\mathbf m)$, all its nonzero scalar components normalized with the same sign. The separate graph equations of **fano-singular-rigidity** (4) hold with every right hand side zero. Use duplicate pairs and multiples of three per type, so that the counts and *all* prescribed centre sums are balanced. No invertibility is required on this particular diagonal. The new scalar and first digits are the projections of the regular Shapiro sources. The old local frames are changed by their actual induced primitives. At the new sites, inertia and Frobenius now give the prescribed two-layer sections and each full section can be lifted as a coboundary. Obtain an affinely spanning set by adjoining the original principal references with zero extra centres, and one independent difference per witness axis. This creates residual homogeneous classes and is intended to do so.

To see that every pure equation of level at most two stays unchanged, enlarge the translation module in **fano-augmented-base** §1 to the direct sum of the old affine module and the extra linear coordinates. The proof there is literal: the prism is linear and its $E,J$ vanish where the leading mark is zero. On the new sites all old finite actions are trivial, $\mathbb C=0$, the new lifts are coboundaries and $J=E=0$ on the local subgroup. The old changes are induced from scalar sources zero in the old local groups. As in §4 of that note, the dual induced image of $E$ admits a primitive over the old finite quotient by Shapiro, since $E$ restricts to zero as a cochain on the splitting kernel. Use it cupped with the regular source and the indicated local primitives. There is no fresh local contribution and the old contributions cancel, including the choices of old comparison. The same argument applies independently to every additive combination, so no moment restriction on these centres is necessary. New reference inertias act by the pure scalar on the full Tate data.

## 4. Exact order-two identity, including scalar motions in both slots

Here use any finite sum of Tate modules with signs. The leading cocycle is $\mathbf x=(\eta,0,\ldots,0)$, written $x$. Let $M_*$ be the full residual sum with the corresponding linear transports, and $V_*=\mathbf F_3\oplus M_*$ its affine column module. Let $\mathbf B$ be a first change in $V_*\chi$ as in JA, so its first entry is the scalar motion and its second entry has the negative sign of the affine convention. In QT (9) put $m=2$. Write $D_g$ for the skew bilinear top coefficient of $\mathbb C_g$ of level three, $U_g$ for the top coefficient of $u_g$, and
$$
 N_g=U_g-D_g(x_g,-),\qquad
 \mathscr D_g((a,w),(b,v))=
 D_g(w,v)+aN_g(v)-bN_g(w).
$$
The cocycle condition $dU=-D\cup x$ makes $\mathscr D$ an alternating matrix cocycle on $V_*\chi$ with values in $\mu_3$. This is the same data as the order-two $\Delta$ of QT §3, writing the first row as forced by its first column. Coboundaries in these alternating matrices correspond exactly to allowable QT changes.

Use indices $0,1,2,3$, with all $x$ and first changes transported by the **old linear and sign actions only**, omitting the affine translation column until taking the cup. Put $v=x_{12}$, $w=x_{23}$. Let $p,q,r$ be the scalar entries of $\mathbf B_{01},\mathbf B_{12},\mathbf B_{23}$ and $b,c$ the second entries of the last two, in this linear convention. Thus the second entry on edge $13$ is $b+c+r v$. Abbreviate $D=D_{01}$, $U=U_{01}$, $B=b-qv$, $C=c-rw$, and put
$$
                P_{012}=-q\{U+D(v,-)\}(b-qv).
$$
Then the homogeneous degree-two term in the global equation (9) is
$$
    2(D^\flat)_{[2]}=-\mathscr D\cup\mathbf B\cup\mathbf B + dP.    \tag{3}
$$
The degree means polarization on two independent changing blocks. In particular any first-order coefficient depending on an old lift, and the linear part of the second coefficient of a scalar, are ignored.

For a verification write $s_i=1+\lambda i+\frac12\lambda^2 i^2$, using only the indicated homogeneous coefficients. Carries in lifts of $i\bmod3$ first affect $\lambda^3$; the actual scalar multiplier has the displayed second quadratic coefficient by multiplication. Terms of positive old order cost precision and cannot enter. The relevant substitutions in the simplified (9) are
$$
  V_{12}=-\lambda s_p B,\quad V_{23}=-\lambda s_{p+q} C,
  \quad V_{13}=-\lambda s_p(B+C-q w),
        \qquad k_{123}=s_p(1-s_q)w .
$$
Only the first orders of the $V$ terms are needed. On the linear slot $L$ use $s_p(1-s_q)(U+D(v,-))$, by the preceding equation for $dU$. In the two slots of $\mathbb C$ the coefficient on orders $0,2$ is $D$ and the coefficient on orders $1,1$ is $-D$. The five contributions to $(D^\flat)_{[2]}$ in order are
$$
 \begin{aligned}
 &-\tfrac12 D(B,C),\qquad
     -q\{U+D(v,-)\}(C),\qquad
     -\tfrac12 q D(w,B+C-q w),\\
 &\tfrac12 q^2 D(v,w),\qquad \tfrac12 q^2 U(w).
 \end{aligned}
$$
In the fourth term both constant $\mathbb C$ terms of (9) have been combined. Their equality uses $D(w,w)=0$. The transported value of $\mathscr D\cup\mathbf B\cup\mathbf B$ is
$$
         D(b,c)+rD(b,v)+qU(c)+qrU(v)-rU(b).
$$
Indeed the second entries transported affinely are $b+q x_{01}$ and $c+r(x_{01}+v)$. Finally $U_{02}=U_{01}+U_{12}+D_{01}(v,-)$ in the linear convention, so
$$
 \begin{aligned}
 (dP)_{0123}={}&(q+r)D(b,w)-qD(v+w,c)+rD(b,v)+qrD(v,w)\\
             &-qU(c)-rU(b)+(2qr+q^2)U(w)+qrU(v).
 \end{aligned}
$$
These displays prove (3). In particular no omitted scalar-scalar motion remains at this degree.

The localized version is obtained by subtracting $P/2$ on the base and evaluating the conjugacy prism of **fano-augmented-base** §2 on the shifted (9). This is legitimate on the group of full triples, where (9) is an actual differential identity. For a change by a local frame with translation $t$ on $V_*\chi$, the two sections for the homogeneous calculation are $0$ and $dt$, and the vertical edge is $t$. Of the three inserted edges in the prism on $\mathscr D\cup\mathbf B\cup\mathbf B$ only the middle one contributes, giving $-\mathscr D\cup t\cup dt$. Indeed the first edge would force $\mathscr D(1)=0$ and the last would read a first change on the zero section. This is exactly the relative primitive, with the actual local $t$, including when a local kernel of the linear change is present. Modulo a coboundary one may instead use $\mathscr D\cup dt\cup t$. At ordinary old scalar sites the same prism applies using the compact frame primitive and the well-definedness of the shifted functional over $X_2$ (QT §7). At new scalar sites the old data and $u$ on the chosen Frobenius are as at the normalized reference inertia, so $\mathbb C=0$ and $u=0$ there after the affine reduction. All local section terms there have zero invariant, by integration by parts on the coboundary. Equation (3) therefore polarizes to precisely the compact trilinear cup of $\mathscr D$ and two projected first sources. Skew symmetry of $\mathscr D$ and the odd degree of the two sources make the two orders equal after the local and global coboundary terms. Explicitly one can take the transported pointwise tensor of the two edge-values as primitive for the sum of the two cup orders before contracting with $\mathscr D$; on a local trivialization the resulting difference is the differential of the corresponding mixed degree-zero/degree-one tensor. The factor two cancels $1/2$.

## 5. The scalar norm and simultaneous active signs

Write $G=I\rtimes\langle\iota\rangle$, $I=\langle z\rangle$ with $z$ a scalar rotation and $\iota$ of order two or four and negative sign. Use $\mathbf V=\mathbf F_3\oplus M_*$ with the affine action as above. The norm $\mathfrak n=1+z+z^2$ acts by zero on $\mathbf V$ and its dual and on every residual module being continued. At $m=2$ there is an immediate general solution for inflated discrepancies by **fano-orientation-prism** §7, using the arbitrary transported row and column kernels on the enlarged $\mathbf V$, and using the targets (2) instead of all zeros. In fact its projected compact quadratic identity is (3). In the scalar case there is a second way preserving the ordinary inverse, as follows.

At any order $m\ge2$, suppose the reduced discrepancy
$\Delta\in H^1(G,\operatorname{Hom}(\mathbf V,M_*\chi^{m+1}))$
is inflated and has the adjoint symmetry of QT §3. Consider
$$
                  T_\Delta=\Delta_z\mathbf V(z)+\Delta_{z^2}\mathbf V(z^2).
$$
This is the off-diagonal block of the norm on its extension. If it vanishes, the extension is an extension over $D_0=\mathbf F_3[I]/(\mathfrak n)$, with quotient $\mathbf V= D_0^3\oplus\bigoplus_i M$ on restriction to $I$. The principal affine part is free as in **fano-scalar-augmented** §2. All residual $M$'s have decomposition $D_0^2\oplus\mathbf F_3\ell$, with $\ell=\eta_z$. The free module $D_0$ is injective as well as projective, since the coefficient of $z-1$ in a product gives a perfect associative pairing with its linear dual. Consequently the only possible remaining classes on these witness columns lie between trivial summands. They are detected by the trace of the corresponding matrix cocycle at $z$: identify the source and target copies of $M$ by their common underlying space, split off the two free parts by an arbitrary coboundary, and note that every such coboundary has trace zero. On the remaining one-dimensional arrow the trace is exactly its cocycle coefficient.

But every individual matrix block here has trace zero on $z$. Lift $z$ with positive sign to the absolute Galois group. The underlying linear action $R(z)$ on all Tate copies is the same. Each block of $\mathbb C$ is a conjugation difference $R(z)P R(z)^{-1}-P$ after identifying the pairing at its full precision. This is a trace-zero integral matrix modulo that precision. Dividing it by the power of $\lambda$ corresponding to its top discrepancy and reducing gives the claimed trace. The same is true of all linear combinations and changes by a coboundary. Thus vanishing of $T_\Delta$ implies vanishing in ordinary cohomology and descent to the full $G$ follows by averaging over the sign.

One must retain the required adjoint parity of the primitive. For a trivialization of $\Delta$ take the prescribed adjoint part of its linear matrix, leaving an equivariant matrix $P$ of opposite parity. Only its principal column affects the translation, via $P\mathbf x$. For the witness rows prescribe the same blocks $P_{i0}$ on a new equivariant matrix and set its blocks $0i$ by the required adjoint symmetry, leaving other witness blocks zero. This realizes the same witness components of $P\mathbf x$ since the other marks have zero residual. For $m$ even the remaining principal block takes $\ell$ into $NM$: it intertwines $M$ with $M\chi$, so for $\iota z\iota^{-1}=z^\delta$ it takes the $\delta$-eigenline on $\ker N/NM$ to the $-\delta$-eigenline, which is zero. For $m$ odd it is skew, so $P_{00}\ell\in NM$ by skewness and nonisotropy of $\ell$. This part of the translation is a coboundary. These corrections give a primitive of the required symmetry.

For $m=2$ equation (3) reads $T_\Delta$ on a norm interaction exactly as in **fano-scalar-augmented** §5. The first source at a paired-diagonal seed has a balanced probe with scalar sum zero, reading $(0,d)$ for arbitrary spanning differences of the enlarged first centres. Introduce a last block of a single centre $w$, using weights with nonzero sum and modifying Frobenius by powers of $[\gamma,\delta][\gamma^2,\delta]$ as in that note. The projected raw symbols are zero. Pairing $\mathscr D$ against the first source, choose a primitive by projected reciprocity and read it at the last one. Its change is, up to a common unit, $\beta(d,T_\Delta(1,w))$. Indeed the scalar-entry terms in the skew completion vanish against the transported first input $(0,d)$. The compact and ordinary reciprocity computations of that note are unchanged: the new modules also have norm zero and any strictly locally trivial residual class inflating from $G$ is zero by restriction to $I$, tested at its generator. At $m>2$ use the longer path of the same note with the sign of each transported block. All witness modules are scalar twists by the same multiplier, so the ordinary calculation with one maximal homogeneous input against a first affine slot is unchanged. The scalar label in the first slot need not be discarded. The two-arm symbol detects every inflated class by the previous three paragraphs.

For noninflated $\Delta$ the identical symbols with $[h,\delta]$ for $h$ over the splitting kernel read $\beta(d,\Delta_h(1,w))$. At $m=2$ this follows from (3) on the projected modules after the affine reduction giving vanishing of $\mathscr D$ at the normalized inertias. For higher orders one needs the separate noninflated bounds of **fano-orientation-prism** §8. A first affine spanning set, including all witness coordinates still needed, was arranged in §3. After one witness reaches its target length, project away that component for later highest-degree calculations and retain its previous equations as lower ones. The intended degree separation is the same as for the principal equations, with the provisos of §6 below.

## 6. Removing the scalar restriction from the comparison ambiguity

The same strategy works for the other hard three-Sylow groups of **real-Weyl-lifts** at the level of §2. The relevant fact is small enough to prove directly.

**Skew-column lemma.** For each of the eight groups $I,\mathrm{Rep},A,C_9,V,H,B,P$ and every skew-adjoint $S$ commuting with its action on $M$, the class of $S\eta$ is zero on the group.

Use the basis and scalar notation of **fano-scalar** §1 and **fano-independent.mjs**. Thus $M=\langle h\rangle\oplus\mathbf F_3^3\oplus\langle d\rangle$ with $(h,h)=2,(h,d)=1,(d,d)=0$, middle form $-I$ orthogonal to $h,d$. Write $e(v)$ for the middle vector. For $a\in\mathbf F_3^3$ put
$$
 L(a)h=e(a),\qquad L(a)e(v)=(a\cdot v)d,\qquad L(a)d=0 .
$$
The corresponding diagonal rotation is $r(a)=1-L(a)+L(a)^2/2$. The middle component of $\eta(r(a))$ is $(\varepsilon_i a_i)$ with $\varepsilon=(-1,1,0)$, and its first component zero. The cyclic permutation $\pi$ has $\eta(\pi)=-h-d$, and $\pi$ cycles the three middle basis vectors while fixing $h,d$.

For $I$ this is §2, since $S\ell\perp\ell$ in $\ker N$. For $C_9$ the generator $g=r(e_1)\pi$ acts with one Jordan block of size five. Indeed $(g-1)^3=z-1$ and $(g-1)(z-1)h=d\ne0$ in this model. Thus $S$ is a polynomial in $g-1$. Its constant coefficient is zero since $S^\dagger=-S$ and $(g-1)^\dagger=g^{-1}-1$ has constant term zero. Then $S\eta(g)\in(g-1)M$, as required on a cyclic group.

Each remaining group contains the diagonal plane generated by $(1,1,1)$ and one of $b=(1,0,0),(1,-1,0)$. Commuting with its rotations means commuting with its $L(a)$ by the inverse polynomial. Since $b\cdot b\ne0$, the image of $L(b)^2$ is the line of $d$. Hence $Sd=\alpha d$. Commutation with $L(b)^2$ says the $h$-coordinate of $Sh$ is $\alpha$; skewness says it is $-\alpha$. Thus $\alpha=0$, and $(Sh,h)=0$ gives $Sh=e(s)$ for some $s$. Similarly
$$
       S e(v)=e(Kv)+(s\cdot v)d,\qquad K^t=-K.
$$
Commutation on $h$ gives $Ka=0$ on the whole plane. A three-by-three skew matrix with kernel containing a plane is zero. Consequently $S=L(s)$ and
$$
 S\eta(r(a))=(r(a)-1)e(-s_i\varepsilon_i)
$$
for every diagonal rotation. This finishes $\mathrm{Rep},A,V$. For the other three groups, commuting additionally with $\pi$ or $r(e_1)\pi$ forces $s=(t,t,t)$ since all the $L(a)$ commute. With $v=t(e_1-e_2)$, $(\pi-1)v=-t(e_1+e_2+e_3)=S\eta(\pi)$, the same primitive as for the diagonal group. This proves the lemma.

By restriction and transfer the conclusion holds with either sign for equivariant skew maps $M\to M\chi^a$ over the signed group. The cocycle $S\eta$ then has coefficients in $M\chi^a$. Only the residual line action and absence of index divisible by three outside the selected Sylow were used.

For the general version of §2 put instead
$$
 \mathcal N_j=\{\lambda S\in\mathcal K_j:[\bar S\eta]=0\},
 \qquad
 \mathcal H_j=\mathcal K_j/(\mathcal K_{j+1}+\mathcal N_j).
$$
For each ordinary mixed block with a witness of target length $j+1$, permit full level at most $j+2$, and require at that highest level that the leading matrix $S$ in the direction from the principal coordinate to this witness sends $\eta$ to a coboundary. These are additive requirements. They suffice: the only new ordinary affine forms reaching that level come from the last stage $m=j$ involving this witness; the affine-translation identity requires $P\mathbf x$ a coboundary, and $\mathbf x$ is zero on *all* witness coordinates. Earlier forms have smaller level, and a change of lower level correcting a trivialization of $\Delta$ is free. In the argument of §2 the ordinary term $Q=\lambda S$ has this very condition. Projecting to the requisite adjoint sign preserves it, since by the skew-column lemma the skew part sends $\eta$ to a coboundary and hence so does the self-adjoint part. This proves the same compatibility check for (2), and every ambiguity in $\mathcal N_j$ is now literally invisible on the comparison. This generalization uses the unrestricted row and column insertion of **fano-orientation-prism** §7 at $m=2$, and the general higher-order path construction instead of §5 for the remaining Sylow groups.


## 7. Staggered depths and the earlier top equations

Here is explicit bookkeeping for using the shifted marks in the QT induction. Let $L_i=j_i+1\ge3$ be the final length of witness $i$; the principal length is $L_0$, larger than any witness length. At step $m$ pass from length $m$ to $m+1$ on $I_m=\{i:L_i\ge m+1\}$ only. A solution has global length $\min(m,L_i)$ on each coordinate at the start. At ordinary scalar places its full local lifts are coboundaries. At originally pointed places the witness comparisons are always by coboundaries with primitive in $\lambda T$; this condition is stable under scalar transport and a further permitted change of frame. The affine module is the direct sum of the *principal* affine columns and all the **linear** witness modules with the required signs. Removing any set of witnesses is an equivariant split projection on this module. Every reference used in an upper path is a genuine scalar inertia at a designated old good split place, so its dual old scalar source column may be chosen unramified at that one orientation and zero elsewhere. This requires no private-prime corrections for general reference elements.

Keep the following finite additive list of forms.

* Ordinary principal level can be taken through $L_0+1$. Each other ordinary block $ih$ has level at most $\min(L_i,L_h)+1$. At the highest permitted level apply the condition of §6 on the column from the principal coordinate to any witness. Only this case is needed since $\mathbf x=(\eta,0,\ldots,0)$.
* Add all special blocks of level $j_i+3$ of §2, with target (2).
* On active coordinates require at step $m$ exactly the forms in this list supported there and of differential level at most $m+1$. On the already treated steps retain their equations at their original targets with the original supports. After $m=2$ the special blocks are independent earlier equations, since their differential level is already at most three. Any active test of a later step can therefore be reduced by subtracting them, with their targets, before handling the ordinary part. Extending an active ordinary form by zeros to the preceding larger active set preserves every bound. Adding a form of level $m+2$ from the affine reduction is legitimate since $P\mathbf x$ is a coboundary, and adding one of level at most $m+1$ to remove an inflated coboundary has no highest-level restriction. Thus the reduction to earlier pure observables does not introduce an unassigned form or a special target at the wrong value.
* Additive duality is as in **fano-quadratic-audit-index** §7 after subtracting the requested targets. They are characters on the additive group of forms by §§2 and 6. Tripling lowers the differential level by two, so the value of the obstruction on an actual solution of the earlier equations, minus its target, is elementary at three. At $m=2$ the inflated direct insertion of **fano-orientation-prism** (OP) §7 is made *before* recording residual group dimensions; it uses the joint spanning frame of §3 and imposes the discrepancy targets with the same finite linear map.

One degree issue needs particular care. An earlier raw equation for the last stage of a witness with $L_i=m$ has maximal degree $2m-3$, the same degree as the general inflated hub in OP §2. It must not be discarded as a lower equation. Continue every coordinate through its own allowed length by the same ordinary residual inverse with the appropriate sign. In the highest degree discussion retain **all** raw outputs of step $m-1$, including the coordinates $I_{m-1}\setminus I_m$. Every other earlier raw equation has strictly lower degree. Every earlier pure equation, even a special one, has degree at most $2m-4$ on these templates: its differential has level at most $m$, and its single highest slot contracts against $\mathbf x$, identically zero on the splitting kernel, as in OP §6. The old regular primitive there can be normalized at the distinguished coordinate because the source columns use only genuine reference inertias as above.

For simultaneous annihilation at degree $2m-3$ extend the active $\Delta$ by zero to $I_{m-1}$, and use the *whole* centre frame projected there. The inverse and all arm transmissions commute with this projection: their non-scalar outputs are direct sums of the signed linear modules, and only the principal affine translation depends on the common scalar. Consequently the evaluation of the extended $\Delta$ is exactly the active evaluation. The old raw contributions are the full linear functionals of the terminal outputs on $I_{m-1}$. In the hub case they vanish by terminal balance. In the two-endpoint argument of OP §2 they enter as arbitrary old readings on that larger frame. Thus its conclusion gives a trivialization of the extended discrepancy of the prescribed adjoint symmetry on the larger module. Restrict this primitive to the direct affine summand for $I_m$ and project its target to the active linear rows. This is equivariant and preserves adjoints by orthogonality of the sum, so it gives the required active trivialization. The step would need an extra descent argument for nonzero residual witness marks. Here no such argument is needed.

For $m=2$ the earlier equations through length two, including every special block whose discrepancy combination has already dropped to level two, have zero targets and are preserved by the starting insertion. At all steps the top test arguments of OP §§8–9 apply on the active frame alone; earlier terms have smaller degree there. This verifies the block and degree compatibility of the marked construction subject to the stated OP/JA leading-symbol and extraction arguments. It does **not** itself establish that every final survivor admits the starting comparison through length two. After freezing the witnesses, any method of forcing that comparison must preserve the finite list of earlier equations and take the final surviving-test depth strictly greater than all required witness lifetimes.


