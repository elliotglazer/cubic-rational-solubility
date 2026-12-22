# C25. Exact scalar localization and incidence in the first commuting row

This is a conditional rank argument using [C12/split.md](../C12/split.md) and the **one-polynomial prime-values hypothesis** of [C12/oneprime.md](../C12/oneprime.md). The linear algebra after the localization step does not use that hypothesis. Work in the first commuting row with $\epsilon=+,\delta=-$, and use the normalization of [inert-rank.md](inert-rank.md). In particular $w=e+t,\ D_0=\langle d_0,r\rangle$ with $d_0=e-t$, all norms $-1$, signs $-,-,+$ on $w,d_0,r$, and
$$
  D w=(\tau-\gamma)w,\quad
  Dd_0=(\tau+\gamma)d_0+b r,\quad
  Dr=b d_0+(\tau+\gamma)r .
$$
Write $h=\tau-\gamma$ and $Lw=0,Ld_0=-r,Lr=-d_0$. The character labels $\tau,c,\gamma$ are negative and $b,\psi$ positive. Use the same signed choice of the mark $X=-cw-cd_0+\psi r$ as in (A2). This concerns the mixed factor $W$.

## 1. The split local space

Apply [imbalance.md](imbalance.md), retaining $n$ inert places of the initial seed **before** the terminal switch. More precisely begin with sufficiently many old good inert scalar ramification places with identity rotations and vanishing non-scalar first derivative. Such places are available from the inert construction of C12/original.md §3. Retain their split copies during all preliminary field and marking changes. At the last quadratic extension require just $n$ such primes to ramify in the quadratic extension of the base. At those primes the original cyclotomic quadratic extension was unramified and nonsplit, so remains so. Scalar order is doubled and remains nonzero modulo three. At all other bad places and places at three split the cyclotomic field as in imbalance.md. Disjointness and all signed hypotheses hold as there. The fixed field now has $s_+-s_-=d=n-1$.

Let $S$ consist of the finite split places containing all remaining old bad places, the places above three, all required split probes, and any further split places needed below. At good places otherwise, use the unramified scalar conditions. At each retained inert place use the whole negative line and zero positive line, the conditions of the scalar inertia graph. These are the two scalar conditions off $S$ used for localization. They are orthogonal complements. At complex places there is no degree-one cohomology. At each member of $S$ take one positive-field completion. The space
$$
           V=\bigoplus_{v\in S} H^1(K_{\tilde v},\mathbf F_3)
$$
has dimension $2N$ and is symplectic by the scalar Hilbert pairings. It serves for both signs, whose opposite-sign pairing is the indicated symplectic form up to a fixed unit. Use the local mixed Kummer Lagrangian $\mathcal L\subset V\otimes M$, with $M=\langle w,d_0,r\rangle$ and the dot product (reversing the common sign).

Before the new split probes let $G_0^-,G_0^+$ be the localizations on $S$ of all scalar characters meeting their respective conditions outside $S$. The localized spaces are mutual annihilators by Poitou–Tate. We may arrange injectivity of these two localization maps. Indeed any class in their kernels is unramified outside the original $S$ and the retained inert list. There are only finitely many such classes. Add split good places detecting them by Chebotarev, with unchanged scalar conditions elsewhere. A kernel class for the enlarged list is still in the original kernel, since at the added places it is locally zero. This proves injectivity. The scalar Poitou–Tate dimension formula gives
$$
      \dim G_0^-=g=N+d,\qquad \dim G_0^+=N-d .
$$
For example, with full conditions on $S$ on the negative system and zero conditions there on its positive dual, the invariant difference is $-1$, each of the $n$ retained inert places adds one, and the split places add $N$ after cancelling the archimedean and three-adic terms as in (98). With the positive dual the dimension follows by annihilation.

Set
$$
 P=\langle c,\gamma,\tau\rangle\subset G_0^-,\qquad
 Q=\langle b,\psi\rangle\subset G_0^+ .
$$
These have dimensions three and two. In this note the letters $P,Q$ stand for scalar subspaces only. We use the orthogonal complements in $V$.

## 2. Realizing an arbitrary localized subspace

For the terminal splitting and scalar-source freedom of C12/split.md and C26/oneprime.md §§1–3, the following converse to the dimension calculation is useful. One may realize any $g$-dimensional $G$ with
$$
                 P\subset G\subset Q^\perp                          \tag{101}
$$
as the terminal negative scalar space on $S$, with positive scalar space $G^\perp$, both injectively localized. Here the terminal scalar conditions at new split primes are the single line given by the new scalar derivative. All character spaces below initially have the old conditions off $S$ and the switches. Include every bad prime of the constructions in the protected finite set, with the nonsplit places as prescribed above or good unramified.

Write $A_0=G\cap G_0^-$ and choose $m=g-\dim A_0+1$ main prescribed split primes. Choose old negative evaluations $C:G_0^-\to\mathbf F_3^m$ surjective with kernel a hyperplane of $A_0$ containing $c,\gamma$ but excluding $\tau$. For the first $m-1$ main primes let $R_i$ be representatives for a basis of $G/A_0$ inside $G$, and put $R_m=0$. At the main primes require the old positive evaluations dictated by global reciprocity with the localizations $R_i$ and negative single-prime inertia sources. In particular the evaluations kill $Q$. The simultaneous choices are possible by the root-field property of C12/split.md, (155) and §4. Indeed the negative evaluations kill $c,\gamma$ and the positive evaluations kill $b,\psi$, precisely the forced elementary readings here. The old signed systems are independent. Prescribe in addition the angular $Z$ character of (157) to give the last basis column of $\mathbf F_3^m$. Order and orientation are normalized at each selected embedding of the root field. In the fixed-field ray calculation use the full $S$ of §1.

For detail, the negative sources $\beta_i$ with unit prescribed inertia at prime $i$ and zero at every other main prime can be taken with localization $R_i$ on $S$. They are unramified away from the old sites and that prime and obey the prescribed old conditions outside $S$. The only obstruction to these simultaneous local data by scalar Poitou–Tate is pairing with the positive space having unrestricted conditions on $S$ and unramified conditions at the new primes. This is exactly the old positive space in §1, and we chose its evaluations to make these pairings zero. At auxiliary zero-evaluation primes take zero old localization. Include the ramification of the old spaces in the initial data; at the retained inert sites their conditions are automatic for unramified positives only if their Frobenius vanishes there, which is imposed in the old positive space.

For a specialized parameter use $\xi$ for the negative angular scalar change, normalized to have inertia one at every new prime including the one residual split prime. It has zero localization on $S$. There is also a positive angular character with inertia one at every new prime in the same frames, whose graph defect is the angular reading $Z$. These are the two sign weights in C12/split.md §3. The old negative evaluations and both angular readings at the residual prime are minus the corresponding sums at the prescribed primes by reciprocity over the root field. Thus every candidate negative scalar character is uniquely written as
$$
                     x+\sum_i a_i\beta_i + t\xi ,
$$
with $x$ in the old negative space. The residual inertia determines $t$. At the prescribed primes its graph equations are
$$
         C(x-t\tau)+M a=0 .
$$
Indeed the graph defect of $\xi$ is the negative of the old $\tau$ reading. The remaining equation, after imposing the prescribed equations, is $Z^{\mathsf t}a=0$ by pairing against the positive angular character and using reciprocity. Pairing against its local graph defects at the switches gives this equation, since their sum is zero, its localization on $S$ is zero, and all the other local conditions are orthogonal.

The matrix $M$ can be taken zero after elimination of zero-evaluation auxiliaries, exactly by the scalar-source procedure of C26/oneprime.md §3. In this single sign pair the diagonal entries can also be set directly by the local scalar units. For the off-diagonals use the positive and negative single-prime sources and the independence from the older data by their private ramification. Reciprocity determines the reverse entries on the transpose system up to the fixed old localizations. The two independent signs on the split components permit choosing both off-diagonal entries on the negative system. All additional angular readings on auxiliary primes may be taken zero, and their source localizations are zero, so elimination changes neither the last equation nor the localization.

These equations with $M=0$ now say $x\in A_0$, $t$ uniquely determined by $x$, and $a_m=0$. Localization is $x+\sum_{i<m} a_i R_i$, proving the asserted negative realization with zero kernel. The positive image is its annihilator. Reapplying the scalar dimension formula of §1 with the same $S$ gives zero kernel on the positive side as well. This proves (101), using the prime-value hypothesis only to implement the switch after all finite data are prescribed.

Consequently the two mixed spaces localize as
$$
 \begin{split}
 A(G)&=\mathcal L\cap(G w+Gd_0+G^\perp r),\\
 B(G)&=\mathcal L\cap(G^\perp w+G^\perp d_0+G r).
 \end{split}                                                       \tag{102}
$$
They have dimension difference $d$. Local couplings at old places are retained in $\mathcal L$.

## 3. Proper supports and the forced projections

Write $T_A=P w+P d_0+Q r$, $T_B=Q w+Q d_0+P r$. Put $a=\dim(\mathcal L\cap T_A)$ and $b_*=\dim(\mathcal L\cap T_B)$, and let $\epsilon_w,\epsilon_L$ be the indicators of $cw\in\mathcal L$, $LX\in\mathcal L$, respectively. These memberships on $S$ are the full seed tests since other conditions split along the three scalar coordinates. The labels involved are unramified off $S$ except for the scalar at the retained old inert places, where the indicated first classes are permitted.

For $D=w$ or $D=D_0$, use $\mathcal L_D=\mathcal L\cap(V\otimes D)$ and the projection $\operatorname{pr}_D$. The following identities are exact:
$$
 \begin{array}{c|cc}
 & T_A|_D\cap\operatorname{pr}_D\mathcal L &
    T_B|_D\cap\operatorname{pr}_D\mathcal L\\ \hline
 w&\langle h w,cw\rangle&0\\
 D_0&\langle Dd_0,X_{D_0}\rangle&
                       \subseteq\langle Dr,LX\rangle .
 \end{array}                                                       \tag{103}
$$
Here $X_{D_0}=-c d_0+\psi r$. To check the inclusions, use the two old split probes where $\gamma=0,\ b=-a_q\psi\ne0,\ c=a_q\tau$, with both choices $a_q=\pm1$. At the third axis $b=\psi=c=0$ and $\gamma\ne0$ is unramified. The scalar $\tau$ ramifies at all three. A positive additive character from $Q$ is unramified there. At the first two probes the local graph on $w$ is $\tau$ and on $D_0$ has diagonal $\tau$ and off-diagonal $b$. At the third, the two diagonal scalar lines are $h$ and $\tau+\gamma$. In the $w$ projection, the first two probes exclude $Q$ and the third forces the $\tau,\gamma$ coefficients to be opposite. On $D_0$ a candidate in the first column has $d_0$-coordinate $u\tau+v c+l\gamma$ and $r$-coordinate $f b+g\psi$. The first two graphs force $f=u,g=-v$ and the third forces $l=u$. Swapping coordinates gives the second column. Actual projections of the two torsions and $X$ prove every claimed equality.

Since the old torsions and $X$ already belong, (103) yields
$$
 \begin{split}
      a=3+\epsilon_w,\qquad b_*=1+\epsilon_L,\\
      a_w=a_{D_0}=1+\epsilon_w,\qquad
      b_w=0,\qquad b_{D_0}=1+\epsilon_L ,                            \tag{104}
 \end{split}
$$
where $a_D,b_D$ count intersections of the indicated fixed-label spaces with $\mathcal L_D$, with the other coordinate block literally zero. In particular every projection in the first column of (103) extends to an element of $\mathcal L\cap T_A$. In the second column the only possible failure to extend is $LX$ when $\epsilon_L=0$.

The two deficits
$$
         \delta=N-\dim\mathcal L_w
                  =2N-\dim\mathcal L_{D_0}                          \tag{105}
$$
agree by the Lagrangian condition. The local space splits as the direct sum of its two intersections precisely when $\delta=0$, and $\epsilon_w=0$ forces $\delta\ge1$ by (103). When $\delta>0$ it may be made arbitrarily large by retaining repeated split copies of a coupling place in preliminary field extensions before choosing the last field. For example one may use further quadratic extensions split at every protected finite place, disjoint from the finite marking fields. Retain enough initial old inert places for the final choice of $n$.

## 4. Incidence calculation

Choose $G$ uniformly among (101). Here are upper bounds, with relative errors tending to zero as the number of repeated axis probes and $N$ grow. There are only finitely many fixed-dimensional support types throughout. We count vectors beyond the inherited ones, normalized by dividing by $3^a$ for $A$ or $3^{b_*}$ for $B$. The resulting count is the size of the quotient by the inherited subspace minus one. A vector of $A$ has negative scalar coordinates on $w,d_0$ and positive scalar coordinate on $r$. Its support modulo labels is the smallest signed coordinate subspace $D$ permitting a representative in $(V\otimes D)+T_A$. The two occurrences of the same sign are taken together in this definition. For $B$ reverse the signs and use $T_B$. Write $M$ for full support.

The contributions of the three indicated supports are bounded above by $(1+o(1))\,3^\nu$ with the following exponents:
$$
 \begin{array}{c|cc}
       D&\nu_A(D)&\nu_B(D)\\ \hline
       w&d-\delta-1-\epsilon_w&
                          -d-\delta+2+\rho\\
       D_0&-\delta+\epsilon_L-\epsilon_w+\rho&
                             -\delta+1-\epsilon_L\\
       M&d-2+\epsilon_L-\epsilon_w&
                            -d+2+\epsilon_w-\epsilon_L
 \end{array}                                                       \tag{106}
$$
Here $\rho=\dim(T_B|_{D_0}\cap\operatorname{pr}_{D_0}\mathcal L)-b_{D_0}$ satisfies $0\le\rho\le1-\epsilon_L$ and $\rho=0$ if $\delta=0$. All other support types give $o(1)$ in this normalization.

For the proof let $p=\dim P$, $q=\dim Q$. For a support of $A$ let $i,j$ be its negative and positive dimensions. On quotienting by $P,Q$, the condition on $i$ independent vectors and $j$ independent annihilating functionals is imposed on a random $(N+d-p)$-plane in $Q^\perp/P$ of dimension $2N-p-q$. Thus provided all pairwise scalar orthogonality equations hold, the probability is
$$
         (1+o(1))3^{-i(N-d-q)-j(N+d-p)+ij}.                          \tag{107}
$$
Indeed after imposing containment of the $i$-space one chooses a plane of dimension $N+d-p-i$ inside the common kernel of the $j$ functionals modulo those $i$ vectors. The quotient of the two Gaussian binomial coefficients gives (107) by cancellation in the product formula. For $B$ use $G^\perp$ in place of $G$, hence signs of $d$ and roles of $p,q$ are interchanged. In particular the swap refers to the coefficient spaces, retaining the coordinate order $w,d_0,r$.

For full support in $A$ the necessary linear conditions before the two quadratic orthogonality equations are precisely $Y\in\mathcal L\cap T_B^\perp$, of dimension $3N-2q-p+b_*$. For $D=w,D_0$ subtract an inherited lift of the complementary projection, possible by (103). This leaves a class in $\mathcal L_D\cap(T_B|_D)^\perp$ with all fixed linear conditions. The resulting vector count normalized by the inherited subspace therefore uses the divisor $3^{a_D}$. Its numerator has linear dimension
$$
            N\dim D-\delta-iq-jp+\dim(T_B|_D\cap\operatorname{pr}_D\mathcal L) .                             \tag{108}
$$
This uses $(\mathcal L_D)^\perp=\operatorname{pr}_D\mathcal L$ in the symplectic space on $D$. For $B$ interchange the labels. The corresponding linear rank uses $T_A|_D\cap\operatorname{pr}_D\mathcal L$ of dimension two. When $D=w$ the complementary projection can cost the additional factor $3^\rho$, giving at most that many affine translates of the pure space after subtraction of inherited classes. Each nonempty translate admits the same linear bound.

The quadratic equations are the $ij$ pairings between negative and positive scalar components. Their simultaneous vanishing costs the fraction $3^{-ij}(1+o(1))$ as an upper bound, before restricting to vectors of exact support. Indeed on an old first-axis probe the three local entries of $Y$ are
$$
       \tau m_w,\quad \tau m_d+b m_r,\quad b m_d+\tau m_r
$$
for arbitrary residue scalars $m_w,m_d,m_r$. The two scalar Hilbert pairings are
$$
       (\tau,b)_v\,m_w m_d,\qquad
       (\tau,b)_v\,(m_d^2-m_r^2)
$$
with nonzero common coefficient. Every nonzero combination has rank at least two. For $D_0$ retain just the second, and for $w$ there are no such equations. The same formulas hold with the opposite sign assignments upon reversing pairing order. Each retained copy of this probe contributes independently before the fixed number of further linear conditions, which reduce any rank by at most twice their codimension. The elementary quadratic Gauss bound follows by squaring the absolute value of the normalized exponential sum and averaging the linear differences: it is at most $3^{-R/2}$ in rank $R$. Additive orthogonality over $\mathbf F_3^{ij}$ gives the claimed factor, also for affine translates.

A different proper signed coordinate subspace is nondegenerate for the dot product: the two-dimensional equal-sign plane has anisotropic form over $\mathbf F_3$. Such a subspace is not preserved by the $b$-coefficient matrix, which kills $w$ and exchanges $d_0,r$. On a first-axis probe the dimension of its pure intersection with the scalar graph is strictly smaller than the dimension of the subspace, since inertia must belong to that subspace and its image under this matrix must still lie there. At every other split place its local intersection has dimension at most half of its symplectic ambient dimension by isotropy. Thus the total deficit grows arbitrarily large on repeating these probes. Adding arbitrary shifts by fixed labels costs bounded dimension, while (107) gains the growing deficit. There are finitely many such subspaces.

Combining (107), (108), and the factor $3^{-ij}$ gives (106). For example the $D_0$ bound on the $A$ side has exponent $-\delta+(1+\epsilon_L+\rho)-(1+\epsilon_w)$. The extra $3^{ij}$ from (107) is cancelled by the quadratic constraints, including at full support.

## 5. Immediate consequences when there is local coupling

If $\delta>0$, increase it by repeated copies as in §3. Then proper-support contributions are arbitrarily small, for bounded $d$. The full-support exponents in (106) are $d-a+b_*$ and $-d+a-b_*$. Whenever $d\le a-b_*$ the expected excess on the $A$ side is therefore less than two for sufficiently many copies. A nonzero quotient has at least two nonzero vectors, so some $G$ has $\dim A(G)=a$. When $d\ge a-b_*$ the same argument gives $\dim B(G)=b_*$. The other dimension is determined by $d$.

In particular with $d=2+2\epsilon_w-2\epsilon_L$ the two dimensions are
$$
      \dim A(G)=a+\max(0,\epsilon_w-\epsilon_L),\qquad
      \dim B(G)=b_*+\max(0,\epsilon_L-\epsilon_w).
$$
For $\epsilon_w=\epsilon_L=0$ these are $3,1$, consisting just of the two torsion spaces and the mark. This suffices for the rank-one mixed bound. For a single flag one still needs the additional class in that sign to pair nontrivially with the indicated exceptional class. If both flags occur the displayed minimal dimensions $4,2$ leave no independent partner in either sign. Thus the minimal-dimension conclusion alone is then insufficient. When $\delta=0$ there is an additional issue since $d$ occurs entirely on the $w$ coordinate and $D_0$ has signed dimension difference zero separately. These cases need a different use of the count.

## 6. Forcing the required partners when $\delta>0$

An additional second-digit condition resolves the flag issue in §5. Let $A_2,C_2,D_2$ stand for $A,C,D$ of [second.md](second.md) §2 on the kernel of the three rotations on the positive preseed field. The following sufficient hypothesis is on **that kernel**:
$$
                     (D_2,A_2+C_2)\ne(0,0).                         \tag{109}
$$
It says the second action has a nonzero off-diagonal block between $w$ and $D_0$. We use repeated split probes at such a Frobenius, with the two slopes zero and one of second.md §1. Using the same orientation and all prescribed copies is harmless. When there is no flag, (109) is unnecessary.

Let $P_w$ be orthogonal projection onto the $w$ axis. Both $P_w,L$ commute with the whole first action and have signed operator types $+,-$. The classes $P_w X=-cw$ and $LX$ are the two potential extra tests. For each occurring one the row of the primary pairing with any class of the same sign is given by a fixed linear functional on the corresponding localization in $\mathcal L$, denoted $\ell_w,\ell_L$. Indeed apply the operator to the global mixed second cocycle $N$ over the positive field, in the linear coordinates through $\lambda^2$. This is a global second cocycle on the first test. The local discrepancy from an actual lift of the test, modulo the local first Kummer, gives the functional by local duality. At $S$ the local actual lift of $X$ used in $N$ is the fixed near-seed continuation of C12/split.md §2. A simultaneous scalar frame change commutes with the operators. At the new scalar primes $X=0$ and the scalar graph preserves both operators, so the resulting lifts are locally actual. At the retained old inert sites the same graph argument applies, and good unramified sites cost zero. Thus the two linear functionals do not depend on $G$ or on how its switch is realized.

At the new *preparatory* split probes of this paragraph the local first graph is $\tau I$. For slope $a=0,1$ the discrepancies are the unramified coordinates
$$
 \begin{aligned}
       a[P_w,J]e&=a\bigl(-D_2e+(A_2+C_2)r\bigr),\\
       a[L,J]e&=a\bigl(A_2e+D_2 r+(A_2-C_2)t\bigr).                 \tag{110}
 \end{aligned}
$$
Indeed the second torsion derivative there is $J$ up to terms preserving the first axes, and one subtracts the actual local lift as in (69)–(70). The local scalar part does not affect the commutator. These formulas also follow by multiplying the displayed skew matrix of second.md directly. In particular (109) makes each required functional nonzero on $\mathcal L\cap T_B^\perp$ or $\mathcal L\cap T_A^\perp$, respectively. Test against a local graph vector of chosen inertia at slope one. Every old scalar label at this place is a multiple of $\tau$ or zero. If further fixed preseed labels are used, take opposite inertias at the two slopes to kill all their costs, as in second.md §1.

For each occurring flag choose a partner tuple, $Y\in\mathcal L$ for $cw$ and $Z\in\mathcal L$ for $LX$, with $\ell_w(Y)\ne0,\ell_L(Z)\ne0$ when present. Omit variables for absent flags. Enlarge the fixed labels to
$$
       P'=P+\langle Y_w,Y_{d_0},Z_r\rangle,\qquad
       Q'=Q+\langle Y_r,Z_w,Z_{d_0}\rangle.                          \tag{111}
$$
We prove one may arrange $P'\perp Q'$ and that the new fixed spaces on the two sides are exactly the old ones enlarged by $Y,Z$, respectively.

First take the linear conditions $Y\in T_B^\perp$, $Z\in T_A^\perp$ and the individual costs equal to one, possible by (110). For the remaining orthogonality conditions, write $(\, ,\,)$ for the scalar form on $V$. With both flags present the following eight scalar quadratics suffice:
$$
 \begin{array}{c}
 (Y_w,Y_r),\ (Y_{d_0},Y_r),\ (Z_w,Z_r),\ (Z_{d_0},Z_r),\\
 (Y_w,Z_{d_0}),\ (Y_{d_0},Z_w),\ (Y_{d_0},Z_{d_0}),\ (Y_w,Z_w).
 \end{array}                                                       \tag{112}
$$
The remaining $(Y_r,Z_r)$ is determined by isotropy. On copies of the first-axis probe in §4 the first seven forms are independent. The last three among these seven give the monomials $m_w n_r,-m_r n_w,m_d n_r-m_r n_d$ up to the common factor, where $m,n$ are the two independent local inertia vectors. The eighth vanishes on these probes but has arbitrarily high rank on the retained coupling copies by (105): the symplectic quotient $\operatorname{pr}_w\mathcal L/\mathcal L_w$ has dimension $2\delta$. Hence every nonzero combination has arbitrarily high rank, still true after imposing the bounded number of linear equations. The Gauss calculation of §4 shows that a positive fraction, tending to $3^{-8}$, meets all eight equations. With a single partner use only its two quadratics.

The following bad linear events have arbitrarily small total fraction within the original linear conditions, so may be avoided simultaneously with (112). First, the new scalar labels may be required independent modulo the old labels separately on each side. A putative nonzero linear combination of the indicated components in (111) has nonzero inertia as a function of the free inertias at each repeated probe. Membership in a fixed bounded space thus costs growing codimension. Next a possible new fixed-class tuple on the $A$ side is of the form
$$
                    T Y+R Z+Y_0,\qquad Y_0\in T_A ,
$$
where $T$ preserves signs and $R$ reverses them. On each repeated probe its graph condition, after fixing the old-label element $Y_0$, requires an equation with linear part $[T,B(g)]m+[R,B(g)]n$. Any operator failing to commute is excluded at arbitrarily many independent copies of a first-axis probe. The centralizer of the exchange between $d_0,r$, zero on $w$, consists of independently scaling its three distinct eigenlines. Its sign-preserving part is spanned by $P_w,1-P_w$ and its sign-reversing part by $L$. Thus after subtracting an allowed multiple of $Y$, any further tuple has $D_0$-component
$$
             aY_{D_0}+b LZ_{D_0}+(Y_0)_{D_0}
$$
and $w$-component $(Y_0)_w$. For fixed $Y_0$ this requires $aY_{D_0}+bLZ_{D_0}$ to be in a fixed coset of $\mathcal L_{D_0}$. Any nonzero choice of $a,b$ costs codimension at least $2\delta$ before the bounded number of linear restrictions: the image of $\operatorname{pr}_{D_0}\mathcal L$ or of its invertible $L$ transform modulo $\mathcal L_{D_0}$ has dimension at least $2\delta$. For omitted variables do not allow their coefficients. The identical argument with $Y,Z$ exchanged handles the $B$ side. There are only boundedly many operator and label choices. This proves the asserted exact enlarged fixed spaces.

Now choose $G$ uniformly among spaces (101) with the additional requirements $P'\subset G\subset (Q')^\perp$. The same full-support computation gives exponents $d-a'+b_*'$ and its negative, with $a'=3+2\epsilon_w$, $b_*'=1+2\epsilon_L$. At
$$
                          d=2+2\epsilon_w-2\epsilon_L
$$
both exponents are zero. All proper supports have arbitrarily large deficit by the repeated coupling and axis probes. The enlarged label dimensions are bounded, so the argument for the other proper subspaces at the end of §4 applies to all proper subspaces now. The expectation of excess quotient vectors on either one sign is at most $1+o(1)<2$. Thus both attained spaces are exactly the enlarged fixed spaces. No extra field choice is made for the partners; (111) is just an incidence restriction on (101).

On these spaces the mixed primary pairing is zero on torsions and on the mark, which lifts by C12/split.md. Each required additional pair has nonzero entry by the chosen cost and therefore contributes no radical. The two signs are orthogonal by conjugation invariance. This gives precisely the mixed primary radical modulo torsion spanned by the mark. With finite mixed three-primary Sha it follows that $X$ is actual by the signed parity argument. The lower comparison needs a further qualification whenever the mixed first Selmer is larger than the radical, addressed below.

For simultaneous control of the lower projection under the stronger second-digit hypothesis (113), see [axis-partners.md](axis-partners.md).
