# C15. Dependent $b,\rho$, including $b=0$

**STATUS CORRECTION, Dec 22.** This calculation now assumes **separately** that the scalar classes $\alpha,\beta$ are genuine and have the indicated actual continuations on the final twist. The inference at aone.tex 1057–59 used below does not establish this. Thus all claims of genuine matching based only on the formerly stated assumptions are withdrawn. See scalar-audit.md for the precise obstruction. The pairing calculations may still be used conditionally.

This extends index-zero.md §7. All statements are conditional on actual old local conditions, the first spaces, ordered scalar input, finiteness, prime theorem and descent as in that file. The index-zero variant requires no extra scalar directions. One additional variant uses $d_E=d_B=-2$ and two extra odd scalar directions. The construction here is for nonzero $\rho$ with
$$
                              b=t\rho,\quad t\in\mathbf F_3.
$$
Use $\sigma=\tau+\rho$. The key freedom when there is one nonexceptional slope is an odd $f$-plane component on the reserved secondary tester. References below to the private pairs mean aone:privatepair, and all ordinary three-prime auxiliary and terminal switches use frozen:split, with the notation of aone:mixed.

## 1. Modified hypotheses and linear criterion

Use the first spaces and corrected lifts of index-zero.md §7, omitting $b$ from the independent list and replacing $\nu$ in its independence and $G$ hypotheses by
$$
                              \nu'=\nu+t y.
$$
Require $\nu'=0$ or independent as there. For intersections at split sites require $h,n_i^0$ locally orthogonal to $\nu$, or use the effective cochains below with $\nu'$ in those conditions. Assume $gD_v^\perp$ and $gD_v$ locally pure in the respective first conditions. On a direct sum site with $\alpha=\beta=0$, $\tau$ ramified, $\rho\ne0$, one may take $y=\tau$ and the modified $V_2$ over $gy$ with $\nu=-ty$: in fact the second middle of the $g$ torsion trial is $b=t\rho$, and $-t\tau-b=-t\sigma$ is a multiple of the middle torsion row. This supplies $y\notin T$ as needed in C14 §9 without assuming independent $b,\rho$.

Use $r_{CDE}=(C\alpha+D\beta,f E y)$ for the triples in index-zero.md §7 and let $S$ be their coefficient space. Put
$$
   \mathscr L(C,D,E)=(C+tD,E-D),\qquad w_0=(-t,1,1).
$$
Thus $\ker\mathscr L=\langle w_0\rangle$. Require $\mathscr L|_S$ injective. If the middle correction in $\mathcal G_2$ is $a=C\alpha+D\beta$, with second $f$-plane $E y$, put $w_G=(C,D+t,E)$. If $a$ is independent, omit $w_G$. The following cases suffice.

1. $N_\beta\ne0$.
2. $N_\beta=0$ and either $a$ is independent or $\mathscr L(w_G)\notin\mathscr L(S)$.
3. $N_\beta=0$ and $w_G\in S+c w_0$ with $c\ne t$. This is the case using $d_E=d_B=-2$ and the additional rows of §5.

All three retain the original local fourth test for $\beta$ when needed. In cases 1 and 2 use the index-zero first spaces. In case 3 it is enough to start with the enlarged spaces regardless of the numerical value of $N_\beta$, using the simpler nonzero branch if applicable. No index choice need be made after fixing a terminal twist.

At a coupled tame site of C14 §4 write $r=\beta(I)/\alpha(I)$. Then $b(I)=0,\ y(I)=r\tau(I)$. Local membership of $r_{CDE}$ gives $C+(D+E)r=0$, by the coupled first equation. Thus the evaluation of $w_0$ is $-(t+r)$. By C14 §9 the cost of $G_\beta$ has inertia value $r^2\alpha(I)$, so the evaluation of $w_G$ is $r(r+t)$. Consequently one slope $r\ne -t$ implies injectivity on $S$; in case 3 it forces $c=-r\ne t$. Two different such slopes already imply case 2 whenever $N_\beta=0$. This applies regardless of whether the optional $\mu_0$ occurs. The assertion does not cover only-exceptional slopes $r=-t$ without further information.

## 2. Effective primitives and private pairs

For the insertion of the pairs use the same readings as in index-zero.md §2 except $b=t\rho$, so $b$ need not vanish; take $\nu'=0$ on the representatives. At their support $\alpha=\beta=y=0$. The primary trial on $r_{CDE}$ uses
$$
 C Y+D m+R,\qquad dR=-(C+tD)\rho\cup\alpha +(E-D)\alpha\cup y .
$$
The differences of the $R$-readings are independently prescribable for the triples of $S$ by the two directions $\rho\wedge\alpha,\alpha\wedge y$. As before the optional $\mu_0$ can be paired by a terminal commutator.

For the corrected $G_\beta$ trial take third middle $K$, so
$$
 dK=-t\rho\cup\beta-\sigma\cup a+E\alpha\cup y,\qquad
 d(K+tY_\beta)=-\sigma\cup(a+t\beta)+E\alpha\cup y.
$$
Here $\sigma,\tau$ in differential equations are always those on the twist under consideration. At a private place $Y_\beta=\theta\tau$ above zero. For its local continuation use $\theta\lambda$ times the divided $g$-kernel point. Its third middle is $\theta b\equiv -tY_\beta\pmod{\langle\sigma\rangle}$. Therefore the private reading is the effective $K+tY_\beta$. For $a=C\alpha+D\beta$, subtract $CY+(D+t)m$ to obtain exactly the displayed $R$ differential for $w_G$. Its primitives exist before inserting the pairs by the same local subtraction and degree-two injection as before. For independent $a$, use the terminal commutator dual to $a,\mu_*$ in index-zero.md §7 on the effective third middle, noting that $a+t\beta$ retains independence. In case 2 this gives the extra nonzero secondary reading against the reserved $\mu_*$. In case 3 see §6 instead.

For $V_2$ with correction $\lambda(\nu,f\delta)$, $\delta\in\langle\alpha,\beta\rangle$, use the effective middle and the third $f$ primitive
$$
 d(K_y+tZ)=\alpha\cup\delta-\sigma\cup\nu',
 \qquad d(G_{ff}K_f)=-(\beta+t\alpha)\cup y+\alpha\cup\nu' .
$$
Use the scalar continuation on the extra second $f$-coordinate as in index-zero.md §7. For the local middle comparison the quantity $l_v+tZ_v$ replaces $l_v$. Under a common frame change the effective middle changes by a multiple of $\nu'$, so its pairing against $h,n_i^0$ is unchanged by the $G$ hypothesis. These equations also explain the use of $\nu'$, even when $\nu$ itself is not in $G$.

If $\nu'$ is independent, the terminal commutator on $\nu',n_1$ works as in index-zero.md §7. If $\nu'=0$ and $\delta$ has a nonzero $\beta$ coefficient, the first private pair gives a nonzero $N_1$ by the $\alpha\wedge\beta$ reading, since the effective middle has that differential modulo a square. In this case we may assume $h\ne0$. Indeed if $h=0$ subtract a multiple of $\lambda F$ from $V_2$ first, eliminating that coefficient; the plane correction remains a genuine scalar combination. When $h\ne0$, all the needed primary values against $F$ are available by terminal commutators on the odd characters. When $\nu'=0,\ \delta\in\langle\alpha\rangle$, use the next step for $N_1$ in the zero branch. In the nonzero branch no $N_1$ prescription is needed.

## 3. The switch that supplies $N_1$ without $b\wedge y$

Suppose $\nu'=0,\ \delta\in\langle\alpha\rangle$. Before this switch take $y=0$ on the private pairs, with the local ordered $Z$ zero there. Then the original $N_1$ is zero, by taking the square primitive of $\alpha\cup\delta$. Put $dL=\alpha\cup\beta$. If $h=0$, start with a **nonzero** value of $\ell_1=(F,n_1)$ by the private $L$-difference and take $\ell_2\ne0$ as well. If $h\ne0$, these entries will be freely set at the terminal step.

Make an auxiliary switch as in aone:mixed with
$$
       \tau(p)=y(p)=n_1(p)=1,\qquad
       \rho(p)=0,
$$
killing all other listed independent odd readings and all old additive readings. At $q,o$ split the old primitives as there. Thus $y\mapsto y+\xi,\ n_1\mapsto n_1+\xi$. On the new sites both are the new torsion digit and the normalized $\rho,b$ vanish. The torsion comparison on $f$ with its actual middle correction works as in aone:mixed. On $g$ use the vector
$$
                             \omega=g-\lambda t e
$$
for the torsion trial through the needed precision, i.e. the $g$ torsion lift minus $\lambda t$ times the $e$ torsion lift. The $f\delta$ second correction vanishes at the new places.

Here is a calculation of the new charge. On the positive group divide the representation by the common scalar and denote it by $R$. By middleprobe:digits and the off-diagonal second digit of aone:action,
$$
 (R-1)\omega
    =\lambda^2 f G_{ff}^{-1}(\beta+t\alpha)
           +\lambda^3(e B+\text{plane})\pmod{\lambda^4}.
$$
Indeed the second middle is $b-t\rho=0$, and the first middle entry from $f$ is $-\alpha$. Multiplication now gives
$$
                     dB=G_{ff}^{-1}\alpha\cup(\beta+t\alpha).
$$
The restriction of $B-G_{ff}^{-1}(L-t\alpha^2/2)$ is a character. For the present argument only its reading at $p$ matters. The normalized signed basis gives the additive sign on the third coefficient from $g$ to $e$, so the difference is additive. Alternatively kill its two sign components, which are ordinary old characters, in the choice of $p$ if the odd component is independent of prescribed odd readings. The additive assertion follows directly by choosing a complex-conjugation lift of order two and a signed frame in which it acts on $e,g$ by opposite signs and on $\lambda$ by $-1$. Choose $L$ with the additive sign by projection. Hence $B(p)=G_{ff}^{-1}L(p)$.

Division by $\lambda$ in the local torsion lift of $\omega$ gives $l_v+tZ_v=B$ on the new sites. Terms in the scalar unit multiplying $(R-1)\omega$ cannot contribute since the first two middle coefficients are zero. Thus $N_1$ acquires a nonzero fixed unit times $L(p)$. The old part of its support is split, with $y=0$, so gives no change. If $h=0$, then $F=(0,f(\beta+c_0\alpha))$ and $\ell_1$ acquires a fixed nonzero multiple of the same reading by the primary primitive $L-c_0\alpha^2/2$. Choose $L(p)\ne0$ making $\ell_1=0$, possible because $\ell_1$ started nonzero. If $h\ne0$ take any nonzero reading. This proves that the required $N_1\ne0$ is compatible with $\ell_1=0$.

Realize the reading by the positive $\alpha,\beta$ commutator. At this and each subsequent auxiliary switch with $y\mapsto y+\xi$ require also zero readings of primitives $dz_i^*=\mu_i\cup\alpha$ for **all** newly introduced private additive rows. They exist by the disjoint support at the recorded places. The commutators on $\mu_i,\alpha$ are independent of the $\beta,\alpha$ one. This protects all prescribed private $R$-differences: the change $\Delta R$ has differential a multiple of $\alpha\cup\xi$, so the sum against $\mu_i$ changes by the new $z_i^*\cup\xi$ readings by the closed-cochain identity with those primitives. The same applies to any effective $G_\beta$ reading in case 2. No constraint is needed on the terminal $\mu_0,\mu_i$ commutators.

Finally, pay the $\beta$ gauge by a separate switch with $y(p)=1,\ n_1(p)=0$, ticking the same zero conditions. This leaves $N_1,\ell_1,\ell_2$ unchanged. In cases not using the $N_1$ switch the $\beta$ gauge may instead be paid before the private pairs. All auxiliary switches have $\beta=0$ on their support, so preserve the fourth test. For $N_\beta$ the effective $\omega$ trial has the same third $g$ as the scalar in a change by a scalar coboundary since the normalized difference has zero $g$ entry through order two. This also holds after including the $f\delta$ term since the local $\delta$ is unchanged. Thus old nonsplit terms are unaffected by compatible identifications, as in aone:mixed.

## 4. Completing cases 1 and 2

For case 1 add $1+d$ private pairs, with $d=2-q$, and for case 2 add $2+d$, reserving the last additive row as $\mu_*$. Carry out the scalar and terminal tests as in index-zero.md §§4–7. In case 2 the effective $K_y+tZ$ readings or the switch of §3 give the required entry against $W=F+a_1 n_1$ after selecting $a_1\ne0$; when $\nu'$ is independent use the terminal commutator instead. The other nonzero secondary entry is supplied by §2. Thus the same primary and secondary ranks and genuine matching follow. Only the remaining case with the dependent effective $G_\beta$ primitive needs the following additional argument.
