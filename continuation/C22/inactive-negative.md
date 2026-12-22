# Inactive ramification by the all-negative profile

This is an alternative to the positive profile of C22/inactive.md. It avoids the problem of projecting extra nondegenerate odd surface classes in the toric case. The key difference from C16/equal.md §§3–6 is to give the second elliptic a **second additive first class**, and use the second moment to pair this class with the otherwise compulsory $d$. The genuine class that matters on this elliptic is then $-\theta$.

## 1. Precise assumptions and first spaces

Use the marked lattices, maps, signed Kummers, prime-product hypothesis, scalar strict injections and final three-primary finiteness of C09/wild.tex, allowing the even prime-to-three fields of C16/additive.md. Assume $n=v_3(a)=1$ or $n\ge6$ divisible by three, $d_3=0$, and the non-elementary case with $d,L$ independent and $\theta\ne0$. Assume every tame ramification of $d$ is sign-split, has $\theta=c d$ with $c\ne0$, and has $\mu=0$ for the cyclotomic digit of C09. Take the all-negative references, with $\tau=-d$ at nonzero $d$, $s=0$, and the local condition (10.1) of C16/additive.md. Thus the actual $e_1$ projection of the three-layer local lift under $f$ is zero. At the other sites use the compatible choices of C16/equal.md §§4–6 and C09/active-wild.md, with any extra markers checked there. Use the restricted interpolation of C22/universal.md §4, the three-prime construction of C22/three-prime.tex, and the negative ordered matching of C16/equal.md. The negative initial $j_0$ adjustment to kill its equation (5) is made **before** interpolation. The terminal norm uses only those old projections, the frozen data and the additional primitives of §3 below.

The scalar subspace input to this argument is
$$
 \begin{array}{c|c|c}
        &\text{odd first classes}&\text{additive first classes}\\ \hline
 E_1,E_2& \langle\tau,d\rangle&\langle\theta,x\rangle\\
 F&\langle \tau t,dt,(\tau+d)e\rangle&
             \text{zero, or a space with zero primary radical}.
 \end{array}                                                       \tag{1}
$$
Here $x$ is independent of $\theta$. If the additive surface space is nonzero assume a final additive identity change with $\Phi(\theta)=0,\Phi(x)=1$ can retain its primary matrix. This is immediate if $\Phi$ kills its scalar components, and the reinforcement of C09/secondary.tex §3 is another option when its local cup conditions hold. C24 gives the graph and field for (1) by its all-negative adaptation of C24/equal.md. For the toric case one uses the rational and degree-nine wild copies with the restricted rational $T=9$ datum plus the split degree-twelve copies, so $N=10+12J$, $k_1-l=5+6J$, $k_F-2k_1=3$, $r_2=4+6J$. The near-root case uses the degree-27 fillers with the bounded index difference prescribed there. Their indices are $k_1=k_2=h,\ k_F-2k_1=3-\dim A_F$, with $A_F$ the additive first space on the surface. No condition on the first elliptic additive primary rank is needed. In the all-negative profile $U_z\subseteq\langle\tau+d\rangle$ since the negative tame copy excludes the ramified $e$ direction.

## 2. The pre-norm comparison

Put
$$
       D_2=(d,u)=B^\dagger X_2,\qquad
       P_2=(d,u-d^2/2)\quad\text{on the second elliptic}.
$$
Then $P_2$ is a Selmer lift. The differential follows from
$\partial u=-\tau\cup d,\ \partial(d^2/2)=-d\cup d$. At ramification of $d$ the first elliptic torsion on $-1$ has lower $-\mu-d^2/2$, and the second elliptic torsion on $1$ has lower $\mu+d^2/2$. After the transfer the difference is $\mu=0$. Any other lower difference belongs to the common local additive line. At nonzero unramified $d$ use the unramified conditions. At $d=0$ the two scalar conditions coincide and the desired lower entries are the same.

Write $r$ for an absolute third continuation of $D_2$. An absolute third continuation of $P_2$ is $r+K$, where
$$
        \partial K=d\cup u+(\tau-d)\cup(d^2/2)
                                +(\tau d-d^2/2)\cup d.             \tag{2}
$$
Indeed the actions have first digits $\tau,\tau-d$ and second digits $\mu+\tau^2/2,\mu+(\tau-d)^2/2$. The common carry of $d$ cancels. These absolute continuations exist by the odd scalar degree-two injection and the local continuations. Fix $r_w$ coming from the prescribed local $B^\dagger X_{3,w}$, and let $R_w$ be any genuine local continuation of $P_2$. Define
$$
                  \mathcal B(x)=
                      \sum_w\operatorname{inv}_w
                             ((K+r_w-R_w)\cup x).                 \tag{3}
$$
This uses the prescribed local third entries, irrespective of whether the global $r$ gives a Selmer class. The expression is independent of $R_w$ by local orthogonality and independent of the global primitive by reciprocity.

Use a C09/identity.tex additive identity change with source $x$ at site 2, extending the columns by the second $d$-moment of C09/secondary.tex. With $v=u'-u=\psi d-P$, the extra column has
$$
          \partial n=-d\cup P-(d^2/2)\cup\psi .
$$
The change in (2) is $d\cup v+\psi\cup(d^2/2)+(\psi d)\cup d$. Thus we can take
$$
                            K'=K+n-\psi d^2/2.                     \tag{4}
$$
At the old places the common frame has $P=cd,\ n=cd^2/2+bd$, and the two local continuations change by
$$
   r'_w=r_w-cu+c^2d/2,\qquad
   R'_w=R_w-c(u-d^2/2)+c^2d/2.
$$
The numerator of (3) consequently changes only by $bd$, annihilated by $x$ since $d$ is an odd first class on both elliptics. Lower coboundaries on $b+b^*,y,z$ have no effect beyond scalar last coboundaries or $\tau$ multiples. At the new sites $D'_2=P'_2=0$, so use zero local continuations. The only new contribution to (3) is the Frobenius reading of $K+n$ at site 2, up to the common tame sign. Here $K$ restricts to a character on the old line kernel by (2).

For completeness the extra moment is independently variable. On an edge fix a sign $\epsilon$, put $\theta_g=0$, and change all three forward symbols at $d_g=0,1,-1$ by one. The old totals and first moments do not change, but the two second moments change by $(\epsilon,1)$, as $\sum d_g^2/2=1$. The two signs give arbitrary changes. The additional self-readings are included in the finite colors of the three-prime construction. This is precisely the second-moment argument of C09/secondary.tex. Thus one may impose
$$
                                  \mathcal B(x)\ne0 .             \tag{5}
$$
It is independent of primary comparisons already fixed by the old Frobenius data and the new residues. All the changes at old sites are full tensor coboundaries on the old fixed data. The new sites have zero two-layer lift, as required in the ordered comparison of C16/equal.md §§4–6.

## 3. Ordered preservation

Here is a direct check of the one extra primitive needed at the norm. Return to the pre-norm notation of §2, putting primes on the ordered data. Set
$$
                     M=K'-K+vd,\qquad C=(\psi,P).
$$
Using $\partial(vd)=-v\cup d-d\cup v-(\psi d)\cup d-\psi\cup d^2$ gives
$$
             \partial M=-v\cup d-\psi\cup(d^2/2)
                                  =C\cup(d^2,d) .
$$
The last cup uses the ordered module $A$ and its dual as in C22/ordered-extra.md. Choose $V$ on $A^*$ with
$$
                            \partial V=(d^2,d)\cup x .
$$
The local obstruction is zero literally where $d=0$, and at nonzero $d$ by $[d\cup x]=0$ and the second-coordinate invariant test. The old injection applies. On the positive group killing $d$ this cochain is a character. Include it in the old exponent-three data before the prime choices. The correction quotient for scalar frame control keeps all those data fixed. Then
$$
                           M\cup x+C\cup V
$$
is closed. At old sites $C=\partial(c,b),\ v=-cd$, so its invariant is that of
$$
                       (K'-K-cd^2/2)\cup x .
$$
In fact $C\cup V\equiv-(cd^2+bd)\cup x$, the $bd$ term is harmless and $-2= -1/2$ in $\mathbf F_3$. At new sites $x=0,\ C=(\psi,0)$, and $V_1$ is additive on the line kernel, hence zero at the odd Frobenius and the two splittings. Thus the old invariant sum is zero by reciprocity.

The ordered global third letter $r'$ is an actual Kummer. At old sites it agrees with $r_w-cu+c^2 d/2$ up to a multiple of $\tau$, which pairs trivially with $x$. Use the second-elliptic frame on $R_w$. At the new sites $x$ vanishes. The preceding calculation identifies the terminal secondary pairing with the previously imposed value
$$
                         \langle P'_2,x\rangle=\mathcal B(x)\ne0
$$
up to the overall sign convention. This argument does not require a third moment or extra prime hypothesis.

## 4. Signed parity and the actual mark

On the terminal scalar write $Y'_2=(-\theta,d\theta-\xi'_y)$ for the second elliptic projection. It is Selmer by the prescribed zero first elliptic projection. The comparison of C16/equal.md §§4–6, C09/active-wild.md and C24/twisted.md yields
$$
                          \langle Y'_2,d\rangle=0                 \tag{6}
$$
after the ordered $d$ point is attained. The calculation of this equality uses only the negative reference local data, the scalar lift, the ordered matching and their torsion corrections. It does not require an active tame place or a third odd elliptic row. The zero-$\mu$ hypothesis here is used in §2 for the new class $P_2$. The local total of (6) at three must use the indicated negative local calculation, not the positive comparison of C22/inactive.md.

The additive primary pairing on the second elliptic vanishes, since it is alternating on the plane $\langle\theta,x\rangle$ and $\theta$ lifts. The odd quotient by torsion is a line. The joined primary image in the finite group therefore has dimension at most three. It has even dimension by the signed parity argument of C16/c16end.tex. The nonzero pairing in §3 forces both $d$ and $x$ to have nonzero image. For $d$, if it were genuine, subtracting a genuine lift would leave only a first class, which pairs trivially with $x$ by the primary radical condition. Hence the image has dimension exactly two, with one dimension in each sign. By adjunction
$\langle P'_2,\theta\rangle=0$ from (6). Thus $\theta$ is genuine. The image of $Y'_2$ itself is now killed by $\lambda$ and lies in the odd first image, spanned by $d$. The map $g$ kills this class, since on the original fivefold $g(d e_2)=dz=-\partial y$.

Use the direct argument of C16/equal.md §3. Choose a length-three global cochain lift of $X'_2$ with $(-w_1^\dagger,B^\dagger)$ projection $(0,D'_3)$, possible by surjectivity of the first residual coordinates. Its $f$-image is a global Selmer cocycle $Y'_3$: the differential is killed by the two specified coordinates, and local comparison uses only the allowed $\tau(t-\beta_1)$ discrepancy and local coboundaries. On $e_1$ it is zero, on $\beta_1$ it is the negative of the actual point continuation, and on $e_2$ its class is the shortened $Y'_2$. On $F$ the odd finite group vanishes. Indeed its additive primary radical is zero, and the odd quotient by torsion is the single class $dt$. Evenness forces zero image of all primary radicals, so $\lambda$ kills the finite group and every odd first class is genuine. Consequently $g[Y'_3]=0$. But $g f=\lambda^2$, so this class is precisely the image of $\eta$. The mark is genuine. In particular this reasoning needs no assertion that the two signed finite groups of the second elliptic vanish.

This implication is conditional on the local and graph input of §1 and the cited negative twisted comparison. It avoids reliance on the odd extra surface directions in the positive toric alternative.
