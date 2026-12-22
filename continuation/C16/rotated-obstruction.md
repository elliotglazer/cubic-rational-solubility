# The rotated mixed tests also fail at valuation two

Use the notation of [the rotations](../C09/rotation.md) and [the original mixed obstruction](../C09/mixed-obstruction.md). Fix rational $a$ with $v_3(a)=2$, and fix $i=1$ or $-1$. Write $a'=a_i$, $\omega'=\zeta^i\omega$, $D'=D_i$, $b'=a'/3$. Use $x$ for the parameter $x_i$ on the rotated cover, and $W'$ for its ratio
$$
 W'=\frac{((3-a')x-3(a'+1))(x+1)}
                {((a'+3)x-3(a'-1))(x-1)} .
$$
The scalar $T$ and genus-two Jacobian $F_T$ below are in the **original** model, so the $\Theta$ in our pairing is also the original one. By the rotation identities $T_i\sim T$, $D_i\sim D$, and the surface readings agree exactly modulo cubes. We work at good parameters as in the two earlier notes.

**Theorem.** For every number field $L\supset K=\mathbf Q(\zeta)$ of degree prime to three over $K$, the second component alone is impossible:
$$
        [W']\notin\operatorname{pr}_2 I_L(T)+K_L(T)+K_L(T/D).
$$
No ramification conditions are needed. In the non-elementary marked range even a realization of the original line mark on this scalar by other lifts would force $s\ne0$ in the projection of the correction through three layers, as specified at the end.

Throughout use the pairing against $\Theta$, with $H=a^2+27$ and $\Theta=(a+3\ell)/(a-3\ell)$. In addition to the point of first class $D$ on $E(T)$ we have the point of first class $\Theta D^i$ on $E(T/D)$ by the rotated identity. Thus $\Theta$ kills $T,D$ everywhere. Indeed $\Theta$ kills $D$ by the Steinberg identity, $D$ kills $T$ by the first elliptic, and $\Theta D^i$ kills $T/D$ by the second.

## 1. The elliptics at tame places

At any tame place with $D$ locally a cube, $\Theta$ itself is a first reading on both elliptics. Suppose $D$ is not a cube. Both first spaces are one-dimensional. The first consists of the line of $D$. If $D$ is unramified, $T$ must be unramified as well and both spaces are the unramified line. If $D$ is ramified, it suffices to handle $\Theta$ nontrivial and to show $T\sim D^2$, since then the second space also equals the line of $D$.

At two the latter problem does not arise. If $a$ is a rational dyadic unit, $v_2(D)=3$, and otherwise $\Theta$ reduces to one. At an odd tame prime assume $D$ ramified. The valuation of $a'$ cannot be negative, since then $v(D_i)=3v(a')$. For a unit $a'$ we have $a'^2+27$ in the maximal ideal. The three zeros and the three poles of
$$
 C_x=\frac{(a'x+3)((a'+3)x-3(a'-1))((3-a')x-3(a'+1))}
                 {x^2-1}
$$
are disjoint in residue. Indeed $a',a'\pm3,a'^2+3$ are all units. The parameter equation $C_x=p^2v_i^3$, $p\sim D$, forces reduction to one of these six points. Rotation by $\sigma x=(x-3)/(x+1)$ preserves $T_i$ modulo cubes and cycles each triple. At $x=-3/a'$ one has $a'^2H_{a'}(x)=216$, and at infinity its leading term is $(a'x)^3$. Thus $T\sim D^2$.

Now let $e_0=v(a')>0$, not divisible by three. Put $w=(x-1)/(x+1)$, so $v(1-\omega')=e_0$. The identities
$$
\begin{split}
 C_x&=(a'+3)^3
 \frac{(1-\omega' w)(\omega'+(1-\omega')w)(w-1+\omega')}
                 {w(1-w)},\\
 T&\sim -4D^2a'^2
     \left(2a'-3(a'+9)w-3(a'-9)w^2+2a'w^3\right)
\end{split}
$$
are obtained by substitution. At $v_i=0$ the answer follows directly by rotation, so take $v_i\ne0$. The case $w,1-w$ both units would give $C_x$ a unit. After rotation we therefore have $j=v(w)>0$, and $j<e_0$ likewise gives a unit. If $j>e_0$ the constant term dominates the scalar parenthesis. If $j=e_0$, the first formula forces $w/(1-\omega')$ to reduce to one, since otherwise $C_x$ is a unit. Thus $w/a'$ reduces to $2/3$, and the parenthesis divided by $2a'$ reduces to $1-9=-8$. This too is a cube at every odd tame prime. The scalar in both cases represents $D^2$, proving the claim.

Consequently all global readings of both elliptics have **total** wild pairing zero by reciprocity. In particular we do not need pointwise orthogonality of the second elliptic image at three.

## 2. The surface at three

Fix a completion above three, with $w_3(3)=1$. Put $B=TD$ modulo cubes. The surface projection at three is contained in $K(B)$ by V5 in the original coordinates. We prove $\Theta$ kills $K(B)$.

Write
$$
 t_*=-\frac{p^2v_i^3}{D_iq_i}
     =-\frac{p^2v^3}{Dq},\qquad
 G=\frac{27pt_*}{q^2(1-t_*)^3}.
$$
By the rotation identities $p_i=p,q_i=q$. As in the original depth calculation, for $t_*\ne1$ we have $B\sim1-G$. If $t_*=0$ or is not a unit, or if $h=w_3(1-t_*)<1/2$, then $B$ is a cube and $\Theta$ kills $K(1)$ by the original argument.

For a unit $t_*$ with $h\ge1/2$, allowing $h=\infty$, let $m=\max(1-h,1/3)$. The original depth calculation applies since the expression for $t_*$ is unchanged. Thus the ramification index is divisible by three, $\Theta$ kills $2$ and the units of depth $>m$, and $D$ has a representative $D_0$ of depth $\ge\min(h,1)$.

For $1/2\le h<1$ we can improve the depth of $B$. We have $G\sim D^2$, since $p\sim D,\ q\sim 2/D,\ t_*\sim D^2/2$. Write $G=z^3D_0^2$ with $w_3(z)=1-h$. Then
$$
                       \frac{1-G}{(1-z)^3}
$$
has depth at least $2-h$, since the three possible error orders are bounded below by $1+w_3(z),1+2w_3(z),3w_3(z)+h$. This is $>1\ge2m$. The elliptic comparison of the original mixed note against $K(1)$ proves the claim in this range.

For $h\ge1$, $D_0$ has depth at least one. Start with $Y(Y+B)=X^3$ and put $j=w_3((2Y+B)/B)$, allowing infinity. If $j>1/3$ the identity $Y=-B(1-(2Y+B)/B)/2$ immediately gives orthogonality to $\Theta$. Otherwise compare, keeping $X$ fixed, with both nearby parameters
$$
              B/D_0\sim T,\qquad BD_0\sim T/D .
$$
The new values of $2Y+B$ are the nearby square roots after adding the difference of the parameter squares. This changes $Y$ by a term of order at least $w_3(B)+\min(1,1-j)\ge w_3(B)+2/3$. Use the same choice between the two ordinates $Y,-Y-B$ in all three cases, selecting one of order at most $w_3(B)$ on the initial curve. The relative errors of depth $\ge2/3$ are killed by both $D$ and $\Theta$, since their respective depths are at least one and $7/6$. Pair the first nearby reading with $D$, and the second with $\Theta D^i$. Both pairings vanish by the actual points. Subtracting $i$ times the first equation from the second proves the assertion for $Y$. The two ordinate classes are inverses, and the torsion and origin cases follow from the vanishing for $B$. This handles $h=\infty$ as well.


## 3. The rotated target

Here $w_3(b')=1/2$, since $\omega$ differs from one to depth one and $\zeta^i$ to depth $1/2$. Rotation of $x$ changes $W'$ by $D^2$ modulo cubes. We may therefore take $x$ integral avoiding $\pm1$ in residue, or of negative valuation. We use
$$
 \frac{W'}{\omega'}-1
    =\frac{-8b'(1+b'x)}
          {(1-b')(x-1)((1+b')(x+1)-4b')},                              \tag{1}
$$
and
$$
 t_*=-\frac{(1+b'x)
  (1+b'(x-3)/(x+1))(1-b'(x+3)/(x-1))}
                     {2(1+3b'^2)} .                                   \tag{2}
$$
At $w_3(x)\le-1/2$ the right side of (1) has order at least $3/2$, so the ratio pairs trivially with $\Theta$. This includes the allowed specialization $x=-3/a'$ directly.

At $-1/2<w_3(x)<0$, (2) gives $h=1/2+w_3(x)>0$. Here $t_*$ is a unit and therefore the ramification index is divisible by three. The same cube correction as in the original depth calculation gives a representative of $\Theta$ of depth at least $1/2+h$. Explicitly, writing $a=9b_0$, choose $\xi$ with $3/\xi^3=-2t_*/b_0^2$, a unit of depth at least $h$. Then $\pi=\ell/\xi$ has depth $1/6$ and $\pi^3$ agrees with $-\ell$ to order at least $1/2+h$. In $-\Theta=1+b_1\ell+O(\ell^2)$ remove the first term by division by $(1+d_1\pi)^3$ with $d_1^3\equiv-b_1\bmod3$. The claimed depth follows since $h<1/2$. The error in (1) has order at least $1/2-2w_3(x)=3/2-2h$. The two depths add to at least $2-h>3/2$, as needed.

At integral $x$ in the selected range, (2) gives $h\ge1/2$, hence $\Theta$ has depth at least one. The error in (1) has depth at least $1/2$. This last depth can be improved strictly by dividing by a cube, since the ramification index is divisible by six and the residue field is perfect. Thus in every case
$$
          \langle\Theta,W'\rangle
                  =\langle\Theta,\omega'\rangle
                  =\langle\Theta,\omega\rangle .
$$
For the last equality, already over $K_3$ the class of $\Theta$ is $\zeta$ or $\zeta^{-1}$ up to a unit of depth at least $3/2$, so it kills $\zeta$. The total wild pairing is now the original nonzero one, since $[L:K]$ is prime to three. Sections 1 and 2 show all the allowed terms in the second coordinate have total pairing zero. This proves the theorem.

## 4. What a genuine mark would require

By the rotated isogeny calculation, in the original model the same comparison puts the correction in the form $c_b b+c_z z$, with
$$
                   c_z\equiv\pm\kappa(W')\pmod{\langle d,\tau\rangle}
$$
after discarding a genuine class and a coboundary. If the mark were genuine then so would this correction be. The projection through three layers from [the rank argument](tangent-rank.md) applies over the positive field directly, giving genuine first readings
$$
              s,r\in K(T),\qquad s\in K(T/D),\qquad (r,s)\in I(T)
$$
in the marked coordinates. We no longer assume that $s,r$ descend as additive characters to a sign subfield.

If $s=0$, the proof in [the deep local comparison](tangent-deep.md) still gives zero wild pairing of the surface lower $e$ entry. Here are the precise changes. Its reduction to the noncube unit case only requires the vanishing for $D,T,K(B)$ just proved. Its estimate for $\Theta$ and the bound on $B$ at $m=1/2$ hold verbatim. For the auxiliary conclusion $\langle\Theta,r\rangle=0$ on $K(T)\cap K(1/T)$, use the improved depth $2-h>2m$ of $B$ when $1/2\le h<1$ and compare $K(1/T)$ to $K(D)$, which contains $\Theta$ by the original reference point. For $h\ge1$ repeat the square-root argument of Section 2 starting on $E(T)$, comparing to $E(T/D)$ and using that $D$ kills $r$ on $E(T)$. All further estimates of the deep local comparison are unchanged, since the surface is the original $F_T$. The two elliptic lower entries also have total wild pairing zero by Section 1. Their sum with the surface lower equals $c_z$, contrary to Section 3.

Thus $s\ne0$. At any wild place of degree prime to three the scalar is $T\sim D^2$ as usual, so $s$ vanishes there by the V5 intersection-and-unit argument. In particular $s$ is independent of the two genuine first readings $\tau-d,\theta+i\nu\kappa(D)$ on $E(T/D)$, which remain independent there. The rotation admits an additional possibility absent in the signed situation. Over the positive field one cannot exclude $s$ being a multiple of $\tau+d$, since this class itself vanishes at these places. No general failure of genuine marks on all rotated scalars is asserted here.
