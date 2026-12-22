# C12. An inert cubic at three and the opposite two deep pairs

Continue [local.md](local.md) §§7–8 in the cyclotomic first row. The hypotheses here include full rotations, cyclic $D$, the geometric inputs to the height-three construction, and
$$
        h\equiv-1\bmod3,\qquad v_3(\nu)\ge1,\qquad
                    D\text{ inert at }3 .                            \tag{99}
$$
I give a local calculation for the auxiliary first Selmer test of [C25/commutator.md](../C25/commutator.md) §§3–5. It removes the remaining commuting class in this case. The method compares two different local scalars at copies of the same completion. It requires no change to the two actual elliptic labels in the global argument.

The negative commuting generator $L_0$ in the normalized first row of (78) satisfies
$$
        L_0e=r,\qquad L_0r=-e+t,\qquad L_0t=-r .
$$
It is self-adjoint. Thus the candidate first test $T=L_0X$ has as a global second cocycle the image under $L_0$ of the mixed global second cocycle for $X$, in linear coordinates through $\lambda^2$. This follows from commutation with the entire first digit. At our two local places we will prescribe opposite auxiliary values $\pm y_0t$ for a scalar character $y_0$, with both $y_0t$ and $L_0(y_0t)$ first local Kummers. Consequently the primary reading against $T$ may be calculated with **any** actual local second lift of $X$ in place of the given second lift. Changing it adds $L_0$ of a first Kummer and pairs to zero by self-adjointness and local isotropy. The local second lift of $T$ used for comparison can of course also be any actual one. This observation allows a calculation with divisors, independent of all chosen lower representatives.

## 1. Local models

Work over
$$
      L=\mathbf Q_3(\zeta,\iota),\qquad
      \lambda=\zeta-\zeta^2,\quad\iota^2=-1,\quad
      \kappa=\mathbf F_9,\quad \operatorname{ord}(\lambda)=1 .
$$
Here $\zeta$ is the primitive cube root used so the curve deck action on coordinates multiplies $Y$ by $\zeta$, and the divisor action is pushforward by that map. Use the difference of the second and first deck powers for the Kummer operator, as in [evaluation.md](evaluation.md). We use the same polarization convention on every factor. We write $O(\lambda^\alpha)$ for order at least $\alpha$, with this valuation on all extensions. Let $\operatorname{tr}:\kappa\to\mathbf F_3$ be the residue trace. Units $1+\lambda^3 b$ represent the unramified classes, with label proportional to $\operatorname{tr}(\bar b)$, by (91). The same calculation over larger extensions shows that a unit $1+O(\lambda^3)$ represents an unramified class there, possibly zero.

In (92) put $y=h^3$, $\delta_1=\nu^3,\delta_2=-\bar\nu^3$. Thus
$$
       (x,y,u,v)=(0,y,y+\delta_2,\delta_1),\qquad
       a_0=\operatorname{ord}(\delta_1)=\operatorname{ord}(\delta_2)
                   \ge6 .
$$
All branch differences are cubes, so $b=\gamma=0$ locally. At our two choices of scalar take
$$
 C_A:\quad Y^3=A z(z-y)(z-y-\delta_2)(z-\delta_1),\qquad
                   A=1+\lambda\iota\quad\text{or}\quad A=1.          \tag{100}
$$
Then $D_W=[A]I$, and the elliptic digits are $[A]\pm\psi$, where $\psi$ is nonzero and unramified by (99). Use the local label $c=0$, so the desired upper and its test are
$$
          X=\psi r,\qquad T=-\psi w,\qquad
 w=e-t,\quad p_1=(1,0,0,-1),\quad p_2=(0,1,-1,0).
$$
The vectors $p_1,p_2,w$ are orthogonal of norms $1,1,-1$, with $p_1+p_2=r,\ p_1-p_2=e+t$.

Write $E_B$ for the comparison curve $V^3=B U(U-1)$. Both $E_A,E_{A^{-1}}$ are used to compute mixed local classes. They are distinct in role from the two actual elliptic axes in the global method. Set $s=U/(U-1)$, so $B s(s-1)$ is a cube at an $E_B$ point.

## 2. Actual mixed divisors for $X,T$

Choose units $v_+,v_-$ of residues $1,-1+\iota$, in either order. With $v_0=v_+-v_-$ one has
$$
 \operatorname{tr}(\bar v_0)\ne0,\qquad
             \operatorname{tr}(\bar v_+^{-3}-\bar v_-^{-3})=0 .
$$
Indeed the two residues of $v_\pm^{-3}$ have the same trace. Orient the order so that differences of the unramified classes $[1+\lambda^3 v_\pm^3]$ give $\psi$.

For either choice $v_\pm=v_*$, on the comparison curve $E_B$ use the unique $U^B_*$ near one with
$$
                    B U^B_*(U^B_*-1)=\lambda^3 v_*^3 .
$$
In particular $U^B_*=1+\lambda^3 v_*^3/B+O(\lambda^6)$. On $C_A$ use two inner charts
$$
 z_1=\delta_1 s,\qquad z_2=y+\delta_2 s,\qquad
 F_1=(z_1-y)(z_1-y-\delta_2)/y^2,\qquad F_2=z_2(z_2-\delta_1)/y^2 .
$$
For each $i=1,2$, solve
$$
                 A U(U-1) F_i=\lambda^3 v_*^3,\qquad
                              U=1+\lambda^3 q
$$
for a unit $q$ by Hensel. Indeed $F_i=1+O(\lambda^3)$ as an integral function of unit $q$, and after division by $\lambda^3$ the reduced equation is $q=\bar v_*^3$. This gives $U=U^A_*+O(\lambda^6)$ and an actual point of $C_A$, since $y,\delta_i$ are cubes. Subtract the point for $v_-$ from that for $v_+$, calling the resulting divisor $D_i$.

The first label of $D_i$ is exactly $\psi p_i$. Its own pair ratio is $U$, and the other ratio is a cube. For the remaining projection on $w$ it suffices to check that the two values of $F_i$ have the same class, since the product of all factors has fixed class. This is automatic for $a_0>6$. At $a_0=6$ their expansions modulo $\lambda^4$ are
$$
           F_1\equiv1-2\delta_1s/y,\qquad
           F_2\equiv1+2\delta_2s/y .
$$
The coefficients of $\lambda^3$ are fixed elements of $\mathbf F_3$ times $\bar v_*^{-3}$, since $\nu\in\mathbf Q_3(\zeta)$. The trace identity above gives equality of classes in this case too.

For the outer chart take $U=U^{A^{-1}}_*$, $z=yU/(U-1)$. The ratios $(z-\delta_1)/z$ and $(z-y-\delta_2)/(z-y)$ are $1+O(\lambda^9)$. Since $A z^2(z-y)^2$ is a cube, this gives points on $C_A$. Their difference $D_o$ has first label $\psi w$, by the $e,t,r$ projections. Thus
$$
                    D_X=D_1+D_2,\qquad D_T=-D_o                    \tag{101}
$$
are actual local divisors with the desired first classes. The exact comparison with the two zero elliptic labels is checked below.

## 3. A shared auxiliary class

Take
$$
                       y_0=[1+\lambda+\lambda^2(\iota-1)] .
$$
It is a first label on $E_A$ and $E_{A^{-1}}$ for both choices of $A$. In fact one can realize this label up to an unramified class using $U=\rho(1+\lambda+\lambda^2(\iota-1)+O(\lambda^3))$, with residues as follows.
$$
 \begin{array}{c|c}
 B&\rho\\\hline
 1+\lambda\iota&-\iota\\
 (1+\lambda\iota)^{-1}&\iota\\
 1&-1
 \end{array}
$$
For the first two rows put $B=1+\lambda d+\lambda^2 b_2+O(\lambda^3)$ and $k=\rho/(\rho-1)$. The element $\rho$ is a cube and $\rho-1$ divided by its Teichmüller representative is $1-\lambda^2+O(\lambda^3)$. Indeed $(\rho-1)^8=16$, and division by eight gives the stated second digit. For $U=\rho(1+\lambda+\lambda^2 j)$ the two digits of $B U(U-1)$ after Teichmüller normalization are
$$
              d+1+k,\qquad
         b_2+(1+k)j+k+d(1+k)-1 \quad\bmod\lambda .
$$
Both vanish at $j=\iota-1$ in the two rows with $(d,b_2)=(\iota,0),(-\iota,-1)$. Since $2\rho-1$ is a unit, Hensel allows a change $O(\lambda^3)$ in $U$ making the normalized product one. In the last row take $U=-(1+\lambda+\lambda^2 j)$ as it stands. The product $U(U-1)$ equals $-1+\lambda^3(2j-1)+O(\lambda^4)$, a cube since $\operatorname{tr}(2j-1)=0$. The unramified class can always be removed by the differences of the comparison points in §2.

It follows that $y_0 p_1,y_0 p_2,y_0 w$ are first mixed Kummers. Indeed insert the first-column coefficient $B=A$ in the two inner charts and $B=A^{-1}$ in the outer chart using these unit $U$'s away from one. The unwanted ratios are now $1+O(\lambda^6)$. In each case subtract infinity. The other coordinates in the indicated orthogonal basis are zero up to multiples of $[A]$, by the constant product and the cubes $y,\delta_1,\delta_2$. These multiples may be removed by the torsion digit $[A]I$, and all unramified corrections by §2. In particular
$$
               y_0 t,\ -y_0 r=L_0(y_0t)\in\mathcal K_L,\qquad
                             \{y_0,[A]\}=0 .                          \tag{102}
$$
The last equality follows also from the comparison elliptic group containing both classes.


## 4. How the second calculation is read

Set $L'=L(\sqrt[3]A,\sqrt[3]{\psi})$, using any representative of the unramified character. On $L'$ the first labels of (101) and all first digits vanish. We write $\simeq$ for equality of classes on $L'$ modulo unramified classes. Two facts will be used repeatedly.

* Values with ratio $1+O(\lambda^3)$ have equal classes for this comparison. More generally when the leading terms are nonunits it is the **ratio** which must have this depth.
* The kernel of $H^1(L,\mathbf F_3)\to H^1(L',\mathbf F_3)/H^1_{\rm nr}(L',\mathbf F_3)$ is $\langle[A],\psi\rangle$. Indeed the inertia of $L'$ is the kernel on the inertia of $L$ of the one character $[A]$. Thus a character in the kernel of the displayed map is unramified after subtracting a multiple of $[A]$.

For an actual second cocycle of a divisor $D$ with first label zero on $L'$, its bottom coordinate there, contracted against a branch difference $p$, is the negative of the class $G_p(D)$ of [evaluation.md](evaluation.md) (23)–(25). The formula uses the rational function $U=(z-x_p)/(z-y_p)$ for the two branch points of $p$. Let $B,C$ be the values of $U$ at the other two finite branches and $b^3=B,\ d^3=C$. The transformed equation at $U$ has cube coefficient over $L'$, since all differences are cubes and $A$ is a cube there. On points with $R^3=U$ individually in $L'$ the function giving this class is
$$
  \mathscr G(R;b,d)=\frac{g(\zeta R)}{g(R)},\qquad
                   g(R)=R(R-b)(R-d)(R-1)^2.                         \tag{103}
$$
All the individual roots used below exist. For the own close-pair ratios they do by §2, for the opposite pair the ratios are deep units, and for the $e$-ratio at the inner points the class is in $\langle[A],\psi\rangle$ by the inner equations, since each $F_i$ and distant factor is an unramified class. The outer ratios used below are individually unramified classes. One can choose the indicated cube root at each point, since the evaluated function downstairs has the same class. We use the elliptic version $\mathscr G_E(R)$ with $g_E(R)=R(R-1)$.

For convenience let $g_B$ denote the additive elliptic evaluation on the difference of the two comparison points $U^B_*,V_*^B=\lambda v_*/\sqrt[3]B$ of §2 on the untwisted curve $V^3=U(U-1)$. The following alternative evaluation will remove the choice of individual $R$:
$$
 g_B=
 \left[\frac{2U^B_+-1-\lambda-2\lambda V^B_+}
             {2U^B_--1-\lambda-2\lambda V^B_-}\right]
       \ \simeq\
          [1-2\lambda^2 v_0/\sqrt[3]B].                              \tag{104}
$$
To verify the first equality use $Y_1=2U-1$, so $Y_1^2=4V^3+1$. The indicated numerator function is the tangent at $W=(V,Y_1)=(-1,-\lambda)$. It has divisor $3W-3O$ by substitution in the tangent line. For the deck operator $\sigma(V)=\zeta V$, the difference $\sigma^2W-\sigma W$ equals $(0,-1)$, the $U=0$ branch. In fact the chord for this sum has equation $Y_1=-2V+1$. Thus the adjoint of the Kummer operator sends $W$ to the negative of the $U=0$ branch generator. Evaluation of this tangent on a $\lambda$-multiple therefore gives the negative of the first $U$-evaluation on its division, by the three-Weil evaluation and adjoint relation of [evaluation.md](evaluation.md) §§2–3. This is precisely the defining evaluation of $G_E$ on such multiples. Here the difference is a $\lambda$-multiple over $L'$ because the first label vanishes. The same identity also applies to the ratios $\mathscr G_E(R)$ in (103). The last comparison in (104) follows by division by $1-\lambda$ and $U^B_*=1+O(\lambda^3)$.

## 5. The required mixed evaluations

We claim, in additive notation,
$$
 \begin{array}{rlrl}
    G_{p_i}(D_i)&\simeq g_A,&G_{p_i}(D_{3-i})&\simeq0,\\
    G_e(D_1+D_2)&\simeq0,&G_t(D_o)&\simeq g_{A^{-1}} .               \tag{105}
 \end{array}
$$
The following details include the boundary $a_0=6$. A depth-three term may be dropped here only by the rule of §4.

**Own pair.** In the $p_i$-coordinate the remaining values $B,C$ of §4 differ from one by terms of order $a_0$. Choose $b,d$ differing from one by order $a_0-2$ by the cube-root calculation of [local.md](local.md) §4.1. At the points of $D_i$, $\operatorname{ord}(R-1)=\operatorname{ord}(\zeta R-1)=1$, since the first $U$ label is nonzero unramified for each of the two residues chosen. So at $R,\zeta R$ the quotient $g/g_E$ is a cube times $1+O(\lambda^{a_0-3})$, exactly as in local.md §4.2. Also $U/U^A_*=1+O(\lambda^6)$, so its cube root may be taken $1+O(\lambda^4)$, changing the elliptic expression by at most a factor $1+O(\lambda^3)$. This gives the first assertion.

**Opposite pair.** Write $U=(z-a)/(z-a')$ for the ratio on the opposite pair and $c_1,c_2$ for the close branches in the chart of $D_{3-i}$. Then $z-a,z-a'$ are units, $U-1$ has order $a_0$, and $R$ may be chosen near one of depth $a_0-2$. Each $b_j=\sqrt[3]{U(c_j)}$ is chosen at that same depth. Between the two points the ratios of $R$, $R-1$, and of every factor in $g(\zeta R)$ are $1+O(\lambda^3)$. Indeed the two $U$'s differ by order at least $a_0+3$ as their $z$'s differ by order at least three. Hence the close roots differ by order at least $a_0+1$, and each factor $\zeta R-b_j$ or $\zeta R-1$ has order one. For the remaining factors use
$$
         R-b_j=\frac{U(z)-U(c_j)}{R^2+R b_j+b_j^2},\qquad
         U(z)-U(c_j)=\frac{(a-a')(z-c_j)}{(z-a')(c_j-a')}.
$$
The first denominator divided by $3b_j^2$ is $1+O(\lambda^3)$ since $R-b_j$ has order at least $a_0+1$. Thus the ratio of the two products of these factors has the class of the ratio of $(z-c_1)(z-c_2)$ up to unramified classes. This is zero modulo unramified classes by the mixed equation and the distant unit factors. This proves the second assertion.

**The $e$-coordinate.** Take $U=z/(z-y)$. In its two remaining branch values put $b^3=\delta_1/(\delta_1-y)$, $d^3=(y+\delta_2)/\delta_2$. At a matched pair of inner points, one on each chart with the same $v_*$, write $R_1^3=U(z_1)$, $R_2^3=U(z_2)$ and $\rho_2=1/R_2$. Then
$$
 \begin{split}
  &\operatorname{ord}(R_1)=\operatorname{ord}(\rho_2)=a_0/3-1\ge1,\qquad
    \operatorname{ord}(b)=\operatorname{ord}(1/d)=a_0/3,\\
  &R_1/\rho_2=\sigma_0+O(\lambda),\qquad b d=\sigma_0+O(\lambda).                  \tag{106}
 \end{split}
$$
Here $\sigma_0=(-1)^{\operatorname{ord}(\nu)}$. For the second line the cubes of these ratios are $\sigma_0+O(\lambda^3)$. Indeed $-\delta_1/\delta_2=(\nu/\bar\nu)^3$ and $\nu/\bar\nu\equiv\sigma_0\bmod\lambda$. The $s$'s for the same $v_*$ differ by a ratio $1+O(\lambda^3)$ by §2. These observations give (106), and the negative sign can occur only for $a_0\ge9$.

For small $R$ with these orders, factor out the two leading powers of $\zeta$ in (103). Modulo $1+O(\lambda^3)$ this gives
$$
 \mathscr G(R;b,d)
     \equiv\zeta^2\left(1+(1-\zeta^{-1})\,b/R
                              +2(1-\zeta)R\right).                 \tag{107}
$$
Here $b/R$ has order one, the $d$-factor contributes only order at least three, and higher powers in the other expansions have order at least three. At $R_2$ invert the variable. The reciprocal polynomial gives the same expression with $\zeta$ replaced by $\zeta^{-1}$, $R$ replaced by $\rho_2$ and $(b,d)$ replaced by $(1/d,1/b)$. The two $b/R$ terms cancel by (106), including when both signs are reversed. The terms involving $R$ cancel when $a_0=6$ and vanish to the required order when $a_0\ge9$. Thus the product at matched points is $1+O(\lambda^3)$, proving the third assertion after taking differences.

**The outer point.** The $t$-ratio is $(z-y-\delta_2)/(z-\delta_1)$, differing from $1/U^{A^{-1}}_*$ by a factor $1+O(\lambda^9)$. The two other branch values give one small cube root of order $a_0/3$ and one large one of order $-a_0/3$. For $R$ near one, their contributions in (103) equal $\zeta$ and one, respectively, each up to $1+O(\lambda^3)$. Consequently $\mathscr G(R;b,d)\simeq\mathscr G_E(R)^2$. Replacing $R$ by the corresponding exact reciprocal root changes this by a factor $1+O(\lambda^3)$, since its difference from that root has order at least seven. The automorphism $U\mapsto1/U,V\mapsto -V/U$ of $V^3=U(U-1)$ induces negation on its Jacobian. It is a nontrivial involution fixing the remaining branch and interchanging the other two. Its action on differences is therefore negation. Hence the outer evaluation on the difference is $-2g_{A^{-1}}=g_{A^{-1}}$, proving (105).


## 6. Exact local comparison and the two different readings

Write $Z_X,Z_T$ for the bottom cochains of actual second Kummers of (101). Use a common linear splitting of the two layers, so that $d Z_X=-D_W\cup X$ and similarly for $T$. The $e$-coordinate of $Z_X$ is additive, since $D_W=[A]I$ and $X_e=0$. By the third formula of (105) and §4 it is in $\langle[A],\psi\rangle$. More intrinsically the scalar discrepancy with $\eta$ in (12) lies in this span. Indeed over $L'$ the mark, the two upper elliptic labels and $X$ vanish, and the two zero elliptic points can use the zero second lifts. Thus the discrepancy restricts to the $e$-evaluation in (105), up to sign, and the kernel statement of §4 applies. Both generators of the span are supplied by the two torsion digits $[A]\pm\psi$. Therefore (12) can be satisfied exactly by actual lower elliptic corrections with the upper labels fixed. Perturb in cosets modulo $\lambda^2$ as in [local.md](local.md) §2 to use the required open charts.

For the commuting test, its primary reading against $y_0t$ at this place is the scalar Hilbert symbol with $y_0$ of the additive character
$$
        \Delta_A=\beta(L_0 Z_X-Z_T,t)=(Z_X)_r-(Z_T)_t .
$$
The sign here is common to the two places. The first two formulas of (105) give $(Z_X)_r\simeq-g_A$, since pairing with $p_1+p_2=r$ gives $-2g_A=g_A$. The fourth gives $(Z_T)_t\simeq g_{A^{-1}}$ since $D_T=-D_o$. Thus $\Delta_A\simeq-(g_A+g_{A^{-1}})$. Writing $\alpha^3=A$, (104) gives
$$
              -\Delta_A\simeq[1-2\lambda^2 v_0(\alpha+\alpha^{-1})].
                                                                    \tag{108}
$$
For $A=1$ this is the class on $L$ given by $1+\lambda^2 b_1$ where $\bar b_1=-\bar v_0$. For $A=1+\lambda\iota$ take $\varpi=\alpha-1$, of order $1/3$. Then
$$
 \alpha+\alpha^{-1}=2+\varpi^2+O(\lambda),\qquad
           \varpi^6=\lambda^2\iota^2+O(\lambda^3).
$$
The second equality follows by expanding $(1+\varpi)^3=1+\lambda\iota$ and squaring the expression for $\varpi^3$. Since
$$
 (1+2v_0\varpi^2)^3
    =1-2\lambda^2 v_0\varpi^2+\lambda^2\iota^2(2v_0)^3+O(\lambda^3),
$$
division by this cube in (108) gives the class on $L$ of $1+\lambda^2 b_2$ with
$$
           \bar b_2=-\bar v_0+\iota^2\bar v_0^3
                            =-\bar v_0-\bar v_0^3.
$$
These comparisons on $L'$ determine each additive character on $L$ up to $\langle[A],\psi\rangle$, which pairs trivially with $y_0$ by (102) and its unit valuation. The difference of the two readings is nonzero. Indeed the trace of $\bar b_2-\bar b_1=-\bar v_0^3$ is nonzero and the leading depth-one coefficient of $y_0$ is one. Formula (91) thus gives a nonzero Hilbert symbol. This argument compares the two readings in the **same** $L$, even though the auxiliary $L'$'s differ.

## 7. Global use of the two local prescriptions

At the preliminary step of [local.md](local.md) §3 use three identical copies for each of the two scalars in (100), six local copies in all, and choose the prime degree large enough for all six. At a split cyclotomic component their common field can be $L$ extended by the local quadratic direction field if needed. This additional extension has degree prime to three. Both exact local comparisons persist by restriction, and the nonzero difference of §6 is multiplied by the same invertible degree. Use signed conjugates on the opposite components. The old support and trace sums are unchanged by each triple as in local.md §6. Thus the construction through height two still works with these additional protected places.

If the commuting candidate fails to be a first Selmer test there is nothing to correct for it. Otherwise apply the auxiliary class construction of [C25/commutator.md](../C25/commutator.md) §§3–5 at the height-three raising step, adding the following prescriptions for its negative-sign $Y$. On a designated positive component of **one** copy of the first scalar take $y_0t$, and on the matching component of **one** copy of the second take $-y_0t$, each repeated in the later split copies. Take the conjugate values with the required sign. Use zero on the four other initial copies. These choices are independent of the ordinary commutator-probe prescriptions in that argument.

Here are the necessary changes in the verification for $Y$.

* Both prescriptions are first local Kummers by (102). Their scalar costs against the additive characters of the fixed preseed field cancel, since the two restrictions come from the same fixed local coefficient field. On both places $c=0$ and $\tau=[A]$ pairs trivially with $y_0$ by (102). Thus the costs against all fixed characters, $c$, and $\tau$ vanish before any of the extra tagged adjustments. This argument also works by taking the two prescriptions just on the positive components, and then projecting to the required sign. Choose identical local prolongations for the fixed field. The additive characters of that field are unchanged by the disjoint preliminary prime extensions used to insert the copies.
* The remaining costs, on input labels, the extra output direction and attachment tags, are absorbed exactly as in C25/commutator.md §3 by unramified values at the corresponding probes. The prescriptions at either new component have a single nonzero scalar coordinate. Thus their pairwise cups are zero, as required by the successive scalar corrections there. At all later auxiliary ramified places the full marked field still splits.
* At ordinary commutator probes the commuting candidate has zero measurement by (62) of that note. At the new components its measurements are those of §6, independent of the actual second representatives by (102). Contributions from conjugate places multiply the paired reading by two, and those from all later split copies by a degree prime to three. At the unramified adjustment probes and new split correction primes the measurement is zero as in C25/commutator.md §4.

Consequently the new row is nonzero on the line spanned by the commuting candidate. The ordinary probe rows already separate all tests modulo this line. Linear combinations therefore suffice for all the corrections at height three, and $Y$ has zero $e$-coordinate throughout. The remaining steps are those of C25/commutator.md §5 and [tower.md](tower.md). This proves the asserted height-three implication under (99). It does not bound the full radical dimension on the final twist.

In particular the second alternative at the end of [local.md](local.md), when combined with this argument, requires $v_3(\nu)\ge3/2$ and $D$ **split** at three for any residual exception. The unit case $h\equiv1\bmod3$ remains separate.
