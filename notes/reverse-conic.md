# Reversing the conic for the transposed Hesse pair

Working note, 22 December 2026. This gives a point with a prescribed pair of conjugate elliptic labels and at most four linear prime supports plus an auxiliary norm prime. It does **not** prove the necessary lifting across the remaining isogenies.

## 1. Conventions

Use the transposed frame of cyclic-induced.md §1. Thus \(K=k(j),\ j^2=-3\), with quadratic character \(\chi\ne1\); \(A_0=u\in k^\times,\ A_2=\bar A_1,\ v=A_1 A_2,\ U=uv\), and \(w=[A_2/A_1]\) in the anti-invariant part of \(K^\times/K^{\times3}\), or equivalently \(H^1(k,\mathbf F_3)\). Write the coordinate cubic as
\[
 u x_0^3 + A_1 x_1^3 + A_2 x_2^3 - 3d x_0x_1x_2 +(1-d^3/U)Z^3=0
\]
with \(x_2=\bar x_1\). We use additive notation in cube groups, often dropping brackets on the constants.

Use the omitted axis to number the factors in cyclicbridge.tex. Their twist shifts are
\[
                 m_0 = v-u = U+u,\qquad m_1=u+w,\qquad m_2=u-w .
\]
Specialize the binary sign to \(\epsilon=\chi\), and represent its class \(c\) by a cube class of \(k\). The triple of primary labels is
\[
                 \gamma,\quad \gamma+c,\quad \gamma-c,
\]
where the first is a character of \(k\), written over \(K\) as an anti-invariant class. In this normalization the companion has opposite torsion label \(T\in k^\times/k^{\times3}\) and the axis factors have opposite torsion labels \(T+m_i\). Here \(T\) is **not** the multiplier relative to a preexisting plane section. The binary class and the companion twist can both be selected anew.

There are two issues for using the geometric criterion. First the sign independence in the stated Proposition cyclicbridge:target does not hold. The canonical lift there would have to be retained by specialization from the general line, as opposed to inferring uniqueness by the absence of rational kernel. Second even if all four elliptic primary labels are Kummer, this does not immediately realize the specified bottom lift in \(F=N[\lambda]\). See §5.

## 2. Explicit conjugate points

For a twist label \(\tau\in K^\times\) use the equianharmonic model
\[
       l_0+l_1+l_2=0,\qquad l_0l_1l_2=\tau z^3 .
\]
Writing \(P_i\) for its flex with \(l_i=0=z\), use \(P_2\) as origin. Then \(l_0/l_1\) represents the Kummer map up to orientation. Indeed its divisor is \(3(P_0)-3(P_1)\), the value at \(P_2\) is a cube, and the difference \(P_0-P_1\) generates the kernel of the CM division. At \(P_0\) the leading coefficient of this function in \(z/l_1\) is \(-\tau\), as required for the opposite torsion label. Reversing the chosen generator reverses the sign of the represented Kummer label and can be done on the point as well.

Choose \(A=a+bj\) of class \(u+w\), with \(a,b\in k^\times\), by multiplying a chosen representative by a cube. Put
\[
 F_1=ax+bjy,\quad R=N_{K/k}F_1=a^2x^2+3b^2y^2,\qquad
 T=-xy(x-y)(x+y) R/4 .
\]
For \(x,y\in k\) with \(T\ne0\) take
\[
 l_0=Axy,\quad l_1=(x-y)\bar F_1/2,\quad l_2=-(x+y)F_1/2,\quad z=1 .
\]
Addition and multiplication give the two equations for \(\tau=A T\). Write
\[
 H=[l_0/l_1],\qquad
 c=\tfrac12(H+\bar H),\qquad \gamma=\tfrac12(H-\bar H).
\]
The label on the factor with omitted axis 1 is \(H\), that on axis 2 is \(-\bar H\), and both are Kummer. The negative sign amounts to using the negative of the conjugate point when needed. Explicitly
\[
 \boxed{\;
 c=\left[\frac{2u x y R}{x-y}\right],\qquad
 \gamma=w+\tfrac12([F_1]-[\bar F_1]),\qquad
 T-c=\left[\frac{x+y}{u(x-y)}\right].\;}
\]
In the formula for \(c\) we used \(-1/2=1\) in \(\mathbf F_3\). Neither \(c\), \(\gamma\) nor \([T]\) changes under a common scaling of \(x,y\).

## 3. Local checks at the new places

Away from a fixed finite set containing 2,3 and the bad places of the coefficients, use integral primitive local coordinates. The following calculations are in local cube groups. In the first three rows assume exactly the indicated linear factor vanishes modulo the place. Write \(u,w,U\) also for their restrictions.
 
| factor | \(H\) | \(c\) | \(\gamma\) |
|---|---|---|---|
| \(x\) or \(y\) | \(T+u+w\) | \(T+u\) | \(w\) |
| \(x-y\) | \(-(T+u+w)\) | \(-(T+u)\) | \(-w\) |
| \(x+y\) | 0 | 0 | 0 |
| \(F_1\), at the chosen split place of \(K\) | 0 | \(T+u-w\) | \(-c\) |

Indeed at \(l_0=0\) modulo the place, the quotient \((l_0/l_1)/(AT)\) is a unit reducing to \(-1/l_1^3\). At \(l_1=0\) the product \((l_0/l_1)(AT)\) reduces to \(-l_0^3\), and at \(l_2=0\) the ratio \(l_0/l_1\) reduces to \(-1\). In the last row \(\bar H=-(T+u-w)\) at the chosen place while \(H=0\). A prime dividing only the factor \(\beta^3\) in the construction below, outside the prescribed four linear prime ideals and the one prime of \(F_1\), contributes unramified classes even if both \(x,y\) vanish there. Indeed \(R\) has valuation a multiple of 3, the other four factors are units, and valuations of \(F_1\) at both conjugates are multiples of 3.

For the companion and the omitted-axis-0 elliptic factor, the primary classes sought are \(c,\gamma\), respectively. Sufficient fresh local conditions are as follows.

* At \(x,y,x-y\), require \(w=0\) and \(u=0\). Then \(c=\pm T,\ \gamma=0\). At an inert place \(u=0\) is automatic. 
* At \(x+y\) no condition is needed on these classes.
* At the prime of \(F_1\) require \(u=w\) and \(m_0=0\), in particular it suffices to have \(u=w=U=0\). Here \(c=T,\ \gamma=-T\). The place of \(k\) is split by construction.

These assertions follow by using the torsion Kummer lines at split places. At an inert place with ramified \(T\), the kernel of the companion is \(\chi\), so all of the one-dimensional local \(H^1(k_v,\chi)\) is Kummer, by the local isogeny formula or the torsion point in its target. At a good unramified place the local condition is unramified.

To concentrate the supports use cube-multiplier.md with \(F_1=\beta^3 v_1\) and maps \(x,y,x-y,x+y\). Here \(v_1\) is supported on a single new prime of \(K\) besides selected old primes, and \(\beta\) is arbitrarily close to 1 at the old primes. The four forms are pairwise nonproportional in \(F_1\). The cube-multiplier statement supplies prime ideals at all four linear forms. Conditions involving abelian extensions of \(k\), such as \(w=0\) and \(\chi=1\), can be imposed by suitable initial ray data **if compatible**. A condition \(u=0\) at \(\chi=1\) in general needs the nonabelian extension \(K(\sqrt[3]u)/k\) and does not follow merely from ray data over \(k\). The same issue arises for \(U\). Sufficiency of the global starting ray data and a prime theorem with the additional splitting conditions are separate requirements.

## 4. The collinear triple

Let \(J\) be the Jacobian of the branch plane cubic, with constant flex difference \(Q\) generating a subgroup of order 3. Use \(\phi:J\to J'=J/\langle Q\rangle,\ \nu:J'\to J\) with \(\nu\phi=[3]\). Write \(\widetilde Q\in J'[3]\) for a lift of \(Q\), \(R_0\) for a generator of \(\ker\nu\), and
\[
 h_g R_0=g\widetilde Q-\widetilde Q,\qquad
 \kappa_g Q=\chi(g)g\nu Y-\nu Y,\quad 3Y=R_0 .
\]
Thus \(h=\pm[d^3-U]\) by cyclic-induced.md §1 and \(\kappa=\pm[U]\). For the last equality, over \(K\) all flexes of \(J\) have coordinates in \(K(\sqrt[3]U)\), and the flexes on \(x_1=0\) generate this extension when it is nontrivial. The point \(\nu Y\) generates the quotient by \(Q\). Restriction to \(K\) is injective on these character groups.

Put \(L_c=k[t]/(t^3-c)\), using a representative of \(c\), and
\[
 C=\operatorname{Res}^1_{L_c/k}J,\qquad
 B=(\operatorname{Res}^1_{L_c/k}J')/\Delta\langle R_0\rangle .
\]
Here the superscript 1 means kernel of summation. The three entries are permuted by \(i\mapsto\chi(g)i+c_g\). Use \((\lambda Y)_i=Y_{i+1}-Y_{i-1}\) on \(B\), with the target twisted by \(\chi\). The principal polarization and parity are in cyclic-induced-parity.md. The kernel of \(\lambda\) has constant basis
\[
                 e_1=\Delta\widetilde Q,\qquad e_2=(iR_0)_i .
\]
A section with this rotation \(c\) and primary label \(\gamma\) corresponds, up to orientation in the second entry, to the Kummer requirement
\[
             z=-w e_1\pm \gamma e_2
       \ \in\ \partial_{\lambda:B\to B^\chi}B^\chi(k).
\]
In fact after translation of the branch curve to \(J\) the three points sum to zero and transform by \(-wQ\). Lift them through \(\nu\) with sum zero. The discrepancy is \(-w\widetilde Q\) plus a sum-zero triple of \(R_0\)-multiples, which modulo constants is \(i\gamma\) up to orientation. Conversely, a Kummer lift gives the three points by applying \(\nu\). This comparison on the open of distinct triples uses cyclic-induced.md §1. 

For the opposite isogeny \(\lambda^\chi:B^\chi\to B\) the global torsion Kummer columns from \(e_1,e_2\) are
\[
                   (c,-h),\qquad(\kappa,c).
\]
Lift \(e_1\) by \((-i\widetilde Q)_i\), then apply the twisted Galois action. Lift \(e_2\) by \(Y_i=Y+R_0(i-\mathbf 1_{i=2})\). With the inverse affine permutation \(i\mapsto\chi(g)(i-c_g)\) the computation is \(i-\mathbf 1_{i=2}=i^2\) in \(\mathbf F_3\), and \((i-c_g)^2-i^2=c_g i+c_g^2\). This gives the second column. At a split fresh place these columns are also available on the desired side, up to sign. In particular the stronger condition \(u=w=U=0\) in the last row of §3 suffices for \(z\) there, since \(\kappa=0\). In the other rows with the sufficient conditions of §3, \(z=0\) locally. At all remaining good unramified places the classes are unramified.

If \(z\ne0\), distinctness of the projected triple still needs attention. For example if \(w\ne0\) and \(c\) is a nontrivial pure cubic then the three entries are permuted transitively and cannot all coincide unless a rational flex on the branch curve exists. Rational flexes should be checked and treated directly.

## 5. What still has to glue

Use \(a:B\to C\) induced by \(\nu\) in the three entries. Its kernel is \(e_2\). The dual \(C^\vee\) is the quotient of the threefold product by the diagonal and identifies with \(C^\chi\) by coordinate differences. With this convention \(\pi=\widehat a:C^\vee\to B\) has kernel of character \(\chi\) and \(\pi a^\chi=\pm\lambda^\chi\) under the principal polarization. Indeed on the lattices the inclusion of sum-zero triples into the quotient by constants is the difference operator after this identification, while on the elliptic curves \(\nu\phi=[3]\) supplies the dual factor. Equivalently both sides agree up to sign by precomposing with \(a^\chi\) and comparing \(a\widehat a\), equal to \(3\) times inverse restriction of the product polarization on \(C\).

The expected compatibility requirement is to lift the \(B\) character over \(z\) with the bottom coefficient of the axis triple in \(F\). For \(\epsilon=\chi\) the latter lower character is again \(\chi\), as required. Changing the chosen collinear triple by \(B(k)\) can change a \(\pi\)-boundary, and changing the three elliptic representatives can change a sum of their opposite Kummer boundaries, with a trace from \(K\) on the paired axes. One must prove the precise matching of these maps at the level of finite extensions of Galois modules before using them. At present it is **not** proved that the resulting adjustable subgroup contains the required discrepancy. Nor is it sufficient to know that this discrepancy is locally adjustable everywhere.

The remaining arithmetic tasks include finding simultaneous old local admissible data, proving the needed prime patterns with their compatible Frobenius constraints, forcing genuine Kummer classes on the companion, the omitted-0 elliptic factor and \(B\), and this bottom comparison. The polynomial identity in §2 bypasses only the rank obstruction of the conjugate elliptic pair.
