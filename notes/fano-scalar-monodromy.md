# A simultaneous scalar lift and the obstruction on the Picard threefold

Research note, 22 December 2026. The first construction works over every ordered scalar Picard field containing $\mu_3$, with only the displayed open conditions. The obstruction is over a geometric function field. It rules out extending this particular construction to the requested simultaneous skew row on the mixed factor by generic sections. It gives no impossibility at individual number-field points or for twists depending differently on the parameters.

## 1. The simultaneous scalar lift

Write
\[
 s^3=x-y,\qquad b^3=x(y-1)/(y(x-1)),\qquad
 p=[x/y],\quad q=[x/(x-1)] ,
\]
with brackets denoting classes modulo cubes. Assume the labels $x,y,0,1,\infty$ distinct and $Y=x+y-1\ne0$. Put $d=y(x-1)$ and
\[
                      T=dY.
\]
The Kummer image for the elliptic curve $E_T:X^3+Y_1^3=T Z^3$ contains both $p,q$. Indeed the usual scalar Kummer covering for a class $a$ is $aX^3+a^{-1}Y_1^3=T Z^3$, up to choosing the same inversion convention on all classes. It trivializes over $\sqrt[3]a$ by opposite scalings of $X,Y_1$, with descent through translation by a generator of the first kernel. The opposite scalings have no geometric fixed points on the smooth cubic, hence give translations, and commute with the deck action on $Z$. Now
\[
  a_1=dx,\quad a_2=dy,\qquad
  a_1+(db)^3/a_1=T=a_2+d^3/a_2 .
\]
The two classes are $[a_1]=-p-q$ and $[a_2]=p-q$. Since the image is a subgroup, this proves the assertion.

The class of $T$ descends when the ambiguity in ordering preserves $12|34$, provided $s^3,b^3$ have cube roots over the field of ordering. On $(12)$ or $(34)$, $d$ is multiplied by $b^3$ and $Y$ by $1$ or $-1$. On $(13)(24)$ they are multiplied by $(x-y)^{-2}$ and $(x-y)^{-1}$ respectively. Thus the class is invariant. The extension has two-power degree, so use corestriction and divide by that degree modulo three. This proves descent of the twist class. Descent of individual Kummer tests must still be matched to the action on the two axes.

## 2. The matching Picard twist and the skew row

Use the residual basis $e,e_1,e_2$ of paper/scalarzero.tex with residual form minus the dot product on the sum-zero four-space. The first vector has norm $-1$ and the other two have norm $1$ in $\mathbf F_3$. On
\[
              C:\quad W_0^3=c\,t(t-1)(t-x)(t-y)
\]
the Kummer evaluations on the four finite branch-point differences from infinity have off-diagonals $[t_i-t_j]+[c]$, using the labels $(x,y,0,1)$ in that order. This follows exactly as in scalarzero:opposition, with the common additive coefficient from the parameter $t/W_0$ at infinity giving leading coefficient $1/c$ for $t$. Alternatively one may move both divisors and apply Weil reciprocity with leading terms. On the sum-zero space the pairing matrix is the negative of the Laplacian with these edge classes $[t_i-t_j]$, plus $[c]$ times the residual form. This fixes a common convention for the digit.

In this convention the $e_1,e_2$ compression has diagonal $[c]-[xy(x-1)(y-1)]=[c]-2[d]$, and the $e$-column in these two coordinates is $(-p,q)^t$ up to a common sign. For the latter calculation the two cross entries of the negative Laplacian are
\[
       -2(l_{13}+l_{14}-l_{23}-l_{24}),\qquad
        2(l_{13}-l_{14}+l_{23}-l_{24}).
\]
Here $l_{ij}=[t_i-t_j]$. Equivalently the Kummer coordinates of a degree-zero divisor in the two axes are evaluations of $(t-x)/(t-y)$ and $t/(t-1)$ in this common convention.

The matching elliptic scalar has digit $-[T]$. Indeed the curve $E_T$ with deck on $Z$ has model $w^3=T^{-1}v(v-1)$, using $R=X/Y_1,\ v=-\zeta^2(R+1)/(R+\zeta)$ and $w=-Z/(X+\zeta Y_1)$. The untwisted model has trivial first digit. For instance the off-diagonal evaluation is zero, since the leading coefficient for $v$ at infinity with parameter $w/v$ is one. The two deck actions have the same majority tangent type. Scaling a coefficient multiplies the associated character in the same convention. Thus matching the scalar block gives
\[
          [c]=2[d]-[T],\qquad c=d/Y .
\]
On the $e_1,e_2$ plane the alternating transform of the linear movement row is a nonzero multiple of $(q,p)^t$. We shall exclude any such nonzero skew component even after adding multiples of the movement row.

Put
\[
       h=b^3,\quad u=(y-1)/y,\quad
       x=\frac h{h-u},\quad y=\frac1{1-u},\quad
       s^3=\frac{(1-h)u}{(u-1)(u-h)} .
\]
Write $P_h(z)=z(z-1)(z-h)$. Then $p=[(u-1)/(u-h)],\ q=-[u]$. We have
\[
 c=\frac u{h-u^2},\qquad
 [T]=[-(u^2-h)P_h(u)].
\]
The substitution $t=z/(z-u),\ W=W_0(z-u)/(su)$ gives the model
\[
             W^3=\frac{P_h(z)}{(h-1)(u^2-h)(z-u)} .          \tag{1}
\]

## 3. The generic obstruction and two sections

**Claim.** Take $k=\overline{\mathbf C(h)}$ for transcendental $h$ and $L=k(u,s)$ with $s$ as above. On the Jacobian $J$ of (1) the Mordell--Weil rank over the Eisenstein integers is exactly two. On projecting the first Kummer image to the two indicated axes, its intersection with the rows whose components are linear combinations of $p,q$ consists precisely of the span of $(-p,q)^t$. In particular no skew mark is obtained. The same conclusion holds after multiplying $T$ by any factor algebraic in $h$ alone, since this does not change the curve and evaluations over $k$.

Choose $r^2=h$ in $k$, and set
\[
                        v=\frac{(u-r)(z+r)}{(u+r)(z-r)} .
\]
Then (1) becomes
\[
       (W(u+r)(z-r))^3=\frac{2r}{1-h}
                      \frac{(z^2-h)P_h(z)}{v(v-1)} .
\]
Consider the two values of $v$ as functions of $z$
\[
        v_1=-\frac{z(z-h)}{h(z-1)},\qquad
        v_2=-\frac{z(z-1)}{z-h}.
\]
The quotients $(z^2-h)P_h(z)/(v_i(v_i-1))$ are $h^2(z-1)^3,(z-h)^3$ respectively. Thus $v=v_i$ gives a divisor of degree three on (1) by choosing the indicated cube roots in $k$. Its $z$-coordinates are the zeros of
\[
 \begin{split}
 f_1&=(u-r)(z+r)h(z-1)+(u+r)(z-r)z(z-h),\\
 f_2&=(u-r)(z+r)(z-h)+(u+r)(z-r)z(z-1).
 \end{split}
\]
The generic zeros are distinct since these equations solve for $u$ as a separable rational function of $z$ of degree three, with no common base point. Subtract three times the branch point at $t=\infty$ to give two points $Q_i\in J(L)$. Their definitions already descend to the field of the parameters with $r$ and a cube root of $2/(1-h)$ adjoined, because $r$ is itself a cube when $b$ is present.

The two projected Kummer rows of these points over $k$ are
\[
             (\kappa,\kappa)^t,\qquad(-\kappa,\kappa)^t,
 \qquad \kappa=[(u-r)/(u+r)] .
\]
Indeed evaluate $f_i(h)/f_i(1)$ and the products of the three roots respectively. Constants in $k$ are cubes, and the factors $(u-1)/(u-h)$ and $1/u$ occurring in the two evaluation functions occur cubed. At $u=r,-r$ the extension adjoining $s$ is unramified. The rows have opposite residues across these two places, and give every two-vector of residues at $u=r$.

By contrast the two branch torsion axes give the two rows with diagonal entry $-[T]$, which have equal residues at $u=r,-r$. The last torsion row is the movement $(-p,q)^t$. Here $p,q$ are linearly independent in $L$ since in $k(u)$ they and the radical defining $s$ have independent valuation vectors at $0,1,h$. This shows that the five indicated points are independent in the projected Kummer image. The first kernel is rational of dimension three. The group is finitely generated by Lang--Néron with zero trace, since local monodromy about $u=r$ on the first rational homology is multiplication by a nontrivial cube root, as seen in (1). Consequently the asserted rank upper bound of two will show that these five already span modulo $\lambda$. Vanishing residues at both places forces both pairs of residue coefficients to vanish, leaving just the movement, as claimed.

## 4. An exact rank upper bound by braids

The executable matrix check is fano-scalar-monodromy.py in this folder. Details of the method follow.

Work on the $r$-line away from $0,1,-1,\infty$, and over it on the $u$-line punctured at
\[
                    -r,\ 0,\ h,\ r,\ 1,\ \infty,
\]
in that real order at $r=1/2$ in the affine chart. At a base value of $u$ large positive the affine $z$-punctures are $0,h,1,u$. Use positive meridians from a more distant point on the right, ordered by the real points, and the half-twist convention on meridians
\[
       \sigma_i:\ (g_i,g_{i+1})\longmapsto
               (g_i g_{i+1}g_i^{-1},g_i).
\]
All matrices use the same convention. A full twist acts on its two meridians by conjugation by their product.

Here is why one needs only the finite-monodromy part of parabolic cohomology. A section over the $u,s$ base of the claim gives a class in first cohomology of the first homology local system of the curve family, by taking local logarithms of the section on its Jacobian and recording their differences. We tensor with $\mathbf Q$ and may equally use fibre cohomology by polarization. This map is injective modulo torsion. Indeed if a multiple has zero class it has a single-valued logarithm on the smooth base. It then admits division by every integer analytically, hence algebraically by the finite étale division covers. Finite generation forces it to be torsion. The class is parabolic. Around each missing point a fixed multiple extends into the identity component of the local Néron model. It admits division there locally analytically by each positive integer, since the complex special fibre is a connected commutative algebraic group and the multiplication map is étale. Thus its class in the finitely generated group of coinvariants about the puncture is divisible by every positive integer, hence zero.

Any finite list of independent generic sections can be considered over the complex $u,s$ curve at an algebraically generic $r$ and spread over a finite extension in the $r$ parameter. For this take a countable field of definition of their expressions and embed its algebraic extension with the transcendental parameter in $\mathbf C$. Independence of the points persists under field extension. A section spreads over the smooth family after discarding finitely many additional base values of $r$. Indeed the target is an abelian scheme there, so a rational section extends in codimension one by properness and the remaining missing set on the base surface is finite. The cohomology classes in the $u,s$ variable now have finite orbit under the $r$ monodromy by naturality of logarithms. Removing additional ordinary values of $r$ does not reduce the image on the given local system.

In the Eisenstein component write $\omega=\zeta$. First compute the fibre cohomology on the punctured $z$-line for the rank-one local system with meridian multipliers
\[
                       (\omega,\omega,\omega,\omega^{-1}).
\]
This is the desired dimension-three system. Indeed it is the nontrivial deck component of the cyclic covering (1) there, and extension to the compact fibre adds no term because each branch meridian has nontrivial character. The other component is its complex conjugate. The three exponents $j=0,1,-1$ of the cyclic cover in $s$ give the three direct summands of the base cohomology on the punctured $u$-line by taking the finite étale direct image. The parabolic condition likewise splits by restriction to boundary circles. Accordingly the scalar twisting factor for the $u,r$ family is determined by
\[
      ((h-1)(u^2-h))^{-1}
          \left(\frac{(1-h)u}{(u-1)(u-h)}\right)^j .
\]
This follows by evaluating (1) at the far $z$ base point and keeping the factor whose continued cube root multiplies the chosen sheet. One may reverse the nontrivial deck character throughout, with conjugate dimensions.

For clarity the computation of monodromy uses the following free-group rules. A tuple of cocycle columns $X_i$ on meridians with matrices $M_i$ represents cohomology modulo the image of the stacked columns $(M_i-I)$. The pullback by the indicated half twist sends two consecutive matrices and columns to
\[
 (A,B)\mapsto(L,A),\qquad
 (U,V)\mapsto((I-L)U+AV,U),\qquad L=ABA^{-1}.
\]
This is the crossed homomorphism rule, and the inverse follows by solving. A word is processed from left to right on tuples, so the automorphism of the free group is the composition of the listed elementary automorphisms with the leftmost acting last on group elements. For a motion of the punctures returning the same local system, the action on cohomology is this pullback followed by the coefficient identification from the motion of the base point in the ambient family. Equivalently, conjugating a fibre meridian by a base loop $\gamma$ as $\gamma^{-1}g\gamma$ gives the transported meridian and the coefficient identification is multiplication by the matrix of $\gamma$. This follows from the usual square traced by the meridian during transport.

With $u$ last in the affine $z$ tuple, its meridian about fixed point $i$ acts by the word
\[
      \sigma_3^{-1}\cdots\sigma_{i+1}^{-1}\sigma_i^2
                         \sigma_{i+1}\cdots\sigma_3 .
\]
Indeed start with the last adjacent full twist and take the preceding meridians by $\sigma_i(g_{i+1})=g_i$. This conjugates the adjacent words successively. The braid relation $\sigma_i\sigma_{i+1}^2\sigma_i^{-1}
=\sigma_{i+1}^{-1}\sigma_i^2\sigma_{i+1}$ gives the written expression. Denote the resulting three operators on fibre cohomology by $A_1,A_2,A_3$. Thus for the five affine $u$ punctures the matrices are
\[
        \omega^{-1}I,\quad \omega^j A_1,\quad \omega^{-j} A_2,
        \quad\omega^{-1}I,\quad\omega^{-j} A_3.
\]

For the $r$ meridians at $0,1,-1$ use the following table, the integer $i$ for a letter denoting $\sigma_i$.
\[
\begin{array}{c|c|c|c}
  &z\text{ word}&u\text{ word}&\text{coefficient multiplier}\\ \hline
 0&1^4&(123)^4\,2^2&1\\
 1&2^2&(34)^3&\omega^{j-1}\\
 -1&H_z2^2H_z^{-1}&H_u(34)^3H_u^{-1}&\omega^{j-1}
\end{array}
\]
Here $H_z=1^2,\ H_u=(123121)2$. At zero the four-point cluster $(-r,0,h,r)$ undergoes one full twist and the two-point subcluster $(0,h)$ one more. At one the cluster $(h,r,1)$ undergoes one full twist. To reach the corresponding cluster at minus one take a half rotation around zero, giving a half twist on four with an extra half twist on the central pair and a full twist of $0,h$ on the $z$ line. The opposite connector gives a conjugate by the zero meridian. The distant positive base points can be taken fixed. In the script the matrix $G$ on the coefficient three-space from the $z$ word and scalar is checked against the transported $u$-tuple $M_i'$ by $G M_i'=M_iG$. This makes the last coefficient identifications explicit.

On the $u$-cocycles impose $X_i\in\operatorname{im}(M_i-I)$ including for the product of all affine meridians, equivalent to the parabolic condition at infinity. For the three resulting monodromy matrices $B_i$ on ordinary cohomology the script verifies exactly
\[
                         (B_i^3-I)^2=0 .
\]
Every vector of finite orbit is therefore killed by all $B_i^3-I$, since a positive power fixes it and the coefficients have characteristic zero. The whole span of such vectors must be invariant. Starting with the parabolic subspace, intersect with these kernels, then intersect repeatedly with the inverse images under the $B_i$ until the dimension stabilizes. The Eisenstein dimensions are
\[
 \begin{array}{c|r}
 j=0&4,\ 2\\
 j=1,-1&12,\ 8,\ 3,\ 0 .
 \end{array}
\]
The script uses exact rational matrices of twice the size. This proves rank at most two, completing the obstruction.

## 5. A single point test for arbitrary twists

For arbitrary twists a single rational point of the curve, less the branch point at infinity, cannot give the required row with zero middle entry over the generic field $L$ above. For a nonbranch point in $z$ coordinates its three entries, with the middle tested by $e$ and the other two by the previous axes, are up to fixed units
\[
 \begin{split}
 \text{middle}&=\left[\frac{(t-x)(t-y)}{t(t-1)}\right]
           =\left[\frac{(z-1)(z-h)}{(1-h)z}\right],\\
 F&=\left(p+\left[\frac{z-h}{z-1}\right],\ q+[z]\right).
 \end{split}
\]
Thus a zero middle entry gives a map to a second copy of the genus-two $u,s$ curve, by $u\mapsto z$. A constant $z$ gives $(p,q)$, which does not lie in the span of the two rows $(-p,q),(q,p)$. Otherwise the map is an automorphism. To see its possibilities, the $s$ map is the hyperelliptic coordinate by the degree of the equation in $u$. Its six branch points are two triples under multiplication by $\zeta$, with ratio of the two triples varying with $h$ as seen from the discriminant
\[
             (1-h)^2\left(s^6+2\frac{1+h}{1-h}s^3+1\right).
\]
The reduced symmetry group contains the dihedral order-six group generated by $\zeta s$ and $1/s$. This is the full group generically. Indeed by the classification of finite subgroups of the projective line, any larger group containing this one is either dihedral with rotation order a proper multiple of three, or polyhedral. In the dihedral case the rotation group fixes $0,\infty$, so a six-point orbit avoiding these points forces order six and a regular hexagon. This cannot occur for varying ratio of the triples. In the polyhedral case a six-point orbit or union of this size is among finitely many configurations up to projective transformation because all its point stabilizers must be nontrivial. The cross-ratio of two chosen points of one triple and two of the other varies, excluding that case as well.

Consequently the subgroup of order three is characteristic on the reduced group and its lift of order three is unique. All automorphisms descend to the $u$-line. Its four branch points $0,1,h,\infty$ have generic stabilizer the Klein four. Apart from $z=u$ (the base branch point), the respective possibilities and $F$-rows are
\[
\begin{array}{c|c}
 z=h/u&(-p,-q)\\
 z=(u-h)/(u-1)&(p-q,-p+q)\\
 z=h(u-1)/(u-h)&(p+q,p+q).
\end{array}
\]
None gives a nonzero multiple of the skew row even modulo the movement row. The test concerns literal single-point representatives with zero middle entry. It does not exclude divisors, modified tests after changing the middle entry by a separate torsion class, or arithmetic specializations.
