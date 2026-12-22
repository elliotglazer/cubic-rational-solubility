# The translated moving surfaces have no linear cubic projection generically

Use C21 `moving.tex` §§2–4. A possible shortcut would keep only the six mixed triangle labels, obtain a Kummer point for one of $w,w+\rho,w-\rho$, and descend all three resulting surfaces using linear projections. This note excludes the linear projection step for either nonzero translate. It does not exclude higher linear systems, other rational maps or a pairing argument.

**Proposition.** Assume the independent signs and classes of C21. Outside a finite exceptional set of parameters h, neither translated surface has a linear projection to **any** smooth cubic surface over a prime-to-three extension of $k_0=\mathbf Q(s)$. Linear here means induced by four independent sections of the hyperplane bundle of the scroll below. In particular this excludes a projection over the rational ground field or a prime-to-three extension of it. The calculation over a finite field proves generic ranks. It does not enumerate the exceptional set.

## 1. The scroll and the 18 sections

Use $u=i/j$ and rescale the original coordinates $x,y,p$ of the Hesse equation by $1,u,u$ respectively. The equation is
$$
   A_u x^3+B_u y^3+D_u p^3+3J_u xyp=0,                  \tag{1}
$$
where the degrees of the four coefficients are $3,3,6,4$. In particular
$$
      A_u=a_1j^3-\ell i^3,\qquad B_u=b_1 i^3-j^3/\ell^2 .
$$
The ambient scroll is the plane bundle for
$\mathcal O(1)\oplus\mathcal O(1)\oplus\mathcal O(2)$ in quotient notation. Its hyperplane sections have basis
$$
   (jx,ix,jy,iy,j^2p,ijp,i^2p)=(e_0,e_1,\ldots,e_6).
$$
We denote its hyperplane class by L. The equation has class $3L$, and $L^3=4$. The restriction to (1) has the same seven-dimensional space of sections, since the difference has fibre degree $-2$. The two translates are obtained by replacing $A_u,B_u$ by $U A_u,U^{-1} B_u$ or the opposite, where $U=2s-1$. This preserves $a$ and shifts w by $\pm\rho$. Over the algebraic closure it is only a constant diagonal scaling of x and y. We can therefore use the original geometric surface throughout.

The original projection onto $X_h$ comes from
$$
  V=\left\langle e_5,\quad
 e_0+(d e_5-\ell\beta e_6)/K,\quad
 e_3-(\alpha e_4+d e_5)/K,\quad e_1+e_2/\ell\right\rangle .       \tag{2}
$$
These are $p_{\rm old},M_1,N_1,q$. On each fibre the linear map of planes is injective, including at the endpoints. The graph embeds (1) into $X_h\times\mathbf P^1$ as the incidence of the moving planes. The total surface is smooth. The simple triangle and nodal degenerations were verified in C21. At a triangle, differentiation at each node gives a nonzero parameter derivative since the three pure terms coincide there and the triangle factor is simple. At a nodal point a single pure coefficient vanishes simply and its coordinate is nonzero, with the other coordinates zero.

For clarity we describe the degree-two sections under **any** such projection to a smooth cubic Y. Four independent forms satisfying the equation of Y give an identity on the scroll between the substituted cubic and a constant times (1). The constant is nonzero, since otherwise the images of the fibre planes would lie in Y. A smooth cubic contains only finitely many lines, so this would force a fixed line, incompatible with independence. More explicitly, if the generic image were a point, all four forms would be fibrewise proportional. Their moving image line subbundle in the dual of the three-dimensional fibre coordinate space yields coordinate polynomials on the base of degree at most two, as is seen by taking any one nonzero column of the matrix of the four forms. This also contradicts four independent forms. Every fibre map is injective, since dependence on at most two coordinates makes the cubic a cone. No fibre of (1) is a cone. Thus the projection is a morphism, its image has dimension two by $L^2|_{(1)}=12$, and its degree is four.

A line of Y pulls back to a horizontal section and vertical components, one at each triangle containing the line. Indeed on the product of the line with the base the incidence equation is linear on the line and generically nonzero. A line contained in every plane would contradict the general smooth section. A vertical component cannot have multiplicity two, since the first plane variation would then vanish along that entire line, in particular at a node of its triangle, contradicting smoothness. The horizontal section has L-degree $4-e$, where e is the number of those triangles, by the projection formula. Every horizontal section has degree at least two. Otherwise its p coordinate would vanish identically, forcing $-A_u/B_u$ to be a cube over the rational function field, contrary to the simple disjoint zeros. Thus $e\le2$.

For the original projection the nine grid lines occur in no triangle. The 36 vertical incidences therefore give exactly two to each of the other eighteen lines. This produces eighteen distinct sections of degree two. For an arbitrary smooth target, among 27 lines with a total of 36 incidences and $e\le2$, at least nine have $e=2$. Their sections are distinct and map into lines. Distinctness follows since the restriction of L has positive degree.

## 2. A finite rank certificate

Generically the eighteen sections just found are all the degree-two sections. In addition, any nine of them impose 28 independent linear conditions on the Plücker coordinates of a four-space that maps each of the nine into a line. We give the calculation and the reason it proves geometric assertions in characteristic zero. It is implemented by `translated.py`, with output `translated.txt`.

A section of degree two must have nonzero constant p, so normalize it to 1 and write
$$
             x=Xj+Zi,\qquad y=Yj+Ti .
$$
The section equations are the seven coefficients of (1), or equivalently its evaluations at $i=0,\ldots,6,\ j=1$. Use the specialization
$$
               \mathbf F_{127},\qquad h=104,\qquad s=45.
$$
The relation $8h^3s=(2s-1)(2-s)$ and all denominators in the defining coefficients hold here. Multiply each equation by every monomial of degree at most three in $X,Z,Y,T$. The resulting matrix on the 210 monomials of degree at most six has rank 192. Taking high degrees first, all its 18 nonpivot monomials have degree at most four. Direct enumeration gives eighteen distinct solutions in the residue field. One can first solve at zero and infinity, then test the five intermediate values $i=1,\ldots,5$.

To pass to the generic point take the local ring of $8h^3s=(2s-1)(2-s)$ at this finite-field point. It is a domain, since the radicand for $h^3$ has a simple zero in $\mathbf Q(s)$, and the defining primitive polynomial remains irreducible. The pivot minor is a unit, so all degree-five and degree-six monomials reduce to the same eighteen generators. Multiplication then reduces all higher degrees by induction. The algebra of solutions is free of rank eighteen, since it is generated by eighteen elements and the generic fibre already has eighteen distinct geometric solutions. The C21 line argument applies generically. For instance independence of the two classes persists after adjoining h, by testing the radicand of h at $s=2$, then $2s-1$ at $s=1/2$ and $D=2(s+1)^2/s$ at $s=-1$. The special fibre is split reduced of degree eighteen, so the algebra is étale here and over the strict henselization the eighteen solutions lift separately.

For each solution let $W:\langle e_0,\ldots,e_6\rangle\longrightarrow \operatorname{Sym}^2\langle j,i\rangle$ have columns
$$
 (X,Z,0),(0,X,Z),(Y,T,0),(0,Y,T),(1,0,0),(0,1,0),(0,0,1).
$$
For the image of the section to lie in a line, the four-space must have evaluation of rank at most two. This gives seven linear equations on the 35 Plücker entries $p_I$, by wedging the three rows of W with each coordinate functional. Equivalently the coefficient at I in the r-th equation is zero for $r\notin I$, and otherwise, up to sign of the position of r in I, is the minor on $I\setminus\{r\}$. For all $\binom{18}{9}=48620$ subsets of nine, these stacked equations have rank at least 28 modulo 127. The loop in the certificate can stop on a subset of size below nine whenever the rank already reaches 28. The separate lifting just proved shows the lower bound for all nine-element subsets geometrically at the generic point.

## 3. Why this prevents the translated projection

There are seven independent vectors in the common kernel for all eighteen original sections. First take the Plücker vectors of
$$
 \left\langle e_1-b e_0,\ e_3-b e_2,\ e_5-b e_4,\ e_6-b e_5\right\rangle
$$
for varying b. These vanish on the fibre at b, so every evaluated space has dimension at most two. The Plücker coordinates contain all powers of b from zero to four with independent coefficient vectors, giving dimension five. They use only two indices in $\{0,1,2,3\}$. Next take (2) and its translate under $x\mapsto\zeta x,\ y\mapsto\zeta^{-1}y$. This translation permutes all eighteen sections, so both satisfy the equations. The entries at $0135,0235$ are both nonzero for (2) and receive distinct weights under translation. These give the two further independent vectors. Hence for any nine sections this seven-space is the whole kernel. These assertions persist outside a finite set on the parameter curve, by the finite étale description and the nonvanishing of the minors.

In this kernel $p_{0123}=0$. The only possibly nonzero entries involving three of $0,1,2,3$ are $0135,0235$. This support restriction is unaffected by the diagonal rescaling giving either translated surface. In a putative projection write $C_i$ for its seven column vectors in four-space. The rank of $C_0,\dots,C_3$ is therefore at most three. It is at least three, since in a fixed two-plane the columns $jC_0+iC_1,\ jC_2+iC_3$ would become dependent at a zero of their homogeneous quadratic determinant. Hence the rank is three. Taking minors with a fourth column outside this span shows that the unique relation among the first four is supported at $1,2$, so $C_1\parallel C_2$. Neither column is zero by fibrewise injectivity.

Now the pure cubic coefficients at $i=1,j=0$ for x and at $i=0,j=1$ for y must have cube ratio over the field of definition. For (1) that ratio is $\ell^3$. For the translates it is $\ell^3 U^{\pm2}$, a noncube by hypothesis, even after any extension of degree prime to three. This proves the proposition.
