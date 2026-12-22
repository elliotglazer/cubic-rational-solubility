# Coincident local signs at three

Here the global quadratic ν is independent of the cyclotomic sign χ, with
$\nu_3=\chi_3\ne1$. We study lengths $(2,2)$, anisotropic residual plane, in direct.md. This is a local supplement, not yet a complete extension. In particular one must distinguish the two components of the first equation in middlefour:cochains. A difficulty in the component paired with the ordered column does not follow just from the other component. All absolute depths here have $v(\lambda)=1$ and $\lambda^2=-3$.

## 1. The four-label possibilities

Take $K=\mathbf Q_3(\lambda)$ and $H=K(i)$ with $i^2=-1$. In $K^\times/K^{\times3}$ use the basis
$$
         L=[\lambda],\quad Q=[2],\quad Z=[\zeta],\quad n=[1+\lambda^3].
$$
The first two are invariant for the involution on K, the last two anti-invariant. In that order the nonzero cross pairings are
$$
                    L\cup n=Q\cup Z\ne0.
$$
Indeed $L\cup Z=0$ by Steinberg applied to $\zeta$, and $Q\cup n=0$ by the unit bound. For the equality use Steinberg on $\lambda(1+\lambda^2)$, whose class and complementary class are $L+Q$ and $Z+Q-n$. In the notation of direct.md §1 all three coordinates of B, and the scalar first space, have coefficient χ locally. On restricting from $\mathbf Q_3$ to K these use the **invariant** cube classes on every coordinate. The opposite first groups use the anti-invariant classes, as do the next letters of a lift with zero first obstruction in the corresponding coordinate. Thus the first sign used in result.md §2 is projectively trivial here.

Suppose we have the Picard model, or the first and second transport of sextic.md §§4–5. Use the four labels $x,y,0,1$, in that order, and the three basis vectors
$$
   e=(1,1,-1,-1),\qquad f=(1,-1,0,0),\qquad g=(0,0,1,-1).
$$
All four of $a=[x],b=[x-1],c_1=[y],d_1=[y-1]$ are invariant. Indeed $a+d_1=b+c_1=A$ is invariant, as are $p=a-c_1,q=a-b$. Also $x-y$ is a cube. The majority scalar class is $C=[c]+A$ for Picard coefficient c, and the first scalar digit is $\tau=-C$ in the evaluation convention. If $p=0$ the first digit on the planes is $\tau$ on the diagonal and zero across the two plane directions, with
$$
  N e=(\tau-A)e-qg,\quad Nf=\tau f,\quad Ng=q e+\tau g.       \tag{1}
$$
One can use a different common choice of unit for the digit as long as one uses it on the matching scalar. Formula (1) follows by applying scalarkummer:cochains to these three columns.

The movement at three has rank at most one. Here is the classification giving this assertion. For a label z such that $[z],[z-1]$ are both invariant, its positive distance to zero or one, or its positive height $-v(z)$, must be 2 or at least 4. Indeed the class of a unit one to exact depth 1 or 3 cannot be invariant over K. An invariant unit is a signed unit times $1+j\lambda^2$ modulo $\lambda^4$. A unit cube is a signed unit modulo $\lambda^4$.

Interchange the two pairs if necessary so $n_0=v(x-y)\ge0$. This changes the normalized x,y by an affine transformation with cube scale and preserves all the first assertions.

* For $n_0>0$ and y near 0 or 1, put the near label at 0. Both x and y are near zero. Then $n_0\ge6$ since $p=[(x-1)/(y-1)]$ cannot have exact grade three. Hence $p=0$. If the positive depths are unequal, the shallower depth is $n_0$, and $x/y$ being a cube gives a depth difference divisible by three. The difference cannot equal three, since $x-y$ is a cube and the shallower label has invariant class. Thus both label classes vanish and $q=0$. For common depth m put $k=n_0-m$. Either $k=0$ with opposite leading residues, or $k\ge4$ by the cube test on $x/y$. When $k=0$ the two label classes are $-Q$, since $x/y=-1\bmod\lambda^4$ and $x-y$ is a cube.
* For $n_0>0$ and y a unit away from 1 we again have $n_0\ge6,p=0$, and q belongs to $\langle Q\rangle$. For y of height $h>0$ both labels have height h, and $p=0$ by $n_0+h\ge5$. Here q is zero except possibly for height two, when q belongs to $\langle Q\rangle$.
* For $n_0=0$ order the pair so $x-y=1\bmod\lambda^4$. If y is of height h, the class of $(x-1)/y$ vanishes. Also $[x]-[y-1]$ is a multiple of Q, since both have the same valuation. Thus $p=q$ on the Q line. For integral y the three reductions are as follows. If $y\equiv -1$, then x is near 0, and the cross equation forces its depth divisible by three, hence at least six. Therefore $[x-1]=[y]=0$ and $[x]=-[y-1]=-Q$, giving $p=q=-Q$. The case $y\equiv1$ interchanges by $T\mapsto1-T$ and swapping the pair. If $y\equiv0$ then both $y,x-1$ have positive depth. If either has depth two both do, violating $v(y)+v(x-1)\equiv0\bmod3$. Thus both have depth at least four, $[x]=[y-1]=0$ and $[x-1]=-[y]$, giving $p=-q$.

## 2. The isolated gap including depth four

Suppose x and y are close together near zero, at equal depth $m=2$ or $m\ge4$ and $k=v(x-y)-m\ge4$. Put $\mathcal D(C)$ for the first scalar condition over the sign field. The ordered axis here is f. At any field and twist,
$$
                           f\mathcal D(C)\subset L_P
$$
purely by scalarplane:one applied in the integral disk $T=y+(x-y)u$. All movement is on the q entry. In particular the actual marked top over the original sites is $f q$, after multiplying the entire mark by a common unit if necessary. Denote the corresponding actual middle character by δ. It has additive coefficient and is defined over $\mathbf Q_3$. It is a character since the movement has rank one.

Write $B_e,B_g$ for the e and g second entries of the normalized Tate action on a lift of f with the common scalar divided out. These are characters, independent of twist. Use signed adapted lifts so that both are anti-invariant over K. The diagonal second reading on f is zero by Hermitian unitarity since the first normalized digit kills f. In particular at any scalar with $\tau=q$ the λ-division Kummer of the f point has first $fq$, its f second precisely the scalar torsion second, and e and g seconds $B_e,B_g$. The last two assertions use the same scalar frame. Equivalently take the two Tate actions minus identity on the respective constant basis vectors, divided by λ. A fixed change of transverse lifts can add a linear combination of the first readings in evaluation coordinates, which does not contribute to the anti-invariant readings here.

Here is the central sign needed below. In the coordinates of middlefour the plane metric relative to e is $G=-I$ and $r=(0,-q)^t$ locally. Normalize the global mark by a common unit so that
$$
           J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
On the local group, $D_{gf}=B_g$ in the notation $D$ of middlefour. In fact the scalar plane minus the threefold plane, divided by $\lambda^2$ and multiplied by $G$, gives this entry. The first digit kills f after scalar normalization. On a global positive commutator z of two elements having r entries $(1,0)^t,(0,1)^t$, in that order, we have
$$
       D_{gf}(z)=1,\qquad
       \delta_J(z)=-2J_{12}=-1.
$$
Both assertions use the commutator $aba^{-1}b^{-1}$. Thus in the local rank-one subgroup the sum $\delta+B_g$ factors through q, since both readings factor through the lines and the commutator spans their center. It is anti-invariant over K whereas q is invariant. Consequently
$$
                             \delta=-B_g.                     \tag{2}
$$
This sign uses normalization of the marked *top* as $f q$. It does not require a normalization of the generator of the line center.

### 2.1. Two endpoint readings

The two readings $B_e,B_g$ are proportional respectively to the sum and difference of
$$
          [V(R)]-Z,\quad [V(S)]-Z,\qquad
          R^3=x/y,\quad S^3=(x-1)/(y-1),\quad
          V(t)=\frac{1-\zeta t}{1-\zeta^2t},                   \tag{3}
$$
using the closest roots. More precisely if only the first V term is visible on a given grade, then on that grade $B_e=-B_g$.

For this assertion use the calculation of result.md §4 at $C=0$. The two external indices give separate readings $-2([V(R)]-Z),-2([V(S)]-Z)$ up to one common unit. On differences the sum of all four B entries of scalarkummer:coord is a linear function of the first differences and therefore zero at the two endpoints. To see the linearity, put $l=l_{ij}$ and use the character $D_{ij}+D_{ji}+(a_i-l)(a_j-l)$ on the twice-punctured base. Its geometric part is linear in the two normalized first entries, and its constant cancels on differences. The remaining quadratic sum is $(\sum_i a_i)^2/2$, constant as well. Thus on the two-endpoint difference the e coordinate is $-2(B_3+B_4)$ and the g coordinate is $(B_3-B_4)/2$. Here $B_i$ are the evaluation entries before projection. This proves the relative minus sign without a convention on the unit of the Kummer map.

For the interaction of the two external indices orient the pair with T in the numerator. The argument $\xi$ has positive depth $m/3$ and changes relatively to depth at least $k-2$. The change of V is therefore relatively of depth at least $1+m/3+k-2>3$. The U ratios of scalarkummer:cochains agree to depth at least two. Comparing their cube roots as there proves cancellation. Reversal gives the other orientation. These computations compare the endpoint readings in evaluation coordinates. On identifying the f branch difference with the signed f vector, any ambiguity from a lift is a first-digit coboundary. Its entries are invariant cube classes. In (3) the anti-invariant components therefore give the exact signed readings up to one common nonzero scalar. For clarity, the two external computations use the same endpoint f, whose nonzero identification follows either by the branch description or by the top entry at a nonzero C. A change of the common scalar itself does not change the normalized readings.

The two indicated V deviations have depth at least $k-3$ and $k+m-3$ respectively. The first has nonzero leading term when this grade is one or two, by the fractional-linear determinant. For $k=6$ we have $m\equiv0\bmod3$ and q a unit. At $k=5$ the first reading has nonzero second grade and the second is zero. This is impossible for $B_g$ by sign, since its first-digit ambiguity is a multiple of q of nonzero valuation. For $k=4$ we have $m\equiv2\bmod3$. On the first grade we obtain $B_e=-B_g$ and $B_g\ne0$. This last conclusion depends only on the normalized first-grade readings.

In the auxiliary fourfold case the error of sextic.md §5 on the pair disk is actually zero modulo linear functions of the first entries. In the minimum-distance coordinate all sections in the disk differ to depth at least $m+k$. The fifth cube-root arguments thus change relatively to depth at least $4+m+k-2$, and the V ratios to depth at least $4+m+k-3>3$. Reversal gives the specified linear allowance. In particular no unramified error is introduced for large k paired with a nonunit q.

### 2.2. The depth-four case forces a nonpure transverse row

Assume $k=4$ and keep an original comparison over K or H. Here $v(q)\equiv v(A)\equiv 2\bmod3$. Since $q\in\mathcal D(C)$, C has nonzero valuation.

First, C cannot have valuation 1. Suppose it does. Then $q+C$ is a unit in $\mathcal D(C)$, hence of depth at least two. Consequently C has no first unit digit after removing its power of λ and Teichmüller unit. In this case the scalar unit space of $\mathcal D(C)$ consists exactly of the grade-two evaluations with no third-grade term in these coordinates. Indeed solve $s(s-1)=z^3/C_{\rm rep}$ near zero with $v(s)=2$ and arbitrary leading residue. The leading term of s is a power of λ times a Teichmüller unit with relative error of depth at least two. The evaluations $[1-s]$ exhaust the unit condition by dimension. In particular $Q\in\mathcal D(C)$.

The first Kummer space of the threefold contains $(e-g)Q$ purely. For this take $T=1+u$ with $v(u)=1$ at the Picard coefficient $[c]=C-A$ of valuation 2. Solve the point equation at 1 by its unit derivative after removing c. Relative to the branch at 1 the first three entries are all $[1+u]$ through grade two, and the fourth is zero through that grade. With opposite leading residues $1,-1$ the two u have no term at depth two. Indeed the product $(1+u)(1+u-x)(1+u-y)$ after the separate u factor has no first unit digit. More precisely the two values of u are opposite modulo depth four: the product has the form $a_0+a_1u+a_2u^2+u^3$ with $a_1,a_2$ of depth at least two. Take opposite numerators $w^3$ in the point equation. Adding the two evaluation differences therefore gives the same nonzero second-grade class on the first three entries, zero on the fourth, with no third-grade term. Here the linear contributions from the relative shifts by x or y cancel, and $1-u^2$ has no third-grade term. The common class spans Q. The incidence vector $(1,1,1,0)$ is $e-g$.

Take now a two-letter lift of $fq$ obtained from the f torsion lift over $f\tau$ by adding a lift of $f(q+C)$. For the latter use the above grade-two samples s in the pair disk $T=y+(x-y)s$ relative to the branch at y. Their first f entries are $[1-s]$ up to a unit. Their e and g second entries are of depth at least two. Indeed the normalized cube-root arguments from the two external labels to the two internal ones change relatively to depth at least four, because the relative change before taking roots has depth at least six. The V ratios therefore have depth at least three. For the interaction of the external indices use §2.1. The other quadratic terms on the external entries cancel since their first entries and the internal sum are fixed. The sum of all four second entries is linear in the first differences as proved above. Thus both e and g entries have the claimed depth, including the possible linear changes by the first entries. These are all integral-disk calculations.

Compare with the actual local marked lift and shorten the difference by λ. Its e entry modulo depth two is $\delta-B_e$, hence zero by (2) and §2.1. Its g entry is $-B_g$ up to terms of depth at least two and a scalar Kummer over zero top. The latter pairs trivially with Q since $Q\in\mathcal D(C)$. The resulting pairing of this first Kummer difference against $(e-g)Q$ is nonzero by §2.1 and the perfect grade-one against grade-two pairing. Over H the pairing of the two base classes is multiplied by two. This is a contradiction. No assumption that C descends to $\mathbf Q_3$ was made.

Consequently C has valuation 2. If $gq$ were pure, (1) would give the pure middle $e(\tau-A)$ of nonzero valuation. But now the Picard coefficient is a unit modulo cubes. At $T=1+u$ take $v(u)=3$ with arbitrary leading residue by the same simple-root argument. The variation from the branch at 1 has e coordinate unramified and nonzero for a suitable residue. This contradicts orthogonality. We conclude
$$
                           gq\notin L_P.                       \tag{4}
$$

### 2.3. The ordered test

Use the ordering of direct.md §6 with $f=J e_\beta$, so the ordered α has zero local reading, β is proportional to q. The first conditions $FR\subset\Pi$ and $f\mathcal D(C)\subset\Pi$ hold at the split original sites, the first by movement and the mark, the second by isolation. Any symmetric row in the primary radical has discrepancy zero on each pure middle by the extra independent middle tests there. For $k=4$, (4) forces its first plane at three to be a multiple of the mark. In this case the discrepancy vanishes against all pure $f\mathcal D(C)$ rows. Indeed subtract the corresponding multiple of the genuine mark. Its second f entry now belongs to the scalar first space and therefore pairs trivially against these tests.

For $k\ge6$, use scalarkummer:isolated. In the present near-zero case the external-external term needs the estimate of §2.1, which is uniform for the integral pair samples. For $k\ge7$ the second g entry above any pure f sample is in the scalar space, since the external-internal V deviations have depth at least four. At $k=6$ there can also be an unramified term, which pairs trivially with the unit q. Thus the same ordered discrepancy vanishing holds without (4). In all cases $L_P\cap(e\oplus f\mathcal D(C))$ is spanned by these pure rows and the pure middle. This verifies the smaller ordered test, including the plane division in the f direction. It leaves the equation for the other plane division to the higher permutation comparison under development in C23.

## 3. Three equally distant interior labels

This is $m=n_0\ge6$ and $k=0$ in §1. Thus
$$
              p=0,\qquad q=A=-Q,\qquad x/y=-1\bmod\lambda^4 .
$$
The ordered-test axis is now **g**, which means $g=J e_\beta$ up to a unit, in the notation of C23/permutation. We verify its full smaller test. As in §2 use split copies of the original K or H comparisons.

For $w=e-g=(1,1,1,0)$, the functional given by scalar product with w is a multiple of the class
$$
               \Lambda(T)=[T(T-x)(T-y)].
$$
It belongs to the line of $[c]=C-A$ over every finite extension, on the given point equation. Indeed if $v(T)\le3$ then $(1-x/T)(1-y/T)$ is a cube, even at the endpoint $v(T)=3$ since $v(x+y)\ge m+4$. Otherwise $T-1$ is a cube. The assertion passes to norms and hence to the whole Kummer space, as in sextic.md §4. Since $[c]\in\mathcal D(C)$ by the movement hypothesis, duality gives
$$
                         w\mathcal D(C)\subset L_P.
$$
Consequently $g\mathcal D(C)\subset\Pi$ and every row of the smaller test is a sum of a pure middle and one of these w rows. As before the two movement projections are available by the torsion and the mark.

The two endpoint characters $B_e,B_g$ of §2, and hence δ, are unramified. Use the computation of §2.1 with $R\equiv-1\bmod\lambda^2$ and $S\equiv1\bmod\lambda^{m-2}$. The deviations of V have depth at least three since $V(-1)=\zeta$, with unit denominator there. To justify the external-external term when $m=6$, orient this pair with T in the numerator as before. Both arguments have depth $m/3\ge2$. Choose the cube roots on the unit side compatibly, so their change has relative depth at least $m-2$. The U quotient is one to depth at least two and the V quotient to depth at least three by the determinant. Its cube root can be chosen one to depth at least one. On inertia such a cube root changes relatively to depth strictly greater than one, since the residue of its deviation divided by λ is fixed. The two roots of unity in the D formula therefore agree on inertia. The internal-external calculation still uses only limits at the branch points with cube arguments, since $[x]=[y]$ and $[x-1]=[y-1]$. This proves the unramified assertion including the endpoint, after taking the signed components. The extra terms of sextic.md §5 do not change it.

We claim
$$
                     \delta\cup\mathcal D(C)=0.               \tag{5}
$$
If δ is nonzero, pair the actual two-letter mark with the division of the middle kernel point, also through two letters. The middle term at the first-order pairing is a unit times $\delta\cup(\tau-A)$. The term involving the second f entry of middle division is zero, since that entry is a signed unit times $B_e$ by the second-order isometry and the vanishing of the normalized first f row and column. This uses the adapted orthogonal lifts, or equality up to invariant first-digit corrections removed in the signed coordinates. It pairs with the unit q. The g second of the mark is scalar Kummer over zero and pairs trivially with q. There are no other terms, since the digit and the zeroth-order rows have no f cross pairing. This gives $\delta\cup(\tau-A)=0$, so C is a unit. All scalar evaluations are then units and (5) follows. The case $\delta=0$ needs no restriction.

If $gq$ is not pure, every globally pure symmetric row is locally proportional to the marked row. Subtracting this multiple of the marked continuation leaves a scalar second over zero on the plane and a multiple of δ in the middle, since the pointwise symmetric middle primitive is zero on this restriction. The test on w now follows by (5) and scalar duality, and its pure middle part holds by the extra original readings in the primary pairing.

In fact the same conclusion applies if $gq$ is pure. The functional $\Lambda$ shows that $[c]$ must be a nonzero multiple of q. The choice $C=0$ cannot contain q in the scalar condition over K or H, by the additive first space for zero coefficient over K and restriction-corestriction. Thus $C=-q$, $\tau=q$, and (1) gives
$$
                         Ne=-qg,\qquad Ng=q(e+g).
$$
In particular $e q$ is a pure middle test. A symmetric row whose first projection after subtracting a multiple of the mark has top $gq$ has nonzero discrepancy against this test. To see this subtract the genuine continuation of **minus** the middle kernel division. Its first letter is $gq$. The e second of the symmetric trial is $q^2/2$ by the pointwise primitive with $r=(0,-q)^t$. The actual minus-division has e second
$$
                         q^2/2-c_{\rm cyc}/2,
$$
where $c_{\rm cyc}$ is the second digit of the cyclotomic similitude, a nonzero multiple of Z. Indeed for an adapted orthogonal lift of e the coefficient of $\lambda^2$ in the unitary similitude on that column is twice its diagonal second entry minus the norm of the first column, in the metric divided by the e norm. That first-column norm is $-q^2$. The character $c_{\rm cyc}$ is the Kummer reading of adjoining ninth roots of unity since $\lambda^2=-3$. The mark subtracted in making this test changes the discrepancy in the e coordinate only by a multiple of δ, unramified. Thus the discrepancy pairs nontrivially with $eq$, since $Q\cup Z\ne0$. Such a symmetric row cannot belong to the primary radical, by the independent old pure middle readings. This proves the required smaller test in every case.

For unequal inner depths in the same triple of §1 the movement vanishes. The nearer label and 0 are isolated together by a gap at least six. Their pair coefficient agrees with C since all label differences are cubes. The pure pair scalar first image thus projects onto a fixed nonzero plane line. This is enough for the ordered-axis condition, with the full discrepancy assertion automatic at zero movement.

## 4. Two opposite close pairs

Here $v(y),v(x-1)\ge4$, $h=[y]=-[x-1]$, $A=0$. Put
$$
                    u=f+g,\qquad w=f-g .
$$
The normalized first matrix is zero on w and exchanges e and u with the same coefficient up to the common choice of sign. In particular the marked top is $w h$ up to a unit and the plane metric in this basis is scalar. The exact first space is
$$
 L_P=(e-u)\mathcal D(C-h)\oplus(e+u)\mathcal D(C+h)
                       \oplus w\mathcal D(-C).                 \tag{6}
$$
The first two summands follow from the integral isolated-pair calculation, applied separately at $y,0$ and $x,1$. For the third, one may use $T$ outside both open disks at 0 and 1. The equation there is equivalent to $T(T-1)$ having class C and the only nonconstant projected direction is w. The coordinate on it is a unit multiple of $[T/(T-1)]$. We also have $wC$ by torsion. These generate the scalar condition at $-C$. Indeed any sample in the disk at zero can be inverted, and for the disk at one use $1/(1-T)$, preserving $[T(T-1)]$ and changing $[T]$ by sign and a multiple of C. This proves (6) by dimension. It applies unchanged after the transport of sextic.md §4.

Let the common scalar be divided out of the actual Tate action on P over K and write the result as
$$
                   R=1+\lambda N+\lambda^2 B+\cdots .
$$
Use lifts adapted to the sign. Put $Bw=B_e e+B_u u$ on reduction. There is no w entry by unitarity. Both coefficients are anti-invariant characters since $Nw=0$ and are independent of twist. Moreover
$$
                     h\cup B_e=h\cup B_u=0.                    \tag{7}
$$
Indeed use the column w to the next order. The first column there is literally zero, so the order-three coboundary is $-N\cup Bw$ with no carry term. This can also be seen by subtracting the w column of the identity, dividing the difference by $\lambda^2$, and using just reduction modulo $\lambda^2$ on the resulting cocycle. The normalized middle of the mark δ is a unit multiple of $B_u$, by the same central commutator as (2). Here the plane sign of the metric may change the unit. The difference would be a multiple of h and has the wrong sign. This argument avoids any restrictions on the two depths beyond those in (6).

The case $h=0$ is immediate from (6) with the axis u, retaining the old comparison. In the remaining cases the scalar condition and the marked first row imply
$$
                      h\in\mathcal D(C)\cap\mathcal D(-C).      \tag{8}
$$
If $v(h)\ne0\bmod3$ this forces $C=\pm h$. Indeed both coefficients must have nonzero valuation and the unit directions of the two scalar spaces have disjoint leading grades. Thus their only common direction is C.

### 4.1. Changing the sign of a nonunit coefficient

For nonunit h take all original factors over K with the coefficient $C=\pm h$ of valuation **two** modulo three. This is allowed even if the original comparison used the other sign. We verify the actual marked comparison and the Brauer sum.

Over K, $\mathcal D(0)$ is the entire anti-invariant space, $\mathcal D(-C)$ the entire invariant space, and $\mathcal D(C)$ is the sum of the line h and the anti-invariant line annihilated by h. These assertions follow from the scalar grades, or the loop below. In particular
$$
                \Pi_u=H^1(K,\mu_3),\qquad
                \Pi_w=\langle L,Q\rangle .
$$
Both invariant plane coordinates are unrestricted on projection. The ordered-test axis is u. By (6), the only pure planes on the movement line are multiples of the mark. On the smaller test, a row with plane in $u\mathcal D(C)$ has middle in $\mathcal D(C)$ as well. Indeed its two components are the sign parts of its u coordinate with at most a change of sign.

Take the multiple of the division of the w kernel point giving the first row $wh$, and take the same multiple of the scalar torsion division on its matching scalar coordinate. In the second letters their w projections agree by unitarity after scalar normalization. The remaining two threefold entries are the same multiple of $B_e,B_u$. The required correction to the e entry is in the anti-invariant line of $\mathcal D(C)$ by (7). Add a Kummer lift multiplied by λ on the threefold using the axis of (6) whose coefficient is zero. This corrects e, changing u by an element of this same line. The u discrepancy can now be removed by a scalar Kummer over zero first entry. This gives the entire two-letter comparison with the marked middle. All these choices use the prescribed sign parts, by the choice of adapted lifts and averaging over the order-two sign. Extend the lifts to three letters by the same actual points. The plane errors relative to the graph target of middlelocal:prescribed are invariant characters, since the lower steps agree, including the marked middle. Both can be corrected by adding $\lambda^2$ times threefold Kummers using the displayed projections. Their simultaneous correction needs no condition on the third middle. This proves the actual local comparison.

For the original and the replacement data the initial Brauer value vanishes. In the rank-one computation of middlestart:unram the additional primitive beyond the square primitive is a multiple of δ and h. Both pair trivially with $\tau=\pm h$ by (7). This proof works after further extension and applies to both original directions by (8). Thus any original extension of K can be replaced by the corresponding number of K copies. Finally for the symmetric smaller test subtract the local multiple of the mark. The remaining middle is a multiple of δ and the remaining plane is a scalar continuation over zero. Both pair trivially against the smaller test by (7) and the middle inclusion proved above.

### 4.2. Unit movement

Suppose $h\ne0$ is a unit. We may first replace every H factor with C over K by two K factors. Indeed restriction of the graph target for the coefficient over K gives the actual comparison over H. Trace of a lift and multiplication by the inverse of two gives the comparison over K, keeping the same target. The local Brauer value over H is twice that over K, since changing scalar continuations with fixed first entries pairs trivially against each of them. This uses the same scalar and original frames under restriction. Retain all other factors.

For these remaining fields and coefficients (8) implies that $C$ is a unit,
$$
                     \mathcal D(C)=\mathcal D(-C),
$$
and exactly one of $\mathcal D(C+h),\mathcal D(C-h)$ contains h. Here are reproducible finite checks, using the unit basis and loop of scalarplane:one. Set $h=[4]$, which suffices up to sign. For each degree one or two use all scalar lists obtained by starting with C and adjoining $[u]$ for $u=\lambda^j a$, $a$ a unit modulo nine, $0\le j\le3$, $u-1$ a unit, to the list indexed by $-[u]-[u-1]$. Take spans. In degree two discard C with both coordinates involving i zero. Filter by (8). In degree one the remaining six C are the classes $\pm[4]+jn$, $j=0,1,2$. In degree two the remaining six are $\pm[1+3i]+jn$. For all twelve the rank of the concatenated two opposite lists equals the individual rank, and the sum of the two membership indicators for the shifted lists is one. For nonunit h the degree-one lists of (8) are exactly $\pm h$, with the sign parts described above. The small check is recorded in cyclo.py.

Consequently by (6) we have the pure ordered axis $w\mathcal D(C)$. Again all pure movement planes are locally proportional to the mark, and the smaller test vanishes on the ordered axis by subtraction of the genuine mark, and on the pure middle by the extra primary readings. This uses one ordering throughout the original comparisons, including places where the two tangent choices give distinct coefficients.

## 5. The two original pairs at height two

Now $n_0=0$ and $v(y)=-2$. The ordinate $T/y$ gives the labels in original order
$$
                 1+a',\quad 1,\quad 0,\quad a,\qquad
                 a=1/y,\quad a'/a=1\bmod\lambda^4 .
$$
We have $A=2[y]$, the new equation coefficient is $C+[a]$, and $p=q$ is a nonzero multiple of Q. Use
$$
                 u=f-g,\qquad w=f+g .
$$
The movement is proportional to $u q$ and the mark to $w q$. Choose **w** for the ordered test. The essential fact will be that the terms pairing a w row with a u trial can be evaluated after replacing $a'$ by a in the normalized second coordinate. The following calculation only needs the answer modulo characters annihilating q.

At every original site of degree two over K with C already over K use two K copies, justified in §4.2. In the other degree-two sites C comes from one of the quadratic fields fixed by $s$ or $st$, where $s(\lambda)=-\lambda$, $s(i)=i$, and $t$ fixes K and negates i. This follows from the original tangent algebra and the common scalar parameter. Let $\mathcal U$ be the subspace of cube classes annihilating q. On H it consists of those whose first unit grade, after removing a power of λ and Teichmüller unit, is imaginary. On K it consists of those with zero first grade. This follows from the complementary-grade pairing and $L\cup Q=0$. In particular C and the classes of all nonzero label differences belong to $\mathcal U$.

Write M for the maximal unramified extension of the given field with cube roots of all classes in $\mathcal U$ adjoined. A character which vanishes on $G_M$ lies in $\mathcal U$ by Kummer theory, since the unramified line is already included. In what follows any unit one to depth at least three has a cube root in M by the residue equation. We may also use the henselian maximal unramified field directly without completion.

### 5.1. A second-coordinate comparison

Use first either a branch section as a limit of nearby sections, or a section in one of the two pair disks, of the form
$$
        T=a s\quad\text{or}\quad T=1+a'(1-s)
$$
in the rescaled coordinate. Use nearby sections lifting the respective equations and suppose the individual first characters are in $\mathcal U$. Replace $a'$ by a, keeping s fixed. All the nonzero label differences and distances from the section change relatively to depth at least four. In particular each point still lifts with the same coefficient. After restriction to M the first characters vanish and every term $D_{ij}$ of scalarkummer:coord is the character of $V(\xi)$ with $\xi^3=(T-t_i)/(t_j-t_i)$. Use the orientation with $v(T-t_i)\ge v(T-t_j)$. Then both denominators $1-\zeta^l\xi$, $l=1,2$, have depth $\min(0,v(\xi))$. Indeed for a unit argument the cube cannot reduce to one, by the choice of the nearer numerator. The two cube-root arguments can be taken relatively equal to depth at least two, so the V quotient has depth at least three relative to one, by the determinant identity. Changing the phase of the root does not affect this character because the complementary factor is also a cube over M. The other orientation follows by reversal as in §2.1, on taking differences of sections. Specifically the reversal is up to a constant independent of the section and linear and quadratic terms in the first characters, and the latter vanish on $G_M$. Use the same orientation at both sections when comparing differences, or note that the reversal constant is universal on the twice-punctured line in the normalized variables. To see the latter point, use the functions in scalarkummer:cochains on $\xi^3+b^3=1$. The reversal sum as a function of $\xi^3$ is a character plus the indicated quadratic term; its constant is a class over the ground $\mathbf Q(\zeta)$ independent of all labels. Thus the comparison works even when the nearer index changes. For an endpoint use a nearby point on each side of the comparison, with its small internal factor chosen via the unit derivative. Such sections have first entries in $\mathcal U$ when the coefficient and label differences do. Their Kummer classes tend to the endpoint class by local constancy.

In particular every such difference of sections has the same two-letter restriction to M in the two models. Frames of the second coordinate add linear functions of first entries and are irrelevant on this restriction. In the auxiliary six-label case the normalized t lies in the minimum-distance integral disk, so sextic.md §5 gives exactly the same assertion.

For the symmetrical labels the transformation
$$
                         T\longmapsto1+a-T
$$
is an involution defined on the Picard curve without any twist change. It exchanges $f,g$, negates e and u and fixes w. Consequently on differences with first letter vanishing over M, a sum of a row and its mirror has second letter supported purely on w over M. This is an assertion on the **bottom copy** of the first kernel, so it uses no choice of integral lift of the involution.

For instance, consider the Kummer of the w kernel point at $C=0$. This point is a sum of the two corresponding branch differences, up to one common unit, via the branch description. It has zero first letter, since the scalar-normalized first digit kills w. The preceding comparison shows that its u second letter lies in $\mathcal U$. Equivalently the u entry of the normalized second column on w pairs trivially with q. At any coefficient the kernel division of w therefore gives a lift of $w\tau$ whose u second letter pairs trivially with q. Indeed the twist only adds the scalar reading in w in this column. All these identifications hold on the actual P by the transfer for the two endpoint differences; the fifth label has zero first on differences, hence the extra elliptic projection does not affect the asserted bottom projection.

### 5.2. Finishing the smaller test

We get the whole pure $w\mathcal D(C)$ on the original sites as follows.

* Use $wq$ from the actual mark and $wC$ from the kernel division just considered.
* For $v(C)=0\bmod3$ add $wn$. The scalar space is generated by $q,C,n$ in the retained sites. For $v(C)=1\bmod3$ its generators are C and the scalar branch samples of grade two. There are no other valuations, by $q\in\mathcal D(C)$. The assertions follow from the scalar loop of §4.2, or from the scalar grade calculation. In degree two with non-descended unit C the grade-two part of C is nonzero imaginary modulo Q. In degree one a unit coefficient with $q\in\mathcal D(C)$ has scalar condition spanned by q and n.

For n use the two mirrored disks of §5.1 with $v(s)=3$, and for the second-grade generators use the same disks with $v(s)=2$. Take a reference with s sufficiently close to zero. In each disk after removing $s(s-1)$ the coefficient at zero differs from C by at most a second-grade unit, since it is $C+3[a]$ plus the classes of unit external factors equal to signed units through depth one. The exterior product varies only to depth at least four for the chosen s. Hence every desired scalar sample gives a sample with the same $[1-s]$ in each disk. Explicitly solve near zero for the modified coefficient with the same cube numerator after removing cubes, changing s relatively to depth at least two. The two mirrored coefficients are identical modulo cubes by $a'/a=1\bmod\lambda^4$, so one can use the very same s. The individual characters lie in $\mathcal U$: in particular $[s]$ is given by the coefficient and $[1-s]$, with no new first grade. The sum of the two differences is purely w on the first letter, since within each pair only its difference varies and the two differences are exchanged by the mirror. By §5.1 its second u entry pairs trivially with q. This proves the asserted generation and the second-coordinate statement. As elsewhere the two movement projections follow also from the mark and torsion.

For a symmetric trial subtract the local multiple of the marked continuation leaving top $u q$ up to a scalar. The second w component then belongs to the scalar first condition, since the w component above zero is a scalar Kummer over zero. On any pure w test the pairing is given, up to units, by its pairing with the scalar first entry of the test and the pairing of q with the second u entry of the test. This is the same two-letter expansion as scalarkummer:isolated, since the normalized first action kills w and u,w are orthogonal. Both terms vanish for the generators just made. For the test $wq$ use the genuine marked continuation itself, whose u second is again scalar over zero. The case of zero top after subtraction is even immediate. Finally include the pure middle by the original primary readings. This proves the full smaller test on this one axis for all tangent choices in the height-two case.

## 6. The remaining original-pair depths

Suppose $n_0>0$ and y is a unit away from 1, or has negative valuation. The ordered-test axis is f and $p=0$. The unit case has gap $n_0\ge6$ and follows from scalarkummer:isolated. In the negative case write $h=-v(y)$. The gap is $n_0+h\ge5$. For gap at least six use the same estimate, and for gap five we have $h=2,n_0=3$. Here the g second entry of a pure f lift is still in the scalar space plus the unramified line. To check this use the integral pair sections $T=y+(x-y)s$ with $s$ integral. For each of the two internal indices j compare the external entries from 0 and 1. The two arguments of the V function cubed are $T/t_j$ and $(T-1)/(t_j-1)$, respectively. Each is one to depth five, and their quotient is one to depth at least seven. Thus their closest cube roots agree relatively to depth five and their V quotient is one to depth at least four. In the external-external terms the arguments have depth $-2/3$, change relatively to depth at least three, and the U and V determinant bounds of §2.1 give equality of the roots of unity. As in scalarkummer:isolated the other terms cancel or are linear functions of first differences. The auxiliary comparison uses the minimum-distance coordinate, where these same samples are integral. Since q is a unit in the gap-five case, the smaller test follows. When $n_0=0$ and $h\ge4$ both original pairs are isolated and have no movement. Thus this case needs only the first inclusion from the isolated disk.

## 7. A single opposite pair

This is the remaining shape of §1, with $v(x)=m\ge6$ a multiple of three, $y=-1\bmod\lambda^4$, $[x]=-Q$, $A=0$, $p=q=-Q$. Again take $u=f-g$, $w=f+g$ and order on w. Use the same original factors as §5, including descent of the coefficient when available.

Here are the exact first-letter facts needed.
$$
       w\mathcal D(C)\subset L_P,\qquad
       u q\notin L_P\quad\text{except for }H,\ C=\pm[1+3i].   \tag{9}
$$
We give a finite verification including the precision bounds. Keep the lists of scalar coefficients C such that $Q\in\mathcal D(C)$, in degree one all C and in degree two only those fixed by s or st but not by t. There are respectively fifteen and sixteen candidates. For a point T use the four characters $a_i=[T-t_i]$ in the original order and index its row by $C=-\sum a_i$. The row is
$$
          (a_1+a_2-a_3-a_4,a_1-a_2,a_3-a_4).
$$
The plane entries are in the same scale. The point at infinity is a zero reference. Run over all units v of H modulo nine. Use these lists of T, with $d=\lambda^j v$ for $j=1,2,3$.

* Take v whenever its residue avoids $1,-1$, and $xv$ whenever v avoids 1.
* Take $d,y+d,1+d,1/d,xd,x(1-d)$.

The true centers are used in these formulas before rounding. Except for the label T is centered on, all relevant unit parts are determined by $y=-1\bmod\lambda^4$ and $x=\pm4\lambda^m$ modulo relative depth four. In the sample $T=d$, the term $x/d$ affects the classes only at $m=6,j=3$. Hence test $m=6$ with both signs and $m=9$ with one sign to cover all depths. For the degree-one candidates take traces of the point rows from H to K, which are actual first Kummers. For the others keep the rows themselves. Their ranks are respectively six and nine for every candidate, exhausting $L_P$ by dimension. Adjoining all $w\mathcal D(C)$ leaves each rank unchanged and adjoining $uq$ increases it except in the two cases displayed. The calculations are in cyclo.py, function one_pair, with exact outputs in cyclo.txt.

If $uq$ is not pure, the smaller test now follows by subtraction of the mark and use of the old pure middle readings as in §2.3. Suppose $C=\pm[1+3i]$. The scalar space has basis $q,C,n$. Since A is zero, the argument of (7) applies to the nonzero movement q, proving in particular that the u second entry on the w kernel division pairs trivially with q. This supplies the test on $wC$. The genuine mark again gives the test on $wq$. For clarity we verify the additional test on $wn$.

Use $T=y+s_0$ of displacement depth three and a reference of displacement depth at least nine. The free cube numerator and the unit derivative after removing $T-y$ give arbitrary nonzero leading residues of $s_0$. Choose nonzero trace. To the top grade the changes on the x, 0 and 1 entries are respectively $-s_0,-s_0,s_0$. The y entry follows from the sum equation. Thus this first difference is a nonzero multiple of $wn$.

Over $H'=H(\sqrt[3]Q,\sqrt[3]{1+3i})$, further extended by an unramified degree divisible by three, all the first characters of the sections and label differences vanish. The u second is a character even before restriction, since the normalized first action kills w. On restriction that entry is a sum of V readings on the directed pairs. For a pair involving y take y first. Its V values are one to depth at least two since the cube-root argument has depth at least one. Between the other indices the cube-root arguments agree relatively to depth at least one. For the two different residues they have unit denominators by the two nonzero distinct exterior residues relative to y. Within the x,0 pair the arguments have negative depth. The determinant identity gives relative V change to depth at least two in both cases. Reversal is valid as in §5.1. The extra errors of sextic.md §5 are unramified or linear in the first differences. Consequently the restricted second u class has depth at least two in the absolute normalization.

A first-grade character on H cannot have this property. Indeed $H'/H$ has ramification index nine and sole positive upper break one, by the two independent grade-two classes. The break two of an independent first-grade character therefore goes to $1+9(2-1)=10$ under restriction, corresponding to absolute depth $3-10/9<2$. A class of nonzero valuation has still larger break. This uses the same unit-filtration and Herbrand formulas as formal.md §4. Thus the second u character pairs trivially with q. The smaller test follows by the pure w pairing of §5.2. This finishes all the Picard configurations of §1 on the original completions.

## 8. The auxiliary configuration outside a single residue disk

In the six-label model positive over K the actual elliptic axis is $0,\infty$, the four other labels $t_1,\ldots,t_4$ are cubes, the coefficient is C, and
$$
 l_{12}=l_{34}=l_{13}+l_{24}=l_{14}+l_{23}=R,\qquad
                       l_{ij}=[t_i-t_j].
$$
Here R is invariant by the middle opposition calculation. The valuation and residue tests of sextic.md §3 still apply, **except** the test moving a triple by the local sign. The sign at issue here acts projectively trivially on the labels. We detail the resulting change.

Order the four valuations temporarily, $a_1\le a_2=a_3\le a_4$. Indeed if the two middle valuations differ, the T of valuation $a_2+1$ gives a nonunit scalar evaluation on a unit coefficient as in that proof. For $a_1<a_2=a$, the T of valuation $a-1$ in the same proof forces the sum of the middle-scale residues to vanish. If $a_4>a$ their opposite residues give the same [2] contradiction to the displayed equality, leaving just a lower singleton and three equal residues at a. Use inversion for an upper singleton.

In the remaining singleton case scale the three labels to units. The valuation gap is at least six. A gap of three gives a nonzero unramified singleton difference class R (all three the same), contradicting its invariance. At gap at least six the singleton differences are cubes and the display forces the other differences to be cubes as well. The three unit labels coincide modulo nine, so their pairwise gaps are at least six. This is impossible by sextic.md (9.1). Indeed when every difference is a cube, the phases in that equation have no effect by the elementary V identity there. Use closest roots between unit labels. Their V classes are $Z$ modulo unramified, since the roots agree relatively to depth at least four. The argument between a unit label and the singleton has depth at most $-2$, and its V class is $2Z$ modulo unramified by inversion and $V(t)V(1/t)=\zeta^2$. Thus a unit row has sum $4Z\ne0$ modulo unramified.

All four valuations agree. After cube scaling the four are units. The split two plus two is excluded by the $T=t_i(1+\lambda)$ test of sextic.md §3. If the residues agree the minimum depth is at least four, as required for the transport in §§1–7. It remains to consider one singleton with the other residue. Take the singleton at 1 in the **indexing**, and use cube scaling to arrange $t_2=1$. Then
$$
 t_1=-1\bmod\lambda^4,\qquad t_3,t_4=1\bmod\lambda^4,\qquad
 l_{12}=l_{13}=l_{14}=l_{34}=Q,\quad l_{23}=l_{24}=0.
$$
In particular all three interior gaps are at least six. The normalized first matrix satisfies
$$
            Ne=Q(e+f),\qquad Nf=-Qe,\qquad Ng=0 .
$$
The marked direction is g, the ordered-test axis is f, and $w=e-f$ is minus the interior triple incidence in the four projected coordinates.

The w functional is a nonzero multiple of
$$
                     W(T)=[(T-1)(T-t_3)(T-t_4)].
$$
Indeed its coefficients have sum zero, so projection along constants is immaterial. We have $W(T)\in\langle C+Q\rangle$ on points over every finite extension. If $v(T-1)<3$, the three terms are equal modulo cubes. Otherwise $T(T-t_1)$ is $-t_1+1$ modulo cubes, by expansion at one: the derivative $2-t_1$ has depth at least two. Use the equation to obtain the assertion even at depth exactly three. As in sextic.md §4 use norms and a rational branch reference (for example the label zero, at which these factors are cubes). Thus $w\mathcal D(C)$ is in the pure threefold space by duality, since the movement Q belongs to the scalar condition.

The two second entries $B_e,B_f$ of the normalized g column, and hence the marked middle δ, are unramified. Indeed N has a nonsingular two by two block on e,f times Q, so (7) gives orthogonality to Q, and the sign gives anti-invariance over K. The pairing against the division of the middle kernel point in §3 gives $(\tau+Q)\cup\delta=0$ and hence $\delta\cup\mathcal D(C)=0$ in the same way. If $fQ$ is not pure the smaller test follows from subtraction of the marked continuation as there. If it is pure then W forces $C+Q$ to be a nonzero multiple of Q, so $C=Q$ since $C=0$ cannot contain Q. Now $eQ$ is pure, $N_{\rm actual}e=Qf$, and the second e letter of the division of e differs from the symmetric primitive by a nonzero multiple of $c_{\rm cyc}$, exactly as in §3. Thus the trial with nonzero residual f top after subtracting the mark fails a pure middle test. This proves the required conclusion for the primary radical. No actual Kummer lifts from a synthetic four-label model have been used for this exterior configuration.

## 9. One odd-degree completion

This section supplies the signed index change and the common ordered direction for the completion needed in the absence of a tame index change. In §4.2 choose **u** instead of w when using this section. Here is why this alternative is available on those original places. The scalar loop after (8) gives
$$
              \mathcal D(C)\subset\mathcal D(C+h)+\mathcal D(C-h)
$$
in each retained unit case. Thus $u\mathcal D(C)\subset\Pi$. The marked middle δ is unramified by (7) since h is a nonzero unit and the coefficients are anti-invariant. Every first middle entry in (6) is a unit because both shifted coefficients are units. Consequently, after subtracting the mark, the remaining middle in a symmetric trial pairs trivially on the full smaller test, and the remaining planes do too by scalar duality. Thus use u in all of §4. When h is zero use the pure u axis.

Use an odd-degree extension $D_0/\mathbf Q_3$, of ramification index $E=2b+1$ divisible by three and odd residue degree l. Write $H_0=D_0(\lambda)$ and $N_0=El$. As in inert.md §5 we may kill the fixed cubic data on the sign field and make any finitely many given constants from K into cubes there, including the auxiliary constants below. Restrict the lines to their two-part, so zero comparisons after averaging over that sign are allowed. This is by the Sylow fixed field construction. Give λ depth E, and take a coefficient C of valuation **one** modulo three over $H_0$, coming from $D_0$. The symbol e continues to denote the middle axis.

Upon descending to $D_0$ all three B coordinates and the scalar first coordinate use the **even** grades of the unit filtration, together with valuation. In fact all have sign χ. Use an anti-invariant uniformizer and exactness of sign averaging. Each even grade prime to three has dimension l. In particular, writing $D_\pm$ for the invariant scalar spaces at $\pm C$ and $\mathcal D_\pm$ for the full spaces over $H_0$,
$$
             \dim D_+=1+(b+1)l,\qquad \dim D_-=1+bl.
$$
The unit grades of $\mathcal D_+$ are $j\equiv2\bmod3$, $0<j<3E$, those of $\mathcal D_-$ are $j\equiv1\bmod3$. We prove in every configuration
$$
       d_v(P)-d_v(E)=N_0+2,\qquad
       f_*\ D_+\subset\Pi,\qquad h_v\le z_{0,v},               \tag{10}
$$
with the common ordered axis $f_*$ of the corresponding original calculation. Here $d_v(P),d_v(E)$ denote the local indices of direct.md. There are no first-kernel dimensions to subtract. The proofs give the same inclusion and axis inequalities before sign projection, which permits split fillers. In the counts over $H_0$ use dimension $1+N_0$ on each full scalar space. The three coefficient rows on the threefold are always available separately by kernel division.

### 9.1. A small triple opposite the single outer label

First take the four-label cases of §1 in which $x,y$ have positive depths at least two. This includes all of §§2–3. The affine coordinate with pole at infinity is used here, and a fixed difference or label omitted from a class has been made a cube. Write $w=e-g$. In the e,g block the following $2+2N_0$ rows have one leading unit vector in the w direction at **every** grade prime to three, besides the two valuations. They have zero f entry. At grades $j\equiv2\bmod3$ choose $T=1+t$ with displacement of depth j by the simple branch derivative. At $j\equiv1\bmod3$ choose a pole of reciprocal depth j by the unit derivative on the reciprocal equation. In the first case the three varying factors from x,y,0 have identical leading changes t. The fourth has leading change zero by the sum equation. In the second case relative to T the first three factors have no leading change, while the last changes by $-1/T$. Projection gives w in either case. Their f entry is exactly zero because $v(x-y)\ge6E$. Torsion removes any constant valuation entries. Arbitrary nonzero leading residues are available by cubing in the residue field.

When the pair x,y is isolated by more than $3E$, the separate f axis gives $f\mathcal D_+$ by the pair disk. These rows exhaust by dimension. The two-dimensional block has dimension $2+N_0$ after sign projection. Its g projection contains the valuation and all the preceding grades, so the pure middle and the pure g rows are just the coefficient on each. In particular there are no pure departures. By duality the full g projection is precisely $C^\perp$ and contains $\mathcal D_+$. The same conclusion descends, giving (10) using f.

In the equally deep triple of §3, the entire w direction $w C^\perp$ is available by its product evaluation. In particular the boundary vanishes as there. We obtain $f\mathcal D_+$ directly. Indeed send the three labels x,y,0 to $0,1,\infty$ by
$$
                 U=(T-x)/(dT),\qquad d=(y-x)/y .
$$
Then $[U(U-1)]$ is the interior product class. Use U of positive depth j at the scalar samples of coefficient C and a reference sufficiently near zero. Here $T=x/(1-dU)$ has depth at least $6E$, so the exterior factor is a cube. The first f entry supplies the scalar row and its e,g component is orthogonal to w, hence along w. All entries pair trivially with C by coefficient torsion, so the w component can be removed. This gives the same full space and count with ordered axis g.

For unequal depths the closer pair consists of 0 and one label, say x. The isolated pair test gives the scalar first space on its axis, which is in $w^\perp$ and has nonzero f component. In this case one can ensure the ordered-axis condition on the originals by choosing the direction **of the projection of this pair** as in §3. In fact (10) still holds with either plane axis at the auxiliary place. Here are the details. The e,g projection of the first $2+2N_0$ rows is injective, as is their projection on e or g alone modulo the other valuation row. The pair rows can be stripped of their g and e errors to give pure f. Indeed the displayed first rows with f zero are orthogonal to the entire isolated pair space. Their e,g block has full Lagrangian dimension. The e,g projections of the isolated pair space are therefore inside this block by orthogonality. Subtract them and obtain $f\mathcal D_+$, completing the same argument and avoiding a boundary estimate.

In §8 use $w=e-f$ instead. We have $w C^\perp$ purely by the exact W calculation after killing all constants. The other isotropic direction paired with w contains its valuation line. For the remaining axis g use the $t_3,t_4$ pair if it is isolated, and otherwise use the U calculation with the labels shifted by $t_2$ and the exterior factors constant. To check the alternatives, $t_2$ cannot be closer to just one of the other two. Otherwise the ratio of the other two large differences is one to depth at least three, yet has nonzero second grade Q. If $t_3,t_4$ form the closer pair their gap is at least six since $(t_3-t_2)/(t_4-t_2)$ is a cube. Thus the full space is the indicated w block and $g\mathcal D_+$, giving (10) with ordered axis f.

### 9.2. Isolated pairs away from a small triple

Use the f axis of the original isolated pair of §6, and write $a=(x+y)/2$. When a is a unit its residue is $-1$ and $v(2a-1)\ge2E$. A depth strictly between $2E$ and $3E$ is impossible since the center comes from K. When a has negative valuation its height is at least $2E$. Use the two remaining coordinates of scalardonors:main in the respective normalizations. We spell out the parity change since the grading here is different.

For the integral center take the near-zero samples there at $j\equiv2\bmod3$, and the pole differences at $j\equiv1\bmod3$. The former give the middle leading term alone and the latter the transverse leading term alone. Their middle errors start exactly at $j+2E$ if $v(2a-1)=2E$ and $j<E$, with arbitrary leading coefficient, and vanish otherwise, by the displayed expansion of $1/B(u)$ there. Hence besides the two valuations there is one copy of every grade in the two remaining coordinates, and the pure transverse entries are the coefficient and the indicated transverse grades, limited to $j>E$ in the case of depth $2E$. This follows by projecting to the middle. The shifted earlier grades are distinct from the middle grades because $3\mid E$. They have independent leading entries. All these surviving transverse unit rows give independent departures from the scalar space, by the distinct grade classes. By the sign duality at the end of scalardonors:main the departure minus the deficit counts the even surviving transverse grades minus the odd ones, with multiplicity l. For the full list $j\equiv1\bmod3$ this is $-l$, and for $j>E$ it is zero.

For the large center use the other calculation there, again with $j\equiv2\bmod3$ on the zero disk and $j\equiv1\bmod3$ at the pole. The transverse leading entries are on the former, the middle on the latter. Again the possible transverse leak into the middle is at $j+2E$ for height $2E$ and $j<E$. Thus a pure transverse unit row comes only from samples where $1-T/a$ is a cube, and is scalar itself. Both defects vanish by duality. In both center cases the replacements of the two labels by the double root are valid for the samples: in the large-center case they are taken outside the pair disk with the two factors agreeing relatively beyond depth $3E$, by the gap at least five. The number of surviving even grades in the entire two-coordinate block is E, each with multiplicity l. This gives dimension $2+N_0$ and proves (10).

For the single opposite pair of §7 apply the integral-center argument with x,0 as the isolated pair and y,1 as the two singletons. In the new coordinate the center has $v(2a-1)\ge4E$. The partition line is now w, the ordered axis of §7. It has the entire scalar first space purely. Here is a direct check of that refinement. Replacing the center by $1/2$ on the outer samples is a cube change, and the two labels of the isolated pair by their common center is also a cube change there. Write $X=2T-1$ after this normalization. The resulting equation on the outer samples has the form
$$
                   c_* X^2(X^2-1)\text{ a cube},
$$
where $[c_*]=C$ by the fixed cube choices. For any scalar near-branch sample $U$ near one, take $X=\sqrt U$ near one. The partition entry on differences is a unit multiple of $[U]$ by the sum equation. Add the point row with $X$ replaced by $-X$, taking differences with similarly reflected references. The outer-pair difference cancels exactly and the internal pair difference is zero. This gives the pure $w\mathcal D_+$, since the near-one samples give every unit grade and valuation was already available. The isolated pair axis projects to a nonzero multiple of u and the projection is injective on the two pure scalar axes. Thus $\Pi$ contains the entire scalar plane. Both defects vanish, and (10) follows with this ordering.

### 9.3. Two pairs

For the opposite pairs of §4 the full first space after killing constants is
$$
                (e\oplus u)\mathcal D_+\ \oplus\ w\mathcal D_- .
$$
This follows by (6) over the extended fields, or by the same branch samples for a nonunit coefficient. The common ordered axis u is available. The two scalar spaces meet exactly in the coefficient line by their distinct unit grades. Thus $h_v-z_{0,v}=-l$ and (10) follows. For the two original pairs at gaps greater than three, the same argument gives
$$
                   e\mathcal D_- \ \oplus\ F\mathcal D_+ ,
$$
with no defect.

For the two original pairs of §5 the gaps are both $2E$. Here is the modification at this depth, paralleling C28/sign §7.1. Use either pair and write its coordinates as 0 and 1, and the reciprocals of the two other labels as r and s. Both have depth at least $2E$ and their difference has depth at least $4E$. Before balancing, the varying equation after the pair scaling is
$$
                c_*t(t-1)(1-rt)(1-st)\text{ a cube}.
$$
Put $t=(1-h)z/(1-hz)$ with $h=-(r+s)/(1-r-s)$. The extra factor after removing $z(z-1)$ is, up to a fixed constant,
$$
 \frac{(1-(h+r(1-h))z)(1-(h+s(1-h))z)}{1-hz}
                            =1+O(v\ge4E)
$$
on the whole integral disk, modulo cubes. Include the fixed constants among those made cubes. For every small z scalar sample of depth $j\equiv2\bmod3$ the corresponding first row projects exactly to the scalar sample along this pair. The other pair ratio has zero variation and the ratio within the pair is unchanged up to a constant by the coordinate change. The e entry has depth at least $2E+j$ on the difference from the branch, since the sum on the two internal labels is determined by the exterior factors. In particular the full scalar plane is in the projection and both defects vanish by duality.

For the count use the two plane lifts just constructed and the two plane valuation rows. In the original scale of §5 take T near zero, of depth $0<j<2E$, $j\equiv1\bmod3$. Write $T=pX$ with $[p]=C$ of depth j and arbitrary leading residue. Solve
$$
             X(X-a/p)(1-pX)(1+a'-pX)=1
$$
near $X=1$, where $a,a'$ now denote the two gaps in §5. The derivative is a unit and the fixed constants have been killed. The equation produces an actual point. Its e reading after removal of the coefficient has nonzero leading grade j from the two factors near one and the sum relation. The first pair reading can have lower grade. For $2E\le j<3E$ fix one $j_0\equiv1\bmod3$ in $[E,2E)$ and put $j=j_0+3m$. At depth $j_0$ replace p by $p(1+y)^3$ with $v(y)=m<E$ and take differences. The relative variation of T has depth $3m$ with arbitrary nonzero leading residue by the same unit derivative, or by varying X in the displayed equation. The e entry now has leading grade j. The pair at zero has ratio variation of depth at least $2E-j_0+3m$, while the other pair has variation of depth at least j.

To read these e grades independently of the plane lifts choose a filtration-preserving retraction of the full two-dimensional plane of characters to the two scalar subspaces, by extending a graded basis and retaining the coefficient. Subtract the e errors of the plane lifts after that retraction. Average the retraction and the lift maps over the sign first. They retain the filtration bounds, with zero e on coefficient rows and depth increase $2E$ on unit rows. On the earlier samples the correction is strictly deeper than j, and on the later ones use
$$
                         4E-j_0+3m>j_0+3m .
$$
Thus the quotient by the plane lifts has independent leading e grades $j\equiv1\bmod3$ and the e coefficient. Dimension proves exhaustion. Its even grades count $bl$, proving (10) in the final case.
