# Tritangent norms and the geometric fourth character

This note ties the marked graph calculation to [C22/gale.md](../C22/gale.md). It gives a restriction on what can be deduced from ratios of products of tritangent planes on the surface. All markings and the normalized mixed digit are those of §102 and [C29/four.md](../C29/four.md) §1. The geometric bracket comparison uses [C19/bracket-lift.md](../C19/bracket-lift.md) §4.

## 1. Exhausting the orbit relations

Use the rotation plane $A$ and marking $\ell_{ij}(a,b)$ of [norm.md](norm.md). Write $P$ for the permutation lattice on the 27 lines and $N$ for the kernel of $P\to\operatorname{Pic}\bar X$. Its coinvariants are
$$
                N_A=\mathbf Z^2\oplus(\mathbf Z/3)^2.
$$
A pair of generators of its torsion summand is obtained by subtracting the reference tritangent
$$
 T_{000},\qquad T_{abc}=\ell_{12}(a,b)+\ell_{23}(b,c)+\ell_{31}(c,a)
$$
from two tritangents $T_{abc}$ with respective $d=a+b+c=1,2$.

Here are details. Differences of tritangent sections generate $N$ integrally by the unimodular minor of [C19/unit-equations.md](../C19/unit-equations.md) §2. After subtraction of $T_{000}$ denote the mixed classes by $t_d$ and the grid classes in orbit $i$ by $a_i$ for fixed difference and $b_i$ for fixed sum of the two indices of a line. These are well defined in the coinvariants because a change of plane by a group element incurs a translation of the reference plane. More precisely, $gT_{000}-T_{000}$ defines a homomorphism $A\to N_A$, and it must be zero since the stabilizer of *each* tritangent plane is in its kernel. The grid stabilizers span $A$, as they are the two distinct kernels of sum and difference for each fixed grid.

Summing $T_{a+t,b+t,c+t}$ over $t$ gives $3t_d=\sum_i a_i$, so both sides are zero by $d=0$. Summing instead over $(a+t,b+t,c-t)$ and its cyclic permutations gives $t_1+t_2=a_i+b_j+b_k$, hence $b_i-a_i$ is constant and twice that class is $t_1+t_2$. The two decompositions of each grid into three planes give $3(b_i-a_i)=0$. This bounds the generators by two unrestricted ones and two killed by three. The exact ranks of $N$ and of $\sum_{g\in A}(g-1)N$ in $P$ are $20,18$ over the rationals and $20,16$ over $\mathbf F_3$, respectively, by [coinvariants.py](coinvariants.py). Since $N$ is primitive this proves the claim. The two unrestricted generators map independently to $P_A$, since this map has kernel torsion by averaging over $A$.

For any lift $n\in N$ of a torsion class choose a representing function on the line field $L$, and take the product over $A$. Its divisor is zero since $P_A$ is free and the line orbits are regular. Its class in $k^\times/N_{L/k}L^\times$ is well defined and factors through the coinvariants by multiplicativity. For a locally soluble surface the splitting of the unit extension in [C19/absolute.md](../C19/absolute.md) §2 makes every such product a norm. One can see the implication by choosing the representing functions equivariantly and multiplicatively, so that the product represents the zero exponent with value one.

In particular there are at most the two tests $\Lambda_1/\Lambda_0,\Lambda_2/\Lambda_0$ of [C22/gale.md](../C22/gale.md) §2 arising this way. In the present graph they are cubes already in the ground field with its Gale normalization, as follows next.

## 2. The geometric digit in a split bracket

Use four lines
$$
 A_1=\ell_{31}(1,0),\quad A_0=\ell_{31}(0,0),\quad
 C_b=\ell_{12}(2,b),\quad D_b=\ell_{12}(1,b+1).
$$
The first pair is skew and each of the two latter lines is skew to both. On the splitting field with $\zeta$ adjoined, the bracket formula, applied first with $C_b$ and then with $D_b$, identifies
$$
 \left[\frac{[A_1,C_b][A_0,D_b]}{[A_0,C_b][A_1,D_b]}\right]
 =\pm(r,Hs_b),\quad r=A_1-A_0,\qquad s_b=C_b-D_b.                 \tag{1}
$$
Here square brackets outside the quotient mean a cube class, inner brackets are line determinants, and $H$ is the first matrix digit on the fivefold over the splitting group. The sign is the same for every $b$, allowing the conversion from the geometric intersection form to the root form.

In $R/3\Lambda$ the vectors have the simple forms
$$
              r=-e_3-z=g+u-z,\qquad
              s_b=-e_1-\zeta_d^{b-1}e_2=-g+u+(b-1)z.
$$
On this group $\alpha=\beta=0$, the digit on both bottom coordinates $z,u$ is scalar and the top plane has that same scalar. Subtracting this scalar does not change (1), since the four skew incidences give $(r,s_b)=0$. After subtraction the bottom inputs and the top output vanish. The middle coordinate is perpendicular to $r$. Only the bottom $u$ output on the $g$ input remains, which is $-\psi$ by C29/four.md §1. Thus (1) gives $\pm\psi$, uniformly in $b$. Here the $g$ lift is the one of the actual marking. If a different signed lift is used in a label formula, its shear must be accounted for as in [C29/generic.md](../C29/generic.md) §5.

In the chart of C22/gale.md let $d_i=a_0-r_i$ and let $\sigma$ generate the cyclic field $F_\beta$, increasing the $a$-index by one and decreasing the $r$-index by one. For $b=0$ equation (1) is
$$
                \pm\psi=\left[\frac{d_0\,\sigma d_2}{d_1\,\sigma d_1}\right].
                                                                    \tag{2}
$$
The three instances are therefore equal. By C22/gale.md §4 the numbers $N_{F_\beta/\mathbf Q}(d_i/d_0)$ are rational cubes. Under local cyclicity these are automatically full norms after adjoining $\zeta$, by [norm.md](norm.md) §2. Thus a full-norm test arising just from a norm of a unit divisor on the surface cannot detect the desired linking symbol. The equality (2) for the character is stronger data and does not by itself prove that $\Psi$ is a full norm.

## 3. The actual local evaluation at an active prime

Here is a local dichotomy for the **actual** Brauer evaluation, complementing the abstract Tate-lattice choices of [C29/toric-lifts.md](../C29/toric-lifts.md). Let $k$ be a split tame active completion, so it contains $\zeta$, $\alpha=0$ and $\beta$ cuts out the unramified cubic $F/k$. We assume $\psi$ unramified here. Write $v$ for the normalized valuation. In the Gale chart the equation and relations over $k$ become
$$
 N X=qY_0Y_1Y_2,\qquad \operatorname{Tr} X+\sum_jY_j=
 \operatorname{Tr}(aX)+\sum_j b_jY_j=0,                           \tag{3}
$$
where $X,a\in F$, $b_j,Y_j\in k$, and the three conjugates of $a$ are denoted $a_i$ as before. If all the $a_i$ agree already in the global chart, the ratio (2) is identically one. The global character $\psi$ is then zero since its rational cube class restricts injectively to the abelian line field with $\zeta$ adjoined. We focus on distinct $a_i$.

The surface class from [norm.md](norm.md) §1 is locally, up to sign and constant, the cyclic algebra
$$
                          (\beta,Y_0/Y_1).                      \tag{4}
$$
Indeed choose the generator $\sigma$ with $\beta(\sigma)=1$ and take
$D=\ell_{12}(0,0)-\ell_{12}(1,0)$. Its orbit norm is the divisor of $Y_0/Y_1$, and the value of the Picard cocycle of this cyclic algebra on the generator is $D$, up to sign by the connecting convention. Explicitly the partial sums $\sum_{j=0}^{i-1}\sigma^jD$ have differential the carry times this principal norm divisor. In the rotation lattice
$$
 D=(\sigma-1)\zeta_d e_1/\lambda_d
   \equiv(\sigma-1)e_3/\lambda_d\pmod{(\sigma-1)\operatorname{Pic}}
$$
because $(\zeta_d e_1-e_3)/\lambda_d$ is the negative projection of a line. This gives exactly the asserted class. The ambiguity in its additive constant does not affect differences of evaluations. Since $F$ is unramified, the evaluating map of (4) is $v(Y_0/Y_1)\bmod 3$ up to the generator of the local invariant group.

Choose the affine Gale chart so that the $a_i$ and $b_j$ are integral and the reductions of the $a_i$ form one nonrational orbit of size three, disjoint from the $b_j$. For this take an affine translation and scaling over $k$ to see the first digit of $a$ outside the residue field, then move the pole away from the reductions of the three $b_j$. A split rational tame prime here has residue cardinality at least seven, and the same choice works over unramified extensions. The pole may also be chosen away from the three actual residual roots $r_c$. With these choices the alternatives are as follows.

* If $v(q)\ge0$, all geometric evaluations of (4) agree. When $v(q)=0$ this follows from the first trace alone. Normalize the minimum of the three $Y$-valuations to zero at a point off the coordinate planes. Their sum is $3v(X)$. If this is positive, at least two $Y_j$'s must be units by the trace, so the remaining valuation is divisible by three. The evaluation consequently vanishes for the displayed algebra. The result extends over all local points by local constancy and density of the complement. When $v(q)>0$, use $B(r)+qA(r)=0$ with $A,B$ as in C22/gale. The roots $r_c$ are integral and reduce to rational $b$-labels, so $v(a_i-r_c)=0$. Evaluation at each $b_j$ gives $3v(b_j-r_0)=v(q)$ since the roots form a cyclic orbit over $k$ with equal valuations against $b_j$. Put $d=v(q)/3$. All $b_j$ are congruent modulo $\pi^d$. Take $t\in k$ with $v(b_j-t)=d$ for all $j$, and change the Gale coordinate to $\pi^d/(x-t)$. The new $q$ is $q A(t)/B(t)$, hence a unit. Both sets of parameters are integral and still disjoint modulo the maximal ideal, now with the three $a_i$'s reducing to zero. The same trace proof applies, with the representative of (4) possibly shifted by a constant.
* If $v(q)<0$, write $v(q)=-3e$ with $e\ge1$. The divisibility follows from (2), since $\sum_c v(a_0-r_c)=-v(1+q)$ by evaluating the cubic at $a_0$, and (2) has this same valuation modulo three. **All three evaluations occur on actual points.** For $d=1,2$ take $Y_2=1,Y_0=\pi^d,Y_1=\pi^{3e-d}U$, with $U$ a unit to be solved for. The two traces have an integral linear right inverse, since $1,\bar a$ are linearly independent in the residue field of $F$ and the trace pairing there is perfect. This gives $X(U)$ integral and independent of $U$ modulo $\pi$, necessarily a unit since its trace reduces to $-1$. Now $N X(U)=(q\pi^{3e})U$ has a simple unit solution by Hensel. The two resulting valuations $2d-3e$ are opposite and nonzero modulo three. For the third value take $Y_0=1,Y_1=1,Y_2=\pi^{3e}U$, so $\operatorname{Tr} X\equiv-2$ and the same argument works in odd residue characteristic.

The last construction at residue characteristic two can instead use nonzero distinct residues for $Y_0,Y_1$ over a residue field of size at least four. All results above are needed only for the split tame primes and their indicated extensions. This proof shows why the abstract fourth freedom cannot in general be dismissed solely by replacing a Tate inverse with a surface point. The calculation does not assert global existence of a surface in the negative-valuation case satisfying the entire marked graph hypothesis.

## 4. Comparing the constant case with the unramified substitution

Under the local hypotheses of §3 take the absolute solutions of [C19/line-brauer.md](../C19/line-brauer.md) and [norm.md](norm.md) §1. Assume an unramified comparison of the mark as in [C29/toric-lifts.md](../C29/toric-lifts.md) §3. The difference of this comparison and a geometric direction is a linear test. In the nonnegative case of §3 its local invariant is zero. This specifies the constant of the comparison, which the identification with (4) alone would leave undetermined. We give the proof for the split rational tame primes, of residue characteristic at least seven.

Use the unit chart of that section, with the reductions of the $a$ and $b$ families disjoint. There is a smooth residue point outside all geometric lines after an unramified extension of degree prime to three. To justify this claim, the following facts are useful even when entries within a family coalesce.

1. The reduced cubic is geometrically integral. A plane component contained in a coordinate plane would also be contained in an opposite coordinate plane, impossible since the other four coefficients give independent relations by disjointness. On any other plane component, factorization of the two products identifies $Y_{\pi(i)}$ with a nonzero multiple of $X_i$ on that plane. Its three $X_i$ would therefore be coordinates there. The two relations would force $a_i=b_{\pi(i)}$, a contradiction.
2. Singular points are finite. On a coordinate line of the grid there is at least one vanishing coordinate in each family. For a singular point the gradient of the product difference would be a linear combination of the two relations. At least two of the three derivatives in each family vanish and the two sets of coefficient values are disjoint, so this combination is zero. That would require at least two coordinates vanishing in each family, incompatible with the relations. Away from all coordinate planes a singular point has its coordinates proportional to $1/(a_i-r),-1/(b_j-r)$ for some projective root of $B+qA$, by multiplying the gradient equations by the coordinates. There are finitely many such roots by disjointness, including the possible root at infinity.
3. There is no cone vertex. A constant vector annihilating the cubic by differentiation would, on the grid line $X_i=Y_j=0$, give a dependence of the two complementary products of two coordinates. Those binary quadratic forms are both nonzero and have no common zero, since any common zero would leave at most one nonzero coordinate in each family. The vector must therefore have both its $X_i$ and $Y_j$ entries zero for every $i,j$. All lines avoiding the singular set are isolated: their normal sheaf is the kernel of the surjection $\mathcal O(1)^2\to\mathcal O(3)$, hence has degree $-1$ on the line. An infinite family of remaining lines would pass through one of finitely many singular points and sweep out a cone. This proves finiteness of the lines.

Lang–Weil now gives the claimed point over a sufficiently large extension of degree prime to three. Lift it by smoothness. Choose a triple tangent direction on the generic fibre after at most a further quadratic extension, and a primitive direction frame whose reduction spans a line. This reduced line meets the cubic only at the lifted residue point, counted three times: it cannot be contained in the cubic, by choice of that point. In particular the brackets $p_A$ with every primitive branch-line frame are units, since no reduced branch line passes through the point.

Take $L_0=\ell_{12}(0,0)$. The value of the integral $y$ of [norm.md](norm.md) on a Frobenius generator $Q$ is
$$
 y(Q)=\ell_{31}(-\beta(Q),j)-\ell_{31}(0,j),\qquad j=1
$$
in the root lattice. Either member is skew to $L_0$ even after reduction. Indeed its permutation in C22/gale.md is $\pi(i)=-i-j$, and the ratios $t_i=(a_i-r_c)/(b_{\pi(i)}-r_c)$ are units. For integral $r_c$ this uses that the reduced root cannot lie in either family by the unit product equation and disjointness. For a pole both numerator and denominator have the same valuation. The three coefficients $1-t_i$ are units after a common normalization, by the same disjointness. Thus $X_0=Y_0=0$ on that line forces all coordinates zero after reduction as well.

Apply C19/bracket-lift.md §4 with this pair and the reference $L_0$. The constant matrix term vanishes since $w_{L_0}=0$, and every bracket of the resulting Kummer ratio is a unit by the preceding two paragraphs. The restriction to inertia of the geometric solution paired with $y(Q)$ is consequently zero. This argument also works with $Q^{-1}$. For the unramified formal second letter this pairing is zero as well. In fact $y(Q)$ kills $L_0$, and $\eta$ is zero on inertia, so the scalar coordinate in basejoint:equation does not contribute even when measured against a ramified reference. The cup of $y$ with the difference of solutions thus has zero invariant. The residue pairing of the unramified $y$ uses precisely this Frobenius value against the inertia restriction. Equivalently the edge map to the residue-field $H^1$ on a tame degree-two class is the cup of the Frobenius character with that restriction. The constant primitive in the two comparisons cancels.

By the single-sheet formula of C19/line-brauer.md §3 this proves the equality for every actual direction, since (4) has constant evaluation in the unit chart. Passing to the indicated extensions was harmless: over any extension of degree prime to three the cubic remains unramified of degree three and the unit-valuation argument for (4) still holds. For directions defined over different quadratic extensions one may compare after further base change of degree prime to three, using a common compositum of an unramified extension and quadratic extensions. Restriction multiplies the local invariant by the degree.

Thus the old tangent can be replaced unconditionally for this test in the nonnegative chart. In the negative chart the local obstruction concerns genuine surface evaluations, in the sense that they are nonconstant. What this argument leaves open is whether all other global hypotheses can occur simultaneously with a nonzero **sum** remaining after the local replacements.

As a numerical check, [check_gale_local.py](check_gale_local.py) tests the negative branch of §3 at $p=7,13$ with $a^3=2$, $1\le e\le3$, four different $b$ triples, and every nonzero residue for $q\pi^{3e}$ lifted as the indicated integer. All 216 parameter sets give all three evaluation values by solutions through ten digits. These local examples test only the two traces, norm and valuation classes.

## 5. The unramified comparison in the negative chart

Suppose $v(q)=-3e<0$ in the integral chart of §3. Even here the unramified formal test is attained by actual directions over extensions of degree prime to three. Its value is the one corresponding to **equal valuations of the three $Y_j$**. This distinguishes a particular evaluation among the three possibilities of §3.

Use new coordinates $Y_j=\pi^e Z_j$, keeping $X_i$ unchanged. The reduced relations make $X_i=\xi_i H$ for fixed nonzero $\xi_i$ spanning the simultaneous kernel of the two traces over the residue field. Indeed the $a_i$'s have distinct reductions. The reduced surface is
$$
                     N(\xi) H^3=\overline{q\pi^{3e}}Z_0Z_1Z_2 .
$$
Its open with all coordinates nonzero consists of smooth points and contains no projective line: along such a line the three linear factors would all be proportional to $H$. There is already a rational residue point in this open by choosing $H,Z_0,Z_1$ nonzero and solving for $Z_2$. Lift by smoothness and take a triple tangent direction as in §4. The same argument gives unit $p_A$ for each primitive branch-line frame.

It remains to check the constant brackets in §4. Write $A=\ell_{31}(c,j)$ with $j\ne0$ and permutation $\pi_0(i)=-i-j$. For each $c$ there is a unique $i_*$ with $v(a_{i_*}-r_c)=3e$. In fact $A(r)+q^{-1} B(r)$ has three distinct roots modulo the maximal ideal, and $B(r_c)$ is a unit. Here $A(r),B(r)$ denote the Gale polynomials, independently of the name of the line. Put $j_*=\pi_0(i_*)$. On the line in the new coordinates,
$$
 X_i=\pi^e U_i Z_{\pi_0(i)}\quad(i\ne i_*),\qquad
 Z_{j_*}=\pi^{2e} U_* X_{i_*},
 \quad U_i=-\frac{b_{\pi_0(i)}-r_c}{a_i-r_c},
$$
with all $U_i,U_*$ units. The first trace gives $X_{i_*}$ as $\pi^e$ times a linear form in the two free $Z$'s, with both coefficients units since each $1+U_i=(a_i-b_{\pi_0(i)})/(a_i-r_c)$ is a unit. These two free coordinates give a primitive line frame.

For $L_0$, which is $X_0=Z_0=0$, the functions $X_0,Z_0$ give a primitive basis of its annihilator in the ambient lattice, because $X_0$ reduces to a nonzero multiple of $H$. The valuation of $[A,L_0]$ is the valuation of the determinant of $X_0,Z_0$ on the two free coordinates of $A$. When $i_*=0$, one has $j_*\ne0$ and this gives $e$ by the first trace. When $i_*\ne0$ and $j_*\ne0$, the two coordinates read distinct free variables with valuations $e,0$. When $j_*=0$, necessarily $i_*\ne0$, and the two readings are one free variable times a unit of valuation $e$ and a linear form of valuation $3e$ with both leading coefficients nonzero. This gives $4e$. Thus every bracket used has the same valuation modulo three. The Kummer ratio in §4 is again unramified, proving the comparison.

For use without normalizing every chart, put $A_j=v(a_0-b_j)$ in the original Gale chart at a place with $\alpha=0,\beta\ne0$. It has this same value for every conjugate $a_i$. In **every** such chart the selected value corresponds to
$$
                       v(Y_j)+A_j=\text{constant in }j\pmod3.     \tag{5}
$$
Indeed under $x\mapsto(lx+m)/(nx+p)$ the plane forms are multiplied by $na_i+p,nb_j+p$, respectively, and the differences acquire the determinant divided by the product of these denominators. So the displayed quantity changes by one common constant. In the final integral unit or toric chart all $A_j$ vanish, and the constructed points have equal valuations. For the unit chart one may choose the smooth point away from the grid, as was done above. Such a smooth point off all lines necessarily has all six coordinates nonzero.

## 6. A second global norm criterion with the correction included

Write $K=\mathbf Q(\zeta)$, $F=K_\beta,E=K_\alpha,L=EF$. Assume the local cyclicity in [norm.md](norm.md), $\beta|_3=0$, and the local alternatives used in C29/four.md. In particular at every place with $\alpha=0,\beta\ne0$ the character $\beta$ is unramified, the place is split tame, $\psi$ is unramified, and the intended replacement has unramified second letter. For clarity, a nonsplit rational prime with a nonzero additive unramified $\beta$ can be handled **over $K$** by the same arguments when the residue characteristic is at least five. At characteristic two the reduction arguments of §4 also hold with the modifications discussed below. We need only an unramified comparison when $\alpha=0,\beta\ne0$. At other places keep the original geometric readings, or comparisons giving the same fourth value, as in C29/four.md §§1–3. Assume a Brauer–Manin family as in the application, so that an absolute solution and an equivariant unit origin exist. The following norm test concerns the sum of the fourth readings in this comparison, including its constant primitive.

Let $x_i,y_j$ be equivariant *constant readings* of the tritangent plane forms $X_i,Y_j$ at an origin of the torus of units of the line complement, as in C22/gale.md §6. Thus $x_i\in F$, $y_j\in E$, and all homogeneous multiplicative relations of plane ratios hold there. The same notation with capital letters refers to the variable forms on $X$. In particular $\prod x_i=q\prod y_j$. One can choose common degree-one readings by Hilbert 90: the extension of the equivariant value map from degree-zero ratios to the group generated by the plane forms is a torsor under one copy of the multiplicative group, since total degree maps this group onto $\mathbf Z$.

There exist a rational $G\ne0$ and a cyclic family $w_j$ in the real cubic underlying $E$ such that
$$
                           \prod_i(a_i-b_j)=G w_j^3 .           \tag{6}
$$
Indeed the mixed difference of $[a_0-b_0]$ under $(\sigma-1)(\tau-1)$, where $\sigma$ increases $i$ and $\tau$ increases $j$, is a ground-field character by C22/gale.md §5. The sign there is immaterial. To see the hypothesis, both bracket ratios are between differences of pairs disjoint across the two pairs, so the proof of (1) works also when a pair consists of meeting lines. The two vectors are $g-u$ and $e$ modulo $z$, up to signs. On the splitting group their digit pairing is $\pm b$, since the middle $g$-entry is $b$ in middleprobe:digits and the first matrix digit is self-adjoint. The product therefore has cube class fixed by $\tau$, by multiplying the mixed difference by $\sigma-1$. The cube root of the $\tau$-ratio belongs already to the real cubic: a cube root acquired in the abelian line extension by an element of the real cubic would otherwise generate a nonnormal cubic extension of that real field. More precisely, a cubic extension inside an abelian extension must be normal, and the real field does not contain a primitive cube root of unity. The real cube root is unique and has norm one. Hilbert 90 gives $w_0$ and (6) follows. The common scaling ambiguity of the $w_j$'s is rational.

Define
$$
                           Q_X=N_{E/K}(y_0 w_0).
$$
Then the complete transferred fourth test vanishes precisely when
$$
                     \boxed{\quad Q_X\in N_{L/K}L^\times.\quad}  \tag{7}
$$
In particular the right hand side is independent of the origin used. The number $Q_X$ is a local full norm everywhere. Compared with [norm.md](norm.md) §3, (7) does not require a separate Bockstein correction. No claim is made here that (7) always holds.

### Proof of (7)

Normalize the coordinate forms $\widehat X_i=X_i/x_i,\widehat Y_j=Y_j/y_j$, so the products agree. For $g$ in the line group put $v_1(g)=\alpha(g)-\beta(g),v_2(g)=-\alpha(g)-\beta(g)$, and define the divisor one-cochain
$$
                      D(g)=\ell_{12}(v_1(g),0)-\ell_{12}(0,0).
$$
Its Picard class is $(g-1)e_1/\lambda_d$, cohomologous to the generator of [norm.md](norm.md) §1 via the projection of a line joining indices one and three. Put $x=v_1(g),u=v_1(h),v=v_2(g)$. Then
$$
 dD(g,h)=\ell_{12}(x+u,v)-\ell_{12}(x,v)
                   -\ell_{12}(x+u,0)+\ell_{12}(x,0).
$$
This is exactly the divisor of the following normalized function:
$$
 c(g,h)=
 \begin{cases}
  1&uv=0,\\
  \widehat Y_x/\widehat X_{x+u} &u=v\ne0,\\
  \widehat X_x/\widehat Y_{x+u} &u=-v\ne0.
 \end{cases}                                                   \tag{8}
$$
For instance in the second case the two positive lines are in the column $x$ and the two negative lines in the row $x+u$, with the same third line. These functions form an actual two-cocycle: their next differential is constant since its divisor vanishes, and that constant evaluates to one at the chosen origin. Thus (8) represents the surface Brauer class of the generator up to the global sign convention and a constant. Equivalently one can check unramifiedness directly since the divisor cochain is a coboundary. Its pairing on a family of points is therefore the required one up to a common unit, by [norm.md](norm.md) §1 in its intrinsic surface interpretation.

We explain why this computes the sum for the specified substitutions. With the actual directions the single-sheet test of the integral cocycle agrees with the surface class up to a fixed global constant, which sums to zero. At a place with $\beta=0$ the original cocycle itself is zero. At a place with $\alpha,\beta\ne0$ retain the original direction values. In the application the coupled choices of C29/four.md §3 have these same values by its computation for either sign and aone:cyclicchange. No claim of independence under arbitrary formal changes of those data is required. At $\alpha=0,\beta\ne0$, §§4–5 identify the replacement with a geometric value chosen by (5). All these identifications may be made after restriction of degree prime to three and transfer back, including at places with split quadratic direction algebra by averaging the two direction values.

The argument in §§3–5 also works over the sign-field completions of small residue characteristic in the unramified line case. Their residue cardinality away from three is at least four. All changes of pole avoid at most three residue classes, and (3), smoothness, disjointness, the exclusion of a cone, and the determinant valuations used no division by two. In §4 the tangent direction can be taken after lifting the surface point to characteristic zero. Its reduction is still a triple-contact line since the identities of coefficients hold on a primitive frame, and containment in the reduced cubic is excluded. Thus no separability assertion for a residue characteristic two quadratic is needed. With this observation the reference above to split tame places can be read over each positive completion of the sign field.

It remains to sum (8). In the local cyclic group where $\alpha=\beta$ or $\alpha=-\beta$, the cochain (8) is identically one. If both vanish the same holds. Otherwise a cyclic algebra parameter for generator $g$ is $c(g,g)c(g^2,g)$, by cubing the lift of $g$ in its crossed product. This gives
$$
 \begin{array}{c|c}
  (\alpha(g),\beta(g))&\text{parameter}\\\hline
      (1,0)&\widehat X_1/\widehat X_0\\
      (0,1)&\widehat Y_2/\widehat Y_0 .
 \end{array}                                                  \tag{9}
$$
For the first row the parameter is a local norm from the cubic cut out by $\alpha$. Indeed at a fixed $c$ the products $\prod_j P_{ijc}=K_c(a_i-r_c)X_i$ in C22/gale.md §6 give
$$
 \frac{\widehat X_1}{\widehat X_0}
   =\prod_j \frac{P_{1jc}/p_{1jc}}{P_{0jc}/p_{0jc}}
$$
with $p_{ijc}$ the corresponding constant readings. The product is a norm as $j$ runs over the only moving index. These computations are valid on the line complement, which suffices by density.

Only the second row remains. At a place of that type all $w_j$ are in the local field, and (6) gives $v(w_j)=A_j-v(G)/3$. Consequently (5) gives
$$
                 v(\widehat Y_2/\widehat Y_0)
                         \equiv v(y_0w_0)-v(y_2w_2)\pmod3.
$$
Moreover $\sum_j v(y_jw_j)\equiv0\pmod3$. Indeed the normalized products agree, $\widehat X_i$ are conjugate, and $v(Y_jw_j)$ are all congruent at the chosen evaluation. This works after the prime-to-three extension of §4 or §5, and hence over the original field by division by the ramification index. It follows that $Q_X$ is a local $\beta$-norm there. At every other place it is automatically a local full norm, since $L$ and $E$ have the same local degree there or $\beta$ is trivial.

Finally apply the weighted formula of [norm.md](norm.md) §2 with the roles of $\alpha,\beta$ interchanged and cyclic preimage $y_0w_0$. In order $0,1,2$ for a generator on which $\alpha=1$, its conjugates have indices $0,2,1$. For $s_j=v(y_jw_j)$ the weighted valuation is
$$
                  s_2+2s_1=s_2-s_1=s_0-s_2\pmod3.
$$
This is the valuation in (9). The reversal of the cup factors contributes only a common sign. The weighted sum is therefore the entire prescribed test up to one unit, proving (7).
