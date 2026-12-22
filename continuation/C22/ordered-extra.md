# The extra ordered norm test in the positive profile

Use the marked systems, cup and frame conventions of C09/wild.tex and the ordered scalar construction of C09/c09norm.tex. This note extends the **two-layer matching** of the latter when
$$
          s=\theta,\qquad U_z\subseteq\langle\tau-d\rangle .
$$
The extra obstruction is one old secondary pairing. Under the positive reference prescriptions below it can be killed before the first interpolation, without adjoining a secondary primitive to the ordered Frobenius field. The note does not assert the required scalar dimensions, primary ranks or terminal finite-group argument.

## 1. A comparison for two scalar systems

Everything in the calculations is on the positive group with the actions of C09 §2. Global cochains and local cochains are understood with the indicated signs, or via the normalized signed representatives on the positive group. Write
$$
 \tau'=\tau+\psi,\quad D_2=(d,u),\quad D'_2=(d,u'),\quad
 v=u'-u,\quad P=\psi d-v,\quad C=(\psi,P).
$$
These are the two elliptic projections on $B$. Their coefficients have odd, additive signs. Thus $C$ is a cocycle on $A$ with positive action
$g(a,b)=(a,b+d_ga)$. Its dual into $\mu_3$ has action
$g(a,b)=(a-d_g b,b)$ and additive, odd signs. On the dual put
$$
 B_\tau=(u-\tau d,\tau),\qquad B=B_\tau-(d^2,d),\qquad
 B'=(u'-\tau'd-d^2,\tau'-d)=B+JC,\quad J C=(-P,\psi).
$$
They are cocycles since $\partial u=-\tau\cup d$, and similarly for the primed data.

Take global absolute third letters $r,r'$ on the two elliptics, with the indicated literal $D_2,D_2'$. Existence follows from the scalar degree-two injection for the odd coefficient, as the projections are Selmer. If necessary take the supports into the calculation, or use the old strict injection for the prescribed sets. Actual global Kummers can of course be used on either side. Use the same digit lifts in both frames. The third-letter difference $R=r'-r$ satisfies
$$
 \partial v=-\psi\cup d,\qquad
 \partial R=-\tau'\cup v-\psi\cup u-(\psi\tau+\psi^2/2)\cup d .
$$
Indeed the change of the second action digit is $\psi\tau+\psi^2/2$ by the cubic scalar, and the carry from the top digit $d$ is identical on both sides.

Set
$$
             W=v\psi+2v\tau-2R,\qquad
             B_*=B-2B_\tau=-B_\tau-(d^2,d).
$$
Then
$$
                      C\cup B'=\partial W+C\cup B_* .             \tag{1}
$$
In fact
$$
 \begin{split}
 C\cup B_\tau&=\psi\cup(u-\tau d)-v\cup\tau\\
 &=\partial(v\tau)+\tau\cup v+\psi\cup u+(\psi\tau)\cup d,\\
 C\cup JC&=-\psi\cup(\psi d)+\psi\cup v-v\cup\psi\\
 &=\partial(v\psi)+2\psi\cup v+\psi^2\cup d .
 \end{split}
$$
This uses the actual dual transport in the cup product.

Choose a global $Z=(Z_1,Z_2)$ in $A^*$ with
$$
                         \partial Z=\theta\cup B_* .             \tag{2}
$$
For the present assertion suppose $s=\theta$ and the old projection $D_2$ is locally Kummer. At $d\ne0$ the invariants in $A$ are confined to the second coordinate, so the obstruction is zero by $[\theta\cup\tau]=[\theta\cup d]=0$. At $d=0$ with nonsplit sign use the same reasoning. At a split $d=0$ the first coordinate additionally requires $[\theta\cup u]=0$. Both entries are local elliptic first Kummers there by shortening and $s=\theta$. The old degree-two injection for $A^*$ in C09 §9 applies. We use that injection also on the reference parameter $\tau=d$, where $\theta$ is an actual elliptic point and $D_2$ is torsion. No particular global choice of $Z_2$ is required.

By (1) a primitive of $(-\theta\cup C)\cup B'$ is
$$
                     J_0=\theta\cup W+(\theta C)\cup B_*-C\cup Z. \tag{3}
$$
Indeed $\partial(\theta C)=-\theta\cup C-C\cup\theta$. For local $C=\partial c$, $c=(a,b)$, and $Q=\theta\cup c$ completing the tensor coboundary, the tested value $Q\cup B'-J_0$ is congruent modulo a coboundary to
$$
              \theta\cup\big(\langle c,2B_\tau+JC\rangle-W\big).
$$
This follows from $\partial(c\cup Z)$ for the $B_*$ part. In the old positive local frame $\psi=0,\ P=ad,\ v=-ad$, the expression in parentheses is
$$
                   2(au+b\tau+R)-a^2d .                          \tag{4}
$$
The frame with linear coefficient $-a$ has quadratic coefficient $a^2/2$. This follows either by expanding the cubic unit or using its norm one and its first digit.

## 2. The extra dual class in the ordered norm

Take a genuine old $X_2$ in the Selmer group with $s=\theta$ and $U_z\subseteq\langle\tau-d\rangle$. Use the ordered construction with $\tau(\delta)=1$ and odd $\delta$ on $N$, **dropping** the demand $U_z(\delta)=0$. No scalar graph argument there uses that demand. By odd continuation, the new last coordinate of a possible dual test is a multiple of $\tau'-d$. For this coordinate use the cocycle $B'$ of §1. It satisfies the extra dual conditions if the last coordinate occurs. At split old $d=0$ the first coordinate $u'$ annihilates the shift $\theta y$, by local shortening and $s=\theta$. At the three new places $P=d=u=0$, so $B'=(0,\tau')$. Subtracting a multiple of it leaves precisely the old additive tests treated in C09/c09norm.tex.

Include (2) in the old Frobenius data. On the positive subgroup killing $d$, the restriction of $u$ is a character and the right side of (2) consists of bilinear products of characters, so the exponent-three verification is unchanged. On $N$ the first coordinate of $Z$ is an additive character. It vanishes at the odd $\delta$ and at both old splittings. There is no need to adjoin $r$ to this field.

In this application $D'_3$ is the actual ordered point, and $D_{3,w}$ is the local continuation used in the plane approximation. By C09/c09norm.tex, last subsection,
$$
                   r'=r_w-au+a^2d/2+t_w\tau
$$
on the old positive local groups. Thus (4) paired with $\theta$ gives $2\theta\cup(r_w-r)$ in local cohomology. The remaining $\tau$ pairs trivially. At the three new sites $\theta=0,\ C=(\psi,0)$, and the local second entry of $Q$ can be taken zero because the old $\xi_z$ is additive on $N$ and the Frobenii are odd or trivial. Consequently (3) and the local cup give zero there. All other terms are unramified. So it suffices to arrange on the old scalar
$$
                        \sum_w\operatorname{inv}_w
                            \big(\theta\cup(r_w-r)\big)=0.         \tag{5}
$$
This is the secondary elliptic obstruction. The expression is independent of the local continuations by Kummer orthogonality, and of the global absolute continuation by reciprocity. It need not follow solely from primary ranks.

## 3. Hypotheses for arranging (5)

Now use §1 **from the positive reference** $\tau=d$ **to the pre-norm scalar** $\tau'$. Thus primes in this section denote the eventual old scalar of §2. Use the reference $X^0_2$ of C09/c09first.tex with $\delta=1$. For the subtraction $w_1r_0$ take zero lower cochain. The elliptic projection is the true torsion $D_2=(d,u)$, $u=\mu-d^2$, where the positive cyclotomic multiplier is $1+2\lambda^2\mu\bmod\lambda^3$. Use its global torsion continuation for $r$. For $r'$ an absolute continuation suffices.

At the original places require the positive reference local replacements of C09/c09first.tex, with their general parameter choices
$$
       c_B+\alpha=d-L,\qquad c_1+c_2+\beta_0=-r_0 .
$$
Write $u_1,u_2,u_e$ for the local lower entries of $c_1,c_2,\beta_0$, the last coming from the pair $(\alpha,\beta_0)$ on $F$. In the notation there put
$$
       V_y=c_2-\beta_0,\qquad V_z=u_1+u_2+u_e .
$$
These are the lower displacement coefficients on $y,z$. For the second formula use $\lambda e_2=z+\lambda y,\ \lambda e=z-\lambda y\bmod\lambda^2$ on $J$ and $\lambda t=B+\lambda^2 b^*$. In particular
$$
                    \partial V_z=d\cup(r_0+V_y).
$$
We allow full affine coboundaries on the restricted module with fixed $s$ and, independently, the $b$ displacement of the reference. Further scalar changes at old sites must preserve this local prescription modulo these coboundaries. The changes of C22/three-prime.tex do so.

Away from the original places allow additional ramification only at good split places killing $d,\theta$, unramified in the reference data and (2). Require local Kummer conditions there on the new scalar, with $s=\theta$ and the literal upper $\eta$. These hypotheses include the auxiliary places for restricted first interpolation, the three-prime moves and good split scalar graph markers. If other local changes are used their costs must be calculated separately.

The restricted affine module maps to the tensor by dropping the independent $b$ direction, using the $b^*$ coefficient on $b+b^*$, and taking $z'=-z$. The global affine solution therefore gives $U=(C,Q)$, with
$$
           \partial C=0,\qquad
           \partial Q=-\theta\cup C+(0,d\cup r_0).
$$
Here the second term is the error from subtracting $w_1r_0$. The coordinate $P$ is exactly that of §1 by the projection. The extra primitive for the error after testing against $B'$ is
$$
                  J_1=-(d r_0)\cup\psi-r_0\cup P,
           \qquad \partial J_1=d\cup r_0\cup\psi .
$$
We used $\tau'-d=\psi$. In particular
$$
                   \mathcal I=Q\cup B'-J_0-J_1                   \tag{6}
$$
is a globally closed scalar two-cochain.

## 4. A dual cocycle accounting for all auxiliary places

Write $x=\xi_y^0,\ j=\xi_z^0$ for the reference lower entries. On the positive group let
$w=-\lambda\theta+\lambda^2 m\bmod\lambda^3$ be the $e$ coefficient in the translate of $b^*$ on $C$. Then
$$
 \begin{split}
    x&=-m,\qquad \partial x=d\cup\theta-\theta\cup d,\\
    \partial j&=-d\cup r_0+d\cup x+\theta\cup(\mu-d^2)
                                  +x\cup d+d\cup(d\theta).        \tag{7}
 \end{split}
$$
Here is a check with the actual marking. The two reference ingredients on $e,e_1$ with uppers $-\theta,\theta$ give $\theta(e_1-e)$. This equals $\theta y+\lambda\theta(h+z)\bmod\lambda^2$. Their lower terms have the form $\lambda(m e+A e_1)$, so the sole lower $y$ entry is $-m$. On $J$ through the second layer one has
$$
 \begin{split}
 g b^*&= b^*-\theta_g z+\lambda(d_g b^*+L_g b+\theta_g y+m_g z),\\
 g y&=y-d_g z+\lambda(d_g y-\theta_g b-d_g^2 z),\\
 g z&=z+\lambda d_g z,\qquad g b=b+\lambda d_g b.
 \end{split}
$$
The $z$ term in the second line comes from the second diagonal digits on $e,e_2$, namely $\mu-d^2,\mu$, using unitarity and $\tau=d$. Since $s=\theta$, transport of the lower $h$ letter contributes $d^2/2\cup\theta$ to $\partial j$, canceling $d^2\cup\theta$ from $gy$. The reference error in the $z$ basis is $-d\cup r_0$. These give (7).

Use the tensor dual, in order dual to $r,b+b^*,y,z'$. Define
$$
 \begin{split}
          \mathcal D&=(a,c,d^2,d),\\
          a&=j+Z_1+d(x+d\theta),\qquad c=Z_2-r_0 .
 \end{split}                                                     \tag{8}
$$
This is a cocycle. Indeed $B_*=(-\mu+d^2,d)$, and (2) reads
$$
     \partial Z_2=\theta\cup d,\qquad
     \partial Z_1=\theta\cup(-\mu+d^2)-(d\theta)\cup d+d\cup Z_2.
$$
Consequently
$$
 \begin{split}
 \partial(j+Z_1)&=d\cup(x+d\theta+c)+(x-d\theta)\cup d,\\
 \partial\big(d(x+d\theta)\big)&=-d\cup(x+d\theta)-x\cup d+\theta\cup d^2.
 \end{split}
$$
Thus $\partial a=d\cup c+\theta\cup d^2-(d\theta)\cup d$, precisely the tensor dual transport. Note that $Z_2$ in (8) is whatever (2) supplies. Fixing its primitive in advance could give an additional degree-two obstruction.

A primitive of the contraction of the error with $\mathcal D$ is
$$
              V=(\mu-d^2)\cup r_0+d\cup(d r_0),\qquad
              \partial V=d\cup r_0\cup d.
$$
It follows that
$$
                        \mathcal I-U\cup\mathcal D+V              \tag{9}
$$
is globally closed.

At any additional ramified site as in §3, $d=\theta=0$ and the action on $J$ through the second layer, on vectors with zero $h$ entry, is the scalar digit $\psi$ plus the map $b^*\mapsto Lb+m z$. The first Kummer graph for the shortened $\xi'$ therefore supplies constants $p,p_y,p_z$ with
$$
       u'=-p\psi,\qquad
       \xi'_y=-p_y\psi,\qquad \xi'_z=-p_z\psi-pm .
$$
This uses $\xi'_h=s=0$. We have $P=\mu-u'$,
$Q=(x+p_y\psi,-j-p_z\psi-pm)$, $B'=(u',\psi)$.
The local invariant of (6) is that of
$$
 x\cup u'-(j+pm)\cup\psi
       +\psi\cup Z_1+(\mu-u')\cup Z_2+r_0\cup(\mu-u').
$$
All old entries are unramified. By $x=-m$, graded commutation and the vanishing of $\psi\cup\psi$ in cohomology, this equals the invariant of
$$
                 \psi\cup(j+Z_1)+(\mu-u')\cup(Z_2-r_0)
                    = U\cup\mathcal D .
$$
Also $V=0$ there. Thus (9) costs zero at every such place, including any added later by a movement. No independence or control of a secondary Frobenius reading has been assumed.

## 5. Evaluation at the original places

On positive local groups write $C=\partial(a_0,b_0)$, so $P=a_0d$, and
$$
            Q=\theta\cup(a_0,b_0)+(-V_y,V_z)
$$
up to a local coboundary. For $D'_3$ take the local continuation of the reference torsion in this frame, with third letter
$r'_w=r-a_0u+a_0^2d/2$.
By (4), the frame part of (6) contributes $2\theta\cup(r'-r'_w)$ up to a cup with $\tau=d$ annihilated by $\theta$.
The other part is $-V_y\cup\mu$. Indeed $B'=(\mu-a_0d,0)$, and the extra term $a_0(V_y+r_0)\cup d$ from this and $-J_1$ vanishes by $\partial V_z=d\cup(r_0+V_y)$.

In $U\cup\mathcal D$ the full local affine coboundary contributes only a coboundary. Thus (9) after removing the just calculated secondary term is locally
$$
             V+V_y\cup(d^2-\mu)-(dV_y)\cup d-V_z\cup d.             \tag{10}
$$
We give a simplification to avoid any implicit cochain commutations. Subtract the differential of $d V_z$ and use
$\partial V_z=d\cup(r_0+V_y)$, then the differential of $V_y d^2$. This yields, modulo coboundaries,
$$
       V-d^2\cup r_0-d\cup(d r_0)
                  +d\cup V_z+(\mu+d^2)\cup V_y .
$$
For the local Kummers on $E_1,F$ use the torsion cups of $1,e$, respectively. The torsion on $F$ has top $-de$ and lower $-\theta t+(\mu-d^2)e$, by the second action digit and the Gram matrix $(-1,1)$. Hence modulo coboundaries
$$
 \begin{split}
       d\cup u_1&=(\mu+d^2)\cup c_1,\\
       d\cup u_e&=-\theta\cup\alpha-(\mu+d^2)\cup\beta_0 .
 \end{split}
$$
For example the coefficient on $c_1$ is $\mu-d^2-d^2$ after transporting the second input. Substituting $V_z=u_1+u_2+u_e,\ V_y=c_2-\beta_0$, and the expression for $V$, all remaining $r_0$ terms cancel using $c_1+c_2+\beta_0=-r_0$. Thus (10) is cohomologous to
$$
                              d\cup u_2-\theta\cup\alpha .         \tag{11}
$$
Both products are ordinary scalar cups since the reference second elliptic parameter is one.

By reciprocity on (9), the left hand side of (5) for the pre-norm scalar, multiplied by two, is the sum of the invariants of (11). The sign convention here uses $r'_w-r'$ for (5). Vanishing is all that is required. Places outside the original and additional ramification sets admit unramified choices. At a nonsplit place use restriction and divide the invariant by two, as throughout.

## 6. The free unramified entry

Suppose there is at least one original tame split place with $d$ ramified on which the prescribed positive profile and replacement are used. At that place $E_2$ has parameter a cube and good reduction. With the first $c_2$ fixed we may change $u_2$ by an arbitrary unramified first Kummer in the opposite sign. This follows by adding a shortened local Kummer to the two-layer class, or directly by the unramified condition. Its local cup with $d$ attains all three invariants. This variation changes the initial local $X_{2,w}$ only by a lower $z$ term. In particular it preserves $s$, the restricted affine linear tests of C22/universal.md §4, and all alternating tests, since the inputs remain local Kummers with the same upper and fixed $s$.

Make this choice **before** solving the restricted affine problem. The earlier proof applies to any interpolation satisfying these prescriptions, and to every subsequent three-prime move of C22/three-prime.tex. It yields (5) on the single pre-norm scalar. Section 2 then gives the desired ordered two-layer matching even when the last dual coordinate survives. This uses the same analytic prime hypothesis, field and support assumptions as C09. It leaves open any required changes to the primary ranks and terminal argument in this profile.

## 7. Fixed supplementary local profiles and rigid transport

Two extensions are useful for the actual profiles.

* As pointed out by C09, an original $d=0$ place may use **any** prescribed scalar and true local lift with $s=\theta$, kept modulo the restricted affine coboundaries. In particular this includes the private wild and toric markers. In (9) subtract $2\theta\cup(r'-r'_w)$, with $r'_w$ any local third continuation of $D'_2$. By (3) and the definition of $W$, every dependence on the global $r'$ has canceled. On the local positive group $d=0$, the coordinates $\psi,P=\mu-u'$ are literal under the allowed coboundaries. A change of tensor frame in $Q$ adds multiples of $\theta$ in the two coordinates, annihilated by $u'$ and $\psi=\tau'$ by local Kummer orthogonality. The change against $\mathcal D$ is a coboundary. A change of the local third continuation adds an odd local Kummer, also annihilated by $\theta$. Thus this local invariant is fixed **before** interpolation, regardless of whether it vanishes. Add these finitely many constants in place of the corresponding (11). The free $u_2$ of §6 still kills the total. Here the prescribed affine classes should be locally realizable, the initial existence and other initial tests remaining separate requirements.

* One can forbid the independent old $\theta y$ shifts in §2 by using the stronger scalar changes (5.1) of C16/additive.md. Solve for the first coordinate $q$ of $Q=(q,l)$ by $q=\psi\theta-Z_\theta$, as there. Keep (2) for $B_*$ from §1 among the old exponent-three data. All first-coordinate tests may be performed in the enlarged quotient of C16 §5, whose final Frobenius refinement preserves these old data. Solve the remaining second-coordinate equation
$$
             \partial l=-\theta\cup P-(\theta d)\cup\psi-d\cup q.
$$
Absolute injection applies to its additive coefficient. The remaining odd tests have last coordinate in $\langle\tau'-d\rangle$. Write $B'=(a',c')$ as in §1. A primitive of the contraction of this last equation with $c'$ is
$$
                J_0-q\cup a'+(d q)\cup c'.
$$
Indeed $Q\cup B'=q\cup a'-(d q)\cup c'+l\cup c'$. Thus the local test is exactly $Q_w\cup B'-J_0$ once the already chosen $q$ is matched locally. A local coboundary used to match its representative lifts in the full tensor. At the three new sites one may have a graph difference in $q$, but $d=a'=0$ there. This proves the same matching with rigid old frames, conditional on the independent scalar lemma of C16 §5.

The sign of the term on $\theta\cup\alpha$ in (11) uses the lower entry $-\theta t$ of the torsion on $e$, as corrected with C09.
