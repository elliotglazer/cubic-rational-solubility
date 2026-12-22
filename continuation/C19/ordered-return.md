# Return from the ternary and pure neighbors in the ordered six-output case

This comparison assumes the common scalar and the four first systems of [C10/ordered.md](../C10/ordered.md), with one extra linear choice made in §1 below. It assumes the local conditions of that construction, the geometric identifications in notes/h3-mixed-terminal.md §§4–5, the signed finite Cassels–Tate duality and rank hypotheses, and the conclusions on $C'$ of [C26/orderedmixed.md](../C26/orderedmixed.md) §5 **including** the indicated Kummer property of $Y\psi-E\alpha$. Assume the original mark $\eta$ has a length-two Selmer lift. All claims concern this same scalar over the ordered ground field $k\supset\mathbf Q(D)$, with $\zeta_3\notin k$.

Write $A,B$ for the marked and opposite first systems, with subscripts naming the variety. Put
$$
 N=E_{m+\psi}\times E_{m-\psi}\times C',\quad
 S_A=\mathrm{Sha}_{N,A},\quad S_B=\mathrm{Sha}_{N,B},\quad
 X=\mathrm{Sha}_{J,A},\quad Y_0=\mathrm{Sha}_{J,B}
$$
using the three-primary groups and keeping the coordinate $Y$ separate. Let $f:J\to N,\ g:N\to J$ be the first neighbor maps with $fg=gf=\lambda^2$, adjoint up to a unit. At the first level the signs on $N$ are all $\chi$ in $A$, all trivial in $B$. Put $h=\#\{\text{active places}\}, j=\#\{v\mid3\}$, $D_0=h+2j$.

**Conclusion.** The first dimensions on $J$ are $(D_0+5,D_0-2)$. Write $p=\dim K_{J,B}$ for the opposite first point dimension. One has $p=0$ or $1$, and
$$
 \dim K_{J,A}=7-p,\quad \dim\lambda^2 X=2,\quad
 \dim\lambda^2Y_0=2-2p,\quad
 \dim\lambda^3 X=\dim\lambda^3Y_0=1-p,\quad
 \lambda^4 X=\lambda^4Y_0=0 .
$$
The two primary pairing ranks are equal and at most two. The map $g:S_A\to X$ is injective with image $\lambda^2X$. In particular, even if the original mark passes its entire secondary test, there are still two scalar coordinates to account for. Section 5 identifies one of them with $p$, and the other with the coefficient of $gD_{J_*}$ once $p=0$. Neither coordinate is proved zero here.

## 1. Adding the exact middle systems

For the original residual flag $U\subset V=U^\perp\subset M$ the middle coefficient is trivial on $A$, cyclotomic on $B$. Its local condition, obtained by imposing zero upper and projecting to the middle, will be called $L_*$ in the cyclotomic orientation. It is the ramified $\alpha$-line at all active places, the plane $B_0=\langle[2],\alpha\rangle$ at every completion over three, and the common scalar graphs or unramified spaces elsewhere. Indeed at each active place the upper coboundary gives $\alpha$, and the middle is self-dual on the split local coefficients. At three use [C10/denomeighteen.md](../C10/denomeighteen.md) §2. Elsewhere use the common graphs or the unramified comparison. The dual local condition on the additive coefficient is the corresponding middle on $A$, by duality of the residual flag.

In the old space of C10/ordered.md §3.3 use the same $L_*$ for the product at the old places. Then
$$
                L_*\cap U_0=\langle\alpha,\psi,m\rangle .
$$
The six negative edge equations force all angular coefficients equal by connectedness, exactly as on the three pure axes. The three classes left meet all the local conditions and are independent by the two orderings and the values over three. Also $d,\rho_d$ have independent restrictions on $L_*$ by the two orderings of the negative edges. Hence the extra subspace in $V=(h_0,d,\rho_d)^\perp/U_0$ obtained from $L_*\cap(d,\rho_d)^\perp$ has dimension $\ell-5$, one less than the other four.

Here is the linear algebra permitting this fifth condition. Suppose four $n$-planes $A_i$ over $\mathbf F_3$ already have a common complement $W$. It can be chosen disjoint also from any $(n-1)$-plane $E$. If $0\ne w\in W\cap E$, write $W=\langle w\rangle+W'$ as a direct sum. The complement of the four hyperplanes $A_i+W'$ contains $w$ and its span has codimension at most one. To verify this normalize the four defining forms to equal one on $w$. Their joint image $M_0\subset\mathbf F_3^4$ contains the all-ones vector. The sign vectors in $M_0$ span codimension at most one in $M_0$. This is immediate for dimensions at most two and four. For dimension three the single relation has coefficient sum zero. With support two it identifies two entries. With support three it forces three equal entries among sign vectors, leaving two independent choices. With support four it has form $x_1+x_2=x_3+x_4$, allowing the all-ones vector and the two independent sign vectors $(1,-1,1,-1),(1,-1,-1,1)$. This proves the assertion, since the span of the preimage also contains the common kernel. Now $E+W'$ has codimension at least two. Take $x$ in the hyperplane complement outside $E+W'$. The replacement $W'+\langle x\rangle$ still complements all four planes, with intersection with $E$ smaller by one. Iterate.

Thus C10/ordered.md (4) may also be imposed on $L_*$. The terminal-output argument there applies without change to this local system. Its cyclotomic dimension is three and its additive dimension one by Euler difference two. We denote the new additive middle class by $\beta$; it is not to be confused with $d$ or $\rho_d$.

## 2. The residual flag on $J$

On first modules write $u=w_1,\ v=(w_2-w_3)/2$, so $w_2=u+v,\ w_3=u-v$. Let $x_2,x_3,Z,E,Y$ be the coordinates on $N$ of the two pure factors and $C'$. In these coordinates the upper map is
$$
       Q(b,c)=(b+c,b-c,0,-c,b),                                  \tag{3}
$$
and the lower map induced by $g$ is
$$
          (x_2,x_3,z,e,y)\longmapsto
                       u(x_2+x_3+z+y)+v(x_2-x_3-e).              \tag{4}
$$
Here the signs on $U$ are $\chi,\chi$ on $A$ and $1,1$ on $B$. The orderings change simultaneously with the sign of $\psi$.

The projected upper first systems have dimensions $1,0$. In fact (3) must be a first neighbor class by functoriality, even for the Selmer system formed using projected local conditions. On the opposite side the two pure coordinates must vanish. On the marked side write $m_1=m+\alpha$. By the assumed $C'$ basis we must have
$$
 b=l m_1+k\psi,\quad
 c=l\psi+k\alpha-a m-b_H H-b_J J_* .
$$
The independent fresh residues of $m,H,J_*$ force $b_H=b_J=0$ by the pure bases. Then $b+c=(l-a)m+(l+k)(\psi+\alpha)$ lies in $\langle m+\psi,\psi+\alpha\rangle$, forcing $l=a$; similarly $b-c$ forces $l=-a$. Thus only the marked line remains, and is present by hypothesis.

The two pure factors have product Euler differences $4,-4$. The excess of the inverse lower local systems over this product is $D_0$ on each sign, by [C10/oddreturn.md](../C10/oddreturn.md) §3 at the split active and ordinary cyclotomic places, with no $\mathbf Q_3$ place in this variant. In particular the first inverse lower dimensions before mapping into $M$ are
$$
                           D_0+4,\quad D_0-3
$$
by the lower/upper duality and Greenberg–Wiles formula of [C10/twosign.md](../C10/twosign.md) §1.

There is one boundary on the marked lower, the line
$$
                              u\alpha-v\psi .                   \tag{5}
$$
Indeed the fixed middle vector $q_C$ displaces by this element, and the marked upper has no invariants. On the opposite side the middle is cyclotomic and the two invariant upper vectors displace in the middle by independent linear combinations of $\alpha,\psi$. These formulas follow from the middle displacement in notes/h3-mixed-terminal.md §1 and adjunction in the residual form. Thus the lower images have dimensions $D_0+3,D_0-3$. Modulo them the two middle systems each contribute one, namely $\beta$ on the marked side and $m$ modulo $\alpha,\psi$ on the opposite.

For precision, the last assertion uses global liftability of the middle systems. For $0\to U\to V\to V/U\to0$ give $V$ the inverse local conditions from $M$ and $V/U$ their projected conditions. The local conditions on the dual extension $M^\vee(1)/U^\vee_{\rm low}$ are the projections of the full opposite first conditions, by orthogonality. The obstruction to realizing a middle Selmer class in $V$ pairs with the dual projected upper Selmer system. This is the usual Poitou–Tate connecting pairing. It vanishes on any upper test admitting an actual global lift with those dual local conditions. One way to see this directly is to use the Selmer complexes with the chosen local conditions: the boundary from $H^1_{\rm sel}(V/U)$ to $H^2_{\rm sel}(U)$ is adjoint to the boundary from $H^1_{\rm sel}(U^\vee(1))$ of the dual extension. Here the dual upper is either zero or generated by the upper of the actual $\eta$, so every middle class lifts. The two opposite upper boundaries have precisely the middle projections just described. Adding the one realized marked upper proves the claimed first dimensions.

## 3. The point subgroups

On $N$ the first dimensions are $11,1$; the point dimensions are $10,0$. The only nonpoint first directions modulo points are $D_{J_*}=EJ_*+Z\rho_{J_*}$ on $A$ and $D_d=Ed+Z\rho_d$ on $B$. The two groups $S_A,S_B$ each have order nine, killed by $\lambda^2$ with one-dimensional first kernels and perfect alternating pairings. We use here the nonzero secondary entry and the projected-mark assumption of C26/orderedmixed.md. The two signed $\lambda$ maps have rank one.

The common free rank is five, two from the pure pair and three from the ternary neighbor. The original first torsion dimension is two, from the two opposite invariant lower directions; there are no other first invariants by (5) and the upper displacement calculation. Hence
$$
                   \dim K_{J,A}+\dim K_{J,B}=7.
$$
There are already six independent marked lower points. In fact apart from $D_H,D_{J_*}$, the nine first generators of $A_N$ are points and their lower images, together with (5), span the six-dimensional space
$$
                         \langle u,v\rangle\otimes
                                   \langle m,\alpha,\psi\rangle .
$$
For example their lists of coordinates in this space are
$$
\begin{array}{cc}
 (m+\psi,m+\psi),&(\psi+\alpha,\psi+\alpha),\\
 (m-\psi,-m+\psi),&(\psi-\alpha,-\psi+\alpha),\\
 (m+\alpha,0),&(\psi,0),\\
 (0,-m),&(m,\psi),\\
 (\psi,\alpha).&
\end{array}
$$
Modulo (5) these yield five dimensions. The point $gD_H$ adds one by its $v$-coordinate $-H$. The class $gD_{J_*}$ is independent of all six by the $v$-coordinate $-J_*$. Also $gD_d$ is nonzero on the opposite lower, by $-d$ and absence of an opposite lower boundary. In particular $p\le1$.

Let $X_2$ be an original length-two Selmer lift of $\eta$. Its projected Weil–Châtelet class $f[X_2]$ lies in $S_B[\lambda]=\langle[D_d]\rangle$ since the neighbor first projection is Kummer. Its image by $g$ is zero. If $gD_d$ is a nonpoint then $f[X_2]=0$. In this event there is an original point with the same upper as $\eta$, in addition to the six lower points. Indeed take $fX_2=dz$ literally, where $\lambda^2z$ is rational in the appropriate sign. Then $gz$ is rational since $g\,dz=0$. For $w$ with $fw=z$ one has $\lambda^2 w=gz$, and subtracting $dw$ from $X_2$ leaves a cocycle in the two-layer kernel of $f$. Its reduction is lower, by [C26/secondlocal.md](../C26/secondlocal.md) (2).

It follows that $gD_{J_*}$ is always a nonpoint. Otherwise we have seven marked lower points, making $gD_d$ a nonpoint and so supplying an eighth point by the preceding paragraph. The same reasoning gives the equivalences
$$
  p=0\quad\Longleftrightarrow\quad gD_d\text{ is a nonpoint}
      \quad\Longleftrightarrow\quad f[X_2]=0.                    \tag{6}
$$
In the other direction a nonzero $p$ prevents any upper point, and hence forces $f[X_2]\ne0$; if $p=0$ the nonzero opposite lower cannot be a point. The projected class is independent of the chosen lift, since the full opposite first system has zero upper.

## 4. Full image on the marked neighbor

Use the notation $g_A,g_B$ and $f_A,f_B$ for the maps on the indicated three-primary groups. By perfect alternating pairings and adjunction on either sign,
$$
       f_A X=(\ker g_A)^\perp,\qquad
       \lambda^2 X=g_A(\ker g_A)^\perp                           \tag{7}
$$
and the corresponding equalities hold with $B,Y_0$.

In fact $g_A$ is injective. Choose $L\in S_B$ with $\lambda L=[D_{J_*}]$. Then $g_B L$ annihilates $Y_0[\lambda]$ by adjunction since $f_B$ kills that subgroup, by the zero opposite upper. Hence $g_BL\in\lambda X$, by adjunction of the signed $\lambda$ maps. This gives
$$
                      0\ne g_A[D_{J_*}]\in\lambda^2 X .
$$
A proper nonzero kernel of $g_A$ would be a line in the alternating plane $S_A$, hence equal to its own orthogonal. This contradicts (7). Thus $f_A$ is onto and $\lambda^2 X=g_A S_A$.

If $p=0$, $g_B$ is injective since its first kernel maps nontrivially by (6), and every element outside it has $\lambda$-image generating $[D_{J_*}]$, which survives under $g_A$. If $p=1$, the kernel of $g_B$ is precisely $S_B[\lambda]$ by the same argument. Equations (7) now give the asserted dimensions at powers two, three and four.

For completeness let $r_A,r_B$ be the primary pairing ranks. Each is at most two since the lower pairs trivially with itself as in C10/oddreturn.md §3 and the original marked upper is radical. The middle supplies just one extra vector on each side. Write $x=\dim X[\lambda]=D_0-2+p$, $y=\dim Y_0[\lambda]=D_0-2-p$. The length (base-three logarithm of order) of $\lambda Y_0$ is $x-r_A+\dim\lambda^2Y_0$, because the primary radical modulo points is $X[\lambda]\cap\lambda Y_0$. Similarly the length of $\lambda X$ is $y-r_B+\dim\lambda^2X$. These lengths are equal by adjunction, so $r_A=r_B$.

## 5. Exact residual tests

The full secondary vanishing of the mark is equivalent to $[\eta]\in\lambda^2X=g_AS_A$, by the ordinary Kummer sequences. Indeed a length-three lift corresponds precisely to a $\lambda^2$-preimage of its Weil–Châtelet class, with any first Kummer discrepancy corrected by a global point. It follows that, after secondary vanishing, there is a **unique** $b_*\in S_A$ with $g_A b_*=[\eta]$. By (7) its pairings can be read against any two $Z_i\in X$ whose images $f_A Z_i$ form a basis of $S_A$. Namely
$$
               \langle[\eta],Z_i\rangle_J
                     =\pm\langle b_*,f_A Z_i\rangle_N .
$$
One can take $Z_i$ represented through at most four layers since $\lambda^4X=0$.

In this situation $\lambda b_*$ detects $p$. Indeed choose $Z\in X$ with $f_A Z=b_*$. Then $\lambda^2 Z=[\eta]$ and we may take $[X_2]=\lambda Z$, adjusting the first Kummer by a point if needed. Hence $f[X_2]=\lambda b_*$. By (6) the vanishing of this coordinate is exactly $p=0$. In that case $b_*$ is a multiple of $[D_{J_*}]$, and the remaining coefficient is tested by any $Z_i$ mapping to a complementary vector. Equivalently $[\eta]$ is Kummer exactly when it lifts to length five, or when it passes the secondary test and both coordinates here vanish.

No choice of terminal outputs to impose those final tests is established in this note. In particular the explicit point of the auxiliary elliptic curve, the rank counts, and the primary assumptions alone have not evaluated these conditions.
