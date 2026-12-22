# C12. A third-digit test after the first projector lifts

Use the hypotheses and notation of [secondary.md](secondary.md), in particular $U\ne\gamma$, with either value of $f_r$. Assume that $cw$ is first Selmer and (196) holds. Otherwise [residual.md](residual.md) already gives the conditional stopping result. Allow both uses of the single-polynomial prime-value conjecture there and assume finite mixed three-primary Sha on the final positive field.

Here is a further case of the same stopping conclusion. Suppose in an orthogonal signed lift of the $w,d,r$ basis the projector $P=P_w$ commutes with Galois through $\lambda^3$, and
$$
                   C_2=P N_2\quad\text{is a second Selmer}.          \tag{215}
$$
Write $\rho(g)$ for the untwisted action and set
$$
   K_P(g)=\frac{[P,\rho(g)]}{\lambda^3}\bmod\lambda,\qquad
   \boxed{\quad K_P(g)e\ne0\quad\text{for some }
                                   g\in\ker(b,\psi,\gamma,U).\quad} \tag{216}
$$
The commutator in this display is the additive matrix commutator. Then the original mark is Kummer on a single twist over an admissible extension. In (215) one uses the seed second reduction from [invariant.md](invariant.md), so $\Phi_{N_2}(T_r)=0$ when that test is present. All the auxiliary probe choices below are made in its construction. This criterion does not assume that $P$ is an algebraic endomorphism.

## 1. Lifts and signs

A convenient sufficient case for (215) in (194) is $\beta=0,\ l=-\alpha,\ \rho=\alpha$, where $\rho$ here denotes the coefficient of $\gamma$ in (194). Thus $j_1=\alpha b,\ j_2=\alpha(\gamma+U)$ and (195) is $-\alpha\psi w-\alpha c r$. Change lifted basis by $I+\lambda H$ to first order, with $H w=\alpha r,\ H r=\alpha w,\ H d=0$. This is signed and preserves orthogonality to first order, since $H$ is self-adjoint and $\overline\lambda=-\lambda$. Orthogonalize to higher orders if needed, changing the basis only by $O(\lambda^2)$. The second action digit changes by $[B,H]$, subtracting $\alpha b,\alpha(U+\gamma)$ from the two cross entries. The new projector in the old basis is $P+\lambda[H,P]$ through length two. Since $[H,P]X=-\alpha\psi w-\alpha c r$, its projected second lift is exactly the one in (196). This proves (215) in the new basis. In particular this change does not modify the marked lift $N_2$.

The map $K_P$ in (216) is additive over $K$, since the first residual action is trivial there. It is unchanged by a scalar twist since the scalar commutes and reduces to one. It is skew-adjoint for the residual mixed form. Indeed the identity $\rho^\dagger\rho=\nu I$ for the scalar similitude gives
$
 [P,\rho]^\dagger=-\nu[P,\rho^{-1}]
 =\nu\rho^{-1}[P,\rho]\rho^{-1}.
$
Divide by $\overline\lambda^3=-\lambda^3$, using $\nu\equiv1\bmod\lambda$. The commutator has no within-block entries. Consequently if $k_d,k_r$ denote its $w,d$ and $w,r$ entries, then
$$
                    K_P(g)e=k_d(g)t+k_r(g)r,\qquad t=d-w.            \tag{217}
$$
In particular a nonzero reading is detected both by some vector of the lower-allowable plane $\langle t,r\rangle$ and by some vector of $D_*=\langle d,r\rangle$. The characters $k_d,k_r$ have signs negative and positive respectively. Equation (216) only uses the restrictions to the indicated kernel, so these characters need not be separately marked at the terminal roots.

## 2. A local identity for the third lift

By commutation, the projection of any global third cohomology lift of $N_2$ is a global third lift of $C_2$. At a good split old probe with $B=0,\ b=\psi=\gamma=0,\ c=a\tau$, $a=0,1$, compare their local bottom errors. Up to a common orientation,
$$
       \text{error}(C_2)-P\,\text{error}(N_2)
                     =a K_P(g)e\pmod{\tau M}                        \tag{218}
$$
as an unramified reading at its fixed Frobenius $g$. To prove this take an actual local third lift of $N_2$ with the prescribed second representative. In addition to the third torsion Kummer of $a e$, its difference through the second level is the bottom of a first local Kummer, hence of a torsion Kummer because the local scalar inertia is primitive. Thus the third representative up to bottom local Kummers is the torsion Kummer
$$
                    \frac{\rho_*(\sigma)-1}{\lambda}
                                (a\widetilde e+\lambda\widetilde m)
$$
through the third level, where $\rho_*$ is the twisted action and the covering vectors have been lifted integrally. This follows also by comparing inertia and then using the exact bottom inclusion of first Kummers. A change of the second representative by a coboundary is absorbed by changing $\widetilde m$, since a coboundary is itself the displayed expression with numerator vector divisible by $\lambda$. For $C_2$ use the same expression with $P(a\widetilde e+\lambda\widetilde m)$. It agrees with the projection through the second level by commutation through the third. Its third difference is precisely the commutator divided by $\lambda$ applied to $a\widetilde e$, giving (218). The chosen global third representatives project exactly, so they introduce no further term.

There are two uses of this identity. First at a good new switch $X=0$, the same argument with $a=0$ gives zero difference even if $K_P$ there is nonzero. Second, at two old probes having the same preseed Frobenius as (216) and the two slopes one and zero, assign opposite scalar-inertia vectors $\tau m,-\tau m$, with the usual choice of equal local orientation or compensating units. Pairing the difference (218) with these assignments gives a nonzero result when $m$ reads (217). The old scalar costs cancel against all fixed labels, and those against $c,\tau$ vanish individually. Include these probe pairs in the original preseed construction by specifying the untwisted fourth action as well as the earlier fixed data. Their elementary readings are allowed to be nonzero on the extra characters. Both slopes are permitted since the rotations vanish. Keep independent untouched copies for all earlier tests. No local height-three Kummer hypothesis on the future global lift is needed.

## 3. Preparatory variation with the lower comparison fixed

Repeat §§1 and 3 of [secondary.md](secondary.md) with the elementary root data $F_0=K(c,b,\psi,\gamma,U)$, not including any additional higher-action field. Use the marked $N_2$ and $C_2=P N_2$. They have the required complete-boundary trivializations and extend through the parameter family by (215) and [extended.md](extended.md) §1. At each new switch the first graph is scalar and $X=0$, so projection retains the second Selmer condition.

For the preparatory first class $T$, take $m=t$ if $k_d(g)\ne0$, and $m=r$ otherwise. The pair of local assignments in §2 is supported on the two probes with opposite inertias. Realize it by the scalar localization (178), with a positive scalar if $m=t$ and a negative one if $m=r$. Both $T$ and $P T$ are genuine negative first classes since all their nonzero old local restrictions are on scalar graphs and the switches also have scalar graphs. At retained inert places the positive scalar is zero and the negative class is in $r$, killed by $P$. At good unramified places take unramified local lifts. At every switch (218) with $a=0$ applies. Thus
$$
           \Phi_{C_2}(T)-\Phi_{N_2}(P T)\ne0.
$$
Moreover $\langle[T],[PT]\rangle_{\rm CT}=0$. Indeed the two blocks split through the second kernel, and the off-block entries of the second action are zero by (215). At every old common support and every switch the graph is scalar, giving the same projected primary comparison as (205).

When $f_r=1$ impose also $\langle[T_r],[T]\rangle=0$ so the zero value of $\Phi_{N_2}(T_r)$ is retained. Use (212) of [secondary.md](secondary.md). If $T$ is on $t$, the $d$ coordinate reads $G_d$ with nonzero alternating part $(1-s_0)\gamma\wedge\psi$. If it is on $r$, use $G_r$ with nonzero alternating part $(s_0-1)b\wedge\psi$. In both cases the relevant scalar tuple can be forced outside the old localization by new split detection zeros as in §3 of that note. Thus its main difference vector is nonzero and this one entry can be prescribed as in (206). The nonzero comparison in §2 was already obtained entirely at the old probes and is unaffected by this prescription. Also prepare $Y_1$ of §6 of that note on disjoint triples in case it will be needed.

Now apply (207) with this $T$ and $P T$. This preserves $C_2=P N_2$, changes the mixed lift only in the allowed bottom plane and makes $\langle[N_2],[C_2]\rangle=0$. The actual elliptic lifts are unchanged.

## 4. Terminal partners and stopping

Use the same second specialization as in [secondary.md](secondary.md), preserving this zero pairing by (201). For $f_r=0$ choose (208). If $f_r=1$ and $\Phi_{C_2}(T_r)\ne0$, use (208) with $T_r$ in place of $Z$, with both fixed entries retained by (175). In the remaining $f_r=1$ case choose (213). The scalar freedoms, all repeated detecting copies, the two-block counts and the negative primary prescriptions of those constructions apply unchanged.

Whenever the negative test $Z$ is used, add to its $D_*$-basis triples the two opposite inertia assignments of §2 with $m=d$ if $k_d(g)\ne0$, and $m=r$ otherwise. Use separate copies from the preparatory assignments and the fixed-label tests. These assignments have zero scalar costs, and are disjoint from the other partners. The test still has both scalar components outside the old global spaces by the triples and added detection places. Since $PZ=0$, (218) now gives
$$
                             \Phi_{C_2}(Z)\ne0
$$
without any prescription at new switches. Indeed at these two probes the difference gives the nonzero reading. At the retained triples all local contributions cancel by repetition, including when $B$ is not zero. The retained inert sites have $X=0$ and the graph is scalar, so again the difference is zero. At good unramified places use unramified local lifts. The uniform old assignments cancel all scalar costs even if (213) requires marking the coordinates of $Y_1$, which vanish on these copies.

The prescribed negative primary entries of (214) when needed use (212) as before; one merely changes their required values at the switches by the fixed old contributions. The $\Phi_{N_2}$ zero entries use the independent $r$-reading (126)–(127) exactly as there. The observed nonzero $\Phi_{C_2}(Z)$ is unaffected since it is purely an old cost. The remaining positive pair in (213) uses the independent two angular readings of $Y_1$. Thus (209) or (214) holds in full, and the same signed parity argument forces $X$ actual and $N_2$ actual. This finishes the proof under (215)–(216).


## 5. Computing a third digit by divisors

Here is one sufficient finite-field test for (216) on the ordered Picard model. It uses only small polynomial algebras. Choose a good split prime with residue field $F=\mathbf F_p$, $p\equiv1\bmod9$, with $\psi=0$ there. Suppose all six differences of finite branch labels have the same cube class. By rescaling the $T$-coordinate make them all cubes and, by twisting the curve over $F$, take its scalar to be one. These operations do not change the commutator reading of (216). Equation (37) gives zero first digit. Require the three skew readings (73) of [C25/second.md](../C25/second.md) to vanish. Then the entire second digit is zero since its self-adjoint part is scalar determined by the similitude, and $p\equiv1\bmod9$. Equivalently $\rho({\rm Fr})=1+\lambda^3 K+O(\lambda^4)$ on this twist. This stronger splitting condition suffices for the test.

For ordered finite labels $x,y,u,v$ put $E=P_x-P_y$, take $O$ at infinity and use the functions of [evaluation.md](evaluation.md) §3. More explicitly put
$$
 \begin{gathered}
  U=(T-x)/(T-y),\quad V=Y(U-1)^2/a_0,\quad
  a_0^3=(y-x)^2(y-u)(y-v),\\
  b_0^3=(u-x)/(u-y),\quad c_0^3=(v-x)/(v-y),\qquad
  g(R)=R(R-b_0)(R-c_0)(R-1)^2,\quad R^3=U,\\
  V^3=f(U)=U(U-b_0^3)(U-c_0^3)(U-1)^2,\qquad
  h=1+V/g(R)+g(\zeta^2 R)/V,\qquad G_E=N_{R/U}h .
 \end{gathered}
$$
Let $D_E=\operatorname{div}(G_E)/3$. It is an integral rational divisor by that note. It represents a first division of $E$. Indeed (24) gives $(\sigma^2-1)D_E=-E$ in the Jacobian, using pullback on functions and pushforward on divisors. Since $\sigma^2-1=\lambda(1+\sigma^2)$ and $(1+\sigma^2)E=-E$, this gives $\lambda D_E=E$. The operator $1+\sigma^2=-\sigma$ is a unit on the Jacobian.

For another ordered pair $E'$ the cube class
$$
                       [G_{E'}(D_E)]=\pm\beta(E',K E)                \tag{221}
$$
uses a common nonzero normalization. To see this choose a rational first division $D'$ of $D_E$, possible since $\rho({\rm Fr})=1\bmod\lambda^3$. Its first Kummer is $K E$, by dividing the Frobenius difference on a third division of $E$. Formula (24) identifies the evaluation with $-[U_{E'}(D')]$, which reads this Kummer as claimed. Changing the auxiliary roots affects neither side. Since $K$ is self-adjoint by the polarization, these readings are symmetric. To read (216) it suffices to compute (221) for first entry $w=e+t$ and second entry $d=e-t$ or $r=(P_x-P_u)+(P_y-P_v)$. These are, up to a unit, the two off-block coefficients of $[P,K]$.

Here are computational details specifying divisors and constants in (221). Write $g_i=g(\zeta^iR)$ and
$$
       Q=V^2+Vg_0+g_0g_2,\qquad
       W=g_0g_2^2+g_1^2g_2+g_0^2g_1-3f(U).
$$
Then $G_E=N_{R/U}Q/V^6$. The polynomial $W$ is invariant under $R\mapsto\zeta R$, has degree at most five in $U$, and vanishes at $U=0$. Away from the branch values a zero of $G_E$ requires all three conjugates of $Q$ to vanish, by $\rho h=(g_0/V)h$ for $\rho(R)=\zeta R$. Subtracting these equations gives $V(g_0-g_1)=g_0(g_1-g_2)$ and its rotations, whose elimination gives $W=0$.

Use auxiliary roots for which $W/U$ is a separable quartic prime to $f$, and in its algebra reduce modulo $R^3=U$. From the coefficient of either $R$ or $R^2$ in $Q=0$ determine $V$ linearly if the multiplier is invertible. Verify directly that $V^3=f(U)$ and $Q=0$ there. These conditions suffice and are checked by the script. Let $Z_E$ be the resulting four-point divisor, with $T=(Uy-x)/(U-1)$, $Y=a_0 V/(U-1)^2$. Then
$$
                           D_E=Z_E-P_u-P_v-2O .
$$
Indeed over each of $U=b_0^3,c_0^3$, the three orders of $h$ are $-2,0,-1$. Over $U=1$ they are $-4,0,-2$. At $U=0,\infty$ all terms are finite in the local ring, and there are no other poles. The four zeros of $Z_E$ each supply at least three by divisibility of the divisor, so they exhaust the total pole degree twelve.

To evaluate $G_{E'}$ on $Z_E$, choose its own roots avoiding common zeros, compute in this quartic algebra and take the determinant of multiplication. The norm in $R$ of $a+bR+cR^2$ is $a^3+b^3U+c^3U^2-3abcU$. At a subtracted branch point use leading coefficients. In the notation of the evaluating function, at $P_u,P_v,O$ these classes are $[g(\zeta^2 d_0)/g(\zeta d_0)]$ with $d_0=b_0,c_0,1$ respectively. This follows from the split formula at the end of evaluation.md §3, choosing $R=\zeta d_0$ where the ratio is a unit. At $P_x,P_y$ they are
$$
              \left[\prod_{\omega\in\mu_3}
                      (1+\omega^{-1}+\zeta^{2s}\omega)\right],
              \qquad s=1,\ 5
$$
respectively. Here the leading $g_0/V$ ranges over the three cube roots of unity and $g_2/g_0$ tends to $\zeta^{2s}$. This completes the finite calculation.


## 6. An absolutely simple example passing the new test

Take the normalized norm parameters $r_0,p_0$ of [firstdigit.md](firstdigit.md) §2 and the parameters of (193) as follows:
$$
  t=-22/45,\qquad h=-2/7,\qquad
  r_0=\frac{473849}{148120},\qquad p_0=-\frac{3510325504}{242565123555}.
$$
The common root field is $F=\mathbf Q(\sqrt{-119})$. Choose the original complex conjugation sign, so $K_0=F(\zeta)$, $\epsilon=+,\delta=-$ for cyclic $D$. The normalized ordered reductions at $61,127,181$ are respectively
$$
 (9,47,11,44),\qquad(98,36,55,78),\qquad(177,71,91,156).
$$
Their $(b,\gamma,U)$ readings are $(2,0,2),(0,1,0),(2,0,0)$ in the conventions of [third_check.py](third_check.py). They certify independence. We have $G=b,V=0$, hence the invariant line, and $U\ne\gamma$. Both tests of (193) vanish before adjoining any rotations:
$$
     M_0=-\frac{67}{15435}(-6+\zeta)^3,\qquad
     R_0+R_0^{-1}=\left(\frac{6119}{2881}\right)^3
                       -3\left(\frac{6119}{2881}\right).
$$
The trace criterion of [C25/descent.md](../C25/descent.md) applies.

In this noncyclotomic case choose the signed basis also respecting the automorphism fixing $\zeta$ and inverting $\alpha$. To justify this, one can use the ordered Picard model with rational scalar for the untwisted representation. The kernel of its action above $K_0$ through every finite precision is a three-group, so a Sylow two-subgroup realizes the two commuting involutions of $K_0/\mathbf Q$. Average lifts for their simultaneous signs and orthogonalize as in [residual.md](residual.md) §1. It is enough to do this through precision four, extending the resulting integral directions for the original signs. The additional involution exchanges both pairs of roots, acting by $(-,-,+)$ on $w,d,r$. As both cube conditions hold outright, the proof of (193) gives vanishing on $\ker(b,\gamma,U)$, without including the independent $\psi$. The signs under the original conjugation put $j_1\in\langle b\rangle,\ j_2\in\langle\gamma,U\rangle$. Under the additional involution $j_1$ is even and $b$ odd, while $j_2$ is odd and $\gamma,U$ even. Therefore both $j_i$ vanish identically. Since $U,\gamma$ are independent, (195) is zero. Thus (196), whenever it holds, gives precisely (215).

At $14887$ one can take $\alpha=5890,\ \zeta=7382$ in the residue field. After scaling the labels by $1/(x-y)$ the tuple is
$$
                 (11750,11749,12838,11020).
$$
The first and second digits on the scalar-one model of §5 vanish. The matrix of (221) on the four ordered pairs $(x,y),(u,v),(x,u),(y,v)$ is
$$
                  \begin{pmatrix}
                    2&0&2&0\\
                    0&1&1&2\\
                    2&1&2&1\\
                    0&2&1&0
                  \end{pmatrix}.
$$
Adding the first two rows and evaluating at $d,r$ gives $1,2$. Both readings in (216) are nonzero once the cyclic field $D$ is chosen split here. Run `python3 -B third_check.py --all` from the directory of this note to reproduce these checks, including all auxiliary root choices for which the displayed divisor algorithm applies. The script also checks a zero reading on the degree-five locus of [five.md](five.md). The checks at $37$ use [simple.py](simple.py) and the absolute simplicity criterion of [exceptions.md](exceptions.md). The counts for the normalized scalar-one model are $37,1373,51736$, the first Frobenius coefficients $-1,2,359$, with power certificate at $137$. Hence the example is absolutely simple.

As in exceptions.md §7 there are infinitely many choices of cyclic $D$ with full rotations, split at the listed primes and yielding everywhere locally soluble surfaces. Include the listed primes in the finite splitting list there, and choose the new conductor prime outside all ramification of the fixed characters. The new character $\psi$ is then independent of $b,\gamma,U$. For the geometric application one retains the corresponding hypotheses of the earlier notes. This example shows strict improvement at the level of action tests. It does not assert that every possible seed for this example satisfies (196), nor that the prime-value conjecture or any finiteness hypothesis has been discharged.
