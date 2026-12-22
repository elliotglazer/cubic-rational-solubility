# The normalized L character on the radical Hesse family

Use fano-negative-pilot §11, the Hesse family normalization of fano-radical-hesse and the generic line-field calculation. This argument requires the generic first-digit description (1) there. More precisely it uses the scalar normalization by the first elliptic axis, the existence of the genuine elliptic axis \(b\) of that same character, and the ordinary first kernel and simple first-digit entries on the generic \(M'_C\). All calculations at closed points can be made after avoiding any fixed finite exceptional subset of the geometric parameter line.

Put
\[
 d_0=2m(m^2-1),\qquad
 \theta_0=(m+1)/(m-1),\qquad
 h=(3m^2+1)/(3(m^2-1)),\qquad M=-9(3m^2+1)/2 .
\]
Write \(d=\epsilon\kappa(d_0),\ \theta=\epsilon'\kappa(\theta_0)\), with signs in \(\mathbf F_3^\times\). Assuming the universal \(L\) of that first digit descends as an odd character over \(\mathbf Q(m)\) unramified outside the good-family complement, the answer predicted by this calculation is
\[
                         L=-\epsilon\kappa(h).
\tag{1}
\]
All statements are in additive notation for \(\mu_3\). The signs need not be fixed to use this formula for proportionality.

## 1. The exponents and the dyadic test

The possible geometric support is \(0,\pm1,\infty,3m^2+1=0\), as the discriminants of \(G,H\) in the Hesse equation show. At finite constant primes the family is generically smooth away from 2 and 3. Descent as an odd character gives a Kummer radicand in \(\mathbf Q(m)\), hence modulo cubes a product of powers of \(2,3,m,m-1,m+1,3m^2+1\). One can see this by unique factorization over \(\mathbf Q\) followed by the Gauss valuation at each good constant prime.

For an inertia element \(I\) at a prime away from three with \(d_I\ne0\), normalize the operator on the mixed threefold \(C\) by dividing by the actual character on \(b\). Its reduction is the identity and its first digit is
\[
           \begin{pmatrix}
             0&L_I&-\theta_I\\0&0&0\\0&-\theta_I&d_I
           \end{pmatrix}
\]
in the order \(b,b^*,e\). All eigenvalues of the normalized operator are roots of unity by potential semistable reduction and the elliptic normalization. They are congruent to one modulo \(\lambda\) on this integral lattice, hence are cube roots of unity, including possibly one. Exactly two are one, by the first-digit characteristic polynomial. The operator is semisimple, as the nondegenerate line \(b\) is fixed and the remaining two-dimensional space has distinct eigenvalues. It follows that its first digit is semisimple too, since subtracting one and dividing by \(\lambda\) has the two distinct eigenvalues \(0\) and a unit even after reduction. Consequently
\[
                              L_I=\theta_I^2/d_I .
\tag{2}
\]
This works also at the dyadic prime over \(\mathbf Q_2(\zeta)\), using tame three-inertia. The congruence condition already rules out eigenvalues of order prime to three.

Specialize \(m\) with valuation one at a sufficiently large split prime, then do the same for \(m\pm1\) separately. The inertia readings in (2) show that the exponent at \(m=0\) is zero and those at \(m=\pm1\) are each \(\epsilon\). Now choose \(m\in\mathbf Q\) with \(v_2(m)=-N\), first \(N=1\), then \(N=2\). Cubic inertia in \(\mathbf Q_2(\zeta)\) sees \(d_0\) to valuation one modulo three and \(\theta_0\) to valuation zero. Thus (2) says that the valuation of the radicand of \(L\) is zero modulo three. If \(B\) is its exponent at \(3m^2+1\) and \(C_2\) at \(2\), this gives
\[
                 C_2-2N(\epsilon+B)=0\quad (N=1,2).
\]
Therefore \(B=-\epsilon,\ C_2=0\). We have shown \(L=-\epsilon\kappa(h)+C_3\kappa(3)\) for a constant \(C_3\).

## 2. A split Frobenius test for the constant

Use an ordinary prime \(p=97\), and \(m\) sufficiently close to \(5\) in \(\mathbf Q_p\). All the following arithmetic is in the residue field. We have
\[
 (\zeta,M,h,d_0,\theta_0)=(35,46,28,46,50),\qquad
 h^{32}=d_0^{32}=\theta_0^{32}=1,\qquad 3^{32}=35.
\]
Thus the line field is split and we can use the untwisted equation
\[
 x^3+y^3+3txy+G(z,t)=Y^3,\qquad
 G=7z^3+22z^2t+71zt^2+27t^3 .
\]
The three branch roots of \(H=G+t^3\) on \(t=1\) are \(21,67,89\). Both \(G,H\) are squarefree. The normalized first elliptic character \(\tau(\mathrm{Fr})\) is zero, since the first elliptic parameter is \(1/h\) up to a cube and \(h\) is a cube. Equivalently the descent value of \(y\) at \((0,0)\) in the equation \(y(y+1/h)=x^3\), regularized by the parameter \(x\), is \(h\).

Consider the three lines given by \((x,y)\) as follows, in the plane \(Y=0\).
\[
 \begin{array}{c|cc}
      &x&y\\ \hline
 L&35z+5t&72z+77t\\
 \alpha L&61z+78t&27z+41t\\
 B&72z+77t&35z+5t
 \end{array}
\]
Here \(\alpha\) multiplies the first two coordinates by \(\zeta,\zeta^{-1}\). The lines lift uniquely to lines over \(\mathbf Q_{97}\) on the same marked surface by étaleness. Put \(v=\operatorname{alb}(L-\alpha L)\) in the first kernel of the fivefold. Then
\[
                     z\cdot v=0,\qquad b\cdot v\ne0,
\]
using \(z\) here for the isotropic basis vector of §11, not the curve coordinate. Indeed both these vectors are fixed by \(\alpha\) and their contractions with a difference \(L-\alpha L\) are independent of \(L\). The rotation of the three Eckardt points is nontrivial, so by the marking formula it has nonzero \(d\)-coordinate and these contractions are zero and nonzero respectively. Equivalently the translation of the \(b\)-projection is a nonzero deck-fixed point.

Let \(D_J,D_{J'}\) denote the first digits of Frobenius on the original and neighboring lattices. Since both residual actions are trivial, their forms agree on the common middle: for any lift in \(T_0\), apply \((\mathrm{Fr}-1)/\lambda\), which still lands in \(T_0\). Its pairing with the lift is the same on both lattices. Thus
\[
            D_J(v)\cdot v=L_{\mathrm{Fr}}\,(b\cdot v)^2,
\tag{3}
\]
by (1) of fano-negative-pilot with \(d,\theta,\tau\) zero at this place. It suffices to show the left side vanishes.

## 3. Direct computation by a conic pencil

Project from \(B\) and use the incidence curve and the polarized isogeny in paper/prymparity.tex, Lemma prymparity:prym. Write
\[
 B_x=72z+77t,\quad B_y=35z+5t,\quad
 (x,y)=(B_x+u W,B_y+v W).
\]
In this subsection \(v\) also denotes a scalar in the pencil. The coefficients of \(W,W^2,W^3\) in the cubic, before subtracting \(Y^3\), are
\[
 q=3u(B_x^2+tB_y)+3v(B_y^2+tB_x),\quad
 l=3u^2B_x+3v^2B_y+3uvt,\quad c=u^3+v^3 .
\]
Write \(q=A z^2+Dzt+Ct^2,\ l=Zz+Tt\). Use coordinate \(r\) on \(B\) given by \(z:t=r:1\). The unique binary member \(q\) vanishing there is given by
\[
          (u,v)=(B_y(r,1)^2+B_x(r,1),-B_x(r,1)^2-B_y(r,1)).
\]
The discriminant pencil after retaining this choice of intersection with \(B\) is the cyclic curve
\[
            Y_1^3=H_B(r):=c-\frac{C Z^2-DZT+A T^2}{4AC-D^2}.
\]
This is just completing the square in the residual conic. The numerator after bringing to a common denominator has ten distinct roots \(3,21,36,40,53,62,67,68,85,89\). The denominator has two double roots \(64,94\). Thus there are exactly twelve branch points, none coincident. In particular the projection is of the non-Eckardt type required there.

Let \(r_i\) correspond respectively to \(L\), the other line in its residual pair, \(\alpha L\) and its partner. The two intersections with each other and the derivatives are checked by substitution.
\[
 \begin{array}{c|rrrr}
 i&1&2&3&4\\ \hline
 r_i&40&21&53&89\\
 H'_B(r_i)&10&87&32&32
 \end{array}
\]
For example the first and third coordinates are given by intersecting the lines with \(B\), and the second, fourth by taking the other root of \(q\). Let \(P_i\) denote the corresponding ramification points on the cyclic curve. The divisor
\[
                Z_0=P_1-P_2-P_3+P_4
\]
is anti-invariant under the residual involution. Its image in the original fivefold is \(2\operatorname{alb}(L-\alpha L)\) because each residual pair together with \(B\) forms a plane section.

For \(\varepsilon=(1,-1,-1,1)\), the function \(f=\prod_i(r-r_i)^{\varepsilon_i}\) has divisor \(3Z_0\). Its self-evaluation is the following element modulo cubes:
\[
                     f[Z_0]=
 \frac{\prod_{i\ne j}(r_i-r_j)^{\varepsilon_i\varepsilon_j}}
      {\prod_{i=1}^4 H'_B(r_i)}=22\quad\bmod97 .
\]
Indeed \(Y_1\) is a uniformizer at each \(P_i\) and the leading term of \(r-r_i\) in it is \(Y_1^3/H'_B(r_i)\). Regularized evaluation gives the same class as moving the divisor by a rational function away from the common support, by Weil reciprocity since the orders of \(f\) are all multiples of three and signs are cubes. Since \(22^{32}=1\) in the residue field, this evaluation is a cube.

For the descent interpretation, if \(Z\) represents a rational 3-torsion point on a Jacobian and \(\operatorname{div} f=3Z\), evaluation modulo cubes on a rational point \(P\) is its 3-Kummer cocycle paired with \(Z\), up to the convention for the Weil pairing. Indeed take a divisor \(R\) representing a third of \(P\), use disjoint supports, and write \(3R-P=\operatorname{div} u\). The element \(f[R]/u[Z]\) cubes to \(f[P]\) by reciprocity, and its Galois differences are the Weil formula for the divisors \(gR-R\) and \(Z\). Here \(Z_0\) is killed by \(\lambda\), so the 3-Kummer pairing is equally the \(\lambda\)-Kummer pairing by functoriality for \(-\lambda^2=3\). On the anti-part the incidence isogeny scales the principal forms by two, a unit. It intertwines the deck action. Hence the same self-pairing vanishes for \(\operatorname{alb}(L-\alpha L)\). For a rational first-kernel point the \(\lambda\)-Kummer on Frobenius is precisely the first digit of Frobenius on that point, up to the common nonzero normalization. This proves the vanishing in (3), hence \(C_3=0\) in §1. The test uses only residue calculations, so one may use any sufficiently close rational parameter lifting \(m=5\) and omit the exceptional specializations.

