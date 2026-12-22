# Audit of the two last readings in the additive tangent construction

I use [the tangent construction](../C09/tangent.md), [V2, V3 and V12](../C09/wild.tex) and [A1 and A7](../C09/additive.tex). I check the simultaneous comparison independently below. This is a sufficient condition, without any rank, prime-producing or finiteness hypothesis. I have not shown existence of a suitable final specialization in general.

Let $a\in\mathbf Q^\times\setminus\{\pm3\}$ and use the rational additive pencil. Work in the non-elementary range of A7, so $d,\mathscr L$ are independent, $\theta\ne0$, and the cyclotomic involution gives opposite signs for $\theta$ and $d,\mathscr L$. Write $K=\mathbf Q(\zeta)$, $D=2a(a^2+27)$, $H=a^2+27$, $h_0=(a^2-9)/H$, $\Theta=(a+3\ell)/(a-3\ell)$, $d=\epsilon\kappa(D)$, $\mathscr L=-\epsilon\kappa(h_0)$, $\theta=\nu\kappa(\Theta)$. Here $\ell^2=-3$, $\zeta=(-1+\ell)/2$, and the signs $\epsilon,\nu$ are the V2 choices. The argument takes place on $K(v)$ and then the indicated finite cover, before specializing. It applies to all the rational valuations of A1, using the geometric specializations in V3 and V4 as in A7.

## 1. Precision and signs

Use the actual signed lifts at the end of V3. In particular $t=\lambda b^*+\beta_1$, $e$ and all elliptic unit vectors have additive residual sign and sign-compatible lifts in $\chi T_3Y$. On the positive group, in the $t,e$ order, write the surface matrix as $R$. If $R_B$ is the first elliptic multiplier, the identities of V2 imply
$$
 R_{tt}-R_B=\lambda^2 u_{\rm mat},\qquad
 u_{\rm mat}=\lambda\mathscr L+O(\lambda^2),\qquad
 R_{et}=-\lambda^2\theta+O(\lambda^3),\qquad
 R_{te}=O(\lambda^2).
$$
The first diagonal digits are $\tau,\tau+d$, respectively. Thus $R_{tt}$ and $R_B$ agree modulo $\lambda^3$, including carries. The symbols in these formulas denote the matrix of each group element separately.

Choose complex conjugation $c$ in the decomposition group at $v=\infty$, for example by expanding over the real parameter $1/v$. Thus $\delta^3=D$ may have real root $\delta$ fixed by $c$. The frame at infinity obtained by dividing $A,M$ by $M$ is defined over the rational base and preserves the signs. One can use full signed Kummer representatives vanishing on $c$, by averaging divisions since 2 is invertible on these kernels. A choice of continuous cochains through length four suffices. Take integer lifts of digits in $\{0,1,-1\}$ so that signs are respected exactly.

For either odd first Kummer, any change between such representatives is the coboundary of a vector fixed by $c$ in the odd-top system. Its upper coordinate is zero, since $c$ acts by $-1$ there. The vector starts at $\lambda$ and its second coordinate is unrestricted. Hence, on the positive group, the coboundary has zero middle digit and third coordinates $\tau b_t,(\tau+d)b_e$ on the surface, or $\tau b$ on the elliptic, for constants $b_i\in\mathbf F_3$. This also works at infinity with the specified $c$. A change between normalized representatives of the additive upper on the second elliptic changes its lower by a multiple of $\tau-d$. These are precisely the ambiguities needed here. No sign convention is needed for the later local cup at the divisor $L+N=0$. Use the restrictions of the already fixed representatives, without renormalizing individually there.

Let $P,R,Q'$ be the second-family points of the tangent construction, oriented as there. Directly $Y(P)=D A^3$, and for $R$ the two readings of the divisor before adjustment are $[T]-[D],0$. Indeed the $z$ norm is $4\alpha^2g/b$ with $4\alpha^2/b$ a cube, and division by $T^2$ accounts for the pair of poles. The ratio of the two other norms is a cube. The $z$ reading of $P_0-P_\infty$ is $[r_1r_2/T^2]=[T]$, so use $P_0-P_\infty-R$, up to orientation. The orientation is fixed by the required upper $dt$. Write the actual Kummers in compatible frames as
$$
  (d,u_P,r_P,\ldots),\qquad
  (dt,u_R t+\rho e,r_Rt+E_R e,\ldots).
$$
At infinity $T\sim D^2$, $P$ specializes to the fixed torsion $(0,0)$, and both curve points specialize to $P_0$. The two oriented specializations are the negative torsions relative to the $B,t$ generators, since $\tau=-d\ne0$ there. Taking the cocycles of a fixed torsion via $(R-1)/\lambda$ on its lift, the displayed coefficient identities give
$$
 u_R-u_P=0,\qquad \rho=\theta,\qquad
 r_R-r_P\equiv-\mathscr L\pmod{\langle d\rangle}
$$
there. A fixed change of Tate generator congruent to 1 modulo $\lambda^2$ has the allowed last ambiguity. The signed generators on the two copies of $E_1$ agree up to a rational 3-adic unit and residual orientation.

## 2. Separating the two lower surface letters

Write $\Lambda=\zeta N+\zeta^2L$ as in the second family, $\chi_0=\bar\Lambda/\Lambda$, $\phi=\chi_0/\Theta$, $\vartheta=\nu\kappa(\chi_0)$. The three factors of $S$ have distinct simple roots and each root field over $K$ has degree three, since $(A/M)^3=D$ there. Away from these factors the twist has good reduction in the parameter direction, after the rational rescaling at infinity. Each actual Kummer restricts to zero on inertia, because the points extend by properness and the finite division schemes are étale in characteristic zero. The cocycle equations give
$$
 \partial(u_R-u_P)=\partial\rho=0,\quad
 \partial(r_R-r_P)=-\tau\cup(u_R-u_P),\quad
 \partial E_R=-(\tau+d)\cup\rho+\theta\cup d .
$$
In the third formula the common upper carries cancel, and there are no upper $e$ carries in the fourth. By unique factorization, an additive character unramified off these three factors is a constant plus a multiple of $\kappa(\phi)$, since its Kummer argument has inverse conjugate class. An odd character with this support is a constant plus multiples of $\tau$ and $\epsilon\kappa(B(v))$ where $B(v)=\Lambda\bar\Lambda/(H p^4)$.

At $L+N=0$ the residue field over $K$ is $K(\delta)$, so $d=0$, $\chi_0=-1$ is a cube, and $\theta$ is nonzero unramified. The two additive characters are unramified there by the preceding description. Since $\tau$ has nonzero valuation, the residues of the last two cups imply $u_R-u_P=0$ and $\rho=0$ on this local group. Together with infinity this gives globally
$$
                 u_R=u_P,\qquad \rho=\vartheta .
$$
In particular $\Delta_t=r_R-r_P$ is an odd character.

At the same divisor $d=\rho=0$ literally on the positive local group. Shorten both actual four-layer cocycles by one $\lambda$. Their common top is now $u_P$ on the $t$ coordinate, and the shortened surface upper has zero $e$ entry. Subtraction of their third $t$ equations cancels that top's carries as well as the common second action on it. The first off-diagonal digit is zero, so the only term is $-\tau\cup\Delta_t$. Hence $\Delta_t$ is a multiple of $\tau$ locally, by subtracting its valuation part and using the residue map. This step needs no global identity on fourth digits. The specialization at infinity now makes
$$
             \Delta_t\equiv-\mathscr L+j\epsilon\kappa(B(v))
                                  \pmod{\langle\tau,d\rangle}.
$$
At $L+N=0$, $B(v)$ has class $h_0^{-1}$ since $p/D$ is a cube, $\Lambda\bar\Lambda=27(a^2-9)^2H^2$ and $D$ is a cube there. Independence of $\mathscr L,d$ implies $j=1$. In particular using fourth precision here is valid despite the third action digits differing on the original lattices.


## 3. The other coefficient and the degree-seven curve

Take the two letters $(-\rho,A_Q)$ of the anti-invariant point on $E(T/D)$. Its ordinate is $\Lambda^2\bar\Lambda$ up to a sign, so the top can be oriented this way. With pointwise product $d\theta$, let
$$
       \mathcal D=E_R+A_Q+d\theta .
$$
Adding the previous differential, $(\tau-d)\cup\rho$ and $-d\cup\theta-\theta\cup d$ yields $\partial\mathcal D=d\cup(\rho-\theta)$.

For $C=D(3+a\ell)/(a^2-9)^2$, the three functions $F_i=(v-\zeta^i\delta C)/(v-\zeta^i\delta\bar C)$ have product $\phi$. The permutation cocycle of their cube roots is
$g s_{i-\kappa(D)(g)}=\zeta^{f_i(g)}s_i$. Then
$$
          \partial\left(\sum i f_i\right)=-\kappa(D)\cup\kappa(\phi).
$$
Indeed the second summand in the product cocycle carries weight $i+\kappa(D)(g)$ after reindexing. The roots can be paired by $c s_i=s_{-i}^{-1}$. At zero the product of a root and its conjugate is fixed in $\mu_3$ and is one. Thus $P_*=\sum i f_i$ is odd, and $\mathcal D+\epsilon\nu P_*$ is an odd character with the support from Section 2.

Put
$$
 A_0=ax+3,\qquad A_1=(a+3)x-3(a-1),\qquad A_2=(3-a)x-3(a+1),
 \qquad H_a=ax(x^2-9)+27(x^2-1).
$$
On the curve $v^3=A_0A_1A_2/(p^2(x^2-1))$, the radical $\phi$ is the cube of $(x-\ell)/(x+\ell)$. The elementary substitution gives
$$
 T\sim D^2a^2H_a,\qquad
 h_0B(v)\sim 2D(x^2-1),\qquad
 \Delta_t\equiv\epsilon\kappa(2(x^2-1))\pmod{\langle\tau,d\rangle}.
$$
Here $\sim$ denotes equality modulo cubes. The leading signs in $T$ are immaterial. The simple zeros of $v^3$ as a function of $x$ ensure this curve is geometrically integral and introduces no new constants.

For the cyclic primitive put $k'=(x+\ell)/(x-\ell)$, $t'=\delta/v$, $\sigma\delta=\zeta\delta$, $a_i'=\bar C-k'\zeta^i C$, $b_i'=1-k'\zeta^i$. With $b'=a_0'/b_1'$, $c'=a_0'a_1'/(b_1'b_2')$ we have
$$
 U=1+b't'+c'(t')^2,\qquad
 (1-\bar C t')U=k'(1-Ct')\sigma U .
$$
Comparison of coefficients reduces to $b'b_1'=a_0'$, $c'b_2'=b'a_1'$, $c'a_2'(t')^3=b_0'$. On the group killing $d$ this gives $P_*=\kappa(NU)$, since the weighted product of the three ratios of consecutive conjugates is $NU/U^3$ times a cube. Lifting back costs at most a multiple of $d$ since $P_*$ is a character on this cover. The norm
$$
        1+(t')^3(b')^3+(t')^6(c')^3-3(t')^3 b'c'
$$
has denominator $a_1'(a_2')^2(b_1')^2 b_2'$ and numerator a nonzero constant times $(k')^3$. One can see this by taking orders on the three branches at $k'=0,\infty$. At zero $t'$ tends to $\zeta^j/\bar C$ for $j=0,1,2$, and $U$ has orders $0,2,1$ from the displayed identity. At infinity the corresponding values are $\zeta^j/C$ and the orders are $0,1,2$. The numerator degree is at most six after clearing denominators. Removing constants and cubes from the denominator leaves
$$
           P_*\equiv\kappa(W),\qquad W=\frac{A_2(x+1)}{A_1(x-1)}
$$
modulo constants. This verifies the direction of the ratio. It follows that $\mathcal D+\epsilon\nu\kappa(W)$ is an odd constant plus multiples of $\tau$ and $\epsilon\kappa(h_0B(v))$. Projecting to odd sign is legitimate since the other terms already have that sign.

At $H_a=0$, $v^3=-216/p^2$ of class $D$, and $\phi=-1/\Theta$. The residue field on the cover is $K(\delta,\sqrt[3]\Theta)$ since the two equations each give one independent radical. Both can be read off from $v,x$. The local $\tau$ still has valuation one since the parameter change at $L+N=0$ is étale there. All of $d,\rho,\theta$ vanish literally. On the surface the shortened upper after removing zero top is $(u_P,0)$, with second $e$ entry $E_R$. In its third $e$ equation the second action from $t$ is $-\theta=0$, so $[\tau\cup E_R]=0$. The elliptic upper is zero and its next equation gives $[\tau\cup A_Q]=0$. Thus $\mathcal D$ lies on $\tau$ locally. Both $W$ and $h_0B$ are cubes there. Indeed substitution of $a=-27(x^2-1)/(x(x^2-9))$ gives $W=((x+3)/(x-3))^3$, and the previous evaluation of $B$ applies. The odd constant therefore restricts to zero on this residue field and belongs to $\langle d\rangle$, proving
$$
       \mathcal D\equiv-\epsilon\nu\kappa(W)\pmod{
                   \langle\tau,d,\epsilon\kappa(2(x^2-1))\rangle}.
$$

## 4. The return and scope of the conclusion

On the positive group the actual length-three tuple on $Y^\chi$ has coordinates
$$
 0,\quad \lambda(-\theta+\lambda A_Q),\quad
 -(d+\lambda u_P+\lambda^2r_P),\quad
 d+\lambda u_P+\lambda^2r_R,\quad
 \lambda\theta+\lambda^2 E_R.
$$
The second coordinate is the image of a length-two Kummer under kernel inclusion, which remains genuine by functoriality. Multiplication by $\lambda$ on the common space gives, modulo $\lambda^3\Lambda_J$,
$$
 \lambda^2 d b^*+\lambda^2\theta y
       +\lambda^3\big(\Delta_t t+A_Q e_2+E_R e\big)
   =\lambda^2\big(\eta+(\Delta_t-d)b+\mathcal D z\big).
$$
Here the common $u_P$ contribution is $\lambda^3u_P b^*$, hence zero. The third corrections have $\lambda t\equiv b$ and $\lambda e_2\equiv\lambda e\equiv z$. No direction on the original lattice has been omitted. The image is a genuine length-three Kummer. For the inclusion $J[\lambda]\hookrightarrow J[\lambda^3]$, represented by $\lambda^2$, the induced maps into $H^1(J)$ agree. Exactness therefore makes the parenthesized first class genuine even if the inclusion on cohomology is not injective.

Consequently the two literal readings $2(x^2-1)$ and $W$ on $E(T)$ suffice. The known readings $D,T$ remove the remaining ambiguity on $b$ through the true axis $B$. The same readings and the first extra reading remove the remaining ambiguity on $z$ through $w_1$. For $W$ alone a sum of readings on the two elliptics and a pure $e$ reading on $F_T$ also suffices by the images of $w_1,w_2,g$. There is no need for finiteness or for a rank bound. All calculations can remain over a positive extension of degree prime to three. If desired, for a signed conclusion over the field below it, restriction on $H^1(J)[3]$ to that quadratic extension is injective by corestriction.

For any nondegenerate specialization on this curve over a number field of degree prime to three, the finite division data are unramified in the parameter direction after excluding finitely many denominators and branch points. The identities restrict along a single common specialization, so the argument concerns one scalar throughout. The signed choices were needed for the character calculation on the generic parameter line, not as a requirement on negative involutions of every specialized field. Even if the two extra readings become genuine only over a further common extension of degree prime to three, the argument over that extension still applies. In that setting V12 makes the line torsor trivial, the polarization gives a degree-20 zero-cycle on the Fano surface and closed-point descent gives a rational point on the original cubic. These last steps use only the geometric and descent inputs of V12.

The degree-seven construction itself is a way to supply infinitely many nondegenerate specializations meeting the earlier requirements. With $f=v(x^2-1)$ the polynomial in $x$ has degree seven, and the imposed valuation $-1$ of $f$ at a good prime forces valuation $-3/7$ of every root there. The local simple zero for $T$ at a second place is obtained from the three points over $v^3=-216/p^2$, since the derivative in the tangent note has at most two zeros among those three. This gives independence of $T$ from the fixed radicals when needed. Neither the degree calculation nor the positive ranks impose the two last readings. Thus this is a valid reduction, with a remaining simultaneous existence problem.
