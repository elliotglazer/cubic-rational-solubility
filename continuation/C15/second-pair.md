# A second elliptic comparison singles out one toric slope

This builds on [C09, actual-mark](../C09/actual-mark.md), [C09, tangent](../C09/tangent.md) and [C16, tangent-910](../C16/tangent-910.md). It uses a different comparison from [the ordinary test functions](toric-tests.md). The class paired this time includes the second digit of the genuine first-elliptic reading $r$. C16 independently considered the same comparison.

**Proposition.** Keep $a=9/10$, $k$ a number field of degree prime to three without $\zeta$, and $L=k(\zeta)$. Suppose every ramification index above three is prime to three. At every place over $2,103$ assume $v(x)<0$ and at every place over three assume $v_3(x)<-5/2$ in the normalization $v_3(3)=1$. Then an actual line mark on the tangent curve requires
$$
               [w,s]_{\mathcal T_{7}}\ne0,\qquad
               [w,s]_{\mathcal T_{13}}=0 .                         \tag{1}
$$
Here $[h,s]_S=\sum_{u\in S}\operatorname{inv}_u(\kappa(h)\cup s)$ and $\mathcal T_p$ consists of the places of $L$ over $p$ where $3\mid v(T)$. In particular the mark is impossible if $v(w)\equiv i\,v(U)\bmod3$ over seven with a common $i$, for example with just one $k$-place over seven. There is no splitting condition at thirteen, no avoidance condition at 127, and no restriction on the number of places over 103. The assertion concerns the particular family of twists.

## 1. Two global pairings

Use the literal first representative $C=C_b b+C_z z$ of the tangent correction with
$$
             C_b=\epsilon\kappa(U),\qquad C_z=-\epsilon\nu\kappa(W)
                     \pmod{\langle d,\tau\rangle}.
$$
Here $\epsilon=\pm1$ is the common elliptic sign and $\nu=\pm1$ is the ratio of raw-to-marked signs on the surface as in C09. A genuine mark gives the genuine two-layer classes in that note. Write these in coordinates as
$$
     (s,A),\quad(s,A'),\quad(-r,-B),\quad(rt+se,Rt+Ee),
       \qquad R-B=C_b,\quad A+A'+E=C_z .
$$
The scalar parameters of the first three are $T,T/D,T$. The minus sign on $B$ is useful, since $(r,B)$ itself is a genuine Kummer on $E(T)$.

Let $Z_0=(\theta,m)$ be the actual Kummer of the point $Q_0$ on $E(D)$ in C09. Let $Z_1=(\theta,n)$ be the actual two-layer Kummer of the tangent second-elliptic point on $E(T/D)$, reversing its sign as needed, which exists on this cover by the tangent construction. Then
$$
\begin{array}{ll}
 Y_s=(s,A-A'), & Z_0=(\theta,m)\qquad\;\;\; \text{on } E(D),\\
 Y_r=(r,B), & Z_T=(\theta,m+n)\quad\text{on }E(T)
\end{array}                                                        \tag{2}
$$
are global cocycles. The first line uses subtraction of the lower differentials, the second uses addition, since $d+(\tau-d)=\tau$. Take the alternating Weil pairing in each line, normalized to have common determinant $x_0y_1-x_1y_0$ on the two digits. Such normalization is by a fixed nonzero scalar. The group action is lower unipotent on these modules, and the cohomological cup includes its action on the second argument. The invariant sums of both pairings vanish.

## 2. A local sign reversal

When $\tau=-d$ literally, sending $(u,V)\mapsto (u,-V)$ identifies the two-digit modules of $E(T)$ and $E(D)$ and negates their alternating form. Under this map $Z_T$ becomes $(\theta,-m-n)$, an actual local Kummer on $E(D)$. Indeed $T/D\sim D$, so after the twist identification this is the negative sum of the two genuine classes $Z_0,Z_1$. The Tate generators are identified using the common scalar twist convention. Equivalently one can adjust the local isomorphism by a deck unit and a sign to obtain identical generators through the two digits.

The scalar torsion Kummer $(\tau,H_T)$ maps to $(-d,-H_D)$, also genuine. To check this write the action on the scalar Tate line to three digits as $1+\lambda\tau+\lambda^2 H_T$. The untwisted $E(1)$ has full three-torsion over $\mathbf Q(\zeta)$, as seen from its three-division polynomial $3X(X^3+1)$ and the ordinate solutions. Its action is therefore $1+\lambda^2 H_1$ modulo $\lambda^3$. The twist factor is a deck power, of expansion $1+\lambda\tau+\lambda^2\tau^2/2$, since the two nontrivial deck powers are $(-1\pm\lambda)/2$ and $\lambda^2=-3$. Hence $H_T=H_D$ when $\tau=-d$.

In particular when $r=c\tau$ and $B=cH_T+\Delta$, the local value in the second line of (2) is exactly
$$
                         \operatorname{inv}(\theta\cup\Delta).
                                                                    \tag{3}
$$
The torsion part has zero value since the corresponding two Kummers on $E(D)$ pair trivially. The remaining term is the pairing of $(0,\Delta)$ against $Z_T$.

## 3. Local support and the ratio at three

At the indicated places over $2,3,103$ the hypotheses on $x$ give $w\sim1$, $T\sim D^2$. This follows from the leading term $ax^3$ of $H_a$, with all relative errors of depth $>3/2$ at three. At two and 103, if $D$ is unramified as a cube class then all elliptics in (2) have good reduction after scaling and both pairings vanish. Otherwise $r$ lies on the line $\tau$ and $\Delta$ lies on the same line by the ordinary ramified tame elliptic condition. Thus (3) vanishes since $\theta$ is a genuine first reading on $E(D)$. For the first line of (2), $s=0$ by the surface criterion of C09, and $A,A'$ are genuine first readings on the same local line.

At three the original first conditions give $s=0$, $r=c\tau$. Subtract $c$ times the surface torsion of upper $\tau t$, whose next entries are $H_Tt-\theta e$ by V2. The remainder has first readings $R-cH_T$ on $t$ and $E+c\theta$ on $e$. By V5 the former is in $K(1/T)=K(D)$, while the latter is in $K(TD)=K(1)$. Both pair trivially with $\theta$, by elliptic isotropy and the wild lemma of C09 respectively. Also $A'\in K(T/D)=K(D)$. It follows that the two local values of (2), in order, are
$$
     \operatorname{inv}(\theta\cup C_z),\qquad
     -\operatorname{inv}(\theta\cup C_b).
                                                                    \tag{4}
$$
Indeed $C_b=R-B=(R-cH_T)-\Delta$. The unspecified terms of $C_b,C_z$ from $d,\tau$ are orthogonal to $\theta$.

In the present region $W\sim\omega=7/13$ and $U\sim D U_0$ with $U_0=2(9-a^2)/a^2=182/9$. To check this, the three leading terms in $A_i$ give $x\sim p^2/(a(9-a^2))$ from the parameter equation. Their relative errors, including $3/(ax)$, have depth $>3/2$. Thus $U/U_0\sim p^4/(9-a^2)^3\sim D$. But $DU_0\omega$ is a cube over $\mathbf Q_3$, since it is $27\cdot10094/500$ and $10094/500\equiv1\bmod9$. Consequently the second wild value in (4) is $-\nu$ times the first one. The first has nonzero total by C09.

Outside $2,3,103$, both pairings are zero where $3\mid v(T)$ by good reduction of the elliptics. Where $3\nmid v(T)$, including such places over seven or thirteen, use the set $\mathcal P$ and local calculations of C09 and C16. One has $d=\theta=0$ and $m=\pm\kappa(w)$ with a common fixed sign. Also $n\in K(T/D)=\langle\tau\rangle$ by shortening the genuine $Z_1$, hence $n$ pairs trivially with $r$. Thus on this set the two values in (2) are the same fixed multiple of the local symbols of $w$ against $s,r$ respectively.

## 4. Separating the slopes

Taking the invariant sums in (2) now gives
$$
                       [w,s]_{\mathcal P}\ne0,\qquad
                 [w,r+\nu s]_{\mathcal P}=0.                            \tag{5}
$$
At the ordinary places where $3\mid v(T)$ outside $2,3,7,13,103$, $r,s$ are unramified and $3\mid v(w)$ by the parameter equation, even at the common zero over 127. At $2,3,103$, $w$ is a cube. Thus ordinary reciprocity moves (5) entirely to $\mathcal T_7\cup\mathcal T_{13}$.

As in C16, at those places $3\mid v(U)$ implies $3\mid v(w)$. Otherwise the surface has the exact slopes $s=-\nu r$ at seven and $s=\nu r$ at thirteen. Therefore $[w,r+\nu s]_{\mathcal T_7}=0$, while the corresponding total at thirteen equals $2\nu[w,s]_{\mathcal T_{13}}$. This proves (1). Finally C09's two ordinary sums with $U,W$ force $[U,s]_{\mathcal T_7}=0$, proving the stated consequence.
