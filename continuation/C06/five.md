# C06 N. A local line at three for all normalized parameters of valuation five

Use the notation and geometric, cohomological, analytic and finiteness inputs of C06 C and the local projection identity of C08 `branch.md`. Here $h=0,\ d^3-U=1$ in multiplicative notation, and $v_3(27U)=5$. We first prove a local assertion with no global hypotheses.

## The local assertion

Let $F=\mathbb Q_3$ and $c$ a noncube unit. For $J,J'$ of reverseweak:local the pure first branch condition $X_1$ in the sign kernel is exactly the unit line, and $Y_1$ in the ordinary kernel is exactly the unramified line. Over $F(\zeta)$ the corresponding dimension is two. These statements hold whether or not $J'$ has CM.

Write $t=(d+2)/3$. Then $d\equiv1\bmod 3$, $v_3(d-1)=1$, and $1-t$ is a unit. The rational line $\widetilde Q$ on $J'$ is generated, up to sign, by $(3(d+1),-4)$ on the Vélu model
$$
       y^2-3dxy-y=x^3-15dx-27d^3-7 .
$$
The point and the identification of its line are checked by the division polynomial as in C08 `branch.md`. Translate it to the origin and make the tangent horizontal. Its slope is $-3$, and the resulting coefficients are $-3(d+2),-9(d^2+d+1)$ in degrees one and three. Dividing by $3$ in Weierstrass weights gives
$$
    E:\quad y^2+Axy+By=x^3,\qquad
          A=-3t,\qquad B=-(1-3t+3t^2).
$$

Here are two useful descent equations. The kernel $R_0$ of $\nu:J'\to J$ is the sign line, and the dual rational generator is $Q=(0,0)$ on
$$
                   J:\quad y^2-3dxy-y=x^3 .
$$
For the sign line $\widetilde Q^\chi$ on $E^\chi$ take the quotient by that line. Its target is $(E/\widetilde Q)^\chi$, and its dual rational generator has Tate normal form
$$
                 y^2+Axy+(A^3/27-B)y=x^3 .
$$
Indeed on the Vélu quotient, completing the square gives
$$
 Y^2=x^3+\tfrac{A^2}4x^2-\tfrac92ABx-A^3B-\tfrac{27}4 B^2.
$$
The sign generator there is at $x_0=-A^2/3$, $Y_0=(A^3-27B)/(6j)$, $j^2=-3$. For the $x$ coordinate substitute the nonkernel roots of $3x^3+A^2x^2+3ABx+3B^2$ into the quotient map $x+AB/x+B^2/x^2$. The tangent slope is $Aj/2$. Put $x=x_0+j^2X$, $Y=Y_0+(Aj/2)j^2X+j^3y$. This is the claimed twist and equation. Crucially $A^3/27-B=(1-t)^3$ is a **unit cube**. Scaling by $1-t$ shows that both sign descents above are on targets
$$
                  y^2+a_1xy+a_3 y=x^3,
                   \qquad 3\mid a_1,\quad a_3=\pm1,
$$
with rational dual point $(0,0)$.

Let $F_c=\mathbb Q_3(\sqrt[3]4)$, which is the cubic field of either noncube unit class. The function $y$ on either target gives the sign boundary for the isogeny in question, up to inversion: its divisor is three times the rational dual generator minus three times the origin, with leading term a cube at infinity. The tangent rule is the same divisor calculation as for the ratios in reverseconic. At the flex its leading coefficient is $1/a_3$, a cube. For every point over $F_c$, the unit part of this boundary is congruent to $\pm1$ modulo the square of the maximal ideal. To see it, write $\varpi=\sqrt[3]4-1$, so
$$
               \varpi^3=3(1-\varpi-\varpi^2).
$$
Change the sign of $y$ if necessary to take $a_3=1$. For positive valuation of $y$, $x$ is integral and divisible by $\varpi$, and $v(y)=3v(x)$; the unit factor $1+y+a_1x$ is $1$ modulo $\varpi^3$. For negative valuation the pole orders give $2v(y)=3v(x)$ and $1+(a_1x+1)/y$ is $1$ modulo $\varpi^3$. Thus the assertion holds in either case using that a unit cube is $\pm1$ modulo $\varpi^3$. For unit $y$ reducing to $-1$, $x$ is divisible by $\varpi$ and the equation gives $y+1=0\bmod\varpi^3$. For $y=1+z$ reducing to $1$, $x$ reduces to $-1$, hence $z^2=0\bmod\varpi^3$ and $v(z)\ge2$. This proves the claim. But $[3]$ on this field has unit representative $(1-\varpi-\varpi^2)^{-1}$ with nonzero first digit. It therefore belongs to neither local sign boundary.

Now use the unquotiented triple $A_c=\operatorname{Res}^1_{F_c/F}J'$ and its twist. Its first projection in each sign is the corresponding pure first branch condition, by C08. The untwisted Kummer space in coordinates $\widetilde Q,R_0$ contains $(0,c)$, and the twisted one contains $(c,0)$, using the triples $(iR_0)$ or $(i\widetilde Q)$ with the appropriate sign. Each space is self-annihilating of dimension two for the symmetric cross pairing of C08. In the first space $(0,[3])$ is impossible: restriction to $F_c$ followed by projection to the distinguished entry would trivialize the cocycle $[3]R_0$ in $H^1(F_c,J')$, contradicting the first descent. Similarly $([3],0)$ is impossible in the twisted space by the second descent. Thus the intersection with the second axis in the untwisted space is exactly the line $c$, and the ordinary first projection has dimension one and annihilates $c$. The intersection with the first axis in the twisted space is exactly the line $c$; its first projection differs from this intersection by an even dimension, by the alternating graph calculation of C08. Hence that projection is the same line. This proves the assertion. The split calculation follows by restriction and transfer for the quadratic extension.

## Global consequence for the zero fixed phase

Suppose now $u=0$, $h=0$, $w\ne0$ over $\mathbb Q$ with $v_3(27U)=5$, and at least one denominator prime $q\ne3$ of $d$. Then the conclusion of C06 C holds with **no** assumption on the splitting degree in (8), under exactly its working hypotheses.

Indeed take extra split copies of $\mathbb Q_3(\zeta)$ with C07 §4.2's $m=6,12$ profiles. Work at first with the rational profiles and any local $w_3$. As there, $c$ is a noncube unit, $T=M=[3]$, $\gamma$ is unramified and
$$
                    \gamma(c)=0,\qquad w(c)+\gamma(U)=0 .
$$
The last identity only uses $v_3(U)=2$ since $\gamma$ is unramified. The omitted $M_0$ has valuation zero modulo three so its ordinary condition always contains the unramified line, including when it is a cube. The sign companion condition is full. On the branch the sign columns $(c,0),(U,c)$ are independent and span its sign condition: the preceding projection identities and local cross duality bound the dimension by two. Their first projection is full, so the local lower compatibility is automatic. The upper conditions are precisely the displayed two equations by duality. Restricting to the split quadratic field preserves everything. Use these additional profiles in triples, or in paired orientations repeated in triples, to contribute zero to all cubic sums. All are split so the nonsplit Euler schedules and quadratic conditions are unchanged.

The local pure first dimension on each split factor is now exactly $1+[F(\zeta):\mathbb Q_3]/2=2$, giving **zero** net scalar index cost there. Fill the growing part of the degree with these copies and retain the large split denominator blocks of C06 C. Bounded remainders can be filled as in reverseconstant:denominator. Each denominator copy still saves one, so the first-axis index tends to minus infinity. The extra copies at three do not disturb the protected exclusions: the original nonzero $\gamma$ component pressure persists at the denominator, rank and pairing arguments are as in C, and the constant $w$ plane can only shrink. The old contributions used in the orientation cancellations are unchanged modulo three on adding triples. If necessary use the finite set of possible local choices at the new places to form $R$ after their inclusion, before the private probes. This gives the claim.

The local statement does not by itself give strict negative index at three. Integral $d$ of this valuation require a separate argument.

## Variant with independent $u,U$

The same removal of the bound in reverseconstant:denominator at $s_3=5$ works also for global $u,U$ independent when **either** $v_3(u)\not\equiv2\bmod3$ **or** $w_3$ is unramified. Retain that corollary's full hypotheses, except for its numerical bound, and keep one denominator prime away from three. Use its original proof with the growing block above three replaced by split copies of the local calculation here.

For $v_3(u)=0\bmod3$ the preceding data still give $T=M-u$ of valuation one modulo three, with full sign condition. For $v_3(u)=1\bmod3$ take $m=3r$ for a rational unit $r$. As in C07 §4.2, $c=[1+6r]$ and $\gamma$ is the same unramified class for all $r$ in one nonzero residue class modulo three. The displayed branch equations therefore persist. In that residue class $[r]$ takes all three unit values, so $T=c+[3r]-u$ can be made a nonzero unit. Its sign line contains $c$ and $M_0$ remains a unit admitting the unramified $\gamma$.

For $v_3(u)=2\bmod3$ and $w_3$ unramified use the $m=5$ or $107$ alternatives of C07 §5.1, respectively for zero or nonzero $w_3$. They give $c$ a noncube unit, $\gamma=0$ and $M$ a unit. Thus $T$ has valuation one modulo three and the projected branch sign condition is full as before. All these choices admit the split restrictions and repetitions in triples above. If the new local profiles change the pressure choices in reverseweak, use the complete profiles at the time of selecting the protected tests. The denominator argument always retains the fixed probe places and the arbitrarily negative first-axis index. The remaining case $v_3(u)=2\bmod3$ with ramified $w_3$ does not follow from these profiles.
