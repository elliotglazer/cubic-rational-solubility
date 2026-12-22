# Genus at most one through degree four over the $s$-line

This note subsumes the degree-three exclusion in fano-signed-trisection without a finite-field cohomology calculation. Only its §2 on the elliptic quotient is used. The finite new test uses checks/signed-quartics.py.

**Claim.** Let a smooth geometrically integral curve $\Gamma/\mathbf Q$ of genus at most one give the equations fano-signed-cover (4) and (5) over its function field, with $\deg(s)=d\le4$ positive. Then $Y$ has no geometric ramification modulo cubes. When $\Gamma$ is rational with a rational point, $Y$ is already a cube in $E(\Gamma)$.

Put $\lambda=\sqrt{-3}$, $E=\mathbf Q(\zeta)$, $\zeta=(-1+\lambda)/2$. Write
\[
 D=1-s^2,\quad X=s Z^3,\quad W=2Y-3(s^2+2)X+D^3,\qquad
 C:\ W^2=(D^3-3(s^2+2)X)^2+4X^3.
\]
Use the genus-four fibration over $s$ and its elliptic quotient
\[
 \pi:C\longrightarrow E',\qquad
 E':\quad Y^2-3(s^2+2)XY+D^3Y=X^3.
\]
On the degree-three cover $\pi$ the deck transformation is $\rho:Z\mapsto\zeta Z$. Write $O$ for the point at infinity, and $\widehat P,\widehat{-P}$ for the two points at $Z=0$ above $P=(0,0),-P$. Use the same symbols for the arithmetic elliptic sections and their images where the context distinguishes them. For the rational structure $s=\lambda u,\ Z=-\lambda z,\ W=\lambda w$.

If $Y$ has geometric ramification, the calculation of fano-signed-arithmetic §4 requires a triple of points over each of $s=1,-1$, with $Z/D$ a unit of residue cube $1/(9s)$. Their images under $(s,Z)$ already have residue degrees at least three over $E$. The degree $d$ can only be three or four. In degree four each such triple consists of simple points of the corresponding fibre as well. Thus the map of $\Gamma$ to its image by $(s,Z)$ has degree one: otherwise the degree over $s$ of the normalized image is at most two. In particular the horizontal divisor in the genus-four surface has no generic hyperelliptic pair. Its generic degree-$d$ class has reduced Mumford degree exactly $d$, with no alternative effective divisor in degree $d$. This uses the ordinary uniqueness of hyperelliptic reduction in degrees at most the genus, or the bidegree argument of fano-signed-trisection §3.

## 1. A regular fibred model

Work geometrically. The generic fibre has the point $O$. The following list describes a regular model $S$ including its vertical components.

* At $s=0$ make the base change $r^3=s$ and use $v=rZ$ to get good reduction. The diagonal action $(r,v)\mapsto(\zeta r,\zeta v)$ fixes the three points $O,\widehat P,\widehat{-P}$ on the special fibre. At infinity on the hyperelliptic curve a uniformizer is $W/v^5$, of weight one, so all three quotient singularities have type $1/3(1,1)$. Resolve them. The central elliptic component $E_0$ has multiplicity three, with three multiplicity-one $(-3)$ curves $H_O,H_+,H_-$ attached, one for each section. Thus $E_0^2=-1$.
* At $s=\pm1$ the original fibre has outer normalization $E_s$ given by $(W/Z^3)^2=81s^2+4s^3Z^3$. Use the inner chart $R=Z/D,\ W_1=W/D^3$. Its equation is
\[
 W_1^2=(1-3(s^2+2)sR^3)^2+4D^3s^3R^9.
\]
There are two inner rational components $A_\pm$ according to the sign of $W_1$ relative to $1-9sR^3$. They meet at three nodes of thickness three over $R^3=1/(9s)$. The join to the outer component has charts $Zr'=D,\ W_0=W/Z^3$ with $r'=1/R$, and $W_0^2=((r')^3-3(s^2+2)s)^2+4s^3 Z^3$. Thus the outer component meets each inner component once. Resolving the three inner nodes gives three chains of length three between $A_+$ and $A_-$, with two intermediate $(-2)$ curves per chain. All multiplicities are one. Write $V_s$ for the whole fibre minus $E_s$.
* At the four remaining sixth roots of unity, the cubic on the right in $X$ has one nonzero double root, with discriminant of order one. Each irreducible fibre has three nodes and elliptic normalization. At infinity use $X'=X/s^4=(Z/s)^3,\ W'=W/s^6$. The special equation is $(W')^2=(X'+1)^2(4X'+1)$ with three nodes of thickness two since the discriminant has order two. Thus the resolved fibre has elliptic central component and three $(-2)$ curves meeting it twice each.

One verifies directly using $ds\wedge dZ/W$ and $Z$ that
\[
 \begin{aligned}
 K_S &=6O+3F_\infty+E_0+2H_O-2V_1-2V_{-1},\\
 \mathrm{div}(Z)&=\widehat P+\widehat{-P}-2O+V_1+V_{-1}
                                      -F_\infty-E_0-H_O.
 \end{aligned}                                                    \tag{1}
\]
Indeed in the inner charts the two orders are $-2,1$ since the relative differential in the semistable nodal chart is a dualizing generator. This remains true on the inserted chains. At infinity the orders are $3,-1$. At zero the pulled back differential is $3r\,dr\wedge dv/W$; at $O$ the relative differential $dv/W$ has a zero of order six. In the exceptional chart use a local fibre coordinate divided by $r$. This gives order two at $H_O$, zero at the other two exceptional curves. Similarly $Z=v/r$ gives the displayed orders. The section $O$ meets $H_O$ at zero and the outer component at each of $\pm1$. Adjunction in (1) gives $O^2=-1$ and then $K_S^2=-1$.

The topological Euler number is $37$. Starting at $2(2-8)=-12$ the increments are $9$ at zero, $11$ each at $\pm1$, $3$ at each of the four other finite singular parameters, and $6$ at infinity. The constant part of the Jacobian vanishes: inertia at zero acts by the deck group, eliminating the Prym, and the elliptic quotient has nonconstant $j$. Thus the irregularity is zero, and Noether's formula gives $\chi=3,\ p_g=2,\ h^{1,1}=31$.

## 2. The nine sections and their lattice

For $j=0,1,2$ set
\[
 \begin{array}{c|cc}
 & Z & W\\ \hline
 S_{0,j}& \zeta^j D/s & 2D^3(3s^2+1)/s^3\\
 S_{+,j}&-\zeta^j(s+1)&(s+1)^3(3s^2+3s+1)\\
 S_{-,j}&-\zeta^j(s-1)&(s-1)^3(3s^2-3s+1).
 \end{array}
\]
The images on the elliptic quotient are $R,R+P,R-P$ where $R$ is the section in fano-signed-trisection §2. Write $D_{ij}=[S_{i,j}-O]$ in $J=\mathrm{Jac}(C)$. Use the height pairing obtained by projecting off the fibre components and $O$ in the intersection lattice, then reversing sign. Since the trace is zero, it is positive definite modulo torsion. More explicitly, restriction of divisor classes onto the generic fibre modulo components and $O$ identifies the quotient with $J(\mathbf C(s))$: divisors extend by closure, and after subtracting a multiple of $O$ the kernel consists of vertical classes by taking the divisor of an extended rational function. Orthogonal projection is over the rationals and uses the inverse intersection matrices of the components not meeting $O$.

The resulting Gram matrix, multiplied by six, has entries
\[
 (6\langle D_{ij},D_{i'j'}\rangle)=
 \begin{cases}
  13 & (i,j)=(i',j'),\\
  -2&i=i',\quad j\ne j',\\
  1&i\ne i',\quad j=j',\\
  4&i\ne i',\quad j\ne j'.
 \end{cases}                                                       \tag{2}
\]
Here are the component calculations. All these sections miss $O$, including in the exceptional chart at zero. At zero their row indices $0,+,-$ specify $H_O,H_+,H_-$; the contribution is zero involving $H_O$, otherwise $2/3$ on the same component and $1/3$ between different ones, by inversion of the star matrix. At $1$ the three rows meet $A_-,E_1,A_+$, respectively. At $-1$ they meet $A_+,A_-,E_{-1}$. The contribution restricted to the two inner components has diagonal $2/3$ and off-diagonal $1/3$. Indeed the three length-three chains in parallel give a conductance of one, and the two outer edges have unit conductance each. At infinity the sections meet the inserted components indexed by $j$, giving $1/2$ for equal columns and zero otherwise. Each section has square $-3$ by (1) and adjunction. In a given row the different columns are disjoint directly in the charts. These facts give (2) within a row. Between rows, they give the displayed entries minus six times any actual intersection multiplicities. But the sums of the three $D_{ij}$ in each row are the pullbacks of $R,R\pm P$, equal modulo torsion. Thus the sum of the cross-pairings of two rows must be the computed within-row sum $9/2$, already attained before subtracting intersection multiplicities. This proves (2).

Dropping the last column in the two signed rows gives a rank-seven Gram matrix of determinant $243/8$ before multiplying by six. The trivial lattice from the fibre, $O$, and the components has rank $2+3+2\cdot8+3=24$. Its absolute determinant is $3\cdot81^2\cdot2^3$ by the component matrices, or the spanning tree count at each of $\pm1$. Thus the sections and this lattice reach $h^{1,1}$ with absolute determinant $3^{14}$. In particular the index in the geometric Mordell–Weil group modulo torsion is a power of three.

## 3. Saturation for the rational form

All geometric Mordell–Weil torsion is generated by $H=[\widehat P-O]$, of order nine. To see this, specialization at zero after the cubic base change is injective on torsion and inertia acts via $\rho$, hence all torsion is fixed by $\rho$. The fixed classes are generated by the pullback from $E'$ and $H$. Indeed over the algebraic closure of $\mathbf C(s)$ a fixed class has a deck-invariant divisor. If the translate of a divisor differs by the divisor of a function, the cyclic norm of this function is constant; scale it to norm one and apply Hilbert 90. Deck-invariant divisors are sums of orbits and ramified points. Use $[\widehat{-P}-O]=-H$ and $3H=\pi^*P$. The pullback is injective, since otherwise this ramified prime-degree cover would factor through a nontrivial étale isogeny. Consequently any rational class represented as $\pi^*Q+iH$ has $Q$ rational over the function field in use. The elliptic torsion is $\langle P\rangle$ by fano-signed-trisection §2, proving the assertion.

Conjugation for the rational form sends $H$ to $-H$ and sends a pair of indices $(i,j)$ to $(-i,-j)$ with signs interchanged. Thus there is no rational torsion. A basis up to index a power of three for $J$ over the rational parameter field is
\[
 U=D_{00},\quad V=D_{01}+D_{02},\quad
 B_0=D_{+0}+D_{-0},\quad B_1=D_{+1}+D_{-2}.
\]
Indeed the only relations in the geometric section lattice modulo torsion are the two row-sum differences by (2). For an invariant combination modulo these relations, its difference from its conjugate is a multiple of the difference of the two signed row sums. Subtracting a suitable multiple of a relation between one signed row sum and the first row makes the coefficient array invariant. The remaining orbit sum is $2(U+V)-B_0-B_1$. These equalities hold on rational combinations without torsion by the preceding paragraph.

Suppose
\[
                  3L=aU+bV+c B_0+d' B_1                              \tag{3}
\]
for a rational class $L$. Then $\pi_*L=mR$ with $3m=a+2b+2(c+d')$. This uses the primitivity at three of $R$ and the absence of rational torsion for the signed elliptic quotient. We claim $c+d'\equiv a+2b\equiv0\bmod3$. At $s=1$ let $A$ denote the component class $A_+-E_1$ in the degree-zero lattice of vertices modulo graph Laplacians. Then $A_--E_1=-A$ and $A$ has order nine. For instance a potential giving one unit at $A_+$ and minus one at $E_1$ has values $2/3,1/3$ at $A_+,A_-$, interpolating in steps of $1/9$ along the three chains. The sum of the two component classes is zero by the potential one on both and zero at $E_1$.

The deck permutation of the three chains agrees on this graph with a Galois element over $E$, since their nodes are labelled by $R^3=1/9$ in the inner chart. Consequently $\rho$ fixes the component class of every $E(s)$-rational point. Equivalently, use the multidegrees of a rational divisor modulo vertical divisors. Therefore $3L$ and $(1+\rho+\rho^2)L=\pi^*\pi_*L$ have the same component class. Substitution gives
\[
           (-a-2b+c+d')A=-3m A,\qquad 3(c+d')A=0 .
\]
This proves the congruences.

After subtracting multiples of three on the right of (3), which amounts to changing $L$, we may now write
\[
      3L=a\pi^*R+c(1-\rho)X_*,\qquad
                X_*=D_{+0}-\rho^2D_{-0}.
\]
Since $\pi_*X_*=2P$ and $(1-\rho)^2=-3\rho+1+\rho+\rho^2$, this implies
\[
                  (1-\rho)L=-c\rho X_*+2cH+\tau,\qquad 3\tau=0.
\]
Specialize at zero after the cubic base change. The left side specializes to zero by inertia. The class $X_*$ specializes to the specialization of $2H$ by the two signed rows in the table. Hence $\tau=0$. But at $s=1$ the left side has zero component class, and the right side has class $3c A$ since $X_*$ has class $-A$. Thus $3\mid c$.

It remains to rule out $3L=a\pi^*R$ with $3\nmid a$. In this case $(1-\rho)L$ is torsion specializing to zero at zero, so $L=\pi^*Q+iH$ by the fixed-class description. Then $aR=3Q+iP$, contradicting primitivity at three in the free group. This proves saturation. In order $U,V,B_0,B_1$, six times the Gram matrix is
\[
 \begin{pmatrix}
 13&-4&2&8\\-4&22&16&10\\2&16&28&4\\8&10&4&34
 \end{pmatrix}.                                                    \tag{4}
\]

## 4. Two height bounds for the curve

Continue to denote the image of the horizontal curve on $S$ by $\Gamma$; its geometric genus $g$ is at most one. Write $I=\Gamma.O$, $I_\pm=\Gamma.\widehat{\pm P}$, $I_*=I+I_++I_-$. We have
\[
                           2I_*\le 5d.                             \tag{5}
\]
To see this, take the quotient point $R_\Gamma$ on $E'$ over the normalized base curve $\Gamma$. Work on the minimal elliptic surface after base change. Each intersection of multiplicity $j$ with one of $O,\widehat P,\widehat{-P}$ gives intersection of $R_\Gamma$ with the corresponding elliptic section of multiplicity at least $3j$. Indeed away from zero the quotient is locally a cube map along these three sections. At infinity use the scaled variables. At $s=\pm1$ near the two inner points use the smooth chart
\[
   (Y/D^3)^2 + (1-3(s^2+2)X/D^3)(Y/D^3)=D^3(X/D^3)^3,
        \qquad X/D^3=s(Z/D)^3 .
\]
Here $X/D^3$ is a parameter at each of the two points, also after base change. The chart is minimal there as $dX/W$ is a dualizing generator. At zero the quotient parameter has order $3j+\operatorname{ord}(s)$ by the exceptional charts of §1 and the total ramification of the smooth quotient after adjoining $r$. Distinct intersections occur at distinct parameter points of the normalization.

If $R_\Gamma$ is torsion then no such intersection is possible by injectivity of specialization of torsion to the smooth group in residue characteristic zero, since $R_\Gamma$ is not any of the three sections. Otherwise apply [Ulmer–Urzúa, Theorem 7.1](https://arxiv.org/pdf/2002.01906#page=19) to $3R_\Gamma$ of infinite order. The three sections all go to zero by étale multiplication in the smooth group. Each contact of order $3j$ or higher contributes at least $3j-1\ge2j$ to the total excess multiplicity at the zero section. The bound is $2g-2-2d+\delta\le5d$, since the nonconstant semistable elliptic surface has Euler characteristic $2d$ and $\delta\le7d$ singular fibres. This proves (5).

Put $e_0=\Gamma.E_0$, $h_O=\Gamma.H_O$ and $b'=\Gamma.(V_1+V_{-1})$. By (1)
\[
      I_*=3I+d+e_0+h_O-b',\qquad K_S.\Gamma=2I_*+d-e_0 .
\]
Since $b'\le2d$ and $e_0+h_O\le d$, we obtain $I\le\lfloor7d/6\rfloor\le d$. The total degree of poles of $Z$ on the normalization is at most
\[
                    2I+d+e_0+h_O\le4d\le16.                       \tag{6}
\]
Also, adjunction gives $\Gamma^2\ge -2-6d$. The Jacobian height of $L=[\Gamma-dO]$ is bounded by the negative square of this horizontal divisor before projection, since the vertical component correction is nonnegative and adjusting by the whole fibre does not change this degree-zero square. Thus
\[
              \langle L,L\rangle\le 2+6d+2d I+d^2\le74 .           \tag{7}
\]

## 5. Finite exclusion over the prime 59

Write $L=aU+bV+c B_0+d' B_1$ and use the hyperelliptic involution to make the first nonzero entry positive. The zero class is impossible, since $L$ has reduced degree $d=3$ or 4. Test the integral vectors of (4) of squared length at most 444 with this convention. The diagonal of the inverse of (4) is $(4/27,4/27,1/12,1/18)$, so one may take absolute bounds $8,8,6,4$. Discard a vector if for some $i,j\in[-5,5]$ one has
\[
 |a+i+j|+2|b+i+j|+|c-i|+|c-j|+|d'-i|+|d'-j|+|i|+|j|\le4.
\]
Here one must check a torsion issue: changing signed rows separately might introduce a nonzero multiple of $3H$. In fact shifting by $i,j$ as displayed changes the class by $3(j-i)H$. To use this discard it thus suffices to require $i\equiv j\bmod3$, in addition to the displayed inequality. With that requirement the discard represents the class as a sum of at most four signed sections. Change negative terms to hyperelliptic conjugates and reduce. An irreducible degree-three or degree-four orbit without hyperelliptic pairs cannot result.

The remaining 1,775 vectors are handled by checks/signed-quartics.py, as follows. Use the smooth rational equation
\[
 w^2=\big(4(9uz^3)^3-((1+3u^2)^3+3(2-3u^2)9uz^3)^2\big)/3
\]
on the good specializations $u=1,\ldots,45$ in $\mathbf F_{59}$. All are smooth since $(-3u^2)^3\ne1$. Use the formulas for the four generators and specialize the Jacobian class by ordinary Cantor addition. The implementation drops any test where a generator is zero, simply to use a uniform chart. A sample consists of a reduced Mumford divisor of degree four and its monic projection polynomial $z^4+\sum_{i=0}^3 p_i z^i$.

For degree three a single sample excludes the vector: a divisor with a representative of degree at most three must have one in every good residue fibre. This also follows since the image of the relative third symmetric product is proper. For degree four suppose there are at least 33 samples. By (6) the image of $\Gamma$ in $\mathbf P^1_u\times\mathbf P^1_z$ is birational to $\Gamma$ with a primitive defining equation $M(u,z)$ of degrees at most 16 in $u$ and four in $z$. Normalize its coefficients to be integral primitive polynomials over $\mathbf Z_{(59)}$. At every sample its reduced coefficient tuple over $\mathbf F_{59}$ specializes to a scalar multiple, possibly zero, of the Mumford tuple. Indeed the Abel map of the fourth symmetric product to the Jacobian is an isomorphism over nonspecial classes of degree four. The specialized class is nonspecial by its reduced degree. In a neighbourhood of this point over the parameter scheme this identifies a regular relative effective divisor, whose projection to the $z$-line is represented projectively by a regular coefficient tuple. The proportionality identities on the generic fibre therefore hold after specialization, including where the chosen polynomial tuple has a common zero.

The leading coefficient $M_4$ cannot vanish identically after reduction: otherwise the other coefficients have at least 33 zeros and all vanish identically. For each $i=0,1,2,3$ seek a rational function $A_i/B_i$ with both degrees at most 16 such that the pair before removing common factors satisfies $A_i=p_iB_i$ at every sample. Use Euclidean rational reconstruction. More precisely interpolate $p_i$ to $P$ modulo the vanishing polynomial $V$ of the sample set and use consecutive remainders starting at $V,P$, keeping the coefficients of $P$. Stop at the first remainder $A$ of degree at most 16. If its coefficient $B$ of $P$ has degree greater than 16, the vector is impossible. To see this, the remainder pair and its predecessor form a basis of the polynomial relation lattice $a\equiv bP\bmod V$. The predecessor has first degree greater than 16, while the stopping pair has larger second degree than the predecessor. Any combination involving the predecessor with first degree at most 16 must use a strictly larger coefficient degree on the stopping pair, so its second degree is at least that of $B$. The vanishing remainder case is immediate. When both degrees pass, cross multiplication at the 33 or more samples identifies $A/B$ with the reduced coefficient ratio since the cross difference has degree at most 32. No demand on leading coefficient values at individual samples is needed.

Combine the four reconstructed ratios into a primitive polynomial tuple with the least common denominator, and require degree at most 16 in $u$. If its quartic discriminant in $z$ is nonzero, require the product of factors of odd multiplicity to have degree at most eight. Indeed the discriminant square class in characteristic zero belongs to the degree-four field extension, so every odd valuation is a branch value. Hurwitz allows at most $2g-2+8\le8$ of them. Thus the discriminant over $\mathbf Q[u]$ is a scalar times a square times a polynomial of degree at most eight. Reducing modulo 59 preserves this bound unless the discriminant vanishes identically. Removing common factors from the projected tuple changes the discriminant only by sixth powers.

The vectors with fewer than 33 samples are
\[
          (2,2,0,0),\quad(3,3,0,0),\quad(4,4,0,0).
\]
The additional survivors of the rational reconstruction and discriminant tests are
\[
           (1,2,0,0),\quad(2,3,0,0),\quad(3,2,0,0),\quad(4,3,0,0).
\]
All seven have $L=(a-b)U+b\pi^*R$ with $|a-b|\le1$. The last term is the pullback of the point $[b]R$ minus three times $O$, giving a degree-three representative. With $|a-b|=1$ the degree-four representative is the sum of that pullback and a section or its hyperelliptic conjugate, incompatible with an irreducible fourth orbit with no conjugate pair. When $a=b$ the degree-three representative excludes degree four and in degree three shows the quotient point is defined over $E(s)$. In that case its ordinate class is trivial by fano-signed-trisection §2. This finishes the geometric branch exclusion.

## 6. Rational parameter curves

If $\Gamma=\mathbf P^1$, geometric unramifiedness gives a constant class of $Y$ over $E$. At each pole of $s$ this class splits. Indeed in the coordinates $X'=X/s^4=(Z/s)^3,\ Y'=Y/s^6$ the limiting equation is
\[
                 (Y')^2-(3X'+1)Y'=(X')^3 .
\]
For $X'$ a unit the two reduced roots are cubes by taking $a+b=1,\ ab=-X'$ and using $a^3,b^3$. If $a,b$ are only defined over a quadratic extension, then a residue root already in the field is still a cube by restriction and norm. For $X'$ vanishing, one root is a unit with residue one and the product gives the other. For $X'$ a pole, the product and trace valuations show equal valuations for both roots and after removing a cube the residue squared is a cube. Thus a nontrivial constant class forces three to divide the degree of every pole and hence $d=3$.

For $d=3$ without ramification either the quotient point lies over $E(s)$ or $(s,Z)$ generates the whole function field over $E$. In fact if $Z$ is in $E(s)$ then $Y$ is there too, since the extension has odd degree. In the latter, primitive case an irreducible triple cannot include a hyperelliptic pair. Sections 4 and 5 apply verbatim without any branch hypothesis and give a point over $E(s)$ after all. In either case $Y$ is a cube over $E(s)$, proving the final assertion.

