# C11 · A trigonal quotient with two sheets over the second parameter

Provisional, 22 December 2026. We use the signed rational form of `paper/signedmodel.tex`, §8, on a geometrically integral curve $\Gamma/\mathbf Q$ of genus at most one. Suppose $d=\deg s=6$, the cubic character is geometrically branched, and $\Gamma$ is the normalization of its image in the signed model. Suppose $(s,Z)$ gives a degree-two quotient $G$, so $G$ has degree three over $s$. Then, with
$$
         v=\frac1{3u},\qquad R=1+3v^2,\qquad t=\frac{1-s^2}{sZ},
$$
one has
$$
                            3\le\deg_G t\le7.
$$
There is no rational point hypothesis. The exclusion of the lowest possibility, $\deg_G t=2$, is the new part. The same conclusion applies before normalization of the image if the preceding branched bounds through degree five hold, since a lower-degree image of a branched curve must itself be branched.

## 1. Form of the quotient

Write $\iota$ for the nonidentity involution above $G$. Geometrically it negates $W$ and inverts the cubic class since the product of the two $Y$ values is a cube. No fixed point of $\iota$ can therefore be a geometric branch of the cubic. By Theorem (signeddegrees:main), the branch points over each sign have $t^3=9$. At least one orbit of three conjugate values occurs at each sign. Its involutive mates are distinct, so there are exactly six points over each sign, all simple over the $s$-line. Hence $n=2$ in that theorem and it gives $2\le m=\deg_G t\le7$.

Both $t$ and $v$ are rational-form functions. They generate the field of $G$, since $Z$ is recovered from them over $E$. The signed double cover is geometrically given by the square root of
$$
 F=t\big(t^3(t^3+6R-9)^2-4R^3\big)
$$
as in `paper/signedbidegree.tex`. For $m=2$ the integral image in $\mathbf P^1_v\times\mathbf P^1_t$ has bidegree $(2,3)$. At either root of $R$ the cubic in $t$ is proportional to $H=t^3-9$. Therefore its equation over $\mathbf Q$ has the form
$$
               H(\alpha+bv)+R L(t)=0,\qquad \deg L\le3 .          \tag{1}
$$
Here $\alpha,b$ are not both zero and $L$ is nonzero and prime to $H$. We use the same letters for the degree-three homogenizations in $t$. Write
$$
              D=b^2 H^2-12L(L+\alpha H)
$$
for the discriminant of this quadratic in $v$. Its odd divisor has degree two or four according to $g(G)=0$ or 1. The ramification of $\Gamma\to G$ has degree at most four, and is zero for $g(G)=1$. The total ramification of $\Gamma\to\mathbf P^1_t$ has degree at most eight.

## 2. Disc counting in a quadratic tower

Use $p=23$ and geometric valuations throughout, extending constants as needed. An odd direction of a nonzero primitive reduction of $D$ forces an actual branch of $G\to\mathbf P^1_t$, by primitive linear factorization. Such a direction costs at least two in total ramification of the degree-four composition.

If there is no actual quadratic branch over some open residue direction on the $t$-line, the double cover has two smooth local sheets over the corresponding residue point, after removing squares in $D$ and rescaling. Indeed represent $D$ by a product of primitive linear factors for just its odd places, using a local chart in which those factors are units at that residue point. The equation $y^2=D$ is then étale there after adjoining constants. On either sheet the order of a nonzero reduced meromorphic function, normalized by its own Gauss norm, equals the sum of the orders on that sheet inside the open direction. To see this, extend the valued field to make all its actual zeros and poles rational and use the smooth local model at the residue point. The vertical divisor has been removed by normalization, and the closure of each zero or pole through the point is a section transverse to the special fibre. Restricting its divisor to the special fibre gives the assertion. In particular an odd order forces an odd place upstairs. This argument applies on smaller discs in a changed coordinate as well.

Consequently if the normalized $F$ up to squares has the same reduction up to scalars on both sheets at the generic Gauss point, every odd direction of that reduction costs at least two in total ramification. A direction with an actual branch of $D$ already costs two. In the unramified case of $\Gamma\to G$, each such odd direction must contain an actual branch of $D$.

## 3. Large $L$ is impossible

Jointly normalize $\alpha,b$ to be integral at 23 with at least one a unit. Suppose $L$ has Gauss norm greater than one. On concentric discs about $t=0$, the polynomial $w=tL(t)$ first has norm one on a strictly smaller radius. Write $t=c x$ on that disc. Its reduction $w_0(x)$ is polynomial of degree $r$ with $1\le r\le4$. At each finite direction where $w_0$ is a unit, rewrite (1) as
$$
              R=-tH(\alpha+bv)/w .
$$
This gives two étale sheets with reductions $v=\rho$ at the two roots of $1+3\rho^2=0$. These roots are outside $\mathbf F_{23}$, hence $\bar\alpha+\bar b\rho\ne0$. On each sheet
$$
          \overline{F/t^4}
             =81-4\Big(\frac{9(\bar\alpha+\bar b\rho)}{w_0}\Big)^3 .
$$
The three nonzero finite target values for $w_0$ are distinct. Their preimages include at least $3r-2(r-1)=r+2$ of odd multiplicity by counting the zeros of the derivative of the polynomial. They all lie in the unit directions just considered. Counting the two sheets separately gives at least six branch points of $\Gamma\to G$, impossible. Hence $L$ is integral.

## 4. Collapse of the quadratic

The discriminant $D$ in (1) is a constant times the product of two cubics $L-q_iH$, where $q_i$ are the roots of
$$
                        12q(q+\alpha)=b^2 .
$$
The roots are integral with distinct reductions by anisotropy of $3\alpha^2+b^2$ at 23. The two cubics have no common root. At least one of them has a repeated projective root in characteristic zero, since otherwise $D$ has six odd places. If $\bar D$ vanishes identically, $\bar L=\bar q_i H$ for one root and the other cubic has three distinct simple reductions at $H=0$. Hence $G$ has genus one and $\Gamma\to G$ is unramified.

If $b$ is a unit normalize $b=1$. On the collapsed Gauss fibre both sheets have the same reduced value $v=-1/(6\bar q_i)$ and $F$ has ten simple zeros in residue. The check enumerates the 22 nonzero values of $\bar q_i$, with $\bar\alpha$ given by its equation above. Each direction would need a branch of $D$ by §2, impossible.

If $b$ is a nonunit normalize $\alpha=1$. In the case $\bar L=-H$ both sheets have $\bar v=0$, and $F$ reduces to $t(t^3-1)^2(t^3-4)$. Its four odd directions are disjoint from those of $H$, already containing three branches of $D$. In the case $\bar L=0$, $v$ has norm greater than one on each Gauss extension by (1). Thus $F/v^6$ reduces to $-108t$. Its two odd directions, zero and infinity, are again disjoint from those of $H$. Both alternatives contradict the four available branches.

## 5. The remaining finite tests

When $b$ is a nonunit, $\alpha=1$, $\bar D\ne0$, the common reduction of the square class of $F$ on the two sheets is represented by
$$
  D_1=t L C,\qquad C=t^3 L(L-6)^2+4H
$$
in residue. Indeed $R=-H/L$ in the reduced equation. The discriminant on the base is represented there by $D_0=L(L+H)$. Both are nonzero. By §2 the union of their odd places has size at most four. One of $\bar L,\bar L+H$ must have a repeated projective root. A repeated root of a nonzero cubic is rational over the residue field, so it suffices to enumerate
$$
   \bar L=W^2 V\quad\text{or}\quad W^2 V-H,
$$
where $W$ runs over the 24 normalized linear forms and $V$ runs over all binary linear forms over $\mathbf F_{23}$. The test in `b0_more.py` returns just $0,-H$, already excluded.

For $b$ a unit take $b=1$. Put $x=R/H$, $z=1/x$ and
$$
             J=3\alpha^2+1,\qquad B=6\alpha L-H,\qquad C_0=3L^2 .
$$
Now $Jz^2+Bz+C_0=0$, and $F/(tH^2)=\Phi(z)/z^3$ with $\Phi=t^3z(z+6)^2-4H$. The remainder $J^2\Phi=U z+V$ modulo the quadratic is
$$
  U=t^3(B^2-C_0J-12JB+36J^2), \qquad
  V=t^3 C_0(B-12J)-4J^2 H .
$$
The norm of $\Phi/z^3$ is $N/(J^2 C_0^3)$, where
$$
                       N=C_0U^2-BUV+JV^2 .
$$
Up to squares and scalars the norm of $F$ is therefore $N$. It has at most four odd places and none if $D$ has four. This follows by pushing forward the odd places from $G$, since residue degrees are one over geometric constants.

The test in `six_x.cpp` checks all $23^5$ choices for $\bar\alpha,\bar L$. It allows zero reduced polynomials and otherwise requires $D,N$ each to have at most four odd places including infinity, with $N$ having none when $D$ has four. There are 25 survivors. Of these, 22 have $\bar D=0$ and one has $\bar L=0$. The latter cannot occur as both cubics $L-q_iH$ reduce to nonzero scalar multiples of $H$ and thus neither can have a repeated root.

The last two are
$$
                  (\bar\alpha,\bar L)=\pm(1,18+15t^3).
$$
In both, the odd degree of $D$ in residue is four, forcing $g(G)=1$. The polynomial $N$ is a nonzero scalar times the square of
$$
         S=1+5t^3+5t^6+16t^9+22t^{12}
$$
in residue. Its square root has a simple factor $W=13+t^3+22t^6$ of degree six. This is coprime to $tHDL$ and subdivides into six distinct geometric roots. Moreover $W$ divides the reduction of $C_0^3\operatorname{Tr}(\Phi/z^3)$. This last formula is evaluated in `six_lift.py` by $x+x'=-B/C_0,\ xx'=J/C_0$. At any of these six roots the two sheets are smooth and the function $\Phi/z^3$ is regular. Its norm has order two and its trace vanishes. Thus both residual values vanish and each has order exactly one. This forces a branch of $\Gamma\to G$ on each sheet, contradicting unramifiedness.

Run `python3 -Bu verify_six_two.py` to reproduce the finite checks. The proof excludes only $m=2$ and leaves the trigonal cases $3\le m\le7$, as well as degree-six cases where $(s,Z)$ does not give a quadratic quotient.
