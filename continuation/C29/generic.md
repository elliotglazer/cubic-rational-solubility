# Three projective digits from rational functions of the signed labels

**Result.** In the signed diagonal setting of §§102–103 use $x,y,0,1$ with $x-y=s^3,\ x/(1-y)=u^3$, as in characters.md. In an explicit coherent frame the normalized second characters $b,\beta$ and third character $\psi$ of the outside vector are elementary Kummer characters. In particular no local monodromy calculation on the threefold is needed to obtain their values. The proof uses only scalarkummer:cochains, the Picard graph identification of aone:action, and the usual polarization and smooth specialization of the Tate module. It works first over the rational function field in **two independent variables** $u,s$, with no cross-ratio cube condition.

Take $K_0=\mathbf Q(\zeta)$, with $\lambda=\zeta^2-\zeta$ as in the cochain convention. Write Kummer characters additively using $\zeta$. Set
$$
 \begin{array}{ll}
 D_i=[u-\zeta^i s],& E_i=[us-\zeta^i],\\
 C_i=[u+\zeta^i],& S_i=[s+\zeta^i],\qquad a=[\zeta] .
 \end{array}
$$
Use $D^{(j)}=\sum_{i=0}^2 i^j D_i$ with $0^0=1$ and the analogous notation for the other families. Shorten the four unweighted sums to $d,e',c,S$, respectively; $e'$ is a character and $e$ without prime is the middle basis vector. In the frame below the vector of normalized second readings on $g$ has entries
$$
 \boxed{\quad b=D^{(1)}+E^{(1)}+C^{(1)},\qquad
       \beta=-D^{(1)}+E^{(1)}+S^{(1)}-a.\quad}                 \tag{1}
$$
The normalized diagonal $g,g$ third digit is
$$
 \boxed{\qquad\psi=[3]-D^{(2)}-E^{(2)}-C^{(2)}-S^{(2)}.\qquad}       \tag{2}
$$
At the original signed labels over the cross-ratio cube locus the remaining first digits are $\rho=c-S,\ \alpha=S-d$, with the sign convention of aone:action. Changing the conventions of the residual vectors by units requires the corresponding coordinate changes. In particular (1) is consistent with the independent tame and wild calculation in characters.md up to its allowed units. Formula (2) is for the **same** lift of $g$ as (1); it cannot be used unchanged after arbitrary shears of that lift. Section 5 gives the change law.

## 1. A two-dimensional rational base

Use the open in $\mathbf A^2_{u,s}$ with $us\ne0$ and the twelve linear or bilinear factors above nonzero. There
$$
       x=u^3(1+s^3)/(1+u^3),\qquad y=(u^3-s^3)/(1+u^3).
$$
Use coefficient one on the Picard curve $w^3=T(T-1)(T-x)(T-y)$, and $x(y-1)$ as coefficient on the scalar $W^3=x(y-1)V(V-1)$. A common cubic twist leaves the normalized action unchanged. This scalar choice matches the first digit on $g$, as will follow by direct calculation. On the intended graph the scalar matching of the first digit determines the scalar coefficient modulo cubes. We work over the sign field.

Take
$$
 e=(1,1,-1,-1),\quad f=(1,-1,1,-1),\quad g=(1,-1,-1,1).
$$
The reduced metric is the dot product up to a common unit, which we normalize to one. Write $R$ for the threefold action divided by the scalar action. It is an isometry for the hermitian polarization form. From scalarkummer:cochains, multiplication by $\lambda$ sends $(v,w)$ to $(0,-v)$ on the module through two letters. Thus the first digit of the action is the label Laplacian, plus the coefficient character if present. The four cross entries $13,14,23,24$ are $S-c,e'-c,d-c,S-c$; the two others are zero. The diagonal $g$ entry is $2(S-c)$, precisely the stated scalar digit. The $g$ row and column of the normalized first digit vanish **before imposing any cross-ratio relation**. Its remaining block is
$$
                    N=\begin{pmatrix}
                      d+e'-2c & e'-d\\
                      e'-d & d+e'-2S
                    \end{pmatrix}.                              \tag{3}
$$
On the desired locus $d+e'=2S$, this has entries $\rho,-\alpha,0$ as stated above.

## 2. Choice of the lift

Choose cube roots $r_{ij}^3=t_i-t_j$, $r_{ji}=-r_{ij}$ for labels $t_1=x,t_2=y,t_3=0,t_4=1$, with
$$
             r_{12}=s,\qquad r_{34}=-1,\qquad
                       r_{13}/(-r_{24})=u .
$$
Let $v$ be the lift of $g$ through $\lambda^2$ given by $(g,0)$ in scalarkummer:cochains. We need only its line. For a root change $r_{ij}\mapsto\zeta^{n_{ij}}r_{ij}$, the second coordinate of a geometric element in that lemma changes by $L_n$ applied to the first, the weighted Laplacian with weights $n_{ij}$. This is result.md §2, equation (1), applied on the geometric fundamental group. Therefore the new lift in the **old** module is $v+\lambda L_n g\bmod\lambda^2$, since $\lambda$ acts by minus the first coordinate in the second. In particular its transverse change is
$$
            w=(n_{13}-n_{24})e+(n_{12}-n_{34})f .
$$
The other component is a multiple of $g$ and has no effect on the line. For completeness, multiplying the individual roots $w_i$ of the variable label factors in that lemma by $\zeta^{m_i}$ changes the geometric $D_{ij}$ there by $m_j a_i-m_i a_j$: substitute $v U_{m_i}(\xi,b')$ for the auxiliary root in its definition and use the multiplicativity of $U$. On summing the second-coordinate change is just $-(\sum m_i)a$ on a geometric first vector $a$ with sum zero. It too changes the lift only along its own line.

The choices not prescribed above thus do not affect this line through $\lambda^2$. It is invariant under arithmetic action since $g$ is a first eigenvector. The construction also commutes with affine changes of the variable when all difference roots are carried along by the corresponding cube-root scale: the two ratios $\xi,b'$ in scalarkummer:coord are then unchanged. It is compatible with specialization through smooth parameters. To detail the latter point, the finite torsion is finite étale over the smooth parameter open. After passing to a strictly henselian local base choose the unit roots $r_{ij}$ consistently. The geometric covers giving the cochain coordinates use these roots and the roots of the label functions in scalarkummer:cochains. Their defining unit equations on the complement of the branch and pole sections specialize unchanged. One can see constancy of the identification of the full geometric quotient also over a small complex disk, moving the finitely many sections by disjoint local disks and continuing all these roots and paths; the surjectivity in that lemma detects the entire module. This gives the same specialization on the finite étale torsion and applies to the parameter arcs in §4, whose characteristic-zero data can first be taken over a finitely generated field. The freedom in the remaining roots has just been checked explicitly.

Complete $v$ to any integral lift of $g$. With $H$ linear in its second argument put
$$
     B=\lambda^{-2}(R-1)v\bmod\lambda,\qquad
     \psi=\lambda^{-3}\frac{H(v,(R-1)v)}{H(v,v)}\bmod\lambda .
$$
These are well defined. The first digit kills $g$. The $g$ component of $B$ vanishes by the norm identity since $\overline{\lambda^2}=\lambda^2$ and 2 is a unit. Both the first row and column in direction $g$ vanish, giving additivity of $\psi$ by direct multiplication; additivity of $B$ is immediate. Replacing $v$ by a multiple congruent to one or changing its lift at $\lambda^2$ has no effect. Thus $B$ is an ordinary pair of characters, called $(b,\beta)$ in plane coordinates $e,f$, and $\psi$ is another character. In an orthogonal extension of the frame these are exactly the entries claimed. No diagonal third entry at a different $g$ is implied.

For $v\mapsto v+\lambda w$ with $w$ transverse we have
$$
             B\mapsto B+Nw,\qquad
             \psi\mapsto\psi+w^t B-w^tNw .                       \tag{4}
$$
Indeed the $g$-entry of the second digit on any transverse $w$, read by pairing with $v$, is $-w^t B$ by isometry. The two mixed terms in the new third entry therefore total $-2w^t B=w^t B$, and the norm-square term has sign minus from $\bar\lambda=-\lambda$. This calculation uses the actual lifts of $v,w$ via the form, so it does not require the cochain splitting itself to be orthogonal.

## 3. Deck transformations determine the weighted sums

Under $u\mapsto\zeta u$ the Picard and scalar curves are unchanged. The lifted line changes by $w=e$ as above. Similarly $s\mapsto\zeta s$ gives $w=f$. To check the proposed right sides of (1) and (2), use
$$
\begin{array}{c|cccc}
       &D_i&E_i&C_i&S_i\\ \hline
 u\mapsto\zeta u&a+D_{i-1}&a+E_{i-1}&a+C_{i-1}&S_i\\
 s\mapsto\zeta s&D_{i+1}&a+E_{i-1}&C_i&a+S_{i-1}.
\end{array}
$$
The right side of (1) changes respectively by the first and second columns of (3). Thus the difference of the true $B$ from that right side is invariant under both transformations. Once (1) is proved, the same assertion for (2) follows from (4). Explicitly the changes of its right side are
$$
             b-(d+e'-2c),\qquad -D^{(1)}+E^{(1)}+S^{(1)}-a
                                                -(d+e'-2S).
$$

Each of the three characters is unramified on the smooth parameter open: the action on the required finite torsion factors through its étale fundamental group, and the line through two letters specializes as in §2. A Kummer class unramified there has a representative consisting of a constant, powers of $u,s$ and the twelve factors at the start. Indeed on the rational function field every other irreducible polynomial has valuation divisible by three, so can be removed by a cube. The twelve factors and $u,s$ are irreducible and pairwise nonassociated. Invariance of a class under both transformations therefore forces the exponents in each of the four families to be constant. The remaining powers of $u,s$ vanish because $[\zeta]\ne0$ in the ground field and each unweighted family is unchanged as a class. Thus any such difference is
$$
                          k_0+k_d d+k_e e'+k_c c+k_s S          \tag{5}
$$
with $k_0\in K_0^\times/K_0^{\times3}$ and the other coefficients in $\mathbf F_3$.

## 4. One smooth degeneration of the parameters fixes all remaining terms

Use an indeterminate $r$ and the arc over $K_0(r)[[t]]$
$$
           1+s^3=rt,\qquad 1+u^3=t,\qquad s(0)=u(0)=-1 .
$$
The power series exist uniquely by the unit derivative. The labels tend to $x=-r,\ y=1-r$, still distinct from one another and $0,1$. Both curves are smooth over this arc. The additional root prescriptions of §2 remain legal on it.

At the special fibre the involution $T\mapsto y-T$ acts as $(14)(23)$. It preserves the chosen lift of $g$ through $\lambda^2$. In fact the difference roots can be taken with $r_{\pi i,\pi j}=-r_{ij}$, precisely because $s=u=-1$. Hence the cochain action is the permutation, with the variable roots also transported by the common minus sign. It fixes $g$ and negates both $e,f$. Its invariant submodule thus has rank one over the Eisenstein lattice and the indicated $g$ line through two letters. It is the elliptic pullback under $V=T(T-y)$, since
$$
                 w^3=V(V+x),\qquad y=x+1 .
$$
The change $V=-x V'$ identifies the coefficient with $x^2=x(y-1)$, the scalar coefficient of §1. The pullback is saturated at three since its degree is two. The normalized action is consequently exactly trivial on that invariant line. Both $B$ and $\psi$ vanish on this fibre.

At $u=s=-1$ the two right sides of (1) vanish as well. Indeed $D_i=C_i=S_i=[\zeta^i-1]$ and $E_i=D_i$ for $i=1,2$, and $D^{(1)}=a$. The unweighted sum of the two nonzero-index terms in each family is $[3]$. Thus the right side of (2) also vanishes. No index-zero factor occurs in these formulas.

On the arc, the respective unweighted classes $d,e',c,S$ are
$$
       [t]+[1-r],\quad [t]+[1+r],\quad [t],\quad [t]+[r].
$$
Here signs and units congruent to one modulo $t$ are cubes. The difference (5) is unramified on the arc and specializes to zero. Taking the valuation at $t$ and then the three distinct valuations at $1-r,1+r,r$ in the residue field gives $k_d=k_e=k_s=k_c=0$, and finally $k_0=0$. Apply this argument first to both entries of $B$, and then to $\psi$. This proves (1) and (2) on the rational function field, hence on every specialization in the smooth parameter open by the same finite étale identification, or by injectivity of restriction from the open to its function field for the finite constant group.

## 5. Returning to the signed labels

The lift from §2 is compatible with the sign convention of result.md §2: choose the roots with $r_{\pi i,\pi j}=-\bar r_{ij}$ for $\pi=(12)(34)$; the second cochain entries transform with opposite sign to the first. A coherent signed adjustment of $g$ may have a transverse coefficient $w=t e$ but none on $f$. With the original cross-ratio cube imposed, (4) therefore reads
$$
         b'=b+t\rho,\qquad \beta'=\beta-t\alpha,\qquad
                         \psi'=\psi+t b-t^2\rho .
$$
This is exactly the root change $u\mapsto\zeta^t u$. Signs or units in other bases have to be translated before using the formulas. A nondegenerate signed specialization with $s=-1$ is excluded by characters.md §5.

A useful expression of the three **odd** characters uses rational numbers
$$
 A_i=\frac{(u-\zeta^i s)(us-\zeta^i)(u+\zeta^i)}
                  {s(1+u^3)}
     =1-(s+s^{-1}-1)\frac{\zeta^i u^2+\zeta^{2i}u}{1+u^3}.
$$
These are rational because $\bar u=1/u$. This is the normalization studied independently by C15. One has $A_0+A_1+A_2=3$, and on the cross-ratio cube locus
$$
       \rho=[A_0A_1A_2],\qquad b=[A_1/A_2],\qquad
                           \psi=[3s(s+1)A_0].                  \tag{6}
$$
Indeed the product has class $d+e'-2c=2S-2c=c-S$. The second identity is (1). For the third, $(S_1+S_2)=S-[s+1]$ in the additive class notation. Substitution in (2) gives (6). In particular the unknown linking symbol in four.md §5 can now be specified entirely by rational functions of the original labels. These computations do not set its value to zero.

**Checks and scope.** The companion file generic.py verifies the exterior-vector expansions in (3), both deck shifts, and the specialization identities formally. The independent valuation proof for $\beta$ is in characters.md. The new argument is solely on the ordered Picard and scalar representations. It assumes the identification of those representations with the intended arithmetic graph. It does not supply global points or the final single-twist pairing and finiteness hypotheses.
