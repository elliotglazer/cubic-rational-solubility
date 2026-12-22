# C25. Fixed-field primary ranks after inert cuts in the first exceptional row

This treats the first negative commuting row of [C12/exceptions.md](../C12/exceptions.md) (78), the case left by [C12/local.md](../C12/local.md). It uses the initial length-two result of [direct.md](direct.md), [secondary.md](secondary.md), [C12/angular.md](../C12/angular.md). After this initial seed the field is **fixed**. The terminal scalar moves do not preserve the actual elliptic points. They preserve the required first labels, and under explicit additional conditions the primary ranks show that the mixed label is again actual on the **same terminal twist**. The two conjugate elliptic labels require a further argument. Given these, the lower comparison follows from the cuts. The main new point is the compatibility of the three marked rows on all the new tests. The scalar movement and the pencil method are adapted from paper/negativerank.tex, subsections negative:cuts, negative:shadow, negative:perturb and “Maximal ranks at the three parameters”.

## 1. Setup

Take the cyclotomic quadratic extension $K/k$, the full rotation action, $(\epsilon,\delta)=(+,-)$, and $k_{\rm matrix}=1$ by reversing $t$ if needed. We use normalized residual scalar pairings, with norms $1,1$ on the elliptic axes and $(1,-1,1)$ on $e,r,t$ of the mixed threefold. For length two the scalar digit is normalized to be the change by the Kummer character of the scalar up to a fixed unit, the same on all components. Put
$$
 w=e+t,\qquad d=e-t.
$$
Their norms and that of $r$ are all $-1$, and their signs are $-,-,+$. The two elliptic digits and mixed first action in these coordinates are
$$
 \tau+\psi,\quad \tau-\psi,\qquad
 D w=(\tau-\gamma)w,\qquad Dd=(\tau+\gamma)d+b r,\qquad
 Dr=b d+(\tau+\gamma)r .                                           \tag{A1}
$$
Here $b,\psi$ are independent positive scalar characters, $\gamma,\tau$ negative. Write
$$
 x_\pm=c\mp b,\qquad X=c e+\psi r=-c(w+d)+\psi r,\qquad
                      LX=-\psi d+c r .                           \tag{A2}
$$
The character $c$ is negative and independent of $\gamma,\tau$ modulo the fixed characters, in the sense that $c,\tau$ are independent modulo the fixed character space containing $b,\psi,\gamma$. The two elliptic first labels are exchanged with the sign prescribed by (A2), and $X$ has positive sign. Use a seed as above with Selmer representatives $R_\pm,N$ through length two and $p(R_+,R_-,N)=\eta$. The elliptic representatives may initially be actual. We only use their Selmer property here.

Retain the good split probes of [probes.md](probes.md) with scalar inertia nonzero and Frobenius giving each of the three rotation axes separately. On the first two $b=\pm\psi\ne0$, $\gamma=0$, and $c=\mp\tau$ respectively. On the third $b=\psi=c=0$, $\gamma\ne0$ unramified. At all three $\tau$ ramifies. The coefficients in these assertions are local characters. The local Kummer on each component is the image of its indicated first digit on constant vectors. In fact the scalar inertia fixes precisely the first kernel in primary torsion, leaving no divisions of a nonzero such vector locally. The local Kummer comes entirely from torsion away from three, and evaluation on inertia is injective.

Take $S$ to include the archimedean places, places over three, all bad places and supports, those of the chosen compatible seed cochains and the probes. Denote the positive scalar space unramified off $S$ by $H_S^+$. All cuts and later changes are locally cubes at the previous places. Over $K$ the sign convention for a character is its conjugation action as an $\mathbf F_3$-valued function, so a scalar Kummer of an element of $k$ is negative.

## 2. Inert cuts with a specified old second letter

Write $N_t$ for the bottom $t$-coordinate of the seed $N$ in a signed splitting modulo $\lambda^2$, where the coefficient ring has characteristic three. It has additive sign. In the original $e,r,t$ basis
$$
                        \partial N_t=\gamma\cup c+b\cup\psi.        \tag{A3}
$$
Indeed $D e=\tau e-b r-\gamma t$, and $D r=b e+(\tau+\gamma)r-b t$. In particular (A3) is independent of the scalar. On a group killing $b,\psi,\gamma,c$ this second coordinate is independent of the splitting.

Choose good inert primes with Frobenius over $K$ killing $b,\psi$ and with prescribed readings on $H_S^+/\langle b,\psi\rangle$. Also require
$$
                            N_t(\mathrm{Fr}_K)=0 .                  \tag{A4}
$$
To justify this, take a finite quotient carrying the data and their conjugates, a three-group over the positive field, with an order-two lift $s$ of conjugation. Choose a positive element $g$ giving half the desired positive readings, zero on $b,\psi$, and zero on the odd inputs to (A3). Independence of the two sign spaces permits this. Then $(gs)^2$ gives the desired positive readings and kills all odd characters. Adjust $g$ by an old positive commutator. The commutator has zero character readings and (A3) gives any value of $N_t$ on it by independence of $\gamma,c$, taking both $b,\psi$ zero on the two factors. The square gains twice this value since the indicated letter is additive on the joint kernel, with positive sign. This proves the assertion by Chebotarev. We use signed representatives of the seed as in direct.md §2. The two chosen adjustments do not require any joint condition on the full third digits.

Take opposite pairs of such readings spanning the dual of the quotient, and an additional inert prime $p_0$ with all readings zero and (A4). Insert scalar ramification of residue one at each, by a single negative scalar character locally zero on $S$ and unramified elsewhere. Poitou–Tate tests are precisely the additive $S$-characters, since at a tame inert prime the additive local group is unramified and the negative local group is detected by inertia. The opposite readings and the zero reading give the required sums. In particular the private inertia $\delta_0$ at $p_0$ is normalized by $\tau(\delta_0)=1$ on the new twist. We henceforth write $\tau,D$ for the current twist. All fixed old characters have zero inertia there.

At every inserted place $b,\psi,\gamma,c$ vanish locally, and the positive local kernel representations are constant with scalar first digit $\tau$. The new first Kummer conditions on all components are the line $\langle\tau\rangle$ on each coordinate. Thus the old $x_\pm,X$ are Selmer, and the common first condition holds, using the zero local mark at these places. The additive parts of **all** scalar coordinates of these Selmer groups must vanish locally at every inserted prime. For the two elliptics this follows even though a single elliptic is not defined over the base, because the two local scalar graphs agree and have negative sign there. Hence the additive parts are everywhere unramified outside $S$ and the cuts imply they lie in
$$
                              A=\langle b,\psi\rangle .             \tag{A5}
$$
The same proof gives $(S_\Sigma)^+\subseteq A$ for the local scalar sum of [C12/gluing.md](../C12/gluing.md). This is enough for the lower comparison once all three labels are actual.

## 3. First spaces and a simultaneous compatibility identity

Write $S_E$ for the first space on the plus elliptic, $S_W^\pm$ for the two mixed spaces, and $U$ for the appropriate first torsion Kummers. Set
$$
 E=\{y\text{ negative}: y\in S_E\},\qquad
 V=\{(y,z)\text{ negative}: y e+z t\in S_W^+\}.
$$
A pure negative $y\in E$ is also on the other elliptic by conjugation. By (A5) the full first space on the plus elliptic is
$$
                  S_E=\langle\tau+\psi,x_+\rangle\oplus E .
$$
Indeed the two displayed classes have independent additive projections. Similarly $S_W^+=U^++\langle X\rangle+V$, since $De$ and $X$ have the independent $r$-coordinates $-b,\psi$. Here $U^+\cap V=\langle(\tau-\gamma)w\rangle$ using the vector notation for $V$, with $U^+=D\langle e,t\rangle$. On the negative mixed side a class has form $a_e e+a_t t+u r$ with $a_e,a_t\in A$, $u$ negative. At the first two axis probes its $e,t$ coordinates are unramified, so its local class comes from a multiple of $Dr$. Thus $a_t=-a_e$ globally, by the two independent readings on $A$. We obtain $a_e d+u r$, with torsion generated by $Dr$.

Let $\mathfrak b_E,\mathfrak b_W$ be the two normalized primary pairings. There is a single scalar linear functional on
$$
                         E+\mathrm{pr}_e V+\langle c,\tau-\gamma\rangle
$$
whose restrictions are
$$
 y\longmapsto \mathfrak b_E(x_+,y),\qquad
 y\longmapsto\mathfrak b_W(X,ye+zt),\qquad
                         c,\tau-\gamma\longmapsto0 .               \tag{A6}
$$
We prove all the relations including possible overlaps. The direction $(\tau-\gamma)w$ is torsion. On the first two axis probes a pure odd $y\in E$ is zero. Indeed in the two conjugate components it must be on both lines $\tau\pm\psi$, which intersect in zero there. Thus $E\cap\langle c,\tau-\gamma\rangle=0$ by the two slopes. It remains to consider $(y,z)\in V$ with $y=y_E+a c$, $y_E\in E$, having already subtracted any multiple of $(\tau-\gamma)w$. Test the three marked classes simultaneously against
$$
                  (y_E+a x_+,\,y_E+a x_-,\,ye+zt).
$$
The elliptic pairing terms are equal by conjugation, since the scalar signs of both entries change together. Their sum is $2\mathfrak b_E(x_+,y_E)$. The contracted cup of the three upper classes with this tuple is
$$
                3c\cup y_E+3a c\cup c+2a b\cup b
                          =\partial(a b^2/2),
$$
where $b^2$ denotes the pointwise square. In particular its displayed primitive vanishes at every new place.

Use the old $R_+,R_-,N$ as **cochains** in the current twist with their same upper entries. Their differentials on the new action are the scalar change $\xi$ cupped with the corresponding uppers. Consequently a contracted global primitive is $-\xi\cup(a b^2/2)$ by the cochain product rule. At old places choose the old actual local lifts under the local twist identification. Any difference of scalar frames adds only the contracted upper cup times a constant and has zero invariant by the displayed identity. At good places outside all the old and new sites the comparison is unramified. At each inserted inert place use zero local lifts of the three uppers. The global primitive there vanishes. In the remaining bottom cup the coefficient of $y_E$ is zero by $p(R_+,R_-,N)=\eta$ and (12), since the three uppers and $\eta$ are literally zero locally. The coefficient of $z$ is the old unramified $N_t$, zero by (A4). Thus the sum of the three pairings is zero by the ordinary local formula for the primary pairing, giving (A6) since $2=-1$. This computes the relation on every final test present after the cuts. It does not presume these tests descend from the seed.

## 4. Removing both marked rows by one split perturbation

Gauge by subtracting the unique torsion Kummer giving the same inertia at $\delta_0$ on each component. The elliptic representative of $y\in E$ becomes $y-j(\tau+\psi)$ with $j=y(\delta_0)$. For a pure vector $y e+z t\in V$ put $Y_w=-y-z,\ Y_d=-y+z$, so $Y_w+Y_d=y$. With $j=Y_w(\delta_0),\ l=Y_d(\delta_0)$ its gauged vector in order $w,d,r$ is
$$
                (Y_w-j(\tau-\gamma),\ Y_d-l(\tau+\gamma),\ -l b).
$$
The marked $x_\pm,X$ are already gauged. On negative mixed classes the analogous operation subtracts a multiple of $Dr$.

At a new **split** place use on the old scalar characters Frobenius with the readings of $\delta_0$, modified by products of positive commutators. Insert one unit of scalar ramification there, locally trivial at the earlier places. The Poitou–Tate tests are additive characters unramified off the earlier places and so vanish on $\delta_0$, because it was inert inertia. All old gauged representatives vanish at the new place. The new local graphs have scalar first digit $\tau_{\rm old}+\xi$, with $\tau_{\rm old}$ unramified of reading one. For any additive scalar coordinate reciprocity with $\xi$ requires it to lie on $\langle\xi\rangle$ there, hence to vanish. For an odd coordinate subtract $\xi$ times its residue, getting an old class, and conversely the new residue must equal the old Frobenius reading. This proves the gauged spaces are unchanged, including (A5) and the assertion about $S_\Sigma^+$. In applying the argument to individual elliptic coordinates decompose a scalar into its two sign parts using the common graphs at both conjugate places. At the earlier sites the subtracted $\xi$ vanishes.

On these unchanged gauged spaces any alternating functional $F$ on the odd character span and $B$ on $A$ gives a simultaneous change of pairings by contraction of their coordinate wedges with $F+B$. Use the positive commutator calculation of paper/negativerank.tex, negative:perturb. Explicitly the two conjugate contributions to a primitive of a contracted cup retain exactly the two same-sign wedges. The merged primitive is additive under the sign involution on the joint kernel and its unaltered reading on $\delta_0$ is zero there, since both gauged arguments vanish at $\delta_0$ and additive characters of inert tame inertia are zero. Equivalently restrict to the local inert group, where both gauged arguments vanish since the local scalar line is detected by inertia. Then the primitive is an ordinary additive character there. Products of positive commutators give all exterior evaluations on the independent scalar classes with the same nonzero factor two. This applies to the normalized elliptic pairing over $K$ using its conjugate presentation on the other component. One requires primitives only for the actual contracted cups, whose cohomology classes vanish by local isotropy and Brauer injection.

Extend the negative of the functional in (A6) arbitrarily to the odd character span, calling it $\phi$. Choose $F(c,y)=\phi(y)$ for all $y$ and
$$
                         B(b,\psi)=\phi(\gamma)=\phi(\tau).
$$
This is possible since $\phi(c)=0$, $\phi(\tau-\gamma)=0$. On the plus elliptic the row change on a gauged $y$ is
$$
                 \phi(y)-j\big(\phi(\tau)-B(b,\psi)\big)=\phi(y).
$$
For the mixed marked row the change is
$$
         \phi(y)-j\phi(\tau-\gamma)-l\big(\phi(\tau+\gamma)+B(b,\psi)\big)
                            =\phi(y).
$$
Thus both marked rows vanish simultaneously on the new scalar. The minus elliptic follows by conjugation. This step imposes no residual rank or local commutant exclusion.

## 5. A rank theorem with explicit residual tests

Use the gauged first spaces after §4. Let $U_0$ be the span of all their negative scalar coordinates together with $c,\gamma$, so all these characters have zero $\delta_0$ reading. Put $\bar U=U_0/\langle c\rangle$. Work with three old spaces
$$
 E,\qquad R=S_W^-/U^-,\qquad T=V/\langle(\tau-\gamma)w\rangle .
$$
Their representatives are the gauged ones in §4. In particular $T$ is a complement to the mark in the gauged positive mixed space. Write their dimensions as $e_0,r_0,t_0$. Define projections to $\bar U$ on $E$ by the odd scalar coordinate, on $R$ by the $r$ coordinate, and to $\bar U\oplus\bar U$ on $T$ by the $w,d$ coordinates. Take the quotients on these coordinates after gauging.

Assume
$$
       c w\notin S_W^+,\qquad LX\notin S_W^- .                      \tag{A7}
$$
Then all three projections are injective. On $E$ a kernel vector before gauging must have $y=j\tau+a c$, impossible except zero by the two axis probes. On $R$ the gauged element has form $a d+h c r$, with $a\in A$. At both axis probes it must be a multiple of $Dr$, forcing $a=-h\psi$ at both and hence globally. This is exactly $h LX$. For $T$ write the original pure coordinates as $Y_w,Y_d$. A kernel element requires $Y_d=l(\tau+\gamma)+a c$. At the two first axes a pure odd $w,d$ class has zero $d$ coordinate, since the $r$ coordinate of a local torsion graph with zero $r$-inertia is $b$ times the $d$ inertia there, and $b\ne0$. This forces $l=a=0$ by the two slopes. What remains after gauging is a multiple of $c w$. These tests are exact for injectivity, since both excluded classes are already gauged.

Set $p\in\{0,1\}$ equal to $e_0\bmod2$. We impose the parity and subspace conditions
$$
                r_0\equiv e_0\pmod2,\qquad t_0\equiv0\pmod2 .        \tag{A8}
$$
If $T$ in $\bar U\oplus\bar U$ is the direct sum of its two pure coordinate parts and each pure part has dimension of parity $1-p$, require a nonzero old pairing between those two pure parts. Otherwise there is no extra subspace condition. In this last test one may use the pairing on gauged representatives modulo $X$, well-defined by §4.

**Conditional conclusion.** Under (A7), (A8) and the indicated subspace condition, we can choose one further twist over this fixed field, preserving the labels as first Selmer and (A5), for which the primary radicals modulo torsion are exactly
$$
              \langle x_+\rangle,\quad\langle x_-\rangle,\quad
                       R_W^+=\langle X\rangle,\quad R_W^-=0 .        \tag{A9}
$$
Here the last two symbols denote the signed radicals modulo torsion on $W$. With finite mixed three-primary Sha over $K$, the result implies the mixed Kummer assertion. For the additional elliptic requirement see §7 below.

## 6. Proof of the rank assertion

Insert successively good inert primes, each with Frobenius an order-two lift times a product of positive commutators. The first readings on the old characters over $K$ all vanish, including $\tau$. All required additive ray conditions for a new scalar multiplier vanish. Insert one unit of scalar ramification by a negative character $\beta_j$, locally trivial at all preceding places. The additive scalar bound (A5) is retained. On each coordinate the new local graph is precisely the odd line. The gauged first spaces retain their old representatives, and acquire just the following independent new generators at this step:
$$
            \beta_j\text{ on }E,\quad \beta_j r\text{ on }R,
                 \quad \beta_j w,\ \beta_j d\text{ on }T .
$$
Indeed subtract those generators times the inertia readings to recover an old class, preserving the fixed gauge. Conversely these additions are locally admissible everywhere. On the full first groups this statement uses the gauged complement to the *current* torsion. The new torsion is the old torsion plus the corresponding newly inserted vector.

The same primary variation calculation as in §4 gives on old entries arbitrary wedge contractions $F_j$ of the old odd characters, with zero additive contraction. At the inert place one uses the square of the chosen negative Frobenius. Its two commutator contributions sum on same-sign wedges and cancel on opposite signs. The bare order-two lift and its square give no primitive reading. The multiplier contributes a fixed nonzero factor, absorbed in the choices of $F_j$. Choose $F_j(c,-)=0$ at every step. Relative to an old class $Y$ and a new coordinate $\beta_j m$ the new pairing is then
$$
              -F_j\big(Y\wedge D_{\rm old}m\big),                  \tag{A10}
$$
with residual norm contraction and using the old elliptic torsion in the elliptic case. This follows by pairing against the new torsion $D_{\rm old}m+\beta_j m$. The two marked rows remain zero. In a single new mixed pair the $w,d$ entries have zero mutual pairing, since their old torsions are in orthogonal coordinate blocks in (A1) and the corresponding old torsion pairing was zero.

After all insertions make one split perturbation as in §4, again with zero additive contraction and annihilating $c$. In describing the resulting matrices divide the mixed pairing by $-1$ to use unit coordinate norms throughout. Give the systems the parameters
$$
             z_E=0,\qquad z_w=-1,\qquad z_d=z_r=1.
$$
The final split perturbation can cancel the sum of all old-old changes on the earlier scalar space and adjust freely the common scalar part of every cross entry. More explicitly, in (A10) the old torsion has active odd coordinate $\tau_{\rm old}+z\gamma$ on the corresponding axis, including the case $z=0$, and no other odd coordinate. Changes at later insertions on that old-new pair all have the common scalar form. Use the split perturbation on the independent characters $\beta_j$ and $U_0$ to cancel these later terms and the common $\tau_{\rm old}$ term, replacing their sum by any $u_j$ on $\bar U$. The coefficient $v_j=-F_j(-,\gamma)$ of $z$ can be assigned on $\bar U$ subject to $v_j(\gamma)=0$, and independently on each earlier $\beta_i$, since $\gamma,c$ are independent and each $\beta_i$ has private inertia. In particular one can and will use $v_j|_{\bar U}=0$. Its free values on earlier auxiliaries supply the linear coefficient of the auxiliary alternating matrix. Independence of the $\beta_j$ modulo $U_0$ follows successively from their new inertias.

We have thus produced auxiliary blocks with matrix $A_0+zA_1$ for arbitrary alternating matrices $A_0,A_1$, and old-to-new columns given by the same arbitrary $u_j$ on each corresponding projected coordinate. On $T$ these are separate columns on its $w,d$ projections. The auxiliary blocks there are the two copies evaluated at $-1,1$, with zero mutual entries. The old block on $T$ need not split along these coordinates.

Reserve $p$ of the auxiliary indices with initial zero old cross columns. Use additional indices in groups of six, with a block of three pairs
$$
  \begin{pmatrix}0&M(z)\\-M(z)^{\mathsf t}&0\end{pmatrix},\qquad
  M(z)=\begin{pmatrix}1&-f_1(z)&0\\0&1&-f_2(z)\\0&0&1\end{pmatrix}.
$$
Here $f_1,f_2$ are affine and their product can be the indicator of any specified member of $\{0,1,-1\}$ on that set. Connect the first column of the second half and the last of the first half to any two scalar functionals on $\bar U\oplus\mathbf F_3^p$, using constant auxiliary entries for a reserved coordinate. The inverse block entry is up to sign $(M^{-1})_{13}=f_1 f_2$. Eliminating the block therefore adds their wedge only at the specified parameter. All these blocks are nonsingular. Repeating with disjoint groups gives three independently chosen alternating forms $B_0,B_-,B_+$ on $U'=\bar U\oplus\mathbf F_3^p$, the first on the extended $E$, the last on the extended $R$, and $B_-\oplus B_+$ on the extended $T$. Only the original old blocks remain in addition. A fixed number of groups suffices by counting a basis of exterior products. Coefficients can be set to zero if unused.

For $E$ any desired alternating form can be added by extension from its embedded subspace of $U'$. The extended space has even dimension by the choice of $p$. The same holds separately for $R$ by (A8). For the extended $T'\subset U'\oplus U'$ we justify the additional test in §5. Write $T'=P\oplus Q\oplus D$ with $P,Q$ its pure coordinate pieces and $D$ any complement. Each projection on $D$ is injective modulo the corresponding pure piece. Thus the two ambient alternating forms can freely prescribe every entry of a form on $T'$ except the $P,Q$ cross entries, which stay at their old values. If $D\ne0$, pair an odd pure piece with a vector of $D$ whenever needed. If both pure pieces are odd then $D$ is even and has room for two such vectors. If both are even no such pair is needed. The remaining pieces can be paired internally. If $D=0$ the same argument works for even pure dimensions, and for two odd dimensions use one nonzero old cross entry as a pivot and pair the remaining vectors internally. For exactness in the presence of the other fixed cross entries, these choices specify a Pfaffian monomial with nonzero coefficient: all chosen free pairs are distinct variables, and at most one fixed cross pair remains. Hence the Pfaffian is a nonzero polynomial, of individual degree at most one in each free entry. It is nonzero for some assignment over $\mathbf F_3$. This proves individual attainability on $T'$ under the test stated in §5.

Finally the two Pfaffians on $R$ and $T'$ are individually nonzero as polynomials in the independent upper triangular entries of $B_+,B_-$. Varying one entry makes a decomposable alternating change even after restriction, so each Pfaffian has degree at most one in it. Their product is nonzero of individual degree at most two and therefore nonzero at some point over $\mathbf F_3$. This gives both ranks at once. Since $B_0$ is independent, the elliptic rank holds simultaneously. All the moves retained the two marked rows. This proves (A9).

## 7. Lower comparison and scope

For the mixed factor over $K$, the primary radical modulo genuine Kummers has even dimension under finite three-primary Sha. This follows by perfect alternating duality and the two signed adjoint maps $\lambda$ as in [C12/gluing.md](../C12/gluing.md) §3. Thus (A9) makes $X$ actual.

For one elliptic over $K$ the two signs are generally exchanged with the other elliptic. A primary radical of dimension one modulo torsion does **not** suffice by this argument to make $x_+$ actual. A finite $\mathcal O/\lambda^2$ carries a perfect alternating pairing with $\lambda^\dagger=-\lambda$ by pairing its basis $1,\lambda$ symplectically. This has a one-dimensional radical at the first level. Taking the conjugate copy preserves the required exchanged symmetry. The example is a finite-module obstruction and does not claim geometric realization. Under finite elliptic three-primary Sha it would suffice to know one nontorsion point on the plus elliptic over the **terminal** field and twist. Its first Kummer modulo torsion would account for the entire radical, and conjugation would give the other elliptic.

If both elliptic marked first classes are also known genuine on this terminal scalar, the comparison (13) of [C12/gluing.md](../C12/gluing.md) follows by taking $a=0$. Indeed the common first condition was retained locally, so the discrepancy of any actual second choices belongs to $S_\Sigma$. Its scalar class modulo actual contractions can be averaged to positive sign. By the cuts (A5) this is a combination of $b,\psi$, and these are actual contractions by the two elliptic points and elliptic torsions. This proves the lower comparison. Obtaining the genuine elliptic classes and verifying (A7), (A8) and the subspace condition on the same construction are additional requirements.
