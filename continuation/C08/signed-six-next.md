# Excluding equality in the six-branch bound

**Result.** Under the hypotheses of C08/signed-six-one.md, the stronger bound is
$$
                  k=I_*+6-e\ \ge 7 .
$$
This note excludes $k=6$. It also gives local tests useful for larger systems, especially a calculation involving all three marked values in §4. Neither this nor C08/signed-six-twelve.md by itself excludes all branched degree-six curves.

Use python3 -B signed6next.py in this directory after the proof of C08/signed-six-one.md. It recomputes the numerical list, uses no saved tables and requires no external libraries. The transcript is signed6next.txt. The procedure uses the Python modules of that note plus signed6scan, signed6families, signed6edges and signed6net. No exploratory C++ computation is used.

## 1. The short list at 37

Use the notation and the three necessary linear conditions from C08/signed-six-one.md §§1–2. If $|u-y|>3$, cap the stronger of the two endpoint bounds at the weaker plus three. This is still necessary by the displayed-order proof there. No cap is needed in the surviving systems.

There are 63 profiles with $k=6$. When $(l_3,l_4)=(-1,-1)$ add the row shift $(-2,1,1)$ and then apply the hyperelliptic involution and coefficient conjugation at fixed $s$. This gives
$$
    (l_1,l_2,-1,-1)\longmapsto(2-l_1,2-l_2,0,-1),\quad
                   (A,B,\theta)\longmapsto(B,A,3-\theta).
$$
The other seven coordinates of the profile are unchanged. The coefficient conjugation reverses column indices. It preserves the signed rational structure, equivalently by changing $(s,Z,W)$ to $(-s,-Z,-W)$ on the rational-form curve. The hyperelliptic involution inverts the character. The image of every removed profile occurs in the retained list.

At the split prime $\zeta=10\bmod37$ the remaining 47 profiles have kernel dimensions $0,1,2,3$ with counts $25,10,11,1$. Apply the same binary discriminant test, counting at most twelve odd places if $e=0$, or at most $10-e$ odd places outside zero if $e>0$. Retain zero discriminants. There are 13 profiles with survivors.

In all 13 cases recompute the linear kernel over $E=\mathbf Q(\zeta)$ and check that the computed basis reduces exactly to the modular one. Use the following basis convention throughout, including the pencil coordinates in the tables. List Laurent coefficients with the non-$W$ part first, increasing $Z$ degree within either part, then decreasing $s$ degree. Use leftmost pivots and the successive standard vectors on the free columns. This convention depends only on the specified linear system.

The two systems of vector $(1,1,0,0)$ are respectively the second invariant quadratic and the pencil (4) of C08/signed-six-one.md §3. This is checked on their exact coefficients. The invariant case and $c=0$ are excluded there by the four cubic branches. For $c\ne0$ the argument of §4 of that note already yields at least thirteen odd places outside zero, exceeding twelve even without an improved zero bound. In the remaining eleven cases write $l$ and the final triple $(A,B,\theta)$ as follows.

| label | $l$ | triple | numbers of profiles |
| --- | --- | --- | ---: |
| 52 | $(0,1,-1,0)$ | $(2,2,1)$ | 2 |
| 60 | $(0,1,0,-1)$ | $(2,2,1)$ | 1 |
| 449 | $(1,1,-1,0)$ | $(2,3,1)$ | 1 |
| 450 | $(1,1,-1,0)$ | $(3,1,2)$ | 1 |
| 451 | $(1,1,-1,0)$ | $(1,2,1)$ | 2 |
| 460 | $(1,1,0,-1)$ | $(2,3,1)$ | 1 |
| 461 | $(1,1,0,-1)$ | $(3,1,2)$ | 1 |
| 462 | $(1,1,0,-1)$ | $(1,2,1)$ | 2 |

The full tuples are printed in signed6next.txt. In 451 and 462, the two profiles have identical exact normalized numerator bases. The norm scalar can be taken from either, since it changes the sextic discriminant by a square. In 52 the smaller kernel is spanned by the first and last basis elements of the larger. Thus there are seven pencils and a net.

## 2. Odd places at a smaller scale

Take the Bézout determinant of the two homogeneous partials of the norm sextic as in C08/signed-six-one.md §3. In the pencils let the coordinate of the member be $(1:t)$. Near an exceptional parameter write $t=t_0+h$, or use $(h:1)$ at infinity. All exceptional $t_0$ below are elements of $E$ or infinity. Use $0<|h|<1$ at 37, and work over a valued algebraically closed field of geometric constants.

Let $D(s,h)$ be the determinant and $j$ the smallest exponent of $h$ with nonzero coefficient. If this coefficient remains nonzero after reduction, its number of odd places gives a lower bound for the number of actual odd places. This follows by factoring homogeneous linear forms after dividing by $h^j$, as before. To improve this in one residue direction with coordinate $z=s-\sigma$ or $1/s$, replace the old contribution of this direction by a new lower bound from
$$
                         z=h^\nu X,\qquad \nu>0 .
$$
Scale the polynomial by the minimum power of $h$ occurring under substitution. Remove any common power of $X$ at zero. When the initial polynomial in $X$ has nonzero reduction, count its odd places at nonzero finite values only. Each such direction forces an actual odd place in the chosen open disc. This works with a fractional $\nu$ after adjoining roots of $h$. In the chart at infinity reverse through an even degree. All removed powers of $X$ are units in the nonzero directions being counted.

There are three variants in which an initial multiple root supplies several directions. They use $\nu=1$. Write the scaled expression as $T_0(X)+hT_1(X)+h^2T_2(X)+\cdots$, with integral coefficients, after removing a common monomial in $X$ from the whole expression. The following identities and divisibilities are tested in characteristic zero. Suppose $T_0$ is a unit scalar times $H^m$ with $\bar H$ squarefree and prime to $X$. Each residual root of $H$ has a unique nearby lift $\alpha$.
* For $m=2$ or $3$, if $T_1(\alpha)$ is a unit, put $X=\alpha+h^{1/m}Y$. Dividing by $h$ gives two or three distinct residual roots, all forcing odd places.
* If $m=2$ and $H\mid T_1$, use $X=\alpha+hY$ and divide by $h^2$. The two roots are simple provided $T_1'(\alpha)^2-2T_0''(\alpha)T_2(\alpha)$ is a unit.

These tests apply in the open disc of the selected nonzero initial root, disjoint from the others. All coefficients of $H$ are integral since $H$ is monic, the leading coefficient of $T_0$ is a unit and the power is verified exactly. The roots in use are simple by the indicated gcd checks.

## 3. The seven pencils

Write $\lambda=1+2\zeta=\sqrt{-3}$. The table gives all parameter lifts whose reductions survive. At $h=0$ in 449 and 460 with $t_0=\pm1$, $i=1$ and the leading coefficient of $M$ vanishes at one sign. By the leading-term calculation at $O$ in C08/signed-five-review.md §2 this coefficient is a base constant times $s^{e+h_O} C(s)^2$ where $C$ is the polynomial of intersections with $O$ of degree at most one. This would consume the sole intersection over one sign, impossible by the signed conjugation. In every other case at $h=0$ the leading or constant coefficient vanishes identically, incompatible with the degree-six orbit. These statements are checked exactly on the norm form. Hence §2 applies with nonzero $h$.

The base column counts the odd places of the first nonzero reduced layer in the unchanged coordinate. The column of local additions gives centre, scale exponent and number of odd places detected. The final column subtracts the base contribution of each centre used, which is zero except for the infinity centre in the second row. A paired sign in a row uses the same ordering throughout.

| label | $t_0$ | $j$ | base | local additions $(\sigma,\nu,\#)$ | total at least |
| --- | --- | ---: | ---: | --- | ---: |
| 60 | $0$ | 2 | 0 | $(1,1,6),(-1,1,6),(\infty,1,4)$ | 16 |
| 60 | $\infty$ | 0 | 12 | $(\infty,1,3)$ | 14 |
| 449 | $\pm1$ | 0 | 10 | $(\mp1,1,6)$ | 16 |
| 449 | $\infty$ | 2 | 12 | $(0,3,3)$ | 15 |
| 450 | $0$ | 0 | 12 | $(0,1,5)$ | 17 |
| 451 | $0$ | 3 | 14 | | 14 |
| 451 | $\pm1$ | 2 | 0 | $(\pm1,1/2,10),(\mp1,1,4)$ | 14 |
| 460 | $\pm1$ | 0 | 10 | $(\mp1,1,6)$ | 16 |
| 460 | $\lambda/3$ | 2 | 12 | $(0,3,3)$ | 15 |
| 461 | $1\pm\lambda$ | 0 | 8 | $(\pm1,1,6)$ | 14 |
| 462 | $0$ | 3 | 14 | | 14 |
| 462 | $(-\lambda\mp1)/2$ | 2 | 0 | $(\pm1,1/2,10),(\mp1,1,4)$ | 14 |

In 60 at the infinity centre the first row uses a double quadratic with the second-order test at both roots. The second row uses a triple linear factor with the first-order test. Both signs in 461 use a doubled quartic with the first-order test at three roots. Thus the table contradicts total ramification at most twelve in every pencil.

## 4. A net

Call the three basis coordinates $a,b,c$ in this section, and put $p=(b+c)/2$, $q=(b-c)/2$. The norm coefficients of $Z^6$ and $1$ are respectively
$$
                   a^2s^2,\qquad (c^2-b^2)(1-s^2)^4.
$$
Thus $apq\ne0$. Let $\mathcal D(s;a,p,q)$ be the homogeneous degree-twenty determinant in the new parameters after division by its integer content. Its degree in $s$ is at most eighty. It satisfies
$$
                 \mathcal D(-s;a,-q,-p)=\mathcal D(s;a,p,q).
$$
The three identities follow by direct calculation. The nine residues in the **original** coordinates $(a,b,c)$ are
$$
  (1,0,0),(1,0,18),(1,1,36),(1,18,18),(1,19,18),
  (1,36,36),(0,1,1),(0,1,36),(0,0,1).
$$

**Four reductions excluded by genus.** A reduced binary sextic with nonzero discriminant over $\overline{\mathbf F}_{37}(s)$ can have only horizontal components of geometric genus at most one. Indeed work over algebraically closed valued constants and the Gauss valuation on $s$, first moving infinity in the $Z$ coordinate to be off the reduced roots if necessary. By Hensel factorization each reduced irreducible factor gives a valuation of the original field having that factor's function field as residue. The genus observation of C11/six_integral.md applies. Briefly, any valuation on a rational field with transcendence-degree-one residue over the residual constants is Gauss in a suitable coordinate. The genus-one case is a quadratic extension of a rational field by a square root with four odd places. At the Gauss valuation of the rational subfield divide the radicand by a constant square to give it norm one. If the reduction is a square, each residue is rational by Hensel's lemma. Otherwise the residue extension is quadratic with at most four odd places by primitive factorization.

All residual ramification is tame because $37>6$. Hence a degree-$m$ component has total ramification at most $2m$, and every odd place of the binary discriminant contributes to that ramification summed over components. The three residues $(1,18,18),(1,19,18),(0,0,1)$ have a fixed linear factor at zero or infinity and twelve odd places. The other factors have total degree five and ramification at most ten. The residue $(1,0,18)$ has ten odd places away from zero. Its nonzero coefficient orders over zero are
$$
             (\deg_Z,\operatorname{ord}_0)=(0,0),(1,1),(3,1),(4,2),(6,2).
$$
The single lower slope $1/3$ forces all six roots to have poles of order $1/3$ with respect to $s$, and therefore every ramification index over zero is a multiple of three. This costs at least four more, impossible.

**The remaining reductions.** Up to the displayed symmetry and scaling they are, in the new coordinates $[a:p:q]$,
$$
                         [1:0:0],\quad [1:0:1],\quad [0:0:1].
$$
In the following local tests the order bounds hold in characteristic zero, before reduction at 37. Coefficient lists are in ascending order.

* At $[1:0:0]$ set $a=1$. In $\mathcal D(1+z;1,p,q)$ every term $p^i q^j z^k$ has $i+k\ge20$. Put $z=pX$ and divide by $p^{20}$. The reduction is $X^{12}$ times $[10,6,5,28,34,19,4]$ with six simple nonzero roots. The symmetry gives six more at the opposite sign. At infinity take $z=1/s$ and use $z^{80}\mathcal D(1/z;1,u+v,v-u)$ with $u=c/2$, $v=b/2$. Every term $u^i v^j z^k$ has $j+k\ge34$. If $b\ne0$ put $z=vX$ and divide by $v^{34}$. The reduction is $X^{30}(28+34X+10X^2)$ with two more simple nonzero roots. If $b=0$ then $u\ne0$ and instead
  $$
       \mathcal D(s;1,u,-u)/u^2
        =12s^2(1-s^2)^{18}(1-3s^2+9s^4)^2+uT_1(s)+O(u^2).
  $$
  The quartic has four simple roots away from zero and the signs modulo 37, and is prime to $T_1$ there. Around each lifted root $\alpha$, substitution $s=\alpha+\sqrt u X$ gives two distinct extra directions by §2.
* At $[1:0:1]$ set $a=1$ and $v=q-1$. In $\mathcal D=\sum p^i v^j R_{ij}(s)$ every term has $2i+j\ge2$. On the unchanged line, divide by whichever of $p,v^2$ has the larger norm (either in a tie). The reduction is a linear combination of $R_{10},R_{02}$ with the projective ratio given by the two normalized residues. None of the 38 combinations vanishes. Outside the sign $+1$ the odd count is ten for one ratio and eleven for the other 37. In the coordinate $z=s-1$ every monomial $p^i v^j z^k$ has $i+k\ge20$. Substitution $z=pX$ and division by $p^{20}$ gives $X^{12}$ times $[1,27,31,35,0,24,20,20]$ after reduction. This has five nonzero finite odd places, additional to those already counted.
* At $[0:0:1]$ set $q=1$. The unchanged reduction has eight odd places and order 26 at $+1$. All terms in $p,a,z=s-1$ have total degree at least 26. Choose $\delta$ among $p,a$ of largest norm, substitute $z=\delta X$ and divide by $\delta^{26}$. In each of the 38 projective directions of $(p/\delta,a/\delta)$ the homogeneous degree-26 part gives a nonzero polynomial. The numbers of nonzero finite odd places are $6,7,8,10$ with frequencies $1,1,6,30$ respectively.

This exhausts the net. Every case exceeds twelve odd places or the corresponding residual ramification bound.

## 5. Exact arithmetic

For the pencils signed6edges.py scales each norm by twelve and works in $\mathbf Z[\zeta]$. The determinant is recovered by interpolation on $t=0,\ldots,20$, using $s=2^{512}$ and balanced digits for the two coordinates in the integral basis. The degree in $s$ is at most 100. For a size check use the sum of absolute values of all coefficients in the two coordinates, which grows by at most an additional factor two under multiplication. The script checks each input coordinate is bounded by 4096 and the degree by ten. A sextic coefficient at $|t|\le20$ therefore has size at most $2\cdot11\cdot4096\cdot21^2<2^{26}$. The same bound holds with $t$ left as an indeterminate. A partial derivative coefficient has size below $2^{29}$, each Bézout entry below $2^{64}$ since it sums at most five differences of products, and the determinant below $2^{331}$. Thus decoding the interpolated coefficients is exact.

For the net signed6net.py carries out integer arithmetic with $s=2^{336}$, using the grid $0,\ldots,20$ in each of $p,q$ with $a=1$. Every input coordinate is an integer of absolute value below 32 and degree at most eight in $s$. Each sextic coefficient has size at most $9\cdot32\cdot61^2<2^{21}$, including e.g. $|p+q|\le40$ and $|p-q|\le20$ on the grid. For the symbolic expression the analogous bound is smaller. The determinant size is below $2^{272}$ and degree in $s$ at most eighty. In both interpolations integer divisions are checked. Modular arithmetic for odd counts uses polynomials of degree at most 100, so the multiplication shortcut of signed_pure.py using base $2^{24}$ has ample room at 37 since $101\cdot36^2<2^{24}$.
