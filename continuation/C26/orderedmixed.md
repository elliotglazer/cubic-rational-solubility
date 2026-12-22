# Secondary pairing on the ordered mixed and ternary factors

This is conditional on the ordered six-linear-form construction of C10/ordered.md and the global conditions below. It supplies a secondary test using **two prescribed additive first classes**, with no symbol between two moving primes. Its conclusion concerns the mixed and ternary factors. The position of the original line mark among higher classes is a separate question.

## 1. Hypotheses and orientations

Use the notation of C10/ordered.md, writing $J_*$ for its last angular class and $J$ for the original fivefold. The ground field $k$ contains $D$ but not $\zeta$, and the cyclotomic sign is $\chi$. We take the denominator branch with numerator minus one and all completions over three equal to $F=\mathbf Q_3(\zeta)$, with normalized scalar class $18$. Use the identifications of notes/h3-mixed-terminal.md, notes/h3-branch-neighbor.md and C10/denomeighteen.md, with the usual finite three-primary Tate–Shafarevich hypothesis and signed Cassels–Tate duality. We use the analytic hypotheses only through the stated first systems and local data on **one** scalar.

The distinguished elliptic first systems have dimensions $(2,0)$ on $(\chi,1)$, the basis being $m_1,\psi$. We require them to be entirely Kummer. Use $E_m$ for the auxiliary elliptic curve of C10/ordered.md §1 with first digit $m=t+\alpha$. Assume its systems on $(\chi,1)$ are
$$
                       \langle m,H,J_*\rangle,\quad\langle d\rangle.
$$
All are Kummer by the rank argument there. The mixed surface $W$ in the normalization of paper/cmaxesell.tex has first coordinates $e_1,e_2$, with digits $m,m_1$. On $S=E_1\times W$, call the signs $(\chi,1,\chi)$ the marked side $A$ and the other signs $B$. Assume the signed first systems on $W$ are
$$
 A_W=e_2\langle m_1,\psi\rangle+e_1\langle d\rangle,
 \qquad B_W=e_1\langle m,H,J_*\rangle.                       \tag{1}
$$
Here $e_1 m, e_2m_1$ are actual first torsion Kummers and $e_1H$ is an actual Kummer by the mixed section. In particular the free rank is at least two by the even signed parity and the independent point. Fresh scalar inertia makes the total torsion contribution two.

On $C'$ use the coordinates $Z,E,Y$ of C19/ternary.md. The three marked first coefficients all have sign $\chi$. Use the two maps $g':S\to C'$, $f':C'\to S$ from §1 of that note:
$$
 g'(a,b,c)=(a-c,\lambda b,-\lambda^2 c),\qquad
 f'(z,e,y)=(\lambda^2z-y,\lambda e,-y).
$$
Both composites are $\lambda^2$; the two maps are adjoint up to sign. In fact the form of $C'$ restricted to the included lattice of $S$ is three times the product form by the norm of $Z$ and the normalization of $W$ in paper/cmaxesell.tex. We allow units in these comparisons.

At each negative-scalar active place write $\psi=\varepsilon\alpha$, $\varepsilon=\pm1$, and normalize tame inertia $c$ and Frobenius $F_v$ by $\alpha(c)=1,\alpha(F_v)=0$. Write $u_v$ for the unramified generator taking value one on $F_v$, and $D_v=\operatorname{inv}_v(u_v\cup\alpha)\ne0$ in a compatible frame. Here $m=0,m_1=\alpha$. For $x=J_*,d$ suppose $\rho_x$ is a global class of the same sign as $x$, ordinary for $E_1$ except that at the negative-scalar places
$$
                      \rho_x(F_v)=\varepsilon x(F_v).           \tag{2}
$$
In particular $D_x=E x+Z\rho_x$ is a first Selmer class on $C'$. This is the ternary condition of C26/denomsecondary.md §6 for $\varepsilon=1$, conjugated by the change of ordering for $\varepsilon=-1$. Away from the negative-scalar places use the product at $Y=0$. Existence of $\rho_{J_*}$ follows also by Poitou–Tate from vanishing of the additive first system on $E_1$. The class $\rho_d$ will be prescribed together with $d$.

Require the following local data.
* The two classes $J_*,d$ vanish at every completion over three. All the old active places have scalar $0$ or $-\alpha$, and $d$ vanishes at the former. At the latter we use the split-pole Frobenius and integral inertia splitting of C10/stopping.md.
* At every fresh scalar-ramified place the line action splits over the unramified extension of degree at most two, and the first scalar graph applies on all the indicated blocks after splitting. At least one of $d,J_*$ vanishes locally at every such place. For instance take selected references at $F_0$, and require $d$ to be locally zero at the six outputs. At $F_0$ the remaining ratios are fixed constants split by the line field, and the zero-total-coefficient class $J_*$ has no $F_0$ term.
* Everywhere else use good unramified conditions through the required three layers, possibly after an extension of degree prime to three. Equivalently for the argument below one may use that comparison at these places.

## 2. Two length-two lifts

Over $k(\zeta)$ write the matrix of $W$ in the indicated $e_1,e_2$ basis. Its diagonal entries agree with the actions of $E_m,E_1$ modulo $\lambda^3$, and the two off-diagonal entries equal $\lambda^2\psi\bmod\lambda^3$ in the conventions of notes/h3-branch-neighbor.md. For the diagonal assertion the first digits agree. The unitary multiplier fixes the second digit of a diagonal entry from its first one, since the off-diagonal terms have order at least two. Explicitly the norm of $1+\lambda a+\lambda^2b$ is $1+\lambda^2(2b-a^2)$ through this precision. For the off-diagonal assertion use the first matrix on $Z,E,Y$ in the cited note. A term $\lambda^2 a$ from $e_1$ to $e_2$ gives $-a$ in the first $E$-to-$Z$ digit, and $\lambda^2 b$ from $e_2$ to $e_1$ gives $-b$ in the first $Y$-to-$E$ digit. Both digits are $-\psi$. All comparisons can be made over the sign field and descended by taking the desired signed components, since the extension degree is two. In the fixed basis there is no first off-diagonal term on reversing the cyclotomic sign either. Indeed $E=e_1/\lambda$ and $Y=(Z+e_2)/3$ are separately of their indicated first signs, forcing any such mixing to vanish on reduction in the ternary coordinates. On the individual axes choose sign-compatible generators, changing diagonal units if needed.

Take an actual full Kummer continuation on the auxiliary elliptic curve with first label $x$, denoting it by $X$. Then
$$
                     L_x=e_1 X-\lambda e_2\rho_x
                                   \pmod {\lambda^2}             \tag{3}
$$
is a length-two Selmer lift on $W$. It is globally a cocycle by the diagonal agreement. The choice of a diagonal lift of the basis compatible with the sign conventions only changes a second coefficient by a multiple of the first. Alternatively take the signed component of (3) constructed over the sign field. The local proof is as follows.

At a negative-scalar active place the integral good inertia line lifting $e_1$ has a generator
$$
                            e_1-\lambda\varepsilon e_2
                                           \pmod{\lambda^2}.
$$
Indeed normalize its first coordinate to one; the coefficient follows from the off-diagonal formula at $c$ and $m_1(c)=1$. The elliptic curve there is good and $X$ is unramified. Its unramified coefficients on this invariant line realize exactly the two unramified readings of (3) by (2). The remaining $e_2$ coefficient is ramified-line, realized by adding $\lambda$ times a local first Kummer on $e_2$.

At a zero-scalar place both digits are nonzero ramified multiples of $\alpha$. The first reading of $x$ is ramified-line. Start with a first-kernel torsion Kummer on $e_1$ giving that reading. Its second $e_1$ comparison with $X$ is in the ordinary first condition by diagonal agreement through order two. Its second $e_2$ reading is a multiple of $\psi$, hence in the ramified line, as is $\rho_x$. The bottom adjustment on the two axes is therefore allowed. The same argument applies at the scalar graphs since $\psi=0$ after the stipulated splitting. At three the first reading is zero, and the assertion follows from the product first condition with planes $B,A$ of C10/denomeighteen.md. At all other places use the unramified lifts.

On applying $g'$ the reduction of (3) vanishes, and its second layer is exactly $D_x$. In particular on Weil–Châtelet images
$$
                              g'[L_x]=[D_x].                    \tag{4}
$$

## 3. Computing the mixed secondary pairing

The secondary obstruction against $e_1d$ from (3) for $x=J_*$, up to a common nonzero normalization, is
$$
 \operatorname{CT}_{2,W}(e_1J_*,e_1d)
       =\pm\sum_{t_v=-\alpha} D_v\varepsilon_v\rho_{J_*}(c)d(F_v)
       =\pm\sum_{t_v=-\alpha} D_v\varepsilon_v J_*(F_v)\rho_d(c).
                                                                    \tag{5}
$$
The second equality is global reciprocity of $\rho_{J_*}\cup\rho_d$, since these are everywhere else in the ordinary distinguished dual conditions.

For the first equality lift (3) globally to a three-layer cochain, keeping its entire first-axis coordinate equal to the actual auxiliary Kummer $X$. The first-axis divided differential is zero, by the diagonal agreement through second order and the absence of a first $e_2$ reading. Thus the global primitive for this test may be taken zero. At a negative active place use the good invariant line as in §2, again keeping first-axis inertia zero. To match the ramified second $e_2$ reading, add $-\lambda\rho_{J_*}(c)$ times the torsion Kummer $(g-1)e_2/\lambda$ in coefficient notation. At $c$ this adds exactly $-\varepsilon\rho_{J_*}(c)$ to the third $e_1$ reading by the off-diagonal formula. This is the only difference seen by the unramified test $d$. At the zero-scalar poles and at three the test vanishes. At a selected graph where $d$ need not vanish the first $J_*$ vanishes, so (3) is bottom. Use the local continuation obtained by multiplying a lift of that bottom class by $\lambda$. Its required $e_1$ comparison now uses only the second diagonal digit of the torsion computation, agreeing with the auxiliary curve, and the off-diagonal digit vanishes by $\psi=0$. In particular no third diagonal congruence is required at a moving prime. The unramified places contribute zero. These comparisons use matched literal first and second representatives as in C26/secondlocal.md; a change of a last digit by a local first Kummer is orthogonal to the test.

The primary radicals in (1) are the entire systems. On $B_W$ this follows from the two actual Kummers and alternation. On $A_W$ the two-layer lift of $d$ and the torsion line suffice. Thus (5) is a well-defined secondary pairing on the two first radicals.

## 4. A six-edge prescription

Use one distinguished negative active place for each ordered pair $(i,j)$ of distinct indices modulo three. Require $j=i-\varepsilon$ and take the collision of C10/ordered.md §2 with $H(F_v)=1$. Then $J_*(F_v)=i+j$. Set
$$
       d(c)=0,\quad D_v d(F_v)=1,\quad D_v\rho_d(F_v)=\varepsilon,
                     \quad D_v\rho_d(c)=r_{ij}.
$$
Take $d=\rho_d=0$ at every other original place. Choose a matrix $r$ off the diagonal whose row sums are a fixed $R\ne0$, and whose column sums are $-R$. This is possible since the total of either set is zero. Explicitly set
$$
             r_{i,i-1}=-iR,\qquad r_{i,i+1}=(1+i)R .
$$
Now the final sum of (5) equals
$$
    \sum_{i\ne j}(i^2-j^2) r_{ij}
       = 2R\sum_i i^2=R\ne0.                                  \tag{6}
$$

Here are the linear compatibility checks. The two prescribed additive readings pair trivially with $\alpha,\psi$ in total, since both signs occur three times. At every one of the six linear forms the total pairing with $d$ is the same, taking $d$ in the first argument: it is $-2$ by the two adjacent edges. The corresponding invariant with $\rho_d$ is $-R$ for each form. Indeed at $F_i=-\alpha+u_v$ the edge contribution is $-\varepsilon-r_{ij}$, while at $G_j=-\alpha-u_v$ it is $-\varepsilon+r_{ij}$. Hence every sum-zero angular class pairs trivially with each of these two additive prescriptions. Varying a common local scale of $\xi$ changes the remaining common invariant, without changing the scalar, $H$ or $J_*$. In applying a first-system construction the two needed changes must be available independently. For example independent additive selected inertias outside the old support allow this by changing the corresponding two local unit scales independently. The restrictions of $d,\rho_d$ as functionals on each of the three pure old spaces are independent, since the two signs give pairs $(1,\pm1)$ on their ramified lines. On the auxiliary plane $d$ annihilates the local unramified line and $\rho_d$ is nonzero on at least one such line by $R\ne0$. These are compatibility checks, not a proof of the full simultaneous matrix construction.

## 5. Rank and return on the ternary neighbor

The nonzero entry (6) forces the two first Kummer dimensions on $W$ to be two apiece. Indeed each is at most two by the nonzero secondary pairing, while the total is at least four by the point, parity and torsion inputs. The free rank is therefore two and both three-primary groups have first dimension one. Their primary pairings are zero and their secondary pairing is perfect. Consequently both groups are killed by $\lambda^2$: a nonzero $\lambda^2$ image would meet a first kernel after further iterations, giving a nontrivial secondary radical there.

Assume now also the ternary first dimensions $(7,1)$, with marked basis
$$
 Zm_1,\ Z\psi,\ Em,\ D_H,\ D_{J_*},\
           Ym_1-E\psi-Z\alpha,\ Y\psi-E\alpha,
$$
in compatible signs, and opposite basis $D_d$. Here $D_H=EH+Z\rho_H$ is taken from a mixed Kummer lift of the actual $H$ and the analogous map (4); it is an actual Kummer. This follows directly by applying $g'$ to a length-two Kummer of $e_1H$, whose first image is zero; the second layer is then a Kummer by bottom exactness. The first two basis vectors are Kummer by the distinguished inclusion. The third and sixth vectors are Kummer by torsion, up to a change by $Z\psi$, using the first digit of notes/h3-branch-neighbor.md. Require the single primary vanishing
$$
             \operatorname{CT}_{1,C'}(Y\psi-E\alpha,D_{J_*})=0.    \tag{7}
$$
It follows in particular if the original mark annihilates the lower test obtained from $D_{J_*}$ via the first neighbor adjoint. Under (7) both first systems of $C'$ are primary radicals by alternation.

Take a length-two Selmer lift $D_{J_*}^{[2]}$ on $C'$. Its image by $f'$ has zero first reduction, and after bottom division has mixed $e_1$ reading $J_*$. Its two other readings are zero since the same additive coefficient occurs on the distinguished and mixed $e_2$ axes, and the opposite distinguished first system vanishes. Thus (4) and adjunction give
$$
 \operatorname{CT}_{2,C'}(D_{J_*},D_d)
       =\pm\operatorname{CT}_{W}(e_1J_*,[L_d])\ne0.              \tag{8}
$$
Again the total free rank three plus three first torsion dimensions forces all the remaining six first dimensions to be Kummer. Both groups on $C'$ are killed by $\lambda^2$ with first dimension one each, and $Y\psi-E\alpha$ is a Kummer **if** its secondary pairing against $D_d$ vanishes. Equation (7) alone does not determine that last pairing. By (4) it can instead be read by the first projection of a length-two lift of $Y\psi-E\alpha$ to $S$, paired with $[L_d]$. This is a separate test on the projected mark.

## 6. One coefficient of an actual mixed point

In the situation of §§4–5 the residual test is especially simple. Write $A_0=Y\psi-E\alpha$. By (4) and adjunction again,
$$
        \operatorname{CT}_{1,C'}(A_0,D_{J_*})
             =\pm\operatorname{CT}_{W}(e_2\psi,[L_{J_*}]).
$$
Here the distinguished component of $f'A_0$ is already Kummer. The right side is a mixed secondary entry. It vanishes if and only if $e_2\psi$ is Kummer, since $[L_{J_*}]$ detects the entire first non-Kummer line on that sign by (5).

Under (7) take any actual length-two Kummer on $W$ lifting $e_2\psi$, and call its second $e_1$ coefficient $b$. That coefficient is a global class of sign $\chi$ as its first $e_1$ coefficient vanishes and the two axes split through this length. Its ambiguity is exactly $\langle m,H\rangle$ by the first Kummer dimension on the opposite sign, including the torsion ambiguity of representatives. Then
$$
                  b-\alpha\in\langle m,H,J_*\rangle,\qquad
                  A_0\text{ is Kummer}\iff
                  b-\alpha\in\langle m,H\rangle .                \tag{9}
$$
Indeed take a two-layer Selmer lift of $A_0$, available by §5. Its image by $f'$ has first coordinates $(-\psi,0,-\psi)$ and second $e_1$ coordinate $-\alpha$. Adding actual length-two Kummers on the distinguished curve and on $W$ to cancel the first layer gives the bottom class of a first Selmer element on the opposite sign of $S$. This is precisely $e_1(b-\alpha)$ modulo first torsion by (1) and vanishing of the additive distinguished system. This proves the inclusion. By (4) the secondary pairing of $A_0$ against $D_d$ is consequently the $J_*$ coefficient of this difference times the nonzero entry (8), proving (9).

In particular two negative active places with distinct $i+j$ already suffice to read the remaining coefficient from such an actual point. In the normalized frames of §4, $b(F_v)=b_H+(i+j)b_J$ there, as $\alpha(F_v)=m(F_v)=0$. No such point with the prescribed second coordinate has been constructed here. Varying a representative or adding a multiple of an actual mixed point to the lift does not vary $b_J$. The calculations in §§2–6 are unchanged by using additional completions over three with different angular data, provided $J_*=d=0$, the same planes, first bases and ternary hypotheses hold.
