# The two tritangent constants and three bracket matrices

Use C14/norm.md and the rotation model of paper/definitepair.tex. Suppose the Galois image is the rotation plane $A$ with $v=\alpha(e_1-e_2)-\beta(1,1,1)$. Work first over $\mathbf Q$, with the additive cyclic cubic fields $F_\alpha,F_\beta$ and their compositum $L$. One can subsequently extend constants to $\mathbf Q(\zeta)$.

## 1. Coordinates over the ground field

Index the nine lines $\ell_{12}(a,b)$ by $i=a+b,\ j=a-b$. Two distinct lines in this grid meet precisely in a common row or column, by the line intersection formula. Thus the three rows and three columns give two sets of tritangent planes $X_i,Y_j$. The equations of the planes may be taken equivariantly since the stabilizers fix the plane, and then
$$
         X_0 X_1 X_2=qY_0Y_1Y_2
$$
on the cubic, for a nonzero rational $q$, since both products have the same divisor. The two cubic forms are distinct up to scale, so their difference is a defining cubic equation.

The six forms span four dimensions. Otherwise there is a point where all vanish, a singular point. Their two-dimensional space of relations has a rational basis in the equivariant coordinates by descent. Every coefficient occurs nontrivially in some relation, since a point with one nonzero coordinate and the rest zero would be singular as well. Take a first relation with all coefficients nonzero and absorb them into the forms, adjusting $q$. Thus
$$
        \sum X_i+\sum Y_j=0,\qquad \sum a_i X_i+\sum b_j Y_j=0 .
$$
The $a_i$ and $b_j$ are respectively in $F_\beta$ and $F_\alpha$. No $a_i=b_j$ is possible, since the point supported on just the corresponding $X_i,Y_j$ would be singular. We allow coincidences within one family.

Put
$$
      A(r)=\prod_i(a_i-r),\qquad B(r)=\prod_j(b_j-r).
$$
The three roots $r_c$ of $B(r)+qA(r)=0$ on the projective relation line are simple. Indeed a multiple finite root would give the singular point $X_i=1/(a_i-r),\ Y_j=-1/(b_j-r)$, by the derivative equation and the two relations. The same argument after changing the basis treats infinity. More explicitly any rational change of affine chart with the six parameters finite changes the forms by the linear denominators and changes $q$ accordingly. The binary cubic in the new coordinates is the transformed one up to scale. Choose such a chart with all three roots finite as well. None equals any $a_i,b_j$.

The remaining eighteen lines are
$$
                 (a_i-r_c)X_i+(b_{\pi(i)}-r_c)Y_{\pi(i)}=0
                       \quad(i=0,1,2),                         \tag{1}
$$
one for each root and permutation. The three equations sum to zero. On substituting for $Y_{\pi(i)}$, the remaining relation is $\sum(1-t_i)X_i=0$ with $t_i=(a_i-r_c)/(b_{\pi(i)}-r_c)$. Each coefficient is nonzero. Thus this is a line and its three grid incidences are precisely the positions $(i,\pi(i))$. The product equation holds by the root condition, and distinct roots give distinct ratios. This also proves completeness by the 27-line count.

In the original labels the lines $\ell_{23}(b,c)$ correspond to $\pi(i)=i+b$, and $\ell_{31}(c,a)$ to $\pi(i)=-i-a$. The two permutations sharing a grid position give the two residual lines of the plane
$$
                 P_{ijc}=(a_i-r_c)X_i+(b_j-r_c)Y_j .
$$
Thus the third index $c$ of the original tritangents agrees, after a single relabeling of the roots, for all six permutations. Indeed for each $a,b$ the two residual lines in the tritangent with $\ell_{12}(a,b)$ must use the same root, and this connects all pairs of permutations of opposite parity.

Consequently the three indices $i,j,c$ change by $\beta,-\alpha,-\beta$, respectively. The roots $r_c$ belong to $F_\beta$. We use $\sigma$ with $\beta(\sigma)=1,\alpha(\sigma)=0$ and $\tau$ with $\beta(\tau)=0,\alpha(\tau)=-1$. Thus
$$
         \sigma a_i=a_{i+1},\qquad \sigma r_c=r_{c-1},\qquad
                           \tau b_j=b_{j+1}.
$$

## 2. Exact orbit ratios

Let $\Lambda_d=\prod_{i,j}P_{ij,d-i}$. All three products have the reduced sum of all 27 lines as their divisor. In the coordinates above one has exactly
$$
        \boxed{\quad
        \frac{\Lambda_d}{\Lambda_0}
           =\frac{\prod_i (a_i-r_{d-i})}{\prod_i(a_i-r_{-i})}
           =N_{F_\beta/\mathbf Q}\frac{a_0-r_d}{a_0-r_0}.
        \quad}                                                 \tag{2}
$$
Changing orbit representatives of the planes changes these constants only by norms from $L$.

To verify (2), take the point $X_0=Y_0=Y_1=0$. There $X_1,X_2\ne0$ since $a_i\ne b_j$. Divide by $Y_0Y_1Y_2$ before specializing, using $X_0=qY_0Y_1Y_2/(X_1X_2)$. In the zeroth row the specialized quotient is $B(r_d)$. In either other row the first two factors specialize to $(a_i-r_{d-i})X_i$, the third to $-(a_{-i}-r_{d-i})X_{-i}$ by the two relations. Since $B(r_d)=-qA(r_d)$, the total is
$$
       -q X_1^3 X_2^3
             \left(\prod_{i=1,2}\prod_{c}(a_i-r_c)\right)
                  \prod_i(a_i-r_{d-i}).
$$
The first two factors are independent of $d$. This works even if $Y_2=0$, since the row quotient already has a regular expression by the product equation.

## 3. Three bracket matrices

Write $[L,M]$ here for a Plücker bracket, and always form its multiplicative cross ratio in two pairs of lines, so the choices of bases and overall determinant cancel. With $C_c=\ell_{31}(c,0)$ one has
$$
  \frac{[C_c,\ell_{12}(2,b)]}{[C_c,\ell_{12}(1,b+1)]}
           \ \sim\  \frac{a_{b+1}-r_c}{a_b-r_c} .              \tag{3}
$$
The comparison sign means a nonzero factor independent of $c$. Indeed the two grid positions have row $b-1$ and columns $-b-1,-b$. On $C_c$, $Y_{-i}=-t_iX_i$ and $\sum(1-t_i)X_i=0$. A bracket with the grid line $X_i=Y_j=0$ is proportional to the determinant of the restriction of $X_i,Y_j$. The quotient is therefore proportional to
$$
               -\frac{t_{b+1}(1-t_b)}{t_b(1-t_{b+1})},
             \qquad \frac{t_i}{1-t_i}
                         =\frac{a_i-r_c}{b_{-i}-a_i},
$$
proving (3).

Similarly fix a column $j$, and use its two grid positions with row $i\ne-j$. Taking the same bracket against $C_c$ gives, up to inversion and a factor independent of $c$, the ratio of the two $b_{-i}-r_c$, by $1-t_i=(b_{-i}-a_i)/(b_{-i}-r_c)$. Finally the bracket between a pair of grid lines in distinct rows and distinct columns is proportional to $a_{i''}-b_{j''}$, where the unused row and column are $i'',j''$. For this last formula choose line bases by the ambient volume form and $X_i\wedge Y_j$; the determinant of the four coordinate forms on the common kernel of the two relations is the complementary two-by-two minor up to the permutation sign and common factor. Hence cross ratios for one fixed-row pair against a fixed-column pair give the cross ratios of the matrix $a_i-b_j$, up to inversion and sign. The sign disappears modulo cubes.

## 4. An implication of the proposed first-digit identification

Assume the logarithmic cross ratios of (3) for $c=1$ versus $c=0$, for all $b$, equal one fixed ground-field cube class $[\Psi]$ over $L$, as proposed by C14 via C19/bracket-lift.md. This is a hypothesis of the present implication. C19 §4 states the formula for skew pairs. Its proof using §3 also works for a meeting pair in the first slot if both comparison lines are skew to both members, since the residues of the bracket ratio there were proved for arbitrary lines.

Set $D_c=a_0-r_c,\ A_0=D_0/D_1,\ B_0=D_2/D_1$. Formula (3) for $b=0,1$ gives respectively
$$
        A_0\,\sigma B_0,\qquad
        \frac{\sigma^2(A_0/B_0)}{\sigma B_0}.
$$
Write $d=\sigma-1$ on additive cube classes. Invariance of the first and equality to the second give
$$
 d(A_0+B_0)+d^2B_0=0,\qquad
 d(A_0+B_0)=d^2(A_0-B_0)
$$
in this additive notation. Thus $d^2 A_0=d^2 B_0=0$. Since $d^2=1+\sigma+\sigma^2$ on these classes, both constants in (2) are cubes in the cyclic line compositum. They are rational numbers and the line compositum over $\mathbf Q$ is abelian, so in fact both are rational cubes. Indeed a noncube rational number would generate a non-Galois pure cubic subfield. This argument also works after adjoining $\zeta$.

Consequently the full-norm conditions on these two orbit constants alone cannot detect the desired linking value under these hypotheses. Any rational cube is a norm from a locally cyclic bicyclic extension in the situation of C14/norm.md §2, by taking the cyclic norm preimage to be the corresponding ground-field element and applying formula (2) there. The geometric identity for $\Psi$ and the search for an additional condition remain separate tasks.

## 5. Signs in the other two bracket matrices

Use $L_{ij}$ for the grid lines. Increasing $j$ at fixed $i$ gives $e_1+e_2=g-u$ as a line difference modulo the bottom $z$ coordinate of the root lattice. Increasing $i$ at fixed $j$ gives $m=e_1-e_2$. The increment of $c$ on $C_c$ gives $-e_3=g+u$. These follow immediately by differentiating the powers $\zeta_d^a,\zeta_d^b$ in the line labels modulo $\lambda_d^2$, since $a=-i-j,\ b=j-i$. Here $u$ is the root vector of the rotation model.

Fix the convention in which (3) at $c=1$ versus $c=0$ gives $+\psi$. If the two pairings of $g\pm u$ against $m$ give $+b$ in the same convention, then
$$
 \begin{split}
       (\sigma-1)(\tau-1)[a_0-b_0]&=b,\\
       (\sigma-1)(\tau-1)[b_0-r_0]&=b .
 \end{split}                                                    \tag{4}
$$
Indeed the pair $L_{0,2}-L_{0,1}$ against $L_{2,0}-L_{1,0}$ gives
$(a_1-b_1)(a_2-b_2)/((a_2-b_1)(a_1-b_2))$, by the complementary minors above. The second pair against $C_1-C_0$ gives the $c$-increment of $(b_1-r_c)/(b_2-r_c)$ by §3. The indices $j$ and $c$ move respectively forward and backward under $\tau,\sigma$, giving the same sign in both formulas after translation by the group.

## 6. Row and column identities

For a fixed $c$, abbreviate
$$
    U_i=(a_i-r_c)X_i,\qquad V_j=(b_j-r_c)Y_j,\qquad
                 K_c=e_2(V)-e_2(U).
$$
Here $e_2$ is the second elementary symmetric function. The polynomials $\prod_j(T+V_j),\prod_i(T-U_i)$ differ by $K_c T$ on the cubic, since the sums of the two triples are opposite and their products are opposite. Substituting $U_i,-V_j$ respectively gives
$$
             \prod_j P_{ijc}=K_c U_i,\qquad
             \prod_i P_{ijc}=-K_c V_j .                        \tag{5}
$$
**Sign check.** At $T=-V_j$, the difference of polynomials is $0-(-1)^3\prod_i(V_j+U_i)=\prod_iP_{ijc}$, as required.

In particular on the open complement of the 27 lines these identities hold as identities of units after dividing through by common degrees. If an equivariant origin for the unit torus is used, all the ratios of the $P,X,Y,K$ evaluations obey the same equalities. One may trivialize the degree by any invariant nonzero reference evaluation in the descended degree-one torsor, which exists by Hilbert 90. In the resulting coordinates $K_c$ belongs to $F_\beta$ and
$$
      (a_i-r_c)X_iK_c=N_{L/F_\beta}(P_{i0c}) .
$$
For example, over $F_\beta$ the expression for $\Psi$ in §4 is the norm of
$$
              (P_{000}/P_{001})\,\sigma(P_{002}/P_{001}).
$$
This yields a relative norm. It does not yet give an absolute norm from $L$.

## 7. The transverse column products

Suppose in this section that the $b_j$ are distinct. By cyclicity the only excluded case has all three equal. Take equivariant tritangent forms $Y'_m$ for the planes of $\ell_{23}(b,c)$ with $b-c=m$, and $Y''_n$ for the planes of $\ell_{31}(c,a)$ with $c-a=n$. They are defined over $F_\alpha$. On our cubic,
$$
  \prod_i P_{i,j,d-i}=c_{jd}Y_jY'_{j-d}Y''_{j+d}.               \tag{6}
$$
Indeed the two sides have the same nine lines, since $b=j-i,\ a=-i-j,\ c=d-i$. On an equivariant origin the left side gives $N_{L/F_\alpha}P_{0jd}$.

Here are explicit formulas for $c_{jd}$ and for relative changes of the constants, avoiding line solving. Let $Z_{k,j}$ be the point where $X_k=1,\ X_{i\ne k}=Y_j=0$. Its remaining two entries are
$$
 Y_{j+1}=\frac{b_{j-1}-a_k}{b_{j+1}-b_{j-1}},\qquad
 Y_{j-1}=\frac{a_k-b_{j+1}}{b_{j+1}-b_{j-1}}.
$$
Put $W'_{jd}=Y'_{j-d}(Z_{0,j}),\quad W''_{jd}=Y''_{j+d}(Z_{0,j})$. They are nonzero since no non-grid line meets both grid lines through this point. Divide (6) by $Y_j$ and specialize at $Z_{0,j}$, using $X_1 X_2=qY_jY_{j+1}Y_{j-1}/X_0$ termwise in the product. This gives
$$
 \boxed{\displaystyle
     c_{jd}=\frac{-q\,N_{F_\beta/\mathbf Q}D_d}{(b_{j+1}-b_{j-1})^2}
                   \frac{(b_{j+1}-a_0)(b_{j-1}-a_0)}
                              {W'_{jd}W''_{jd}}.}                \tag{7}
$$
Equivariance gives $W^\star_{jd}=\tau^j W^\star_{0d}$ for either family. Write
$$
 \phi'_{jd}=\frac{b_{j-1}-a_1}{b_{j+1}-a_0}
                    \frac{b_{j+1}-r_{d+1}}{b_{j-1}-r_{d+1}},
 \qquad
 \phi''_{jd}=\frac{b_{j+1}-a_1}{b_{j-1}-a_0}
                    \frac{b_{j-1}-r_{d+1}}{b_{j+1}-r_{d+1}}.
$$
Then
$$
        \frac{\sigma W'_{jd}}{W'_{jd}}=\phi'_{jd},\qquad
        \frac{\sigma W''_{jd}}{W''_{jd}}=\phi''_{jd}.            \tag{8}
$$
To see this, take a representative of the plane form
$\sum p_iX_i+\sum t_lY_l$ with $t_{j+1}=t_{j-1}=0$, using the two relations. Then its value at $Z_{k,j}$ is $p_k$. For $Y'_{j-d}$, the line $\ell_{23}(j+1,d+1)$ pairs $X_0,X_1$ with $Y_{j+1},Y_{j-1}$. By (1) the ratios of $p_0,p_1$ to the corresponding $1-t_i$ of (1) agree, where now $t_i$ denotes the substitution in (1). This gives the first identity. For $Y''_{j+d}$, the corresponding line pairs these $X$'s in reverse order with the same two $Y$'s, giving the second. In particular (8) checks that (7) is fixed by $\sigma$.

For relative changes, put $h=(a_1-b_2)/(a_0-b_2)$. Then
$$
 \boxed{\qquad
 \frac{\tau W'_{0,d+1}}{W'_{0d}}
       =\frac{\phi'_{0d}-h}{\phi'_{1,d+1}-h},\qquad
 \frac{\tau W''_{0,d-1}}{W''_{0d}}
       =\frac{\phi''_{0d}-h}{\phi''_{1,d-1}-h}. \qquad}         \tag{9}
$$
Indeed the two planes being evaluated on each side within a family are identical as linear forms. Their difference of evaluations between $Z_{k,1}$ and $Z_{k,0}$ is proportional to $a_k-b_2$, with the proportionality independent of $k$, by the displayed coordinates of $Z$. Hence the ratio of these differences at $k=1$ and $k=0$, in cross-multiplied form, gives exactly (9) using (8). The indicated denominators are nonzero. After clearing factors they are nonzero multiples respectively of $(b_0-b_2)(a_1-r_{d-1})$ and $(b_0-b_2)(r_d-a_0)$, up to signs.

Thus one can start with any nonzero Hilbert 90 solutions of (8) for $j=d=0$, determine the other values by (9) and equivariance, and evaluate (7). Changing the two initial solutions merely rescales the two equivariant families of plane forms by $F_\alpha^\times$ and its conjugates.
