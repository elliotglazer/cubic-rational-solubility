# Positive profile with inactive cyclotomic digit

This continues C22/ordered-extra.md, using C09/secondary.tex and C16/additive.md §5. I check transport of the secondary surface value, including the projection constraints needed beyond the sign parity argument. Here $d=0$ at three, every tame ramification of $d$ is split and has $\theta=c d$, and the cyclotomic digit $\mu$ is zero there. Use the positive profile with $s=\theta$ and $\tau=d$ wherever $d\ne0$ on the old set. At other places use the specific local choices in §4 below. All statements retain the prime hypothesis, finiteness and local geometric hypotheses of the integrated proof. The final fivefold implication is a separate issue when there are extra surface rows.

## 1. The two projected lifts

Let $D_2=(d,u)=B^\dagger X_2$. Suppose the literal $X_2$ with fixed $\eta,s$ has local three-layer Kummer continuations with $A_2=0$ on the second elliptic, in the notation of C22/universal.md §4. Then $A=A_1=\xi_y-d\theta$ is a global lower entry above $\theta$ on the first elliptic with the prescribed localizations. The equation is $\partial A=-\tau\cup\theta$. The two surface lifts are
$$
      T_2=(dt,ut-\theta e),\qquad
      Q_2=(de,-\theta t+(u+d^2/2)e).
$$
I use $Q_2$ in place of the auxiliary $E_2$ notation to avoid confusion with the second elliptic. Their local Kummer properties and the third-letter equations are those of C09/secondary.tex. At a wild $d=\theta=0$ site using the lifts below, $u=0$ is sufficient for $Q_2$. At other $d=0$ sites the additive Kummer condition is stable under swapping the two axes or the inputs are unramified.

For prescribed local $X_{3,w}$ write $r_w$ for the third letter of $B^\dagger X_{3,w}$. Read the surface coordinates of $fX_{3,w}$. The $t$ third letter is $r_w+d$, since $B^\dagger B=3=-\lambda^2$ and the $b^*$ coefficient gives $t$. The $e$ third letter is $-A-d\theta$, since $A_2=0$. Subtract $\lambda^2 T_2$, which is local Kummer. Thus compatible local third letters in C09/secondary.tex can be taken as
$$
                         L_t=r_w,\qquad L_e=-A-d\theta .          \tag{1}
$$
At the ordered norm use these very $r_w$ in preparing the plane approximation, including choices at every enlarged support place. Require the rigid $q$ transport of C22/ordered-extra.md §7. Then $A'_2=0$ is retained. Indeed the frame preserves the zero projection and lower coboundaries may use lifts perpendicular to the second elliptic, using $e_1-e$ for $y$, and $w_1$ for $z$. A $K_z$ correction disappears through the third letter on $Y$. At new split places $d=\theta=0$, the shortened $y$ entry lies in the common scalar graph. The last $h$ entry of a local continuation can be adjusted in this graph by the first Kummer with prescribed $h$ residue. Equivalently represent the shortened cochain as a torsion graph and lift its $y$ component using $e_1-e$, adjusting the $h$ entry if necessary. On the new sites an elementary direct check also suffices for (1). Here $u'=0,\ A'$ lies in the graph and $r'$ lies in the graph since $D'_2=0$. The two surface third letters in (1) are therefore in the common graph.

In particular after the norm the global third letters
$$
                 T'_3:\quad (r',-A'-d\theta)
$$
are Selmer, with $r'$ from the ordered point. The possible old last multiple of $\tau$ on $r'$ is a shortened surface torsion on $t$.

## 2. Preservation through the ordered norm

Use a surface additive primary test $x=x_t t+x_e e$. Assume $[d\cup x_e]=0$ locally everywhere. This holds at tame $d$ ramification by the two ramified lines and at unramified nonzero $d$ by the unramified conditions. Also $[\tau\cup x_e]=0$, by the surface torsion on $e$ and the preceding vanishing. All additive readings are retained literally by the ordered construction and vanish at its three new primes.

The pre-norm functional $\mathcal B(x)$ of C09/secondary.tex, using (1), equals the terminal secondary pairing of $Q'_2$ against $x$. This assertion uses the normalizations of that note. Its proof is as follows.

Keep the cochain $Z$ of that note fixed. For the change $K=H'-H$, $v=u'-u$, $C=(\psi,P)$ of C22/ordered-extra.md, one has
$$
              \partial K=v\cup d+\psi\cup d^2/2
                         =-C\cup(d^2,d).
$$
This follows directly from the cochain formula there or by multiplying through the dual $A^*$ action. Choose
$$
                 \partial V=(d^2,d)\cup x_e
$$
in $A^*$. The local obstruction vanishes at $d=0$ literally, and at nonzero $d$ by the second coordinate and $[d\cup x_e]=0$. Thus the old injection applies. Include these old primitives in the finite Frobenius data. There are only finitely many tests on the old support, and $V$ on the positive subgroup killing $d$ is a character, so no exponent problem arises. A global closed cochain is
$$
                        K\cup x_e-C\cup V .
$$
At the old positive groups $C=\partial(c,b)$, the local invariant is that of $(K+c d^2+b d)\cup x_e$. At the three new groups $x_e=0$ and $C=(\psi,0)$; the first entry of $V$ is additive on $N$, hence zero at the odd Frobenius and the two splittings. This also holds after the rigid refinement of C16 §5 since that refinement preserves all the old data.

Use the frame $1-c\lambda+c^2\lambda^2/2$ on the local letters of $T_3,Q_3$. The old change in the first coefficient of $\mathcal B$ is zero. The second changes by
$$
                   c d^2/2+v d+K=K+c d^2
$$
since $v=-cd$ at old places and calculations are in $\mathbf F_3$. By reciprocity on the displayed closed cochain this costs zero in total. The new local terms vanish because $x$ vanishes there. The actual ordered letter differs from the transported $L_t$ only by a multiple of $\tau$, which pairs trivially with $x_e$, and $L_e$ is as in (1). This proves the assertion for general $x$, without requiring its swapped row to be Selmer. In particular a nonzero value set by the second moment in C09/secondary.tex survives the ordered norm.

## 3. The further pairing of the two surface lifts

Work on the terminal scalar, omitting primes. Suppose the indicated $A$ has a Selmer continuation $(\theta,A,A_3)$ on the first elliptic. In the intended dimensions its first rows $d,\tau,\theta$ are all genuine after the norm, so every Selmer two-layer class above $\theta$ is genuine by subtracting a genuine lift and shortening.

I claim, up to a common sign, that
$$
     \langle T_2,Q_2\rangle_{\rm CT}
         =\sum_w\operatorname{inv}_w(d\cup A_{2,3,w}),             \tag{2}
$$
where $A_{2,3,w}$ is the **fourth** coefficient on $e_2$ of $fX_{4,w}$, equivalently the third letter of the shortened second elliptic projection. Continue the local $X_{3,w}$ with $A_{2,w}=0$ through one more layer. Only places with $d\ne0$ matter.

Indeed by adjunction the left side is the negative of $\langle T_3,de\rangle$. To compute the latter it suffices to solve for the fourth $e$ letter of $T_3$ absolutely; the other error is perpendicular to $de$. This letter is
$$
                              -A_3+\xi_z .                         \tag{3}
$$
To verify it, write $w=-\lambda\theta+\lambda^2 m\bmod\lambda^3$ for the $e$ coefficient in the translate of $b^*$ on $C$. The $t$ column on $F$ has $e$ coefficient $\lambda w$. The difference of the two diagonal second digits on $e,e_1$ is $\tau d+d^2/2$. Subtract the differential required for $-A_3$ from that for the fourth $e$ letter. The common carry from the preceding $-\theta$ cancels, and the result is
$$
 d\cup A+(\tau+d)\cup(d\theta)+(\tau d+d^2/2)\cup\theta
                                   +\theta\cup u-m\cup d .
$$
This equals $\partial\xi_z$ by the $J$ action, using $\xi_y=A+d\theta$ and $s=\theta$. Explicitly the four transported lower contributions are $d\cup\xi_y,\theta\cup u,(d^2/2)\cup\theta$ and zero on the $b,z$ axes. The upper contributions are $-m\cup d+(\tau d)\cup\theta+\tau\cup(d\theta)$. Choose consistent balanced lifts of the $\theta$ digit so that the sign change introduces no extra carry.

For the local comparison let $a_3$ be the fourth $h$ coefficient on $J$, and $y_2$ the third $y$ coefficient. The fourth $e_1,e_2,e$ coefficients on $Y$ are respectively
$$
                 a_3+\xi_z,\qquad a_3-y_2,\qquad a_3+y_2 .
$$
The last of these equals $-(a_3+\xi_z)+\xi_z-A_{2,3,w}$. The first differs from the global $A_3$ by a local first Kummer on the first elliptic, annihilated by $d$. To correct the $t$ third digit of $fX_{4,w}$ to $r$, subtract a shortened $T_2$ and add the shortened torsion lift of the remaining multiple of $\tau t$. The fourth $e$ changes only by multiples of $\theta$, annihilated by $d$. Thus comparison of (3) gives exactly (2).

This last sum is unchanged through the ordered norm. For the old $z'$ shifts in the affine matching use the auxiliary dual $(d^2,d)$. Choose a primitive of $\theta\cup(d^2,d)$ in $A^*$ by the same injection as before and add it to the finite old data. Its first coordinate is additive on $N$. The compact calculation of C09/c09norm.tex with this dual, applied to the global tensor and its local frame, gives
$$
                     \sum_w\operatorname{inv}_w(l_w\cup d)=0 ,
$$
where $l_w$ is the extra local $z'$ shift. Indeed the fresh terms vanish by the odd Frobenius and both splittings, and the remaining local prescriptions have only $z'$ shifts besides the frame and coboundaries. This is a calculation on the resulting solution, even though $d$ need not belong to the allowed dual tests for existence. At an old place such a shift is realized by local additive inputs via $w_1,w_2,\lambda F$, and its effect on $A_{2,3,w}$ is precisely the $w_2$ summand up to fixed sign. The $w_1$ summand pairs trivially with $d$ on the first elliptic. The pure $e$ summand pairs trivially by the local odd $de$ condition. The frame preserves the fourth coefficient since the preceding three vanish on this elliptic. The lower coboundaries use lifts perpendicular to $w_2$ as above, and last-layer ambiguities pair trivially by the comparison (2), or by the same projected local isotropy. This proves the claimed invariance of the sum. The three-prime movements use no old shifts at all.

For positive tame ramification in the original reference $A_{2,3,w}=u_2$ from C22/ordered-extra.md. Here $c_2=0$ by inactivity of $\mu$ and the tame formula $r_0(F)=c\mu(F)$ of C09/result.md. Thus $A_2=0$ is available literally and $u_2$ is the unramified free entry. At the remaining $d\ne0$ sites use the unramified reference with zero $c_2,u_2$. The total in (2) is therefore the same free scalar sum as in C22/ordered-extra.md §6. Section 4 checks the fixed terms so that **both** conditions vanish with that same choice.

## 4. Cancellation of the remaining old terms

Return to the notation of C22/ordered-extra.md §§3–7. The reference scalar has $\tau=d$, torsion $u=\mu-d^2$, global third letter $r$. Primes in this section denote the initially prescribed local data before interpolation. At original places with nonzero $d$ use $\alpha=0$. At ordinary and toric tame places the reference choice contributes $0$ or $\theta\cup L$, respectively, by (11) of that note, using $\alpha=-L$ in the latter case. These are exactly the invariants of $\theta\cup L$ in all cases, since $\theta,L$ are proportional at ramification of $d$ and unramified together at the other ordinary places.

At a place with $d=0$ write $x_0=\xi_y^0,\ j=\xi_z^0$ on the reference, and suppose $A'_2=0$, so $A'_1=\xi'_y$. The local contribution of (9) of that note after removing the secondary term $2\theta\cup(r'-r'_w)$ is
$$
        x_0\cup(\mu+u')+A'_1\cup u'-\psi\cup\xi'_z .                \tag{4}
$$
Here and below these expressions are taken modulo coboundaries. For verification, $P=\mu-u'$, $Q=(x_0-A'_1+\psi\theta,\xi'_z-j)$, $B'=(u',\psi)$. The terms involving $Z$ cancel against $U\cup\mathcal D$; one must retain $V=\mu\cup r_0$. Use $\partial j=\theta\cup\mu,\ \partial\xi'_z=\theta\cup u'$ and the differential of $\psi(j-\xi'_z)$. The remaining local Kummer cups are
$$
 \begin{split}
 A'_1\cup u'-(\theta\psi)\cup u'&=\theta\cup r'_w,\\
 (x_0+r_0)\cup\mu&=\theta\cup r .
 \end{split}
$$
Indeed $(u',r'_w)$ and $(\mu,r)$ are the shortened elliptic Kummers, and $x_0+r_0$ is the lower letter of the reference actual $\theta$ point since $d=0$. Substitution gives (4).

At a good split tame marker with $d=\theta=0$ and zero lift this expression is zero by unramifiedness of $x_0,\mu$. At wild $d=\theta=0$ use the zero lift or the private lift with only the lower $y$ coefficient and a final $h$ adjustment. Thus $u'=\xi'_z=0$, and the only cost is $x_0\cup\mu$ from the reference. On every degree divisible by three this invariant is zero by restriction from the rational data (first pass to the positive field if necessary). At the rational wild place for $v_3(a)\ge6,\ d_3=\theta_3=0$, it is zero as well. Indeed $x_0+r_0$ pairs trivially with $\mu$ there by the second displayed identity. Use reciprocity on $r_0\cup\mu$; at tame ramification of $d$ the digit $\mu$ is zero, and at a toric tame site the inertia formula $r_0(I)=kL(I)$ and $k\theta=-\mu$ of C09/result.md give the same invariant as $\theta\cup L$. All other tame terms vanish and $\theta_3=0$. These calculations also apply after extension of these local data.

### The rational wild site at valuation one

Use the rational $T'=9$ choice of C16/additive.md §10 with $s=\theta$, and restrict it as required. Here $d=0$, $\theta$ is nonzero proportional to $\mu$ over the rational completion, and both reference and chosen additive surface conditions are diagonal with the same slope $k=\pm1$. On the reference the first elliptic torsion shortens to the true $(\mu,r)$. Its self-cup gives $[\mu\cup r]=0$. On the surface the $t$ torsion shortens to first $\mu t-\theta e$, so $\theta=-k\mu$. On the new parameter the shortening of $fX'_2$ lies on the same diagonal, hence $u'=\mu$.

Write the third action digits on the reference surface as
$$
                 \begin{pmatrix}r+L&-m\\ m&h_e\end{pmatrix},
           \qquad m=-x_0.
$$
The $t$ column follows from the formula for $g b^*$ and (7) of C22/ordered-extra.md. The other off-diagonal entry follows from unitarity when the first digit vanishes. The shortened Kummers on the two torsions have first and second columns respectively
$$
 \big((\mu,-\theta),(r+L,m)\big),\qquad
 \big((-\theta,\mu),(-m,h_e)\big).
$$
Their self-cups in the metric $(-1,1)$ give
$$
              [m\cup\theta]=[-(r+L)\cup\mu]=[h_e\cup\mu].         \tag{5}
$$
After the scalar change, the third entry $e\to t$ is $x_0-\psi\theta$. The difference of the surface $e$ diagonal third digit and the first elliptic third digit remains $h_e-r$, since their earlier diagonal digits agree.

We need an original first Kummer $V_0$ on $J$ with upper $h$ entry $\psi$. Use the local three-layer Kummers of the first-kernel torsions on $e_1,e_2,e$ of the new $Y$, adding $\lambda(\theta,A'_1)$ on $\beta_1$. Their sum begins
$$
                 \psi Q+\lambda(H'_B Q-\theta R),
             \qquad Q=e_1+e_2+e,\quad R=t-\beta_1 .
$$
Apply $g=\lambda$ and shorten twice, which is possible since $Q=\lambda h,\ R=\lambda b^*$. The result is
$$
              V_0=\psi h+(A'_1+x_0-\psi\theta)b+(h_e-r)z.
$$
For the opposite first Kummer $W_0$ subtract from $X'_2$ the true two-layer lift along $e_2-e_1$ of $\theta$ and shorten once. This axis is available since the two elliptics agree locally. As $e_2-e_1=y-\lambda(h+z)\bmod\lambda^2$, the three needed coefficients of $W_0$ are
$$
               (W_h,W_{b^*},W_z)=(-\theta,\mu,\xi'_z+\theta).
$$
The cup of $W_0,V_0$ is zero. Transport of $h$ contributes $-\theta b$, giving
$$
 \xi'_z\cup\psi \equiv
       \theta\cup(h_e-r)+\mu\cup(A'_1+x_0-\psi\theta)
                                      -(\mu\theta)\cup\psi .
$$
We used $[\theta\cup\psi]=0$ by elliptic isotropy. Inserting this relation in (4), the differential of $\psi\xi'_z$, that of $\mu A'_1$, and finally that of the pointwise product $\mu\theta\psi$, leaves precisely
$$
                         x_0\cup\mu+\theta\cup(h_e-r).
$$
For example $\partial(\mu A'_1)=-\mu\cup A'_1-A'_1\cup\mu
-(\mu\psi)\cup\theta-\psi\cup(\mu\theta)$.
By (5), $\theta=-k\mu$ and $[\mu\cup r]=0$, each of the last two terms has invariant equal to that of $-\theta\cup L$. Their sum has the invariant of $\theta\cup L$, as asserted.

Thus the fixed terms of the ordered comparison total zero by reciprocity on $\theta\cup L$. We may put $u_2=0$ at every positive ramified site, so (2) also vanishes. A possible carry from writing $s+\theta=2\theta$ as $-\theta$ in the local fourth letter of §3 is a multiple of $\theta$, harmless against $d$.

## 5. Consequence for the surface finite group

Assume the additive primary radical on $F$ is $\langle x\rangle$, the odd one modulo torsions is $\langle dt,de\rangle$, and the value of §2 is nonzero. Then $de,x$ are non-genuine. The third lift $T_3$ makes $\langle T_2,x\rangle=0$ by adjunction. The images of the joined primary radicals have even total dimension as in C16/c16end.tex, hence dimension exactly two. Thus $dt$ is genuine, since a multiple of $de$ in its image is excluded by the nonzero secondary value and alternation of the two-layer comparison. More explicitly, a two-layer lift of a genuine class differs from a genuine lift by a first class, annihilated by the primary radical $x$. Consequently the functional on the two-dimensional odd primary quotient given by this secondary pairing is defined independently of its lifts and kills every genuine class.

Now the image of $T_2$ in the additive finite group is killed by $\lambda$, and is divisible by $\lambda$ by $T_3$. It lies in $\langle x\rangle$. By (2) and the nonzero pairing of $Q_2$ with $x$, it too is zero. Both $dt$ and its specified two-layer lift are therefore genuine. The two residual primary classes have chains of length exactly two by the nonzero secondary pairing. This reasoning makes no claim that all odd first classes on $F$ are genuine if additional primary nondegenerate pairs were used.
