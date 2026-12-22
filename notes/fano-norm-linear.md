# Linear sections of the split norm–trace descent

Calculation, 22 December 2026. This rules out a particular proposed reduction of the scalar cubic surface to an easier smooth cubic. It gives no obstruction to rational points on the original surface.

Let $L/k$ be cyclic of degree three in characteristic zero with generator $\sigma$, norm $N$ and trace $\operatorname{Tr}$. Write $c_i$ for three distinct elements of $k$, with $i=0,1,2$ read modulo three. For $\tau\in k^*$ consider the cubic surface
\[
  \sum V_i=0,\qquad \operatorname{Tr}U=\sum c_iV_i,\qquad
  N U=\tau V_0V_1V_2
\]
in projective coordinates $(U,V_i)\in L\oplus k^3$. Assume that the auxiliary cubic $\prod_i(c_i-s)=\tau$ has no root in $k$.

A partial descent on $V_i$ up to norms uses $V_i=\delta_i N u_i$, $U=d u_0u_1u_2$ with $u_i\in L$, $\delta_i\in k^*$ and $Nd=\tau\prod\delta_i$. The projective complete intersection in the $u_i$ is cut out by the pencil
\[
 F=\sum\delta_i N u_i,\qquad
 G=\sum c_i\delta_i N u_i-\operatorname{Tr}(d u_0u_1u_2).
\]
There is **no** four-dimensional $k$-subspace $V$ of $L^3$ on which the pencil becomes one-dimensional and the residual cubic is a smooth surface mapping dominantly to the original one.

In fact let $u_i$ also denote the restrictions to $V$. Each is nonzero, and no linear factor of one $N u_i$ over $L$ is proportional to a factor of another. Otherwise by conjugation the norms are proportional and the image lies in a plane. We examine the possible relation.

## 1. The singular coefficients

Suppose first $G-c_0F=0$. The kernels of $u_1,u_2$ agree on $V$ by anisotropy of a field norm. Put $W$ equal to this common kernel. Differentiating the identity in directions from $W$ shows
\[
          \operatorname{Tr}(d u_0(W)u_1(v)u_2(v))=0\quad(v\in V).
\]
Here $u_0$ is injective on $W$. If $\dim W=1$ then $u_1,u_2$ identify $V/W$ with $L$, and this says that a nondegenerate bilinear form of dimension three is alternating, which is impossible. If $\dim W=2$ the products $u_1(v)u_2(v)$ take values in a line by trace duality. This would force the inverses of the nonzero elements of a two-space in $L$ to span only two dimensions. After dividing by one nonzero element take the space spanned by $1,t$ with $t\notin k$. The elements $N(1+st)/(1+st)$ for $s\in k$ span $1,t,t^2$, a contradiction. If $\dim W=3$ then all products are zero, also impossible. The other $c_i$ give the same argument.

Suppose now $F=0$. No row has rank one. Indeed if $u_0$ has rank one, then on its three-dimensional kernel the other two rows have the same kernel and hence are both invertible. Unique factorization matches their three linear factors up to scalars there. After rescaling and conjugation the relation would take the form $N X-N(X+tq)=b t^3$, $b\ne0$, in independent coordinates $(X,t)\in L\oplus k$. The coefficient of $t$ forces $q=0$ by nondegeneracy of the derivative of the norm as a polynomial in $X$, a contradiction.

The factors in each row are therefore pairwise nonproportional, since any proportionality is carried cyclically to two more. In $\mathbf P(V_L^*)$ write the three rows of factors as $r_i,p_i,q_i$ with conjugation incrementing $i$. Reduction modulo $r_0$ matches the factors of the other rows by unique factorization. In other words each paired $p_i,q_j$ spans a projective line containing $r_0$. The three matchings obtained by conjugation are either identical or disjoint, since each permutation of $\mathbf F_3$ has the form $i\mapsto\pm i+b$. If identical, every joining line contains the distinct $r_0,r_1$, so all nine points are collinear. If disjoint, relabel to pair $p_i,q_i$ at $r_0$ and $p_{i+1},q_i$ at $r_1$. All nine points lie in the span of $r_0,p_0,p_1,p_2$. These four must be independent, as coordinate restrictions span $V_L^*$. Modulo $r_0$ the class of $r_1$ lies in the intersection over $i$ of the spans of $p_i,p_{i+1}$, which is zero. This contradicts $r_1\ne r_0$.

## 2. All coefficients nonzero

Let $G-sF=0$ with $s\ne c_i$. Over $L$ this reads
\[
    \sum_i a_i\prod_j x_{ij}=\sum_j d_j\prod_i x_{ij},
 \qquad x_{ij}=\sigma^j u_i,\quad d_j=\sigma^j d,\quad
 a_i=(c_i-s)\delta_i .
\]
The product of the $a_i$ differs from the product of the $d_j$ by the auxiliary cubic hypothesis. The inequality is invariant under rescaling the rows by elements of $L^*$ and changing the overall factor.

Call a choice of three entries, one in each row and column, a matching. If its three forms are dependent, there is a relation with all coefficients nonzero. After cyclically shifting or reversing the columns and rescaling rows we may write
\[
       u_0=U+W,\qquad u_1=\sigma^{-1}U,\qquad u_2=\sigma W
\]
for linear maps $U,W:V\to L$. Each has a nonzero kernel where the other does not vanish identically. Consequently $a_1=a_2=-a_0$. But
\[
 N(U+W)-N U-N W=\operatorname{Tr}((U+W)(\sigma^{-1}U)(\sigma W)).
\]
Thus $\operatorname{Tr}((a_0-d)u_0u_1u_2)=0$. Since $d\ne a_0$ by the product inequality, this is a nonzero linear restriction on the target coordinate $U_{\mathrm{target}}=d u_0u_1u_2$ independent of the two defining linear equations. This contradicts dominance.

We may now suppose every matching independent. The common vanishing of its forms defines a point $p$ of $\mathbf P(V_L)$ on the residual cubic $F=0$. At $p$ differentiate the identity, noting that only the matched entries can contribute to the derivative. By independence a row has a single zero if and only if the corresponding matched column has a single zero. If all have a single zero then multiplication of the three derivative identities contradicts the product inequality. If none does then $F$ is singular at $p$. If two do, the third must also have a single zero. Thus there is exactly one such row and column. The zero entries are a two-by-two block together with the complementary singleton.

Exactly two matchings yield each such point. The six matchings therefore give three points, permuted transitively under the cyclic permutation of the columns by conjugation, since the singleton changes column. Relabel so the singleton lies in row zero and let $p_j$ be the point where it is in column $j$. At $p_j$ rows one and two have just the $j$-th entry nonzero. Set $X_j=x_{1j}$, independent by these evaluations, and let $t$ be a $k$-linear form cutting out the span of the three points. Rescale rows zero and two over $L$ using conjugate coefficients to write
\[
        x_{2j}=X_j+Q_jt,\qquad
        x_{0j}=X_{j+1}+b_j X_{j-1}+P_j t,\qquad b_j\ne0.
\]
The arrays $Q_j,b_j,P_j$ are conjugate triples. Divide through by the coefficient of row zero and denote the new row coefficients by $1,B,C$, retaining $d_j$ for the new column coefficients. Comparison of $X_j^2X_{j+1}$ and $X_0X_1X_2$ gives
\[
           d_j=b_{j+1},\qquad 1+Nb+B+C=0 .
\]
The $t^3$ coefficient gives $NP+C NQ=0$, with neither triple zero since the coordinate restrictions span $V_L^*$. The $X_jt^2$ coefficients give
\[
 P_j(P_{j+1}+b_{j+1}P_{j-1}-b_{j+1}Q_j)+C Q_{j+1}Q_{j-1}=0.
\]
Multiplication by $Q_j/P_j$ and use of the cubic coefficient identity yield
\[
           (P_{j+1}-b_{j+1}Q_j)(P_{j-1}-Q_j)=0.
\]
Hence by conjugation $C=-Nb$ or $C=-1$. In either case $BC=Nb=\prod d_j$, the final contradiction.

This excludes only linear sections with smooth residual surface. It does not exclude rank-three linear sections giving plane cubics, rational subvarieties cut out by further higher-degree equations, or the existence of an arithmetic solution on the complete intersection itself.
