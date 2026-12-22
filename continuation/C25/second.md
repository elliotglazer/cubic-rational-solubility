# C25. A second-digit test for the exceptional commuting first actions

22 December 2026. Continue [commutator.md](commutator.md). The criterion of §1 applies to any of the heights there. Sections 2–4 specialize to the two residual negative commutants at the height-three step, giving an explicit condition in Picard coordinates, with examples in both sign families.

## 1. Two slopes with the same fixed Frobenius

Take $L\in\operatorname{End}(M)$ commuting with every $B_g$, $w=L e\in P$, in the sign $\nu=(-1)^m$. Extend $L$ to $M'$ by zero on the elliptic directions. Then $T_w=L X$ and one can use $Z_T=L Z_X$ in (61), where $X+\lambda Z_X$ is the mixed reduction of the given lift. Put
$$
                   \theta_L(g)=[L,J_g]e .                             \tag{69}
$$
Here $J$ is the second digit of the mixed action. This is a fixed additive vector character independent of scalar twist, since $L$ commutes with every first derivative. The formula follows from $J_{gh}=J_g+J_h+D_gD_h$ and the scalar product formula. On the kernel of all the first residual readings it is also independent of a change of lifted basis.

Let $g$ be any element in the kernel of $b,\psi,\gamma$. Let $v\in\ker B_g$ lie in $P$ for $m=3$, and in $M$ for $m\ge4$. In addition to (64) of commutator.md one may independently read
$$
                            \beta(\theta_L(g),v).                     \tag{70}
$$
Indeed before the first seed choose two good split probes with the **same** prescribed Frobenius $g$ in the full fixed field, using the two slopes $0,1$. The local choices are available by probes.md §2. At the chosen components require the auxiliary first class $Y$ to have values $\tau v,-\tau v$ respectively, scaling by units if needed so the two tame readings cancel. These are local Kummers since $D v=\tau v$ at both. All costs against the fixed elementary quotient cancel in pairs, and those against $c,\tau$ vanish individually. The same unramified adjustments as in commutator.md §3 kill the remaining costs against input, output and attachment-tag characters. The pairwise cup condition holds identically at each of these places. At $m\ge4$ using all three coordinates in that section is allowed, since (66) then has zero image even on the whole length-two module.

For a commuting $L$ the bottom discrepancy for $T_w=a D w$ at such a place is
$$
                   L Z_X-aJ w \equiv a[L,J]e
                              \pmod{D M}.
$$
In fact $Z_X-aJ e\in DM$ by local actualness, and $L DM=D L M\subset DM$. Thus the slope-zero contribution vanishes and the slope-one contribution gives (70) up to a nonzero common local unit. All other arithmetic verifications are those of commutator.md §§3–5. One first prescribes the required functional on the commuting subspace by these paired probes. Any contributions at these probes on other tests can be calculated before the interpolation from their original local second lifts, since the lifts are preserved on the old branches and all these prescriptions have the same replication multiplier. The original commutator probes adjust the remaining functional on the complement and do not change the commuting rows. All these choices can be made in one auxiliary class $Y$ by using disjoint places and the same linear adjustments.

Thus it suffices, in place of (58), that (70) separate the commuting directions in each required sign. One can use all elements of the fixed finite quotient in this criterion. In particular at $m=3$, where the negative commuting subspace has dimension at most one by the table in commutator.md, a single nonzero $P$-reading on $\ker(b,\psi,\gamma,B)$ suffices.

## 2. The two negative cases

Write
$$
 B=\begin{pmatrix}0&b&-\gamma\\-b&u&v\\-\gamma&-v&z\end{pmatrix}.
$$
The finite table of commutator.md §6 gives just two possibilities with a negative $L\ne0$ satisfying $Le\in P$ and $[L,B]=0$, one for each of the unequal sign pairs. Up to scaling $L$ and writing $k=\pm1$ for the scalar in this display, they are
$$
 \begin{array}{c|c|c|c|c}
 (\epsilon,\delta)&Le&(u,v,z)&L&\text{relation}\\\hline
 (+,-)&r&(k\gamma,k b,0)&-B_b&L^3=L\\
 (-,+)&t&(k b,k\gamma,-k b)&-B_\gamma&L^3=0\ne L^2 .
 \end{array}                                                         \tag{71}
$$
Here $B_b,B_\gamma$ denote the corresponding coefficient matrices on a signed section. In the first case $B_\gamma=-k(I+L^2)$ and in the second $B_b=-kI+kL^2$, by multiplication. In both cases $e,L e,L^2e$ span $M$. This also forces $B=0$ on the kernel of the rotations, since it commutes with $L$ and kills $e$ there. Thus the displays in (71) hold on the whole group, and all the first digits commute.

Let $\Omega/K_0$ be the elementary extension killing $b,\psi,\gamma$ over the positive preseed field. For evaluation we can choose a scalar twist with $\tau=0$ by Kummer theory, since (69) is twist-independent. Over $G_\Omega$ the first digit vanishes. Differentiating the polarization similitude through $\lambda^3$ then gives $J+J^\dagger$ scalar, because $\bar\lambda^2=\lambda^2$ and the residual Hermitian form is $\beta=\operatorname{diag}(1,-1,1)$. Subtracting the scalar part leaves the matrix
$$
               J_{\rm sk}=\begin{pmatrix}0&A&D\\A&0&C\\-D&C&0\end{pmatrix}.
$$
Here $A,D,C$ are the three characters $\beta(e,Jr),\beta(e,Jt),\beta(t,Jr)$ on $G_\Omega$. Direct multiplication gives
$$
 \operatorname{pr}_P[L,J]e=
 \begin{cases}
        (kD,\ kA-C), &(+,-),\\
        (kD-C,\ kA), &(-,+).
 \end{cases}                                                         \tag{72}
$$
The extra height-three row is therefore adjustable if either coordinate in its respective row is nonzero. This is a sufficient test. It makes no assertion that the two simultaneous zeros are impossible.

## 3. Picard evaluation of the three characters

Assume the Picard identification and residual order of [C12/firstdigit.md](../C12/firstdigit.md), writing the finite labels as $x,y,u,v$, and the point at infinity as $O$. The letters $u,v$ in this section denote labels, separate from the preceding matrix entries. Thus
$$
       e=P_x-P_y,\quad r=P_x+P_y-P_u-P_v,\quad t=P_u-P_v .
$$
Write $[z]$ for the cube class in $\Omega^\times/\Omega^{\times3}$. Define
$$
 B_1=\frac{u-x}{u-y},\qquad B_2=\frac{v-x}{v-y},\qquad
 p^3=B_1,\quad q^3=B_2,\qquad
 \varphi(z)=\left[\frac{\zeta^2z-1}{\zeta z-1}\right].
$$
Choose the primitive cube root corresponding to the deck action in [C12/evaluation.md](../C12/evaluation.md) §3. The scalar twist of §2 has $D_W=0$ on $G_\Omega$, so all six differences of finite branch labels have the same cube class, by the off-diagonal torsion evaluation in C12/firstdigit.md §1. In particular $B_1,B_2$ and $1-B_1,1-B_2,1-B_1/B_2$ are cubes. Hence $p,q$ exist and the following expressions do not depend on the choices of roots, since $\varphi(\zeta z)-\varphi(z)=[z^3-1]$.

With the **same nonzero overall normalization** for all three characters, the formulas are
$$
 \begin{split}
 A&=\varphi(p)+\varphi(q)-[\zeta],\\
 D&=-\varphi(p/q)+\varphi(q)-\varphi(p)-[\zeta],\\
 C&=-\varphi(p')-\varphi(q')+[\zeta],
 \end{split}                                                         \tag{73}
$$
where $p',q'$ are given by the same definitions after interchanging the ordered pairs $(x,y)$ and $(u,v)$.

To prove these identities use $U=(T-x)/(T-y)$, the functions $V,g,G$ of C12/evaluation.md §§2–3 with
$$
                  g(R)=R(R-p)(R-q)(R-1)^2,\qquad R^3=U .
$$
The prescribed scalar making $V^3=U(U-B_1)(U-B_2)(U-1)^2$ is available over $\Omega$ since the first digit is zero, as in that reference. For any first torsion vector $m$, a $\lambda$-division $\widehat m$ is rational over $\Omega$ and has first Kummer $Jm$ there by the divided difference, since the action is $1+\lambda^2 J$ at this precision. Consequently (24) there gives $[G(m)]=-[U(\widehat m)]$, which represents $\beta(e,Jm)$ up to a single fixed nonzero factor. Interchanging the two ordered pairs changes the evaluation direction to $t$ and the vector called $r$ to $-r$, yielding the minus sign in the last line.

At the three points $P_u,P_v,O$ use respectively the lifts $R=\zeta p,\zeta q,\zeta$ to the auxiliary cover. Both $g(R),g(\zeta R)$ are nonzero there. The identity $G=g(R)^2g(\zeta R)(h/V)^3$ in the notation of C12/evaluation.md gives the local leading-coefficient class $[g(\zeta R)/g(R)]$ also at these branch points. The cover is étale at them, and the omitted cube affects no class. For $P_u,P_v,O$ the resulting three classes in order are
$$
 \varphi(p/q)-\varphi(p),\qquad
 \varphi(q/p)-\varphi(q),\qquad
 [\zeta]-\varphi(p)-\varphi(q),
$$
using $\varphi(1/z)=[\zeta]-\varphi(z)$ and $\zeta+1=-\zeta^2$. The relation $\sum (P_i-O)=0$ from the Picard equation gives $r=(P_u-O)+(P_v-O)$ in the first kernel, whereas $t=(P_u-O)-(P_v-O)$. The sum and difference of the two relative evaluations give exactly (73).

## 4. Two arithmetic families with a nonzero second test

Use the order and normalization $k=1$ of [C12/exceptions.md](../C12/exceptions.md) §§2–4. These examples verify the **character conditions** for the ordered Picard system. The identification with the actual neighboring lattice of a cubic surface, its geometric inputs and any further simplicity condition remain separate hypotheses.

* In the first row of (71) take $s=-2,h=2$ in (81) of that note. The norm of $\nu$ is $17/6$ and its quadratic discriminant is $-22/3$. The two pairs come from (80).
* In the second row take $S=-31/10,N=31/10$ in (84) there. The discriminant is $-279/100$ and the right side of (84) is $-9261/125=(-21/5)^3$. Use (83). This belongs to the rational curve $S=-N$, $N=(4q_0^3+1)/(q_0^3-2)$ at $q_0=-2$, since the right side then equals $(N-1)^3(2N+1)/(N-4)$.

The following split-prime readings use residues of the four labels at a chosen component in their given order. Cube characters over $\mathbf F_p$ are reported using $a\mapsto a^{(p-1)/3}$ and the smaller positive integer primitive cube root of unity as generator. Use the same orientation for the $\zeta$ in (73).

| Case | $p$ | $(x,y,u,v)$ | $(b,\gamma)$ | $(A,D,C)$ when $b=\gamma=0$ |
| --- | ---: | --- | --- | --- |
| $(+,-)$ | 61 | $(5,7,13,59)$ | $(0,1)$ | |
| $(+,-)$ | 127 | $(20,26,38,7)$ | $(1,0)$ | |
| $(+,-)$ | 331 | $(4,305,280,28)$ | $(0,0)$ | $(2,1,0)$ |
| $(-,+)$ | 109 | $(101,82,58,15)$ | $(0,1)$ | |
| $(-,+)$ | 373 | $(210,65,362,285)$ | $(1,0)$ | |
| $(-,+)$ | 97 | $(80,26,82,23)$ | $(0,0)$ | $(1,0,0)$ |

The first two types of witness prove independence of $b,\gamma$ by local restriction. For the third witness choose any positive independent $\psi$ trivial at that prime. Such characters exist, for instance the cube class of $d/\bar d$ with $d\in\mathbf Q(\zeta)$ congruent to one over the displayed primes and valuation one at one component and zero at the other over another split prime unramified in the earlier data. Choose $d$ by approximation. This class is positive since conjugation acts by inversion on the ratio and by inversion on $\zeta$. It is independent by the new ramification. For a prescribed $\psi$, the witness instead requires checking this additional local triviality. At the last witness all three rotations vanish, giving a split component of $\Omega$. Formula (72) is nonzero by the table, proving the criterion.

These calculations persist for infinitely many rational parameter values in each row. For the first fix $h=2$ and take rational $s$ simultaneously near $-2$ at infinity and at the three displayed primes. For the second vary $q_0$ similarly near $-2$ in the indicated rational curve. The finite conditions are open by the distinct reductions and nonzero discriminants at the selected primes, and the negative discriminant condition is open at the real place. These give infinitely many parameter values by approximation, without any assertion that all the corresponding cubic surfaces satisfy the geometric hypotheses.

The exact witness search is [picard_examples.py](picard_examples.py) with [log](picard_examples.txt). The wider checks in [picard_check.py](picard_check.py) and [log](picard_check.txt) test both orientations of the ordered pairs, all nine choices of angular roots and the relation $\beta(e,Jt)+\beta(t,Je)=0$ on 85 normalized split tuples. In the two families of C12/exceptions.md they also test the first-digit identities on 51,624 and 20,268 nondegenerate finite-field tuples respectively. Among those with $b=\gamma=0$, the additional test is nonzero on 3,456 out of 3,834 and 1,278 out of 1,404 respectively. These are finite checks of formulas, not density estimates.
