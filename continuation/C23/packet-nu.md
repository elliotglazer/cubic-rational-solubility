# C23. The fourfold with one additional common quadratic sign

This is the direct two-sign version of [packet.md](packet.md) for unequal lengths $(2,2b_{\rm long})$, $b_{\rm long}\ge2$. Arithmetic inputs and signs are as in [nu.md](nu.md). In particular assume the full $H_3\rtimes C_2$ quotient on the lines, the two independent quadratic signs $\chi,\nu$ with $\chi$ cyclotomic and the extra involution negating the entire plane, and the conditional global hypotheses there. Write $r=(\alpha,\beta)^t$ for the two independent classes of coefficient $\nu$. In the graph the middle has trivial coefficient, plane and dual plane coefficient $\nu$. In the packet the B and A first coefficients are respectively
$$
              (\chi,\nu,\nu,\nu),\qquad
              (1,\chi\nu,\chi\nu,\chi\nu).
$$
Here and throughout these tuples denote direct sums. The two signs act on the common scalar as in nu.md §2. The ordinary first digit and the opposition $\tau,\rho$ have coefficient $\chi$. We allow $\rho=0$. When $\rho\ne0$ the usual independent shift makes $\rho,\tau$ independent globally. Use the actual scalar and signed fourfold with the integral graph of C28/packet.md, with the simultaneous two-group normalization of C13/result.md §6. In particular the positive lift of the extra involution is identity on the middle and minus identity on each plane coordinate at every precision. Such an orthogonal choice of lifts is obtained by the commuting sign projectors before the unit normalizations of C28/packet.md §1. The common elliptic twist and the true V inclusion carry the extra scalar sign. Splitting both signs gives the unimodular-at-three form and all local identities of packet.md.

## 1. First spaces and a graph criterion

Use the local split notation of packet.md §1 with additive spaces now $U_1,U_\nu$ of coefficients $1,\nu$, opposite spaces $U_1^*,U_\nu^*$ of coefficients $\chi,\chi\nu$, and dimensions $N_1,N_\nu$. The scalar condition is $D\subset U_\nu$ of dimension d, containing the two-space $R=\langle\alpha,\beta\rangle$. The packet condition is $L\subset U_1^*\oplus F U_\nu$, where $F=\langle f,U,V\rangle$, and its dual is $L^\perp$. As before write
$$
 \begin{gathered}
  E_0=L\cap U_1^*,\qquad T=\operatorname{pr}_e L,\qquad
  G_m=\operatorname{pr}_e(L\cap(*\oplus FD)),\qquad
  e_0=\dim E_0,\quad g_m=\dim G_m/E_0,\\
  \Xi=L\cap F U_\nu,\qquad \Pi=\operatorname{pr}_F L,\qquad
  p=\dim\bar\Pi,\quad h=\dim X,\qquad
  \bar\Pi=\Pi\bmod FD,\quad X=\Xi\bmod FD,\\
  Z_0=FD/(\Pi\cap FD),\qquad Z=Z_0/FR,\qquad
  z_0=\dim Z_0,\quad z=\dim Z,\quad j=z_0-z.
 \end{gathered}
$$
Require the pure marked row, $VD\subset\Xi$, and $\pi_U\Pi\subset D$. The only global first torsion row is $t_e=(\tau+\rho,-G^{-1}(\alpha,\beta,0)^t)$ in B. The plane-division rows are still available for local computations after splitting the signs. The basic numerical requirements are
$$
                       d_E=2,\qquad d_M\text{ even},             \tag{1}
$$
in orders $A_E-B_E,\ B_M-A_M$. No upper bound on $d_M$ is required.

Use the simultaneous Grassmann selection of nu.md §1 for relaxed images $H_\nu,H_1$ with annihilators $J_\nu,J_1$. Choose $H_\nu/R$ a graph of $M:U_\nu/D\to D/R$ retaining R. This gives $H_\nu+D=U_\nu$, $H_\nu\cap D=R$, $J_\nu\cap D^\perp=0$. The defect map is the literal (3) of packet.md, with domain **all** of $\bar\Pi$ since $\tau$ has the other coefficient. Require just
$$
                   \delta_M|_X\text{ injective}.                 \tag{2}
$$
Use the rank test there if needed. Set $a=\operatorname{rank}\delta_M$ and $t=z-a$. Subtracting graph elements to move into FD gives
$$
                    \dim F U_\nu/(\Pi+FH_\nu)=t.
$$
The global pure A planes are exactly
$$
      \mathcal X=(\Pi+FH_\nu)^\perp\subset FJ_\nu,\qquad
                 \dim\mathcal X=t.                              \tag{3}
$$
Their U coefficient vanishes, by pairing with VD and using $J_\nu\cap D^\perp=0$. Split off the kernel of their f projection, writing a basis
$$
                V\gamma_i\quad(1\le i\le t_V),\qquad
          f\gamma'_j+V\gamma''_j\quad(1\le j\le t_f).
$$
Thus $t=t_V+t_f$, and the $\gamma'_j$ are independent. The following cases suffice.

* If $\pi_U\Pi=D$, then $t_V=0$ by the same argument. In particular **no projected tame inputs** are needed to remove a shortage of f directions when (2) holds.
* For missing U directions allow a set I of sites with $\nu$ split, $\chi$ nonsplit, the hypotheses (13)–(14) of packet.md §8, and $\pi_U\Pi=D$ on the complement. Assume $\rho$ annihilates the local middle vectors used in (14), as it does if $\rho=0$ there. Here $\tau$ also annihilates them. Then
$$
            t_V=\dim D_I/R_I,\qquad
            \langle\gamma_i\rangle\simeq(D_I/R_I)^*.            \tag{4}
$$
Indeed any functional on $D_I$ vanishing on $R_I$ extends uniquely to an element of $J_\nu$ vanishing on D off I by $H_\nu+D=U_\nu$, $H_\nu\cap D=R$. This is precisely annihilation of the U projection.

Here are the middle graph details, following C13/direct.md §6 with its dimension shift made explicit. Write b for a large free number of middle directions, independent of $b_{\rm long}$. Take arbitrarily many fresh direct split sites with ramified scalar, trivial lines, and unramified nonzero opposition when $\rho\ne0$. When $\rho=0$ take the same sites with zero opposition. They contribute $T=G_m=E_0$ equal to the line of $\sigma=\tau+\rho$, all scalar directions on the plane, no defects and zero indices. For $\rho\ne0$ they separate $\tau$ from T. Choose
$$
 Q\subset G_m,\qquad Q+E_0=G_m,\quad \dim(Q\cap E_0)=b,
                  \qquad \sigma\in Q .
$$
Include independent lifts of the necessary old pure-middle tests in $Q\cap E_0$ using fresh coordinates. At such a test the additional fresh contributions to the symmetric discrepancies vanish. The projected components of Q at the original sites are fixed before adjoining extra dummy directions. If $\sigma\in E_0$ reserve one dimension for it. For $\rho=0$ it already accounts for the whole required fixed character in $J_1$. In either case $Q\cap\langle\tau,\rho\rangle=\langle\sigma\rangle$.

The index and middle projection dimensions are
$$
           \dim H_1=e_0+p-z_0+6-d_M,\qquad
           \dim T=e_0+g_m+p-h.                                \tag{5}
$$
The first follows by subtracting $\dim H_1+3(N_\nu-\dim H_\nu)$ from $\dim L=e_0+3d-z_0+p$ to obtain $d_M$. The second follows by projecting L first on FD and then modulo FD. Put
$$
                       n=6-d_M+b+h-z_0.
$$
Take b large enough that $n\ge t+3$. Prescribe n independent private ordinary middle vectors $m_i$ in $T^\perp$, on disjoint pairs of the fresh direct sites, annihilating $\tau,\rho$. At the sites with $\rho\ne0$ choose the opposite evaluations against $\tau$ as in nu.md §9. With $\rho=0$ use any nonzero multiples of the local middle line, which already annihilate $\tau$. For (4) modify the first $t_V$ pairs by adding the old I-supported middle vectors with independent readings under (14) of packet.md. These are still in $T^\perp$. All unmodified pairs have zero old entries. Then choose
$$
             J_1\cap T=Q,\qquad \tau,\rho\in J_1,\qquad
                   H_1\cap T^\perp=\langle m_i\rangle.
$$
Explicitly lift the annihilator of the $m_i$ in $U_1^*/T$ including the image of $\tau$ when necessary, and add Q. Its dimension is $N_1-\dim T-n+g_m+b=N_1-\dim H_1$, as required. There is ample room for the independent vectors and spare exchanges by increasing the number of fresh direct sites, which does not change n. Thus $H_1\cap E_0^\perp=H_1\cap G_m^\perp$.

The B group now projects onto exactly the admissible matrices in FR, with ambiguity $Q\cap E_0$. Indeed subtract a local lift in $*\oplus FD$ with the same middle; the departure of such a B class is then in X and killed by $\delta_M$, so zero by (2). Conversely every admissible matrix can be lifted with middle in Q by $Q+E_0=G_m$. Therefore
$$
            \dim B_M=6-j+b,\qquad
            \dim A_M=6-j+b-d_M=n+t+(a-h).                     \tag{6}
$$
The last summand counts further A rows with ordinary middle components independent modulo the n pure ones, by (3).

## 2. One terminal scalar

Use the local hypotheses of packet.md §§4–6,10 with the following explicit sign provisions. Both ordered scalar letters must come from compatible actual comparisons at the indicated places and the old Brauer sums must vanish. The pure last discrepancies must vanish on the plane tests by the specified order; in the smaller test the pointwise unordered direction is required. For a symmetric $S\in\mathscr C_0$ require the local middle-corrected trial criterion of packet.md (9) or its ordered variant (17), with the two split provisions there. The first of the dual-bottom equations in (12) now has coefficient $\nu$. Check local solvability even at a nonsplit $\chi$ place if $\nu=\chi$ locally, or use restriction through the two sign fields. The same warning applies to plane divisions in the ordered variant. The second equation still has trivial coefficient. These are local hypotheses, not rank consequences. Full local comparisons permit the direct projection argument of packet.md §6.

Under these hypotheses the terminal operation of nu.md §§2–10 applies as follows. The scalar first spaces are exactly $(R,0)$. Use the same order and the nonnormal cubic norm procedure, at $\chi=+,\nu=-$ preliminary and terminal places. The scalar or plane local groups vanish to every precision there. The middle frozen calculation and elementary prescriptions are unchanged. In particular both scalar classes are genuine. The packet comparison (8) of packet.md is unchanged with the signs inserted. The first action on the plane is scalar, V projects away, and the movement row is $-(r^t,0)$ in the middle equation. Its prescribed last $V$ entry is locally fixed. A last change on V by any R entry is removable by the true scalar inclusion, as is the change on the separate companion and the true U projection. As in packet.md §10 one need not alter the ordered letter when using the smaller test. Every middle test admits a zero-row partner by $H_1\cap E_0^\perp=H_1\cap G_m^\perp$. Subtract this test, leaving only a settled pure plane test. The equations and terminal variation of the zero-row terms are exactly nu.md §6.

We spell out the primary pairing controls. Realize the $\nu$ graph first, then the ordinary middle graph, introducing all private $m_i$ last by the two-prime exchanges of nu.md §9. All $\gamma$ classes in (3) are literal by then. For the $t_f$ rows the middle primitive is, up to the common nonzero sign,
$$
                     d\Delta_j=\alpha\cup\gamma'_j .
$$
The $\gamma''_j$ component is invisible because the first upper movement on V vanishes. Local solvability follows from a local lift of the plane row and global solvability from degree-two injection. The reading against each private row at its introducing prime is set freely by the commutator between a dual of $\alpha$ and a dual of $\gamma'_j$, precisely as in nu.md §9. This includes the modified private rows: their extra old readings are fixed and can be subtracted. Thus prescribe the identity block with the next $t_f$ private rows and zero against all others. For the $t_V$ rows use (16) of packet.md instead. By the true projection the global lift of a pure middle can be taken with U identically zero, so the only reading is the sum of $\gamma_i$ against the local second-letter maps at I. This gives the nonsingular block on the first $t_V$ private rows and zero on the others. This proof works with $\rho=0$: the private middle characters have trivial coefficient, independent by sign of all scalar gauge tests, and their nonzero local values suffice for the transfer in nu.md §10.

The unrestricted alternating entries among all n private rows and the $a-h$ further representatives in (6) are set by independent duals to their ordinary middle components at the terminal primes. Indeed the product primitive has differential the **whole** residual product, with the additional plane products of two $\chi\nu$ components. They vanish on these duals, and at the prescribed primes their cohomology vanishes. Thus the calculation on the square of the Frobenius in nu.md §§5,8 is unchanged. Set the first t private rows to pair to zero with every one of these representatives including each other. They pair perfectly against (3). Their cross terms with the $a-h$ rows can thus be used to eliminate any entries between (3) and those mixed rows by adding the first t private rows to the latter. The remaining alternating matrix can be made nonsingular except for the selected $c_0$ unmodified private rows as stated below.

In B the pure rows are the marked plane, the two true $VR$ and the symmetric subspace $\mathscr C$ of packet.md. In addition reserve the torsion $t_e$. The remaining rows have independent middle projections modulo $\tau,\rho$, and admit arbitrary mutual alternating entries by the opposite-sign duals. Split off the nonsingular part on $\mathscr C$, pair its remaining part modulo $\mathscr C_0$ against the necessary complementary directions, and complete the free block. The value $c_0=\dim\mathscr C_0$ is independent of the number of dummy rows, by the fixed old choices and direct discrepancies. Choose the parity of b by $b-j\equiv c_0\bmod2$. Both alternating completions now work: the B dimension outside the four reserved directions minus $c_0$ has parity $b-j-c_0$, and the A dimension after removing the $2t$ block minus $c_0$ has the same parity by (1). Take only unmodified private rows for the A radical.

The simultaneous secondary comparison against this private radical and the fourth comparison against $\mathscr C_0$ now use nu.md §§7–10, in particular the transfer for the ordered square when no coupled direction is present. Only the first two coordinates of each plane trial enter the secondary equation, by the upper movement row. The fourth coefficient identity is packet.md (11) and the calculation following it. The additional V letter sees only the U dual entry there. Restriction to both sign fields proves the identities with the indicated signs, since all changes are by factors of degree dividing four. The resulting finite obstruction calculation and the last scalar absorption are packet.md §§5–6. All these changes are group prescriptions before the one norm choice and use the same global scalar twist.

The arithmetic scope of §§1–2 is (1), (2), the pure-plane controls described after (3), the explicit local requirements at the beginning of §2, and the graph and terminal assumptions of nu.md and packet.md. No statement about finding those local data in every sign configuration is implicit in this criterion.


## 3. A parity schedule when the extra sign splits at three

Assume now $k_0=\mathbf Q$ as the initial field, with $\nu$ split at three. Keep both signs globally by realizing the prescribed completion algebra disjoint from the fixed fields as in middlestart. Assume a Brauer–Manin family and the local geometric normalizations of the unequal packet notes. More precisely, over $\mathbf Q_3$ and K use the ordinary one-sign hypotheses of C28/packet.md, C13/packet.md, C28/positive-packet.md and their compact supplements C13/formal.md, deep.md, ax.md, unram.md, C23/positive.md, low.md, C28/ramified-long.md, as appropriate. Use the compatible lift of $\nu$ on the two identically signed copies. Away from three retain the tangent times both-sign algebra, and apply the local one-sign computations after the signs have split. The following schedule does not assume the existence of tame movement, a nonzero opposition, or any class-number condition beyond those arithmetic hypotheses.

### 3.1. Indices

Over the constructed working field the indices are
$$
              d_E=\sum_v d_v(E),\qquad d_M=-1+\sum_v d_v(M).
$$
At a complex place the pair is $(-1,-4)$. At a real place it is $(-1,-3)$ for positive $\nu$ and $(0,0)$ for negative $\nu$, by the invariant dimensions in $A_E$ and $B_M$. At positive split copies above three the pair is one half and twice the local degree. Away from three both-sign split copies have index zero. At a fresh good place with unramified signs and with normalized first and line data trivial after splitting the signs, prescribe a ramified scalar. Then
$$
\begin{array}{c|cc}
  (\chi,\nu)&d_v(E)&d_v(M)\\ \hline
  (-,+)&-1&-2\\
  (-,-)&+1&+4\\
  (+,-)&0&0
\end{array}                                                     \tag{7}
$$
Here the signs denote Frobenius at the prime. Indeed over the split field the first conditions are all equal to the scalar ramified line, by kernel division and local dimension. Its inertia character has type $\chi$. For $(-,+)$ only the middle line descends in B, with kernel dimension three. For $(-,-)$ all four descend, with zero-dimensional kernel. In both cases the line action before the scalar change has order at most two, giving an actual comparison from a fixed line, and after sign restriction one may arrange the normalized data zero by the pure involution Frobenius choice. The first two rows can be used arbitrarily often by Chebotarev. Thus **any** initial $d_E$ can be brought to two, preserving the parity of $d_M$. The resulting sites are direct, with $r=0$, hence cost no defect, and support the literal zero comparison in a compatible local frame. As in the one-sign schedule the last ray-class adjustment for the common scalar uses a both-positive site with trivial line action.

At a specified old tame place add odd-degree components killing the line three-parts and normalized first data after adjoining the signs. These exist by the Sylow fixed-field argument of tamebalance, with degrees made equal by odd unramified extensions and common powers of three. If needed include the finite quasi-unipotent inertia data so that, after splitting both signs, inertia is unipotent. For sign image generated by unramified signs use a ramified scalar as in (7), with the same descent computation. This computation requires only the torsion comparisons, since the first data after sign restriction are trivial and the independent ramified lines already exhaust the split local image. If $\nu$ is ramified then the plane and scalar coefficient spaces are zero by the local Euler characteristic (both $\nu$ and $\chi\nu$ are ramified). With $\chi$ split the middle contributes zero index. With $\chi$ nonsplit one has the following useful choice:
$$
        (d_v(E),d_v(M))=(0,1)\quad\text{or}\quad(0,0).          \tag{8}
$$
Indeed a ramified scalar supplies the whole ramified $\chi$ line on the middle by division, and the first kernel has no invariants. For trivial scalar no ramified middle survives. To check this last fact, work over the sign field and normalize by the good elliptic action. If unipotent inertia is nontrivial, its saturated rational image is the toric isotropic line of the mixed factor, as in C13/direct.md §3.1. Projection of the rational Tate space onto the additional scalar is unramified, so this assertion also holds on the packet. The reduction of the primitive line is stable under the extra involution with $\chi=+$, hence lies in F: the alternative e line is not isotropic. Every local first Kummer at a tame site can be read by division of a torsion representative in the rational Tate space modulo its integral lattice, since the local group has an open pro-residue-characteristic subgroup. The inertia change in the integral lattice therefore reduces into F. Thus its middle is unramified, and a $\chi$ class unramified downstairs is zero. The argument after sign restriction detects ramification since the ramification degree from the signs divides four. If inertia was trivial the same conclusion is immediate. Both choices have actual comparisons from a fixed line, since the line image is a two-group acting on 27 lines.

### 3.2. Retained profiles and additional places over three

Retain M copies of the full tangent and both-sign algebra of degree eight at each old finite place, with $3\nmid M$. At three this consists of two ordinary packages of degree four per copy. Use the following options.

* In the active negative-short toric case take the rational and unramified cubic prescription of packet.md §9.1 per package. The same option is used in any positive-short case to which that toric comparison applies. The exceptional set I satisfies (4) and lies on the U deficit. Its pair of indices per package is $(3,5)$. Additional odd degrees divisible by three at this place can be filled by the same unramified cubic choice, each of packet index four. For these additions the invariant is zero. Thus they add only the allowed type of missing U directions.
* In the compact cases use the retained split packages or the literal rational replacements of the cited local comparison as applicable. A retained degree-four package contributes $(2,8)$ and each replacement has integral indices. The total over $2M$ packages has even packet index. For the additional degree use an odd donor after killing all fixed constants and lines, as in packet.md §9.2 or C13/deep.md §5. Its packet index is $4q-2$ or $2el-2$, hence even. The wild donor dimensions may be large without any upper bound from the initial scalar index, by (7). At all these sites the required first, lifted and symmetric comparisons are the same one-sign comparisons since $\nu$ is split.

In both cases the old Brauer sum is retained. On the copies over the field of $\nu$, passage from one sign embedding to the other negates both elements of r, fixes the center, and fixes $\delta_S$ on the corresponding trial. The same true lifts may be transported through the sign involution. Thus the readings of a fixed projected matrix on conjugate components agree, as in C13/result.md §6. This observation is needed in low.md §4.3. The number of equal copies is prime to three. Rational replacements and additional trivial-line or cyclic comparisons use precisely the invariant identities of the corresponding one-sign proofs.

At a missing-f donor or original compact profile where $U'D$ and VD are present, the map in (2) is injective by choosing its $f'$ part exactly as in packet.md §2, since $j=0$, $h\le z_0$ and X is detected on f. The possible failure of surjectivity costs only the $t_f$ rows of §1, removable by §2. At the C13/deep.md donor there is no X and the U projection is onto. In the active negative-short toric case (4) handles the missing projection. In the rational replacement of C28/ramified-long.md the U projection is onto as well; X is zero at the rational sites since $\tau\ne0$ there, its local annihilator in the additive space is exactly D, and a pure plane is orthogonal to the plane division rows over the sign extension. In all cases use the local order and fourth comparison of the one-sign application. All rank and sign assumptions in these applications concern the indicated actual local profiles.

### 3.3. Total degree

If $\nu$ is real choose total degree $8M+d$ with d a sufficiently divisible odd power of three, and one real place. At three use the odd supplementary degree of §3.2. At every original tame place use an odd component of degree d as in §3.1, choosing the zero option of (8) wherever necessary. All finite packet indices together are even. The archimedean packet contribution is odd, so $d_M$ is even by its constant $-1$.

If $\nu$ is imaginary, there is a tame prime $p\equiv-1\bmod 3$ ramifying in $\nu$. Indeed write $\nu$ by the class of $-m$ with m squarefree positive. Splitting at three implies $m\equiv-1\bmod3$, so at least one such prime divides m. This includes the possibility $p=2$. Choose total degree $8M+2d$ and all archimedean places complex. Use two identical supplementary packages at each old place, except that at p choose the two distinct options of (8) once each. This gives odd finite packet contribution, so again $d_M$ is even. All normalizing field and class-group enlargements use the original prescriptions with the fixed field retained and localization injective, as in nu.md §1. The prescribed total degree is prime to three in either case.

Finally apply (7) for $d_E=2$ and §§1–2 on the single scalar. In particular this extension of the packet arithmetic does not introduce a Schinzel assumption beyond the supplied norm-prime input. The conditional result in §3 assumes the one-sign packet geometry after splitting $\nu$ and its stated local and finiteness hypotheses. It does not apply automatically when $\nu$ is nonsplit at three.


## 4. Supplementary degrees with a nonsplit extra sign

Here are the parity and rank calculations with no assumption on movement at three. They apply **once** the original local comparisons and, where indicated, the displayed auxiliary first profile are supplied. They do not prove those local comparisons.

### 4.1. The case with a tame toggle needs no new three-adic donor

Assume some $p\equiv-1\bmod3$ ramifies in $\nu$. Take total degree $8(M+d)$ with M prime to three and odd, and d a sufficiently divisible odd power of three. At every old place use $M+d$ copies of the retained degree-eight comparison, except at p where one keeps M copies and uses eight odd degree-d components as in (8). Use the nonzero option once and the zero option seven times. Take the working field totally imaginary. Thus the index contributions at three are even in total by literal repetition, the other retained contributions are zero away from three and infinity, and the odd contribution at p cancels $-1$. The old sums are preserved since $3\mid d$. This bypasses **all** additional three-adic profiles, including when $\nu$ is nonsplit at three. The same argument works if a few identical degree-eight packages must first be combined, by multiplying the number of copies by a common factor prime to three and adjusting the number of pairs at p. The ranks and lifts of the repeated comparison still have to satisfy §§1–2. In particular a single missing U direction paid by R at one copy cannot automatically be repeated. One can avoid repetition of that direction by using a replacement supported on a distinct profile with full U projection, or use (4) with the requisite local pairing.

### 4.2. Local arithmetic at odd supplementary degree

Suppose $\nu$ is nonsplit at three. Take an odd field $D_0/\mathbf Q_3$ of degree $el$, ramification e, residue degree l, with $e,l$ odd and $3\mid e$, killing the fixed cubic data over the signs. The degree can be taken a sufficiently divisible power of three in the usual Sylow construction when that suffices to kill the data. Put $H=D_0(\zeta,\sqrt\nu)$, so $v_H(\lambda)=e$. For the two independent local signs the residue degree of H is $2l$, while for coincident signs it is l. Write
$$
       q=(e+1)l/2,\qquad w=(e-1)l/2,\qquad q+w=el .
$$
For a scalar $C$ of nonzero valuation modulo three on H, the scalar space $\mathcal D(C)$ on H is generated on the associated grades by its valuation line C and the full residue spaces on the grades $1\le j<3e$ with $j\equiv-v_H(C)\bmod3$, as in scalarcluster:main. The opposite $\mathcal D(-C)$ has the other unit grades, so they intersect in the line of C. Restrict the descended Kummer classes to H. For a character $\omega$ of the sign group, a cohomology coordinate with coefficient $\omega$ on $D_0$ gives the $\chi\omega$ part of the **cube classes**. Thus the middle in B uses invariant cube classes, and each plane coordinate and the scalar in A use $\chi\nu$ cube classes.

For independent signs let $s$ be tame inertia acting negatively on $\lambda$, and let $u$ be the unramified generator fixing $\lambda$. A uniformizer may be chosen in $D_0(\zeta)$ on which s acts by negation, by taking $\lambda$ times an element of $D_0$ of valuation $(1-e)/2$. Then s acts by $(-1)^j$ on grade j and u has two eigenspaces of dimension l. For coincident signs use only s. Define $D,D'$ to be the $\chi\nu$ projections of $\mathcal D(C),\mathcal D(-C)$, and $I,I'$ their invariant projections. With $v=v_H(C)\bmod3$ choose the following possibilities:
$$
\begin{array}{c|c|cccc|cc}
 \nu\text{ locally}& v &\dim D&\dim D'&\dim I&\dim I'&
                  \dim I'+3\dim D &\dim I+2\dim D+\dim D'\\ \hline
 \text{unramified nontrivial}&2&q&w&1+w&1+q&1+4q&1+2q+2w\\
 \text{ramified},\ \nu\ne\chi&1&q&w&1+q&1+w&1+3q+w&1+3q+w\\
 \nu=\chi&1&1+q&1+w&1+q&1+w&4+3q+w&4+3q+w
\end{array}                                                    \tag{9}
$$
The odd grades of $\mathcal D(C)$ for $v=2$ have multiplicity q per chosen unramified eigenspace, the even ones w, with the two exchanged for $v=1$. The valuation line contributes just to the invariant part. This proves the table and uses exact projection since the sign group has order prime to three. In particular the intersection of D and D' is zero in the first two rows and the C line in the last. Either valuation gives the same parities of the final two columns, but the displayed choices ensure $\dim D\ge\dim D'$.

For the last two columns suppose respectively that the local B condition in the packet is
$$
   e I'\oplus FD,\qquad\text{or}\qquad
   e I\oplus f'D'\oplus U'D\oplus VD,                           \tag{10}
$$
where $f'=f+cV$, $U'=U+c'f+c''V$ is an adapted basis. Their dimensions are exactly $d_v(M)$ since neither $\chi$ nor $\nu$ is trivial. Similarly $d_v(E)=\dim D$. In the first case $h=z_0=0$. In the second $h=w$, $z_0=q$ by the intersection just computed. The true projection is full in each case. At these auxiliary sites $r=0$ and all fixed line data are killed, so they cost no j and add no symmetric readings from the first movement. In (2) a transposed site is paid entirely on its own coordinates: map the scalar departures $D'/(D'\cap D)$ injectively into $D/(D\cap D')$ through the free linear map M and project to the $f'$ deficit. This is legitimate even if j is nonzero at other places since every element of R restricts to zero here. The map extends arbitrarily to a complementary space, and ordinary first tests or comparisons supported on other sites are unchanged. The leftover f projections are exactly of the allowed kind in §1. In this paragraph a zero comparison on the auxiliary sites is used, and the hypotheses on the trial and its two equations in §2 still apply. With $r=0$ the first equation has zero right hand side even at $\nu=\chi$.

### 4.3. Global parity without a tame toggle

Assume now that there is no prime as in §4.1. Write the square class of $\nu$ as $\epsilon 3^a m$ with $\epsilon=\pm1$, $a=0,1$, m positive squarefree prime to three. Then $m\equiv1\bmod3$. For $\epsilon=+1$ the local sign is split or ramified independent of $\chi$. For $\epsilon=-1$ it is unramified nontrivial or coincides with $\chi$. This follows from the square classes of units of $\mathbf Q_3$ and $\chi$ being represented by $-3$.

Use degree $8M+d$ as in §3.3 with an even M prime to three, one real embedding and a single odd supplementary component at three of degree $d=el$. In the nonsplit cases use either local profile (10), or any other profile of the indicated packet parity satisfying §§1–2. At every other old finite place the odd components of §3.1 may be chosen with even packet contribution. The two cases in the last two columns of (9) have the **same** parity in every row because $q+w$ is odd. For real $\nu$ the supplementary packet contribution is even and the real place contributes $-3$. For imaginary $\nu$ the supplementary packet contribution is odd and the real place contributes zero. Thus $d_M$ is even including the global $-1$. The scalar condition $d_E=2$ is then attained by (7), which does not change that parity. This checks the two global index equations without any upper bound on d, q, the number of unavoidable old places, or the size of $d_M$.

### 4.4. Initial scalar and old evaluation images

For clarity, the initial scalar choice referred to above uses middlestart.tex:145–186 with a simplification. The testing space for the prescribed $\chi$ class with specified residues outside the original set is the full group of ordinary additive characters unramified off the original set. The joint line and sign image has **no** nonzero homomorphism to $\mathbf F_3$: the two generators modulo the center are negated by the extra involution, and their commutator is the center. Consequently evaluation on the joint kernel realizes any required functional. A single extra positive split place with trivial line image pays the whole discrepancy. If the discrepancy is zero the place may be omitted. This procedure prescribes no order of a selected ideal class in advance. The injective localization and simultaneous exchanges used later are the four sign components of the usual enlarged set in grassmann:formula, as in nu.md §1. In particular no new restriction on the ray class of a prime in the nonnormal cubic norm argument has been introduced.
