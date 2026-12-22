# Quotient of the moving labels by simultaneous multiplication

This sharpens C21 `moving.tex` §5 and C30 `moving-conic.md` with the same elliptic and simultaneous prime-value hypotheses, reducing the working-field degree to
$$
        d=3^{11},\qquad m=4d-9898=698690,\qquad n=2m=1397380 .
$$
Use the revised triple-contact interpolation of C21, including the three sheets of orders $2,1,0$ in T, and the old comparison via $w+\rho$. The first two parts below would already suffice with the simpler degree $n=2(4d-254)$. The optional finite count in §3 gives the displayed n.

## 1. The projective labels

Take the label curve of C30 `moving-conic.md` §2, with the same choices of $\xi,c,j$. Quotient by the diagonal $\mu_3$ acting on all twelve $x_c$ by simultaneous multiplication. This subgroup is defined over the rational ground field, and the smooth quotient is geometrically integral of degree $d=3^{11}$ over the conic. For explicit coordinates set
$$
          y=\sum_c x_c,\qquad b=y^3,\qquad X_c=x_c/y .
$$
The sum is nonzero generically by Kummer independence. Both b and the tuple of projective labels with its indicated permutations descend. In the source map use
$$
             u=j\frac{\xi^3X^3-D/b}{\bar\xi^3X^3-D/b}.
$$
The inverse triangle labels are $d_l X_c$, with $d_l=\zeta^l\sqrt[3]D$ as before. This is simply a rescaling of X over the old label curve. In particular the inverse nodal splitting and independent Kummer degrees remain full over the projective label curve: after adjoining y they are the previous degrees, since every ratio of differences in $M(w),M(\rho)$ is invariant under rescaling and $M_0=0$ still holds. The incidence with the three-section of C21 remains geometrically integral over the quotient and after the same finite extensions, either by its original geometric proof or by domination from the old covers. After specialization all labels and b are defined as above, excluding the finite locus of undefined charts. No choice of a cube root of b over the working field is made.

## 2. A simple pole correction with graph support

Above either endpoint a geometric labelling is a coloring of the twelve targets by three colors, modulo simultaneous translation of all colors. At zero the color is represented by $\bar\xi x_c\in\mu_3$. For distinct targets c,d put
$$
           Z_{cd}=\frac{x_d}{x_c-x_d}.
$$
This function descends through the quotient. Its poles are only at the two endpoints, on the colorings where c,d agree. Indeed $h_c/h_d=1$ exactly there, and the zeros of $h_c/h_d-1$ at the two endpoints are simple. Poles of $x_c,x_d$ above scaled targets are disjoint and give no poles of $Z_{cd}$. In particular
$$
        L_{cd}=\frac{\xi^3/\bar\xi^3-1}{3}(1/c-1/d)
$$
gives residue one for $L_{cd}Z_{cd}$ at zero when colors agree, using j as uniformizer.

Use the four blocks $T_i$ of `moving-conic.md` §1, indexed by the values $W_i$ in Y coordinates; here c,d themselves are in **u** coordinates. The signed conjugation exchanges $T_1,T_2$ and $T_3,T_4$. Take the complete bipartite edge sets $T_1\!-\!T_3$, $T_2\!-\!T_4$, and the matching $T_3\!-\!T_4$ given by $Y_4=hY_3$. These sets together are invariant under the rational Galois group, since $W_4=h^3 W_3$ and inversion interchanges the last two blocks. Use both orientations of each edge. Add to $1/T$ a general equivariant linear combination of the $Z_{cd}$ over this graph, using the ordered edge algebra. The residue at zero can be assumed nonzero exactly when some edge has equal colors. It can also be assumed to avoid the negative of the nonzero residue of $1/T$ on the middle sheet. Indeed after extension to algebraically closed constants the coefficients vary independently, so only finitely many proper linear conditions are excluded. Conjugation gives the same conclusion at infinity.

Thus $m=4d-N$, where N counts proper colorings modulo translation. Even without the value of N, its residue modulo three is obtained from the rotation-fixed colorings. A coloring fixed modulo simultaneous translation defines a shift character on the rotations. That character vanishes on each block stabilizer, hence is zero because two block characters are independent. Thus the coloring is constant on each block. On the four blocks the graph becomes a tree, with $2^3$ proper colorings modulo translation. This makes m prime to three.

For the exact count fix the two triples $a,b$ of colors on the matched row blocks. They must differ coordinatewise. If both are constant, there are 6 choices with $8^2$ extensions. If one is constant and the other uses two colors, there are $2\cdot3\cdot6$ choices with 8 extensions. If each uses two colors, fix the first tuple in 18 ways. Of the eight possible second tuples differing coordinatewise, one is constant and two use all colors, leaving five possibilities. Tuples using all colors preclude any extension. Thus $N=(384+288+90)/3=254$.

## 3. A smaller degree with two prescribed residues

Use the simple residue coefficient $L_{cd}$ of §2. Let $t_1\ne0$ be the leading coefficient of T on the order-one sheet at zero, in $k_0$. Define over $k_0$
$$
        P=-\frac1{3t_1}
           \sum_{c\in T_3}\sum_{i=1,2,4}
                  v_i\sum_{d\in T_i} L_{cd}Z_{cd},
                 \qquad (v_1,v_2,v_4)=(3,-3,1).
$$
Take $f=1/T+P+\bar P$ over $\mathbf Q$. For a coloring let $n_{ij}$ count equal-color pairs between $T_i,T_j$, and put
$$
                    r=3n_{31}-3n_{32}+n_{34}.
$$
At zero the coefficient from P is $-r/(3t_1)$. The conjugate matters here since $Z_{cd}$ can have poles at both endpoints. Under conjugation $c\mapsto1/(\ell c')$ with $c'$ in the conjugate block. Consequently
$$
           \frac{\overline{L_{cd}}}{L_{c'd'}}
                  = \frac{\bar\xi^3}{\xi^3}\ell c'd',
$$
where the bar denotes Galois action on coefficients and targets. Its contribution is in the sum of the three nontrivial eigenspaces with characters
$\rho+(-\rho+\sigma)=\sigma,\ \rho+(-\rho-\sigma)=-\sigma,\ 2\rho$ respectively. These are distinct, so the residual coefficient can cancel a signed constant only if all three contributions vanish. Here the characters refer to the geometric rotation subgroup over $K_0$, which fixes the constants $t_1,\xi,\ell$. Within each block write the targets as $c_r=\zeta^r c_0$. The condition for the contribution from $T_4,T_i$ to vanish, $i=1,2,3$, is exactly
$$
           \#\{(a,b):a+b=j\bmod3,\
               \operatorname{color}(c_a)=\operatorname{color}(d_b)\}
              \quad\hbox{independent of }j=0,1,2 .             \tag{8}
$$
Indeed vanishing says the sum of $\zeta^{a+b}$ over the equal-color pairs is zero.

There are 2836 colorings modulo translation satisfying all three tests (8) and $r=0$, and 7062 satisfying all three and $r=3$. The following finite loops specify the count completely; the same test is in `pole-count.py`.

* Set the first color of $T_4$ to zero and let its other two run over $\mathbf F_3$.
* Form the list of the at most 27 triples satisfying (8) with this $T_4$.
* Select the $T_3$ triple from the list. For $u=0,\ldots,9$ let $m_u$ count list entries having u equal-color pairs with this $T_3$.
* Add $m_u m_v$ for each $u,v$ to the count at $3u-3v+n_{34}$. The two independent list entries are the $T_1,T_2$ triples.

The sheets of T-order zero and one lose their potential simple pole exactly in the respective two cases just counted. The order-two pole cannot cancel. Hence the degree over each endpoint is $m=4d-2836-7062$, prime to three. The remaining specialization, local comparison, private test and terminal arguments use precisely this m and $n=2m$. The scalar $D/b$ is fixed with the working field before forming the finite exceptional set for the source-line argument.
