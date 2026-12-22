# A rank caveat and an exact residual alternative

Assume the constructions of C26/allzero.md and C10/allzero.md with exactly three active rational primes. Use the geometric, local, analytic and finiteness inputs there, but only the derived ranks when explicitly justified below. Write $N=P\times C'$, with $P$ the exchanged pair, and $f,g$ for the first comparison maps with $fg=gf=\lambda^2$. Put $X=\mathrm{Sha}_{J,A},Y_0=\mathrm{Sha}_{J,B}$ for the two original three-primary groups, and write $K_A,K_B$ for their first global Kummer spaces on the original lattice.

## 1. A tempting zero entry does not prove a rank increase

One could impose
$$
                 \operatorname{CT}_{E_1}(r,\gamma)=0                \tag{1}
$$
in place of its nonvanishing in C26/allzero.md (4), keeping the opposite distinguished primary pairing perfect. This does yield a three-dimensional marked primary radical on $E_1$. However these data alone are insufficient to infer rank three. Here is an abstract countermodel to that inference, without any assertion of its arithmetic realization.

Take finite groups with alternating pairings
$$
 X_1=(\mathbf Z/9)^2,\qquad
 Y_1=Y'\oplus Y'',\qquad Y'=Y''=\mathbf F_3^2,
$$
using the ordinary determinant divided by nine on the first and divided by three on each summand of the second. Set
$$
       \lambda x=(0,\bar x),\qquad
       \lambda(y',y'')=-3y'' .
$$
The maps are negative adjoints, and both composites are multiplication by $-3$. The first kernel on $X_1$ is $3X_1$, with zero primary pairing and equal to $\lambda Y_1$. On $Y_1$ it is $Y'$, with perfect primary pairing. Adding just one marked first point dimension now fits the two first dimensions $(3,2)$, both primary pairings and rank one. The missing step would be to exclude $\lambda^2 X_1\ne0$. The same ambiguity applies to the mixed factor on adding its known torsion and its extra opposite primary plane. In particular the rank-eight version on the original variety needs separately proved rank lower bounds.

## 2. The rank-four version

Instead keep the **nonzero** entries of C26/allzero.md (4). The marked and opposite distinguished radical dimensions are then $(1,0)$, and the mixed ones $(1,1)$ by the linked entry and mixed comparison of C10/allzero.md. Together with the parity and actual-point inputs these force the ranks $1,1,2$ on the distinguished, mixed and exchanged factors, so the original free rank is four. The total original first point dimension is five.

Use the first systems and primary comparisons of C10/allzero.md. For this rank choice the marked and opposite first dimensions on $C'$ are $9,4$, with primary ranks $6,4$. Indeed on either sign $Z$ against $Y$ gives the corresponding distinguished primary rank two and hence a four-dimensional nondegenerate alternating block. On the marked side also use the nonzero entry between $E\alpha,E\tau$; both are orthogonal to $Z$, so their couplings to the two $Y$ vectors can be removed by adding $Z$ vectors. These lower bounds are equalities by the total point count of three. Thus the two groups on $N$ are killed by $\lambda$, of dimensions $6,4$, and on the opposite side every first class of $N$ maps injectively to Sha.

The two original first dimensions are $11,2$, with the upper image precisely $\langle\eta_{\rm top}\rangle$. The marked lower inverse has dimension eight and is the **full** image of the marked first system on $N$ under $g$, by the independence calculation of C10/allzero.md §4. Consequently every class of zero upper is orthogonal to this entire lower system in the primary pairing: it is killed on first coefficients by $f$, and $g$ is its adjoint up to sign. The other upper line is represented by $\eta$, which is in the radical by construction. This leaves at most rank two on the marked first system. On the opposite side every class is lower and the primary pairing is zero.

Set $p=\dim K_B$. Then $p\le1$ by the four independent marked lower points in C10/oddreturn.md. The following is the complete dimension alternative:
$$
\begin{array}{c|cc}
     &p=0&p=1\\ \hline
 \dim K_A&5&4\\
 \dim X[\lambda]&6&7\\
 \dim Y_0[\lambda]&2&1\\
 \dim \lambda^2X&4&4\\
 \dim \lambda^2Y_0&2&0\\
 \operatorname{rank}\operatorname{CT}_{1,A}&2&2\\
 \operatorname{rank}\operatorname{CT}_{2}&0&1.
\end{array}                                                       \tag{2}
$$
Here the final row means the pairing between the two primary radicals modulo points. Both $\lambda^3$ images vanish by comparison with $N$.

Indeed $g$ on the opposite Sha of $N$ has kernel dimension $2+p$, containing the nondegenerate plane of $(Z-Y)d_i$ imposed by construction. Adjointness gives $fY_0=(\ker g)^\perp$. Thus $\lambda^2Y_0=g(\ker g)^\perp$ has dimension $2-2p$, since for $p=1$ any hyperplane contains its orthogonal line. Write $m=\dim\lambda^2X$; it is at most four since $g$ on the marked first classes lands in the eight-dimensional lower space with at least four point dimensions.

For a finite three-group write $\ell(G)=\log_3\#G$. The opposite primary radical modulo points is the full $Y_0[\lambda]$, contained in $\lambda X$. Consequently
$$
        \ell(\lambda Y_0)=\ell(\lambda X)=2-p+m
$$
by adjointness and the kernel of the map $\lambda X\to\lambda^2X$. The marked primary radical modulo points has dimension
$
  \ell(\lambda Y_0)-(2-2p)=p+m.
$
Its codimension in $X[\lambda]$ is $6-m$, at most two by the preceding orthogonality. Hence $m=4$ and the primary ranks are as in (2). In particular precisely four of the lower dimensions are points, since the marked $g$-image modulo points already contains four dimensions. The secondary radical on the marked side modulo points has dimension $m$, by the ordinary higher-pairing criterion. This proves the last row.

Thus $\eta$ admits a length-three Selmer lift **if and only if** $p=0$. In one direction use (2) and the marked primary lift. In the other, such a lift gives an image in $\lambda^2X$, contained in the image of the lower system. Subtract that lower representative from $\eta$ to obtain a fifth independent marked point, by the nonzero upper. This forces $p=0$. In that case a further four-dimensional terminal image remains, with no vanishing assertion here. If $p=1$ the mark accounts for the nontrivial secondary obstruction.

## 3. Conditional benefit of separately establishing rank eight

If in the variant (1) one could prove the distinguished and mixed free ranks are **both three**, their first marked spaces would be entirely Kummer by their opposite primary ranks. The argument in C10/allzero.md for rank eight would then apply. The two residual marked classes of $C'$ would be accounted for by $E\alpha$ and $(Z-Y)r$, whose primary entry is nonzero. Both map to points on the original system, giving $g\mathrm{Sha}_{N,A}=0$, and hence $fX=0$. The same alternative $p=0,1$ then distinguishes actual vanishing of $\eta$ from a secondary failure, without the terminal four-dimensional image. This is a conditional benefit only, for the reason given in §1.
