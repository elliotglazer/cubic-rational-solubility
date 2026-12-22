# A necessary condition on the equal-index branches

This note uses the projection table of C09/wild.tex and the tame scalar calculation of C09/result.md. It applies to the actual threefold, independently of how one produces the initial lift or chooses the scalar graph.

## 1. An actual mark forces a genuine unramified reading

Let $K$ be one of the tame sign-split completions with $d$ ramified, $\theta=c d$, $c\in\{1,-1\}$, and choose the **positive** scalar $\tau=d$. At this place $L=d$. Use arithmetic Frobenius $F_0$ with $d(F_0)=0$, and write the positive multiplier as $1+2\lambda^2\mu$ modulo $\lambda^3$. Every local three-layer Kummer $P_3$ on $J$ with literal first representative $\eta$ has the following property. On applying $f=\lambda:J\to Y^\chi$, the $e_2$ entry has first and second letters zero and its third letter is the unramified class with
$$
                              A_2(F_0)=-c\mu(F_0).                 \tag{1}
$$
In particular this holds without assuming its $b^*$ letter agrees with a chosen two-layer lift.

To prove this, use the lattice basis $h=Q/\lambda,\ b^*=(t-\beta_1)/\lambda,\ y=e-e_2,\ z=w_1,\ b=B$ and write the $h$-coordinate of $P_3$ as $\lambda s+\lambda^2 a$, its $y$-coordinate as $\theta+\lambda \xi_y$ modulo $\lambda^2$. The $z$-coordinate is $-d\theta$ modulo $\lambda$. Consequently the entries of $fP_3$ on $e_1,e_2,e$ have second letters $s,s-\theta,s+\theta$, respectively, and third letters
$$
             A_1=a-d\theta,\qquad A_2=a-\xi_y,\qquad E=a+\xi_y .
$$
One can take lifts of the digits when checking this identity at $F_0$. All relevant second letters there are zero. In particular
$$
                        A_1(F_0)+A_2(F_0)+E(F_0)=0 .                \tag{2}
$$
The two elliptic first spaces over this local field are the ramified line $\langle d\rangle$ and the unramified line. Thus $s\in\langle d\rangle,\ s-\theta$ unramified imply $s=\theta$. The $e_2$ coordinate now shortens twice to an unramified first Kummer. By comparison with the scalar torsion Kummer of $c$, the first elliptic gives $A_1(F_0)=c\mu(F_0)$. Indeed their shortened first letters agree, and any last discrepancy belongs to the ramified line.

We spell out $E(F_0)$. On $F$ the torsion Kummer of $t$, through three layers, has upper $dt$ and second $e$ letter $-\theta$ by the action on $t$ in C09/wild.tex. Its third $e$ letter at $F_0$ is zero. To see the last assertion, write $g b^*=u B+v b^*+w e$, so $g t=v t+\lambda w e$. The second action digit on $C$ at $F_0$ is $\mu(F_0)I$ as in C09/result.md. Here is a direct verification. The inertia generator is congruent to one modulo $\lambda$, hence its image is pro-three and tame. Its eigenvalues are roots of unity by Frobenius conjugation. Their difference from one has valuation at least that of $\lambda$, so they are cube roots of unity. The true $B$ line is nondegenerate and its complement has two distinct residual first digits, hence this inertia action is semisimple of order three. It commutes with $F_0$. The first Frobenius digit on $C$ is zero. The second one minus $\mu(F_0)I$ is skew for the residual symmetric form by unitarity, kills $b$ by the elliptic action and preserves the nonisotropic simple inertia-digit eigenline $e-cb$. It therefore kills that line too. A skew endomorphism of a nondegenerate three-dimensional symmetric space in this characteristic has even rank. It follows that the endomorphism is zero. Thus $w(F_0)\equiv0\bmod\lambda^3$ as claimed.

The $F$ entry of $fP_3$ has the same upper $dt$ and the same second $e$ letter $s+\theta=-\theta$ as this torsion Kummer. Subtract and shorten. The new upper letter on $F$ lies on $t$, and is a multiple of $dt$, since the two independent local torsion Kummers $dt,-de$ span the entire first condition. Subtract that multiple of the two-layer torsion Kummer of $t$. Its second $e$ letter vanishes at $F_0$. The remaining first Kummer on $F$ vanishes at $F_0$ on both axes. This proves $E(F_0)=0$. Equation (2) gives (1).

## 2. Global consequence

Suppose $\eta$ is a global Kummer and the second elliptic has no genuine additive first class. Use a genuine three-layer continuation $P_3$, taking an appropriate lift of a coboundary to retain the representative $\eta$. Its shortened $e_2$ projection is genuine, so $s-\theta=0$ globally. The twice-shortened $e_2$ projection is then a **genuine odd first class**. At every positive tame ramification as in §1 it has the reading (1). If any such $\mu(F_0)\ne0$, this class is independent of the torsion $\tau-d$, which vanishes on the entire local group.

In particular the proposed all-positive graph with only the torsion in the odd primary radical of the second elliptic and zero additive primary radical **cannot** yield a Kummer mark at an active place. This applies also when the odd first space includes the two additional rows $p,r$ and they have nonzero primary pairing. Every genuine class belongs to the primary radical by lifting, so the two radical assertions contradict (1). The calculation does not use finiteness of any Shafarevich–Tate group. It explains why merely improving the terminal pairing against the opposite primary radical is insufficient there.

At a **negative** tame ramification with $c\ne0$, compare the surface projection through length two with the torsion Kummer of $-t$. Its upper is $dt$, and its second $e$ letter is $\theta$. Subtract and shorten. The $e$ reading of the new first Kummer is $s$. But here the surface first condition is spanned by $dt$ and the unramified $e$ line by C09/c09first.tex. Hence $s$ is unramified, and $s\in\langle d\rangle$ from the first elliptic forces $s=0$. Thus **any** negative tame copy with $c\ne0$ forces a genuine nonzero additive first class on the second elliptic, with local value $-\theta$, for the mark to be genuine.


## 3. A direct finite comparison on the all-negative profile

Use the first spaces of C24/ends.md §1. Assume an ordered norm preserving the indicated first spaces, a two-layer lift $X_2$ with $s=0$ and (10.1) of C16/additive.md, and a genuine norm point $D_3$ extending $D_2=B^\dagger X_2$. Assume its local third coordinates agree with the $B^\dagger$ projection of the chosen local Kummer continuations $X_{3,v}$ up to local coboundary and a multiple of $\tau$. Use the ordered norm with the literal two-layer matching of C09. As usual only the global sign of the chosen comparison matters.

Choose a global length-three cochain $\widetilde X_3$ over $X_2$ projecting through
$$
                      (-w_1^\dagger,B^\dagger)
$$
to $(0,D_3)$. The two coordinates reduce to $h,b^*$ up to fixed units, so the required last-cochain correction is possible. In particular
$$
                            Y_3=f\widetilde X_3
$$
is a **global cocycle**. The last error vanishes on those two coordinates, which are the only ones read by $f$ on reduction. It is furthermore **Selmer**. At each place the difference from $f X_{3,v}$ is supported on the last letter and is a multiple of $\tau(t-\beta_1)$ up to coboundary. This is a first Kummer by the two torsions. The argument works after restriction to the positive local field, then uses trace. At the new places of the norm the same conclusion follows from the two-layer equality, the scalar graph on $E_1$ and the allowed zero first projection at the last layer. On the three-layer cochains one has literally
$$
                              gY_3=\lambda^2\eta .                  \tag{3}
$$
Thus the class of $\eta$ in the finite group is the $g$-image of the class of $Y_3$. No global third lift of $X_2$ on $J$ was used.

The two first elliptic projections are genuine by construction. On the surface, assume zero additive primary radical and odd first group spanned by the two torsions and $dt$. Then all odd first classes are genuine by the evenness argument of C16/c16end.tex. This means the entire odd finite group vanishes, so the third component of interest on the surface has zero image. On the second elliptic suppose the additive first group is $\langle\theta\rangle$ and the odd group is $\langle\tau,d,\gamma\rangle$, with $b_2(d,\gamma)\ne0$. Then all additive first classes are genuine by the same evenness, the total finite group is killed by $\lambda$, and the odd finite group is a symplectic plane with basis $d,\gamma$ represented modulo torsion. In the notation $x=\xi_y$, the $e_2$ component of $Y_3$ shortens once to
$$
                        Y_2=(-\theta,a),\qquad a=d\theta-x .
$$
Its corresponding finite class is therefore in the span of $d$ if
$$
                    \langle [Y_2],d\rangle_{\rm CT}=0 .            \tag{4}
$$
Since $g(de_2)=dz=-\partial y$ on the positive group, (3) and (4) suffice for the mark to be Kummer. In particular **nothing** about possible higher finite chains on the first elliptic is required.

## 4. The negative analogue of C22/ordered-extra.md

The extra dual coordinate of the norm is now $\tau+d$. Use the notation of C22/ordered-extra.md §§1–2, where $C=(\psi,P)$, $P=\psi d-(u'-u)$, and $u,u'$ are the lower letters of $D_2,D'_2$. Replace $B,B_*$ there by
$$
              B=B_\tau+(d^2,d),\qquad B_*= -B_\tau+(d^2,d),
             \qquad B_\tau=(u-\tau d,\tau) .
$$
Use $B'=B+JC$, taking the last letter $\tau'+d$. Identities (1)–(4) of that note are unchanged, since their difference only uses $B-B_*=2B_\tau$. At split $d=0$ places the extra compatibility for its (2) holds since $\theta\in D_1$ throughout this profile and $u$ is then a shortened scalar Kummer. Thus keep the ordered construction of §2 there with $U_z\subseteq\langle\tau+d\rangle$ and the same supplementary requirement
$$
                   B_D=\sum_w\inv_w((r'-r'_w)\cup\theta)=0,        \tag{5}
$$
where here $r'$ is the third absolute continuation on the pre-norm scalar and $r'_w$ its local Kummer replacements.

For evaluating (5) take the initial reference $\tau=-d$ and the pre-norm scalar $\tau'$, and the construction of C09/c09first.tex with $\delta=-1$, zero lower cochain on the $w_1r_0$ subtraction. With $m$ the $\lambda^2$ digit of the $e$ letter of $g b^*$ on $C$ **at $\tau=-d$**, and $x,j$ the reference lower $y,z$ coordinates, one has
$$
 \begin{split}
 u&=-\mu+d^2,\qquad x+m=r_0-d\theta,\qquad
                 \partial x=d\cup\theta-\theta\cup d,\\
 \partial j&= d\cup r_0+d\cup x+\theta\cup(-\mu+d^2)
                        -m\cup d-d^2\cup\theta-d\cup(d\theta).
 \end{split}                                                       \tag{6}
$$
Indeed if $a_0$ denotes the lower entry above $-\theta$ on the second elliptic of the reference, the two first-neighbor components on $e,e_2$ have uppers $\theta,-\theta$ and lowers $-m,a_0$. They give $r_0=a_0-m+d\theta,\ x=a_0+m$. The $j$ identity follows from the first action digits of C24/twisted.md (1), including the error from $-w_1r_0$. Note that the $m$ there uses the other scalar, so at the negative reference the digit in this formula is $m_+-d\theta$.

With $U=(C,Q)$ the tensor image of the restricted affine displacement, one now has
$$
       \partial Q=-\theta\cup C-(0,d\cup r_0),\qquad
                 J_1=(d r_0)\cup\psi+r_0\cup P .
$$
Thus $\mathcal I=Q\cup B'-J_0-J_1$ is closed, taking $J_0$ as in C22 (3). Use the dual tensor cochain
$$
     \mathcal D=(a_*,c_*,-d^2,-d),\quad
           a_*=j+Z_1+d(x-r_0),\qquad c_*=Z_2-r_0 ,
$$
where $Z$ is any primitive of $\theta\cup B_*$. In fact $B_*=(\mu-d^2,-d)$, so
$$
         \partial Z_2=-\theta\cup d,\qquad
         \partial Z_1=\theta\cup(\mu-d^2)+(d\theta)\cup d+d\cup Z_2 .
$$
Adding to (6) and applying the pointwise product rule gives
$$
             \partial a_* = d\cup c_*-\theta\cup d^2+(d\theta)\cup d.
$$
This proves the dual cocycle assertion. As both the error and the fourth dual entry changed sign, the same
$V=(\mu-d^2)\cup r_0+d\cup(d r_0)$
as in C22 has the required differential. Thus
$$
                           \mathcal I-U\cup\mathcal D+V            \tag{7}
$$
is globally closed.

At added split sites of scalar ramification with $d=\theta=0$, unramified old data and new scalar $\psi$, use $u'=-p\psi,\ x'=-p_y\psi,\ j'=-p_z\psi-pm$ as in C22. Now $P=-\mu-u'$. The terms in $\mathcal I$ are, up to a local coboundary,
$$
     x\cup u'-(j+pm)\cup\psi+\psi\cup Z_1+P\cup Z_2-r_0\cup P .
$$
Use $x+m=r_0$ here. The two terms involving $x$ and $pm$ together give $r_0\cup u'\equiv-r_0\cup P$. Thus the result has the same invariant as
$\psi\cup(j+Z_1)+P\cup(Z_2-r_0)=U\cup\mathcal D$.
This handles the supplementary sites and all the later movement sites. The old $V$ contributes zero there.

At a negative tame ramification of $d$, change the local lift by $\lambda z j_0$ with $j_0$ unramified. This is allowed through the pure $e$ direction, without changing (10.1) of C16/additive.md. All terms of (7) apart from $-U\cup\mathcal D$ and the absolute third comparison are unchanged, since the second entry of $B'$ is zero on the reference and the scalar variation is locally trivial. The extra term in (7) is $j_0\cup d$. The sign on the global third entry of (7) is $2\theta\cup(r'-r'_w)$, which equals the summand in (5) on invariants. Thus this change in the original data shifts $B_D$ by $\inv(d\cup j_0)$ after interpolation. In particular the extra norm obstruction alone can be killed. C24/twisted.md shows that its local comparison of (4) and (5) changes by exactly the same invariant. A simultaneous argument must compare their constant terms as well.


## 5. Simultaneous comparison at a tame negative ramification

Use C24/twisted.md (2)–(4), writing $I_{\rm tw}$ for the local scalar invariant there using actual local third continuations. In the present notation $q=m$, and the cochain $w$ in that note is $j-d(m-x)$. In particular
$$
 \sum I_{\rm tw}=-B_A-B_D,\quad
 B_A=\sum_w\inv_w((R'-R'_w)\cup d),
$$
where $R',R'_w$ continue $Y_2$. At a place with $d=0$ these local scalar invariants are zero. The notation $D_w$ below denotes the residual local invariant of (7) after removing its $2\theta\cup(r'-r'_w)$ term, so that $\sum D_w=-B_D$. The two order-three equations concern $\sum I_{\rm tw}$ and $\sum D_w$. Their *sum* is independent of the $j_0$ change of §4.

For a baseline comparison, let $D_3^0$ be the global negative torsion continuation of $(d,u)$ at $\tau=-d$, and let $Y_3^*$ be the genuine global continuation of $(-\theta,a_0)$ from (6). On that reference $d\theta-x=a_0+r_0$, and the defect of $j$ is $d\cup r_0$. Consequently the corresponding twisted cup is a closed scalar cochain if its correcting primitive is
$$
                \widehat m+\lambda\widehat w^*,\qquad
                  w^*=j-d(m-x)+d r_0 .
$$
Indeed the discrepancy of the first-order equation of C24/twisted.md is $-r_0\cup d-d\cup r_0=\partial(d r_0)$. Write $I_*$ for its local invariant. Its global sum is zero by reciprocity. It vanishes individually at $d=0$ by the same proof as there.

At tame ramification of $d$ use the negative replacements of C09/c09first.tex, with $c_1=0$, $c_2\in\langle d\rangle$, and $\beta_0$ unramified, so
$$
            c_2+\beta_0=-r_0,\qquad
            V_y=c_2-\beta_0=r_0-c_2,\qquad
            \partial V_z=-d\cup c_2 .
$$
Here $c_B=d+L,\ \alpha=0$. These changes give $A_1=0$ exactly. This follows from the actual first-neighbor projection, since the principal two ingredients have zero $e_1$ component before the correction and $c_1=0$. Use the local third continuation of $D_2^0$, and for $Y_2$ use $Y_3^*$ plus the shortened Kummer of $c_2$ with lower entry $u_2$ on the reference second elliptic of parameter $D$ modulo cubes. Indeed $d\theta-x-V_y=a_0+c_2$.

The terms of (7), after removing the scalar frame and the third comparison, give
$$
 D_w\sim(\mu-d^2)\cup r_0+d\cup(d r_0)
          +V_y\cup(\mu-d^2)+(d V_y)\cup d+V_z\cup d .              \tag{8}
$$
Here $\sim$ indicates equality on invariants. To check frame independence, a shift with $P=c d,\ \psi=0$ changes $Q$ by the tensor coboundary, and the $V_y$ cross term with this $P$ combines with the change of $J_1$ to a multiple of $(V_y-r_0)\cup d$, zero here. The cochain $U\cup\mathcal D$ changes by a coboundary. The frame part of $\mathcal I$ has the same calculation as C22 (4). Thus its only additional invariant is the indicated $2\theta\cup(r'-r'_w)$. Restricted lower coboundaries on $b,b^*,y,z$ change $j$ only by multiples of $d,\theta$ on the positive local group.

In the twisted comparison the lower change on $Y_2$ is $c_2$, the third change $u_2$, and the change in $w^*$ is $V_z+d(V_y-r_0)$. Therefore
$$
 I_{\rm tw}-I_*
 \sim u_2\cup d+c_2\cup(\mu-d^2)+(d c_2)\cup d
                 +d\cup V_z+d\cup\big(d(V_y-r_0)\big).            \tag{9}
$$
In particular the sign of the third term is positive, since conjugation changes the sign of $\lambda$ on the transported first elliptic input with $\tau=-d$. The integer carry in $m$ cancels between the two cups.

Now put $c_2=t d$. We may use $u_2=t(\mu-d^2)$ by comparison with the second elliptic torsion. Then (9) becomes $t d\cup d^2+d\cup V_z$ modulo coboundaries. In (8) the terms involving $r_0$ alone cancel by $\partial(d^2 r_0)$ and graded commutation of $\mu,r_0$. The result is
$$
               D_w\sim\mu\cup c_2+t(d\cup d^2-d^2\cup d)+V_z\cup d .
$$
Use $\partial(d V_z)$ and $\partial V_z=-t d\cup d$ to obtain
$$
 D_w+I_{\rm tw}-I_*
      \sim \mu\cup c_2+t(d\cup d^2+d^2\cup d)
      \sim -\mu\cup c_2
      \sim \mu\cup r_0 .                                          \tag{10}
$$
In the penultimate equality, use centered integral lifts of $d$. The sum $d\cup d^2+d^2\cup d$ is the negative of their ordinary carry. Since $d$ lifts to a $\mu_9$ cocycle and the action is $1+2\lambda^2\mu$, this carry has class $2\mu\cup d$. The last equality uses the unramifiedness of $\beta_0,\mu$.

## 6. Vanishing in the near-root case

At tame $d=0$ sites with the scalar unchanged and the prescriptions of C09/c09first.tex, take $c_1=0$ and put the common unramified elliptic correction on $c_2$. The formulas of that proof give $c_2+\beta_0=-r_0$, with $c_2$ unramified even at the toric places. At such sites (8) becomes $D_w\sim\mu\cup c_2$, which vanishes. The first projection still satisfies $A_1=0$. At unramified good sites with $d\ne0$ all the initial local data can be taken unramified. At supplementary sites unramified on the reference use §4. All assertions here allow the frame and coboundary changes of the restricted affine interpolation and the later three-prime movements.

At any original place with $d=\theta=0$, take the zero new local mark, with arbitrary scalar first digit $\psi$. On the reference $x=r_0-m,\ P=-\mu$. The coordinates on the new mark all vanish, so $Q=(x,-j)$, $B'=(0,\psi)$. In (7) the scalar terms of $J_0$ involving $\theta$ are zero. Direct substitution, or cancellation in the fresh-site calculation of §4, gives
$$
                               D_w\sim-\mu\cup r_0.
$$
This invariant vanishes at the wild copies of the near-root profile. Here is a proof that works over any positive local field with $d=\theta=0$. At reference scalar one, $r_0=a_0-m$. The scalar $\mu$ is a first Kummer by shortening the first torsion with leading entry zero, and $a_0$ is also a first Kummer by shortening the true second elliptic point with $\theta=0$. Both elliptics now agree, so $\mu\cup a_0$ has zero invariant. To see the same for $m$, use the two torsion Kummers on $F$ of $t,e$. Their uppers vanish so their shortened two-layer entries have the form
$$
                   (\mu t,Ht+me),\qquad (\mu e,-mt+Ke).
$$
Indeed the first matrix digit is zero and the second is $\mu I$ by unitarity. The third entry from $t$ to $e$ is $m$ by the definition using $b^*$. The opposite entry is $-m$ by unitarity through this order. In this comparison higher digits of the Hermitian metric do not affect the third-order equation since the first digit of the action vanishes and the second is scalar. At the level of the two-layer Kummer cup a possible first digit of the metric multiplies $\mu\cup\mu$, of zero invariant. The first-order coefficient with metric $(-1,1)$ is $m\cup\mu-\mu\cup m$, up to common sign. Its invariant is zero by local Kummer orthogonality. This proves $\inv(\mu\cup m)=0$.

When $n\ge6,\ 3\mid n,\ d_3=0$, all wild copies have $d=\theta=0$. It remains to sum the right hand side of (10). At any tame site outside ramification of $d$, the only possible nonzero term of $\mu\cup r_0$ is at a toric prime. There $r_0(I)=-kL(I)$ and $\mu=-k\theta$ on unramified characters by the Frobenius calculation of C09/result.md. Thus $\mu\cup r_0$ and $\theta\cup L$ have the same invariant. The latter has zero sum over these places by reciprocity, since $\theta=0$ at the wild places and $\theta,L$ are proportional at ramification of $d$. Reciprocity on $\mu\cup r_0$ therefore gives zero for the sum in (10).

This proves that, in the near-root case, $\sum D_w+\sum I_{\rm tw}=0$. Change $j_0$ at one negative ramified place before the restricted interpolation to make (5) zero. Then the twisted invariant sum is also zero, and is retained by old frame agreement, the allowed corrections and the zero-invariant calculation at the new sites. On the ordered norm $D_3$ is genuine, hence (4) follows from C24/twisted.md. Provided the scalar graph and ordered construction have the hypotheses of §§3–4, the direct argument there gives the Kummer assertion.


### 6.1. Ordered matching with an allowed last shift

In the final ordering argument of §§6–8 one also has to account for the allowed old $K_z$ shift, whose individual contribution at a ramified place need not be zero. Here is the needed global check. Let $C,Q$ now denote the actual ordered change, so $\partial_A Q=-\theta\cup C$ with no reference error. For $b_0=(d^2,d)$ take $\partial Z_0=\theta\cup b_0$, possible by the same local tests as for $Z$. Include the primitive in the old data. It is a character on the positive kernel of $d$. The expression
$$
              Q\cup b_0-(\theta C)\cup b_0+C\cup Z_0
$$
is closed. Where $C=\partial c$ and $Q=\theta\cup c$, it equals $\partial(c\cup Z_0)$. A pair coboundary makes no difference. The remaining old shift $l_w$ contributes $l_w\cup d$. At the three new places $d=\theta=0$, $C=(\psi,0)$, and the first coordinate of $Z_0$ restricts to an additive character on the line kernel, zero at the old odd Frobenius and both splittings. Therefore $\sum_w\operatorname{inv}_w(d\cup l_w)=0$. This proves preservation of the total twisted invariant. The argument tests the resulting solution, without assuming $d\in U_z$.

The full integrated proof and exact coboundaries for (8)–(10) are in C16/c16equal.tex. The symbolic check C16/comparison_check.py reduces the cochain identities over the polynomial ring of functions on $\mathbf F_3$ by $X^3=X$. Its scope is scalar algebra, separate from the Kummer and duality inputs.

## 7. The active case at valuation one

Use the local identities of C09/active-wild.md or C24/twisted.md §4. At the rational $T=9$ place, and on any prescribed restriction of this mark with $\theta\ne0$, they give
$$
                         D_w\sim \mu\cup r_0-\theta\cup L.         \tag{11}
$$
In these formulas $m$ of §4 is taken at the reference, which is now the trivial scalar locally. The comparison holds modulo a local coboundary. For orientation, $\theta=-k\mu$ at the rational place, $u'=u=-\mu$, $P=0$. With $a'=-x'$ the shortened second elliptic lower, direct substitution in (7) gives
$$
 \mu\cup r_0-m\cup\mu+a'\cup\mu+j'\cup\psi
                  +(\psi\theta)\cup\mu+\theta\cup(\psi\mu).
$$
Indeed $\partial j=-\theta\cup\mu$, and the shortened elliptic Kummer cups give $\theta\cup r'_w\sim a'\cup\mu+(\psi\theta)\cup\mu$ and $\theta\cup r\sim a_0\cup\mu$. This is the expression evaluated by the two cited calculations. Their apparent difference by a term $\mu\cup a_0$ vanishes by the self-cup of $(-\theta,a_0)$ at scalar one.

At tame sites with $d=0$ the same right side of (11) is zero by the toric equality in §6 or ordinary unramifiedness. At wild copies where both characters vanish, both terms vanish by §6. At ramified $d$ the right side is $\mu\cup r_0$, precisely (10). Thus the global sum again vanishes by reciprocity. We can kill (5) and retain the zero twisted sum through the same ordered construction. For either valuation in §§6–7 and at least one active tame ramification, C24/ends.md §1 and C09/equal-index.md give $b_2(d,\gamma)\ne0$, so §3 applies.

## 8. Inactive cyclotomic digit by adding one additive direction

Use the alternative all-negative profile proposed by C22, with the same old local choices and the new scalar dimensions of C24. Suppose $\mu$ vanishes at every ramification of $d$. In the non-elementary case there is still a ramification of $d$, since $d_3=0,\ d\ne0$ over the rational ground field. The $j_0$ variation in §4 uses only the ramification of $d$. In particular §§4–7 give the simultaneous vanishing of (4) and (5) in the present setting as well.

The first spaces on **both** elliptics, including torsion, are now
$$
              \langle \tau,d\rangle \text{ odd},\qquad
              \langle\theta,x\rangle \text{ additive}.
$$
Here and in this section $x$ denotes the new additive character, independently of the reference letter $x=\xi_y^0$ in §§4–7. The surface again has only $dt$ on the odd side after removing torsion, and zero additive primary radical. The ordered change uses the same extra tester $\tau+d$, since the common odd first space has at most the two directions $\tau,d$, and the local unramified $e$ condition at one negative ramification forces their coefficients to agree for a possible $U_z$ test.

### 8.1. A second elliptic surface-free comparison

Start before the ordered norm, writing $D_2=(d,u)$, and form
$$
                   D_2^-=(d,u-d^2/2)\quad\text{on }E_2.
$$
This is a two-layer Selmer class. Its differential has the right scalar by the pointwise product rule. At ramified $d$ the negative first elliptic torsion has lower $-\mu+d^2$, the second elliptic torsion has lower $\mu+d^2/2$. Transfer is therefore exact modulo the common line of $d$ since $\mu=0$ there. At unramified nonzero $d$ the prescribed representatives are unramified; at $d=0$ the elliptics coincide. These assertions hold also after the ordered change. Let $r$ be an absolute third coordinate on the first elliptic. An absolute third coordinate on the second can be taken as
$$
 \begin{split}
        R&=r-ud+K,\\
      \partial K&=-u\cup d-\tau\cup(d^2/2)
                            -(d\cup d^2+d^2\cup d)/2 .             \tag{12}
 \end{split}
$$
Indeed subtracting the two scalar third-letter equations gives
$d\cup u+(\tau-d)\cup(d^2/2)+(\tau d-d^2/2)\cup d$,
with identical carry. This is exactly $\partial(-ud+K)$.
The global primitives exist on the old support by scalar injection and local Kummer continuation.

Use local third coordinates $r_w,R_w$ of the two true local Kummer lifts, taking the first coordinate from the prescribed $B^\dagger X_{3,w}$. Put
$$
 \mathcal B_-(x)=
       \sum_w\inv_w\big((r_w-ud+K-R_w)\cup x\big).                  \tag{13}
$$
The tested first factor is closed by (12). Its changes from local continuations are annihilated by the common additive first row $x$. Global changes of $K$ cost zero by reciprocity. The second-moment variation of C09 applies with leading $d$ and ratio $-d$, equivalently by reversing the sign of its old $d$ parameter and of the lifted point. It sets (13) nonzero before the ordered construction. This use requires $x$ independent of $\theta$ and compatible simultaneous preservation of the surface primary form; use the negative comparison of C09 for these details.

### 8.2. Preservation on the ordered norm

Here primes denote the final scalar. Use
$$
        \psi=\tau'-\tau,\qquad v=u'-u,\qquad
        C=(\psi,\psi d-v).
$$
Let the tensor pair have action $(a,b)\mapsto(a,b+d_g a)$ on the positive group. Its dual into $\mu_3$ has action $(a,b)\mapsto(a-d_g b,b)$. In this dual $D_*=(d^2,d)$ is a cocycle. Subtraction in (12) gives
$$
             \partial(K'-K)=-v\cup d-\psi\cup(d^2/2)=C\cup D_*.
$$
Choose a global dual primitive $\partial V=D_*\cup x$. Where $d=0$ the right side is zero, and where $d\ne0$ the sole possible local obstruction is $[d\cup x]$, zero by duality on the first elliptic. Thus the dual injection of C09/c09norm.tex applies. Record $V$ before the ordered construction. Its restriction to the positive subgroup killing $d$ is a character in each entry, so no exponent restriction changes. In particular the first entry is additive there and vanishes on the old odd Frobenius $\delta$ and at both old splittings. As in C22/ordered-extra.md §7, retain these old readings through the rigid refinement.

The following scalar cochain is closed:
$$
                        (K'-K)\cup x+C\cup V .                     \tag{14}
$$
On an old positive local group write $C=\partial(c,b)$; thus $v=-cd$. Its invariant in (14) is that of
$(K'-K-cd^2-bd)\cup x$.
The $bd$ term costs zero by the preceding elliptic orthogonality. For the true local continuations of the two scalar systems choose the common frame with linear coefficient $-c$ and quadratic coefficient $c^2/2$. The change of the local first factor in (13) is
$$
       (-cu+c^2d/2)-vd+(K'-K)
              +c(u-d^2/2)-c^2d/2
              =K'-K-cd^2 .
$$
An extra multiple of $\tau$ on the actual ordered $r'_w$ also pairs trivially with $x$. The character $x$ persists literally and vanishes at all three new primes by the scalar calculation in C09/c09norm.tex. At those primes $C=(\psi,0)$, and the first coordinate of $V$ vanishes by the chosen Frobenius data. Thus (14) contributes zero there. At all remaining places take unramified choices. Reciprocity on (14) proves preservation of (13) on the norm. Since the ordered $r'$ is now global and genuine, (13) is precisely $\langle[D_2^-],x\rangle_{\rm CT}$, up to a common unit.

### 8.3. Finite conclusion

Apply (3). The first elliptic entries of $Y_3$ are genuine, and the surface odd finite group vanishes as in §3. On the second elliptic $d$ lifts by $D_2^-$ and $\theta$ by $Y_2$; alternation on the two-dimensional additive space therefore makes $x$ primary too. The nonzero value (13) proves that $x$ is non-genuine. It also proves $d$ is non-genuine: otherwise $D_2^-$ would differ from a genuine continuation by a first class, annihilated by the primary $x$. The joined primary radicals map to an even-dimensional space by C16/c16end.tex. Their total dimension modulo torsion is at most three. Thus their image has dimension two and the additive image is the line of $x$.

By skew adjunction and (4), $\langle[D_2^-],\theta\rangle_{\rm CT}=0$. Since (13) is nonzero, $\theta$ is genuine. In particular the image of $Y_2$ lies in the odd first kernel of the finite group, spanned by $d$ since the only other odd first direction is torsion. As in §3, $g d=0$ on this elliptic, so (3) gives the Kummer assertion. There is no condition on the higher finite chains of the first elliptic.
