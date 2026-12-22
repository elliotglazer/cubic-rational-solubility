# Smooth compactifications of the six-dimensional descent covers

Let $X/k$ be a smooth cubic surface in characteristic zero, with $e$ geometric Eckardt points. Consider the geometric cover of the line complement in [sharp-six.md](sharp-six.md), or any of its twists over a number field where the torsor is defined. Its geometric group is $D\simeq(\mathbb Z/3)^6$. The following are geometric statements.

**Proposition.** Blowing up all $e$ points and normalizing in the cover gives a smooth projective connected surface $Y$ with ample canonical class and
$$
       K_Y^2=729(75-e),\qquad c_2(Y)=243(99-e),\qquad
       \chi(\mathcal O_Y)=81(81-e),\qquad q(Y)=0 .
$$
Thus its Albanese is zero. On the other hand it has a nontrivial geometric elementary abelian étale cover of degree at least $3^4$, and at least $3^{14}$ if $e=0$.

## 1. Branching and numerical invariants

Write $\widehat X$ for the blowup, $H$ for the pulled-back hyperplane class, $E=\sum E_P$ for the exceptional divisor, and $\widetilde L$ for the strict transforms of the lines. The Kummer class has residue $r_L$ along $L$. At each exceptional curve the residue is zero because the three incident lines sum to $H$, which is zero in $V$. All remaining crossings of the $\widetilde L$ are ordinary double crossings, and the two line labels there are independent: each has degree one modulo three, and distinct lines have distinct labels. The geometric inertia spans $D$ because all 27 labels span. Thus the cover is connected and over a strict local ring its normalization is, up to disjoint copies, obtained by adjoining a cube root of each of zero, one, or two transverse parameters. This proves smoothness. The inverse image of an exceptional curve is unramified generically, with its three marked intersections supplying the ordinary line branch points.

For $\pi:Y\to\widehat X$, the tame canonical divisor formula gives
$$
             K_Y=\pi^*(K_{\widehat X}+\tfrac23\sum_L\widetilde L)
                 =\pi^*(5H-E).
$$
Here $\sum\widetilde L=9H-3E$. The class $5H-E$ intersects each exceptional curve in one, and each strict line in at least three. For another irreducible curve $C$, intersecting with $9H-3E$ gives $E\cdot C\le3H\cdot C$, hence positivity. Its square is $75-e>0$, proving ampleness by the surface criterion. For the Euler number, the $135-3e$ crossings, the single-line stratum of Euler number $54-2(135-3e)$, and the remaining open of Euler number $90-2e$ have covering multiplicities $81,243,729$. This gives the displayed $c_2$. Noether's formula gives the Euler characteristic of the structure sheaf.

## 2. Eigensheaves and positivity

A geometric character is given by $y\in R/3$, with $R=H^\perp$ in the Picard group of $X$. Write $a_L\in\{0,1,2\}$ for the lifted value of $y(r_L)$. Up to inverting the character, the corresponding summand of $\pi_*\mathcal O_Y$ is $\mathcal O_{\widehat X}(-B_y)$, where
$$
              3 B_y\ \sim\ D_y=\sum_L a_L\widetilde L .
$$
Indeed the line relation modulo three and the zero sums at the blown-up triples make $D_y$ divisible by three in the free Picard lattice. For a representing Kummer function write its divisor $D_y-3B_y$. A rational function times its cube root is integral at all divisors precisely when the rational multiplier has divisor at least $B_y$, since the remainders are $0,1,2$. Normality gives the eigensheaf formula.

Let $N_y$ be the reduced sum of the strict lines having negative intersection with $D_y$, and put $P_y=B_y-N_y/3$ as a rational divisor. We need $P_y$ nef, with $N_y$ disjoint, for every $y\ne0$. Both follow directly from the five tritangent pairs at each line. Write $t\le2$ for the number of Eckardt points on this line. For weight one each of the $5-t$ ordinary neighbour pairs contributes at least two, so $D_y\cdot\widetilde L\ge9-3t$. For weight two each contributes at least one, giving the lower bound $3-3t$. Weight zero has nonnegative intersection. Thus a negative line has weight two, $t=2$, square $-3$, intersection $-3$, and every ordinary neighbour pair has weights zero and one. In particular the negative lines are disjoint. Removing one copy of each from $D_y$ gives nonnegative intersection along them. Other weight-two lines have no negative neighbours. Weight-one lines lose at most $5-t$, leaving at least $4-2t$. Weight-zero lines adjacent to a negative neighbour have at least three from that pair before losing at most one. The resulting divisor is effective, so all other curves intersect it nonnegatively. This proves the assertions.

Whenever $P_y^2>0$, $P_y$ is nef and big, $\lceil P_y\rceil=B_y$ for an integral representative, and the fractional support is a disjoint union of lines. [Kawamata–Viehweg vanishing, Theorem 2.2.1](https://homepages.math.uic.edu/~ein/DFEM.pdf#page=124) gives $H^1(K_{\widehat X}+B_y)=0$, equivalently $H^1(-B_y)=0$.

## 3. The finite check and the zero-square summands

[cover_invariants.py](cover_invariants.py) checks every one of the 728 nonzero words at each of the ten reflection-closed configurations of [eckardt-descent.md](eckardt-descent.md), §2. The matrix on the strict lines is the original intersection matrix minus one incidence-vector outer product per blown-up tritangent. The least $9P_y^2=(D_y-N_y)^2$ in order of the configuration sizes $0,1,2,3,4,6,6,9,10,18$ is respectively
$$
                      90,81,72,63,57,45,48,36,30,0.
$$
The two six-point sets have orbit counts 120 and 540 in that order. The only zero-square cases occur at eighteen Eckardt points, in the following two forms, checked by the script.

* For 72 words the weights one and two give the two sixers of a double-six. No Eckardt weight sum exceeds three. With the notation of [double-six.md](double-six.md), $B_y$ before subtracting the exceptional coefficients has class $2H+r$ up to reversing the root. Thus $K_{\widehat X}+B_y$ is the pullback of $H+r$ plus some distinct exceptional curves with coefficient one. Such additions do not change $h^0$ by restriction to a degree-minus-one bundle on each exceptional curve. The class $H+r$ is a line under one sixer contraction, so $h^0=3$. Here $B_y^2=-2$, since $N_y$ has six disjoint lines and $P_y\cdot N_y=0$, and $K_{\widehat X}\cdot B_y=6$ by the twelve weight-three Eckardt sums. Riemann–Roch gives $\chi(-B_y)=3$. Since $h^0(-B_y)=0$, duality gives $h^1(-B_y)=0$.
* For six words the three blocks of nine Fermat lines with fixed coordinate matching have constant weights $0,1,2$ in some order. Geometrically the eighteen-point surface is diagonal in appropriate coordinates. Indeed the four cyclic transformations of [sharp-six.md](sharp-six.md), §2, commute on the lines, hence projectively by faithfulness. Their linear lifts with eigenvalues $1,1,1,\zeta$ commute since conjugation up to scalar forces that scalar to be one by the triple eigenvalue. They are thus simultaneously diagonalizable, with distinct centre axes, since their projective permutations are distinct even up to inversion. The defining form is invariant under each phase, hence diagonal. The three matching blocks are the connected components of the graph joining lines through Eckardt points, so are independent of the chosen Fermat marking. Each has degree-nine line sum of class $3H$. Therefore $K_{\widehat X}+B_y$ is the pullback of $2H$ minus the six weight-six Eckardt points, up to positive exceptional curves over weight-zero points. The six imposed points are two triples of distinct points on skew coordinate lines. A quadric through them must contain both lines, leaving the four mixed monomials as a basis. Thus $h^0=4$. Now $B_y^2=-3,\ K_{\widehat X}\cdot B_y=9$, giving $\chi(-B_y)=4$ and again $h^1(-B_y)=0$.

The trivial character contributes zero irregularity since the base is rational. This completes the proof that $q(Y)=0$.

## 4. Further étale covers

Let $C$ be the kernel of the mod-three map sending each of the 27 formal lines to its strict-transform class in $\operatorname{Pic}(\widehat X)/3$. It contains the six-dimensional character space $R/3$ used above. For each $a\in C$ there is a function on $\widehat X$ having precisely these line orders modulo three and no others modulo three, by the definition of $C$. Its geometric Kummer class is unique by torsion-freeness of the Picard group. Adjoin cube roots for a basis of $C$. The resulting cover of $\widehat X$ dominates $Y$, and the relative map to $Y$ is étale: all the branch indices already have full order three at each line and independently at the ordinary crossings, as seen in the local coordinate description. Its degree is $3^{\dim C-6}$.

The same script gives ranks $7,8,9,10,11,12,13,13,17,17$ for the strict-line map on the ten configurations. Thus $\dim C-6=21-\operatorname{rank}$ is at least four, and equals fourteen with no Eckardt points. This is only a lower bound on geometric mod-three first cohomology. It illustrates why zero Albanese does not eliminate further finite descent.
