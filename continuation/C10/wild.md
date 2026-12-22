# C10. The place above three for a numerator divisible by three

Work with the actual signed lattices of stopping.md and notes/h3-mixed-terminal.md, and the integral first neighbor with first digit as in notes/h3-branch-neighbor.md §1. Here $a$ is the rational parameter with $h=v_3(a)>0$. The ordering completion is $F=\mathbf Q_3(\zeta)$, since $1-4a^3$ is a square. As usual $q=(1-3a^3)^{-1}$, $D^2=-3(1-4a^3)$, $P=(1-D)/(1+D)$, $\alpha=[q]$, $\psi=[P]$. Thus $\alpha=0$ and $\psi=[\zeta]$ up to sign, because these quantities agree with their limiting values to depths greater than $3/2$, with $v_3(3)=1$. Order the axes and choose the branch so $\psi=[\zeta]$.

Write $H=F^\times/F^{\times3}$ and identify both coefficient signs using $\zeta$. The form on $H$ is the cubic Hilbert pairing. Write $u_0$ for a generator of the unramified line, and
$$
                          L=\langle\psi,u_0\rangle.
$$
We use the basic local Tate duality facts that $H$ has dimension four and the units form the orthogonal to the unramified line. The nonzero class $\psi$ is ramified, since the ninth cyclotomic extension is totally ramified at three.

**Claim.** On the normalized common scalar twist $t$, the mark can be locally Kummer only for $t=\pm\psi$. Both choices work under the local point and geometry hypotheses below. For both, the projected upper local condition in $M/V$ has dimension one, the lower inverse condition in $U$ has dimension seven, and the middle scalar space of stopping.md is $L$. In particular the excess in the local index $d$ is three. On the first neighbor the plane $Q$ has local inverse condition of dimension three. The local alternating comparison between the two lattices on this latter plane has rank two.

## 1. The normalized mixed Kummer space

At $t=0$ the two mixed curves of paper/cmaxesell.tex are split Tate curves. Indeed $v_3(X)=\pm3h$ by the same square-root computation as in stopping.md. For $s=27X^{\pm3}$, the invariant $(s+27)(s+3)^3/s$ has valuation $-3(3h-1)$ or $-9(3h-1)$. Each curve has a rational generator of the degree-three isogeny kernel and $F$ contains $\zeta$, so the quadratic twisting character of the Tate representation is trivial. The smaller Tate parameter is a cube. One direct check uses $X$ of positive valuation. Then $j^{-1}$ equals $(X/3)^3$ times a unit congruent to one to depth greater than $3/2$, and the same is true of the Tate parameter by the integral inverse series $q_{\rm Tate}=j^{-1}+O(j^{-2})$.

The analytic torus of $W^\circ$ is split and its cocharacter lattice is free of rank one over $\mathbf Z[\zeta]$. Indeed the two eigencurves add by an isogeny of degree four and $\lambda$ exchanges their tori, with square $-3$ and no fixed deck direction. Explicitly on the product the map in one direction is cubing, in the reverse direction inverse identity, by the ratio of the Tate valuations. The graph quotient at two in paper/cmaxesdeep.tex makes the deck action integral, without affecting three-primary Kummer images. For clarity, one can take the analytic torus of the product modulo the toral part of the graph and enlarge the period group by the image of the remaining graph. The operator $(\lambda-1)/2$ is integral on this torus by the graph description on the two-torsion. The period group remains a rank-two constant lattice before scalar twist, since the Tate parameters are rational, and the period group after the quotient has the same rational representation. The torus line in $W^\circ[\lambda]$ is isotropic for the residual symmetric form. This follows from isotropy of toral Tate vectors for the product Weil pairing (the pullback polarization is twice the product) and stability of the torus under the deck. Hence, up to scale, the line is generated in the notation of the mixed-terminal note by $l=e_1+\kappa e_2$, $\kappa=\pm1$.

For $t=0$ the first mixed Kummer image is $l H$. The image from the split torus is all of $H$ on this line by the ordinary Kummer sequence, and has dimension four, the full local image dimension by self-duality. For nonzero $t$ the image is
$$
                        l\,t^\perp+e_2\langle t\rangle .       \tag{1}
$$
Indeed the twisted torus is the norm-one torus of the cubic Kummer extension of $t$: its cocharacter lattice is the augmentation ideal for the cyclic group of order three, free of rank one over $\mathbf Z[\zeta]$ with the specified order-three action. The kernel of $\lambda$ on this torus is the diagonal $\mu_3$. The map
$$
 H^1(F,\mu_3)\longrightarrow H^1(F,T_{\rm tor})
                =F^\times/N(F(\sqrt[3]t)^\times)
$$
is the natural quotient, by the Kummer and norm sequences with diagonal middle map. Its kernel is $t^\perp$ by local reciprocity. Hence the first mixed Kummer condition contains $l\,t^\perp$. The two first-kernel torsion points have Kummers $t e_i$, since the normalized first digit is scalar at $\alpha=0$. Together these have dimension four, proving (1). This argument for the necessary condition on $t$ works over finite extensions as well, with the local dimension changed to $2+[F:\mathbf Q_3]$ for the mixed surface.

## 2. First neighbor and the possible twists

In the first neighbor $T'$ split the two unit axes $x_i=w_i/\lambda$, $i=2,3$. The remaining lattice has basis $Z=w_1/\lambda,E=e_1/\lambda,Y=(Z+e_2)/3$. To see the image comparison directly, multiply this last lattice by $\lambda$, calling it $D'$, with basis
$$
             w_1,\quad e_1,\quad(w_1+\lambda e_2)/3 .
$$
Compare to $D_0=\langle w_1/\lambda,e_1,e_2\rangle$. The latter is the product of a pure elliptic lattice and the normalized mixed lattice. Multiplication by $\lambda$ sends $D'$ to $D_0$ and on reductions sends the $Y$ coordinate to $-(w_1/\lambda+e_2)$, killing the others. The reverse map by $\lambda$ takes the pure coordinate minus the $e_2$ coordinate to $Z$, killing $e_1$.

Write $N=T'/\lambda T'$. The upper of the mark maps under $\lambda:T\to T'$ to a nonzero scalar multiple of
$$
              Q(\psi,0),\qquad Q(b,c)=(b+c,b-c,0,-c,b),
$$
using $\alpha=0$. Indeed its $x_2,x_3$ projections agree and have label $\psi$. In particular the image in the normalized mixed lattice is a nonzero multiple of $e_2\psi$. By (1) and the anisotropy of $e_2$, this forces $t=\pm\psi$. The same necessity works over a quadratic extension of $F$, since $\psi$ remains nonzero.

For existence assume the actual cubic has a $\mathbf Q_3$-point, the Albanese mark has the geometric interpretation of paper/basejoint.tex, and the normalized digits have the descent of paper/cmaxesell.tex and cmaxesnine.tex. In particular this uses the local theorem of result.md for the explicit model, or the given adelic hypothesis on the surface. Choose a point off the lines. The tangent direction construction in paper/fano.tex gives a line on the scalar cubic threefold over the local field or a quadratic extension. Its Albanese image makes the mark Kummer there. Over the compositum with $F$ the normalized scalar must be $\psi$ or $-\psi$ by the necessity above. This class descends as such to $F$ and restriction-corestriction on the order-three obstruction makes it work already over $F$. Conjugation over $\mathbf Q_3$ exchanges the two choices. Indeed the normalized $t$ transforms as an ordinary cube class since $t=m_1+\alpha$, $q$ is rational and the first axis is fixed over the rationals. For the latter assertion, the exponent of its unit character is inverted by a negative lift by semilinearity, exactly the transformation of an invariant cube class. An extra quadratic sign in the pure elliptic identification becomes trivial over $F$. Thus both choices work.

Assume $t=\psi$, exchanging the two axes and negating $\psi$ if needed. The three elliptic shifts are $m_1=\psi,m_2=-\psi,m_3=0$. All three first Kummer spaces are $L$. In fact on $y(y+b)=x^3$ with $b=1,\zeta,\zeta^2$ the first readings are units modulo cubes by the valuation equation. They contain $\psi$ by torsion for the two nontrivial shifts and by $(x,y)=(-1,\zeta)$ for $b=1$. A self-annihilating plane contained in the unit space contains its radical $u_0$, giving the assertion.

The first Kummer space on $D'$ in its $Z,E,Y$ basis is
$$
                     Z\,t^\perp + E\,L+Y\langle t\rangle.     \tag{2}
$$
The reverse map from $D_0$ gives $Z\,t^\perp$. All three directions with label $t$ occur by the first digit, since on this block it is $t$ times an invertible triangular matrix. To see the remaining $E$ contribution, for $x\in L$ take the Kummer on $D_0$ with pure coordinate $\kappa x$ and mixed coordinate $lx$, possible by (1). A full local Kummer continuation takes values in $D'$ already, because the pure and $e_2$ coordinates agree at the first layer. It is locally Kummer there by the same saturation argument as in stopping.md, using multiplication by three to map lattices. Reducing on $D'$ gives $Ex+Zy$. Pairing with $Yt$ gives $y\in t^\perp$, so the $Zy$ can be removed. This proves the inclusion and equality by dimension. Thus with the two separated elliptic factors the $Q$-condition on $N$ is exactly
$$
                   S=Q(\langle\psi\rangle,L),\qquad\dim S=3.
$$

## 3. The wild discrepancy

For a class $x\in S$ take a two-layer Kummer lift on $T'$, writing its first two coefficients as $x,\xi$ in the specified basis. The first layer is literal since $N$ is trivial locally. The first digit maps $Q$ into $Q^\perp$ by the displayed matrix of notes/h3-branch-neighbor.md. Consequently pairing $\xi$ against the coefficient plane $Q$ gives a cocycle, and cupping that projection with another $y\in S$ yields a well-defined alternating form
$$
                       \mathcal D(x,y)=\operatorname{inv}_F
                                 \langle \xi\cup y\rangle .
$$
Indeed another lift changes the projected value by the projection of a first Kummer, by the bottom-layer property, so the cup vanishes. The two-layer local Weil pairing of the two lifts is zero. Its coefficient expression on the two cross terms gives alternation, as in notes/fano-wild-discrepancy.md §1. Here the Gram matrix has coefficients in $\mathbf Z_3$, so no first correction is needed. The original upper local image lies in this radical: one can obtain its two-layer lift from $\lambda T$, where the second coefficient pairs trivially with $Q$. For detail the two generators in $\lambda T$ lifting $Q$ have first two coordinates $(-1/2,-1/2)$ and $(-1/2,1/2)$, with the displayed last three coordinates of $Q(1,0),Q(0,1)$. Thus these are constant lifts modulo $\lambda^2$, and $\lambda T\cap\lambda T'$ has second coordinate in $Q^\perp$ by integrality of the original pairing.

We compute $\mathcal D(Q(0,\psi),Q(0,u_0))$. On $G_F$ write the reference elliptic character of paper/cmfour.tex as
$$
                \rho=1+\lambda^2 R+\lambda^3 S_0\bmod\lambda^4 .
$$
Here $R,S_0$ have values in $\mathbf F_3$, in the constant and $\lambda$ digits after division by $\lambda^2$. We have $R=\psi$ up to the convention for inversion, since $\rho\bar\rho$ is the cyclotomic character and $1+2\lambda^2R=1+3R\bmod9$. The class of $S_0$ is a nonzero multiple of $[3]$. Indeed $-2S_0$ is the $\lambda^3$ digit of $\bar\rho/\rho$, nonzero globally by cmfour:ratio. This global character over $\mathbf Q(\zeta)$ is unramified off three by the reference equation $y^2+y=x^3$, and its exponent is inverted by conjugation. Its cube class is therefore rational by quadratic descent. The unramified conditions outside three leave only the line of $3$, which remains nonzero locally by valuation. In particular $S_0$ pairs nontrivially with $u_0$, since $v_F(3)=2$ in the integral valuation.

Put $q_2=(1,-1,0,-1,0)$ in the basis of $N$. Lift $q_2\psi$ componentwise to length two as follows.

* On $x_2$ use the negative first-kernel point. Its upper is $\psi$ and its second coefficient is $-R-\psi^2/2$, since the character is $\rho\zeta^{-m_2}$ with $m_2=-\psi$. Here $\psi^2$ denotes a pointwise square of a cochain.
* On $x_3$ use the point represented by $1/\lambda^2$, with sign and scale to give upper $-\psi$. This is rational since $\rho\equiv1\bmod\lambda^2$. The two Kummer coefficients are the digits of $(\rho-1)/\lambda^2$ up to that scale. Thus the second one is a nonzero multiple of $S_0$, modulo an irrelevant multiple of $\psi$.
* On $D'$ take the negative first-kernel vector $E+Z$. The first digit sends it to $\psi E$, so the negative gives upper $-\psi E$ as required. Its second $E$-coefficient is $-R-\psi^2/2$. Indeed the $Z$-axis is stable, and the diagonal $E$-coefficient is the first diagonal entry $r_*$ on the mixed surface. One has $r_*\bar r_*=\rho\bar\rho\bmod\lambda^3$ because the mixed off-diagonal is divisible by $\lambda^2$, by cmaxesell:congr and the scalar twist. Its first digit is $\psi$, giving second coefficient $R+\psi^2/2$.

In pairing with $q_2$ the $x_2$ and $E$ second coefficients cancel. The remaining $x_3$ term pairs nontrivially with $u_0$. Thus $\mathcal D$ has rank two, leaving only the line of the mark. We conclude $\dim A_{T,F}=1$ and $\ell_U(F)=8-1=7$ by local duality.

The middle scalar condition also equals $L$. To verify it, the residual $q_C=(w_1+w_2+w_3)/\lambda$ spans $V/U$. The coordinates $x\in L$ on all three elliptic axes give first Kummers, and their sum with the same $x$ has zero residual on $T$. Sum compatible Kummer lifts and divide by $\lambda$, which preserves the local Kummer property when the cocycle is divisible, by the bottom-layer property or saturation. The resulting first layer is $xq_C$ plus lower coordinates. This yields all of $L$ and equality follows from the middle dimension two. At old split places the same argument gives the inclusion of the common intersection of all three pure conditions.
