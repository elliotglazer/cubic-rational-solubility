# A common quadratic splitting field for the two-primary Brauer group

Let $X:F=0$ be any smooth cubic surface over a number field $k$, with fixed volume form on the ambient four-space. Normalize
$$
              h=\tfrac14\det(\mathrm{Hess}F)
$$
using that volume as in [conductor.md](conductor.md), §1. All quartics below are evaluated at a generic projective vector, equivalently divided by a fourth power of the same linear form. Their square classes are thus well defined. Write $H=-K_X$.

**Theorem.** For each class $x\in(\operatorname{Br} X/\operatorname{Br}_0 X)[2]$ there is a representative of order dividing two normalized to evaluate to zero on the degree-three cycle $H^2$. It is unique among classes of order dividing two with this normalization. Every such representative splits over the single extension
$$
                       k(X)(\sqrt h).
$$
For $x\ne0$ take its invariant double-six, let $k(\sqrt d)$ split the two sixers, and compute a ground-field quadric $G$ from **one skew pair** by the formula in §2. Then $\Delta=h-dG^2$ is a quartic cutting out the twelve lines, and the normalized representative is given by either quaternion
$$
                 \boxed{\qquad (d,\Delta)=(h,-d\Delta).\qquad}
$$
No adelic hypothesis or abelian-variety finiteness enters this statement. The usual description by a double-six and its constant quadratic splitting field is classical, see [Elsenhans–Jahnel, §§5–6](https://wwwuser.gwdguser.de/~jjahnel/Arbeiten/bm_2k.pdf#page=13). Here we derive the common Hessian entry and its normalized second entry directly.

## 1. The root giving the class

Write $A=\operatorname{Pic}(\bar X)$, $R=H^\perp$. Use the divisor convention of [line-brauer.md](line-brauer.md), §1, mapping Brauer classes modulo constants into $H^1(k,A)$. This map is injective since the geometric surface is rational. Its image is killed by six by the permutation-lattice argument there. An order-two class comes from an invariant vector of $A/2$ by the multiplication-by-two boundary. Subtracting $H$ if necessary makes its degree even since $H^2=3$, and one can then lift it to $R$ by subtracting twice an integral multiple of a line.

In $R/2$ the 36 root pairs $\{\pm r\}$, with $r^2=-2$, give 36 distinct vectors of quadratic value $r^2/2=1\bmod2$. Indeed the difference of roots congruent modulo two has square divisible by eight by evenness of the root lattice, forcing equality or oppositeness by negative definiteness. The 27 classes $H-3L$ give the 27 remaining nonzero vectors. Their squares are $-12$, and the differences for distinct lines have squares $-18$ or $-36$, so they are nonzero, distinct and have quadratic value zero. The count $1+36+27=64$ exhausts the space. The count of roots follows directly in a blowup marking from $e_i-e_j$, $\pm(h_0-e_i-e_j-e_l)$, $\pm(2h_0-\sum e_i)$, with $h_0$ the plane class. For completeness, writing a root as $a h_0-\sum b_i e_i$, the equations $\sum b_i=3a,\ \sum b_i^2=a^2+2$ give $|a|\le2$ by Cauchy–Schwarz, and then the displayed list.

An invariant vector of the form $H-3L$ has an invariant integral lift by uniqueness of $L$, so gives zero. A nonzero $x$ therefore has representative $\{\pm r\}$ stable under Galois with nontrivial sign character, and
$$
                         x_g=(g r-r)/2 .
$$
The two sixers $E,C$ are the lines with $r\cdot L=1,-1$, respectively. In a marking with $r=2h_0-\sum e_i$ these are the exceptional curves $E_i$ and the conics $C_i=2h_0-\sum_{j\ne i} e_j$. Such a marking is available because the simple reflections on the connected simply laced root system act transitively on roots. One can see it directly: permutations and sign reduce to three root types, and reflection in a root $h_0-e_1-e_2-e_3$ relates a difference to a triple and a disjoint triple to $2h_0-\sum e_i$. Reflection in the chosen root changes its sign. Each $E_i$ is skew to $C_i$ and meets all $C_j$ for $j\ne i$. The sums satisfy
$$
                    \sum E_i=2H-3r,\qquad \sum C_i=2H+3r.
$$
These sign conventions fix the choice of orientation.

## 2. A signed quadric from a skew pair

Take coordinates $x=(x_0,x_1)$ on the vector space of $E_i$, $y=(y_0,y_1)$ on that of $C_i$. Write $D$ for the volume of the concatenated ordered bases. The form is uniquely
$$
                 F=x^t q(y)+y^t b(x)
$$
for two columns of binary quadratics. Denote the two-by-two Jacobian matrices by $Dq,Db$. Put
$$
               Q_r(x,y)=\frac{\det Dq(y)-\det Db(x)}{2D}.
$$
The formula is independent of the two bases: under $x=S x',\, y=T y'$, the new columns are $S^t q(T y'),T^t b(S x')$, and both Jacobian determinants scale by $\det S\det T$, exactly the volume factor. Exchanging the two spaces negates the result. The two binary quadratics $\det Db,\det Dq$ each have distinct roots, since they are the ramification forms of the separable degree-two tangent-plane maps along the two lines. Thus $Q_r$ is nonsingular.

On any line $M$ there is a distinguished signed quadratic with square $h|_M$. For a point vector $Y\in M$, choose $U$ completing it on $M$, any complementary $V$ in its tangent hyperplane and $R'$ with $l_Y(R')=1$. Put $B$ equal to the mixed coefficient of $l_{uU+vV}(Y)$. The value
$$
                          B/\det(Y,U,V,R')
$$
is independent of the frame with $U$ on $M$, and its square is $h(Y)$ by [conductor.md](conductor.md), §1. Frame independence follows by a triangular change, as the $u^2$ coefficient vanishes. On $M=E_i$ take $Y=(x,0),\ U=(u,0),\ V=(0,(b_1,-b_0)^t)$ and $R'=(0,w)$ with $b(x)^t w=1$. Then $B=-\det(b(x),Db(x)u)$ and the denominator is $D\det(x,u)$. Euler's identity $Db(x)x=2b(x)$ gives exactly $-\det Db(x)/(2D)$. This is $Q_r|_{E_i}$. On $C_i$ the corresponding signed quadratic is the negative of $Q_r|_{C_i}$.

We verify that $Q_r$ has the prescribed positive sign on every $E_j$. For $j\ne i$, the line $E_j$ is skew to $E_i$ and meets $C_i$, hence has the graph form $x=a\ell(y)$ with $\ell$ linear and $a\ne0$. By a basis change take $a=(1,0)^t$. Write $m(y),n(y)$ for the coefficients of $x_0^2,x_0x_1$ in $y^t b(x)$. Vanishing on the graph gives $q_0(y)=-\ell(y)m(y)$. In coordinates $x=x'+a\ell(y)$, the binary gradient along the graph is
$$
                q'(y)=(\ell m,\ q_1+\ell n)^t .
$$
Consequently
$$
 \det Dq'(y)=-\det Dq(y)+\det D(\ell m,\ell n)
            =-\det Dq(y)+\ell(y)^2\det Db(a).
$$
The last equality uses $ \det D(\ell m,\ell n)=2\ell^2\det D(m,n)$, directly by differentiation. The volume of the graph coordinates, taking its two $y$-directions first and then the two $x'$-directions, is still $D$. Its signed quadratic is thus $-\det Dq'(y)/(2D)=Q_r(a\ell(y),y)$, as required. Reversing the pair gives the opposite sign on all $C_j$.

No nonzero quadric vanishes on the six skew $E_i$. Otherwise its divisor on $X$ would consist exactly of these six lines by degree, impossible since their sum has self-intersection $-6$ whereas $(2H)^2=12$. Thus the interpolation conditions just proved determine the quadric uniquely. The formula is independent of $i$ and $Q_{-r}=-Q_r$. Since the formula is block diagonal for every corresponding pair, its polarity exchanges $E_i$ and $C_i$ for all $i$, the defining property of the Schur quadric.

## 3. The normalized Brauer representative

The signed formula is Galois equivariant. Hence $Q_r=\sqrt d\,G$ with $G$ a quadric over $k$, where $k(\sqrt d)$ is the field of the individual sixers. The quartic $\Delta=h-Q_r^2$ vanishes on all twelve lines by §2. It is not identically zero on $X$: the direction extension has function field $k(X)(\sqrt h)$ and is geometrically integral by the cyclic map from the blown-up Fano surface, as in `paper/mastergeo.tex`. Thus degree gives the exact divisor $\sum E_i+\sum C_i$.

Fix a $k$-linear form $\ell$ with hyperplane section $H_\ell$. The divisor of $\Delta/\ell^4$ is the norm of $D_E=\sum E_i-2H_\ell$. Therefore $(d,\Delta)$ is unramified and its Picard cocycle has value zero on the subgroup preserving the two sixers and $[D_E]=-3r$ on the other coset. Indeed lifting this cocycle by $D_E$ on that coset gives differential equal to the divisor of the usual cyclic algebra two-cocycle. This is precisely $3x=x$.

The symbol identity follows from Steinberg applied to $h/(dG^2)$ and $1-h/(dG^2)=-\Delta/(dG^2)$. Expanding the two square classes and using $(d,-d)=0$ gives
$$
                       (d,\Delta)=(h,-d\Delta).
$$
Both sides are function-field quaternion classes, with the same fourth-power denominators understood. The right side splits over the direction extension. Its pullback to $Q$ vanishes since $Q$ is smooth.

To see the normalization, intersect every branch line with a single general ground-field hyperplane. On $Q$ the directions of these lines give a zero-cycle of degree 27, whose pushforward to $X$ is $9H^2$ since the sum of the line divisors has class $9H$, for example by the ninth-degree resultant. Thus the evaluation on $9H^2$ vanishes, and so does that on $H^2$ by order two. Two such normalized representatives of order dividing two differ by a constant $\gamma$. Even when the map from $\operatorname{Br} k$ has a kernel, one may take a constant of order dividing two: the kernel is killed by three by the degree-three cycle, so $3\gamma$ has order dividing two and represents the same difference. Evaluating on $H^2$ now gives $3(3\gamma)=0$, hence $3\gamma=0$. This proves uniqueness.

In particular at every place all normalized two-primary evaluations vanish on every surface point admitting a direction over the local field, including a repeated or exceptional direction. This uses the extension on the smooth direction surface, so no symbol with a zero entry needs to be evaluated.

## 4. Verification and scope

[double_six_check.py](double_six_check.py) uses [strict_check.py](strict_check.py) and [conductor_checks.py](conductor_checks.py). For the Fermat cubic over each of $\mathbb F_7,\mathbb F_{13},\mathbb F_{19},\mathbb F_{31}$ it finds all 72 ordered sixers by intersection, computes the signed restrictions in tangent frames, and solves the overdetermined ten-coefficient system from three points on each of six lines. The 72 quadrics are distinct in each field. Reversing the pair negates the form and the mixed polar form vanishes between each skew pair of the double-six. Exhaustive restriction to all 27 lines gave exactly the twelve specified line components for each quartic. The tests check the signed geometry, not arithmetic descent or the rational point problem. The latter is not settled by simultaneous splitting of this part of the Brauer group.
