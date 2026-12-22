# Two elliptic directions force a point by intersection on the quotient

Proof draft, 22 December 2026. This applies in particular to the two-dimensional repeated-character case of fano-scalar-elliptic §2. No parity, Sha, or interpolation hypothesis is needed for this argument. All arithmetic maps below are actual maps over the working field. That field may be a finite extension of degree prime to three, including the third roots of unity, by [Alexeev–Schreieder](https://arxiv.org/abs/2609.15930).

## 1. Statement

Let $X:F=0$ be a smooth cubic surface over a number field $k$ containing $\mu_3$, let $S$ be the Fano surface on $F(x)=z^3$, and put $J=\operatorname{Alb}S$. Let $\sigma$ be the automorphism induced by $z\mapsto\zeta z$ and $\lambda=\sigma^2-\sigma$. Use the canonical identification
$$
 M=J[\lambda]=R_X/3\Lambda
$$
and the perfect Weyl-invariant symmetric pairing $\beta$ of fano-ambient §2. The sign of a common scalar multiple of this pairing will not matter. Fix a geometric line $\ell_0$ of $X$, so $\eta(g)=[g\ell_0]-[\ell_0]$.

Suppose there are elliptic curves $E_i$ with equianharmonic automorphisms $\sigma_i$ of order three fixing the origin and nonzero homomorphisms
$$
      u_i:E_i\longrightarrow J,\qquad u_i\sigma_i=\sigma u_i,\qquad i=1,2.
$$
Take adjoints $r_i=u_i^\dagger$ with respect to the ordinary elliptic polarizations and the canonical principal polarization of $J$. We require:

* The images $D_i=u_i(E_i[\lambda_i])$, $\lambda_i=\sigma_i^2-\sigma_i$, span a totally isotropic plane $D\subset M$.
* The projected class $(r_1,r_2)\eta$ vanishes in $H^1(k,E_1[\lambda_1]\oplus E_2[\lambda_2])$.

Then $X(k)$ is nonempty. For the scalar subgroup $I$ with $D=(z-1)M$, where $z$ generates the line group, the second hypothesis is automatic. For other line actions the second condition must be checked, and in particular cannot be assumed when the group acts transitively on the lines.

## 2. Distribution of the fixed lines

The adjoint pairing identifies the common kernel of $r_i$ on $M$ with $D^\perp$. Indeed apply functoriality of the Weil pairing to a lift under $\lambda$. Thus the map on geometric lines
$$
          \ell\longmapsto (r_1,r_2)(\ell-\ell_0)
$$
is the projection to $M/D^\perp$ up to invertible coordinates. Each of the nine values is attained three times.

Here is a check. In the internal Eisenstein coordinates of neighbor §1 write
$$
 R_X=\mathcal O_d^3+\lambda_d^{-1}\mathbf Z_3(1,1,1),\quad
 3\Lambda=\lambda_d\{(x_i)\in\mathcal O_d^3:\sum x_i=0\bmod\lambda_d\}.
$$
Take $z=\zeta_d$ acting as simultaneous rotation and $N=z-1$. It has $N^2=0$ on $M$ since $R_X\subset\Lambda$. For $D=NM$ we have $D^\perp=\ker N$ by adjunction. The lines are represented up to a common sign by
$$
          L_{ij,ab}=(\zeta_d^a e_i-\zeta_d^b e_j)/\lambda_d,\quad
     (i,j)=(1,2),(2,3),(3,1),\quad a,b\bmod3.
$$
Hence $NL_{ij,ab}$ is a fixed unit times $\zeta_d^a e_i-\zeta_d^b e_j$. Its residue modulo $3\Lambda$ distinguishes the three ordered pairs by reduction modulo $\lambda_d$. For a fixed pair it distinguishes $a-b\bmod3$ by the sum of the coordinates modulo $\lambda_d^2$, and nothing further. The differences of those images span $NM$, since the line differences generate the root lattice. The image has dimension two, also immediate from the three equal classes of $\lambda_d e_i$ and the independent class of $(1,1,1)$. This proves the count. It proves $N\ell_0\in\ker N$ as well, since another application of $N$ to the displayed expression has zero residue modulo $3\Lambda$. Thus $r_i\eta=0$ literally for the scalar group.

For the general count, all maximal isotropic planes are Weyl conjugate. The Weyl image in $O(M)$ has order $51840$. Its action is faithful since distinct roots have distinct reductions (their differences have norm at most eight, while the least nonzero norm on $3\Lambda$ is twelve). Its image cannot contain $-1$ by the same root test, since $-1$ acts nontrivially on $\Lambda/R_X$ and all root reflections act trivially there. The full orthogonal group has order $2\cdot3^4(3^2-1)(3^4-1)=103680$, so the Weyl image together with $-1$ is the whole group. Witt transitivity proves the assertion. Changing the base line translates all labels, so preserves the count.

## 3. A pair of divisors and their degree

After a further extension of degree prime to three, take both elliptic first kernels rational. With $a(s)$ the Albanese class based at $\ell_0$, use
$$
             p_i(s)=r_i a(s)+t_i
$$
where $t_i\in E_i[\lambda_i]$ is chosen so that the map descends. Such translations exist by the second hypothesis of §1, since $g a(g^{-1}s)=a(s)-\eta(g)$. The maps intertwine the deck actions. They are nonconstant by the Albanese property. Let $C_i=p_i^*(0)$, actual invariant Cartier divisors over $k$ on $S$.

Put $h_{ij}=r_i u_j$. The intersection degree is
$$
               C_1 C_2=h_{11}h_{22}-h_{12}h_{21},
$$
identifying elliptic curves geometrically and identifying integer multiplications with integers. Indeed $[a(S)]=\Theta^3/3!$ for the principal polarization $\Theta$ by [Clemens–Griffiths, (0.7)–(0.10)](https://publications.ias.edu/sites/default/files/intermediatejacobian.pdf). On the polarized complex tangent space the form of $r_i^*(0)$ is the Hermitian rank-one form of $u_i$, using unit elliptic coordinates. Thus the coefficient of $ab$ in
$$
             (\Theta+a r_1^*(0)+b r_2^*(0))^5/5!
$$
is the two-vector Gram determinant by multilinearity of exterior powers, giving the formula. The diagonal entries are integers and $h_{21}=\bar h_{12}$ after the identifications.

The maps $h_{ij}$ all kill the elliptic first kernel by isotropy and adjunction. Hence each $h_{ii}$ is divisible by three. If the two deck eigenvalues agree on tangent spaces then $h_{12}$ belongs to $(\lambda)$ in the Eisenstein ring. If the eigenvalues differ then $h_{12}=0$ by equivariance on tangent spaces. Consequently
$$
    \frac{C_1 C_2}{3}\equiv 0\ \text{or }-1 \pmod3,
$$
with only $0$ possible for differing eigenvalues. Here the norm of an Eisenstein integer modulo three is a square. No assumption of prime-to-three gluing or of generic smoothness of the fibres enters this calculation.

## 4. Division by three on the blown-up quotient

Put $Y=\operatorname{Bl}_{S^\sigma} S$, $\pi:Y\to S$, and $Q=Y/\langle\sigma\rangle$. The deck-fixed points of $S$ are exactly the 27 lines on $X$. Indeed a fixed line not in the hyperplane would contain the opposite eigenpoint, which lies off the threefold. On the tangent space of $S$ at each fixed line the deck acts by $\zeta$ on both coordinates. The normal sequence of the line on the hyperplane section gives this directly from
$H^0(N_{\ell/X})=H^1(N_{\ell/X})=0$ and $H^0(\mathcal O_\ell(1))$ in the transverse direction. Thus $Y$ has pointwise fixed exceptional curves $B_\ell$ with normal action $\zeta$, and the quotient $Q$ is smooth. In completed local coordinates, after diagonalizing by averaging, the map $b:Y\to Q$ is $(x,y)\mapsto(x^3,y)$ transverse to each $B_\ell$ and étale elsewhere.

Write $\zeta^{m_i}$, $m_i\in\{1,-1\}$, for the derivative of $\sigma_i$ on $E_i$. The divisor
$$
             \widetilde C_i=\pi^* C_i-
                         m_i\!\!\sum_{\ell:p_i(\ell)=0} B_\ell
$$
is the pullback $b^*D_i'$ of a Cartier divisor on $Q$ over $k$. Indeed at a line with $p_i(\ell)=0$ the multiplicity of $C_i$ is $m_i$ modulo three. Pull back an eigenparameter at zero on $E_i$ and consider its first nonzero homogeneous term in two eigenparameters on $S$. Every monomial of degree $d$ has character $\zeta^d$. At any other line the multiplicity is zero. Thus the corrected invariant divisor has coefficients divisible by all ramification indices. Descend its coefficients on prime divisors and use smoothness of $Q$.

Now the projection formula and §2 give
$$
             D_1' D_2'
                 =\frac{C_1 C_2-3m_1m_2}{3}.
$$
If $m_1=m_2$ this is $-1$ or $-2$ modulo three. If $m_1=-m_2$ it is $1$ modulo three. In particular it supplies a zero-cycle of degree prime to three on $Q$. A closed point away from the exceptional curves gives a point of $X$ over its residue field by intersecting any line of its orbit with the hyperplane. The intersection is the same for the three lines, hence descends. A point on an exceptional curve specifies a line on $X$ over its residue field. Thus $X$ has a zero-cycle of degree prime to three, as claimed.

## 5. Scope for the scalar case

If an actual equianharmonic elliptic isotypic summand of multiplicity two has saturated image $D=NM$ as in fano-scalar-elliptic §2, choose two actual morphisms giving a basis on the first kernel. Integral Tate comparison and approximation modulo three justify this, since commutation with the deck action can be imposed by taking the kernel of the commutator on the integral Hom groups prior to completion. The argument also works for two distinct actual characters whose elliptic images reduce to independent lines in $NM$. No comparison of the two character ratios is required. The remaining cases have no elliptics of this kind, or all actual images in the same isotropic line. For non-scalar cases the projected-class hypothesis is substantial. In particular, transitivity on the 27 lines implies transitivity on the nine labels, precluding this rational fixed centre.


