# Cutting the three remaining scalar groups after the branch is fixed

This is a conditional rank argument for [C07/direct.md](../C07/direct.md), with the second-stage lower variation in [C08/freeM.md](../C08/freeM.md). It avoids choosing the exchanged points by norm forms. There is one serious remaining gap: the resulting two-dimensional Selmer group of the exchanged curve **over the quadratic field** does not imply that its non-torsion direction is actual Kummer. See §7. The cuts, Euler hypotheses and the gap are separated below.

## 1. Data and target

Use $K=k(\zeta)$ quadratic, character $\chi$. Assume $u,U,c$ independent in $H^1(k,\mu_3)$ and $w,\gamma$ independent in $H^1(k,\mathbf F_3)$. Assume the branch stage has supplied a fixed global actual lift with coordinate $p$ and
$$
                  dp=c\cup w+U\cup\gamma .
$$
Use the twist $M$ as an independent last variable. The omitted and companion labels are $M_0=M+U$, $T=M-u$. Write $X_0,Y_0,X_T,Y_T$ for the respective sign and ordinary scalar Selmer groups. For the exchanged curve over $K$ with label $M+w$ write $V$ for the scalar $\lambda$-Selmer group. Via restriction and degree-two transfer write its ambient classes as $(r,t)$ with $r$ ordinary and $t$ sign over $k$, representing $r+t$ over $K$. Its torsion class will be $\xi=(w,M)$ and the required class is $\delta=(\gamma,c)$.

Before the final globalization prescribe the local $M$ at a finite set $S$ containing all bad places, the supports of the fixed data and any extra local prescriptions. Away from $S$ use everywhere unramified scalar conditions. The local conditions on $V$ are the two conjugate conditions over $K$ over a split place, and the one condition over the quadratic completion otherwise. Require
$$
 \gamma\in Y_0\cap Y_T,\quad c\in X_T,\quad \delta\in V,\quad
 \dim X_0-\dim Y_0=\dim X_T-\dim Y_T=-1 .                       \tag{1}
$$
These are conditions **before** adding the last inert place and can be tested entirely on the local data, using the index formulas for the two differences. The profiles proposed by C06 at three are intended for (1). The old lower data must allow the given $p$ at each place. Include the following two old split places.

* At one place $u=w=-U$ is nonzero unramified, $c=-\gamma$ ramified and $M=c+w$. Then $M_0=T=c$, the $M+w$ line is $c-w$, and $M-w=c$.
* At another, $w=\gamma=u=0$, $U$ is nonzero unramified and $M=\pm c$ is ramified. Thus $c$ fails the $X_0$ condition.

The target before the last place is
$$
    X_0=0,\quad Y_0=\langle\gamma\rangle,\qquad
    X_T=\langle c\rangle,\quad Y_T=\langle\gamma,\eta\rangle,
                 \qquad V=\langle\delta\rangle .                    \tag{2}
$$
All further auxiliary places in §§2–5 are good split places with $c=\gamma=0$ locally, $M$ ramified, and $p$ required to vanish. They do not change (1). Indeed at each such place the three fixed tops vanish and both changed scalar lines have dimension one. To impose $p=0$ there use a commutator over $K$ whose two elements have readings $(c,U)=(1,0)$ and $(w,\gamma)=(1,0)$ respectively, with other pair readings zero. Its $p$ reading is nonzero by the differential, up to sign. It fixes every abelian prescription over $K$, including every ray over $k$. When $c,\gamma$ vanish and the first readings of $w,U$ need not, the commutator can be multiplied onto an initially chosen Frobenius with no cross term since it has all first readings zero. The zero condition on $p$ is understood with fixed local transport and a chosen lift of the decomposition map. Changes of lift at a place with $w$ or $U$ nonzero are harmless for lower compatibility since $M+w,M-w,M+U$ span at such a place. At the other places $w=U=0$ the reading is intrinsic. These applications permit arbitrary joint readings on the ordinary and sign characters over $K$, subject to linear relations, since their eigensigns are opposite.

## 2. The auxiliary ordinary character and preparatory primes

Choose a fresh split $q_1$ with $w=\gamma=c=U=0$ and $u\ne0$. Prescribe an ordinary character $\eta$ zero at all old places, and ramified with any prescribed nonzero inertia at $q_1$. It can be globalized with just one more split prime $q_2$, again with $w=\gamma=c=U=0$, $u\ne0$, and $p=0$ at both primes. Here is the standard reciprocity argument. In the enlarged old set including $q_1$, use the global sign space unramified outside the set. Prescribe the evaluation of every such class at $q_2$ to cancel its old sum with the local data of $\eta$, using the local invariant of a fixed nonzero ordinary inertia at $q_2$ for normalization. This is a linear functional on the sign space. It forces the zero readings of $c,U$ and the nonzero reading of $u$ by their values at $q_1$. The ordinary conditions $w=\gamma=0$ and the commutator condition on $p$ are compatible as above. The middle Poitou–Tate sequence with unrestricted ordinary localization at the enlarged old set and prescribed inertia at $q_2$ gives the desired $\eta$: its dual tests are precisely those sign classes unramified outside the enlarged old set. Give $T$ the line of $\eta$ at both places. Then $M=T+u$ is ramified and its line differs from that of $\eta$. Here $Y_0$ and both exchanged lines are the line of $M$. In particular the dual lower test $(\eta,0)$ is excluded even at $q_1$. This allows its companion comparison to be independent of the lower tests.

At subsequent auxiliary primes require $\eta=0$ too. Add as many split places as desired with $w\ne0$ and $c=\gamma=\eta=0$, giving arbitrary ramified lines for $M$. Among them take two whose $(u,U)$ evaluations are independent. These places exclude the $w$ coefficient of any protected ordinary combination on either scalar group and the $u,U$ coefficients of any protected sign combination, because an unramified class on a ramified line vanishes. They apply on both components over $K$ as well, thereby separately forcing those ordinary and sign coefficients to vanish. At $q_1$ the $\eta$ coefficient is then excluded from $Y_0$ and from $V$. At the first old place of §1 the exchanged condition on $\gamma,c$ requires precisely the line of $\delta$ since their sum on the $M+w$ component must be zero. At the second old place $c$ is excluded from $X_0$. Thus the intersections of $Y_0,Y_T$ with $\langle\gamma,\eta,w\rangle$ and of $X_0,X_T$ with $\langle c,u,U\rangle$ are exactly the targets in (2), as is the intersection of $V$ with the direct sum of those two protected spaces. These properties persist as auxiliary places are added.

## 3. The local plane on the paired group and its first cuts

At a fresh split place identify the ordinary and sign coefficient spaces using the selected root $\zeta$. Write $e$ for the two unramified entries of $(r,t)$, and $n$ for the two inertia entries, using an unramified basis and the Kummer class of a uniformizer on both coordinates. For the choice $M$ with inertia one and unramified part $\lambda$, put $w_q$ for the unramified value of $w$. The two conditions on $r+t,r-t$ are the lines of $M+w,M-w$. Equivalently
$$
       e=A_{\lambda,w_q}n,\qquad
       A_{\lambda,w_q}=\begin{pmatrix}\lambda&w_q\\w_q&\lambda\end{pmatrix}.
                                                                    \tag{3}
$$
The pairing on the two copies, after transfer, is crosswise. Indeed in the sum of local Hilbert pairings over $K$ the trivial-character and the sign-character parts separately cancel under conjugation, whereas the two mixed terms descend and receive the common factor two. The induced symplectic form on $(e,n)$ is $e^t Jn'-e'^t Jn$ up to a common nonzero scalar, where $J$ exchanges the two coordinates. Thus (3) is Lagrangian.

Let $C$ be the image in the unramified $e$ plane of the current $V$ at this place. The global relaxed group with no condition here has isotropic localization by reciprocity and the old local Lagrangians. Its unramified image is $C$, and any new inertia lies in $C^\perp$ for the cross form $J$. If $C$ has dimension two, the dimension of $V$ drops by two under every choice in (3). If it has dimension one and both projections are nonzero, the line is nonisotropic for $J$. For a generator $n$ of $C^\perp$ the relaxed $e$ values, if any, form a coset of $C$. The slope $\lambda$ moves $A_{\lambda,w_q}n$ in the nonzero direction $n$ modulo $C$. At most one slope permits new inertia. The other choices drop the dimension by one.

As long as both projections of $V$ modulo $\langle\gamma,\eta\rangle$ and $\langle c\rangle$ respectively are nonzero, choose a prime with both evaluations nonzero on those projected spaces. One may require $w\ne0$ as well since on the ordinary side this excludes only one more proper hyperplane. These choices and the preceding paragraph drop the dimension. If one projection is zero and $V$ is oversized the other projection is nonzero by §2. Use a prime with nonzero reading on the latter and $w\ne0$. Then $C$ is a coordinate line, and new inertia lies on that same line. If the dimension does not drop, a new class has nonzero such inertia, and by (3) its opposite unramified coordinate is nonzero too, since $w_q\ne0$. At this prime all three protected classes $\gamma,\eta,c$ vanish, so **both** projected spaces are now nonzero. The next step drops the dimension. This proves termination at $V=\langle\delta\rangle$ without yet controlling possible simultaneous growth on the two scalar groups.

## 4. A quadratic condition leaving two slopes available

To preserve this last target we use the first sign generator of a new split place. Write $B_S$ for the product of the ordinary local cohomology spaces at $S$ and $C_S$ for the sign product, in perfect duality $\langle\ ,\ \rangle$. Write $R_Y,R_X$ for the localized global spaces unramified off $S$. They are mutual annihilators by Poitou–Tate. Enlarge $S$ beforehand by harmless unramified places to make both localizations injective. Indeed the strict kernels are finite; each surviving nonzero class is detected at an additional good place, and strict new classes have no inertia at any added place. Injectivity persists under later enlargements. In particular each new good split place increases $\dim R_Y$ by one, since the only obstruction to a prescribed new inertia is the strict opposite kernel, now zero.

Let $L\subset B_S\oplus C_S$ be the product of the old paired local conditions, Lagrangian for the crosswise alternating form, and put $P_X=L\cap C_S$. The intersection $L\cap(R_Y\oplus R_X)$ is the localized $V$. With $A=(\operatorname{pr}_Y V)^\perp\subset C_S$, for $\tau\in A$ we may choose
$$
                    (r,\tau+x)\in L,\quad r\in R_Y,\quad x\in R_X .
$$
Indeed $(0,\tau)\in L+(R_Y\oplus R_X)$ by symplectic orthogonality. The bilinear form
$$
             B(\tau,\tau')=\langle r,\tau'\rangle\quad(\tau,\tau'\in A)
$$
is independent of choice by the definition of $A$. It is symmetric by isotropy of $L$ and orthogonality of $R_X,R_Y$. Its radical is $R_X+P_X$: vanishing means $r\in\operatorname{pr}_Y V$, and subtracting an element of $V$ with that first coordinate proves the claim in both directions. When $V=\langle\delta\rangle$, $R_X\cap P_X=0$ since $\gamma\ne0$. Thus
$$
               \operatorname{rank} B=\dim R_Y-1-\dim P_X .            \tag{4}
$$
At every added split place with $w\ne0$ and $M$ ramified, the two lines there are distinct so $P_X$ has dimension zero there. At places with $w=0$ it has dimension one. Hence $\dim R_Y-\dim P_X$ may be made as large as desired by the preliminary places in §2, and does not decrease thereafter. Make (4) at least twenty.

Require $\tau$ to annihilate $\gamma,\eta,w$, and to evaluate nontrivially on one extra old character of each oversized ordinary group. Each such character exists by §2. Values can be chosen consistently since the nonzero conditions exclude at most two proper hyperplanes inside the annihilator. Fixing all those values leaves an affine subspace of codimension at most five in $A$. The quadratic $B(\tau,\tau)$ represents zero on it. Indeed the rank of its homogeneous part falls by at most twice the codimension, leaving at least ten. On a nondegenerate binary summand complete the square and use that every nondegenerate binary quadratic form over $\mathbf F_3$ represents all three values. Choose $\tau$ accordingly.

Realize $\tau$ as the old sign localizations of a global sign generator $a_q$ with simple inertia at a fresh split prime $q$ and no other new ramification. This is an ordinary generator-ray prescription over $k$: approximate the chosen local representatives by a global element $a$, take $q$ in the same ideal ray class as $(a)$ away from $S$, and multiply $a$ by a generator near one at $S$ to obtain $(a_q)^S=q$. The quadratic splitting constraint is compatible. If necessary change a local representative by a cube to change its norm symbol at a nonsplit place of $S$; when all are split the product symbol is already trivial. Include the conductor of $K$ in the ray. For every old ordinary class $y$ its value at $q$ is forced up to the fixed nonzero normalization by $\langle y,\tau\rangle$ through reciprocity with $a_q$. Thus $w,\eta,\gamma$ vanish there. The old sign readings on $c$ and any two chosen oversized scalar sign directions may independently be specified, with $c=0$ and the other required evaluations nonzero. This uses the opposite eigensign over $K$ relative to the ordinary ray and the intersections in §2. Finally set $p=0$ as in §1.

At this place the old $V$ evaluates to zero. The localized relaxed group is therefore the graph on a subspace of the inertia plane of a linear map $D$ to unramified values. It extends to a full map self-adjoint for the cross form $J$: extend the symmetric bilinear form it defines on the given rows, retaining its already prescribed values on all columns. The vector $n=(0,1)$ occurs, by adding the global pair corresponding to $(r,x)$ above to $(0,a_q)$. Its first unramified entry is proportional to $\langle r,\tau\rangle$ by reciprocity, hence zero. Consequently
$$
             D=\begin{pmatrix}d&0\\d'&d\end{pmatrix}.
$$
Since $w_q=0$, (3) has trivial intersection with this relaxed graph whenever $\lambda\ne d$. This leaves at least two choices of slope preserving $V$.

## 5. Completing the scalar cuts

At the selected place each oversized scalar pair has nonzero evaluations on both its groups. The two reciprocal pairings with old classes then forbid new inertia on both sides, and each dimension drops by one. A pair already at target has zero evaluations on its old groups. A relaxed sign class with inertia one has at most one unramified value, since the old evaluations are zero. At most one slope of $M$ puts this value on the ramified line of the scalar label $M+U$ or $M-u$ in question. Avoid that slope besides the one from §4. Both old groups of this pair survive and the index equality precludes growth of its ordinary side as well. Since at least one pair was oversized this is always possible with three slopes. The target (2) follows by iteration.

## 6. The final inert place

Globalize the prescribed $M$ using one terminal inert prime $q$ with inertia one, by the same generator-ray procedure. Here a nonsplit old place is needed to set the quadratic symbol; the rational three-adic places of the proposed profiles suffice. Inertness means that all fixed unramified sign classes vanish at $q$. Also $\gamma(q)=0$ by reciprocity with the final $M_0$: at all other places the local torsion class $M_0$ annihilates the old $Y_0$ condition. Likewise $\eta(q)=0$ by pairing with $T$. Thus the stated targets survive. In each sign group at most one dimension can be added at this place, and in the paired group the local line is generated by $(w,M)$ over the quadratic completion. The new classes $M_0,T,\xi$ all occur by torsion and are independent of the old groups by inertia. Hence finally
$$
 X_0=\langle M_0\rangle,\quad Y_0=\langle\gamma\rangle,\quad
 X_T=\langle T,c\rangle,\quad Y_T=\langle\gamma,\eta\rangle,
       \quad V=\langle\delta,\xi\rangle .                           \tag{5}
$$
No restrictions on the unramified ordinary value of $w$ at this prime have been used. Further central prescriptions at the same prime are allowed if compatible with the ray and the fixed old readings. For the intended lower variation, see C08/freeM.md.

## 7. Exact outstanding gap

Under the elliptic finiteness hypotheses, the omitted groups of (5) give $\gamma$ actual Kummer by the square-order argument. On the companion one additionally needs a nonzero primary pairing on $\gamma,\eta$, for which their independent lower comparison was the purpose of the private sites. The exchanged factor is different. Its $\lambda$ acts over $K$ and satisfies $\lambda^\dagger=-\lambda$. A two-dimensional Selmer group with one torsion direction permits a one-dimensional kernel on finite $3$-primary Sha. For a purely algebraic example take the standard alternating plane over $\mathbf F_3$ and the endomorphism sending the second basis vector to the first and the first to zero. It is skew-adjoint and squares to $-3$ on this group. Its kernel is one-dimensional. Thus (5) alone does **not** supply the required actual exchanged point. Nor does a locally soluble second division by itself rule out such a string. Addressing it requires an additional argument before applying reversebridge:target.
